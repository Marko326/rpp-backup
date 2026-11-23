"""REF-374I Gold hop / ICE handoff + deliberately broken source negative tests."""
from pathlib import Path
from tools.johto_ice_path_ledge_slide_374i_audit import audit

ROOT = Path(__file__).resolve().parents[2]
SLIDE = 'engine/johto_ice_path_slide_368f.asm'
ANIM = 'engine/overworld/player_animations.asm'
LEDGES = 'engine/overworld/ledges.asm'


def mutate(path, old, new, message):
    src = (ROOT / path).read_text(encoding='utf-8')
    assert old in src, (path, old)
    failures = audit(ROOT, {path: src.replace(old, new, 1)})
    assert any(message in err for err in failures), failures


def test_all_ten_gold_ledge_landings_and_ice_continuation():
    assert audit(ROOT) == []


def test_handoff_must_exist():
    mutate(ANIM, 'callab JohtoIcePathArmAfterLedge374I',
           '; removed pending jump hook', 'post-ledge hook must execute')


def test_handoff_must_not_start_before_simulated_queue_clears():
    src = (ROOT / ANIM).read_text()
    anchor = '\tld [wJoyIgnore], a\n\t; REF-374I:'
    assert anchor in src
    modified = src.replace(anchor,
                           '\tcallab JohtoIcePathArmAfterLedge374I\n\tld [wJoyIgnore], a\n\t; REF-374I:', 1)
    modified = modified.replace('\tcallab JohtoIcePathArmAfterLedge374I\n\tret', '\tret', 1)
    failures = audit(ROOT, {ANIM: modified})
    assert any('post-ledge hook must' in e for e in failures)


def test_cannot_allow_every_johto_map():
    mutate(SLIDE, 'cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\n    ret nz',
           'cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\n    nop',
           'handoff map/region/floor isolation')


def test_cannot_auto_slide_outside_johto():
    mutate(SLIDE, 'cp MAP_REGION_JOHTO\n    ret nz',
           'cp MAP_REGION_JOHTO\n    nop', 'handoff map/region/floor isolation')


def test_no_rightward_ice_hop_permitted():
    mutate(SLIDE, 'cp PLAYER_DIR_DOWN\n    ret nz',
           'cp PLAYER_DIR_RIGHT\n    ret nz', 'handoff only supports Gold')


def test_must_check_landing_is_ice():
    mutate(SLIDE, '    push af ; farcall\'s restored ROM bank overwrites A, not Z\n    call JohtoIcePathPlayerOnIce368F',
           '    push af ; farcall\'s restored ROM bank overwrites A, not Z\n    nop', 'only ICE landing can arm')


def test_must_preserve_direction_across_farcall():
    mutate(SLIDE, '    push af ; farcall\'s restored ROM bank',
           '    nop ; farcall\'s restored ROM bank', 'only ICE landing can arm')


def test_must_not_read_new_joypad_instead_of_last_jumping_heading():
    mutate(SLIDE, 'ld a, [wPlayerMovingDirection]\n    cp PLAYER_DIR_LEFT',
           'ld a, [hJoyHeld]\n    cp PLAYER_DIR_LEFT',
           'handoff must use original completed jump direction')


def test_no_direct_coordinate_teleport():
    mutate(SLIDE, '    push af ; farcall\'s restored ROM bank',
           '    ld [wXCoord], a\n    push af ; farcall\'s restored ROM bank',
           'handoff must never move player')


def test_b2f_gold_hop_table_must_not_change():
    mutate(LEDGES, 'db 5, 8, PLAYER_DIR_LEFT', 'db 5, 8, PLAYER_DIR_DOWN',
           'Gold ledge table')


def test_1f_gold_hop_table_must_not_change():
    mutate(LEDGES, 'db 35, 16, PLAYER_DIR_LEFT', 'db 35, 16, PLAYER_DIR_RIGHT',
           'Gold ledge table')


def test_every_hop_landing_and_next_ice_tile_required():
    p = 'data/johto_ice_path_stage/IcePathB2FBlackthornSide.roles.bin'
    data = bytearray((ROOT / p).read_bytes())
    assert data[10*10+5] == 2
    data[10*10+5] = 0
    assert any('post-ledge landing' in e for e in audit(ROOT, {p: bytes(data)}))
    q = 'data/johto_ice_path_stage/IcePath1F.roles.bin'
    data = bytearray((ROOT / q).read_bytes())
    assert data[19*40+35] == 2
    data[19*40+35] = 0
    assert any('first glide cell' in e for e in audit(ROOT, {q: bytes(data)}))


def test_collision_must_still_disarm():
    mutate('home/overworld.asm', 'ld [wIcePathSlideHeading], a\n\t;ld a,[wChannelSoundIDs',
           'nop\n\t;ld a,[wChannelSoundIDs', 'forced ICE steps must retain normal collision')
