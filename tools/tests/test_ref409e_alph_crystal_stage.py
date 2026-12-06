"""REF-409E offline candidate, source replay and negative regressions."""
import json
import os
from pathlib import Path
import sys
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_alph_crystal_409e import ROOT, STAGE, audit, build_contract, candidates, json_bytes


def inputs():
    stage=ROOT/STAGE
    contract=json.loads((stage/'contract.json').read_text())
    return {k:(stage/k).read_bytes() for k in contract['assets'] if k.startswith('source/')}


def test_stage_and_gold_runtime():
    results=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert {k:v['compact_tiles'] for k,v in results.items()}=={
        'ItemRoom':42,'KabutoWordRoom':92,'OmanyteWordRoom':93,
        'AerodactylWordRoom':92,'HoOhWordRoom':95}


def test_unknown_source_tile_rejected():
    sources=inputs(); name='source/ItemRoom.metatiles.bin'
    data=bytearray(sources[name]);data[0]=96;sources[name]=bytes(data)
    with pytest.raises(ValueError,match='unsupported Crystal tile'):
        candidates(ROOT,sources)


def test_palette_drift_rejected():
    sources=inputs(); name='source/crystal_day.pal'
    data=sources[name].replace(b'27,31,27, 21,21,21, 13,13,13, 07,07,07 ; gray',b'26,31,27, 21,21,21, 13,13,13, 07,07,07 ; gray',1)
    assert data!=sources[name];sources[name]=data
    with pytest.raises(ValueError,match='DAY RGB mismatch'):
        candidates(ROOT,sources)


def test_hidden_wall_coordinate_change_rejected():
    sources=inputs(); name='source/events.json';data=json.loads(sources[name]);data['RUINS_OF_ALPH_KABUTO_CHAMBER']['warps'][4]['x']=3;sources[name]=json_bytes(data)
    with pytest.raises(ValueError,match='hidden wall warp'):
        build_contract(ROOT,sources)


def test_offline_assets_not_active():
    contract=json.loads((ROOT/STAGE/'contract.json').read_text())
    assert contract['status']=='STAGED_NOT_REGISTERED'
    assert len(contract['routes'])==32 and all(r['status']=='STAGED_NOT_REGISTERED' for r in contract['routes'])
    assert contract['existing_puzzle_room_changes_pending']['status']=='NO_LIVE_CHANGE'


def test_untracked_candidate_is_rejected(tmp_path):
    import shutil
    shutil.copytree(ROOT/STAGE, tmp_path/STAGE)
    (tmp_path/STAGE/'candidate'/'unexpected.bin').write_bytes(b'bad')
    with pytest.raises(ValueError,match='unexpected or missing offline stage files'):
        audit(tmp_path)
