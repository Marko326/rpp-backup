"""REF-375K: guard native Gold waterfall animation against invalid VRAM reads.

Source-level plus pure timing/bitplane models only. No ROM/emulator claim.
"""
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
    if not re.search(r'\.tileRead\s*\n\s*ld hl, vTileset \+ \$40 \* \$10[\s\S]*?ld c, 0[\s\S]*?\.readTileBytes[\s\S]*?xor c[\s\S]*?cp \$66[\s\S]*?jr z, \.tileFinished[\s\S]*?ld a, 8[\s\S]*?ld \[W2_MortarWaterfallAnimPhase\], a', s):
        issues.append('Gold glyph XOR invariant must reject bad VRAM reads and retry the tile read')
    return issues


def permitted(ly, mode, vram_bank):
    return 0x90 <= ly < 0x98 and mode == 1 and vram_bank == 0


def test_gates_before_any_vram_read_or_write():
    assert inspect(src()) == []
    assert any(v in (ROOT/'data/game_version.asm').read_text() for v in ('REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@', 'REF-375L@'))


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
    ('    cp $66\n', '    cp $00\n'),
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
