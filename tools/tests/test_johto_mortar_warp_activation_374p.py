from pathlib import Path
import importlib.util
root=Path(__file__).resolve().parents[2]
p=root/'tools/johto_mortar_warp_activation_374p_audit.py'
spec=importlib.util.spec_from_file_location('mortar_p',p)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def test_live_dispatch():
    assert not m.audit(root)

def test_old_ref374o_bug_is_detected():
    p='engine/johto_pilot_runtime.asm';s=(root/p).read_text()
    old=s.replace('ld e, 2 ; E=2: both B1F Gold ladders STEP_ON',
                  'ld e, 0 ; two Gold ladders are STEP_IN')
    assert old!=s and m.audit(root,{p:old})

def test_four_map_direct_warp_regressions():
    p='engine/johto_pilot_runtime.asm';s=(root/p).read_text()
    mutations=[
        ('ld e, 2 ; E=2: immediate STEP_ON for all six Gold inner cave/ladders','ld e, 0'),
        ('ld e, 2 ; E=2: four return/deep ladders','ld e, 0'),
        ('ld e, 2 ; E=2: 2F ladder to 1FInside','ld e, 0'),
        ('ret nz ; E=1: two Gold DOWN carpets','ret z ; wrongly trigger carpet'),
        ('ret nz ; E=1: 2F DOWN carpet to 1FOutside','ret z ; wrongly trigger carpet'),
        ('ret nz ; E=1: Route42 DOWN carpet; never auto-warp on arrival','ret z ; wrongly trigger carpet'),
    ]
    for needle,change in mutations:
        assert needle in s
        assert m.audit(root,{p:s.replace(needle,change,1)}),needle

def test_global_warp_dispatch_regression():
    p='home/overworld.asm';s=(root/p).read_text()
    import re
    old,n=re.subn(r'(cp 2\s+jr z, \.northGoldStepOnDoor)',lambda x:x.group(0).replace('cp 2','cp 3'),s,count=1)
    assert n==1
    assert old!=s and m.audit(root,{p:old})

def test_cave_list_does_not_accidentally_globally_allow_warps():
    p='data/warp_tile_ids.asm';s=(root/p).read_text()
    assert m.audit(root,{p:s.replace('JohtoDarkCaveWarpTileIDs: db $ff','JohtoDarkCaveWarpTileIDs: db $10,$ff')})
