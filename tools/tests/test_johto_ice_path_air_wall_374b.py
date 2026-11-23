"""REF-374B B2F Blackthorn air-wall negative regression checks."""
from pathlib import Path
from tools.johto_ice_path_air_wall_374b_audit import audit, ASM

ROOT=Path(__file__).resolve().parents[2]


def mutate(path, old, new, needle):
    source=(ROOT/path).read_text()
    assert old in source,(path,old)
    findings=audit(ROOT,{path:source.replace(old,new,1)})
    assert any(needle in finding for finding in findings),findings


def test_five_floor_gold_terrain_and_blackthorn_walkable_ledge():
    assert audit(ROOT)==[]


def test_no_renewed_hop_right_invisible_wall():
    mutate(ASM,'jr nz, .target\n    ld a, [wPlayerDirection]',
           'jr z, .target\n    ld a, [wPlayerDirection]',
           'B2F HOP source must allow')


def test_gold_up_wall_must_still_block_north():
    mutate(ASM,'cp PLAYER_DIR_UP\n    ret z',
           'cp PLAYER_DIR_RIGHT\n    ret z',
           'B2F HOP source must allow')


def test_original_ledges_still_present():
    mutate('engine/overworld/ledges.asm',
           'db 5, 8, PLAYER_DIR_LEFT', 'db 5, 8, PLAYER_DIR_RIGHT',
           'B2F legitimate Gold jump direction lost')


def test_gold_source_roles_cannot_be_relabelled():
    path='data/johto_ice_path_stage/IcePathB2FBlackthornSide.roles.bin'
    data=(ROOT/path).read_bytes()
    bad=bytearray(data);bad[8*10+5]=1
    findings=audit(ROOT,{path:bytes(bad)})
    assert any('Gold collision role grid mismatch' in finding for finding in findings),findings


def test_map_block_wall_visual_must_not_diverge():
    path='maps/johto_ice_path_stage/IcePathB2FBlackthornSide.runtime.blk'
    data=(ROOT/path).read_bytes()
    bad=bytearray(data);bad[0] ^= 1
    findings=audit(ROOT,{path:bytes(bad)})
    assert any('Gold/live map block bytes diverged' in finding for finding in findings),findings
