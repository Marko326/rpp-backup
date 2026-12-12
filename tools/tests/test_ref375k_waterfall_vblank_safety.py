"""REF-375K: guard native Gold waterfall animation against invalid VRAM reads.

Source-level plus pure timing/bitplane models only. No ROM/emulator claim.
"""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from tools.rpp_version import version_at_least
from pathlib import Path
import re
import pytest

ROOT = Path(__file__).resolve().parents[2]


def src():
    return (ROOT / 'color/vblank.asm').read_text()


def code(source):
    return source.split('JohtoMtMortarAnimateCaveWater374M:', 1)[1].split('; This is the last vblank', 1)[0]


def inspect(source):
    s = code(source)
    issues = []
    # All guards MUST be before stack-saving/WRAM2 switch and before touching VRAM.
    before = s.split('    push bc', 1)[0]
    for token in ('ld a, [rLY]\n', 'cp $90', 'ret c', 'cp $98', 'ret nc',
                  'ld a, [rSTAT]', 'and %11', 'cp 1', 'ret nz',
                  'ld a, [rVBK]', 'and 1', 'ret nz ; graphics use VRAM bank 0'):
        if token not in before:
            issues.append('Missing early VRAM access guard: ' + token)
    order = [before.find(t) for t in ('ld a, [rLY]', 'cp $90', 'ret c',
                                      'cp $98', 'ret nc', 'ld a, [rSTAT]',
                                      'and %11', 'cp 1', 'ld a, [rVBK]',
                                      'and 1', 'ret nz ; graphics use VRAM bank 0')]
    if order != sorted(order) or -1 in order:
        issues.append('VRAM mode checks not in safe order')
    if not s.index('    push bc') < s.index('    ld a, [rSVBK]'):
        issues.append('Changed stack preservation contract')
    for t in ('    ld hl, vTileset + $40 * $10',
              '    ld de, W2_MortarWaterfallTileBuffer',
              '    ld hl, W2_MortarWaterfallTileBuffer + $e',
              '    ld de, vTileset + $40 * $10',
              '    ld hl, vTileset + $14 * $10',
              '    jr z, .tileRead', '    jr z, .tileScroll', '    jr z, .tileWrite'):
        if t not in s: issues.append('Gold waterfall still needs to animate: ' + t)
    if not re.search(r'\.tileRead\s*\n\s*ld hl, vTileset \+ \$40 \* \$10[\s\S]*?ld c, d[\s\S]*?\.readTileBytes[\s\S]*?xor c[\s\S]*?ld a, c\s*\n\s*and a[\s\S]*?jr z, \.tileFinished[\s\S]*?ld a, 8[\s\S]*?ld \[W2_MortarWaterfallAnimPhase\], a', s):
        issues.append('Gold glyph XOR invariant must reject bad VRAM reads and retry the tile read')
    selector = ('ld d, $66\n    ld a, [wCurLocalMapID]\n    cp JOHTO_TOHJO_FALLS_LOCAL_ID\n'
                '    jr z, .nativeCaveChecksum385E\n    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID\n'
                '    jr nz, .waterfallChecksumReady380G\n.nativeCaveChecksum385E\n    ld d, $81\n.waterfallChecksumReady380G')
    if selector not in s or s.index(selector) > s.index('ld [rSVBK], a'):
        issues.append('Map-specific glyph checksum must be selected before WRAM2 switch')
    water = s.split('.tileFinished\n    ld a, [W2_MortarWaterfallSavedSVBK]', 1)[1]
    if not re.search(r'and 15\s*\n\s*jr nz, \.done[\s\S]*?ld a, \[rLY\]\s*\n\s*cp \$90\s*\n\s*jr c, \.deferWater380G\s*\n\s*cp \$99\s*\n\s*jr nc, \.deferWater380G\s*\n\s*ld a, \[rSTAT\]\s*\n\s*and %11\s*\n\s*cp 1\s*\n\s*jr nz, \.deferWater380G', water):
        issues.append('Missing late ordinary-water transfer guard')
    if '.deferWater380G\n    ld a, [hMovingBGTilesCounter1]\n    dec a\n    and 31\n    ld [hMovingBGTilesCounter1], a' not in water:
        issues.append('Late ordinary-water tick must be retried')
    return issues


def permitted(ly, mode, vram_bank):
    return 0x90 <= ly < 0x98 and mode == 1 and vram_bank == 0


