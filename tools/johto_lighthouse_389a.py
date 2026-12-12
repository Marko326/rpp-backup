#!/usr/bin/env python3
"""Gold Lighthouse source, runtime object and reachability audit (not emulation)."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import os, json, re
from pathlib import Path
from collections import Counter, defaultdict, deque
from io import BytesIO
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps, strict_2bpp, contract_bytes, sha
from johto_silver_cave_385a_stage import ROLES as BASE
from johto_warp_field_entry_gate import active_ids, registered_routes, trace_arrival
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_lighthouse_stage')
ROLES=BASE+('STAIRCASE','PIT','9C')
MAPS=tuple((f'OLIVINE_LIGHTHOUSE_{n}F',f'OlivineLighthouse{n}F',45+n,'lighthouse',10,9,0) for n in range(1,7))
CITY='OLIVINE_CITY'
def sym(key): return 'JOHTO_'+key+'_LOCAL_ID'
def require(ok,msg):
    if not ok: raise ValueError(msg)
def routes(maps):
    return [dict(source=CITY,ordinal=1,target=MAPS[0][0])]+[dict(source=k,ordinal=i,target=w['target']) for k,m in maps.items() for i,w in enumerate(m['warps']) if w['role']!='FLOOR']
def bfs(graph,roots):
    seen=set(roots); q=deque(roots)
    while q:
        for v in graph.get(q.popleft(),()):
            if v not in seen: seen.add(v); q.append(v)
    return seen
def topology(maps,grids):
    graph=defaultdict(set); terminal=(CITY,29,28)
    for key,m in maps.items():
        warps={(w['x'],w['y']):w for w in m['warps']}
        for w in m['warps']:
            if w['target']==CITY:
                require(w['target_ordinal']==9 and w['role']=='WARP_CARPET_DOWN','city return')
                continue
            other=maps[w['target']]['warps'][w['target_ordinal']-1]
            require(other['target']==key and other['target_ordinal']==m['warps'].index(w)+1,'ordinal reciprocity')
            require(other['role']=={'PIT':'FLOOR','FLOOR':'PIT','LADDER':'LADDER'}[w['role']],'arrival role')
        for y in range(18):
            for x in range(20):
                role=grids[key][y*20+x]
                if role not in ('FLOOR','LADDER','PIT','WARP_CARPET_DOWN'): continue
                for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
                    nx,ny=x+dx,y+dy
                    if role=='WARP_CARPET_DOWN' and dy==1 and ny==18:
                        graph[(key,x,y)].add(terminal); continue
                    if not(0<=nx<20 and 0<=ny<18): continue
                    next_role=grids[key][ny*20+nx]
                    if next_role in ('PIT','LADDER'):
                        w=warps[(nx,ny)]; d=maps[w['target']]['warps'][w['target_ordinal']-1]
                        graph[(key,x,y)].add((w['target'],d['x'],d['y']))
                    elif next_role in ('FLOOR','WARP_CARPET_DOWN'):
                        graph[(key,x,y)].add((key,nx,ny))
    rev=defaultdict(set)
    for a,bs in graph.items():
        for b in bs: rev[b].add(a)
    seen=bfs(graph,[(MAPS[0][0],10,17)]); back=bfs(rev,[terminal]);
    require(any(k==MAPS[-1][0] for k,x,y in seen),'6F unreachable')
    require(seen<=back,'reachable no return '+str(sorted(seen-back)[:10]))
    return Counter(k for k,x,y in seen)
def audit(root=ROOT,reference=None):
    root=Path(root); stage=root/STAGE; raw=read_asset(stage/'source_contract.json'); c=json.loads(raw)
    maps=c['maps']; require(c['roles']==list(ROLES),'role encoding')
    if reference:
        ref=Path(reference)/'gold'; m,g,a,b,_=extract_crystal_maps(ref,MAPS,ROLES,edition='gold')
        b['lighthouse.gold_96tiles.bin']=strict_2bpp(Image.open(BytesIO(b['lighthouse.gold_96tiles.png'])),96)
        require(raw==contract_bytes(dict(maps=m,roles=ROLES,assets={n:sha(v) for n,v in b.items()})),'independent Gold source mismatch')
        city=(ref/'maps/OlivineCity.asm').read_text()
        city_warps=re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',city,re.M)
        require(city_warps[8]==('29','27',MAPS[0][0],'1'),'Gold city entry')
    for n,d in c['assets'].items(): require(sha(read_asset(stage/n))==d,'asset drift '+n)
    require(read_asset(stage/'lighthouse.gold_96tiles.bin')==strict_2bpp(Image.open(stage/'lighthouse.gold_96tiles.png'),96),'runtime 2bpp')
    runtime=(stage/'runtime.asm').read_text(); pilot=(root/'engine/johto_pilot_runtime.asm').read_text()
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text()); require(len(ids)==244 and all(ids.get(i)==124+n for n,(_,_,i,*_) in enumerate(MAPS)),'slots')
    rr=registered_routes(pilot); expected={f'MAP_REGION_JOHTO,{sym(r["source"])},{r["ordinal"]},MAP_REGION_JOHTO,{sym(r["target"])}' for r in routes(maps)}
    require(len(rr)==len(set(rr))==835 and {r for r in rr if 'OLIVINE_LIGHTHOUSE' in r}==expected,'routes')
    coll=[tuple(v.strip() for v in r.split(',')) for r in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(stage/'lighthouse.gold_collision.asm').read_text(),re.M)]
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text(); vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text(); grids={}
    for k,n,i,*_ in MAPS:
        blocks=read_asset(stage/(n+'.gold.blk')); rb=read_asset(stage/(n+'.gold_roles.bin')); require(len(blocks)==90 and len(rb)==360,'dimensions '+n)
        grids[k]=[ROLES[v] for v in rb]; require(grids[k]==[coll[blocks[y//2*10+x//2]][y%2*2+x%2] for y in range(18) for x in range(20)],'collision '+n)
        body=runtime.split(f'Johto{n}RuntimeObjects::',1)[1].split(f'Johto{n}RuntimeRoles::',1)[0]
        rows=[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',body)]
        require(rows==[(w['y'],w['x'],1 if w['target']==CITY else w['target_ordinal']-1) for w in maps[k]['warps']],'warp object '+n)
        for w in maps[k]['warps']:
            require(grids[k][w['y']*20+w['x']]==w['role'],'warp role '+n)
            require(trace_arrival(pilot,vert,fixed,sym(k),w['x'],w['y'])==0,'stationary arrival '+n)
    require(trace_arrival(pilot,vert,fixed,sym(CITY),29,27)==1,'city exit step')
    counts=Counter(w['role'] for m in maps.values() for w in m['warps']); require(counts=={'PIT':12,'FLOOR':12,'LADDER':14,'WARP_CARPET_DOWN':2},'warp role count')
    reach=topology(maps,grids)
    return reach
if __name__=='__main__':
    reach=audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')); print('PASS Lighthouse 6 maps / 29 directional routes / 12 source-only pits / 2160 role cells; reachable',dict(reach))
