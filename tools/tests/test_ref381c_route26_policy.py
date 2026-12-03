"""Execute candidate movement/warp source against independently read raw roles."""
import json
import sys
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_route26_381b_runtime import STAGE,ROLES,POLICY,ABI,PROFILES
from test_ref380a_route27_stage import Route27RoleSource

@pytest.fixture(scope='module')
def model():
    return Route27RoleSource(ROOT,(ROOT/ROLES).read_text()+'\n'+(ROOT/POLICY).read_text(),{'ROUTE26_ROLE_COUNTER':20})

C=json.loads((ROOT/STAGE/'REF381A_crystal_contract.json').read_text())
STANDABLE={0,3,4,5,8,9,11,14}
DIRS={8:(0,-1),4:(0,1),2:(-1,0),1:(1,0)}
CLOSED={(v['x'],v['y']) for v in C['maps']['VICTORY_ROAD_GATE']['warps'] if v['target'] not in C['maps'] and v['target'] not in ('VICTORY_ROAD','ROUTE_28')}

def test_reciprocal_seam_all_byte_rows(model):
    for y in range(256):
        for name,offset in [('JohtoRoute27EastSeam381C',0),('JohtoRoute26WestSeam381C',90)]:
            role=C['seam_rows'][y-offset]['route26_role'] if offset<=y<offset+18 else 'WALL'
            expect={'FLOOR':0,'LADDER':0,'WATER':2}.get(role,1)
            r,_,_=model.run(name,dict(b=y,c=19,d=2))
            assert (r['e'],r['b'],r['c'],r['d'],r['h'],r['l'])==(expect,y,19,2,0x43,0x44)

@pytest.mark.parametrize('profile',range(4))
def test_every_local_direction(model,profile):
    m=C['maps'][PROFILES[profile][0]];w,h=[v*2 for v in m['size']];g=(ROOT/STAGE/f'{m["name"]}.crystal_roles.bin').read_bytes()
    def raw(x,y):return g[y*w+x] if 0<=x<w and 0<=y<h else 1
    def expected(x,y,d):
        s=raw(x,y)
        if s not in STANDABLE|{2} or (s==3 and d==8) or (profile==3 and (x,y) in CLOSED):return 1
        dx,dy=DIRS[d];nx,ny=x+dx,y+dy
        if profile==0 and nx==-1:
            if not 90<=y<108:return 1
            role=C['seam_rows'][y-90]['route27_role']
            return {'FLOOR':0,'LADDER':0,'WATER':2}.get(role,1)
        if profile==3 and (nx,ny) in CLOSED:return 1
        t=raw(nx,ny)
        if t==2:return 2
        if t==3 and d==4:return 1
        if t==11 and (d!=8 or not (profile==0 or profile==3 and (nx,ny) in {(9,0),(10,0)})):return 1
        return 0 if t in STANDABLE else 1
    for y in range(h):
        for x in range(w):
            for d in DIRS:
                r,_,_=model.run('JohtoRoute26CandidateStep381C',dict(a=profile,b=y,c=x,d=d))
                assert (r['e'],r['b'],r['c'],r['d'],r['h'],r['l'])==(expected(x,y,d),y,x,d,0x43,0x44),(profile,x,y,d)
    for x,y in [(255,0),(0,255),(w,0),(0,h)]:
        r,_,_=model.run('JohtoRoute26CandidateStep381C',dict(a=profile,b=y,c=x,d=8));assert r['e']==1

@pytest.mark.parametrize('profile',range(4))
def test_warp_exact_cells_all_directions(model,profile):
    m=C['maps'][PROFILES[profile][0]];w,h=[v*2 for v in m['size']];active={(v['x'],v['y']) for v in m['warps'] if v['target'] in C['maps'] or profile==3 and v['target']=='ROUTE_28'}
    for y in range(h):
        for x in range(w):
            for d in DIRS:
                e=2 if profile==3 and (x,y) in {(9,0),(10,0)} and d==8 else (2 if profile==0 else 1) if (x,y) in active and d==(8 if profile==0 else 4) else 0
                r,_,_=model.run('JohtoRoute26CandidateWarpMode381C',dict(a=profile,b=y,c=x,d=d));assert r['e']==e

