"""REF-374N: Gold inside 1F activation and fault-injection review."""
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('mortar374n',ROOT/'tools/johto_mount_mortar_inside_374n_audit.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def test_new_map_registered_safely():
    assert not m.audit(ROOT)

def test_four_bidirectional_gold_warps():
    assert not m.audit(ROOT)

def test_gold_inside_source_roles():
    assert not m.audit(ROOT)

def test_fault_injection():
    changes=[
        ('engine/johto_pilot_runtime.asm', 'johto_map_profile 0, 32, MUSIC_DUNGEON2, 0 ; slot71', 'johto_map_profile 1, 32, MUSIC_DUNGEON2, 0 ; slot71'),
        ('engine/johto_pilot_runtime.asm', 'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID, 4, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID', 'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID, 3, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID'),
        ('data/johto_mount_mortar_stage/mount_mortar_1f_inside_runtime.asm', 'db 19, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #5 -> B1F #1','db $ff, $ff, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #5 B1F not active'),
        ('data/johto_mount_mortar_stage/mount_mortar_1f_outside_runtime.asm', 'db 29, 17, 1, JOHTO_REGISTERED_WARP_SELECTOR','db 29, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR'),
        ('data/johto_mount_mortar_stage/mount_mortar_1f_inside_runtime.asm', 'cp 8 ; LADDER: only Gold #3/#4 return ladders are active.', 'cp 7 ; any cave allowed'),
        ('engine/overworld/ledges.asm', 'jp z, .mortarInsideGuard374N', 'jp z, .icePath1F368D'),
        ('engine/johto_pilot_runtime.asm', 'callab JohtoMtMortarInsideCarpetStand374N', 'ld e, 0'),
        ('engine/johto_pilot_runtime.asm', 'jp z, JohtoMtMortarInsideDownCarpetGateway374N', 'jp z, JohtoMtMortarInsideDownCarpet374N'),
        ('engine/johto_land_collision_gateway.asm', 'callab JohtoMtMortarInsideLandDecision374N', 'callab JohtoDarkCaveLandDecision'),
        ('engine/overworld/map_name_sign.asm','cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FInside', 'cp JOHTO_ROUTE_42_LOCAL_ID\n    jp z, .johtoMtMortar1FInside'),
    ]
    for path, before, after in changes:
        v=(ROOT/path).read_text()
        assert before in v,path
        changed=v.replace(before,after,1)
        assert m.audit(ROOT,{path:changed}),path

def test_bad_gold_role_byte_rejected():
    p='data/johto_mount_mortar_stage/MountMortar1FInside.gold_roles.bin'
    v=bytearray((ROOT/p).read_bytes());v[0]=9 if v[0]!=9 else 1
    assert m.audit(ROOT,{p:bytes(v)})
