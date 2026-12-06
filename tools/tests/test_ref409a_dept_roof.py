import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_dept_roof_409a import audit

def test_live_roof():
    assert audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))['direction_cases']==1024
