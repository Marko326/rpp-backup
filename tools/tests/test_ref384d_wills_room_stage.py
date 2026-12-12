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
from johto_wills_room_384d_stage import audit, STAGE, CONTRACT, WILL, LOBBY


def test_native_geometry_and_door_states():
    c=audit(ROOT)
    assert c['size']==[5,9] and c['fixed_id']==216 and c['proposed_slot']==95
    for e in ('gold','crystal'):
        a=c['editions'][e];s=a['states']
        assert [(w['x'],w['y']) for w in a['warps']]==[(5,17),(4,2),(5,2)]
        assert [s[k]['reachable_cells'] for k in ('entry','locked','victory')]==[66,54,56]
        assert [s[k]['directed_steps'] for k in ('entry','locked','victory')]==[210,194,200]
        assert [(s[k]['south_reachable'],s[k]['north_reachable']) for k in ('entry','locked','victory')]==[(True,False),(False,False),(False,True)]
        assert a['source_entry_steps']==4
    assert c['activation_policy']['lobby_stair']==c['activation_policy']['koga']=='closed'


def test_independent_reference():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref: pytest.skip('verified reference not supplied')
    audit(ROOT,ref)


@pytest.fixture
def staged(tmp_path):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE)
    for path in ('constants/johto_fixed_map_ids.asm','data/johto_stable_id_slots.asm','engine/johto_pilot_runtime.asm','main.asm'):
        dest=tmp_path/path;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/path,dest)
    return tmp_path


@pytest.mark.parametrize('name',[CONTRACT,'WillsRoom.gold.entry.blk','WillsRoom.crystal.locked_roles.bin','WillsRoom.gold.victory_move_masks.bin','elite_four_room.gold_96tiles.bin','elite_four_room.crystal_palette_map.asm','elite_four_room.gold_metatiles.bin','elite_four_room.gold_collision.asm'])
def test_asset_mutation(staged,name):
    p=staged/STAGE/name;b=read_asset(p);write_asset(p, bytes([b[0]^1])+b[1:])
    with pytest.raises(ValueError,match='drift'): audit(staged)


@pytest.mark.parametrize('local_id,slot',[(216,'JOHTO_INVALID_ACTIVE_SLOT'),(217,'JOHTO_INVALID_ACTIVE_SLOT')])
def test_premature_activation(staged,local_id,slot):
    p=staged/'data/johto_stable_id_slots.asm'; lines=p.read_text().splitlines(keepends=True)
    for i,line in enumerate(lines):
        if '; $d0-$df' in line:
            cells,comment=line.split(';',1);fields=cells.strip()[3:].split(', ');fields[local_id-208]=str(slot);lines[i]='\tdb '+', '.join(fields)+' ;'+comment;break
    else: pytest.fail('stable ID row missing')
    p.write_text(''.join(lines))
    with pytest.raises(ValueError,match='Will/Koga active slot drift'): audit(staged)


@pytest.mark.parametrize('source,ordinal,target',[(LOBBY,3,WILL),(WILL,0,LOBBY),(WILL,1,'JOHTO_KOGAS_ROOM_LOCAL_ID')])
def test_premature_warp(staged,source,ordinal,target):
    p=staged/'engine/johto_pilot_runtime.asm';s=p.read_text();p.write_text(s.replace('JohtoRegisteredWarpRoutesEnd::',f'    db MAP_REGION_JOHTO, {source}, {ordinal}, MAP_REGION_JOHTO, {target}\nJohtoRegisteredWarpRoutesEnd::',1))
    with pytest.raises(ValueError,match='Will/Koga Warp drift'): audit(staged)


def test_premature_include(staged):
    p=staged/'main.asm';p.write_text(p.read_text()+f'\nINCLUDE "{STAGE}/runtime.asm"\n')
    with pytest.raises(ValueError,match='premature Will runtime include'): audit(staged)
