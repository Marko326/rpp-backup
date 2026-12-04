import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_fast_ship_395a import audit
def test_live_fast_ship():
    r=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert r['maps']==9 and r['routes']==41 and r['dormant_warps']==3 and r['stairs']==10
