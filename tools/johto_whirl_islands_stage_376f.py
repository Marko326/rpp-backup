#!/usr/bin/env python3
"""Offline Gold 1.01 Whirl Islands resource/warp gate; runtime activation is audited separately."""
from __future__ import annotations
try:
    from .rpp_version import version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import version_at_least
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
try:
    from johto_gold_tileset_semantics import collision_rows, resolve_tileset_resources
    from johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects, trace_arrival
except ImportError:
    from tools.johto_gold_tileset_semantics import collision_rows, resolve_tileset_resources
    from tools.johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects, trace_arrival

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_whirl_islands_stage')
CONTRACT = STAGE / 'REF376F_gold_contract.json'
MAPS = (
    (52,'WhirlIslandNW','WHIRL_ISLAND_NW'),
    (53,'WhirlIslandNE','WHIRL_ISLAND_NE'),
    (54,'WhirlIslandSW','WHIRL_ISLAND_SW'),
    (55,'WhirlIslandCave','WHIRL_ISLAND_CAVE'),
    (56,'WhirlIslandSE','WHIRL_ISLAND_SE'),
    (57,'WhirlIslandB1F','WHIRL_ISLAND_B1F'),
    (58,'WhirlIslandB2F','WHIRL_ISLAND_B2F'),
    (59,'WhirlIslandLugiaChamber','WHIRL_ISLAND_LUGIA_CHAMBER'),
)
# Match Mount Mortar's frozen physical role encoding; never coerce unknown roles.
ROLES = ('FLOOR','WALL','WATER','UP_WALL','HOP_DOWN','HOP_LEFT',
         'WARP_CARPET_DOWN','CAVE','LADDER','WATERFALL','HOP_RIGHT',
         'HOP_DOWN_LEFT','HOP_DOWN_RIGHT')
ATLAS = Path('gfx/blocksets/johto_dark_cave_violet_gold.bst')
MOUTHS = [(12,17,'WHIRL_ISLAND_NW',1),(36,19,'WHIRL_ISLAND_NE',1),
          (12,37,'WHIRL_ISLAND_SW',1),(36,45,'WHIRL_ISLAND_SE',1)]

def sha(b): return hashlib.sha256(b).hexdigest()

