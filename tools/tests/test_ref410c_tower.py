import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_battle_tower_410c import audit

def test_live_tower():
    assert audit()['status']=='PASS_STATIC_ONLY'
