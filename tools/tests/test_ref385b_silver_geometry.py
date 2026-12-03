from pathlib import Path
import sys,json
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_silver_cave_385b_geometry import audit, derive, STAGE, DIRECTIONS
from johto_silver_cave_385a_stage import audit as source_audit

@pytest.fixture(scope='module')
def data():
    c=source_audit(ROOT); files, rec=derive(ROOT,c);return c,files,rec

def test_candidates_exact():
    assert len(audit(ROOT))==8

def test_native_field_counts(data):
    c,files,rec=data
    assert rec['ROUTE_28']['native_role_counts']['WATER']==36
    assert rec['SILVER_CAVE_OUTSIDE']['native_role_counts']['WATER']==36
    assert rec['SILVER_CAVE_ROOM_2']['native_role_counts']['WATER']==88
    assert rec['SILVER_CAVE_ROOM_2']['native_role_counts']['WATERFALL']==52
    assert rec['SILVER_CAVE_OUTSIDE']['cut_tree_cells']==[[34,23],[31,24]]
    assert sum(len(v['hops']) for v in rec.values())==84
    assert sum(v['waterfall_directions'] for v in rec.values())==124

@pytest.mark.parametrize('key',['ROUTE_28','SILVER_CAVE_OUTSIDE','SILVER_CAVE_POKECENTER_1F','ROUTE_28_STEEL_WING_HOUSE','SILVER_CAVE_ROOM_1','SILVER_CAVE_ROOM_2','SILVER_CAVE_ROOM_3','SILVER_CAVE_ITEM_ROOMS'])
def test_each_geometry(data,key):
    c,files,rec=data; m=c['editions']['gold']['maps'][key];n=m['name'];w,h=rec[key]['size_cells'];r=[c['role_encoding'][i] for i in (ROOT/STAGE/f'{n}.gold_roles.bin').read_bytes()]
    a,b,f=(files[f'{n}.385b_{t}.bin'] for t in ('land','surf','waterfall'))
    assert len(a)==len(b)==len(f)==w*h
    for i,(land,surf,falls) in enumerate(zip(a,b,f)):
        assert not (land&surf or land&falls or surf&falls)
        assert not falls&3
        x,y=i%w,i//w
        if r[i] in ('WALL','CUT_TREE','COUNTER','LADDER'):assert land==surf==falls==0
        for bit,dx,dy,_ in DIRECTIONS:
            xx,yy=x+dx,y+dy
            if not(0<=xx<w and 0<=yy<h):continue
            dst=r[yy*w+xx]
            if dst in ('WALL','CUT_TREE','COUNTER','LADDER'): assert not (land|surf|falls)&bit
            if dst=='WATER':assert not land&bit
            if dst=='WATERFALL':assert not (land|surf)&bit
            if surf&bit:assert dst=='WATER'
            if falls&bit:assert dst in ('WATER','WATERFALL') and r[i] in ('WATER','WATERFALL')
    for x,y,bit,tx,ty in rec[key]['hops']:
        assert abs(x-tx)+abs(y-ty)==2
        assert r[((y+ty)//2)*w+(x+tx)//2]=='WALL'
        assert not a[y*w+x]&bit

def test_closed_and_open_candidate_entrances(data):
    c,files,rec=data
    assert not files['SilverCavePokecenter1F.385b_land.bin'][7*10+1]&2 # closed 2F staircase
    assert files['SilverCaveOutside.385b_land.bin'][12*40+18]&8 # native cave-mouth direction; live registration separately checked
    for y in (12,13,14):
        assert files['Route28.385b_land.bin'][y*40]&2
        assert files['SilverCaveOutside.385b_land.bin'][(y+18)*40+39]&1
    assert json.loads(files['REF385B_geometry.json'])['status']=='NATIVE_GEOMETRY_REFERENCE'
