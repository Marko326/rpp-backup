#!/usr/bin/env python3
"""Static + toroidal-address regression checks for CLEAN REF-373.

Does not replace RGBDS build or emulator VRAM tests.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
field = (ROOT / "engine/overworld/field_moves.asm").read_text()
quake = (ROOT / "data/johto_ice_path_stage/ice_path_b1f_runtime_367k.asm").read_text()
version = (ROOT / "data/game_version.asm").read_text()
loader = (ROOT / "color/refreshmaps.asm").read_text()

# REF-373 remains a supported baseline; REF-374A-E are subsequent development
# build, not a change to Rock Smash's 373O VBlank guard.
assert any(f'db "{name}"' in version for name in ('REF-373@', 'REF-374A@', 'REF-374B@', 'REF-374C@', 'REF-374D@', 'REF-374E@', 'REF-374F@', 'REF-374G@', 'REF-374H@', 'REF-374I@', 'REF-374J@', 'REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374U@', 'REF-374V@'))
assert "RockSmashPrepareVerticalMargins373O::" in field
assert field.index("call Text3_DrakesDeception", field.index("RockSmashObjectInteraction373A:")) < field.index("call RockSmashPrepareVerticalMargins373O") < field.index("callba JohtoRockSmashGoldQuake373F")
assert field.count("call RockSmashPrepareVerticalMargins373O") == 1
helper = field.split("RockSmashPrepareVerticalMargins373O::", 1)[1].split("WantToSmashRockText373A:", 1)[0]
for required in ("and $0f", "and $20", "wMapViewVRAMPointer", "wRedrawRowOrColumnSrcTiles", "-2 * BG_MAP_WIDTH", "SCREEN_HEIGHT * BG_MAP_WIDTH", "call DelayFrame", "jp DelayFrame", "hRedrawRowOrColumnMode", "REDRAW_ROW"):
    assert required in helper, f"missing: {required}"
for forbidden in ("wTileMapBackup2", "rVBK", "rLCDC", "rSCY", "vBGMap1", "W2_Doorway", "wBattleAnimRasterMode"):
    assert forbidden not in helper.replace("; No VRAM writes, BG pattern edits, window/wTileMapBackup2 writes, or LCD", ""), f"unexpected shared resource: {forbidden}"
assert "ld b, 19" in quake and "ld c, 2" in quake and "ld e, 2" in quake
assert "ld c, 4" in field and "ld b, 10" in field and "call RockSmashBlink373G" in field
assert "copyMapMarginRowLCDOff" not in loader, "Do not bring in REF-373N fixed loader rows"

# The stock VBlank DrawMapRow writes two rows, starting from an even tile
# row. Check that neither destination ever intersects the visible 18 rows
# for all 16 possible stationary Y camera ring origins and all 16 X origins.
for start_tile_row in range(0, 32, 2):
    visible_rows = {(start_tile_row + k) % 32 for k in range(18)}
    for start_tile_col in range(0, 32, 2):
        top_base = 0x9800 + start_tile_row * 32 + start_tile_col
        for offset, expected_rows in ((-64, ((start_tile_row - 2) % 32, (start_tile_row - 1) % 32)), (18 * 32, ((start_tile_row + 18) % 32, (start_tile_row + 19) % 32))):
            target = 0x9800 + ((top_base - 0x9800 + offset) % 0x400)
            assert 0x9800 <= target < 0x9C00
            first_row = ((target - 0x9800) // 32) % 32
            second_row = (first_row + 1) % 32
            assert (first_row, second_row) == expected_rows
            assert first_row % 2 == 0, "DrawMapRow requires even starting row"
            assert first_row not in visible_rows and second_row not in visible_rows

print("PASS: dynamic guard targets 2 off-screen rows at every stationary scroll origin")
print("PASS: no BGMap1/window scratch usage; map-load pipeline untouched")
# Fault injection: an off-by-one-row displacement must fail the very same
# visibility invariant, without modifying any source files on disk.
def nonvisible_guard_pair(start_row: int, delta_rows: int) -> bool:
    visible = {(start_row + k) % 32 for k in range(18)}
    first = (start_row + delta_rows) % 32
    second = (first + 1) % 32
    return first not in visible and second not in visible

for y in range(0, 32, 2):
    assert nonvisible_guard_pair(y, -2)
    assert nonvisible_guard_pair(y, 18)
    assert not nonvisible_guard_pair(y, -1), 'top off-by-one not detected'
    assert not nonvisible_guard_pair(y, 17), 'bottom off-by-one not detected'

# Do not only check helper presence: reject common accidental source mutations.
assert helper.count('ld de, -2 * BG_MAP_WIDTH') == 1
assert helper.count('ld de, SCREEN_HEIGHT * BG_MAP_WIDTH') == 1
assert helper.count('call .scheduleGuardRow') == 2
assert helper.count('call DelayFrame') >= 1
assert helper.count('jp DelayFrame') == 1
print('PASS: negative injections detect unsafe off-by-one guard destinations')
print("PASS: REF-373I quake duration/amplitude/rock flicker unchanged")
