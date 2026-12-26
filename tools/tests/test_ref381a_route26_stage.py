from pathlib import Path
import os
import shutil
import sys

import pytest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_route26_381a_stage import audit, STAGE, OLD_STAGE


def test_frozen_source():
    c=audit(ROOT)
    assert len(c['maps'])==4
    assert sum(len(m['warps']) for m in c['maps'].values())==15
    assert c['maps']['VICTORY_ROAD_GATE']['id'] is None
    assert [r['route27_y'] for r in c['seam_rows'] if r['route27_role']=='WATER']==[8,9,12,13,15,16,17]
    assert [r['route27_y'] for r in c['seam_rows'] if r['route27_role']=='LADDER']==[10,11]
    assert c['maps']['ROUTE_26_HEAL_HOUSE']['source']==c['maps']['DAY_OF_WEEK_SIBLINGS_HOUSE']['source']=='maps/House1.blk'


def test_independent_crystal():
    source=os.environ.get('CRYSTAL_SOURCE_ROOT')
    if not source:
        pytest.skip('independent Crystal source not supplied')
    audit(ROOT,source)


@pytest.fixture
def candidate(tmp_path):
    for stage in (STAGE,OLD_STAGE):
        shutil.copytree(ROOT/stage,tmp_path/stage)
    for path in ('data/johto_stable_id_slots.asm','constants/johto_fixed_map_ids.asm',
                 'engine/johto_pilot_runtime.asm','data/johto_pilot_source_resources.asm'):
        dst=tmp_path/path
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/path,dst)
    return tmp_path


@pytest.mark.parametrize('path', [STAGE/'Route26.crystal.blk',STAGE/'VictoryRoadGate.crystal_roles.bin',
    STAGE/'gate.crystal_96tiles.png',STAGE/'REF381A_crystal_contract.json',OLD_STAGE/'Route27.crystal_roles.bin'])
def test_reject_resource_drift(candidate,path):
    p=candidate/path
    b=p.read_bytes()
    p.write_bytes(bytes([b[0]^1])+b[1:])
    with pytest.raises(ValueError,match='changed'):
        audit(candidate)


def test_reject_early_activation(candidate):
    p=candidate/'data/johto_stable_id_slots.asm'
    s=p.read_text().replace('db 88, 85,','db JOHTO_INVALID_ACTIVE_SLOT, 85,',1)
    p.write_text(s)
    with pytest.raises(ValueError,match='active slot mismatch'):
        audit(candidate)


def test_reject_unreviewed_gate_id(candidate):
    p=candidate/'constants/johto_fixed_map_ids.asm'
    p.write_text(p.read_text()+'\nDEF JOHTO_VICTORY_ROAD_GATE_LOCAL_ID EQU 223\n')
    with pytest.raises(ValueError,match='gate ID assigned'):
        audit(candidate)


def test_reject_early_warp(candidate):
    p=candidate/'engine/johto_pilot_runtime.asm'
    p.write_text(p.read_text().replace('JohtoRegisteredWarpRoutesEnd::',
      'db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID\nJohtoRegisteredWarpRoutesEnd::',1))
    with pytest.raises(ValueError,match='family Warp registration'):
        audit(candidate)


def test_reject_early_descriptor(candidate):
    p=candidate/'data/johto_pilot_source_resources.asm'
    p.write_text(p.read_text().replace('JohtoPilotSourceRecordsEnd::','db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, 10, 54\nJohtoPilotSourceRecordsEnd::',1))
    with pytest.raises(ValueError,match='family source descriptor'):
        audit(candidate)


def test_reject_early_connection(candidate):
    p=candidate/OLD_STAGE/'route27_runtime.asm'
    p.write_text(p.read_text().replace('db WEST ; Route26','db WEST | EAST ; Route26',1))
    with pytest.raises(ValueError,match='east boundary opened'):
        audit(candidate)
