#!/usr/bin/env python3
"""REF-386: Gold/Crystal source, seam and arrival audit for the eight active maps.

Full physical activation; center 2F and gate east remain closed. Reuse the existing original-map reader, Gold alias resolver,
Gold cell index, and Route26 viewport model instead of a second generator.
"""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from pathlib import Path
import argparse
import json
import os
import re
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps, contract_bytes, sha, one, strict_2bpp, ROLES as BASE_ROLES
from johto_gold_door_audit import GoldCollisionIndex
from johto_gold_connection_reference import frozen_gold_direct_seams
from johto_route26_381b_runtime import seam_preview, palette
from johto_league_384e_audit import masks, reach
from johto_victory_road_383a_stage import warps
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_silver_cave_stage')
CONTRACT = 'REF385A_source_contract.json'
CONTRACT_SHA = '775d94ca923044a9a82f090914908c2c830154f3495e8bdaa3e54f75d1237f77'
ROLES = BASE_ROLES + ('COUNTER', 'PC', 'HOP_LEFT', 'HOP_RIGHT', 'HOP_DOWN_RIGHT', 'CUT_TREE')
MAPS = (
    ('ROUTE_28', 'Route28', 197, 'kanto', 20, 9, 0x2c),
    ('SILVER_CAVE_OUTSIDE', 'SilverCaveOutside', 198, 'kanto', 20, 18, 0x2c),
    ('SILVER_CAVE_POKECENTER_1F', 'SilverCavePokecenter1F', 199, 'pokecenter', 5, 4, 0),
    ('ROUTE_28_STEEL_WING_HOUSE', 'Route28SteelWingHouse', 200, 'house', 4, 4, 0),
    ('SILVER_CAVE_ROOM_1', 'SilverCaveRoom1', 201, 'dark_cave', 10, 18, 9),
    ('SILVER_CAVE_ROOM_2', 'SilverCaveRoom2', 202, 'cave', 15, 18, 9),
    ('SILVER_CAVE_ROOM_3', 'SilverCaveRoom3', 203, 'cave', 10, 18, 9),
    ('SILVER_CAVE_ITEM_ROOMS', 'SilverCaveItemRooms', 204, 'cave', 10, 9, 9),
)
EXPECTED_WARPS = {
    'ROUTE_28': [(7,3,'ROUTE_28_STEEL_WING_HOUSE',1), (33,5,'VICTORY_ROAD_GATE',7)],
    'SILVER_CAVE_OUTSIDE': [(23,19,'SILVER_CAVE_POKECENTER_1F',1), (18,11,'SILVER_CAVE_ROOM_1',1)],
    'SILVER_CAVE_POKECENTER_1F': [(3,7,'SILVER_CAVE_OUTSIDE',1),(4,7,'SILVER_CAVE_OUTSIDE',1),(0,7,'POKECENTER_2F',1)],
    'ROUTE_28_STEEL_WING_HOUSE': [(2,7,'ROUTE_28',1),(3,7,'ROUTE_28',1)],
    'SILVER_CAVE_ROOM_1': [(9,33,'SILVER_CAVE_OUTSIDE',2),(15,1,'SILVER_CAVE_ROOM_2',1)],
    'SILVER_CAVE_ROOM_2': [(17,31,'SILVER_CAVE_ROOM_1',2),(11,5,'SILVER_CAVE_ROOM_3',1),(13,21,'SILVER_CAVE_ITEM_ROOMS',1),(23,3,'SILVER_CAVE_ITEM_ROOMS',2)],
    'SILVER_CAVE_ROOM_3': [(9,33,'SILVER_CAVE_ROOM_2',2)],
    'SILVER_CAVE_ITEM_ROOMS': [(13,3,'SILVER_CAVE_ROOM_2',3),(7,15,'SILVER_CAVE_ROOM_2',4)],
}
# Potential player poses for conservative seam preview. Includes conditional
# movement/Surf/ledge cells, but is NOT a runtime movement permission mask.
POTENTIAL = frozenset(('FLOOR','WATER','TALL_GRASS','UP_WALL','HOP_DOWN','HOP_LEFT',
                       'HOP_RIGHT','HOP_DOWN_LEFT','HOP_DOWN_RIGHT','DOOR','CAVE','CUT_TREE'))


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def seam_contract(maps, grids, assets, edition):
    route, outside = 'ROUTE_28', 'SILVER_CAVE_OUTSIDE'
    rows = [dict(route28_y=y, outside_y=y+18, route28_role=grids[route][y*40],
                 outside_role=grids[outside][(y+18)*40+39]) for y in range(18)]
    require(all(v['route28_role']==v['outside_role'] for v in rows), edition+' mismatched seam collision')
    require([v['route28_y'] for v in rows if v['route28_role'] in ('FLOOR','TALL_GRASS','UP_WALL')]
            == [0,3,12,13,14,15,16,17], edition+' seam source roles')
    results = []
    for a, direction, b, off in ((route,'WEST',outside,-9),(outside,'EAST',route,9)):
        m, t = maps[a], maps[b]
        require(m['connections']==direction, edition+' connection flags '+a)
        layout = (*m['size'], assets[f"{m['name']}.{edition}.blk"])
        target = (*t['size'], assets[f"{t['name']}.{edition}.blk"])
        # seam_preview's 0 is a potential walkable cell, 1 a wall. Supplying
        # conservative poses avoids excluding e.g. Surf and ledge viewpoints.
        strip, visible, poses = seam_preview((layout,target), [0 if r in POTENTIAL else 1 for r in grids[a]], direction, off)
        w,h=m['size']; tw,th=t['size']
        require((w+6)*(h+6)<=1300, edition+' wOverworldMap capacity '+a)
        crossing_y=(-off*2)%256; crossing_x=tw*2-1 if direction=='WEST' else 0
        window=(tw+6)*2-6 if direction=='WEST' else tw+7
        results.append(dict(source=a,target=b,direction=direction,offset_blocks=off,source_index=strip[0],destination_index=strip[1],rows=strip[2],width=3,window_offset=window,crossing_y_adjust=crossing_y,crossing_x=crossing_x,visible_neighbor_blocks=visible,potential_poses=poses,buffer_bytes=(w+6)*(h+6)))
    return rows, results


