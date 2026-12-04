"""Independent original-source inventory and bounded native runtime model."""
import copy
import json
import os
from pathlib import Path
import sys
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_tin_tower_388_source import (ROOT, CONTRACT, MAPS, ROLES, snapshot, audit, topology, extract_crystal_maps, CITY, contract_bytes)

@pytest.fixture(scope='module')
def reference():
    value=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not value: pytest.skip('requires independent Gold/Crystal source bundle')
    return Path(value)

@pytest.fixture(scope='module')
def original(reference):
    return snapshot(reference)


def test_frozen_source_contract(reference, original):
    c=audit(ROOT, reference)
    assert c['source_totals']==original['source_totals']
    assert len(c['gold_maps'])==12 and len(c['crystal_maps'])==11
    assert all(v['block_cells']==v['role_cells']==0 for v in c['edition_differences'].values())
    assert not c['edition_differences']['ECRUTEAK_TIN_TOWER_ENTRANCE']['warps_equal']


def test_geometry(original):
    geo=original['geometry']
    assert len(geo['routes'])==48 and len(geo['hop_edges'])==120
    assert geo['reachable_cells']==1090 and not geo['reachable_without_return']
    assert all(v['reachable_cells']>0 for v in geo['reachability'].values())


def test_mutated_contract_rejected(tmp_path, reference, original):
    p=tmp_path/CONTRACT; p.parent.mkdir(parents=True)
    altered=copy.deepcopy(original); altered['gold_maps']['TIN_TOWER_1F']['warps'][0]['x']+=1
    p.write_bytes(contract_bytes(altered))
    with pytest.raises(ValueError,match='source contract mismatch'): audit(tmp_path,reference)


def test_bad_warp_ordinal_rejected(reference):
    maps,grids,*_=extract_crystal_maps(reference/'gold',MAPS,ROLES,edition='gold')
    city,*_=extract_crystal_maps(reference/'gold',(CITY,),ROLES,edition='gold')
    maps['TIN_TOWER_7F']['warps'][0]['target_ordinal']=0
    with pytest.raises(ValueError,match='invalid target ordinal'): topology(maps,grids,city[CITY[0]])


def test_bad_active_slot_rejected(tmp_path, reference):
    for name in (str(CONTRACT),'data/johto_stable_id_slots.asm'):
        p=tmp_path/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ROOT/name).read_bytes())
    p=tmp_path/'data/johto_stable_id_slots.asm'; s=p.read_text()
    # Change the exact ID158 cell rather than bypassing the activation check.
    start=s.index('JohtoStableIDToActiveSlot::'); end=s.index('JohtoStableIDToActiveSlotEnd::')
    section=s[start:end]; matches=list(__import__('re').finditer(r'^\s*db ([^;\n]+)',section,__import__('re').M)); count=0
    for m in matches:
        cells=m[1].split(',')
        if count<=158<count+len(cells):
            i=158-count; assert cells[i].strip()=='112';cells[i]=' JOHTO_INVALID_ACTIVE_SLOT'
            section=section[:m.start(1)]+','.join(cells)+section[m.end(1):];break
        count+=len(cells)
    p.write_text(s[:start]+section+s[end:]); assert p.read_text()!=s
    with pytest.raises(ValueError,match='active slot mismatch'): audit(tmp_path,reference)


def test_live_tin_tower():
    c=audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert len(c['geometry']['routes'])==48

@pytest.mark.parametrize('path,old,new,error',[
 ('main.asm','"Fly Town Map Helpers", ROMX, BANK[$5F]','"Fly Town Map Helpers", ROMX, BANK[$35]','Town Map relocation'),
 ('engine/overworld/ledges.asm','JohtoTinHops0388A:\n    db 5, 2, PLAYER_DIR_LEFT','JohtoTinHops0388A:\n    db 5, 2, PLAYER_DIR_RIGHT','native hop edge inventory'),
 ('data/johto_tin_tower_stage/runtime.asm','db 17, 4, 6, JOHTO_REGISTERED_WARP_SELECTOR','db 17, 4, 7, JOHTO_REGISTERED_WARP_SELECTOR','native warp coordinates'),
])
def test_mutated_runtime_rejected(path,old,new,error):
    source=(ROOT/path).read_text();assert old in source
    with pytest.raises(ValueError,match=error):audit(ROOT,overrides={path:source.replace(old,new,1)})


@pytest.fixture(scope='module')
def leaf_model():
    import re
    from test_ref380a_route27_stage import Route27RoleSource
    stage=CONTRACT.parent
    source=(ROOT/stage/'runtime.asm').read_text()
    constants={f'JOHTO_{sym}_LOCAL_ID':ident for sym,name,ident,*_ in MAPS}
    files='\n'.join(f'Johto{name}RuntimeRoles::\nINCBIN "{stage}/{name}.gold_roles.bin"' for sym,name,*_ in MAPS)
    code=source.split('JohtoTinRole388A:',1)[1]
    code=re.sub(r'(?m)^(\w+):$',r'\1::',code)
    return Route27RoleSource(ROOT,files+'\nJohtoTinRole388A::'+code,constants)

@pytest.mark.parametrize('spec', MAPS)
def test_runtime_every_role_and_direction(leaf_model,spec):
    sym,name,ident,_,w,h,_=spec;w*=2;h*=2
    grid=(ROOT/CONTRACT.parent/f'{name}.gold_roles.bin').read_bytes()
    step={0,4,14,26,28};opp={8:{4},9:{4,2},22:{2},23:{1},24:{4,1}}
    for y in range(h):
        for x in range(w):
            raw=grid[y*w+x]
            state=leaf_model.world(ident,x,y)
            assert leaf_model.run('JohtoTinRole388A',dict(b=y,c=x),state)[0]['a']==raw
            assert leaf_model.run('JohtoTinMode388A',memory=state)[0]['e']==(2 if raw in (4,26) else 1)
            for d,(dx,dy) in [(1,(1,0)),(2,(-1,0)),(4,(0,1)),(8,(0,-1))]:
                tx,ty=x+dx,y+dy;inside=0<=tx<w and 0<=ty<h
                dst=grid[ty*w+tx] if inside else 1
                blocked=dst not in step
                if dst in opp: blocked={1:2,2:1,4:8,8:4}[d] in opp[dst]
                state=leaf_model.world(ident,x,y,d)
                assert leaf_model.run('JohtoTinEdge388A',memory=state)[0]['e']==int(not inside)
                assert leaf_model.run('JohtoTinLand388A',memory=state)[0]['e']==int(blocked),(name,x,y,d,dst)
                assert leaf_model.run('JohtoTinCarpet388A',memory=state)[0]['e']==int((raw==14 and d==4) or (raw==28 and d==1))


def test_city_exact_ingress_and_carpet(leaf_model):
    entries={(18,12,8),(37,8,8),(21,2,2),(21,3,2),(20,2,4),(20,3,8)}
    for x in (17,18,19,20,21,22,36,37,38):
        for y in range(1,14):
            for d in (1,2,4,8):
                state=leaf_model.world(22,x,y,d)
                assert leaf_model.run('JohtoTinCityBefore388A',memory=state)[0]['e']==int((x,y,d) in entries)
                want=1 if (x,y) in ((20,2),(20,3)) else (2 if d==8 else 1) if (x,y) in ((18,11),(37,7)) else 0
                assert leaf_model.run('JohtoTinCityMode388A',memory=state)[0]['e']==want
                assert leaf_model.run('JohtoTinCityCarpet388A',memory=state)[0]['e']==int((x,y) in ((20,2),(20,3)) and d==2)
