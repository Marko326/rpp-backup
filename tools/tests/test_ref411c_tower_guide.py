import sys,shutil
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_tower_guide_411c import audit,ROOT,ST

def test_all_paired_paths():
    assert audit()==dict(Lobby=6,ElevatorIn=1,ElevatorOut=1,Hall15=6,Hall13=4,Hall9=4,Hall7=6,Hall5=8)

@pytest.mark.parametrize('old,new',[
    ('db NPC_MOVEMENT_UP, 6, $ff','db NPC_MOVEMENT_RIGHT, 6, $ff'),
    ('db 0, 1, D_UP, 6, $ff','db 0, 1, D_UP, 5, $ff'),
    ('db 15, 16, LEFT, PLAYER_DIR_RIGHT','db 15, 14, LEFT, PLAYER_DIR_RIGHT'),
    ('db 0, 1, D_UP, 1, D_RIGHT, 4, D_DOWN, 1, $ff','db 0, 1, D_UP, 1, D_LEFT, 4, D_DOWN, 1, $ff'),
    ('ld [Sprite01SpriteStateData2 + $0a], a','ld [wTowerGuideWait], a'),
    ('call EndNPCMovementScript','call MoveSprite'),
])
def test_broken_routes_fail(tmp_path,old,new):
    shutil.copytree(ROOT/ST,tmp_path/ST)
    p=tmp_path/ST/'guide.asm';s=p.read_text();assert old in s;p.write_text(s.replace(old,new,1))
    with pytest.raises(AssertionError):audit(tmp_path)