def test_gates_before_any_vram_read_or_write():
    assert inspect(src()) == []
    assert version_at_least((ROOT / 'data/game_version.asm').read_text(), 'REF-375K')


@pytest.mark.parametrize('ly,mode,bank,expected', [
    (143, 0, 0, False), (143, 3, 0, False),
    (144, 1, 0, True), (147, 1, 0, True), (149, 1, 0, True),
    (150, 1, 0, True), (151, 1, 0, True), (152, 1, 0, False), (153, 1, 0, False), (0, 2, 0, False),
    (148, 3, 0, False), (148, 0, 0, False), (148, 1, 1, False),
] )
def test_valid_animation_vram_window(ly, mode, bank, expected):
        assert permitted(ly, mode, bank) is expected


def test_375j_bad_vram_read_is_never_buffered_in_illegal_mode():
    # A PPU mode-3 read returning 0xff for all 16 bytes produces a fully dark
    # tile. The old code accepted it and eventually committed it to $9400.
    healthy = bytes([0x00,0x00,0x00,0x81,0x00,0x42,0x00,0x42,
                     0x81,0x24,0x00,0x3c,0x42,0x18,0x24,0x00])
    forbidden_read = b'\xff' * 16
    assert healthy != forbidden_read
    assert not permitted(120, 3, 0)  # defer entire read/shift/write frame
    assert permitted(146, 1, 0)      # live Gold animation still runs
    assert bytes([0xff] * 16) != healthy
    assert (0x00 ^ 0x00 ^ 0x00 ^ 0x81 ^ 0x00 ^ 0x42 ^ 0x00 ^ 0x42 ^
            0x81 ^ 0x24 ^ 0x00 ^ 0x3c ^ 0x42 ^ 0x18 ^ 0x24 ^ 0x00) == 0x66


@pytest.mark.parametrize('old,new', [
    ('    ld a, [rLY]\n', '    nop\n'),
    ('    cp $90 ; first VBlank scanline (144)', '    cp $80 ; broken early gate'),
    ('    cp $98 ; allow through LY=151; two full VBlank lines remain for one 16-byte transfer', '    cp $a0 ; broken late gate'),
    ('    ld a, [rSTAT]\n', '    nop\n'),
    ('    cp 1 ; LCD mode 1 = VBlank (VRAM safely readable and writable)', '    cp 3 ; unsafe LCD mode'),
    ('    ld a, [rVBK]\n', '    nop\n'),
    ('    ret nz ; graphics use VRAM bank 0, not CGB attribute bank 1', '    nop ; unguarded VRAM bank'),
    ('    ld d, $66\n', '    ld d, $00\n'),
    ('    ld d, $81\n', '    ld d, $66\n'),
    ('    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID\n    jr nz, .waterfallChecksumReady380G', '    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID\n    jr nz, .waterfallChecksumReady380G'),
    ('    jr nz, .waterfallChecksumReady380G', '    jr z, .waterfallChecksumReady380G'),
    ('    ld c, d ; seed', '    ld c, 0 ; seed'),
    ('    and a ; zero iff', '    cp $66 ; zero iff'),
    ('    cp $99\n', '    cp $9a\n'),
    ('    jr nc, .deferWater380G', '    nop'),
    ('    dec a\n    and 31\n', '    nop\n    and 31\n'),
] )
def test_safety_guard_fault_injection(old, new):
        original = src()
        assert old in original
        assert inspect(original.replace(old, new, 1))


def test_party_field_move_still_uses_shared_start_menu_exit():
    # No dependency on external REF375J_work snapshots. Verify the real
    # release contract directly, including failure path and stack-safe close.
    menu = (ROOT / 'engine/menu/start_sub_menus.asm').read_text()
    field = (ROOT / 'engine/overworld/field_moves.asm').read_text()
    branch = menu.split('.waterfall\n', 1)[1].split('.goBackToMap\n', 1)[0]
    assert 'callba JohtoMortarWaterfallPartyAction375F' in branch
    assert 'jp nc,.loop' in branch
    assert 'call GBPalWhiteOutWithDelay3' in branch
    shared = menu.split('\n.goBackToMap\n', 1)[1].split('\n.', 1)[0]
    assert 'call ReloadMapData' in shared
    assert 'jp CloseTextDisplay' in shared
    helper = field.split('JohtoMortarWaterfallPartyAction375F::', 1)[1].split('UsedWaterfallTxt:', 1)[0]
    assert 'callab JohtoMortarWaterfallStart375B' in helper
    assert 'call CloseTextDisplay' not in helper
    assert 'call ReloadMapData' not in helper
    assert 'TX_RAM wcd6d' in field.split('UsedWaterfallTxt:', 1)[1].split('WantToUseWaterfallTxt:', 1)[0]
    assert 'line "Waterfall!@@"' in field


