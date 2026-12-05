import os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_new_bark_397a import audit,grid,ROOT,STAGE,MAPS

def test_live_new_bark():
    assert audit(reference=os.environ.get('GOLD_SOURCE_ROOT'))['routes']==14

@pytest.mark.parametrize('k,n,i,t,w,h,b',MAPS[:3])
def test_transposed_grid_rejected(k,n,i,t,w,h,b):
    rt=(ROOT/STAGE/'runtime.asm').read_text()
    old=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w:02x}{2*h:02x}'
    new=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*h:02x}{2*w:02x}'
    assert old in rt
    with pytest.raises(AssertionError,match='width/height'):
        grid(ROOT,rt.replace(old,new),k,n,i,w,h)
