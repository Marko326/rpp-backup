"""R2 Mount Mortar outside map source/role/Warp contract and negative probes."""
from pathlib import Path
import importlib.util

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('mortar374l',ROOT/'tools/johto_mount_mortar_stage_374l_audit.py')
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def check(overrides=None):return mod.audit(ROOT,overrides=overrides)

def test_route42_three_cave_mouths_and_returns():
    assert not check(),check()

def test_mount_mortar_new_map_review():
    assert not check(),check()

def test_fault_injection_rejects_wrong_route_coordinate():
    p='data/johto_east_runtime.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('db 5, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR',
                               'db 5, 11, 0, JOHTO_REGISTERED_WARP_SELECTOR',1)})

def test_fault_injection_rejects_direct_cross_bank_jump():
    p='engine/johto_pilot_runtime.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('jp z, JohtoMtMortarOutsideDownCarpetGateway374L',
                                'jp z, JohtoMtMortarOutsideDownCarpet374L',1)})

def test_fault_injection_rejects_unlisted_internal_stairs():
    p='data/johto_mount_mortar_stage/mount_mortar_1f_outside_runtime.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('db 9 ; preserve all Gold #1-#9 ordinal slots',
                                'db 10 ; preserve all Gold #1-#9 ordinal slots',1)})

def test_fault_injection_rejects_outdoor_fly():
    p='engine/johto_pilot_runtime.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('johto_map_profile 0, 32, MUSIC_DUNGEON2, 0 ; slot70',
                                'johto_map_profile 1, 32, MUSIC_DUNGEON2, 0 ; slot70',1)})

def test_fault_injection_rejects_waterfall_as_surf_water():
    p='data/johto_mount_mortar_stage/mount_mortar_1f_outside_runtime.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('cp 2 ; WATER: only while surfing',
                                'cp 9 ; WATER: only while surfing',1)})

def test_fault_injection_rejects_surf_missing_bank_probe():
    p='engine/johto_violet_field_skills.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('callab JohtoMtMortarOutsideWaterAhead374L',
                                'callab JohtoDarkCaveWaterAhead',1)})

def test_fault_injection_rejects_bad_gold_role_bytes():
    p='data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin';v=bytearray((ROOT/p).read_bytes());v[0]=9 if v[0]!=9 else 0
    assert check({p:bytes(v)})

def test_fault_injection_rejects_wrong_outdoor_route_count():
    p='engine/johto_pilot_runtime.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('JOHTO_ROUTE_42_LOCAL_ID, 4, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
                                'JOHTO_ROUTE_42_LOCAL_ID, 5, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',1)})

def test_fault_injection_rejects_kanto_surf_region_bypass():
    p='engine/johto_violet_field_skills.asm';v=(ROOT/p).read_text()
    assert check({p:v.replace('    cp MAP_REGION_JOHTO\n    jr nz, .noMortarSurfAhead374L', '    cp MAP_REGION_KANTO\n    jr nz, .noMortarSurfAhead374L',1)})
