#!/usr/bin/env python3
"""Freeze Gold/Crystal Indigo Plateau lobby resources; no live activation in 384A."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from collections import Counter
from pathlib import Path
import argparse
import json
import os
import re
from PIL import Image
from johto_indoor_tiles_converter import strict_2bpp
from johto_route27_380a_stage import contract_bytes, one, sha
from johto_victory_road_383a_stage import warps
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_indigo_plateau_stage')
CONTRACT = 'REF384A_source_contract.json'
CONTRACT_SHA = '2392c4de1f4656f9abc019334ca3bd10ae1e1f7b5075b8ca9fa24b085cbac917'
SYMBOL = 'INDIGO_PLATEAU_POKECENTER_1F'
NAME = 'IndigoPlateauPokecenter1F'
ID = 215
ROLES = ('WALL', 'FLOOR', 'COUNTER', 'PC', 'LADDER', 'WARP_CARPET_DOWN')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def snapshot(reference):
    records, assets = {}, {}
    for edition in ('gold', 'crystal'):
        src = Path(reference) / edition
        dims = (src / 'constants/map_constants.asm').read_text()
        require(tuple(map(int, one(rf'^\s*map_const\s+{SYMBOL},\s*(\d+),\s*(\d+)', dims))) == (9, 7), edition+' dimensions')
        attrs = (src / 'data/maps/attributes.asm').read_text()
        attr = one(rf'^\s*map_attributes\s+{NAME},\s*{SYMBOL},\s*\$([\da-fA-F]+)(?:,\s*([^;\n]+))?\s*$', attrs)
        require(int(attr[0],16)==0 and attr[1].strip() in ('','0'), edition+' border/connections')
        profile = one(rf'^\s*map\s+{NAME},\s*([^\n;]+)', (src/'data/maps/maps.asm').read_text()).strip()
        require(profile == 'TILESET_POKECENTER, INDOOR, LANDMARK_INDIGO_PLATEAU, MUSIC_INDIGO_PLATEAU, FALSE, PALETTE_DAY, FISHGROUP_SHORE', edition+' profile')
        layout_path = one(rf'^{NAME}_Blocks:\s*\n\s*INCBIN\s+"([^"]+)"', (src/'data/maps/blocks.asm').read_text())
        layout = read_asset(src/layout_path)
        coll = read_asset(src/'data/tilesets/pokecenter_collision.asm')
        palette = read_asset(src/'gfx/tilesets/pokecenter_palette_map.asm')
        meta = read_asset(src/'data/tilesets/pokecenter_metatiles.bin')
        rows = [tuple(v.strip() for v in row.split(',')) for row in re.findall(r'^\s*tilecoll\s+([^;\n]+)', coll.decode(), re.M)]
        require(len(layout)==63 and len(meta)==64*16 and len(rows)==64 and all(len(row)==4 for row in rows), edition+' dimensions/resources')
        require(all(n<64 for n in layout) and rows[0]==('WALL',)*4, edition+' invalid block/border')
        grid = [rows[layout[y//2*9+x//2]][y%2*2+x%2] for y in range(14) for x in range(18)]
        require(all(role in ROLES for role in grid), edition+' unsupported collision role')
        used = sorted({t for n in set(layout)|{0} for t in meta[n*16:n*16+16]})
        require(max(used)<96, edition+' exceeds 96-tile window')
        with Image.open(src/'gfx/tilesets/pokecenter.png') as im:
            require(im.width==128 and im.height>=48, edition+' graphics dimensions')
            gfx = strict_2bpp(im.crop((0,0,128,48)),96)
        ws = warps(src/f'maps/{NAME}.asm')
        expected = [(5,13,'ROUTE_23',1),(6,13,'ROUTE_23',2),(0,13,'POKECENTER_2F',1),(14,3,'WILLS_ROOM',1)]
        require([(w['x'],w['y'],w['target'],w['ordinal']) for w in ws]==expected, edition+' lobby warps')
        for w in ws:
            w['role'] = grid[w['y']*18+w['x']]
        require([w['role'] for w in ws]==['WARP_CARPET_DOWN']*2+['LADDER']*2, edition+' warp collision roles')
        route=warps(src/'maps/Route23.asm')
        will=warps(src/'maps/WillsRoom.asm')
        require(route[:2]==[dict(x=9,y=5,target=SYMBOL,ordinal=1),dict(x=10,y=5,target=SYMBOL,ordinal=2)], edition+' Route23 reciprocity')
        require(will[0]==dict(x=5,y=17,target=SYMBOL,ordinal=4), edition+' Will reciprocity')
        # 2F uses a dynamic -1 return, not a static direct link to the lobby.
        require(re.search(r'^\s*warp_event\s+0,\s*7,\s*POKECENTER_2F,\s*-1\s*$',(src/'maps/Pokecenter2F.asm').read_text(),re.M), edition+' 2F dynamic return')
        # Check the traversable interior from both southern entry lanes.
        allowed={'FLOOR','WARP_CARPET_DOWN'}
        reached={(5,13),(6,13)}; pending=list(reached)
        while pending:
            x,y=pending.pop()
            for nx,ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if 0<=nx<18 and 0<=ny<14 and (nx,ny) not in reached and grid[ny*18+nx] in allowed:
                    reached.add((nx,ny)); pending.append((nx,ny))
        require((5,12) in reached and (6,12) in reached, edition+' entry approach')
        staff_floor = [(x,y) for y in range(14) for x in range(18) if grid[y*18+x]=='FLOOR' and (x,y) not in reached]
        require(staff_floor==[(3,7),(4,7),(11,7),(12,7),(13,7)], edition+' isolated staff floor mismatch')
        records[edition]=dict(profile=profile,layout_path=layout_path,counts=dict(Counter(grid)),warps=ws,route23_doors=route[:2],will_return=will[0],second_floor_return='dynamic -1',used_tiles=used,reachable_cells=len(reached),isolated_staff_floor=staff_floor,graphics_sha256=sha(gfx),metatiles_sha256=sha(meta),palette_sha256=sha(palette),collision_sha256=sha(coll))
        assets[f'{NAME}.{edition}.blk']=layout
        assets[f'{NAME}.{edition}_roles.bin']=bytes(ROLES.index(r) for r in grid)
        if edition=='gold':
            assets.update({'pokecenter.gold_96tiles.bin':gfx,'pokecenter.gold_metatiles.bin':meta,'pokecenter.gold_palette_map.asm':palette,'pokecenter.gold_collision.asm':coll})
    for suffix in ('.blk','_roles.bin'):
        require(assets[f'{NAME}.gold{suffix}']==assets[f'{NAME}.crystal{suffix}'], 'edition layout/collision differs')
    require(records['gold']['warps']==records['crystal']['warps'] and records['gold']['graphics_sha256']==records['crystal']['graphics_sha256'], 'edition warps/96-tile pixels differ')
    return dict(stage='REF-384A_INACTIVE_RESOURCES',fixed_id=ID,proposed_slot=94,size=[9,7],border=0,role_encoding=list(ROLES),editions=records,assets={k:sha(v) for k,v in sorted(assets.items())},activation_policy={'south_doors':'closed until runtime review','2f':'closed','will_room':'closed','npc_and_services':'deferred'}),assets


def audit(root, reference=None):
    root=Path(root); stage=root/STAGE
    raw=read_asset(stage/CONTRACT)
    require(sha(raw)==CONTRACT_SHA,'frozen contract drift')
    c=json.loads(raw)
    for path,digest in c['assets'].items():
        require(sha(read_asset(stage/path))==digest,'resource drift: '+path)
    if reference:
        fresh,assets=snapshot(reference)
        require(contract_bytes(fresh)==raw,'independent reference differs')
        for path,b in assets.items():
            require(read_asset(stage/path)==b,'independent resource differs: '+path)
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()
    require(re.findall(rf'^DEF JOHTO_{SYMBOL}_LOCAL_ID EQU (\d+)',fixed,re.M)==['215'],'fixed ID drift')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    require(ids.get(ID)==94 and len(ids)==244,'lobby active slot mismatch')
    routes=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    lobby='JOHTO_'+SYMBOL+'_LOCAL_ID'; route='JOHTO_ROUTE_23_LOCAL_ID'
    expected={f'MAP_REGION_JOHTO,{src},{i},MAP_REGION_JOHTO,{dst}' for src,dst in ((lobby,route),(route,lobby)) for i in (0,1)}
    expected.add('MAP_REGION_JOHTO,{},3,MAP_REGION_JOHTO,{}'.format(lobby,'JOHTO_WILLS_ROOM_LOCAL_ID'))
    expected.add('MAP_REGION_JOHTO,{},0,MAP_REGION_JOHTO,{}'.format('JOHTO_WILLS_ROOM_LOCAL_ID',lobby))
    expected.add(f'MAP_REGION_JOHTO,{lobby},2,MAP_REGION_JOHTO,JOHTO_POKECENTER_2F_LOCAL_ID')
    actual=[row for row in routes if lobby in row.split(',') or (row.split(',')[1]==route and row.split(',')[2] in ('0','1'))]
    require(len(actual)==7 and set(actual)==expected,'lobby Warp mismatch')
    includes=re.findall(r'^\s*(?:INCLUDE|INCBIN)\s+"(data/johto_indigo_plateau_stage/[^"\n]+)"',(root/'main.asm').read_text(),re.M)
    require(includes == [str(STAGE/'indigo_plateau_runtime.asm')],'premature runtime include')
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
    print('[PASS] Indigo Plateau lobby: 63 blocks, 252 roles, 4 original warps, active ID215; independent reference: '+str(bool(args.reference_root)))

if __name__=='__main__':
    main()
