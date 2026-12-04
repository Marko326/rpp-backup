"""REF-389A independent Gold and live route checks."""
import os, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_lighthouse_389a import audit, MAPS

def test_live_lighthouse():
    reachable=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert all(reachable[k]>0 for k,*_ in MAPS)
