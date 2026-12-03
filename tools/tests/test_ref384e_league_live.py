from pathlib import Path
import os,sys,pytest,shutil
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools'))
from johto_league_384e_audit import audit, STAGE, audit_arrivals, check_arrival_loader

def test_live_league():
    c=audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'));assert len(c['rooms'])==6

@pytest.mark.parametrize('name',['WillsRoom.gold.runtime.blk','LancesRoom.gold.masks.bin','HallOfFame.gold.roles.bin','Lobby.live_masks.bin'])
def test_corruption(name,tmp_path):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE);p=tmp_path/STAGE/name;b=p.read_bytes();p.write_bytes(bytes([b[0]^1])+b[1:])
    with pytest.raises(ValueError,match='resource drift'):audit(tmp_path)


def test_all_league_destination_coordinates():
    c=audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    rows=audit_arrivals(ROOT,c)
    assert len(rows)==26
    assert ('WILLS_ROOM',2,(4,2),'KOGAS_ROOM',1,(4,17)) in rows
    assert ('KOGAS_ROOM',1,(4,17),'WILLS_ROOM',2,(4,2)) in rows
    assert ('LANCES_ROOM',3,(4,0),'HALL_OF_FAME',1,(4,13)) in rows


def test_missing_same_tileset_registration_is_rejected(tmp_path):
    for rel in ('data/dungeon_tilesets.asm','engine/overworld/tileset_header.asm'):
        dst=tmp_path/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,dst)
    p=tmp_path/'data/dungeon_tilesets.asm'
    p.write_text(p.read_text().replace('JOHTO_ELITE_FOUR_ROOM, ',''))
    with pytest.raises(ValueError,match='same-tileset destination XY'):check_arrival_loader(tmp_path)


def test_continue_guard_is_required(tmp_path):
    for rel in ('data/dungeon_tilesets.asm','engine/overworld/tileset_header.asm'):
        dst=tmp_path/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,dst)
    p=tmp_path/'engine/overworld/tileset_header.asm'
    p.write_text(p.read_text().replace('cp $ff','cp $fe'))
    with pytest.raises(ValueError,match='Continue guard'):check_arrival_loader(tmp_path)
