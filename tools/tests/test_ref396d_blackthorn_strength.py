"""Source/geometry mutations for the Blackthorn gym puzzle; no ROM execution."""
import os, shutil, sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_blackthorn_strength_396d import audit, ROOT, STAGE

def test_live_blackthorn_puzzle():
    report=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert report['states']==8 and report['stones']==6 and report['designated_drops']==3
    assert {row[0] for row in report['solution']}=={1,2,3}

@pytest.mark.parametrize('file,old,new,message',[
 ('blackthorn_strength_396d.asm','db 3, 8, $04','db 5, 2, $04','live drop pairs'),
 ('blackthorn_strength_396d.asm','dw JohtoBlackthornPartialRoles396D + 2 * 180','dw JohtoBlackthornPartialRoles396D + 1 * 180','role pointer order'),
 ('blackthorn_strength_396d.asm','and $e3\n    or $20','and $ff\n    or $20','state mask'),
 ('runtime.asm','object SPRITE_BOULDER, 8, 2, STAY, BOULDER_MOVEMENT_BYTE_2, $1','object SPRITE_BOULDER, 8, 1, STAY, BOULDER_MOVEMENT_BYTE_2, $1','six live stones'),
 ('runtime.asm','call JohtoBlackthornSelectRoles396D\n    ld de, $0a12','nop\n    ld de, $0a12','live role selector'),
])
def test_corrupted_live_binding_rejected(tmp_path,file,old,new,message):
    stage=tmp_path/STAGE;stage.parent.mkdir(parents=True)
    shutil.copytree(ROOT/STAGE,stage)
    for rel in ('data/johto_league_stage','data/johto_header_descriptors.asm','engine/overworld/push_boulder.asm','constants/event_constants.asm'):
        src=ROOT/rel;dst=tmp_path/rel;dst.parent.mkdir(parents=True,exist_ok=True)
        dst.symlink_to(src,target_is_directory=src.is_dir())
    p=stage/file;s=p.read_text();assert old in s;p.write_text(s.replace(old,new,1))
    with pytest.raises(AssertionError,match=message):audit(tmp_path)

def test_corrupted_partial_state_rejected(tmp_path):
    stage=tmp_path/STAGE;stage.parent.mkdir(parents=True)
    shutil.copytree(ROOT/STAGE,stage)
    dst=tmp_path/'data/johto_league_stage';dst.symlink_to(ROOT/'data/johto_league_stage',target_is_directory=True)
    p=stage/'BlackthornGym1F.partial_roles396d.bin';b=bytearray(p.read_bytes());b[180+1]^=1;p.write_bytes(b)
    with pytest.raises(AssertionError,match='partial visual/collision state 1'):audit(tmp_path)
