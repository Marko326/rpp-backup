import os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_olivine_403a import audit,grid,exterior_objects,beta_guard,ROOT,STAGE,MAPS
from johto_warp_field_entry_gate import registered_routes

def test_live_olivine():
    r=audit(reference=os.environ.get('GOLD_SOURCE_ROOT'))
    assert r['maps']==8 and r['reachable']==7 and r['roles']==544 and r['routes']==21

@pytest.mark.parametrize('k,n,i,t,w,h,b',MAPS)
def test_bad_grid_rejected(k,n,i,t,w,h,b):
    rt=(ROOT/STAGE/'runtime.asm').read_text();dispatch=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text()
    old=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w:02x}{2*h:02x}'
    with pytest.raises(AssertionError,match='width/height'):
        grid(ROOT,rt,dispatch.replace(old,f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w+2:02x}{2*h:02x}'),k,n,i,t,w,h)

def test_bad_city_ordinal_rejected():
    s=(ROOT/'data/johto_west_runtime_297.asm').read_text();assert 'db 17, 19, 1, JOHTO_REGISTERED_WARP_SELECTOR' in s
    with pytest.raises(AssertionError):exterior_objects(s.replace('db 17, 19, 1, JOHTO_REGISTERED_WARP_SELECTOR','db 17, 19, 0, JOHTO_REGISTERED_WARP_SELECTOR'))

def test_beta_warp_rejected():
    rt=(ROOT/STAGE/'runtime.asm').read_text();routes=registered_routes((ROOT/'engine/johto_pilot_runtime.asm').read_text());bad='MAP_REGION_JOHTO,JOHTO_OLIVINE_CITY_LOCAL_ID,10,MAP_REGION_JOHTO,JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID'
    with pytest.raises(AssertionError):beta_guard(rt,[*routes,bad])
