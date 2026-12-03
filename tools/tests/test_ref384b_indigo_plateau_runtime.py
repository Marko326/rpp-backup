from pathlib import Path
import os
import shutil
import sys
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_indigo_plateau_384b_runtime import audit, RUNTIME, STAGE, NAME


def test_private_lobby_runtime():
    assert audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))==117


@pytest.fixture
def staged(tmp_path):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE)
    for f in ('constants/johto_fixed_map_ids.asm','data/johto_stable_id_slots.asm','engine/johto_pilot_runtime.asm','main.asm','data/johto_route23_stage/Route23.gold_roles.bin','data/johto_route23_stage/Route23.move_masks.bin'):
        dest=tmp_path/f;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/f,dest)
    return tmp_path


@pytest.mark.parametrize('file,index,mask,expected',[
    (NAME+'.runtime_move_masks.bin',13*18,8,'lobby movement mask'),
    (NAME+'.runtime_move_masks.bin',3*18+14,4,'lobby movement mask'),
    (NAME+'.runtime_move_masks.bin',13*18+5,4,'lobby movement mask'),
    (NAME+'.runtime_move_masks.bin',8*18+6,8,'lobby movement mask'),
    ('Route23.lobby_candidate_move_masks.bin',109,8,'Route23 candidate mask'),
    ('Route23.lobby_candidate_move_masks.bin',129,8,'Route23 candidate mask'),
    ('Route23.lobby_candidate_move_masks.bin',150,8,'Route23 candidate mask'),
])
def test_collision_negative(staged,file,index,mask,expected):
    p=staged/STAGE/file;v=bytearray(p.read_bytes());v[index]^=mask;p.write_bytes(v)
    with pytest.raises(ValueError,match=expected):audit(staged)


@pytest.mark.parametrize('old,new,expected',[
    ('db 7, 9','db 9, 7','header'),
    ('db 13, 6, 1,','db 13, 6, 0,','object ordinal'),
    ('cp 14\n    jr nc, .bad','cp 15\n    jr nc, .bad','index bounds'),
    ('cp PLAYER_DIR_DOWN\n    ret nz\n    ld e, 1','cp PLAYER_DIR_UP\n    ret nz\n    ld e, 1','carpet direction'),
    ('cp PLAYER_DIR_UP\n    ret nz\n    ld e, 2','cp PLAYER_DIR_DOWN\n    ret nz\n    ld e, 2','door direction'),
    ('and d\n    jr z, .done','and d\n    jr nz, .done','land lookup'),
    ('JOHTO_ROUTE_23_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID','JOHTO_ROUTE_23_LOCAL_ID, 2, MAP_REGION_JOHTO, JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID','reciprocal Warp'),
])
def test_asm_negative(staged,old,new,expected):
    p=staged/RUNTIME;t=p.read_text();assert old in t;p.write_text(t.replace(old,new,1))
    with pytest.raises(ValueError,match=expected):audit(staged)


def test_bank_negative(staged):
    p=staged/'main.asm';p.write_text(p.read_text().replace('BANK[$58]','BANK[$57]'))
    with pytest.raises(ValueError,match='bank reservation'):audit(staged)


def test_public_reference_negative(staged):
    p=staged/'data/invalid_lobby_reference.asm';p.write_text('dw JohtoIndigoPlateauRuntimeHeader384B\n')
    with pytest.raises(ValueError,match='unreviewed public'):audit(staged)
