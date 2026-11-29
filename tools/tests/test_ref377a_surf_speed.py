"""REF-377B: source-executed speed-selector and step-boundary checks.

The small interpreter covers only the actual selector instructions; it is not
an emulator and does not claim ROM timing or hardware validation.
"""
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
WORLD = (ROOT / 'home/overworld.asm').read_text()
WATER = (ROOT / 'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm').read_text()
WHIRL = (ROOT / 'engine/overworld/johto_whirlpool_376a.asm').read_text()
ICE = (ROOT / 'engine/johto_ice_path_slide_368f.asm').read_text()


def speed(state, b=False, script=False, ledge=False, forest=False, pikachu=False, other_flags=0):
    code = WORLD.split('\n.moveAhead2\n', 1)[1].split('\n\tld a,[wWalkCounter]', 1)[0]
    lines = [line.split(';', 1)[0].strip() for line in code.splitlines()]
    lines = [line for line in lines if line]
    labels = {line: i for i, line in enumerate(lines) if line.startswith('.')}
    registers = {'wWalkBikeSurfState': state, 'wd730': 0x80 if script else 0,
                 'wd736': 0x40 if ledge else 0, 'hJoyHeld': 2 if b else 0,
                 'wCurMapTileset': 7 if forest else 0,
                 'wd728': (4 if pikachu else 0) | other_flags}
    const = {'B_BUTTON': 2, '$02': 2, 'JOHTO_ILEX_FOREST': 7}
    pc = a = count = 0
    z = False
    for _ in range(100):
        line = lines[pc]; pc += 1
        if line.startswith('.') or line in ('ld hl,wFlags_0xcd60', 'res 2,[hl]'):
            continue
        if line.startswith('ld a,'):
            a = registers[line.split('[', 1)[1].split(']', 1)[0]]
        elif line == 'dec a':
            a = (a - 1) & 255; z = a == 0
        elif line.startswith('bit '):
            z = not (a & (1 << int(line.split(' ', 1)[1].split(',')[0])))
        elif line.startswith('cp '):
            z = a == const[line.split()[-1]]
        elif line.startswith('and '):
            a &= const[line.split()[-1]]; z = a == 0
        elif line.startswith('jr '):
            arg = line[3:].replace(' ', '').split(',')
            if len(arg) == 1 or (arg[0] == 'z' and z) or (arg[0] == 'nz' and not z):
                pc = labels[arg[-1]]
        elif line == 'call DoBikeSpeedup':
            count += 1
        elif line == 'call AdvancePlayerSprite':
            return count + 1
        else:
            raise AssertionError(line)
    raise AssertionError('selector did not terminate')


@pytest.mark.parametrize('state,b,script,ledge,forest,pikachu,expected', [
    (0,False,False,False,False,False,1), (0,True,False,False,False,False,2),
    (0,True,False,False,False,True,2), (0,False,False,False,False,True,1),
    (1,False,False,False,False,False,4), (1,True,False,False,False,False,4),
    (1,True,False,False,False,True,4),
    (2,False,False,False,False,False,2), (2,True,False,False,False,False,2),
    (2,False,False,False,False,True,2), (2,True,False,False,False,True,4),
    (2,True,True,False,False,False,2), (2,True,False,True,False,False,2),
    (2,True,True,False,False,True,2), (2,True,False,True,False,True,2),
    (0,True,False,True,True,False,1),
])
def test_real_selector_and_exact_step(state,b,script,ledge,forest,pikachu,expected):
    assert speed(state,b,script,ledge,forest,pikachu) == expected
    counter = 16
    completed = frames = 0
    while counter:
        for _ in range(expected - 1):
            if counter >= 2:  # actual DoBikeSpeedup guard
                counter -= 1
        counter -= 1
        completed += counter == 0
        frames += 1
    assert completed == 1 and frames == 16 // expected


def test_extra_updates_never_consume_final_tick():
    helper = WORLD.split('DoBikeSpeedup::', 1)[1].split('CheckWarpsNoCollision::', 1)[0]
    assert 'ld a,[wWalkCounter]\n\tcp 2\n\tret c' in helper
    assert 'ld a,[wNPCMovementScriptPointerTableNum]\n\tand a\n\tret nz' in helper
    for initial in range(1,17):
        counter = initial
        for _ in range(3):
            if counter >= 2: counter -= 1
        assert counter >= 1
        assert counter - 1 >= 0


def test_forced_water_never_requests_fast_surf():
    inject = WATER.split('JohtoMortarWaterfallInjectInput375B::',1)[1].split('JohtoMortarWaterfallAfterStep375B::',1)[0]
    assert 'ld a, D_DOWN\n' in inject and 'ld a, D_UP\n' in inject
    assert 'B_BUTTON' not in inject and 'ld [hJoyHeld], a' in inject
    assert speed(2,False) == 2
    spin = WHIRL.split('JohtoWhirlpoolSpinFrames376E:',1)[1]
    assert 'call AdvancePlayerSprite\n    call AdvancePlayerSprite' in spin
    assert 'call DoBikeSpeedup' not in spin
    assert 'or B_BUTTON\n    ld [hJoyHeld], a' in ICE
    assert speed(0,True) == 2 and speed(1,True) == 4


