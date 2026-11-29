"""REF-374C source fault injections; never modify files in the worktree."""
from pathlib import Path
from tools.rpp_version import replace_active_db
from tools.johto_smash_rock_additions_374c_audit import audit, ROUTE, TOWER, FIELD, VERSION, ROUTE_ROLES

ROOT = Path(__file__).resolve().parents[2]


def test_current_project_passes():
    assert not audit(ROOT)


def test_missing_route40_rock_detected():
    src = (ROOT / ROUTE).read_text()
    assert audit(ROOT, {ROUTE: src.replace('object SPRITE_SMASHABLE_ROCK, 13, 6,', 'object SPRITE_BOULDER, 13, 6,')})


def test_wrong_gold_coordinate_detected():
    src = (ROOT / TOWER).read_text()
    assert audit(ROOT, {TOWER: src.replace('SPRITE_SMASHABLE_ROCK, 16, 13,', 'SPRITE_SMASHABLE_ROCK, 15, 13,')})


def test_wrong_movement_type_detected():
    src = (ROOT / TOWER).read_text()
    assert audit(ROOT, {TOWER: src.replace('SMASHABLE_ROCK_MOVEMENT_BYTE_2', 'BOULDER_MOVEMENT_BYTE_2')})


def test_warp_count_mutation_detected():
    src = (ROOT / TOWER).read_text()
    assert audit(ROOT, {TOWER: src.replace('db 14 ; Gold order:', 'db 13 ; Gold order:')})


def test_rock_fallback_pointer_detected():
    src = (ROOT / ROUTE).read_text()
    assert audit(ROOT, {ROUTE: src.replace('dw JohtoRoute40SmashRockText374C', 'dw JohtoRoute40SignText')})


def test_common_quake_guard_removed_detected():
    src = (ROOT / FIELD).read_text()
    assert audit(ROOT, {FIELD: src.replace('call RockSmashPrepareVerticalMargins373O', 'nop ; bad no edge guard')})


def test_wrong_land_role_detected():
    roles = bytearray((ROOT / ROUTE_ROLES).read_bytes())
    roles[8 * 20 + 12] = 1
    assert audit(ROOT, {ROUTE_ROLES: bytes(roles)})


def test_bad_version_detected():
    src = (ROOT / VERSION).read_text()
    assert audit(ROOT, {VERSION: replace_active_db(src, 'db "REF-374B@"')})