def gold_snapshot(gold):
    """Read only physical metadata, blocks, collision and Warp rows, no scripts/objects."""
    dims = (gold/'constants/map_constants.asm').read_text()
    attrs = (gold/'data/maps/attributes.asm').read_text()
    profiles = (gold/'data/maps/maps.asm').read_text()
    table = collision_rows(gold,'TILESET_DARK_CAVE')
    assets = {}
    records = {}
    def dimensions(sym):
        m = re.search(rf'^\s*map_const\s+{sym},\s*(\d+),\s*(\d+)',dims,re.M)
        return tuple(map(int,m.groups()))
    def warps(name,grid,w,h):
        text = (gold/'maps'/f'{name}.asm').read_text()
        rows = []
        for x,y,target,n in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*([A-Z_0-9]+),\s*(\d+)',text,re.M):
            x,y,n=map(int,(x,y,n))
            if not (0<=x<2*w and 0<=y<2*h): raise ValueError('Warp outside map')
            rows.append(dict(x=x,y=y,target=target,target_gold_ordinal=n,
                             source_role=grid[y*2*w+x]))
        return rows
    def read_grid(name,w,h,t):
        b=(gold/'maps'/f'{name}.blk').read_bytes()
        if len(b)!=w*h: raise ValueError('Gold block length '+name)
        grid=[t[b[(y//2)*w+x//2]][(y%2)*2+x%2] for y in range(2*h) for x in range(2*w)]
        return b,grid
    for ident,name,sym in MAPS:
        w,h=dimensions(sym)
        b,grid=read_grid(name,w,h,table)
        rolebytes=bytes(ROLES.index(x) for x in grid)
        border=int(re.search(rf'^\s*map_attributes\s+{name},\s*{sym},\s*\$([0-9a-f]+)',attrs,re.M|re.I).group(1),16)
        profile=re.search(rf'^\s*map\s+{name},\s*TILESET_DARK_CAVE,\s*CAVE,\s*LANDMARK_WHIRL_ISLANDS,\s*MUSIC_UNION_CAVE,\s*TRUE,\s*PALETTE_DARK,',profiles,re.M)
        if not profile: raise ValueError('Gold physical profile drift '+name)
        assets[STAGE/(name+'.gold.blk')]=b
        assets[STAGE/(name+'.gold_roles.bin')]=rolebytes
        records[sym]=dict(id=ident,name=name,size_blocks=[w,h],size_cells=[2*w,2*h],border=border,
                          border_roles=list(table[border]),blocks_sha256=sha(b),roles_sha256=sha(rolebytes),
                          role_counts=dict(Counter(grid)),warps=warps(name,grid,w,h))
    w,h=dimensions('ROUTE_41')
    rb,rg=read_grid('Route41',w,h,collision_rows(gold,'TILESET_JOHTO'))
    route=warps('Route41',rg,w,h)
    if [(r['x'],r['y'],r['target'],r['target_gold_ordinal']) for r in route]!=MOUTHS:
        raise ValueError('Route41 original mouth order drift')
    for r in route:
        r['neighbor_roles']={d:rg[(r['y']+dy)*2*w+r['x']+dx] for d,dx,dy in [('south',0,1),('north',0,-1),('west',-1,0),('east',1,0)]}
    meta=resolve_tileset_resources(gold,'TILESET_DARK_CAVE')['metatiles']
    contract=dict(stage='REF-376F_INACTIVE_PHYSICAL_RESOURCES',active=False,
                  tileset='TILESET_DARK_CAVE',landmark='LANDMARK_WHIRL_ISLANDS',music='MUSIC_UNION_CAVE',palette='PALETTE_DARK',
                  role_encoding=list(ROLES),atlas_sha256=sha((gold/meta).read_bytes()),
                  maps=records,route41=dict(size_blocks=[w,h],blocks_sha256=sha(rb),warps=route))
    return contract,assets

# Independent freeze of the Gold-derived manifest, including original Warp ordinals.
CONTRACT_SHA256 = 'f60de3bae75c891742053bbf1b3964af4f5c87b96284fe422eaf9c882b78d9e6'

def audit(root, gold=None, overrides=None):
    overrides=overrides or {}
    errors=[]
    def ck(ok,msg):
        if not ok: errors.append(msg)
    def read(p):
        value=overrides.get(str(p))
        if value is not None: return value.encode() if isinstance(value,str) else value
        return (root/p).read_bytes()
    try:
        raw=read(CONTRACT); c=json.loads(raw)
        ck(sha(raw)==CONTRACT_SHA256,'frozen Gold manifest drift')
        # The JSON is the immutable REF-376F *resource-manifest origin*; current active IDs and runtime objects are checked below.
        ck(c['active'] is False and c['role_encoding']==list(ROLES),'frozen REF-376F manifest / role encoding drift')
        ck(sha(read(ATLAS))==c['atlas_sha256'],'shared cave atlas differs from Gold')
        ck(sha(read('maps/johto_pilot/Route41.runtime.blk'))==c['route41']['blocks_sha256'],'Route41 original blocks drift')
        slots=active_ids(read('data/johto_stable_id_slots.asm').decode())
        ck({i:slots.get(i) for i in range(52,60)}=={52:74,53:75,54:76,55:78,56:77,57:79,58:80,59:81},'island active roster must be eight maps')
        fixed=read('constants/johto_fixed_map_ids.asm').decode()
        runtime=read('engine/johto_pilot_runtime.asm').decode()
        routes=registered_routes(runtime)
        sea='JOHTO_ROUTE_41_LOCAL_ID'
        live_maps=[('NW','NW','G'),('NE','NE','H'),('SW','SW','H'),('SE','SE','H'),('CAVE','Cave','I'),('B1F','B1F','I'),('B2F','B2F','J'),('LUGIA_CHAMBER','Lugia','K')]
        expected=set()
        role=read('engine/johto_dark_cave_stage2.asm').decode()
        def commands(t): return '\n'.join(l.split(';',1)[0].strip() for l in t.splitlines() if l.split(';',1)[0].strip())
        for name,label,ver in live_maps:
            record=c['maps']['WHIRL_ISLAND_'+name]; w,h=record['size_blocks']; border=record['border']
            sym='JOHTO_WHIRL_ISLAND_'+name+'_LOCAL_ID'
            live_files = {
                'NW': 'northwest_runtime.asm',
                'NE': 'northeast_runtime.asm',
                'SW': 'southwest_runtime.asm',
                'SE': 'southeast_runtime.asm',
                'CAVE': 'cave_runtime.asm',
                'B1F': 'b1f_runtime.asm',
                'B2F': 'b2f_runtime.asm',
                'LUGIA_CHAMBER': 'lugia_chamber_runtime.asm',
            }
            live=read(STAGE/live_files[name]).decode()
            ck(warp_objects(live,f'JohtoWhirl{label}RuntimeObjects376{ver}')==[(a['x'],a['y'],a['target_gold_ordinal']-1) for a in record['warps']],name+' exact Gold ordinal Warp rows')
            ck(f'db {h}, {w}' in live and f'db ${border:02X}' in live and (('db 1 ; Gold physical Strength boulder only; no NPCs/events' in live and 'object SPRITE_BOULDER, 23, 26, STAY, BOULDER_MOVEMENT_BYTE_2, $1' in live) if name=='B1F' else 'db 0 ; no NPCs/events' in live) and 'db 0 ; no items/signs' in live,name+' header/border/event isolation')
            for i,a in enumerate(record['warps']):
                dest='JOHTO_'+a['target']+'_LOCAL_ID'
                expected.add(f'MAP_REGION_JOHTO,{sym},{i},MAP_REGION_JOHTO,{dest}')
                if dest==sea: expected.add(f'MAP_REGION_JOHTO,{sea},{a["target_gold_ordinal"]-1},MAP_REGION_JOHTO,{sym}')
            body=commands(role.split(f'JohtoWhirl{label}RoleAt376{ver}::')[1].split(f'JohtoWhirl{label}GoldRoles376{ver}::')[0])
            ck(f'cp {w*2}' in body and f'cp {h*2}' in body,name+' bounds')
            ck(f'cp {sym}\njr z, .whirl376G' in commands(role),name+' Flash group')
            guard=body.split('pop de\n',1)[1]
            ck(guard=='ret\n.wall\nld a, 1\nret',name+' open ladders / NE hops')
        ck(set(row for row in routes if 'WHIRL_ISLAND' in row)==expected,'eight-map reciprocal runtime Warp drift')
        ck(len(routes)==len(set(routes)), 'active Warp rows must be unique; full inventory checked by Warp gate')
        ck(warp_objects(read('data/johto_west_sea_runtime.asm').decode(),'JohtoRoute41RuntimeObjects')==[(12,17,0),(36,19,0),(12,37,0),(36,45,0)],'Route41 four original mouths')
        ck(version_at_least(read('data/game_version.asm').decode(), 'REF-376O'),'eight-map stage version')
        # Every Gold Warp arrival is classified from the *destination* cell:
        # CAVE mouths simulate one DOWN step; LADDER and DOWN-carpet landings
        # stay put. This is the same PlayerStepOutFromDoor path used by houses
        # and the established Dark Cave / Mt Mortar cave-mouth profiles.
        ids_source = fixed + read('constants/region_map_constants.asm').decode()
        arrival_rows = []
        for source_sym, source_record in c['maps'].items():
            for ordinal, source_warp in enumerate(source_record['warps'], 1):
                target_sym = source_warp['target']
                target_record = (c['route41'] if target_sym == 'ROUTE_41' else c['maps'][target_sym])
                target_warp = target_record['warps'][source_warp['target_gold_ordinal'] - 1]
                target_role = target_warp['source_role']
                target_map_id = ('JOHTO_ROUTE_41_LOCAL_ID' if target_sym == 'ROUTE_41'
                                 else 'JOHTO_' + target_sym + '_LOCAL_ID')
                expected_step = 1 if target_role == 'CAVE' else 0
                actual_step = trace_arrival(runtime, runtime, ids_source, target_map_id,
                                            target_warp['x'], target_warp['y'])
                ck(actual_step == expected_step,
                   f'{source_sym} #{ordinal} -> {target_sym} #{source_warp["target_gold_ordinal"]} arrival role {target_role} must return {expected_step}')
                arrival_rows.append((target_sym, target_warp['x'], target_warp['y'], target_role))
                if target_role == 'CAVE':
                    if target_sym == 'ROUTE_41':
                        next_role = target_record['warps'][source_warp['target_gold_ordinal'] - 1]['neighbor_roles']['south']
                    else:
                        target_width = c['maps'][target_sym]['size_cells'][0]
                        target_roles = read(STAGE / (c['maps'][target_sym]['name'] + '.gold_roles.bin'))
                        next_role = ROLES[target_roles[(target_warp['y'] + 1) * target_width + target_warp['x']]]
                    ck(next_role != 'WALL', f'{target_sym} CAVE arrival has no DOWN landing at {(target_warp["x"], target_warp["y"] + 1)}')
        cave_arrivals = sorted({(m,x,y) for m,x,y,r in arrival_rows if r == 'CAVE'})
        ck(cave_arrivals == [('ROUTE_41',12,17), ('ROUTE_41',12,37),
                             ('ROUTE_41',36,19), ('ROUTE_41',36,45),
                             ('WHIRL_ISLAND_B1F',17,21), ('WHIRL_ISLAND_B2F',7,25)],
           'all Gold CAVE arrivals must have exact DOWN profiles')
        ck('cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID\njr c,.notWhirlCarpet376H\ncp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1\njr c,.armJohtoCarpetArrival' in commands(read('home/overworld.asm').decode()),'eight-map arrival rearm')
        ck('cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID\njr c, .notWhirlNW376G\ncp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1\njr nc, .notWhirlNW376G\njp JohtoWhirlWarpMode376I' in commands(runtime),'Whirl warp dispatch')
        ck('call JohtoWhirlCarpetCell376I\nld a, e\nand a\nret nz\nld e, 2\nret' in commands(runtime),'ladder STEP_ON and carpet stand split')
        ck('ld a, c\ncp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID\njr c, .otherDarkSource376I\ncp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1\njr c, .copyDark365' in commands(runtime),'Whirl internal Flash palette continuity')
        vb=read('color/vblank.asm').decode()
        hook=commands(vb.split('GbcVBlankHook:',1)[1].split('; If necessary, copy palettes',1)[0])
        ck('call JohtoMtMortarAnimateCaveWater374M\ncall JohtoSeaAnimationMap376D' in hook,
           'waterfall animator must run before other moving-tile writers')
        anim=vb.split('JohtoMtMortarAnimateCaveWater374M:',1)[1].split('; This is the last vblank',1)[0]
        ck('cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID' in anim and 'cp $98' in anim,
           'B2F waterfall is enabled with the two-line-safe VBlank window')
        # Final chamber: exact directional carpet exit; its B2F CAVE target
        # now receives the normal one-step DOWN cave-mouth arrival profile.
        chamber='JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID'
        carpet_mode=commands(runtime.split('JohtoWhirlCarpetCell376I::',1)[1])
        ck(f'cp {chamber}\njr z, .lugia376K' in carpet_mode and
           '.lugia376K\nld a, [wXCoord]\ncp 9\nret nz\n.south\nld a, [wYCoord]\ncp 13\n.match\nret nz\nld e, 1\nret' in carpet_mode,
           'Lugia exact DOWN carpet cell (9,13)')
        ck(carpet_mode.startswith('ld e, 0\nld a, [wCurLocalMapID]\ncp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID\nret z\ncp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID\nret z'), 'B1F/B2F CAVE STEP_ON, not directional carpet')
        arrival_mode=commands(runtime.split('JohtoPilotGateArrivalStep::',1)[1].split('JohtoPilotGateDoorApproachAllowed::',1)[0])
        ck('cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID\njr z, .whirlB1FCaveArrival376L\ncp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID\njr z, .whirlB2FCaveArrival376L' in arrival_mode, 'B1F/B2F CAVE arrival dispatch')
        ck('.whirlB1FCaveArrival376L\nld a, [wXCoord]\ncp 17\nret nz\nld a, [wYCoord]\ncp 21\nret nz\nld e, D_DOWN\nret\n.whirlB2FCaveArrival376L\nld a, [wXCoord]\ncp 7\nret nz\nld a, [wYCoord]\ncp 25\nret nz\nld e, D_DOWN\nret' in arrival_mode, 'exact B1F/B2F cave-mouth DOWN profiles')
        for entry in ('JohtoPilotGateExteriorCollisionAllowed','JohtoPilotGateCollisionExitAllowed'):
            code=commands(runtime.split(entry+'::',1)[1].split('\nJohtoPilot',1)[0])
            ck(f'cp {chamber}\njp z, JohtoWhirlNWDownCarpet376G' in code, 'Lugia directional exit '+entry)
        ck('JohtoWhirlNWDownCarpet376G::\nld e, 0\nld a, [wPlayerDirection]\ncp PLAYER_DIR_DOWN\nret nz\njr JohtoWhirlCarpetCell376I' in commands(runtime),'Whirl DOWN direction guard')
        ck(f'cp {chamber}\njp z, JohtoWhirlLugiaRoleAt376K' in commands(role), 'Lugia role dispatch')
        # No event/object/script payload and no automatic transfer on arrival.
        live=commands(read(STAGE/'lugia_chamber_runtime.asm').decode())
        ck('JohtoWhirlLugiaScript376K::\ncall EnableAutoTextBoxDrawing\nret\nJohtoWhirlLugiaTextPointers376K:\nJohtoWhirlLugiaRuntimeObjects376K::\ndb $0F\ndb 1\ndb 13, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR\ndb 0\ndb 0' in live, 'Lugia empty physical-only runtime')
        ledges=read('engine/overworld/ledges.asm').decode()
        for name in ('NE','B1F'):
            m=c['maps']['WHIRL_ISLAND_'+name];w,h=m['size_cells'];raw=read(STAGE/(m['name']+'.gold_roles.bin'))
            rows=[]
            for i,v in enumerate(raw):
                for direction in {4:['DOWN'],5:['LEFT'],10:['RIGHT'],11:['DOWN','LEFT'],12:['DOWN','RIGHT']}.get(v,[]):
                    dx,dy={'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}[direction]; x,y=i%w,i//w; xx,yy=x+2*dx,y+2*dy
                    ck(0<=xx<w and 0<=yy<h and raw[yy*w+xx]!=1,name+' hop landing')
                    rows.append(f'db {x}, {y}, PLAYER_DIR_{direction}')
            ck(commands(ledges.split(f'JohtoWhirl{name}GoldHops376I:',1)[1].split('db $ff',1)[0])=='\n'.join(rows),name+' Gold hop table')
            ck(f'cp JOHTO_WHIRL_ISLAND_{name}_LOCAL_ID\njp z, .whirl{name}376I' in commands(ledges) and f'cp JOHTO_WHIRL_ISLAND_{name}_LOCAL_ID\njp z, .whirl{name}Guard376I' in commands(ledges),name+' hop and landing dispatch')
        for label in ('.whirlNE376I','.whirlB1F376I','.whirlNEGuard376I','.whirlB1FGuard376I','.mortar2F374O','.mortar2FGuard374O'):
            ck(ledges.splitlines().count(label)==1,'ledge local label '+label)
        # REF-376M: exact Gold physical boulder and saved exterior anchors.
        esc=commands(read('engine/johto_escape.asm').decode())
        src=esc.split('JohtoWhirlEscapeRemember376M::',1)[1].split('JohtoWhirlEscapeAllowed376M::',1)[0]
        ck('ld a, d\ncp JOHTO_ROUTE_41_LOCAL_ID\nret nz\nld a, [wWarpedFromWhichWarp]\ncp 4\njr nc, .invalid' in src, 'Whirl exterior-only source/ordinal guard')
        ck('ld a, [hl]\ncp e\njr nz, .invalid\nld a, c\ninc a\nadd a, a\nadd a, a\nor $60' in src, 'Whirl source destination/validity ABI')
        ck('and $83\nor b\nld [hl], a' in src, 'Whirl preserve unrelated save bits')
        ck('.targets\ndb JOHTO_WHIRL_ISLAND_NW_LOCAL_ID, JOHTO_WHIRL_ISLAND_NE_LOCAL_ID\ndb JOHTO_WHIRL_ISLAND_SW_LOCAL_ID, JOHTO_WHIRL_ISLAND_SE_LOCAL_ID' in src, 'Whirl source ordinal table')
        allowed=esc.split('JohtoWhirlEscapeAllowed376M::',1)[1]
        ck('and $7c\ncp $64\njr c, .deny\ncp $74\njr nc, .deny\nscf\nret' in allowed,'Whirl invalid/old saved anchor deny')
        for entry,branch in [('JohtoEscapeRememberOutdoorSource374G::','jp c, JohtoWhirlEscapeRemember376M'),('JohtoEscapeIsTarget374G::','jp c, .allow'),('JohtoEscapeAllowed374G::','jp c, JohtoWhirlEscapeAllowed376M'),('JohtoEscapeApply374G::','jp c, .whirl376M')]:
            body=esc.split(entry,1)[1].split('\n.otherTarget376M\n',1)[0]
            ck('cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID' in body and 'cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1' in body and branch in body,'Whirl eight-map escape dispatch '+entry)
        land=esc.split('.whirlLandings376M\n',1)[1].split('JohtoWhirlEscapeRemember376M::',1)[0]
        # The first occurrence is the table label; use exact ordered payload records.
        pairs=re.findall(r'FLYWARP_DATA JOHTO_ROUTE_41_WIDTH, (\d+), (\d+)',land)
        outdoor=read('maps/johto_pilot/Route41.roles.bin')
        expect=[(str(w['y']+1),str(w['x'])) for w in c['route41']['warps']]
        ck(pairs==expect and all(w['neighbor_roles']['south']=='FLOOR' and outdoor[(w['y']+1)*50+w['x']]==0 for w in c['route41']['warps']), 'Whirl exact safe outdoor landings')
        ck('and $1c\nrrca\nrrca\ndec a\nld l, a\nld h, 0\nadd hl, hl\nld d, h\nld e, l\nadd hl, hl\nadd hl, de\nld de, .whirlLandings376M\nadd hl, de\nld a, JOHTO_ROUTE_41_LOCAL_ID\njp .land' in esc,'Whirl six-byte landing table indexing')
        constants=read('constants/event_constants.asm').decode()
        for i,name in enumerate(('ORIGIN_A','ORIGIN_B','ORIGIN_C','MAGIC_A','MAGIC_B'),2):
            ck(bool(re.search(r'(?m)^\s*const EVENT_JOHTO_WHIRL_ESCAPE_'+name+r'\s+; current 3D'+str(i)+r', \(D845, bit '+str(i)+r'\)',constants)), 'Whirl save bit reservation '+name)
        player=commands(read('engine/overworld/player_state.asm').decode())
        push=commands(read('data/johto_mount_mortar_stage/mount_mortar_1f_inside_runtime.asm').decode())
        ck('CheckForCollisionWhenPushingBoulder:\njpab JohtoCaveStrengthPushDispatch376M' in player and 'cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID\njr nz, .legacy\n.mountMortar\ncallab JohtoMtMortarStrengthCheckPush374V' in push and 'jpab CheckForCollisionWhenPushingBoulderLegacy' in push,'Whirl Strength dispatch and legacy fallback')
        ck('cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID\njr z, .whirl376M' in push and '.whirl376M\nld d, b\nld e, c\ncallab JohtoWhirlB1FPushFloor376M\nld a, e\nand a\njr nz, .blocked\n.sprites\ncallba CheckForBoulderCollisionWithSprites\njr c, .blocked' in push,'Whirl Strength destination/sprite collision ABI')
        ck('JohtoWhirlB1FPushFloor376M::\nld b, d\nld c, e\nld e, 1\nld a, [wCurLocalMapID]\ncp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID\nret nz\ncall JohtoWhirlB1FRoleAt376I\nand a\nret nz\nld e, 0\nret' in commands(role),'Whirl Strength FLOOR-only guard')
        ck(read(STAGE/'WhirlIslandB1F.gold_roles.bin')[26*40+23]==0,'Whirl original boulder FLOOR')
        if gold is not None:
            boulders=re.findall(r'(?m)^\s*object_event\s+(\d+),\s*(\d+),\s*SPRITE_BOULDER,\s*SPRITEMOVEDATA_STRENGTH_BOULDER', (gold/'maps/WhirlIslandB1F.asm').read_text())
            ck(boulders==[('23','26')],'Whirl original Gold Strength object')
        sign=commands(read('engine/overworld/map_name_sign.asm').decode())
        for n in (1,2):
            ck(f'cp JOHTO_WHIRL_ISLAND_B{n}F_LOCAL_ID\njp z, .johtoWhirlB{n}F376M' in sign and f'.johtoWhirlB{n}F376M\nld hl, .JohtoWhirlIslandsName\nld b, MAP_NAME_SIGN_BASEMENT | {n}\nret' in sign,'Whirl distinct B'+str(n)+'F sign')
        graph={sym:r['warps'] for sym,r in c['maps'].items()}
        graph['ROUTE_41']=c['route41']['warps']
        ck(sum(map(len,graph.values()))==34,'Gold Warp cardinality drift')
        for ident,name,sym in MAPS:
            r=c['maps'][sym]; w,h=r['size_blocks']; b=read(STAGE/(name+'.gold.blk')); roles=read(STAGE/(name+'.gold_roles.bin'))
            ck(r['id']==ident and r['name']==name and bool(re.search(rf'JOHTO_{sym}_LOCAL_ID\s+EQU\s+{ident}\b',fixed)),name+' stable identity drift')
            ck(len(b)==w*h and len(roles)==4*w*h and r['size_cells']==[2*w,2*h],name+' dimension drift')
            ck(sha(b)==r['blocks_sha256'] and sha(roles)==r['roles_sha256'],name+' block/role digest drift')
            ck(dict(Counter(ROLES[v] for v in roles))==r['role_counts'],name+' role counts drift')
            for row in r['warps']:
                x,y=row['x'],row['y']
                ck(0<=x<2*w and 0<=y<2*h and ROLES[roles[y*2*w+x]]==row['source_role'],name+' Warp cell drift')
        for sym, rows in graph.items():
            for n,row in enumerate(rows,1):
                target=graph[row['target']][row['target_gold_ordinal']-1]
                ck(row['target_gold_ordinal']>0 and (target['target'],target['target_gold_ordinal'])==(sym,n),f'{sym} #{n} reciprocal Warp drift')
        if gold is not None:
            expected,assets=gold_snapshot(gold)
            ck(c==expected,'manifest differs from original Gold')
            for p,b in assets.items(): ck(read(p)==b,str(p)+' differs from original Gold')
    except (OSError,ValueError,KeyError,IndexError,TypeError,AttributeError) as exc:
        errors.append('invalid stage: '+str(exc))
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--root',type=Path,default=ROOT); p.add_argument('--gold-root',type=Path)
    a=p.parse_args(); errors=audit(a.root,a.gold_root)
    for e in errors: print('FAIL',e)
    if not errors: print('PASS Whirl Islands: 8 maps, 34 directed Gold Warps, 17 reciprocal pairs; eight maps active, all maps registered, no story/item events, one original physical boulder and four escape anchors')
    return bool(errors)
if __name__=='__main__': raise SystemExit(main())
