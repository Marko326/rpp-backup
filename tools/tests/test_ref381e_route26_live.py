"""Live candidate ASM and active registrations: no ROM execution claim."""
from pathlib import Path
import sys,re
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from test_ref380a_route27_stage import Route27RoleSource
from test_ref381c_route26_policy import C,PROFILES,DIRS,CLOSED,STANDABLE
from johto_route26_381b_runtime import audit,STAGE,ROLES,POLICY,ABI
from johto_warp_field_entry_gate import active_ids,registered_routes

@pytest.fixture(scope='module')
def live():
    return Route27RoleSource(ROOT,'\n'.join((ROOT/p).read_text() for p in (ROLES,POLICY,ABI,STAGE/'REF381E_live.asm')),
        {'ROUTE26_ROLE_COUNTER':20,'JOHTO_ROUTE_26_LOCAL_ID':192,'JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID':194,'JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID':195,'JOHTO_VICTORY_ROAD_GATE_LOCAL_ID':223})

def test_active_route26_family(live):
    audit(ROOT)
    ids=active_ids((ROOT/'data/johto_stable_id_slots.asm').read_text());assert len(ids)==224
    assert [ids[i] for i in (192,194,195,223)]==[88,89,90,91]
    assert len(registered_routes((ROOT/'engine/johto_pilot_runtime.asm').read_text()))==763
    headers=(ROOT/'data/johto_header_descriptors.asm').read_text()
    for label in ('JohtoRoute27ConnectedHeader381D','JohtoRoute26ConnectedHeader381D','JohtoRoute26HealHouseRuntimeHeader381B','JohtoRoute26SiblingsHouseRuntimeHeader381B','JohtoVictoryRoadGateRuntimeHeader381B'):
        assert headers.count('dw '+label+'\n')==1 and headers.count('db BANK('+label+')')==1
    for path,tokens in {'engine/johto_pilot_runtime.asm':['Edge','Arrival','Approach','WarpDispatch','Carpet'], 'engine/johto_land_collision_gateway_272.asm':['Land'], 'engine/johto_violet_field_skills.asm':['WaterAhead'], 'home/rom0_relief_349.asm':['Bike']}.items():
        for token in tokens: assert 'callab JohtoRoute26'+token+'381E' in (ROOT/path).read_text()
    # All linked original target ordinals point to an actual internal warp.
    for sym,m in C['maps'].items():
        for w in m['warps']:
            if w['target'] not in C['maps']: continue
            dest=C['maps'][w['target']]['warps'][w['target_ordinal']-1]
            assert dest['role'] in ('DOOR','WARP_CARPET_DOWN')

@pytest.mark.parametrize('profile,ident',enumerate((192,194,195,223)))
def test_live_edge_land_warp_and_bike(live,profile,ident):
    s=live;m=C['maps'][PROFILES[profile][0]];w,h=[v*2 for v in m['size']];raw=(ROOT/STAGE/f'{m["name"]}.crystal_roles.bin').read_bytes()
    active={(v['x'],v['y']) for v in m['warps'] if v['target'] in C['maps'] or profile==3 and v['target']=='ROUTE_28'}
    for y in range(h):
        for x in range(w):
            role=raw[y*w+x]
            state=s.world(ident,x,y)
            assert s.run('JohtoRoute26Bike381E',memory=state)[1]==(profile in (0,3) and role in STANDABLE and not (profile==3 and (x,y) in CLOSED))
            assert s.run('JohtoRoute26Arrival381E',memory=state)[0]['e']==(128 if (profile==0 and (x,y) in active or profile==3 and (x,y) in {(9,0),(10,0)}) else 0)
            for d,(dx,dy) in DIRS.items():
                warp=2 if profile==3 and (x,y) in {(9,0),(10,0)} and d==8 else (2 if profile==0 else 1) if (x,y) in active and d==(8 if profile==0 else 4) else 0
                ref=s.run('JohtoRoute26CandidateStep381C',dict(a=profile,b=y,c=x,d=d))[0]['e']
                for mode in (0,2):
                    state=s.world(ident,x,y,d,mode)
                    edge=0<=x+dx<w and 0<=y+dy<h
                    if profile==0 and x==0 and d==2 and 90<=y<108:
                        seam=C['seam_rows'][y-90]['route27_role'];edge=seam in ('FLOOR','LADDER') or seam=='WATER' and mode==2
                    assert s.run('JohtoRoute26Edge381E',memory=state)[0]['e']==int(not edge),(profile,x,y,d,mode)
                    assert s.run('JohtoRoute26Land381E',memory=state)[0]['e']==(int(mode!=2) if ref==2 else ref)
                    assert s.run('JohtoRoute26WaterAhead381E',memory=state)[1]==(ref==2)
                    assert s.run('JohtoRoute26WarpDispatch381E',memory=state)[0]['e']==(2 if warp==2 else 1)
                    assert s.run('JohtoRoute26Carpet381E',memory=state)[0]['e']==(1 if warp==1 else 0)
                    assert s.run('JohtoRoute26Approach381E',memory=state)[0]['e']==int(d==8 and ref==0 and (profile==0 and (x,y-1) in active or profile==3 and (x,y-1) in {(9,0),(10,0)}))

@pytest.mark.parametrize('ident,region,handle',[(192,0,0xfc),(194,1,1),(0,1,0xfc),(224,1,0xfc)])
def test_wrong_map_identity(live,ident,region,handle):
    state=live.world(ident,7,6,8,0,region=region,handle=handle)
    assert live.run('JohtoRoute26Edge381E',memory=state)[0]['e']==1
    assert live.run('JohtoRoute26Land381E',memory=state)[0]['e']==1
    assert not live.run('JohtoRoute26WaterAhead381E',memory=state)[1]
    assert not live.run('JohtoRoute26Bike381E',memory=state)[1]
    assert live.run('JohtoRoute26Carpet381E',memory=state)[0]['e']==0
    assert live.run('JohtoRoute26Arrival381E',memory=state)[0]['e']==0


@pytest.mark.parametrize('path,label,old,new,expected', [
    ('home/rom0_relief_349.asm', '.icePathB1FBike', 'jp z, .allowed', 'jr z, .allowed', -181),
    ('engine/johto_land_collision_gateway_272.asm', '.icePathB2FBlackthorn',
     'jp nz, .allowJump', 'jr nz, .allowJump', 238),
])
def test_romx_dispatch_jr_reach_rejects_original_381e_regression(path,label,old,new,expected):
    from asm_symbol_preflight import check_dispatch_relative_branches
    src=(ROOT/path).read_text()
    assert check_dispatch_relative_branches(src,path)==[]
    prefix, body=src.split('\n'+label+'\n',1)
    assert old in body
    broken=prefix+'\n'+label+'\n'+body.replace(old,new,1)
    issues=check_dispatch_relative_branches(broken,path)
    assert len(issues)==1 and 'outside [-128,127]' in issues[0] and abs(int(issues[0].split('displacement ')[1].split()[0])) >= 128,issues


def test_dispatch_sizer_fails_closed_on_unknown_opcode():
    from asm_symbol_preflight import check_dispatch_relative_branches
    path='home/rom0_relief_349.asm'
    src=(ROOT/path).read_text().replace('IsBikeRidingAllowed::','IsBikeRidingAllowed::\n    unknown_macro',1)
    assert any('unsupported dispatch instruction' in e for e in check_dispatch_relative_branches(src,path))