def test_step_boundary_menu_shore_and_warp_ownership():
    loop = WORLD.split('OverworldLoopLessDelay::',1)[1].split('\n.noDirectionChange\n',1)[0]
    assert loop.index('jp nz,.moveAhead') < loop.index('call JoypadOverworld')
    assert loop.index('call JoypadOverworld') < loop.index('callab JohtoOverworldInjectSpecialMovement375B')
    assert 'call DisplayTextID' in loop
    assert '.stopSurfing\n\txor a\n\tld [wWalkBikeSurfState],a' in WORLD
    assert speed(2,True,pikachu=True) == 4 and speed(0,True) == 2
    assert speed(2,True) == 2 and speed(2,False,pikachu=True) == 2


def test_only_mount_bit_grants_fast_surf():
    # All other bits (Strength, Surf permission, rod flags, etc.) are irrelevant.
    for flags in range(256):
        assert speed(2,True,other_flags=flags) == (4 if flags & 4 else 2)
        assert speed(2,False,other_flags=flags) == 2
        assert speed(2,True,script=True,other_flags=flags) == 2


def test_mount_identity_and_saved_state_contract():
    mounts = (ROOT / 'engine/fly_town_map_helpers.asm').read_text()
    start = mounts.split('StartSurfingWithSelectedPokemon::',1)[1].split('SurfingGotOnText:',1)[0]
    assert start.index('res 2, [hl]') < start.index('ld a, [wWhichPokemon]')
    assert 'cp PIKACHU\n\tjr z, .pikachu' in start
    assert 'cp LAPRAS\n\tjr nz, .gotSurfUser' in start
    assert '.pikachu\n\tld hl, wd728\n\tset 2, [hl]' in start
    graphic = mounts.split('GetSurfPlayerSpriteGraphics::',1)[1].split('PreferSurfingPokemonForFieldSurf::',1)[0]
    assert 'bit 2, a\n\tjr z, .checkLapras' in graphic
    assert 'call FindSurfingPikachuInParty\n\tjr c, .usePikachu\n\tld hl, wd728\n\tres 2, [hl]' in graphic
    wram = (ROOT / 'wram.asm').read_text().split('wMainDataStart::',1)[1].split('wMainDataEnd::',1)[0]
    assert 'wWalkBikeSurfState::' in wram and 'wd728::' in wram
    save = (ROOT / 'engine/save.asm').read_text()
    assert 'ld de, wMainDataStart\n\tld bc, wMainDataEnd - wMainDataStart' in save
    assert 'ld hl, wMainDataStart' in save and 'ld bc, wMainDataEnd - wMainDataStart' in save


def assert_helper_control_flow(world):
    helper = world.split('DoBikeSpeedup::', 1)[1].split('CheckWarpsNoCollision::', 1)[0]
    ops = [line.split(';', 1)[0].strip() for line in helper.splitlines()
           if line.split(';', 1)[0].strip()]
    assert ops == ['ld a,[wWalkCounter]', 'cp 2', 'ret c',
                   'ld a,[wNPCMovementScriptPointerTableNum]', 'and a', 'ret nz',
                   'ld a,[wCurMap]', 'cp ROUTE_17', 'jr nz,.goFaster',
                   'ld a,[hJoyHeld]', 'and D_UP | D_LEFT | D_RIGHT', 'ret nz',
                   '.goFaster', 'jp AdvancePlayerSprite'], 'extra update control flow'
    selector = world.split('\n.moveAhead2\n', 1)[1].split('\n\tld a,[wWalkCounter]', 1)[0]
    ops = [line.split(';', 1)[0].strip() for line in selector.splitlines()
           if line.split(';', 1)[0].strip()]
    assert ops[-2:] == ['.notRunning', 'call AdvancePlayerSprite'], 'mandatory final update'


def test_real_helper_tail_and_final_update():
    assert_helper_control_flow(WORLD)


@pytest.mark.parametrize('old,new,reason', [
    ('.goFaster\n\tjp AdvancePlayerSprite', '.goFaster\n\tret', 'extra update control flow'),
    ('cp 2\n\tret c ; never exhaust', 'cp 2\n\tret nc ; never exhaust', 'extra update control flow'),
    ('.notRunning ; Normal code resumes here\n\tcall AdvancePlayerSprite',
     '.notRunning ; Normal code resumes here\n\tnop', 'mandatory final update'),
])
def test_speed_helper_control_flow_mutations(old, new, reason):
    assert_helper_control_flow(WORLD)
    assert WORLD.count(old) == 1
    with pytest.raises(AssertionError, match=reason):
        assert_helper_control_flow(WORLD.replace(old, new, 1))
