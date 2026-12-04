import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_dept_store_394a import audit

def test_live_dept_store():
    result=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert result['maps']==7 and result['stairs']==16 and result['routes']==23
