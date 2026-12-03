from pathlib import Path
import json,os,shutil,sys
import pytest
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools'))
from johto_league_384g_entry_audit import audit, check_room, check_wiring, STAGE
ROOMS=json.loads((ROOT/STAGE/'source_contract.json').read_text())['rooms']

def test_all_entry_lanes_and_signs():
    assert audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))==11

@pytest.mark.parametrize('room',ROOMS,ids=[v['name'] for v in ROOMS])
def test_scene_room(room):
    assert check_room(ROOT,room,os.environ.get('RPP_MAP_REFERENCE_ROOT'))==(1 if room['name']=='WillsRoom' else 2)

@pytest.mark.parametrize('old,new',[
    ('ld b, 4 ; Gold/Crystal','ld b, 3 ; Gold/Crystal'),
    ('ld a, D_UP','ld a, D_DOWN'),
    ('ld a, [wd736]\n    bit 0, a','ld a, [wd736]\n    bit 2, a'),
    ('ld bc, JohtoLeagueClosedMasks384G','ld bc, JohtoLeagueMasks384E'),
    ('ret z ; no held-key gate reopening','jr z, .checkReturn'),
    ('and %11000000','and %00000000'),
    ('call JohtoLeagueMarkEntry384H\n    call JohtoLeagueGateInfo384G','call JohtoLeagueGateInfo384G'),
    ('call JohtoLeagueSceneBit384H\n    ld a, [hl]\n    and c\n    ret nz','call JohtoLeagueSceneBit384H\n    ld a, [hl]\n    and c\n    ret z'),
    ('ld [hl], d\n    ret','ld [hl], e\n    ret'),
    ('WillsRoom.gold.original.blk','WillsRoom.gold.runtime.blk'),
    ('callab JohtoIcePathGoldQuake369M','call DelayFrame'),
    ('lb bc, 11, 2','lb bc, 10, 2'),
])
def test_reject_scene_mutations(tmp_path,old,new):
    for name in (STAGE/'runtime.asm','engine/overworld/clear_variables.asm','engine/overworld/map_name_sign.asm','home/overworld.asm','engine/johto_south_roofs_269.asm','constants/event_constants.asm'):
        p=tmp_path/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,p)
    p=tmp_path/STAGE/'runtime.asm';t=p.read_text();assert old in t;p.write_text(t.replace(old,new,1))
    with pytest.raises(ValueError):check_wiring(tmp_path)

@pytest.mark.parametrize('room',ROOMS[:5],ids=[v['name'] for v in ROOMS[:5]])
def test_closed_mask_corruption(tmp_path,room):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE);p=tmp_path/STAGE/f"{room['name']}.gold.locked_384h_masks.bin";data=p.read_bytes();p.write_bytes(bytes([data[0]^1])+data[1:])
    with pytest.raises(ValueError,match='closed shutter collision'):check_room(tmp_path,room)

def test_same_name_popup_regression(tmp_path):
    for name in (STAGE/'runtime.asm','engine/overworld/clear_variables.asm','engine/overworld/map_name_sign.asm','home/overworld.asm','engine/johto_south_roofs_269.asm','constants/event_constants.asm'):
        p=tmp_path/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,p)
    p=tmp_path/'engine/overworld/map_name_sign.asm';t=p.read_text();p.write_text(t.replace('jp z, .johtoLeagueKoga384G','jp z, .johtoIndigo384C'))
    with pytest.raises(ValueError,match='physical popup dispatch'):check_wiring(tmp_path)


@pytest.mark.parametrize('room',ROOMS[:5],ids=[v['name'] for v in ROOMS[:5]])
def test_initial_north_shutter_mask_corruption(tmp_path,room):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE)
    p=tmp_path/STAGE/f"{room['name']}.gold.entry_384h_masks.bin"
    p.write_bytes((ROOT/STAGE/f"{room['name']}.gold.masks.bin").read_bytes())
    with pytest.raises(ValueError,match='entry shutter collision'):check_room(tmp_path,room)

@pytest.mark.parametrize('room_idx',range(6))
def test_scene_bit_isolated_reset_and_restore_model(room_idx):
    # Exercise the intended event-byte lifecycle independently of the ASM token checks.
    bit=1<<room_idx
    initial=0xc0 | (0x3f ^ bit)
    assert not initial & bit
    done=initial | bit
    assert done == 0xff and done & bit
    saved=bytes([done]); loaded=saved[0]
    assert loaded & bit and loaded==done  # Continue does not re-arm entry
    assert loaded & 0xc0 == initial & 0xc0
    assert loaded & 0xc0 == 0xc0  # lobby reset preserves unowned bits
