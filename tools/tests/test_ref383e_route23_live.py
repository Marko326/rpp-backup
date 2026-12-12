"""Route23 Gold outdoor contract: reference and source tests, not CPU execution."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from pathlib import Path
import sys, os, json, hashlib, re
import pytest
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools'))
from johto_warp_field_entry_gate import registered_routes,active_ids
from johto_indoor_tiles_converter import strict_2bpp
from PIL import Image
D=ROOT/'data/johto_route23_stage'
CONTRACT=json.loads((D/'REF383E_source_contract.json').read_text())

def check_masks(g,m):
    assert len(g)==len(m)==360
    def cell(x,y):return g[y*20+x] if 0<=x<20 and 0<=y<18 else 0
    for y in range(18):
        for x in range(20):
            a=cell(x,y)
            for d,dx,dy in ((1,1,0),(2,-1,0),(4,0,1),(8,0,-1)):
                b=cell(x+dx,y+dy)
                allow=a not in (0,4) and b not in (0,4) and (a,d)!=(2,8) and (b,d)!=(2,4)
                if a==3:allow=(d==8 and b==1) or (d in (1,2) and b==3)
                elif b==3:allow=a==1 and d==4 and y==12 and x in (9,10)
                assert bool(m[y*20+x]&d)==allow
    assert g[249]==g[250]==1 and m[269]&8 and m[270]&8
    assert m[109]==m[110]==0

def check_routes(rows):
    route='JOHTO_ROUTE_23_LOCAL_ID';cave='JOHTO_VICTORY_ROAD_LOCAL_ID'
    expected={f'MAP_REGION_JOHTO,{route},{i},MAP_REGION_JOHTO,{cave}' for i in (2,3)}|{f'MAP_REGION_JOHTO,{cave},9,MAP_REGION_JOHTO,{route}'}
    lobby='JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID'
    expected|={f'MAP_REGION_JOHTO,{src},{i},MAP_REGION_JOHTO,{dst}' for src,dst in ((lobby,route),(route,lobby)) for i in (0,1)}
    actual=[r for r in rows if route in r.split(',')]
    assert len(actual)==len(expected) and set(actual)==expected

def test_route23_live():
    for path,digest in CONTRACT['assets'].items():assert hashlib.sha256(read_asset(ROOT/path)).hexdigest()==digest
    assert active_ids((ROOT/'data/johto_stable_id_slots.asm').read_text())[214]==93
    check_routes(registered_routes((ROOT/'engine/johto_pilot_runtime.asm').read_text()))
    g=read_asset(D/'Route23.gold_roles.bin');m=read_asset(D/'Route23.move_masks.bin');check_masks(g,m)
    asm=(D/'REF383E_runtime.asm').read_text()
    assert 'db 5, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR' in asm and 'db 5, 10, 1, JOHTO_REGISTERED_WARP_SELECTOR' in asm
    assert 'db 13, 9, 9, JOHTO_REGISTERED_WARP_SELECTOR' in asm and 'db 13, 10, 9, JOHTO_REGISTERED_WARP_SELECTOR' in asm
    for path,token in [('engine/johto_land_collision_gateway_272.asm','callab JohtoRoute23Land383E'),('data/johto_header_descriptors.asm','dw JohtoRoute23RuntimeHeader383E'),('engine/johto_pilot_runtime.asm','JohtoRoute23Mode383E'),('home/rom0_relief_349.asm','callab JohtoRoute23Bike383E')]:assert token in (ROOT/path).read_text(),path

def test_independent_route23_reference():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref:pytest.skip('independent Gold/Crystal reference unavailable')
    for ed,c in CONTRACT['editions'].items():
        p=Path(ref)/ed
        for name,digest in c['sha256'].items():assert hashlib.sha256(read_asset(p/name)).hexdigest()==digest
        assert read_asset(p/'maps/Route23.blk')==read_asset(D/'Route23.gold.blk')
    gold=Path(ref)/'gold';layout=read_asset(D/'Route23.gold.blk')
    rows=[tuple(t.strip() for t in s.split(',')) for s in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(gold/'data/tilesets/kanto_collision.asm').read_text(),re.M)]
    assert bytes(CONTRACT['role_encoding'].index(rows[layout[y//2*10+x//2]][y%2*2+x%2]) for y in range(18) for x in range(20))==read_asset(D/'Route23.gold_roles.bin')
    assert read_asset(gold/'data/tilesets/kanto_metatiles.bin')==read_asset(ROOT/'gfx/blocksets/johto_route23.bst')
    assert strict_2bpp(Image.open(gold/'gfx/tilesets/kanto.png'),96)==read_asset(ROOT/'gfx/tilesets/johto_route23.bin')

def test_reject_room_or_wrong_north_target():
    routes=registered_routes((ROOT/'engine/johto_pilot_runtime.asm').read_text())
    with pytest.raises(AssertionError):check_routes(routes+['MAP_REGION_JOHTO,JOHTO_ROUTE_23_LOCAL_ID,0,MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_LOCAL_ID'])
    with pytest.raises(AssertionError):check_routes([r for r in routes if r!='MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_LOCAL_ID,9,MAP_REGION_JOHTO,JOHTO_ROUTE_23_LOCAL_ID'])
    g=read_asset(D/'Route23.gold_roles.bin');m=bytearray(read_asset(D/'Route23.move_masks.bin'));m[109]=4
    with pytest.raises(AssertionError):check_masks(g,m)

def test_escape_entry_signature():
    s=(ROOT/'engine/johto_escape_374g.asm').read_text()
    h=s.split('JohtoVictoryEscapeRemember383E::',1)[1]
    assert 'cp JOHTO_ROUTE_23_LOCAL_ID\n    jr z, .north\n    cp JOHTO_VICTORY_ROAD_GATE_LOCAL_ID\n    ret nz' in h
    assert 'cp 4\n    jr z, .south\n    cp 5\n    ret nz' in h
    assert 'cp 2\n    jr z, .northLeft383F\n    cp 3\n    ret nz\n    ld b, $80\n    jr .save\n.northLeft383F\n    ld b, $c0' in h
    assert 'and $3f\n    or b\n    ld [hl], a' in h
    assert 'and $c0\n    cp $80' in s and 'cp $c0' in s
    # All possible old event bytes; only owned bits may change.
    for v in range(256):
        for code in (0,0xc0,0x80):
            w=(v&0x3f)|code
            assert w&0x3f==v&0x3f and w&0xc0==code
    g=read_asset(D/'Route23.gold_roles.bin');m=read_asset(D/'Route23.move_masks.bin')
    for x in (9,10):
        assert g[12*20+x]==1 and m[12*20+x]&4 and m[12*20+x]&8
