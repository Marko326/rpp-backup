import sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_tower_guide_411e import ROOT, ST, audit, audit_init, audit_bike, GATE

def test_all_init_and_bike():
    pixels,steps=audit()
    assert pixels=={'lobby':(64,44),'elevator entry':(64,44),'elevator exit':(80,60),'hallway entry':(64,76)} and steps==36

@pytest.mark.parametrize('old,new',[
    ('call JohtoTowerGuideInitPairSprite','call UpdateSprites'),
    ('ld [Sprite01YPixels], a','ld [Sprite01XStepVector], a'),
    ('ld [Sprite01XPixels], a','ld [Sprite01YStepVector], a'),
    ('sub 4\n    ld [Sprite01YPixels], a','sub 0\n    ld [Sprite01YPixels], a'),
    ('ld [Sprite01FacingDirection], a','ld [Sprite01AnimFrameCounter], a'),
    ('ld [hSpriteAnimFrameCounter], a','ld [Sprite01AnimFrameCounter], a'),
    ('pop de\n    pop hl\n    push de','pop hl\n    pop de\n    push de'),
])
def test_init_faults(old,new):
    code=(ROOT/ST/'guide.asm').read_text();assert old in code
    with pytest.raises(AssertionError):audit_init(code.replace(old,new,1))

@pytest.mark.parametrize('replacement',['JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID','JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID'])
def test_gate_fault(replacement):
    code=(ROOT/'home/rom0_relief_349.asm').read_text()
    with pytest.raises(AssertionError):audit_bike(ROOT,code.replace('cp '+GATE,'cp '+replacement,1))
