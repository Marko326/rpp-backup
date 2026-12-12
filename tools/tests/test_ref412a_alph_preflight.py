"""Preflight geometry and fail-closed negative tests, not ROM execution."""
import json, os, sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_alph_crystal_412a import ROOT, OUT, make, audit, reachable, verify_reference


def test_preflight_and_reference():
    c=audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert c['puzzle_atlas']['compact_tiles']==46
    assert [m['proposed_id'] for m in c['proposed_maps_detail']]==list(range(232,240))
    assert c['active_maps']==232 and c['active_routes']==790
    assert c['proposed_maps']==240 and c['proposed_routes_if_all_triggers_registered']==814
    assert all(r['role']=='FLOOR' for r in c['routes'] if r['trigger_policy']=='ARRIVAL_ONLY')
    assert all(r['proposed_arrival_xy']==[4,1] for r in c['routes'] if r['trigger_policy']=='DOWN_ONLY')


def test_pit_cannot_be_used_as_intermediate_floor():
    assert not reachable(['FLOOR','PIT','FLOOR'],3,1,(0,0),(2,0),{(1,0)})
    assert reachable(['FLOOR','PIT','FLOOR'],3,1,(0,0),(1,0),{(1,0)})


def test_independent_puzzle_states():
    c=json.loads((ROOT/OUT/'contract.json').read_text())['puzzle_states']
    assert c['closed_unsolved']['wall']==c['closed_solved']['wall']==46
    assert c['open_unsolved']['wall']==c['open_solved']['wall']==48
    assert c['closed_unsolved']['floor_blocks']==c['open_unsolved']['floor_blocks']==[1,2]
    assert c['closed_solved']['floor_blocks']==c['open_solved']['floor_blocks']==[24,25]


def test_original_warp_semantics_negative(tmp_path):
    p=tmp_path/'crystal/engine/overworld';p.mkdir(parents=True)
    (p/'tile_events.asm').write_text('CheckWarpCollision::\n cp COLL_PIT\n cp COLL_FLOOR\n cp HI_NYBBLE_WARPS\nCheckDirectionalWarp::\n cp COLL_WARP_CARPET_DOWN\nCheckWarpFacingDown:\n')
    (p/'events.asm').write_text('call CheckPitTile\nld a, PLAYEREVENT_FALL\n')
    with pytest.raises(ValueError,match='original warp collision semantics'):
        verify_reference(tmp_path)


def test_proposed_slot_collision_rejected(tmp_path):
    # Minimal tree through the ID validation: link read-only source directories, copy router.
    for d in ('data','color'):
        (tmp_path/d).mkdir()
    for d in ('johto_alph_stage','johto_alph_crystal_stage'):
        (tmp_path/'data'/d).symlink_to(ROOT/'data'/d,target_is_directory=True)
    (tmp_path/'color/data').symlink_to(ROOT/'color/data',target_is_directory=True)
    p=tmp_path/'data/johto_stable_id_slots.asm'; text=(ROOT/'data/johto_stable_id_slots.asm').read_text()
    text=text.replace('231, 232, 233','232, 231, 233',1)
    p.write_text(text)
    with pytest.raises(ValueError,match='proposed IDs already occupied'):
        make(tmp_path)