def test_bad_profile_direction(model):
    for p in (4,192,194,195,223,255):
        r,_,_=model.run('JohtoRoute26CandidateStep381C',dict(a=p,b=6,c=7,d=8));assert r['e']==1
        r,_,_=model.run('JohtoRoute26CandidateWarpMode381C',dict(a=p,b=5,c=7,d=8));assert r['e']==0
    for d in (0,3,5,6,7,255):
        r,_,_=model.run('JohtoRoute26CandidateStep381C',dict(a=0,b=6,c=7,d=d));assert r['e']==1

@pytest.mark.parametrize('old,new,entry,regs,expected',[
    ('jp c, .blocked','jp nc, .blocked','JohtoRoute26CandidateStep381C',dict(a=3,b=7,c=17,d=8),1),
    ('sub 90','sub 89','JohtoRoute26WestSeam381C',dict(b=94),0),
    ('cp PLAYER_DIR_DOWN\n    ret nz\n    ld e, 1','cp PLAYER_DIR_UP\n    ret nz\n    ld e, 1','JohtoRoute26CandidateWarpMode381C',dict(a=3,b=17,c=9,d=4),1),
])
def test_negative_source_policy_mutations(model,old,new,entry,regs,expected):
    src=(ROOT/POLICY).read_text();assert old in src
    bad=Route27RoleSource(ROOT,(ROOT/ROLES).read_text()+'\n'+src.replace(old,new,1),{'ROUTE26_ROLE_COUNTER':20})
    assert model.run(entry,regs)[0]['e']==expected
    assert bad.run(entry,regs)[0]['e']!=expected


@pytest.fixture(scope='module')
def state_model():
    return Route27RoleSource(ROOT, '\n'.join((ROOT/p).read_text() for p in (ROLES,POLICY,ABI)),
        {'ROUTE26_ROLE_COUNTER':20,'JOHTO_ROUTE_26_LOCAL_ID':192,'JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID':194,
         'JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID':195,'JOHTO_VICTORY_ROAD_GATE_LOCAL_ID':223})

@pytest.mark.parametrize('profile,ident',enumerate((192,194,195,223)))
def test_state_adapters_all_directions(state_model,profile,ident):
    m=C['maps'][PROFILES[profile][0]];w,h=[v*2 for v in m['size']]
    for y in range(h):
        for x in range(w):
            for d in DIRS:
                for wrapper,local in [('JohtoRoute26StepFromState381D','JohtoRoute26CandidateStep381C'),('JohtoRoute26WarpFromState381D','JohtoRoute26CandidateWarpMode381C')]:
                    expected=state_model.run(local,dict(a=profile,b=y,c=x,d=d))[0]['e']
                    r,_,_=state_model.run(wrapper,dict(a=255,b=0x55,c=0x39),memory=state_model.world(ident,x,y,d))
                    assert (r['e'],r['b'],r['c'],r['d'],r['h'],r['l'])==(expected,0x55,0x39,0x41,0x43,0x44)

@pytest.mark.parametrize('ident,region,handle',[(192,0,0xfc),(223,1,0x23),(193,1,0xfc),(255,1,0xfc),(0,0,0)])
def test_state_adapters_reject_unrelated_identity(state_model,ident,region,handle):
    memory=state_model.world(ident,7,5,8,region=region,handle=handle)
    for entry,expect in [('JohtoRoute26ProfileFromState381D',255),('JohtoRoute26StepFromState381D',1),('JohtoRoute26WarpFromState381D',0)]:
        assert state_model.run(entry,memory=memory)[0]['e']==expect


def test_state_adapter_negative_region_guard(state_model):
    src=(ROOT/ABI).read_text().replace('cp MAP_REGION_JOHTO','cp 0',1)
    bad=Route27RoleSource(ROOT,'\n'.join([(ROOT/ROLES).read_text(),(ROOT/POLICY).read_text(),src]),state_model.constants)
    memory=state_model.world(192,7,5,8,region=0)
    assert state_model.run('JohtoRoute26ProfileFromState381D',memory=memory)[0]['e']==255
    assert bad.run('JohtoRoute26ProfileFromState381D',memory=memory)[0]['e']==0


def test_state_candidate_bank55_size(state_model):
    # Model covers actual instruction and data sizes, including branch ranges.
    end=max([a+1 for a in state_model.mem]+[v[2] for v in state_model.ops.values()])
    # Layout 646, four 12B headers, objects 76, 4B script (call+ret).
    assert end-0x4000+646+48+76+4 <= 0x1100
