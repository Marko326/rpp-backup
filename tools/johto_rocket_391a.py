#!/usr/bin/env python3
"""Gold Rocket geometry and callback-open source audit, not ROM emulation."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import os,re,json
from pathlib import Path
from collections import defaultdict,deque
from PIL import Image
from johto_lighthouse_389a import ROLES as BASE,sym,require
from johto_route27_380a_stage import extract_crystal_maps,strict_2bpp,sha
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_gold_door_audit import GoldCollisionIndex
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_rocket_stage')
ROLES=BASE+('MART_SHELF','INCENSE_BURNER','WARP_PANEL')
MAPS=(('MAHOGANY_MART_1F','MahoganyMart1F',87,'traditional_house',4,4,0),)+tuple((f'TEAM_ROCKET_BASE_B{i}F',f'TeamRocketBaseB{i}F',87+i,'underground' if i==1 else 'facility',15,9,0) for i in range(1,4))
CHANGES={87:(6,2,0x1e),89:(14,12,7),90:(10,8,7)}
CITY='MAHOGANY_TOWN'; MART=MAPS[0][0]; OUT=(CITY,11,8)
PASS={'FLOOR','LADDER','WARP_PANEL','WARP_CARPET_DOWN'}
def bfs(graph,roots):
    seen=set(roots);q=deque(roots)
    while q:
        for v in graph.get(q.popleft(),()):
            if v not in seen:seen.add(v);q.append(v)
    return seen

def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());maps=c['maps'];runtime=(st/'runtime.asm').read_text();pilot=(root/'engine/johto_pilot_runtime.asm').read_text()
    if reference:
        gold=Path(reference)/'gold'; m,g,a,b,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(m))==maps,'Gold map contract')
        for n,v in b.items():require(read_asset(st/n)==v,'Gold asset '+n)
        for k,n,i,t,w,h,_ in MAPS:
            if i in CHANGES:
                x,y,v=CHANGES[i];require(re.search(rf'changeblock\s+{x},\s*{y},\s*\${v:02x}',(gold/'maps'/f'{n}.asm').read_text()),'original callback '+n)
        idx=GoldCollisionIndex(gold);require(idx.role_at('MahoganyTown',11,7)=='DOOR' and idx.role_at('MahoganyTown',11,8)=='FLOOR','Gold city doorway')
        require(re.search(r'warp_event\s+11,\s*7,\s*MAHOGANY_MART_1F,\s*1',(gold/'maps/MahoganyTown.asm').read_text()),'Gold city ordinal')
    require(c['roles']==list(ROLES),'role encoding');require(c['changes']=={str(k):list(v) for k,v in CHANGES.items()},'callback contract')
    for n,d in c['assets'].items():require(sha(read_asset(st/n))==d,'asset drift '+n)
    for t in ('traditional_house','facility','underground'):
        require(read_asset(st/(t+'.gold_96tiles.bin'))==strict_2bpp(Image.open(st/(t+'.gold_96tiles.png')),96),'2bpp '+t)
    for t,d in [('traditional_house','data/johto_tin_tower_stage'),('facility','data/johto_alph_stage')]:
        for suffix in ('.gold_96tiles.bin','.gold_metatiles.bin','.gold_palette_map.asm','.gold_collision.asm'):
            require(read_asset(st/(t+suffix))==read_asset(root/d/(t+suffix)),'shared atlas '+t+suffix)
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==i+49 for k,n,i,*_ in MAPS),'active slots')
    expected={f'MAP_REGION_JOHTO,{sym(CITY)},2,MAP_REGION_JOHTO,{sym(MART)}'};grids={};dims={};active={};all_cells=set()
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    require(trace_arrival(pilot,vert,fixed,sym(CITY),11,7)==1,'city emergence');require(trace_arrival(pilot,vert,fixed,sym(CITY),15,13)==0,'preserve old center arrival')
    obj=lambda s:[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',s)]
    cityobj=(root/'data/johto_east_runtime_300.asm').read_text().split('JohtoMahoganyRuntimeObjects::',1)[1].split('JohtoRoute42EcruteakGateTextPointers:',1)[0]
    require(obj(cityobj)[:3]==[(1,9,0),(13,15,0),(7,11,0)],'old city ordinals and new entrance')
    for k,n,i,t,w,h,_ in MAPS:
        raw=read_asset(st/(n+'.gold.blk'));blocks=bytearray(raw)
        if i in CHANGES:
            x,y,v=CHANGES[i];blocks[y//2*w+x//2]=v;require(read_asset(st/(n+'.runtime.blk'))==blocks,'callback-open layout '+n)
        coll=[tuple(p.strip() for p in r.split(',')) for r in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(st/(t+'.gold_collision.asm')).read_text(),re.M)]
        grid=[coll[blocks[y//2*w+x//2]][y%2*2+x%2] for y in range(h*2) for x in range(w*2)];require(bytes(ROLES.index(v) for v in grid)==read_asset(st/(n+'.runtime_roles.bin')),'runtime role grid '+n)
        grids[k]=grid;dims[k]=(w*2,h*2);all_cells.update((k,x,y) for y in range(h*2) for x in range(w*2) if grid[y*w*2+x] in PASS)
        warps=maps[k]['warps'];body=runtime.split('Johto'+n+'RuntimeObjects::',1)[1].split('Johto'+n+'RuntimeRoles::',1)[0];require(obj(body)==[(v['y'],v['x'],2 if v['target']==CITY else v['target_ordinal']-1) for v in warps],'object ordinals '+n)
        coords=[]
        for j,v in enumerate(warps):
            x,y=v['x'],v['y'];role=grid[y*w*2+x];require(trace_arrival(pilot,vert,fixed,sym(k),x,y)==0,'stationary '+n)
            if i==88 and j==3:
                require((x,y,role)==(25,2,'FLOOR'),'one-way destination');continue
            require(role in ('LADDER','WARP_PANEL','WARP_CARPET_DOWN'),'source role '+n)
            expected.add(f'MAP_REGION_JOHTO,{sym(k)},{j},MAP_REGION_JOHTO,{sym(v["target"])}')
            tar=v['target'];dest=OUT if tar==CITY else (tar,maps[tar]['warps'][v['target_ordinal']-1]['x'],maps[tar]['warps'][v['target_ordinal']-1]['y']);active[(k,x,y)]=(role,dest)
            if role!='WARP_CARPET_DOWN':coords.append((x,y))
        mode=runtime.split(f'\n.mode{i}\n',1)[1].split('\n    ret\n',1)[0];require([(int(x),int(y)) for x,y in re.findall(r'ld a, \[wXCoord\]\s+cp (\d+)\s+jr nz, [^\n]+\s+ld a, \[wYCoord\]\s+cp (\d+)\s+jp z, \.warp',mode)]==coords,'mode exact '+n)
    rr=registered_routes(pilot);interior={sym(k) for k,*_ in MAPS};require(len(rr)==len(set(rr))==835 and {r for r in rr if interior.intersection(r.split(','))}==expected and len(expected)==16,'route set')
    require(active[('TEAM_ROCKET_BASE_B1F',5,15)]==('WARP_PANEL',('TEAM_ROCKET_BASE_B1F',25,2)) and ('TEAM_ROCKET_BASE_B1F',25,2) not in active,'panel direction')
    graph=defaultdict(set);graph[OUT].add((MART,3,7))
    for cell in all_cells:
        k,x,y=cell
        if active.get(cell,('',None))[0]=='WARP_CARPET_DOWN':graph[cell].add(OUT)
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nxt=(k,x+dx,y+dy)
            if nxt not in all_cells:continue
            role,dst=active.get(nxt,('',None));graph[cell].add(dst if role in ('LADDER','WARP_PANEL') else nxt)
    seen=bfs(graph,[OUT]);reverse=defaultdict(set)
    for a,vs in graph.items():
        for b in vs:reverse[b].add(a)
    require(seen<=bfs(reverse,[OUT]),'no model-reachable trap');require(all(any(v[0]==k for v in seen) for k,*_ in MAPS),'all four maps reachable')
    return dict(reachable=len(seen)-1,not_reached=len(all_cells-seen),routes=len(expected),maps=len(MAPS))
if __name__=='__main__': print('PASS Rocket Gold map and one-way panel:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
