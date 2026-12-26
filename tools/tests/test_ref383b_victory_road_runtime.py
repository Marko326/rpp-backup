from pathlib import Path
import os, shutil, sys
import pytest
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'tools'))
from johto_victory_road_383b_runtime import audit, STAGE

def test_private_runtime():
    assert audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))==16

@pytest.fixture
def staged(tmp_path):
    shutil.copytree(ROOT/STAGE,tmp_path/STAGE)
    for path in ('gfx/blocksets/johto_dark_cave_violet_gold.bst','constants/johto_fixed_map_ids.asm','data/johto_stable_id_slots.asm','engine/johto_pilot_runtime.asm','main.asm','data/johto_route26_stage/route26_roles.asm','data/johto_route26_stage/route26_policy.asm'):
        dst=tmp_path/path;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/path,dst)
    return tmp_path

@pytest.mark.parametrize('file,index,new,match', [('VictoryRoad.runtime.blk',26,13,'restored north block'),('VictoryRoad.runtime_roles.bin',113,0,'restored north role'),('VictoryRoad.runtime_move_masks.bin',133,0,'movement mask')])
def test_reject_unseal(staged,file,index,new,match):
    p=staged/STAGE/file; b=bytearray(p.read_bytes());b[index]=new;p.write_bytes(b)
    with pytest.raises(ValueError,match=match):audit(staged)

@pytest.mark.parametrize('path,old,new,match',[(str(STAGE/'victory_road_runtime.asm'),'db 10 ; #9 arrival','db 9 ; #9 arrival','runtime objects'),(str(STAGE/'victory_road_runtime.asm'),'    db $ff\n; Reference','    db 27, 0, 2\n    db $ff\n; Reference','warp policy'),('data/johto_route26_stage/route26_roles.asm','db 7, 17 ; #1','db 7, 16 ; #1','gate closure'),('data/johto_route26_stage/route26_policy.asm','call JohtoRoute26GateExternalExit381B','nop','collision guard'),('engine/johto_pilot_runtime.asm','JohtoRegisteredWarpRoutesEnd::','db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 0, MAP_REGION_KANTO, 1\nJohtoRegisteredWarpRoutesEnd::','live gate routing mismatch')])
def test_reject_unsafe_change(staged,path,old,new,match):
    p=staged/path;s=p.read_text();assert old in s;p.write_text(s.replace(old,new,1))
    with pytest.raises(ValueError,match=match):audit(staged)
