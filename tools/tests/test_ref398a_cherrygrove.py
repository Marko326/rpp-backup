import os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_cherrygrove_398a import audit,grid,ROOT,STAGE,MAPS

def test_live_cherrygrove():
    assert audit(reference=os.environ.get('GOLD_SOURCE_ROOT'))['routes']==15

@pytest.mark.parametrize('k,n,i,t,w,h,b',MAPS)
def test_bad_grid_rejected(k,n,i,t,w,h,b):
    rt=(ROOT/STAGE/'runtime.asm').read_text();dispatch=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text()
    old=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w:02x}{2*h:02x}'
    # Square maps need a deliberately invalid stride rather than a transpose.
    new=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*h if w!=h else 2*w+2:02x}{2*w:02x}'
    assert old in dispatch
    with pytest.raises(AssertionError,match='width/height'):
        grid(ROOT,rt,dispatch.replace(old,new),k,n,i,t,w,h)
