import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_seer_409c import audit

def test_live_seer():
    assert audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))['city_blocks']==8
