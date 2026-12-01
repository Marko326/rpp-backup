"""Validate 381B candidate resources and actual local ASM, not device behavior."""
from pathlib import Path
import json
import os
import re
import shutil
import sys
import pytest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_route26_381b_runtime import audit, STAGE, OLD_STAGE, RUNTIME, ROLES, POLICY, CONNECTIONS, ABI, PROFILES
from test_ref380a_route27_stage import Route27RoleSource


def test_runtime_assets_and_full_strip():
    r=audit(ROOT)
    assert (r['remapped'],r['hops'],r['closed'])==(12,48,6)
    assert r['east']==((420,43,12),27,771)
    assert r['west']==((37,768,9),18,1358)


@pytest.fixture(scope='module')
def role_source():
    return Route27RoleSource(ROOT,(ROOT/ROLES).read_text(),{'ROUTE26_ROLE_COUNTER':20})


def test_actual_asm_all_profile_cells(role_source):
    c=json.loads((ROOT/STAGE/'REF381A_crystal_contract.json').read_text())
    for profile,(key,*_) in enumerate(PROFILES):
        m=c['maps'][key]; w,h=(v*2 for v in m['size']); grid=(ROOT/STAGE/f'{m["name"]}.crystal_roles.bin').read_bytes()
        for y in range(h):
            for x in range(w):
                r,_,_=role_source.run('JohtoRoute26FamilyRoleAt381B',dict(a=profile,b=y,c=x))
                assert (r['a'],r['b'],r['c'],r['d'],r['e'],r['h'],r['l'])==(grid[y*w+x],y,x,0x41,0x42,0x43,0x44)
        for x,y in ((w,0),(0,h),(255,0),(0,255),(255,255)):
            r,_,_=role_source.run('JohtoRoute26FamilyRoleAt381B',dict(a=profile,b=y,c=x))
            assert r['a']==1
    for profile in (4,192,194,195,223,255):
        r,_,_=role_source.run('JohtoRoute26FamilyRoleAt381B',dict(a=profile,b=0,c=0))
        assert r['a']==1


def test_actual_gate_external_exit_helper(role_source):
    closed={(17,7),(18,7),(9,0),(10,0),(1,7),(2,7)}
    for x,y in [(x,y) for x in range(20) for y in range(18)]+[(255,0),(0,255),(255,255)]:
        r,carry,_=role_source.run('JohtoRoute26GateExternalExit381B',dict(b=y,c=x))
        assert carry==((x,y) in closed)
        assert (r['b'],r['c'],r['d'],r['e'],r['h'],r['l'])==(y,x,0x41,0x42,0x43,0x44)


def test_gate_actual_rgb_matches_crystal_indoor():
    rows=[v.strip() for r in re.findall(r'^\s*db ([^;\n]+)',(ROOT/'color/data/map_palette_sets.asm').read_text(),re.M) for v in r.split(',')]
    names=re.findall(r'^\s*const (\w+)',(ROOT/'color/data/map_palette_constants.asm').read_text().split('const_value = 0',2)[1],re.M)
    colors=[tuple(map(int,v)) for v in re.findall(r'^\s*RGB\s+(\d+),\s*(\d+),\s*(\d+)',(ROOT/'color/data/map_palettes.asm').read_text(),re.M)]
    gate=rows[36*8:37*8]; assert gate==['INDOOR_GRAY','INDOOR_RED','JOHTO_GATE_GOLD_GREEN','INDOOR_BLUE','INDOOR_YELLOW','JOHTO_GATE_GOLD_BROWN','INDOOR_LIGHT_BLUE','CRYS_TEXTBOX']
    expected={0:[(30,28,26),(19,19,19),(13,13,13),(7,7,7)],1:[(30,28,26),(31,19,24),(30,10,6),(7,7,7)],2:[(18,24,9),(15,20,1),(9,13,0),(7,7,7)],3:[(30,28,26),(15,16,31),(9,9,31),(7,7,7)]}
    for i,values in expected.items():
        k=names.index(gate[i]); assert colors[k*4:k*4+4]==values
    source=os.environ.get('CRYSTAL_SOURCE_ROOT')
    if source:
        base=Path(source); base=base if (base/'gfx/tilesets/bg_tiles.pal').is_file() else base/'pokecrystal-master'
        rows=re.findall(r'^\s*RGB ([^;\n]+)',(base/'gfx/tilesets/bg_tiles.pal').read_text().split('; indoor',1)[1].split('; overworld water',1)[0],re.M)
        for i,values in expected.items():
            v=list(map(int,rows[i].split(','))); assert [tuple(v[j:j+3]) for j in range(0,len(v),3)]==values


