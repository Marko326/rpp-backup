#!/usr/bin/env python3
"""Victory Road frozen source/physical contract and active slot/route registration."""
from pathlib import Path
import argparse
from collections import Counter
import hashlib
import json
import os
import re
from johto_warp_field_entry_gate import active_ids, registered_routes
from johto_route27_380a_stage import contract_bytes, one

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_victory_road_stage')
CONTRACT = 'REF383A_source_contract.json'
ROLES = ('WALL','FLOOR','UP_WALL','HOP_DOWN','HOP_LEFT','HOP_RIGHT','LADDER','PIT','WARP_CARPET_DOWN','CAVE')
CONTRACT_SHA = '15693e8260c82a4ea49abeec23bc4e43a6684d76c5a2102e466ee9087637be10'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def warps(path):
    return [dict(x=int(x), y=int(y), target=t, ordinal=int(o)) for x,y,t,o in
            re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',path.read_text(),re.M)]


def snapshot(reference):
    records, assets = {}, {}
    for edition in ('gold','crystal'):
        source = Path(reference)/edition
        dims = (source/'constants/map_constants.asm').read_text()
        require(tuple(map(int,one(r'^\s*map_const\s+VICTORY_ROAD,\s*(\d+),\s*(\d+)',dims)))==(10,36), edition+' dimensions')
        attrs = (source/'data/maps/attributes.asm').read_text()
        attr=one(r'^\s*map_attributes\s+VictoryRoad,\s*VICTORY_ROAD,\s*\$([\da-fA-F]+)',attrs)
        require(int(attr,16)==29,edition+' border')
        profile=one(r'^\s*map\s+VictoryRoad,\s*([^\n;]+)',(source/'data/maps/maps.asm').read_text()).strip()
        require(profile.startswith('TILESET_CAVE, CAVE, LANDMARK_VICTORY_ROAD, MUSIC_VICTORY_ROAD, TRUE, PALETTE_NITE,'),edition+' profile')
        layout_path=one(r'^VictoryRoad_Blocks:\s*\n\s*INCBIN\s+"([^"]+)"',(source/'data/maps/blocks.asm').read_text())
        b=(source/layout_path).read_bytes()
        rows=[tuple(x.strip() for x in row.split(',')) for row in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(source/'data/tilesets/cave_collision.asm').read_text(),re.M)]
        meta=(source/'data/tilesets/cave_metatiles.bin').read_bytes()
        require(len(b)==360 and all(len(r)==4 for r in rows) and all(n<len(rows) and n*16+16<=len(meta) for n in set(b)|{29}),edition+' resource dimensions')
        grid=[rows[b[y//2*10+x//2]][y%2*2+x%2] for y in range(72) for x in range(20)]
        require(all(role in ROLES for role in grid),edition+' unknown collision role')
        require(rows[29]==('WALL',)*4,edition+' border collision')
        ws=warps(source/'maps/VictoryRoad.asm')
        gate=warps(source/'maps/VictoryRoadGate.asm')
        route=warps(source/'maps/Route23.asm')
        require(len(ws)==10 and len(gate)==8,edition+' warp count')
        for i,w in enumerate(ws,1):
            x,y=w['x'],w['y']
            require(0<=x<20 and 0<=y<72,edition+' warp bounds')
            w['role']=grid[y*20+x]
            dest={'VICTORY_ROAD':ws,'VICTORY_ROAD_GATE':gate,'ROUTE_23':route}[w['target']]
            require(1<=w['ordinal']<=len(dest),edition+' ordinal bounds')
            back=dest[w['ordinal']-1]
            require(back['target']=='VICTORY_ROAD' and back['ordinal']==i,edition+' return ordinal')
        require([w['role'] for w in ws]==['WARP_CARPET_DOWN']+['LADDER']*6+['PIT','FLOOR','CAVE'],edition+' warp roles')
        require(gate[4]==dict(x=9,y=0,target='VICTORY_ROAD',ordinal=1) and gate[5]==dict(x=10,y=0,target='VICTORY_ROAD',ordinal=1),edition+' gate lanes')
        require(grid[27*20]== 'FLOOR' and grid.count('PIT')==1,edition+' PIT landing')
        used=sorted(set(b)|{29})
        tiles=sorted({t for n in used for t in meta[n*16:n*16+16]})
        require(max(tiles)<96,edition+' tile window')
        records[edition]=dict(profile=profile,layout_path=layout_path,border=29,size=[10,36],warps=ws,gate_north=gate[4:6],route23_return=route[ws[-1]['ordinal']-1],counts=dict(Counter(grid)),used_blocks=used,used_tiles=tiles,atlas_sha256=sha(meta),palette_sha256=sha((source/'gfx/tilesets/cave_palette_map.asm').read_bytes()),gfx_sha256=sha((source/'gfx/tilesets/cave.png').read_bytes()))
        assets[f'VictoryRoad.{edition}.blk']=b
        assets[f'VictoryRoad.{edition}_roles.bin']=bytes(ROLES.index(r) for r in grid)
    require(assets['VictoryRoad.gold.blk']==assets['VictoryRoad.crystal.blk'] and assets['VictoryRoad.gold_roles.bin']==assets['VictoryRoad.crystal_roles.bin'], 'edition layout/role difference')
    require(records['gold']['warps']==records['crystal']['warps'], 'edition Warp difference')
    return dict(stage='REF-383A_INACTIVE',fixed_id=206,role_encoding=list(ROLES),editions=records,assets={k:sha(v) for k,v in sorted(assets.items())},activation_policy={'gate_north':'closed until live integration','ladder_ordinals':[2,3,4,5,6,7],'pit_source_ordinal':8,'arrival_only_ordinal':9,'north_exit_ordinal':10,'north_exit':'closed until Route23 is active'}),assets


def audit(root, reference=None):
    root=Path(root)
    raw=(root/STAGE/CONTRACT).read_bytes()
    require(sha(raw)==CONTRACT_SHA,'frozen contract drift')
    c=json.loads(raw)
    for path,digest in c['assets'].items():
        require(sha((root/STAGE/path).read_bytes())==digest,'asset drift: '+path)
    require(sha((root/'gfx/blocksets/johto_dark_cave_violet_gold.bst').read_bytes())==c['editions']['gold']['atlas_sha256'],'existing Gold cave atlas mismatch')
    if reference:
        fresh,assets=snapshot(reference)
        require(contract_bytes(fresh)==raw,'independent reference differs')
        for path,b in assets.items():
            require((root/STAGE/path).read_bytes()==b,'independent resource differs: '+path)
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()
    require(re.findall(r'^DEF JOHTO_VICTORY_ROAD_LOCAL_ID EQU (\d+)',fixed,re.M)==['206'],'fixed ID drift')
    require(active_ids((root/'data/johto_stable_id_slots.asm').read_text()).get(206)==92,'Victory Road active slot mismatch')
    routes=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    cave='JOHTO_VICTORY_ROAD_LOCAL_ID'; gate='JOHTO_VICTORY_ROAD_GATE_LOCAL_ID'
    expected=[f'MAP_REGION_JOHTO,{cave},{i},MAP_REGION_JOHTO,{gate if i==0 else cave}' for i in range(8)]+[f'MAP_REGION_JOHTO,{gate},{i},MAP_REGION_JOHTO,{cave}' for i in (4,5)]
    route='JOHTO_ROUTE_23_LOCAL_ID'
    expected += [f'MAP_REGION_JOHTO,{cave},9,MAP_REGION_JOHTO,{route}']+[f'MAP_REGION_JOHTO,{route},{i},MAP_REGION_JOHTO,{cave}' for i in (2,3)]
    require(sorted(r for r in routes if cave in r.split(','))==sorted(expected),'Victory Road Warp registration mismatch')
    includes = re.findall(r'^\s*INCLUDE\s+"(data/johto_victory_road_stage/[^"\n]+)"', (root/'main.asm').read_text(), re.M)
    allowed = [str(STAGE/'victory_road_runtime.asm')] if (root/STAGE/'victory_road_runtime.asm').is_file() else []
    require(includes==allowed,'premature runtime include')
    return c


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--reference-root',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    args=p.parse_args()
    if not __debug__:
        p.exit(1,'[FAIL] optimized Python not supported\n')
    try:
        audit(args.root,args.reference_root)
    except (OSError,ValueError,KeyError,IndexError) as exc:
        p.exit(1,f'[FAIL] {exc}\n')
    print('[PASS] Victory Road frozen Gold/Crystal 360 blocks, 1440 cells, 10 original ordinals; active slot 92; independent reference: '+str(bool(args.reference_root)))

if __name__=='__main__':
    main()
