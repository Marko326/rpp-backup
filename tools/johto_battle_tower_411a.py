#!/usr/bin/env python3
"""Actual four-room atlas and map-specific eventless Warp contract; no CPU simulation."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from pathlib import Path
from collections import deque
import argparse, hashlib, json, os, re
from johto_battle_tower_410a import inspect, coll, role
from johto_battle_tower_410c import audit as audit_old
from johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects, trace_arrival
from johto_gate_palette_audit_310 import color_bands, palette_sets, palette_tags
from johto_vertical_gate_runtime_314 import _rows, END_LABELS
ROOT=Path(__file__).resolve().parents[1]
ST=Path('data/johto_battle_tower_stage/runtime')
L,E,H,B=('JOHTO_BATTLE_TOWER_'+x+'_LOCAL_ID' for x in ('1F','ELEVATOR','HALLWAY','BATTLE_ROOM'))
MAPS={L:('BattleTower1F','Lobby',8,5), E:('BattleTowerElevator','Elevator',2,2), H:('BattleTowerHallway','Hallway',11,2), B:('BattleTowerBattleRoom','BattleRoom',4,4)}
O='JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID'
WARPS={L:[(7,9,O,2),(8,9,O,3),(7,0,E,0)], E:[(1,3,L,2),(2,3,H,0)], H:[(11,1,E,1)]+[(x,0,B,0) for x in (5,7,9,13,15)], B:[(3,7,H,3),(4,7,H,3)]}
LABELS=('GRAY','RED','GREEN','WATER','YELLOW','BROWN','ROOF','TEXT')
SOURCE=('gray','red','green','water (blue)','yellow','brown','roof','text')
def need(ok,msg):
    if not ok: raise AssertionError(msg)
def digest(b):return hashlib.sha256(b).hexdigest()

def audit_elevator_lateral(root=ROOT, *, profiles=None):
    """REF-411D: exact source profile contract for door entry, not CPU emulation."""
    root=Path(root)
    vert=profiles if profiles is not None else (root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    grid=read_asset(root/ST/'Elevator.roles.bin')
    need(len(grid)==16 and tuple(grid[12:])==(0,1,1,0),'elevator bottom FLOOR/DOOR grid')
    def rows(name):
        label='JohtoVerticalGate'+name+'Profiles314'
        return [r[1:] for r in _rows(vert,label,END_LABELS[label]) if r[0]==E]
    # Both original downward STEP_ON doors and all four horizontal approaches.
    before=[('PLAYER_DIR_DOWN','1','2'),('PLAYER_DIR_DOWN','2','2')]
    after=[('PLAYER_DIR_DOWN','1','3','2'),('PLAYER_DIR_DOWN','2','3','2')]
    for x,dx in ((0,1),(1,1),(2,-1),(3,-1)):
        direction='PLAYER_DIR_RIGHT' if dx==1 else 'PLAYER_DIR_LEFT'
        before.append((direction,str(x),'3'))
        after.append((direction,str(x+dx),'3','3'))
    need(sorted(rows('BeforeStep'))==sorted(before),'elevator exact before-step profiles')
    need(sorted(rows('AfterStep'))==sorted(after),'elevator exact after-step profiles')
    need(rows('Arrival')==[('1','3','D_UP'),('2','3','D_UP')],'elevator original arrival profiles')
    need(rows('Bounds')==[('4','4')],'elevator closed bounds')
    # Source-level table interpretation: all six directed horizontal steps
    # across the bottom strip are safe. The two outer-edge steps stay closed.
    for x in range(4):
        for dx,d in ((-1,'PLAYER_DIR_LEFT'),(1,'PLAYER_DIR_RIGHT')):
            nx=x+dx
            bypass=(d,str(x),'3') in rows('BeforeStep')
            matches=[int(r[3]) for r in rows('AfterStep') if r[:3]==(d,str(nx),'3')]
            if 0<=nx<4:
                need(bypass or grid[12+nx]==0,'elevator lateral step blocked '+str((x,nx)))
                need(matches==([3] if nx in (1,2) else []),'elevator lateral transfer '+str((x,nx)))
            else:
                need(not bypass and not matches,'elevator outer edge bypass')
    return 6

def audit(root=ROOT,reference=None):
    root=Path(root); read=lambda p:(root/p).read_text(); blob=lambda p:read_asset(root/p)
    # Preserve the entire earlier physical route and original exterior contract.
    audit_old(root,reference)
    audit_elevator_lateral(root)
    pre=json.loads(read('docs/REF410A_BATTLE_TOWER_PREFLIGHT.json'));manifest=json.loads(read(ST/'manifest.json'))
    gfx=blob(ST/'Lobby.gfx.bin');meta=blob(ST/'Lobby.meta.bin');tags=palette_tags(read(ST/'Lobby.palette.asm'))
    need(len(gfx)==96*16 and len(meta)==64*16 and len(tags)==96,'atlas dimensions')
    keys=[(gfx[t*16:t*16+16],tags[t]) for t in range(96)]
    need(len(set(keys[:87]))==87,'87 unique art and palette combinations')
    # Actual runtime palette bands, not only source tag names.
    headers=re.findall(r'(?m)^\s*tileset\s+([^\n]+)',read('data/tileset_headers.asm'))
    idx=next(i for i,row in enumerate(headers) if 'JohtoTowerLobbyMeta410C' in row)
    sets=palette_sets(read('color/data/map_palette_sets.asm')); bands=color_bands(read('color/data/map_palettes.asm'))
    rgb=pre['palette']['crystal_tower_inside_rgb'];used_tags=set(tags[:87]);need(used_tags=={'GRAY','RED','WATER','YELLOW','BROWN'},'unexpected palette labels')
    for tag in used_tags:
        i=LABELS.index(tag);need([list(v) for v in bands[sets[idx*8+i]]]==rgb[SOURCE[i]],'Crystal RGB '+tag)
    pilot=read('engine/johto_pilot_runtime.asm');vert=read('data/johto_vertical_gate_runtime_314.asm');syms=read('constants/johto_fixed_map_ids.asm')+read('constants/region_map_constants.asm');rt=read(ST/'runtime.asm'); land=read('engine/johto_land_collision_gateway_272.asm'); ids=active_ids(read('data/johto_stable_id_slots.asm'));routes=registered_routes(pilot)
    need(len(ids)==244 and all(ids.get(i)==i for i in range(226,232)),'stable map registration');need(len(routes)==len(set(routes))==835,'route count')
    guard=read('color/vblank.asm').split('\n.worldAnimation382A\n',1)[1].split('call JohtoMtMortarAnimateCaveWater374M',1)[0];need('cp JOHTO_BATTLE_TOWER_LOBBY\n    jr z, .afterSea376D' in guard,'indoor animation guard')
    src_records=read('data/johto_pilot_source_resources.asm');runtime_records=read('data/johto_pilot_runtime_assets.asm');header_records=read('data/johto_header_descriptors.asm')
    used=set(); grids={}; count=0; original_rows={}
    for i,(sym,(n,k,w,h)) in enumerate(MAPS.items()):
        data=blob(ST/(n+'.crystal.blk')); g=blob(ST/(k+'.roles.bin')); W,Ht=w*2,h*2;label='Johto'+n+'Runtime'
        need(len(data)==w*h and digest(data)==pre['reference_sha256']['crystal/maps/'+n+'.blk'],'Crystal map bytes '+n)
        need(len(g)==W*Ht and set(g)<={0,1,3},'role grid '+n); grids[sym]=(W,Ht,g)
        tiles={t for v in set(data)|{0} for t in meta[v*16:v*16+16]};need(max(tiles)<87,'atlas range '+n);used|=tiles
        need(f'db MAP_REGION_JOHTO, {sym}, {w}, {h}\n    dw {label}Blocks' in src_records,'source descriptor '+n)
        need(f'db {sym}, JOHTO_BATTLE_TOWER_LOBBY, {w}, {h}\n    dw {label}Blocks' in runtime_records,'runtime descriptor '+n)
        need(f'dw {label}Header\n    db BANK({label}Header)' in header_records,'header descriptor '+n)
        need(f'{label}Header::\n    db JOHTO_BATTLE_TOWER_LOBBY\n    db {h}, {w}' in rt,'header dimensions '+n)
        actual=warp_objects(rt,label+'Objects');need(actual==[(x,y,d) for x,y,t,d in WARPS[sym]],'warp object table '+n)
        need(re.search(r'cp '+sym+r'\s+ret z',pilot.split('JohtoPilotIsVerticalGatePairMap314::')[1].split('JohtoPilotGateArrivalStep::')[0]),'vertical dispatcher '+n)
        if sym!=L:
            need(re.search(r'cp '+sym+r'\s+jp z, \.tower411A',land),'collision dispatcher '+n)
            need(f'db {sym}, {W}, {Ht}' in vert,'closed bounds '+n)
        guide_positions={L:(7,6,"DOWN"),E:(1,2,"RIGHT"),H:(11,2,"DOWN"),B:(1,6,"RIGHT")}
        tail=r'db 0, 0'
        if 'INCLUDE "data/johto_battle_tower_stage/runtime/guide.asm"' in rt and sym in guide_positions:
            x,y,direction=guide_positions[sym]
            tail=rf'db 0, 1\s*object SPRITE_CABLE_CLUB_WOMAN, {x}, {y}, STAY, {direction}, \$1'
        need(re.search(r'\b'+label+r'Objects::\s*db \$00\s*db \d+\s*(?:db [^\n]+JOHTO_REGISTERED_WARP_SELECTOR\s*)+'+tail,rt),'exact tower object contract '+n)
        approaches=[]
        for j,(x,y,target,d) in enumerate(WARPS[sym]):
            need(f'MAP_REGION_JOHTO,{sym},{j},MAP_REGION_JOHTO,{target}' in routes,'registered route '+n)
            carpet=(sym==L and j<2) or sym==B;down=carpet or sym==E; direction='PLAYER_DIR_DOWN' if down else 'PLAYER_DIR_UP';ay=y-1 if down else y+1
            need(g[y*W+x]==(3 if carpet else 1) and g[ay*W+x]==0,'warp role/approach '+n+str((x,y)))
            need(f'db {sym}, {direction}, {x}, {ay}' in vert,'before profile '+n)
            need(f'db {sym}, {direction}, {x}, {y}, {1 if carpet else 2}' in vert,'after profile '+n)
            need(trace_arrival(pilot,vert,syms,sym,x,y)==(0 if carpet else 2 if down else 1),'arrival trace '+n+str((x,y)))
            approaches.append((x,ay));count+=1
            if target!=O:need(d<len(WARPS[target]),'destination ordinal')
        # Reach every approach from every arrival, using only original FLOOR cells.
        seen={approaches[0]};q=deque(seen)
        while q:
            x,y=q.popleft()
            for u,v in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if 0<=u<W and 0<=v<Ht and g[v*W+u]==0 and (u,v) not in seen:seen.add((u,v));q.append((u,v))
        need(set(approaches)<=seen,'physical floor connectivity '+n)
        if reference:
            ref=Path(reference);attrs=(ref/'crystal/data/maps/attributes.asm').read_text();need(re.search(r'^\s*map_attributes\s+'+n+r'\s*,\s*[^,]+,\s*\$00,\s*0\s*$',attrs,re.M),'original indoor border/connection '+n)
            source=(ref/'crystal/maps'/f'{n}.asm').read_text();orig=[(int(x),int(y)) for x,y in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),',source,re.M)]
            need(orig==[(x,y) for x,y,_,_ in WARPS[sym]],'original warp positions '+n)
            cc=coll((ref/'crystal/data/tilesets/battle_tower_inside_collision.asm').read_text());expected=bytes(0 if (v:=role(data,w,x,y,cc))=='FLOOR' else 3 if v=='WARP_CARPET_DOWN' else 1 for y in range(Ht) for x in range(W));need(g==expected,'original role grid '+n)
    need(used==set(range(87)),'exactly 87 live slots')
    need(count==13,'all four indoor map warp count')
    need('callab JohtoTowerLand411A' in land,'banked collision dispatch')
    for x,d,nx in [(3,'PLAYER_DIR_RIGHT',4),(4,'PLAYER_DIR_LEFT',3)]:
        need(f'db {B}, {d}, {x}, 7' in vert and f'db {B}, {d}, {nx}, 7, 3' in vert,'paired carpet lane profile')
    # Every room has a path back to the lobby. Distinct elevator exits avoid trapping an eventless player.
    for sym in MAPS:
        reached={sym};q=deque(reached)
        while q:
            for _,_,t,_ in WARPS[q.popleft()]:
                if t in MAPS and t not in reached:reached.add(t);q.append(t)
        need(reached==set(MAPS),'round trip map graph '+sym)
    if reference:
        r,out,_=inspect(root,reference);need(r['reference_sha256']==pre['reference_sha256'],'original input SHA256 set');need(r['indoor']['asset_sha256']==pre['indoor']['asset_sha256'],'exact original atlas output SHA256')
        sg=out['inside.compact.bin'];sm=out['inside.metatiles.bin'];sp=palette_tags(out['inside.palette.asm'].decode())
        for n,k,w,h in MAPS.values():
            data=blob(ST/(n+'.crystal.blk'));need(data==out[n+'.blk'],'original blk '+n)
            for v in set(data)|{0}:
                for a,b in zip(meta[v*16:v*16+16],sm[v*16:v*16+16]):need(keys[a]==(sg[b*16:b*16+16],sp[b]),'exact tile art/tag '+n+str(v))
    return dict(status='PASS_STATIC_REFERENCE' if reference else 'PASS_STATIC_ONLY',reference_replayed=bool(reference),maps=240,warps=814,indoor_maps=4,indoor_slots=87,indoor_warps=count,added_warps=11,original_event_positions=True if reference else None,rom_built=False)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--project',type=Path,default=ROOT);p.add_argument('--reference',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));a=p.parse_args();print(json.dumps(audit(a.project,a.reference),indent=2))
