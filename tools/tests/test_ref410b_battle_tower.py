"""Offline atlas schedule and localized route; no live integration claim."""
import json,os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_battle_tower_410b import ROOT,REPORT,GUARDS,allocate,prove,build,audit

def report():return json.loads((ROOT/REPORT).read_text())

def test_offline_live_guard():
    assert audit()['active']==229

def test_all_guard_windows():
    r=report(); rows=[set(v) for v in r['row_tiles']]; border=set(r['border_tiles'])
    mapping,phases,_=allocate(rows,border)
    assert len(mapping)==121 and max(mapping.values())+1==89 and len(phases)==5
    max_used,steps=prove(rows,border,mapping,phases)
    assert max_used==89 and len(steps)==4 and max(x['bytes'] for x in steps)==176
    assert sum(len(x['slots']) for x in steps)==32

def test_reject_visible_overwrite():
    r=report(); rows=[set(v) for v in r['row_tiles']]; border=set(r['border_tiles'])
    mapping,phases,_=allocate(rows,border)
    phases[1]['tiles'][mapping[next(iter(border))]]=None
    with pytest.raises(ValueError,match='view mismatch|visible slot overwrite'):prove(rows,border,mapping,phases)

def test_localized_route_contract():
    r=report()['route40']
    assert len(r['changes'])==13 and r['water_cells']==466
    assert r['rocks']==[[11,7],[12,8],[13,6]] and r['reachable_east_lanes']==[4,5,6,7]
    assert r['door']==[9,5] and r['approach']==[9,6] and len(r['old_floor_now_blocked'])==20

def test_reference_replay():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref:pytest.skip('verified reference pack required')
    r,assets=build(ROOT,ref)
    assert r==report() and audit(reference=ref)['reference_replayed']
    assert r['gold_local_roof_tiles']==list(range(10,19)) and r['gold_local_roof_rgb']==[[27,31,27],[15,10,31],[7,5,15],[7,7,7]]
    assert len(assets['Route40.localized.blk'])==180
    assert len(assets['BattleTowerOutside.blk'])==140 and max(assets['outside.metatiles.bin'])<96
    assert all(len(assets[f'outside.phase{i}.2bpp.bin'])==1536 for i in range(5))

def test_live_source_mutation_rejected(tmp_path):
    for f in (REPORT,*GUARDS):
        p=tmp_path/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ROOT/f).read_bytes())
    p=tmp_path/'home.asm';p.write_bytes(p.read_bytes()+b'\n')
    with pytest.raises(ValueError,match='live scope changed'):audit(tmp_path)

def test_schedule_mutation_rejected(tmp_path):
    for f in (REPORT,*GUARDS):
        p=tmp_path/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ROOT/f).read_bytes())
    r=report();r['phases'][0]['tiles'][0]=None;(tmp_path/REPORT).write_text(json.dumps(r))
    with pytest.raises(ValueError,match='atlas schedule changed'):audit(tmp_path)