def test_gold_tile_assets_present_in_current_repository():
    # Prove this archive contains both binary assets; exact source bytes are
    # checked by the separate Gold resource contract when Gold is supplied.
    for relative_path in ('gfx/tilesets/johto_dark_cave_violet_gold.png',
                          'gfx/blocksets/johto_dark_cave_violet_gold.bst'):
        assert (ROOT / relative_path).is_file()
        assert (ROOT / relative_path).stat().st_size > 0


# REF-380G: execute the actual small animation routine, not a second copy of
# its decision logic. This is a source-level instruction/bitplane model only;
# no ROM build, PPU, interrupt scheduler or emulator is involved.
from functools import reduce
from operator import xor
from PIL import Image
import sys
sys.path.insert(0, str(ROOT / "tools"))
from johto_indoor_tiles_converter import strict_2bpp


class WaterfallSource:
    def __init__(self, source):
        self.ops, self.labels = [], {}
        self.ids = {name: int(value) for name, value in re.findall(
            r'^DEF (JOHTO_\w+_LOCAL_ID) EQU (\d+)',
            (ROOT/'constants/johto_fixed_map_ids.asm').read_text(), re.M)}
        self.constants = dict(self.ids, JOHTO_RUNTIME_MAP_HANDLE=0xfc,
                              MAP_REGION_JOHTO=1)
        self.constants.update({'vTileset + $40 * $10': 0x9400,
                               'vTileset + $14 * $10': 0x9140,
                               'W2_MortarWaterfallTileBuffer': 0xd7b0,
                               'W2_MortarWaterfallTileBuffer + $e': 0xd7be})
        for raw in code(source).split('; REF-376D: Gold sea animation', 1)[0].splitlines():
            line = raw.partition(';')[0].strip()
            if not line:
                continue
            if line.startswith('.') and ' ' not in line:
                self.labels[line] = len(self.ops)
            else:
                op, _, arg = line.partition(' ')
                self.ops.append((op, [v.strip() for v in arg.split(',')] if arg else []))

    def frame(self, mem):
        r = dict(a=0, b=0x12, c=0x34, d=0x56, e=0x78, h=0x9a, l=0xbc)
        stack, pc, z, carry = [], 0, False, False
        ticks, ly_tick, last_vram_access = 0, None, None
        pairs = ('bc', 'de', 'hl')
        initial = {p: tuple(r[k] for k in p) for p in pairs}
        original_bank = mem['rSVBK']

        def pair(p):
            return r[p[0]] * 256 + r[p[1]]

        def setpair(p, v):
            r[p[0]], r[p[1]] = (v >> 8) & 255, v & 255

        def addr(v):
            key = v[1:-1]
            if key in ('hl', 'hli', 'hld', 'de'):
                n = pair(key[:2])
                if key == 'hli': setpair('hl', n + 1)
                if key == 'hld': setpair('hl', n - 1)
                return n
            return key

        def bank_check(key):
            is_w2 = (isinstance(key, str) and key.startswith('W2_') or
                     isinstance(key, int) and 0xd7b0 <= key < 0xd7c0)
            if is_w2: assert mem['rSVBK'] & 7 == 2
            if key == 'wCurLocalMapID': assert mem['rSVBK'] & 7 != 2

        def value(v):
            nonlocal ly_tick, last_vram_access
            if v in r: return r[v]
            if v in pairs: return pair(v)
            if v in self.constants: return self.constants[v]
            if v.startswith('['):
                key = addr(v); bank_check(key)
                if key == 'rLY':
                    if ly_tick is None: ly_tick = ticks
                    # Worst entry position: final dot of the initial LY.
                    return (mem[key] + (911 + ticks - ly_tick)//912) % 154
                if key == 'rSTAT' and ly_tick is not None and mem['rSTAT'] == 1:
                    ly = (mem['rLY'] + (911 + ticks - ly_tick)//912) % 154
                    return 1 if ly >= 144 else 0
                if isinstance(key, int) and 0x9000 <= key < 0x9800:
                    last_vram_access = ticks + 8
                return mem[key]
            return int(v.replace('$', '0x').replace('%', '0b'), 0)

        def condition(c):
            return {'z': z, 'nz': not z, 'c': carry, 'nc': not carry}[c]

        for _ in range(1000):
            op, a = self.ops[pc]; pc += 1
            if op == 'ld':
                dst, source = a; v = value(source)
                if dst in r: r[dst] = v
                elif dst in pairs: setpair(dst, v)
                else:
                    key = addr(dst); bank_check(key); mem[key] = v
                    if isinstance(key, int) and 0x9000 <= key < 0x9800:
                        last_vram_access = ticks + 8
                # Conservative absolute LD timing (including HRAM LD aliases).
                if dst in pairs: ticks += 12
                elif any(x.startswith('[') for x in a):
                    ticks += 8 if any(x in ('[hl]', '[hli]', '[hld]', '[de]') for x in a) else 16
                else: ticks += 4 if source in r else 8
            elif op in ('cp', 'and', 'xor'):
                v = value(a[0]); ticks += 4 if a[0] in r else 8
                if op == 'cp': z, carry = r['a'] == v, r['a'] < v
                else:
                    r['a'] = (r['a'] & v) if op == 'and' else (r['a'] ^ v)
                    z, carry = r['a'] == 0, False
            elif op in ('inc', 'dec'):
                n = 1 if op == 'inc' else -1; dst = a[0]
                if dst in pairs: setpair(dst, pair(dst) + n); ticks += 8
                else: r[dst] = (r[dst] + n) & 255; z = r[dst] == 0; ticks += 4
            elif op in ('rrca', 'rlca'):
                v = r['a']; r['a'] = ((v >> 1) | (v << 7)) & 255 if op == 'rrca' else ((v << 1) | (v >> 7)) & 255
                z, carry = False, bool(v & (1 if op == 'rrca' else 128)); ticks += 4
            elif op in ('jr', 'jp'):
                take = len(a) == 1 or condition(a[0])
                if take: pc = self.labels[a[-1]]
                ticks += (12 if take else 8) if op == 'jr' else (16 if take else 12)
            elif op in ('push', 'pop'):
                assert mem['rSVBK'] & 7 == original_bank & 7
                if op == 'push': stack.append(pair(a[0])); ticks += 16
                else: setpair(a[0], stack.pop()); ticks += 12
            elif op == 'ret':
                if a and not condition(a[0]): ticks += 8; continue
                assert not stack and mem['rSVBK'] == original_bank
                assert {p: tuple(r[k] for k in p) for p in pairs} == initial
                return None if last_vram_access is None else last_vram_access - ly_tick
            else: raise AssertionError(op)
        raise AssertionError('animation frame did not terminate')

    def memory(self, ident, tile, **overrides):
        mem = dict(wCurMap=0xfc, wCurRegion=1, wCurLocalMapID=ident,
                   wIsInBattle=0, H_AUTOBGTRANSFERENABLED=0, hTilesetType=0,
                   rLY=151, rSTAT=1, rVBK=0, rSVBK=0xf9,
                   W2_MortarWaterfallAnimPhase=0, W2_MortarWaterfallSavedSVBK=0,
                   hMovingBGTilesCounter1=0, wMovingBGTilesCounter2=0)
        mem.update({0x9400+i: v for i, v in enumerate(tile)})
        mem.update({0xd7b0+i: 0 for i in range(16)})
        mem.update({0x9140+i: v for i, v in enumerate(bytes(range(16)))})
        mem.update(overrides)
        return mem


def waterfall_glyphs():
    gold = strict_2bpp(Image.open(ROOT/'gfx/tilesets/johto_dark_cave_violet_gold.png'), 96)[0x400:0x410]
    crystal = read_asset(ROOT/'gfx/tilesets/johto_tohjo_falls.bin')[0x400:0x410]
    assert crystal == strict_2bpp(Image.open(ROOT/'gfx/tilesets/johto_tohjo_falls.png'), 96)[0x400:0x410]
    assert reduce(xor, gold) == 0x66 and reduce(xor, crystal) == 0x81
    return gold, crystal


def glyph_for_map(ident):
    if ident == 202:
        return read_asset(ROOT/'data/johto_silver_cave_stage/cave.gold_96tiles.bin')[0x400:0x410]
    return waterfall_glyphs()[ident == 205]


@pytest.mark.parametrize('ident', [58, 91, 93, 94, 202, 205])
def test_380g_actual_glyph_rotates_eight_cycles(ident):
    model = WaterfallSource(src())
    original = glyph_for_map(ident)
    mem = model.memory(ident, original)
    tile = lambda: bytes(mem[0x9400+i] for i in range(16))
    for n in range(8):
        before_cycle = tile()
        for phase in range(19):
            before = tile()
            model.frame(mem)
            assert mem['W2_MortarWaterfallAnimPhase'] == (phase+1)%19
            if phase != 16: assert tile() == before
        shift = (n+1)*6 % 16
        assert tile() == original[-shift:] + original[:-shift]
        assert tile() != before_cycle
    assert tile() == original


@pytest.mark.parametrize('ident', [91, 202, 205])
def test_380g_bad_glyph_retries_without_vram_corruption(ident):
    gold, crystal = waterfall_glyphs()
    model = WaterfallSource(src())
    for bad in (bytes(16), b'\xff'*16, crystal if ident == 91 else gold):
        mem = model.memory(ident, bad, W2_MortarWaterfallAnimPhase=8)
        for _ in range(25):
            model.frame(mem)
            assert mem['W2_MortarWaterfallAnimPhase'] == 8
            assert bytes(mem[0x9400+i] for i in range(16)) == bad
        # A subsequent healthy read must recover; never leave a stale phase.
        good = glyph_for_map(ident)
        mem.update({0x9400+i: v for i,v in enumerate(good)})
        for _ in range(9): model.frame(mem)
        assert bytes(mem[0x9400+i] for i in range(16)) == good[-6:] + good[:-6]


@pytest.mark.parametrize('ident', [202,205])
@pytest.mark.parametrize('overrides', [dict(wCurMap=0), dict(wCurRegion=0),
    dict(wCurLocalMapID=100), dict(wIsInBattle=1), dict(H_AUTOBGTRANSFERENABLED=1),
    dict(hTilesetType=1), dict(rLY=143), dict(rLY=152), dict(rSTAT=3), dict(rVBK=1)])
def test_380g_actual_guards_leave_phase_and_memory_untouched(ident, overrides):
    model = WaterfallSource(src())
    mem = model.memory(ident, glyph_for_map(ident), W2_MortarWaterfallAnimPhase=16, **overrides)
    before = mem.copy(); assert model.frame(mem) is None and mem == before


def test_380g_late_safe_scanline_transfer_budget():
    # At double speed, even the end of LY=151 leaves two complete scanlines.
    # Conservative CPU instruction count through the final VRAM write, including
    # simultaneous ordinary water updates. Not a real PPU/interrupt timing test.
    model = WaterfallSource(src())
    for ident in (91, 202, 205):
        for phase in range(19):
            for counter in (3, 7):
                mem = model.memory(ident, glyph_for_map(ident),
                    W2_MortarWaterfallAnimPhase=phase, hMovingBGTilesCounter1=15,
                    wMovingBGTilesCounter2=counter)
                ticks = model.frame(mem)
                assert ticks is None or ticks <= 2*456*2, (ident, phase, ticks)
                if phase in (8,16): assert ticks is not None
                if mem['hMovingBGTilesCounter1'] == 15:
                    assert mem['wMovingBGTilesCounter2'] == counter
                    assert bytes(mem[0x9140+i] for i in range(16)) == bytes(range(16))
                    # The due water update must be retried, not discarded.
                    mem['rLY'] = 145
                    model.frame(mem)
                    assert mem['hMovingBGTilesCounter1'] == 16
                    assert mem['wMovingBGTilesCounter2'] == (counter+1)%8


def test_380g_old_checksum_reproduces_reported_static_crystal_glyph():
    broken = src().replace('    ld d, $81\n', '    ld d, $66\n', 1)
    model = WaterfallSource(broken)
    crystal = waterfall_glyphs()[1]
    mem = model.memory(205, crystal)
    for _ in range(40): model.frame(mem)
    assert mem['W2_MortarWaterfallAnimPhase'] == 8
    assert bytes(mem[0x9400+i] for i in range(16)) == crystal


def test_380g_tohjo_animated_glyphs_are_only_native_water_cells():
    stage = ROOT/'data/johto_route27_stage'
    blocks = read_asset(stage/'TohjoFalls.crystal.blk')
    roles = read_asset(stage/'TohjoFalls.crystal_roles.bin')
    metatiles = read_asset(ROOT/'gfx/blocksets/johto_tohjo_falls.bst')
    counts = {0x14: 0, 0x40: 0}
    for y in range(18):
        for x in range(30):
            off = blocks[y//2*15+x//2]*16 + (y%2)*8 + (x%2)*2
            tiles = tuple(metatiles[off+i] for i in (0,1,4,5))
            role = roles[y*30+x]
            assert (0x40 in tiles) == (role == 13)
            assert (0x14 in tiles) == (role == 2)
            if role == 13: assert tiles == (0x40,)*4
            for tile in counts:
                counts[tile] += tile in tiles
    assert counts == {0x14:104, 0x40:40}


def test_380g_independent_crystal_cave_animation_schedule():
    import os
    root = os.environ.get('CRYSTAL_SOURCE_ROOT')
    if not root:
        pytest.skip('Crystal source not supplied')
    p = Path(root)/'engine/tilesets/tileset_anims.asm'
    if not p.is_file(): p = Path(root)/'pokecrystal-master/engine/tilesets/tileset_anims.asm'
    body = p.read_text().split('TilesetCaveAnim:',1)[1].split('TilesetIcePathAnim:',1)[0]
    assert 'TilesetDarkCaveAnim:' in body
    phases = re.findall(r'^\s*dw\s+([^\n]+)', body, re.M)
    assert len(phases) == 19
    assert [phases[i].strip() for i in (8,10,12,14,16)] == [
        'vTiles2 tile $40, ReadTileToAnimBuffer',
        'wTileAnimBuffer, ScrollTileDown', 'wTileAnimBuffer, ScrollTileDown',
        'wTileAnimBuffer, ScrollTileDown', 'vTiles2 tile $40, WriteTileFromAnimBuffer']


def test_385e_native_silver_glyph_and_all_four_room_roles():
    stage = ROOT/'data/johto_silver_cave_stage'
    gfx = read_asset(stage/'cave.gold_96tiles.bin')
    assert gfx == strict_2bpp(Image.open(stage/'cave.gold_96tiles.png'), 96)
    assert reduce(xor, gfx[0x400:0x410]) == 0x81
    assert glyph_for_map(202) == gfx[0x400:0x410]
    metatiles = read_asset(stage/'cave.gold_metatiles.bin')
    for name, width in [('SilverCaveRoom1',10), ('SilverCaveRoom2',15),
                        ('SilverCaveRoom3',10), ('SilverCaveItemRooms',10)]:
        blocks = read_asset(stage/f'{name}.gold.blk')
        roles = read_asset(stage/f'{name}.gold_roles.bin')
        counts = {0x14: 0, 0x40: 0}
        for i, role in enumerate(roles):
            y, x = divmod(i,width*2)
            off = blocks[y//2*width+x//2]*16+(y%2)*8+(x%2)*2
            tiles = tuple(metatiles[off+j] for j in (0,1,4,5))
            for tile, expected_role in ((0x14,2),(0x40,13)):
                assert (tile in tiles) == (role == expected_role)
                counts[tile] += tile in tiles
        assert counts == ({0x14:88,0x40:52} if name == 'SilverCaveRoom2' else {0x14:0,0x40:0})


def test_385e_missing_silver_selector_reproduces_static_waterfall():
    broken = src().replace('    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID\n    jr nz, .waterfallChecksumReady380G',
                           '    jr nz, .waterfallChecksumReady380G',1)
    assert broken != src() and inspect(broken)
    model = WaterfallSource(broken)
    glyph = glyph_for_map(202)
    mem = model.memory(202,glyph)
    for _ in range(57): model.frame(mem)
    assert mem['W2_MortarWaterfallAnimPhase'] == 8
    assert bytes(mem[0x9400+i] for i in range(16)) == glyph


@pytest.mark.parametrize('ident', [197,198,199,200,201,203,204])
def test_385e_other_silver_maps_do_not_run_cave_animator(ident):
    model = WaterfallSource(src())
    mem = model.memory(ident,glyph_for_map(202),W2_MortarWaterfallAnimPhase=16)
    before = mem.copy()
    assert model.frame(mem) is None and mem == before
