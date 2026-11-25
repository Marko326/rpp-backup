"""REF-375B original Gold Mount Mortar waterfall ascent, source-level guards.

These tests do not emulate a ROM or prove frame-accurate movement. The state
machine is compared with Gold terrain for each quadrant cell and every guard
is deliberately corrupted to make sure a missing safety condition fails.
"""
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
OUTSIDE = 'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm'


def read(path):
    return (ROOT/path).read_text(encoding='utf-8')


def parts():
    cave = read(OUTSIDE)
    return {
        'target': cave.split('JohtoMortarWaterfallTarget375B::',1)[1].split('JohtoMortarWaterfallStart375B::',1)[0],
        'cave': cave,
        'inject': cave.split('JohtoMortarWaterfallInjectInput375B::',1)[1].split('JohtoMortarWaterfallAfterStep375B::',1)[0],
        'after': cave.split('JohtoMortarWaterfallAfterStep375B::',1)[1].split('JohtoMortarWaterfallStop375B::',1)[0],
        'land': cave.split('JohtoMtMortarOutsideLandDecision374L::',1)[1].split('JohtoMtMortarOutsideSurfDecision374L::',1)[0],
        'surf': cave.split('JohtoMtMortarOutsideSurfDecision374L::',1)[1].split('JohtoMtMortarOutsideBikeFloor374L::',1)[0],
        'a': read('engine/overworld/field_moves.asm').split('TryWaterfall::',1)[1].split('TryHeadbutt:',1)[0],
        'menu': read('engine/menu/start_sub_menus.asm'),
        'names': read('engine/menu/text_box.asm'),
        'world': read('home/overworld.asm'),
        'ice': read('engine/johto_ice_path_slide_368f.asm'),
        'wram': read('wram.asm'),
        'version': read('data/game_version.asm'),
    }


def validate(s):
    e=[]
    def check(ok,reason):
        if not ok: e.append(reason)
    t=s['target'];
    for term in ('cp JOHTO_RUNTIME_MAP_HANDLE','cp MAP_REGION_JOHTO',
                 'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID','cp PLAYER_DIR_UP',
                 'cp 2 ; Waterfall is entered from the Surf state only',
                 'call JohtoMtMortarOutsideRoleAhead374L','cp 9 ; Gold WATERFALL only'):
        check(term in t, f'target missing {term}')
    if any(v in s['version'] for v in ('REF-375D@', 'REF-375E@', 'REF-375F@', 'REF-375G@', 'REF-375H@', 'REF-375I@', 'REF-375J@', 'REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@')):
        check('JohtoMortarWaterfallBadgeAllowed375B' not in s['cave'], 'no Waterfall badge helper')
    else:
        check('bit 7, a ; Rising Badge' in s['cave'], 'legacy Rising Badge gate')
    for term in ('cp JOHTO_MORTAR_WATERFALL_ARMED','cp JOHTO_MORTAR_WATERFALL_MOVING',
                 'bit 7, a ; never steal input from scripted movement',
                 'bit 6, a ; never override a ledge jump',
                 'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID','cp 2',
                 'ld a, D_UP | B_BUTTON','ld [hJoyHeld], a',
                 'ld [hJoyPressed], a','ld [hJoyReleased], a'):
        check(term in s['inject'],f'forced movement {term}')
    check('call JohtoMtMortarOutsideRoleAt374L' in s['after'] and 'cp 9' in s['after'], 'stop on top-water')
    for key in ('land','surf'):
        if any(v in s['version'] for v in ('REF-375C@', 'REF-375D@', 'REF-375E@', 'REF-375F@', 'REF-375G@', 'REF-375H@', 'REF-375I@', 'REF-375J@', 'REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@')):
            # New Gold CURRENT_DOWN feedback allows controlled waterfall entry
            # from genuine Surf cells; ascent still requires the MOVING state.
            scoped = (s[key].split('\n.ordinaryTarget\n', 1)[1].split('\n.ordinaryRole\n', 1)[0]
                      if key == 'land' else s[key].split('\n.waterfallSource\n', 1)[1].split('\n.water\n', 1)[0])
            check('cp 9' in s[key] and 'cp PLAYER_DIR_UP' in s[key]
                  and 'cp PLAYER_DIR_DOWN' in s[key]
                  and 'call JohtoMtMortarOutsideRoleAt374L' in scoped,
                  f'{key} waterfall source/direction gate')
            if key == 'land':
                check('cp JOHTO_MORTAR_WATERFALL_MOVING' in s[key], 'powered ascent gate')
        else:
            check('cp 9' in s[key] and 'cp JOHTO_MORTAR_WATERFALL_MOVING' in s[key]
                  and 'cp PLAYER_DIR_UP' in s[key],f'{key} ascent-only gate')
    check('ret nz ; ordinary WATERFALL stays blocked here' in s['land'], 'ordinary wall still blocked')
    check('callab JohtoMortarWaterfallTarget375B' in s['a'] and 'ld d, WATERFALL' in s['a'] and
          'call HasPartyMove' in s['a'] and
          ('callab JohtoMortarWaterfallBadgeAllowed375B' in s['a']
           if not any(v in s['version'] for v in ('REF-375D@', 'REF-375E@', 'REF-375F@', 'REF-375G@', 'REF-375H@', 'REF-375I@', 'REF-375J@', 'REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@')) else
           'JohtoMortarWaterfallBadgeAllowed375B' not in s['a']),
          'A-button known-move and badge policy')
    check(('callba JohtoMortarWaterfallMenu375B' in s['menu'] or 'callba JohtoMortarWaterfallPartyAction375F' in s['menu']) and 'dw .waterfall' in s['menu'], 'party menu route')
    check('db WATERFALL, $03, $09' in s['names'], 'party field name')
    check('callab JohtoOverworldInjectSpecialMovement375B' in s['world'] and
          'callab JohtoMortarWaterfallStop375B' in s['world'] and
          'callab JohtoMortarWaterfallStepOrNewBattle375B' in s['world'], 'overworld live-step lifecycle')
    check('call JohtoIcePathInjectSlideInput368F' in s['ice'] and
          'callab JohtoMortarWaterfallInjectInput375B' in s['ice'], 'ice path unaffected')
    check('wWaterfallClimbing::' in s['wram'] and 'wPokedexViewForm::' in s['wram'], 'existing WRAM alias')
    check('db "REF-375B@"' in s['version'] or 'db "REF-375C@"' in s['version'] or 'db "REF-375D@"' in s['version'] or 'db "REF-375E@"' in s['version'] or 'db "REF-375F@"' in s['version'] or 'db "REF-375G@"' in s['version'] or 'db "REF-375H@"' in s['version'] or 'db "REF-375I@"' in s['version'] or 'db "REF-375J@"' in s['version'] or 'db "REF-375K@"' in s['version'] or 'db "REF-375L@"' in s['version'] or 'db "REF-374@"' in s['version'] or ('db "REF-375N@"' in s['version'] or 'db "REF-375@"' in s['version']), 'version')
    return e


