"""Center 2F staging, including failure injection; no RGBDS or device test."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import json
import os
import sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_pokecenter_413a import ROOT, STAGE, audit, check_geometry, connected


def staged():
    p=ROOT/STAGE
    contract=json.loads((p/'source_contract.json').read_text())
    return contract,{name:read_asset(p/name) for name in contract['asset_sha256']}


def test_staged_reference_and_current_centers():
    result=audit(ROOT,os.environ.get('RPP_GOLD_ROOT') or os.environ.get('GOLD_SOURCE_ROOT'))
    assert result['candidate_maps']==4 and result['source_parent_stairs']==12
    assert result['source_warp_events']==10
    assert result['atlas_used_slots']=={'pokecenter':58,'gate':39}
    assert result['native_floor_reachability']=={'Pokecenter2F':75,'TradeCenter':66,'Colosseum':64,'TimeCapsule':66}
    assert (result['active_maps'],result['registered_routes'])==(244,835)


@pytest.mark.parametrize('name',['TradeCenter','Colosseum','TimeCapsule'])
def test_wrong_room_target_rejected(name):
    c,a=staged(); c['maps'][name]['warps'][0][3]=1
    with pytest.raises(ValueError,match='Warp order'): check_geometry(c,a)


def test_wrong_center_parent_rejected():
    c,a=staged(); c['parents']['IndigoPlateauPokecenter1F']['stair']=[0,7]
    with pytest.raises(ValueError,match='parent return'): check_geometry(c,a)


def test_distinct_room_identity_despite_shared_layout():
    c,a=staged(); c['maps']['TimeCapsule']['candidate_id']=241
    with pytest.raises(ValueError,match='descriptor'): check_geometry(c,a)


def test_bad_role_grid_rejected():
    c,a=staged(); b=bytearray(a['Pokecenter2F.gold.roles.bin']); b[112]=0; a['Pokecenter2F.gold.roles.bin']=bytes(b)
    with pytest.raises(ValueError,match='role grid'): check_geometry(c,a)


def test_stage_cannot_claim_live():
    c,a=staged(); c['runtime_active']=True
    with pytest.raises(ValueError,match='must remain inactive'): check_geometry(c,a)


def test_closed_door_cannot_be_transit_floor():
    assert connected(['FLOOR','DOOR','FLOOR'],3,1,(0,0),{'FLOOR'})=={(0,0)}
