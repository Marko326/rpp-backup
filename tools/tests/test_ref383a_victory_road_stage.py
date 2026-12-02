from pathlib import Path
import os
import shutil
import sys
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_victory_road_383a_stage import audit, STAGE, CONTRACT


def test_original_contract():
    c=audit(ROOT)
    g=c['editions']['gold']
    assert sum(g['counts'].values())==1440
    assert g['counts']['PIT']==1
    assert [(w['x'],w['y'],w['role']) for w in g['warps'][7:9]]==[(0,11,'PIT'),(0,27,'FLOOR')]
    assert c['activation_policy']['arrival_only_ordinal']==9
    assert len(g['gate_north'])==2
    assert c['editions']['gold']['atlas_sha256']!=c['editions']['crystal']['atlas_sha256']


def test_independent_reference():
    path=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not path:
        pytest.skip('independent verified reference package not supplied')
    audit(ROOT,path)


@pytest.fixture
def staged(tmp_path):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE)
    for path in ('gfx/blocksets/johto_dark_cave_violet_gold.bst','constants/johto_fixed_map_ids.asm', 'data/johto_stable_id_slots.asm','engine/johto_pilot_runtime.asm','main.asm'):
        dest=tmp_path/path
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/path,dest)
    return tmp_path


@pytest.mark.parametrize('name',['VictoryRoad.gold.blk','VictoryRoad.crystal_roles.bin',CONTRACT])
def test_reject_resource_change(staged,name):
    p=staged/STAGE/name
    b=p.read_bytes()
    p.write_bytes(bytes([b[0]^1])+b[1:])
    with pytest.raises(ValueError,match='drift'):
        audit(staged)


def test_reject_premature_warp(staged):
    p=staged/'engine/johto_pilot_runtime.asm'
    p.write_text(p.read_text().replace('JohtoRegisteredWarpRoutesEnd::','db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 4, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID\nJohtoRegisteredWarpRoutesEnd::',1))
    with pytest.raises(ValueError,match='Victory Road Warp'):
        audit(staged)


def test_reject_premature_slot(staged):
    p=staged/'data/johto_stable_id_slots.asm'
    lines=p.read_text().splitlines(keepends=True)
    for i,line in enumerate(lines):
        if '; $c0-$cf' in line:
            fields,comment=line.split(';',1)
            cells=fields.strip()[3:].split(', ')
            cells[14]='JOHTO_INVALID_ACTIVE_SLOT'
            lines[i]='\tdb '+', '.join(cells)+' ;'+comment
            break
    else:
        pytest.fail('stable ID row missing')
    p.write_text(''.join(lines))
    with pytest.raises(ValueError,match='Victory Road active slot'):
        audit(staged)


def test_reject_premature_include(staged):
    p=staged/'main.asm'
    p.write_text(p.read_text()+'\nINCLUDE "data/johto_victory_road_stage/runtime.asm"\n')
    with pytest.raises(ValueError,match='premature runtime include'):
        audit(staged)
