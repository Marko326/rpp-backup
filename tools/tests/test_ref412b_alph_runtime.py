"""Registered-room and 412C physical-route static checks."""
import os, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_alph_crystal_412b import ROOT, RUN, audit, parse_land
import json

def test_live_412b():
    r=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    assert r['registered_maps']==240 and r['new_hidden_rooms']==8
    assert r['active_hidden_room_routes']==24 and r['directional_routes']==814
    assert r['movement_cases']>6000 and not r['rom_built']

def test_pit_wall_bounds_and_carpet():
    maps=json.loads((ROOT/'data/johto_alph_crystal_preflight/contract.json').read_text())['proposed_maps_detail']
    execute=parse_land(ROOT,maps)
    assert execute(232,3,2,8)==0 # PIT above, fall dispatch
    assert execute(232,3,8,4)==0 # standable DOWN carpet
    assert execute(232,3,9,4)==1 # closed boundary
    assert execute(233,255,0,1)==1
    assert execute(240,0,0,1)==1 # invalid map


def test_412c_live_count_and_receiver_only():
    from johto_warp_field_entry_gate import warp_objects, registered_routes
    contract=json.loads((ROOT/'data/johto_alph_crystal_preflight/contract.json').read_text())
    maps=contract['proposed_maps_detail']; routes=contract['routes']
    pilot=(ROOT/'engine/johto_pilot_runtime.asm').read_text()
    assert 'ASSERT JOHTO_REGISTERED_WARP_COUNT == 814' in pilot
    assert 'callab GetJohtoActiveSlot' in pilot.split('JohtoPilotResolveRegisteredWarp412C::',1)[1].split('POPS',1)[0]
    assets=(ROOT/'data/johto_pilot_runtime_assets.asm').read_text()
    assert 'ASSERT NUM_JOHTO_ACTIVE_MAPS == 240' in assets
    body=assets.split('JohtoPilotRuntimeResourceDescriptors::',1)[1].split('JohtoPilotRuntimeResourceDescriptorsEnd::',1)[0]
    import re
    assert len(re.findall(r'^\s*db JOHTO_.*?,.*?,.*?,',body,re.M))==240
    assert len(re.findall(r'^\s*dw ',body,re.M))==240
    assert len(re.findall(r'^\s*db BANK\(',body,re.M))==240
    for build in (False,True):
        cpu=parse_land(ROOT,maps,build)
        for item in maps:
            mid=item['proposed_id']; grid=(ROOT/RUN/(item['layout']+'.roles.bin')).read_bytes();w=item['width_blocks']*2;h=item['height_blocks']*2
            for y in range(h):
                for x in range(w):
                    assert cpu(mid,x,y,4,'JohtoAlphHiddenMode412C')==(2 if grid[y*w+x]==2 else 1)
                    for d in (1,2,4,8):
                        assert cpu(mid,x,y,d,'JohtoAlphHiddenCarpet412C')==int(mid%2==0 and d==4 and y==9 and x in (3,4))
            expected={(a['source_index'],a['target_index']) for a in routes if a['source_id']==mid and a['trigger_policy']=='STEP_IN_FALL'}
            for o in range(5):
                for t in range(10):
                    assert cpu(mid,0,0,4,'JohtoAlphHiddenFall412C',o,t)==int((o,t) in expected)
        assert cpu(109,4,1,8,'JohtoAlphPuzzleLand412C')==int(not build)
    bank=(ROOT/RUN/'bank6c.asm').read_text()
    for n in ('Kabuto','Omanyte','Aerodactyl','HoOh'):
        obj=warp_objects(bank,'JohtoRuinsOfAlph'+n+'ChamberCrystal412CObjects')
        assert len(obj)==6 and obj[4]==(4,0,0) and obj[5][:2]==(4,1)


def test_hidden_shared_blocks_keep_distinct_original_maps(tmp_path):
    from johto_surf_coverage_audit import read_active_maps, reference_cells
    from johto_palette_393b import roster
    import pytest
    import shutil
    rows=read_active_maps(ROOT)
    hidden=rows[232:240]
    expected=['RuinsOfAlph'+family+kind+'Room' for family in ('Kabuto','Omanyte','Aerodactyl','HoOh') for kind in ('Item','Word')]
    assert [r['map'] for r in hidden]==expected
    assert [r['stable_id'] for r in hidden]==list(range(232,240))
    assert len({r['source_asset'] for r in hidden[::2]})==1
    assert all(not r['exact_gold'] and not any(c['role']=='WATER' for c in reference_cells(ROOT,r,None).values()) for r in hidden)
    assert [roster(ROOT)[1][i] for i in range(232,240)]==expected
    # Overlay only the mutated runtime bank; preserve all other real assets.
    (tmp_path/'data').mkdir()
    (tmp_path/'constants').symlink_to(ROOT/'constants',target_is_directory=True)
    for p in (ROOT/'data').iterdir():
        if p.name!='johto_alph_crystal_runtime':
            (tmp_path/'data'/p.name).symlink_to(p,target_is_directory=p.is_dir())
    shutil.copytree(ROOT/RUN,tmp_path/RUN)
    bank=tmp_path/RUN/'bank6c.asm'
    text=bank.read_text()
    bank.write_text(text.replace('JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks::\n','',1))
    with pytest.raises(ValueError,match='unresolved stable ID or source'):
        read_active_maps(tmp_path)
    bank.write_text(text.replace('INCBIN "data/johto_alph_crystal_runtime/ItemRoom.blk"','INCBIN "data/johto_alph_crystal_runtime/KabutoWordRoom.blk"',1))
    with pytest.raises(ValueError,match='hidden room block alias mismatch'):
        read_active_maps(tmp_path)


def test_hidden_room_border_and_header_pair_fail_closed():
    from johto_active_seam_coverage_gate_291 import audit_gold_geometry
    from johto_gold_outdoor_border_audit_339 import audit as border_audit
    import pytest
    reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not reference:
        pytest.skip('verified reference required for border and seam checks')
    gold=Path(reference)/'gold'
    desc='data/johto_header_descriptors.asm'
    text=(ROOT/desc).read_text()
    name='JohtoRuinsOfAlphKabutoChamberCrystal412CHeader'
    bad=text.replace('db BANK('+name+')','db BANK(JohtoRuinsOfAlphOmanyteChamberCrystal412CHeader)',1)
    assert bad!=text
    result=audit_gold_geometry(ROOT,gold,{desc:bad})
    assert result['status']=='FAIL' and 'header pointer/bank mismatch' in result['errors']
    bank=str(RUN/'bank6c.asm')
    text=(ROOT/bank).read_text()
    bad=text.replace('db $00 ; Crystal border','db $01 ; Crystal border',1)
    assert bad!=text
    result=border_audit(ROOT,gold,{bank:bad})
    assert result['status']=='FAIL' and any('RuinsOfAlphKabutoItemRoom' in e for e in result['errors'])
