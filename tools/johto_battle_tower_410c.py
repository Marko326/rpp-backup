#!/usr/bin/env python3
"""Static runtime contract for the 410C physical tower, not a CPU emulator."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from pathlib import Path
from collections import deque
import argparse, json, re, os
from hashlib import sha256
from johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects, trace_arrival
from johto_battle_tower_410a import coll, role
ROOT=Path(__file__).resolve().parents[1]
ST=Path('data/johto_battle_tower_stage/runtime')
G='JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID'; O='JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID'; L='JOHTO_BATTLE_TOWER_1F_LOCAL_ID'; R='JOHTO_ROUTE_40_LOCAL_ID'
MAPS={G:('Route40BattleTowerGate','Gate',10,8),O:('BattleTowerOutside','Outside',20,28),L:('BattleTower1F','Lobby',16,10)}
WARPS={R:[(9,5,G,0)],G:[(4,7,R,0),(5,7,R,0),(4,0,O,0),(5,0,O,1)],O:[(8,21,G,2),(9,21,G,3),(8,9,L,0),(9,9,L,1)],L:[(7,9,O,2),(8,9,O,3)]}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def reference_cells(root,name):
    # These stored grids preserve collision semantics needed by Surf coverage;
    # original collision roles are independently replayed with --reference.
    n,k,w,h=next(v for v in list(MAPS.values())+[('BattleTowerElevator', 'Elevator', 4, 4), ('BattleTowerHallway', 'Hallway', 22, 4), ('BattleTowerBattleRoom', 'BattleRoom', 8, 8)] if v[0]==name)
    b=read_asset(Path(root)/ST/(n+'.crystal.blk')); a=read_asset(Path(root)/ST/(k+'.roles.bin'))
    return {(x,y):dict(x=x,y=y,block_id=b[y//2*(w//2)+x//2],role={0:'FLOOR',1:'WALL',3:'WARP_CARPET_DOWN'}[a[y*w+x]]) for y in range(h) for x in range(w)}
def audit(root=ROOT,reference=None):
    root=Path(root); read=lambda p:(root/p).read_text(); blob=lambda p:read_asset(root/p); manifest=json.loads(read(ST/'manifest.json'))
    for n,h in manifest['assets'].items():
        p=Path('maps/johto_pilot')/n if n.startswith('Route40.') else ST/n
        require(sha256(blob(p)).hexdigest()==h,'asset digest '+n)
    require(manifest['outside_static_slots']==96 and manifest['lobby_static_slots']==87,'capacity')
    from johto_battle_tower_facade_410d import audit as facade_audit
    facade_audit(root,reference)
    ids=active_ids(read('data/johto_stable_id_slots.asm')); routes=registered_routes(read('engine/johto_pilot_runtime.asm'))
    require(all(ids.get(i)==i for i in range(226,232)) and len(ids)==244,'stable activation')
    require(len(routes)==len(set(routes))==835,'warp registry count')
    pilot=read('engine/johto_pilot_runtime.asm'); vertical=read('data/johto_vertical_gate_runtime_314.asm'); syms=read('constants/johto_fixed_map_ids.asm')+read('constants/region_map_constants.asm')
    actual={}; grids={R:(20,36,blob('maps/johto_pilot/Route40.roles.bin'))}
    for i,(name,k,w,h) in MAPS.items():
        roles=blob(ST/(k+'.roles.bin')); require(len(roles)==w*h and set(roles)<={0,1,3},'role grid '+name); grids[i]=(w,h,roles)
        require(re.search(r'cp '+i+r'\s+jp z, \.newBark397A',read('engine/johto_land_collision_gateway_272.asm')),'land dispatch '+i)
        require(re.search(r'cp '+i+r'\s+ret z',pilot.split('JohtoPilotIsVerticalGatePairMap314::')[1].split('JohtoPilotGateArrivalStep::')[0]),'vertical dispatch '+i)
    rt=read(ST/'runtime.asm');require('INCBIN "maps/johto_pilot/Route29Route46Gate.runtime.blk"' in rt,'Gold remapped gate blocks');require('JohtoRoute40BattleTowerGateRuntimeObjects::\n    db $0d' in rt,'Gold remapped border')
    for k,name,border in [('Outside','BattleTowerOutside',5),('Lobby','BattleTower1F',0)]:
        gfx=blob(ST/(k+'.gfx.bin')); meta=blob(ST/(k+'.meta.bin')); b=blob(ST/(name+'.crystal.blk'));require(len(gfx)==1536 and len(meta)==1024 and all(max(meta[x*16:x*16+16])<96 for x in set(b)|{border}),'atlas '+k)
        require(sum(len(line.split(','))-1 for line in read(ST/(k+'.palette.asm')).splitlines())==96,'palette '+k)
    for i,ww in WARPS.items():
        source=read('data/johto_west_sea_runtime_299.asm') if i==R else rt; label='JohtoRoute40RuntimeObjects' if i==R else 'Johto'+MAPS[i][0]+'RuntimeObjects';actual[i]=warp_objects(source,label)
        require(actual[i][:len(ww)]==[(x,y,di) for x,y,t,di in ww] and len(actual[i])==len(ww)+(i==L),'object rows '+i)
        for index,(x,y,to,d) in enumerate(ww):
            require(f'MAP_REGION_JOHTO,{i},{index},MAP_REGION_JOHTO,{to}' in routes,'route missing')
            up=i==R or i==G and y==0 or i==O and y==9; direction='PLAYER_DIR_UP' if up else 'PLAYER_DIR_DOWN'; w,h,a=grids[i]; approach=(x,y+(1 if up else -1)); require(a[approach[1]*w+x]==0,'approach blocked')
            require(a[y*w+x]==(1 if up else 3),'door/carpet role')
            require(f'db {i}, {direction}, {approach[0]}, {approach[1]}' in vertical,'before threshold')
            require(f'db {i}, {direction}, {x}, {y}, {2 if up else 1}' in vertical,'after threshold')
            require(trace_arrival(pilot,vertical,syms,i,x,y)==int(up),'arrival '+i+str((x,y)))
    # Verify all two-way destination ordinals and reachable opposite thresholds.
    for i,ww in WARPS.items():
        for x,y,to,d in ww:
            require(d<len(WARPS[to]) and WARPS[to][d][2]==i,'reciprocal route')
    for i in [G,O,L]:
        w,h,a=grids[i]; approaches=[]
        for x,y,to,d in WARPS[i]:
            up=i==G and y==0 or i==O and y==9;approaches.append((x,y+(1 if up else -1)))
        seen={approaches[0]}; q=deque(seen)
        while q:
            x,y=q.popleft()
            for u,v in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if 0<=u<w and 0<=v<h and a[v*w+u]==0 and (u,v) not in seen: seen.add((u,v));q.append((u,v))
        require(set(approaches)<=seen,'disconnected approach '+i)
    require(grids[L][2][7]==1,'elevator must be solid')
    old=blob('maps/johto_pilot/Route40.gold.blk');new=blob('maps/johto_pilot/Route40.runtime.blk');require(new==read_asset(Path(reference)/'crystal/maps/Route40.blk') if reference else len(new)==180,'Route40 Crystal layout')
    require(grids[R][2].count(2)==430,'Crystal water count')
    if reference:
        ref=Path(reference)
        for i,(name,k,w,h) in MAPS.items():
            ts={'Gate':'gate','Outside':'battle_tower_outside','Lobby':'battle_tower_inside'}[k]; path='NorthSouthGate' if i==G else name
            b=read_asset(ref/'crystal/maps'/f'{path}.blk');require(b==blob(ST/(name+'.crystal.blk')),'original layout '+name)
            c=coll((ref/f'crystal/data/tilesets/{ts}_collision.asm').read_text()); expected=bytes(0 if (v:=role(b,w//2,x,y,c))=='FLOOR' else 3 if v=='WARP_CARPET_DOWN' else 1 for y in range(h) for x in range(w));require(expected==grids[i][2],'original collision '+name)
        c=coll((ref/'gold/data/tilesets/johto_collision.asm').read_text());require({(x,y) for y in range(36) for x in range(20) if role(blob('maps/johto_pilot/Route40.runtime.blk'),10,x,y,c)=='WATER'}=={(x,y) for y in range(36) for x in range(20) if grids[R][2][20*y+x]==2},'Crystal water coordinates')
    return dict(status='PASS_STATIC_ONLY',maps=len(ids),warps=len(routes),new_warps=11,reference_replayed=bool(reference),rom_built=False)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--project',type=Path,default=ROOT);p.add_argument('--reference',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));a=p.parse_args();print(json.dumps(audit(a.project,a.reference),indent=2))
