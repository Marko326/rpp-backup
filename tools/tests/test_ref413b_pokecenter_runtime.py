"""Runtime source checks; no ROM build or emulator."""
import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_pokecenter_413b import audit

def test_center_2f_runtime():
    r=audit(reference=os.environ.get('GOLD_SOURCE_ROOT') or os.environ.get('RPP_GOLD_ROOT'))
    assert (r['maps'],r['static_routes'],r['dynamic_return_handlers'])==(244,835,1)
    assert r['movement_cases']==8872 and r['return_cases']==72
    assert r['ladder_edge_cases']==9056