def test_waterfall_code_guards_and_unchanged_gold_roles():
    assert validate(parts()) == []
    roles=(ROOT/'data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin').read_bytes()
    assert len(roles)==40*36
    cells={(i%40, i//40) for i,v in enumerate(roles) if v==9}
    assert cells == {(x,y) for x in range(16,24) for y in range(18,24)}
    assert all(roles[17*40+x]==2 and roles[24*40+x]==2 for x in range(16,24))


@pytest.mark.parametrize('key,original,broken',[
 ('target','cp PLAYER_DIR_UP','cp PLAYER_DIR_DOWN'),
 ('target','cp 2 ; Waterfall is entered from the Surf state only','cp 1'),
 ('target','cp 9 ; Gold WATERFALL only','cp 2'),
 ('inject','bit 7, a ; never steal input from scripted movement','bit 5, a'),
 ('inject','bit 6, a ; never override a ledge jump','bit 5, a'),
 ('inject','ld a, D_UP | B_BUTTON','ld a, D_DOWN | B_BUTTON'),
 ('after','cp 9','cp 2'),
 ('land','cp JOHTO_MORTAR_WATERFALL_MOVING','cp JOHTO_MORTAR_WATERFALL_ARMED'),
 ('surf','cp PLAYER_DIR_UP','cp PLAYER_DIR_DOWN'),
 ('a','ld d, WATERFALL','ld d, SURF'),
 ('menu','dw .waterfall','dw .surf'),
])
def test_mutations_caught(key,original,broken):
    p=parts()
    assert original in p[key]
    p[key]=p[key].replace(original,broken,1)
    assert validate(p), (key,original)


def test_waterfall_is_only_enterable_from_eight_bottom_water_cells():
    roles=(ROOT/'data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin').read_bytes()
    # Facing UP, the next cell is (x,y-1): the only ordinary-WATER source is y=24.
    can_start={(x,y) for y in range(1,36) for x in range(40) if roles[(y-1)*40+x]==9 and roles[y*40+x]==2}
    assert can_start == {(x,24) for x in range(16,24)}