def foot_route_preview(maps, grids):
    """Conservative original-floor path, not a runtime collision simulation."""
    r, o = 'ROUTE_28', 'SILVER_CAVE_OUTSIDE'
    allowed = {ROLES.index(x) for x in ('FLOOR','TALL_GRASS')}
    def reachable(sym, start):
        w,h=maps[sym]['size']; g=bytes(ROLES.index(v) for v in grids[sym])
        require(g[start[1]*2*w+start[0]] in allowed, 'foot path starts on blocked tile')
        return reach(masks(g,2*w,2*h,allowed),2*w,start)
    route=reachable(r,(33,6)) # ordinary DOOR arrival steps one south
    seam=sorted(y for y in range(18) if (0,y) in route)
    require(seam==[12,13], 'gate-to-west seam plain-floor path')
    for y in seam:
        outside=reachable(o,(39,y+18))
        require({(18,12),(23,20)}<=outside, 'mountain cave/center approach unavailable')
    return dict(gate_arrival=[33,5],after_auto_down=[33,6],reachable_seam_rows=seam,
                outside_rows=[y+18 for y in seam],cave_approach=[18,12],center_approach=[23,20],
                excludes='water, ledges, UP_WALL, Cut, NPCs and runtime transition')


def snapshot(reference):
    ref=Path(reference); editions={}; assets={}
    for edition in ('gold','crystal'):
        src=ref/edition
        maps,grids,atlases,files,attrs=extract_crystal_maps(src, MAPS, ROLES, edition=edition)
        for sym,m in maps.items():
            require([(v['x'],v['y'],v['target'],v['target_ordinal']) for v in m['warps']]==EXPECTED_WARPS[sym], edition+' original warp '+sym)
            require(all(v['role'] in ('DOOR','CAVE','WARP_CARPET_DOWN','LADDER') for v in m['warps']), edition+' warp role '+sym)
            require((m['size'][0]+6)*(m['size'][1]+6)<=1300, edition+' buffer size '+sym)
            # Preserve exact original script count; NPC/trigger migration deferred.
            source=read_asset(src/'maps'/f"{m['name']}.asm")
            require(len(re.findall(r'^\s*warp_event\s+',source.decode(),re.M))==len(m['warps']),edition+' unparsed warp '+sym)
            require(all(0<=v['x']<m['size'][0]*2 and 0<=v['y']<m['size'][1]*2 for v in m['warps']),edition+' warp out of bounds '+sym)
            m['source_script_sha256']=sha(source)
            m['object_events']=len(re.findall(r'^\s*object_event\s+',source.decode(),re.M))
        if edition=='gold':
            # Independently validate source geometry using the existing Gold index.
            idx=GoldCollisionIndex(src)
            for sym,m in maps.items():
                cells=idx.cells(m['name']); w,h=m['size']
                require([cells[x,y]['role'] for y in range(2*h) for x in range(2*w)]==grids[sym], 'Gold index mismatch '+sym)
        for a,d,b,off in [('Route28','west','SilverCaveOutside',-9),('SilverCaveOutside','east','Route28',9)]:
            require(frozen_gold_direct_seams()[a,d]==(b,off), 'frozen Gold seam '+a)
            require(int(one(rf'^\s*connection {d}, {b}, \w+, (-?\d+)\s*$',attrs))==off, edition+' seam offset '+a)
        gate=warps(src/'maps/VictoryRoadGate.asm')
        require(gate[6:8]==[dict(x=1,y=7,target='ROUTE_28',ordinal=2),dict(x=2,y=7,target='ROUTE_28',ordinal=2)],edition+' gate west lanes')
        rows,preview=seam_contract(maps,grids,files,edition)
        require(len(gate)==8,edition+' gate warp count')
        routes=[]
        for sym,m in maps.items():
            for i,v in enumerate(m['warps'],1):
                dest=v['target']; n=v['target_ordinal']
                if dest=='POKECENTER_2F':
                    require(sym=='SILVER_CAVE_POKECENTER_1F' and i==3,'unexpected external link')
                    require(re.search(r'^\s*warp_event\s+0,\s*7,\s*POKECENTER_2F,\s*-1\s*$',(src/'maps/Pokecenter2F.asm').read_text(),re.M),edition+' second-floor dynamic return')
                    continue
                if dest=='VICTORY_ROAD_GATE':
                    back=gate[n-1]; require(back['target']==sym and back['ordinal']==i,edition+' gate return')
                else:
                    require(dest in maps and 1<=n<=len(maps[dest]['warps']),edition+' invalid destination')
                    target=maps[dest]['warps'][n-1]
                    back=dict(x=target['x'],y=target['y'],target=target['target'],ordinal=target['target_ordinal'])
                    # Paired indoor carpets intentionally return to a single exterior door.
                    require(back['target']==sym and (back['ordinal']==i or (sym in ('SILVER_CAVE_POKECENTER_1F','ROUTE_28_STEEL_WING_HOUSE') and i==2 and back['ordinal']==1)), edition+' return mismatch '+sym)
                routes.append(dict(source=sym,ordinal=i,xy=[v['x'],v['y']],role=v['role'],target=dest,target_ordinal=n,target_xy=[back['x'],back['y']]))
        require(len(routes)==17,edition+' original family warp count')
        editions[edition]=dict(maps=maps,atlases=atlases,seam_rows=rows,candidate_strips=preview,foot_route_preview=foot_route_preview(maps,grids),gate_west=gate[6:8],family_warps=routes,second_floor='dynamic -1; not activated')
        assets.update(files)
    # Compare editions without silently using the other edition's layout.
    differences={}
    for sym,name,*_ in MAPS:
        g=assets[f'{name}.gold.blk'];c=assets[f'{name}.crystal.blk']; gr=assets[f'{name}.gold_roles.bin'];cr=assets[f'{name}.crystal_roles.bin']
        differences[sym]=dict(block_cells=sum(a!=b for a,b in zip(g,c)),role_cells=sum(a!=b for a,b in zip(gr,cr)))
    require(all(differences[s]['block_cells']==0 and differences[s]['role_cells']==0 for s in differences if s not in ('SILVER_CAVE_ROOM_1','SILVER_CAVE_ROOM_2')), 'unexpected edition map difference')
    return dict(stage='REF-386_ACTIVE_SOURCE_AND_SEAM',role_encoding=list(ROLES),editions=editions,edition_differences=differences,assets={k:sha(v) for k,v in sorted(assets.items())},activation_policy={'gate_west':'open','gate_east_route22':'closed','center_2f':'closed','cave_mouth':'open','all_eight_maps':'active','gold_priority':True,'npc_events':'deferred'}),assets


