import os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_mahogany_405a import audit,grid,exterior_objects,door_dispatch,ROOT,STAGE,MAPS

def test_live_mahogany():
    r=audit(reference=os.environ.get('GOLD_SOURCE_ROOT'))
    assert r['maps']==3 and r['reachable']==3 and r['roles']==192 and r['routes']==9 and r['arrival_checks']==12

@pytest.mark.parametrize('k,n,i,t,w,h,b',MAPS)
def test_bad_grid_rejected(k,n,i,t,w,h,b):
    rt=(ROOT/STAGE/'runtime.asm').read_text();dispatch=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text()
    old=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w:02x}{2*h:02x}'
    with pytest.raises(AssertionError,match='width/height'):
        grid(ROOT,rt,dispatch.replace(old,f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w+2:02x}{2*h:02x}'),k,n,i,t,w,h)

def test_bad_lake_ordinal_rejected():
    east=(ROOT/'data/johto_east_runtime_300.asm').read_text();lake=(ROOT/'data/johto_lake_of_rage_321.asm').read_text()
    with pytest.raises(AssertionError):exterior_objects(east,lake.replace('db 3, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR','db 3, 7, 1, JOHTO_REGISTERED_WARP_SELECTOR'))

def test_bad_door_dispatch_rejected():
    pilot=(ROOT/'engine/johto_pilot_runtime.asm').read_text();table=(ROOT/'data/johto_cherrygrove_stage/runtime.asm').read_text().rsplit('\n.doors\n',1)[1]
    with pytest.raises(AssertionError):door_dispatch(pilot,table.replace('JOHTO_LAKE_OF_RAGE_LOCAL_ID, 27, 31','JOHTO_LAKE_OF_RAGE_LOCAL_ID, 27, 30'))
