import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_mount_mortar_deep_374o_audit import audit
ROOT=Path(__file__).resolve().parents[2]

def test_activations_and_gold_warps():
    assert audit(ROOT)==[]

def test_mutation_regressions():
    examples=[
      ('data/game_version.asm','REF-374Z@','REF-374N@'),
      ('constants/region_map_constants.asm','EQU 74','EQU 72'),
      ('data/johto_stable_id_slots.asm','70, 71, 72, 73, 66','70, 71, 72, 70, 66'),
      ('engine/johto_pilot_runtime.asm','JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID','JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'),
      ('data/johto_mount_mortar_stage/REF374O_deep_floors_runtime.asm','db 33, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR','db 33, 17, 4, JOHTO_REGISTERED_WARP_SELECTOR'),
      ('data/johto_mount_mortar_stage/REF374O_deep_floors_runtime.asm','cp 36','cp 37'),
      ('data/johto_mount_mortar_stage/REF374O_deep_floors_runtime.asm','cp 2 ; WATER: only while Surf is active','cp 0 ; WATER: only while Surf is active'),
      ('engine/overworld/ledges.asm','jp z, .mortar2FGuard374O','jp z, .mortarInsideGuard374N'),
      ('engine/johto_violet_field_skills.asm','callab JohtoMtMortarDeepWaterAhead374O','callab JohtoMtMortarOutsideWaterAhead374L'),
      ('home/rom0_relief_349.asm','callab JohtoMtMortarDeepBikeFloor374O','callab JohtoMtMortarOutsideBikeFloor374L'),
      ('color/vblank.asm','cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID','cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID'),
      ('engine/overworld/map_name_sign.asm','.johtoMtMortarB1F374O','.johtoMtMortar2F374O'),
      ('tools/johto_warp_field_entry_contracts.json','REF374O_MOUNT_MORTAR_DEEP_FLOORS_FOUR_RECIPROCAL_PAIRS','REF374O_MOUNT_MORTAR_DEEP_FLOORS_DISABLED'),
    ]
    for p,a,b in examples:
        text=(ROOT/p).read_text()
        assert a in text,p
        assert audit(ROOT,{p:text.replace(a,b,1)}),p

def test_gold_resource_mutation_rejected():
    for name in ('MountMortarB1F','MountMortar2FInside'):
        path='data/johto_mount_mortar_stage/'+name+'.gold.blk'
        b=bytearray((ROOT/path).read_bytes());b[0]^=1
        assert audit(ROOT,{path:bytes(b)}),name
        path='data/johto_mount_mortar_stage/'+name+'.gold_roles.bin'
        b=bytearray((ROOT/path).read_bytes());b[-1]^=1
        assert audit(ROOT,{path:bytes(b)}),name