def audit(root=ROOT, reference=None):
    root=Path(root); stage=root/STAGE;raw=read_asset(stage/CONTRACT)
    require(sha(raw)==CONTRACT_SHA,'Silver Cave frozen contract drift');c=json.loads(raw)
    for name,digest in c['assets'].items():
        require(sha(read_asset(stage/name))==digest,'Silver Cave resource drift '+name)
    if reference:
        fresh,files=snapshot(reference)
        require(contract_bytes(fresh)==raw,'independent Silver Cave contract differs')
        require(all(read_asset(stage/name)==b for name,b in files.items()),'independent Silver Cave asset differs')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()
    symbols={'JOHTO_'+m[0]+'_LOCAL_ID' for m in MAPS}
    main=(root/'main.asm').read_text()
    live='INCLUDE "data/johto_silver_cave_stage/silver_cave_caves.asm"' in main
    for sym,_,ident,*_ in MAPS:
        require(one(rf'^DEF JOHTO_{sym}_LOCAL_ID EQU (\d+)',fixed)==str(ident),'Silver Cave fixed ID '+sym)
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();routes=registered_routes(pilot)
    source=(root/'data/johto_pilot_source_resources.asm').read_text()
    roles=(root/'data/johto_route26_stage/route26_roles.asm').read_text().split('JohtoRoute26GateClosedExits381B::',1)[1]
    actual=re.findall(r'^\s*db\s+(\d+),\s*(\d+)',roles,re.M)
    if live:
        require(len(ids)==244 and all(ids.get(m[2])==101+i for i,m in enumerate(MAPS)),'Silver Cave active slot mismatch')
        expected=[f'MAP_REGION_JOHTO,JOHTO_{sym}_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_{v[2]}_LOCAL_ID' for sym,ws in EXPECTED_WARPS.items() for i,v in enumerate(ws)]
        expected += [f'MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_GATE_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_ROUTE_28_LOCAL_ID' for i in (6,7)]
        require(len(routes)==len(set(routes))==835 and set(r for r in routes if symbols.intersection(r.split(',')))==set(expected),'Silver Cave Warp registration mismatch')
        connections=source.split('JohtoPilotSourceConnections::',1)[1].split('JohtoPilotSourceConnectionsEnd::',1)[0]
        matches=[l.strip() for l in connections.splitlines() if any(sym in l for sym in symbols)]
        require(matches==['db MAP_REGION_JOHTO, JOHTO_ROUTE_28_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID','db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_28_LOCAL_ID'],'Silver Cave source connections mismatch')
        require(main.count('INCLUDE "data/johto_silver_cave_stage/silver_cave_runtime.asm"')==1 and main.count('INCLUDE "data/johto_silver_cave_stage/silver_cave_caves.asm"')==1 and 'INCBIN "data/johto_silver_cave_stage/Route28.gold.blk"' not in main,'Silver Cave runtime include mismatch')
        require(actual==[('7','17'),('7','18')],'Victory Road Gate east spatial closure')
    else:
        require(len(ids)==101 and all(m[2] not in ids for m in MAPS),'premature Silver Cave active registration')
        require(len(routes)==312 and not any(symbols.intersection(r.split(',')) for r in routes),'premature Silver Cave Warp registration')
        require(not any(s in source for s in symbols),'premature Silver Cave source or direct connection')
        require(str(STAGE)+'/' not in main,'premature Silver Cave runtime include')
        require(actual==[('7','17'),('7','18'),('7','1'),('7','2')],'Victory Road Gate east/west spatial closure')
    # Both outdoor maps can reuse Route23's existing KANTO assets, but verify
    # exact metatiles, pixels and palette assignments before making this claim.
    require(read_asset(root/'gfx/blocksets/johto_route23.bst')==read_asset(stage/'kanto.gold_metatiles.bin'),'KANTO runtime metatile mismatch')
    with Image.open(stage/'kanto.gold_96tiles.png') as im:
        require(strict_2bpp(im,96)==read_asset(root/'gfx/tilesets/johto_route23.bin'),'KANTO runtime graphics mismatch')
    require(palette(root/'color/tilesets/johto_route23.asm')==palette(stage/'kanto.gold_palette_map.asm'),'KANTO runtime palette mismatch')
    # Re-evaluate the stored seam with the actual frozen role and block bytes.
    for ed,record in c['editions'].items():
        maps=record['maps']; grids={sym:[ROLES[v] for v in read_asset(stage/f"{m['name']}.{ed}_roles.bin")] for sym,m in maps.items()}
        files={f"{m['name']}.{ed}.blk":read_asset(stage/f"{m['name']}.{ed}.blk") for m in maps.values()}
        rows,strips=seam_contract(maps,grids,files,ed)
        require(rows==record['seam_rows'] and strips==record['candidate_strips'],'candidate seam drift '+ed)
        require(foot_route_preview(maps,grids)==record['foot_route_preview'],'candidate plain-floor route drift '+ed)
    return c


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--reference-root',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    a=parser.parse_args()
    if not __debug__: parser.exit(1,'[FAIL] optimized Python disabled\n')
    try:
        c=audit(a.root,a.reference_root)
    except (OSError,ValueError,KeyError,IndexError) as exc:
        parser.exit(1,f'[FAIL] {exc}\n')
    print('[PASS] 8 frozen Silver Cave family maps, 18 source Warp ordinals + 2 Gate lanes, 2 candidate seam strips per edition; original reference: '+str(bool(a.reference_root)))
