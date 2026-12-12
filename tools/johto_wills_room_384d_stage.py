#!/usr/bin/env python3
"""Freeze Gold/Crystal Will's Room and model its native door states offline."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
from PIL import Image
from johto_indoor_tiles_converter import strict_2bpp
from johto_route27_380a_stage import contract_bytes, one, sha
from johto_victory_road_383a_stage import warps
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_wills_room_stage')
CONTRACT = 'REF384D_source_contract.json'
CONTRACT_SHA = '7f6995c07e293a0768a9239299c2840f1fde0b3f5572334e31be7582d83d0350'
ROLES = ('WALL', 'FLOOR', 'LADDER')
W, H = 10, 18
DIRECTIONS = ((1,1,0),(2,-1,0),(4,0,1),(8,0,-1))
PROFILE = 'TILESET_ELITE_FOUR_ROOM, INDOOR, LANDMARK_INDIGO_PLATEAU, MUSIC_INDIGO_PLATEAU, TRUE, PALETTE_DAY, FISHGROUP_SHORE'
WILL = 'JOHTO_WILLS_ROOM_LOCAL_ID'
KOGA = 'JOHTO_KOGAS_ROOM_LOCAL_ID'
LOBBY = 'JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def grid_for(layout, rows):
    return bytes(ROLES.index(rows[layout[y//2*5+x//2]][y%2*2+x%2]) for y in range(H) for x in range(W))


def masks_for(grid):
    def passable(x,y):
        return 0<=x<W and 0<=y<H and grid[y*W+x] in (1,2)
    return bytes(sum(d for d,dx,dy in DIRECTIONS if passable(x,y) and passable(x+dx,y+dy)) for y in range(H) for x in range(W))


def reachable(masks, start):
    seen={start}; todo=[start]
    while todo:
        x,y=todo.pop()
        for d,dx,dy in DIRECTIONS:
            p=x+dx,y+dy
            if masks[y*W+x]&d and p not in seen:
                require(0<=p[0]<W and 0<=p[1]<H,'mask leaks map edge')
                seen.add(p);todo.append(p)
    return seen


def palette_rows(raw):
    return [tuple(v.strip() for v in line.split(',')) for line in re.findall(r'^\s*tilepal\s+0,\s*([^;\n]+)',raw.decode(),re.M)]


def snapshot(reference):
    records, assets = {}, {}
    expected_warps=[dict(x=5,y=17,target='INDIGO_PLATEAU_POKECENTER_1F',ordinal=4),dict(x=4,y=2,target='KOGAS_ROOM',ordinal=1),dict(x=5,y=2,target='KOGAS_ROOM',ordinal=2)]
    for edition in ('gold','crystal'):
        src=Path(reference)/edition
        dims=one(r'^\s*map_const\s+WILLS_ROOM,\s*(\d+),\s*(\d+)',(src/'constants/map_constants.asm').read_text())
        require(tuple(map(int,dims))==(5,9),edition+' dimensions')
        attr=one(r'^\s*map_attributes\s+WillsRoom,\s*WILLS_ROOM,\s*\$([\da-fA-F]+)(?:,\s*([^;\n]+))?\s*$',(src/'data/maps/attributes.asm').read_text())
        require(int(attr[0],16)==0 and attr[1].strip() in ('','0'),edition+' border/connections')
        profile=one(r'^\s*map\s+WillsRoom,\s*([^\n;]+)',(src/'data/maps/maps.asm').read_text()).strip()
        require(profile==PROFILE,edition+' profile')
        layout_path=one(r'^WillsRoom_Blocks:\s*\n\s*INCBIN\s+"([^"]+)"',(src/'data/maps/blocks.asm').read_text())
        layout=read_asset(src/layout_path)
        coll=read_asset(src/'data/tilesets/elite_four_room_collision.asm')
        meta=read_asset(src/'data/tilesets/elite_four_room_metatiles.bin')
        pal=read_asset(src/'gfx/tilesets/elite_four_room_palette_map.asm')
        rows=[tuple(v.strip() for v in r.split(',')) for r in re.findall(r'^\s*tilecoll\s+([^;\n]+)',coll.decode(),re.M)]
        require(len(layout)==45 and len(rows)==64 and len(meta)==1024 and all(len(row)==4 for row in rows),edition+' layout/tileset size')
        require(max(layout)<64 and rows[0]==('WALL',)*4 and max(meta)<96,edition+' border/tile range')
        require(len(palette_rows(pal))==12 and all(len(r)==8 for r in palette_rows(pal)),edition+' palette window')
        with Image.open(src/'gfx/tilesets/elite_four_room.png') as im:
            require(im.size==(128,48),edition+' graphics dimensions')
            gfx=strict_2bpp(im,96)
        script=(src/'maps/WillsRoom.asm').read_text()
        ws=warps(src/'maps/WillsRoom.asm')
        require(ws==expected_warps,edition+' original warps')
        require(warps(src/'maps/IndigoPlateauPokecenter1F.asm')[3]==dict(x=14,y=3,target='WILLS_ROOM',ordinal=1),edition+' lobby reciprocity')
        require(warps(src/'maps/KogasRoom.asm')[:2]==[dict(x=4,y=17,target='WILLS_ROOM',ordinal=2),dict(x=5,y=17,target='WILLS_ROOM',ordinal=3)],edition+' Koga reciprocity')
        require(re.search(r'WillsRoom_EnterMovement:\s*\n(?:\s*step UP\s*\n){4}\s*step_end',script),edition+' entry movement')
        for text in ('checkevent EVENT_WILLS_ROOM_ENTRANCE_CLOSED','checkevent EVENT_WILLS_ROOM_EXIT_OPEN','changeblock 4, 14, $2a','changeblock 4, 2, $16','setevent EVENT_WILLS_ROOM_ENTRANCE_CLOSED','setevent EVENT_WILLS_ROOM_EXIT_OPEN'):
            require(text in script,edition+' original door script: '+text)
        require(layout[37]==0x2d and layout[7]==0x22,edition+' initial door blocks')
        require(rows[0x2a]==('WALL',)*4 and rows[0x16]==('LADDER','LADDER','FLOOR','FLOOR'),edition+' door replacement collision')
        states={}
        for name,south,north in [('entry',False,False),('locked',True,False),('victory',True,True)]:
            blocks=bytearray(layout)
            if south: blocks[37]=0x2a
            if north: blocks[7]=0x16
            grid=grid_for(blocks,rows); masks=masks_for(grid)
            seen=reachable(masks,(5,13))
            require((5,17) in seen and grid[175]==2,edition+' isolated entrance ladder') if not south else require((5,17) not in seen,edition+' locked south passage')
            require(all(((x,2) in seen)==north for x in (4,5)),edition+' north door state')
            states[name]=dict(counts=dict(Counter(ROLES[r] for r in grid)),reachable_cells=len(seen),directed_steps=sum(v.bit_count() for v in masks),south_reachable=(5,17) in seen,north_reachable=(4,2) in seen and (5,2) in seen)
            assets[f'WillsRoom.{edition}.{name}.blk']=bytes(blocks)
            assets[f'WillsRoom.{edition}.{name}_roles.bin']=grid
            assets[f'WillsRoom.{edition}.{name}_move_masks.bin']=masks
        require(all(grid_for(layout,rows)[y*W+5]==1 for y in range(13,17)),edition+' four upward arrival steps')
        assets[f'elite_four_room.{edition}_96tiles.bin']=gfx
        assets[f'elite_four_room.{edition}_metatiles.bin']=meta
        assets[f'elite_four_room.{edition}_palette_map.asm']=pal
        assets[f'elite_four_room.{edition}_collision.asm']=coll
        records[edition]=dict(profile=profile,layout_path=layout_path,warps=ws,states=states,script_sha256=sha(script.encode()),source_entry_steps=4,door_block_indices={'south':37,'north':7})
    for name,data in assets.items():
        if '.gold' in name and not name.endswith('_palette_map.asm'):
            require(assets[name.replace('.gold','.crystal')]==data,'edition resource differs: '+name)
    require(palette_rows(assets['elite_four_room.gold_palette_map.asm'])==palette_rows(assets['elite_four_room.crystal_palette_map.asm']),'edition bank0 palette differs')
    return dict(stage='REF-384D_INACTIVE_RESOURCES',fixed_id=216,proposed_slot=95,size=[5,9],border=0,role_encoding=list(ROLES),editions=records,assets={k:sha(v) for k,v in sorted(assets.items())},activation_policy={'lobby_stair':'closed','koga':'closed','door_events':'offline only; do not trap player before battle system','npc_battle':'deferred'}),assets


def audit(root=ROOT,reference=None):
    root=Path(root); stage=root/STAGE
    raw=read_asset(stage/CONTRACT)
    require(sha(raw)==CONTRACT_SHA,'frozen Will contract drift')
    c=json.loads(raw)
    for path,digest in c['assets'].items():
        require(sha(read_asset(stage/path))==digest,'Will resource drift: '+path)
    if reference:
        fresh,assets=snapshot(reference)
        require(contract_bytes(fresh)==raw,'independent Will reference differs')
        for path,b in assets.items():
            require(read_asset(stage/path)==b,'independent resource differs: '+path)
    for edition in ('gold','crystal'):
        for state,stats in c['editions'][edition]['states'].items():
            grid=read_asset(stage/f'WillsRoom.{edition}.{state}_roles.bin')
            masks=read_asset(stage/f'WillsRoom.{edition}.{state}_move_masks.bin')
            require(len(grid)==len(masks)==180 and all(v<3 for v in grid),'Will grid encoding')
            require(masks==masks_for(grid),'Will movement masks')
            seen=reachable(masks,(5,13))
            require(len(seen)==stats['reachable_cells'] and ((5,17) in seen)==stats['south_reachable'] and all(((x,2) in seen)==stats['north_reachable'] for x in (4,5)),'Will door reachability')
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()
    require(re.findall(r'^DEF JOHTO_WILLS_ROOM_LOCAL_ID EQU (\d+)',fixed,re.M)==['216'],'Will fixed ID drift')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    require(len(ids)==244 and ids.get(215)==94 and ids.get(216)==95 and ids.get(217)==96,'Will/Koga active slot drift')
    routes=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    require(len(routes)==835 and len(set(routes))==835 and f'MAP_REGION_JOHTO,{LOBBY},3,MAP_REGION_JOHTO,{WILL}' in routes,'Will/Koga Warp drift')
    main=(root/'main.asm').read_text()
    require(str(STAGE) not in main,'premature Will runtime include')
    return c


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--reference-root',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    args=p.parse_args()
    try:
        audit(args.root,args.reference_root)
    except (OSError,ValueError,IndexError,KeyError) as exc:
        p.exit(1,f'[FAIL] {exc}\n')
    print('[PASS] Will room: 45 blocks, 180 collision cells, 3 original warps; 3 offline door states; frozen door-state resources. Independent reference: '+str(bool(args.reference_root)))

if __name__=='__main__':
    main()
