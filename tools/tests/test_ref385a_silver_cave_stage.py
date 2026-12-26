try:
    from tools.johto_png_assets import read_asset, write_asset, source_path
except ImportError:
    from johto_png_assets import read_asset, write_asset, source_path
from pathlib import Path
import os
import shutil
import sys
import pytest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_silver_cave_385a_stage import audit, STAGE, CONTRACT, MAPS, ROLES, seam_contract
from johto_route27_380a_stage import audit as audit_380
from johto_route26_381a_stage import audit as audit_381


def test_source_and_seams():
    c=audit(ROOT); g=c['editions']['gold']; m=g['maps']
    assert [v[2] for v in MAPS]==list(range(197,205))
    assert sum(len(v['warps']) for v in m.values())==18
    assert len(g['family_warps'])==17 and len(g['gate_west'])==2
    assert [(v['offset_blocks'],v['source_index'],v['destination_index'],v['rows'],v['buffer_bytes']) for v in g['candidate_strips']]==[(-9,137,0,12,390),(9,0,335,9,624)]
    assert g['foot_route_preview']['reachable_seam_rows']==[12,13]
    assert g['foot_route_preview']['outside_rows']==[30,31]
    assert m['SILVER_CAVE_ROOM_2']['counts']['WATERFALL']==52
    assert m['SILVER_CAVE_ROOM_2']['counts']['WATER']==88
    assert c['edition_differences']['SILVER_CAVE_ROOM_1']==c['edition_differences']['SILVER_CAVE_ROOM_2']=={'block_cells':3,'role_cells':3}
    assert c['activation_policy']['all_eight_maps']=='active'
    assert c['activation_policy']['cave_mouth']=='open'
    assert c['activation_policy']['center_2f']=='closed'


def test_independent_reference_and_historical_extractor():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref: pytest.skip('reference package not supplied')
    audit(ROOT,ref)
    # The shared reader gained Gold support, but the frozen 380/381 Crystal
    # contracts must remain byte-for-byte unchanged with the original defaults.
    audit_380(ROOT,Path(ref)/'crystal');audit_381(ROOT,Path(ref)/'crystal')


@pytest.fixture
def staged(tmp_path):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE)
    for name in ('constants/johto_fixed_map_ids.asm','data/johto_stable_id_slots.asm',
                 'engine/johto_pilot_runtime.asm','data/johto_pilot_source_resources.asm','main.asm',
                 'data/johto_route26_stage/route26_roles.asm','gfx/blocksets/johto_route23.bst',
                 'gfx/tilesets/johto_route23.bin','color/tilesets/johto_route23.asm'):
        p=tmp_path/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source_path(ROOT/name),source_path(p))
    return tmp_path


@pytest.mark.parametrize('name',[CONTRACT,'Route28.gold.blk','SilverCaveOutside.gold_roles.bin','SilverCaveRoom1.crystal.blk','SilverCaveRoom2.gold_roles.bin','dark_cave.gold_96tiles.png','kanto.gold_palette_map.asm'])
def test_resource_corruption(staged,name):
    p=staged/STAGE/name;b=read_asset(p);write_asset(p, bytes([b[0]^1])+b[1:]);assert read_asset(p)!=b
    with pytest.raises(ValueError,match='drift'):audit(staged)


def test_premature_slot(staged):
    p=staged/'data/johto_stable_id_slots.asm';s=p.read_text();lines=s.splitlines(keepends=True)
    for i,line in enumerate(lines):
        if '; $c0-$cf' in line:
            fields,comment=line.split(';',1);cells=fields.strip()[3:].split(', ')
            assert cells[5]=='101';cells[5]='JOHTO_INVALID_ACTIVE_SLOT';lines[i]='\tdb '+', '.join(cells)+' ;'+comment;break
    else:pytest.fail('stable ID row missing')
    p.write_text(''.join(lines));assert p.read_text()!=s
    with pytest.raises(ValueError,match='Silver Cave active slot'):audit(staged)


def test_premature_warp(staged):
    p=staged/'engine/johto_pilot_runtime.asm';s=p.read_text();p.write_text(s.replace('JohtoRegisteredWarpRoutesEnd::','db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 6, MAP_REGION_JOHTO, JOHTO_ROUTE_28_LOCAL_ID\nJohtoRegisteredWarpRoutesEnd::',1));assert p.read_text()!=s
    with pytest.raises(ValueError,match='Silver Cave Warp registration'):audit(staged)


def test_premature_direct_connection(staged):
    p=staged/'data/johto_pilot_source_resources.asm';s=p.read_text();p.write_text(s.replace('JohtoPilotSourceConnectionsEnd::','db MAP_REGION_JOHTO, JOHTO_ROUTE_28_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID\nJohtoPilotSourceConnectionsEnd::',1));assert p.read_text()!=s
    with pytest.raises(ValueError,match='Silver Cave source connections'):audit(staged)


def test_premature_include(staged):
    p=staged/'main.asm';p.write_text(p.read_text()+'\nINCBIN "data/johto_silver_cave_stage/Route28.gold.blk"\n')
    with pytest.raises(ValueError,match='Silver Cave runtime include'):audit(staged)


def test_gate_west_stays_closed(staged):
    p=staged/'data/johto_route26_stage/route26_roles.asm';s=p.read_text();p.write_text(s.replace('JohtoRoute26GateClosedExits381B::','JohtoRoute26GateClosedExits381B::\n    db 7, 1',1));assert p.read_text()!=s
    with pytest.raises(ValueError,match='spatial closure'):audit(staged)


def test_runtime_reuse_cannot_be_claimed_on_different_tiles(staged):
    p=staged/'gfx/tilesets/johto_route23.bin';b=read_asset(p);write_asset(p, bytes([b[0]^1])+b[1:])
    with pytest.raises(ValueError,match='KANTO runtime graphics mismatch'):audit(staged)


def test_seam_mismatched_row_is_rejected():
    c=audit(ROOT);m=c['editions']['gold']['maps'];g={sym:[ROLES[v] for v in read_asset(ROOT/STAGE/f"{v['name']}.gold_roles.bin")] for sym,v in m.items()}
    f={f"{v['name']}.gold.blk":read_asset(ROOT/STAGE/f"{v['name']}.gold.blk") for v in m.values()}
    g['ROUTE_28'][12*40]='WALL'
    with pytest.raises(ValueError,match='mismatched seam collision'):seam_contract(m,g,f,'gold')
