"""Offline feasibility, exact compaction, and fail-closed scope tests."""
import json,os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_battle_tower_410a import ROOT,REPORT,LIVE,audit,inspect

def test_live_scope():
    assert audit()['active']==240

def test_capacity_and_events():
    r=json.loads((ROOT/REPORT).read_text())
    assert r['outdoor']['keys']==121>96>=r['indoor']['shared_keys']==87
    assert len(r['original_routes'])==22
    assert sum(not v['reciprocal_event'] for v in r['original_routes'])==8
    assert len(r['route40']['changes'])==34
    assert len(r['route40']['old_floor_or_water_role_changed'])==68
    assert all(v['target_gold_art_collision_equal'] for v in r['route40']['changes'])
    assert r['route40']['old_water']==466 and r['route40']['new_water']==430

def test_reference_replay():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref: pytest.skip('verified Gold/Crystal reference pack required')
    assert audit(reference=ref)['reference_replayed']
    report,assets,_=inspect(ROOT,ref)
    assert len(assets['inside.compact.bin'])==1536
    assert len(assets['inside.metatiles.bin'])==1024 and max(assets['inside.metatiles.bin'])<96
    assert len(assets)==7

def test_live_change_rejected(tmp_path):
    for f in (REPORT,*LIVE):
        p=tmp_path/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ROOT/f).read_bytes())
    p=tmp_path/LIVE[0];p.write_bytes(p.read_bytes()+b'\0')
    with pytest.raises(ValueError,match='live scope changed'): audit(tmp_path)