@pytest.fixture
def candidate(tmp_path):
    for d in (STAGE,OLD_STAGE):shutil.copytree(ROOT/d,tmp_path/d)
    paths=['data/johto_stable_id_slots.asm','constants/johto_fixed_map_ids.asm','engine/johto_pilot_runtime.asm','data/johto_pilot_source_resources.asm','data/johto_pilot_runtime_assets.asm','main.asm']
    for n in ('johto','johto_route27_house','johto_park_gate'):
        paths.extend([f'gfx/tilesets/{n}.png',f'gfx/blocksets/{n}.bst',f'color/tilesets/{n}.asm'])
    for path in paths:
        dst=tmp_path/path;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/path,dst)
    return tmp_path


@pytest.mark.parametrize('path,old,new,error',[
    (CONNECTIONS,'dw JohtoRoute26OriginalBlocks381D','dw JohtoRoute26ConnectionMirror381D','Source registry'),
    (CONNECTIONS,'db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 2,','db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 1,','Warp registry'),
    (CONNECTIONS,'db 12, 10, 90, 0','db 9, 10, 90, 0','east connected header'),
    (CONNECTIONS,'db 9, 40, $a6, 79','db 9, 40, $a5, 79','west connected header'),
    (CONNECTIONS,'dw wOverworldMap + 768','dw wOverworldMap + 769','west connected header'),
    (CONNECTIONS,'== BANK(JohtoRoute26ConnectionMirror381D)','== BANK(JohtoRoute27Blocks380B)','same-bank assertion'),
    (RUNTIME,'db 54, 10','db 53, 10','header'),
    (RUNTIME,'db 0 ; all connections closed','db WEST ; all connections closed','header'),
    (RUNTIME,'db 7, 17, 0,','db 7, 17, 1,','ordinal'),
    (ROLES,'cp 108','cp 109','bounds'),
    (POLICY,'db 1, 1, 1, 1, 0, 7,','db 1, 1, 1, 1, 2, 7,','seam role table'),
    (ROLES,'db 7, 17 ; #1','db 7, 16 ; #1','closure'),
    (ROLES,'    scf\n    pop hl','    and a\n    pop hl','closure helper'),
    ('main.asm','BANK[$55]\nJohtoRoute26FamilyStart','BANK[$42]\nJohtoRoute26FamilyStart','ROMX section'),
])
def test_reject_candidate_mutation(candidate,path,old,new,error):
    p=candidate/path; s=p.read_text(); assert old in s;p.write_text(s.replace(old,new,1))
    with pytest.raises(ValueError,match=error):audit(candidate)


def test_reject_remap(candidate):
    p=candidate/STAGE/'Route26.runtime.blk'; b=p.read_bytes();p.write_bytes(b.replace(b'\x91',b'\x06',1))
    with pytest.raises(ValueError,match='remap'):audit(candidate)


def test_reject_early_runtime_reference(candidate):
    p=candidate/'engine/johto_pilot_runtime.asm';p.write_text(p.read_text()+'\n callab JohtoRoute26FamilyRoleAt381B\n')
    with pytest.raises(ValueError,match='premature runtime reference'):audit(candidate)
