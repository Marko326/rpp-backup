import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_rocket_391a import audit

def test_live_rocket():
    assert audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))['maps']==4
