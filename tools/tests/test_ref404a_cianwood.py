import os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_cianwood_404a import audit,grid,exterior_objects,warp_detector_bank,ROOT,STAGE,MAPS

def test_live_cianwood():
    r=audit(reference=os.environ.get('GOLD_SOURCE_ROOT'))
    assert r['maps']==4 and r['reachable']==4 and r['roles']==256 and r['routes']==12 and r['arrival_checks']==16

@pytest.mark.parametrize('k,n,i,t,w,h,b',MAPS)
def test_bad_grid_rejected(k,n,i,t,w,h,b):
    rt=(ROOT/STAGE/'runtime.asm').read_text();dispatch=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text()
    old=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w:02x}{2*h:02x}'
    with pytest.raises(AssertionError,match='width/height'):
        grid(ROOT,rt,dispatch.replace(old,f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w+2:02x}{2*h:02x}'),k,n,i,t,w,h)

def test_bad_city_ordinal_rejected():
    s=(ROOT/'data/johto_west_sea_runtime_299.asm').read_text()
    with pytest.raises(AssertionError):exterior_objects(s.replace('db 41, 17, 0, JOHTO_REGISTERED_WARP_SELECTOR','db 41, 17, 1, JOHTO_REGISTERED_WARP_SELECTOR'))


def test_detector_wrong_bank_rejected():
    main=(ROOT/'main.asm').read_text()
    with pytest.raises(AssertionError,match='detector bank'):
        warp_detector_bank(ROOT,main.replace('"Relocated Warp Tile Detector 404A", ROMX, BANK[$44]','"Relocated Warp Tile Detector 404A", ROMX, BANK[$41]'))
