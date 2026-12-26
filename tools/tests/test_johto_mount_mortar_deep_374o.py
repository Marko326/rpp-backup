import sys
import re
import os
import hashlib
import json
import pytest
from tools.rpp_version import replace_active_db
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_mount_mortar_deep_374o_audit import audit
ROOT=Path(__file__).resolve().parents[2]

def test_activations_and_gold_warps():
    gold=os.environ.get("GOLD_SOURCE_ROOT") or os.environ.get("JOHTO_GOLD_SOURCE")
    assert audit(ROOT,gold_root=Path(gold) if gold else None)==[]

def test_mutation_regressions():
    examples=[
      ('data/johto_stable_id_slots.asm','70, 71, 72, 73, 66','70, 71, 72, 70, 66'),
      ('engine/johto_pilot_runtime.asm','JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID','JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'),
      ('data/johto_mount_mortar_stage/mount_mortar_deep_floors_runtime.asm','db 33, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR','db 33, 17, 4, JOHTO_REGISTERED_WARP_SELECTOR'),
      ('data/johto_mount_mortar_stage/mount_mortar_deep_floors_runtime.asm','cp 36','cp 37'),
      ('data/johto_mount_mortar_stage/mount_mortar_deep_floors_runtime.asm','cp 2 ; WATER: only while Surf is active','cp 0 ; WATER: only while Surf is active'),
      ('engine/overworld/ledges.asm','jp z, .mortar2FGuard374O','jp z, .mortarInsideGuard374N'),
      ('engine/johto_violet_field_skills.asm','callab JohtoMtMortarDeepWaterAhead374O','callab JohtoMtMortarOutsideWaterAhead374L'),
      ('home/rom0_relief.asm','callab JohtoMtMortarDeepBikeFloor374O','callab JohtoMtMortarOutsideBikeFloor374L'),
      ('color/vblank.asm','cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID','cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID'),
      ('engine/overworld/map_name_sign.asm','.johtoMtMortarB1F374O','.johtoMtMortar2F374O'),
      ('tools/johto_warp_field_entry_contracts.json','REF374O_MOUNT_MORTAR_DEEP_FLOORS_FOUR_RECIPROCAL_PAIRS','REF374O_MOUNT_MORTAR_DEEP_FLOORS_DISABLED'),
    ]
    for p,a,b in examples:
        text=(ROOT/p).read_text()
        assert a in text,p
        changed=text.replace(a,b,1)
        assert changed!=text,p
        assert audit(ROOT,{p:changed}),p

def test_gold_resource_mutation_rejected():
    for name in ('MountMortarB1F','MountMortar2FInside'):
        path='data/johto_mount_mortar_stage/'+name+'.gold.blk'
        b=bytearray((ROOT/path).read_bytes());b[0]^=1
        assert audit(ROOT,{path:bytes(b)}),name
        path='data/johto_mount_mortar_stage/'+name+'.gold_roles.bin'
        b=bytearray((ROOT/path).read_bytes());b[-1]^=1
        assert audit(ROOT,{path:bytes(b)}),name


def test_version_and_count_faults():
    path='data/game_version.asm'
    assert 'minimum REF-374O required' in audit(ROOT,{path:replace_active_db((ROOT/path).read_text(),'db "REF-374N@"')})
    path='constants/region_map_constants.asm'
    text=(ROOT/path).read_text()
    changed,n=re.subn(r'(?m)^DEF NUM_JOHTO_ACTIVE_MAPS EQU [0-9]+$', 'DEF NUM_JOHTO_ACTIVE_MAPS EQU 72',text)
    assert n==1
    assert 'active map count below reviewed activation stage' in audit(ROOT,{path:changed})


def test_fly_and_escape_dispatch_faults():
    path='engine/johto_pilot_runtime.asm'
    text=(ROOT/path).read_text()
    changed,n=re.subn(r'(?m)^(\s*johto_map_profile )0(, [0-9]+, MUSIC_DUNGEON2, 0 ; slot72\b)',r'\g<1>1\2',text)
    assert n==1
    assert 'no Fly on 2F or B1F / profile count or landmark' in audit(ROOT,{path:changed})
    path='engine/johto_escape.asm'
    text=(ROOT/path).read_text()
    changed,n=re.subn(r'(cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID\s+j[pr] )z(, \.mortar\b)',r'\g<1>nz\2',text)
    assert n>=1
    assert 'deep floor escape requires valid Route42 source anchor' in audit(ROOT,{path:changed})


def test_wrong_landmark_rejected():
    path='engine/johto_pilot_runtime.asm'
    text=(ROOT/path).read_text()
    old='johto_map_profile 0, 33, MUSIC_DUNGEON2, 0 ; slot72'
    assert text.count(old)==1
    assert 'no Fly on 2F or B1F / profile count or landmark' in audit(ROOT,{path:text.replace(old,old.replace('33','32'))})


def test_gold_comparison_rejects_role_and_local_hash_changed_together():
    gold=os.environ.get('GOLD_SOURCE_ROOT') or os.environ.get('JOHTO_GOLD_SOURCE')
    if not gold:
        pytest.skip('independent Gold source not provided')
    path='data/johto_mount_mortar_stage/MountMortarB1F.gold_roles.bin'
    contract='data/johto_mount_mortar_stage/REF374O_deep_floors_contract.json'
    data=bytearray((ROOT/path).read_bytes())
    # Mutate a non-warp, non-seed cell, leaving the rest of the local contract intact.
    data[0]=1 if data[0]==0 else 0
    meta=json.loads((ROOT/contract).read_text())
    meta['B1F']['roles_sha256']=hashlib.sha256(data).hexdigest()
    issues=audit(ROOT,{path:bytes(data),contract:json.dumps(meta)},gold_root=Path(gold))
    assert 'MountMortarB1F original Gold quadrant roles' in issues
