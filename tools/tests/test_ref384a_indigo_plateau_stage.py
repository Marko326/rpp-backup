try:
    from tools.johto_png_assets import read_asset, write_asset
except ImportError:
    from johto_png_assets import read_asset, write_asset
from pathlib import Path
import os
import shutil
import sys
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_indigo_plateau_384a_stage import audit, STAGE, CONTRACT, NAME


def test_lobby_source_contract():
    c=audit(ROOT)
    g=c['editions']['gold']
    assert c['fixed_id']==215 and c['proposed_slot']==94
    assert c['size']==[9,7] and c['border']==0
    assert sum(g['counts'].values())==252 and g['reachable_cells']==117
    assert g['isolated_staff_floor']==[[3,7],[4,7],[11,7],[12,7],[13,7]]
    assert [(w['x'],w['y'],w['role']) for w in g['warps']]==[(5,13,'WARP_CARPET_DOWN'),(6,13,'WARP_CARPET_DOWN'),(0,13,'LADDER'),(14,3,'LADDER')]
    assert c['activation_policy']['2f']==c['activation_policy']['will_room']=='closed'
    assert len(read_asset(ROOT/STAGE/'pokecenter.gold_96tiles.bin'))==1536


def test_independent_reference():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref:
        pytest.skip('independent verified reference package not supplied')
    audit(ROOT,ref)


@pytest.fixture
def staged(tmp_path):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE)
    for path in ('constants/johto_fixed_map_ids.asm','data/johto_stable_id_slots.asm','engine/johto_pilot_runtime.asm','main.asm'):
        dest=tmp_path/path; dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/path,dest)
    return tmp_path


@pytest.mark.parametrize('name',[CONTRACT, NAME+'.gold.blk', NAME+'.crystal_roles.bin','pokecenter.gold_96tiles.bin','pokecenter.gold_metatiles.bin','pokecenter.gold_palette_map.asm','pokecenter.gold_collision.asm'])
def test_resource_mutation(staged,name):
    p=staged/STAGE/name; b=read_asset(p);write_asset(p, bytes([b[0]^1])+b[1:])
    with pytest.raises(ValueError,match='drift'):
        audit(staged)


def test_premature_slot(staged):
    p=staged/'data/johto_stable_id_slots.asm';s=p.read_text();lines=s.splitlines(keepends=True)
    for i,line in enumerate(lines):
        if '; $d0-$df' in line:
            fields,comment=line.split(';',1);cells=fields.strip()[3:].split(', ');cells[7]='JOHTO_INVALID_ACTIVE_SLOT';lines[i]='\tdb '+', '.join(cells)+' ;'+comment;break
    else:
        pytest.fail('stable ID row missing')
    p.write_text(''.join(lines))
    with pytest.raises(ValueError,match='lobby active slot mismatch'):
        audit(staged)


@pytest.mark.parametrize('destination,match',[('JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID','lobby Warp mismatch'),('JOHTO_VICTORY_ROAD_LOCAL_ID','lobby Warp mismatch')])
def test_premature_route(staged,destination,match):
    p=staged/'engine/johto_pilot_runtime.asm';s=p.read_text();p.write_text(s.replace('JohtoRegisteredWarpRoutesEnd::',f'db MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID, 0, MAP_REGION_JOHTO, {destination}\nJohtoRegisteredWarpRoutesEnd::',1))
    with pytest.raises(ValueError,match=match):
        audit(staged)


def test_premature_include(staged):
    p=staged/'main.asm';p.write_text(p.read_text()+'\nINCLUDE "data/johto_indigo_plateau_stage/runtime.asm"\n')
    with pytest.raises(ValueError,match='premature runtime include'):
        audit(staged)
