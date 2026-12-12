import os, sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_battle_tower_411a import ROOT,audit,audit_elevator_lateral

def test_live_411a():
    r=audit(ROOT)
    assert r['maps']==240 and r['warps']==814 and r['indoor_slots']==87 and r['indoor_warps']==13

def test_original_411a():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref:pytest.skip('verified Gold/Crystal source required')
    assert audit(ROOT,Path(ref))['status']=='PASS_STATIC_REFERENCE'


def test_elevator_lateral_live():
    assert audit_elevator_lateral(ROOT)==6


@pytest.mark.parametrize('old,new',[
    ('PLAYER_DIR_RIGHT, 0, 3','PLAYER_DIR_RIGHT, 3, 3'),
    ('PLAYER_DIR_LEFT, 3, 3','PLAYER_DIR_LEFT, 0, 3'),
    ('PLAYER_DIR_RIGHT, 1, 3, 3','PLAYER_DIR_RIGHT, 1, 3, 2'),
    ('PLAYER_DIR_LEFT, 2, 3, 3','PLAYER_DIR_LEFT, 2, 3, 1'),
    ('PLAYER_DIR_RIGHT, 1, 3','PLAYER_DIR_RIGHT, 2, 3'),
    ('PLAYER_DIR_LEFT, 2, 3','PLAYER_DIR_LEFT, 1, 3'),
])
def test_elevator_lateral_regression(old,new):
    text=(ROOT/'data/johto_vertical_gate_runtime_314.asm').read_text()
    prefix='    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, '
    assert prefix+old in text
    with pytest.raises(AssertionError):
        audit_elevator_lateral(ROOT,profiles=text.replace(prefix+old,prefix+new,1))
