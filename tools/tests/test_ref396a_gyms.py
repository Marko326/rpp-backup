import os
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import re
import pytest
from johto_gyms_396a import audit, live_gym_grid, MAPS, ROOT, STAGE, sym

def test_live_gyms():
    report=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert report['maps']==9 and report['routes']==60

    assert report['live_grids']==9 and report['entrance_checks']==16

@pytest.mark.parametrize('k,name,i,t,w,h,_', MAPS)
def test_transposed_live_grid_rejected(k,name,i,t,w,h,_):
    rt=(ROOT/STAGE/'runtime.asm').read_text()
    actual=name+('.runtime_roles.bin' if k in ('ECRUTEAK_GYM','BLACKTHORN_GYM_1F') else '.gold_roles.bin')
    # Inject the exact original bug in the selected runtime dispatch branch.
    label='Johto'+name+'RuntimeRoles'
    bad,n=re.subn(r'(ld hl, '+label+r'\s*\n(?:\s*call JohtoBlackthornSelectRoles396D\s*\n)?\s*ld de, )\$[0-9a-fA-F]{4}',lambda m:m[1]+f'${2*h:02x}{2*w:02x}',rt,count=1)
    assert n==1 and bad!=rt
    with pytest.raises(AssertionError,match='live grid DE width/height'):
        live_gym_grid(ROOT,bad,k,name,w,h,actual)


def test_cianwood_strength_geometry():
    report=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert report['strength_checks']==960

def test_cianwood_strength_wrong_object_rejected():
    from johto_gyms_396a import audit_cianwood_strength396c
    rt=(ROOT/STAGE/'runtime.asm').read_text()
    bad=rt.replace('object SPRITE_BOULDER, 3, 7, STAY, BOULDER_MOVEMENT_BYTE_2, $2',
                   'object SPRITE_BOULDER, 3, 6, STAY, BOULDER_MOVEMENT_BYTE_2, $2',1)
    assert bad!=rt
    with pytest.raises(AssertionError,match='Cianwood live object table'):
        audit_cianwood_strength396c(ROOT,bad)

def test_cianwood_strength_wrong_grid_rejected():
    from johto_gyms_396a import audit_cianwood_strength396c
    rt=(ROOT/STAGE/'runtime.asm').read_text()
    bad=rt.replace('ld hl, JohtoCianwoodGymRuntimeRoles\n    ld de, $0a12',
                   'ld hl, JohtoCianwoodGymRuntimeRoles\n    ld de, $120a',1)
    assert bad!=rt
    with pytest.raises(AssertionError,match='live grid DE width/height'):
        audit_cianwood_strength396c(ROOT,bad)
