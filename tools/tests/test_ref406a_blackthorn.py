import os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_blackthorn_406a import audit,grid,exterior_objects,door_dispatch,descriptor_bank,ROOT,STAGE,MAPS

def test_live_blackthorn():
    r=audit(reference=os.environ.get('GOLD_SOURCE_ROOT'))
    assert r['maps']==4 and r['reachable']==4 and r['roles']==288 and r['routes']==12 and r['arrival_checks']==16

@pytest.mark.parametrize('k,n,i,t,w,h,b',MAPS)
def test_bad_grid_rejected(k,n,i,t,w,h,b):
    rt=(ROOT/STAGE/'runtime.asm').read_text();dispatch=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text()
    old=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w:02x}{2*h:02x}'
    with pytest.raises(AssertionError,match='width/height'):
        grid(ROOT,rt,dispatch.replace(old,f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w+2:02x}{2*h:02x}'),k,n,i,t,w,h)

def test_wrong_mart_destination_rejected():
    city=(ROOT/'data/johto_blackthorn_runtime_326.asm').read_text()
    with pytest.raises(AssertionError):exterior_objects(city.replace('db 29, 15, 1, JOHTO_REGISTERED_WARP_SELECTOR','db 29, 15, 0, JOHTO_REGISTERED_WARP_SELECTOR'))

def test_wrong_door_rejected():
    pilot=(ROOT/'engine/johto_pilot_runtime.asm').read_text();table=(ROOT/'data/johto_cherrygrove_stage/runtime.asm').read_text().rsplit('\n.doors\n',1)[1]
    with pytest.raises(AssertionError):door_dispatch(pilot,table.replace('JOHTO_BLACKTHORN_CITY_LOCAL_ID, 13, 21','JOHTO_BLACKTHORN_CITY_LOCAL_ID, 13, 20'))

def test_wrong_descriptor_bank_rejected():
    main=(ROOT/'main.asm').read_text();desc=(ROOT/'data/johto_header_descriptors.asm').read_text()
    with pytest.raises(AssertionError):descriptor_bank(ROOT,main.replace('Relocated Johto Header Descriptors 406A", ROMX, BANK[$44]','Relocated Johto Header Descriptors 406A", ROMX, BANK[$41]'),desc)

def test_unprotected_far_mapper_rejected():
    main=(ROOT/'main.asm').read_text();desc=(ROOT/'data/johto_header_descriptors.asm').read_text()
    with pytest.raises(AssertionError):descriptor_bank(ROOT,main,desc.replace('push bc\n\tcallab GetJohtoActiveSlot','callab GetJohtoActiveSlot'))
