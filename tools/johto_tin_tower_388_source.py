#!/usr/bin/env python3
"""REF-388 original-source and runtime-inventory audit; no ROM/PPU execution."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import argparse
from collections import Counter, defaultdict, deque
import json
from pathlib import Path
import re
from johto_route27_380a_stage import extract_crystal_maps, contract_bytes, sha
from johto_silver_cave_385a_stage import ROLES as BASE_ROLES
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = Path('data/johto_tin_tower_stage/source_contract.json')
FROZEN_SHA = 'ff7b423e1d7ec0263bfc075a2e37b08369ecad174396021cad8ac6ab078bb3f6'
ROLES = BASE_ROLES + ('WARP_PANEL','WARP_CARPET_UP','WARP_CARPET_RIGHT','WARP_CARPET_LEFT')
MAPS = (
    ('ECRUTEAK_TIN_TOWER_ENTRANCE','EcruteakTinTowerEntrance',158,'tower',10,9,0),
    ('ECRUTEAK_TIN_TOWER_BACK_ENTRANCE','EcruteakTinTowerBackEntrance',159,'traditional_house',4,4,0),
    *((f'TIN_TOWER_{n}F',f'TinTower{n}F',167+n,'tower',10,9,0) for n in range(1,10)),
    ('TIN_TOWER_ROOF','TinTowerRoof',191,'tower',10,9,0),
)
CITY = ('ECRUTEAK_CITY','EcruteakCity',22,'johto',20,18,5)
DIRS = ((1,0,'RIGHT'),(-1,0,'LEFT'),(0,1,'DOWN'),(0,-1,'UP'))
HOPS = {'HOP_DOWN': {'DOWN'},'HOP_LEFT': {'LEFT'},'HOP_RIGHT': {'RIGHT'},
        'HOP_DOWN_LEFT': {'DOWN','LEFT'},'HOP_DOWN_RIGHT': {'DOWN','RIGHT'}}
WALK = {'FLOOR','LADDER','WARP_PANEL','WARP_CARPET_DOWN','WARP_CARPET_RIGHT'} | HOPS.keys()
OPPOSITE = {'LEFT':'RIGHT','RIGHT':'LEFT','UP':'DOWN','DOWN':'UP'}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def bfs(graph, roots):
    seen=set(roots); queue=deque(roots)
    while queue:
        for v in graph.get(queue.popleft(), ()):
            if v not in seen:
                seen.add(v); queue.append(v)
    return seen


def topology(maps, grids, city):
    all_maps={**maps, 'ECRUTEAK_CITY':city}
    graph=defaultdict(set); reverse=defaultdict(set); hops=[]; routes=[]
    terminal=('ECRUTEAK_CITY', -1, -1)
    starts=[]
    def dest(w):
        target=w['target']; ordinal=w['target_ordinal']
        require(target in all_maps and 1<=ordinal<=len(all_maps[target]['warps']), 'invalid target ordinal')
        target_warp=all_maps[target]['warps'][ordinal-1]
        return (target,target_warp['x'],target_warp['y']) if target!='ECRUTEAK_CITY' else terminal
    for i,w in enumerate(city['warps'],1):
        if w['target'] in maps:
            starts.append(dest(w)); routes.append(dict(source='ECRUTEAK_CITY',ordinal=i,**w))
    for key,m in maps.items():
        width,height=(v*2 for v in m['size']); grid=grids[key]
        at=lambda x,y:grid[y*width+x] if 0<=x<width and 0<=y<height else 'WALL'
        warps={(w['x'],w['y']):w for w in m['warps']}
        for i,w in enumerate(m['warps'],1):
            require(w['target'] in all_maps,'unresolved target '+key)
            dest(w) # Validate ordinal before indexing.
            target=all_maps[w['target']]['warps'][w['target_ordinal']-1]
            require(target['target']==key,'nonreciprocal warp '+key)
            require(w['role'] in {'LADDER','WARP_PANEL','WARP_CARPET_DOWN','WARP_CARPET_RIGHT'},'unexpected warp role '+key)
            routes.append(dict(source=key,ordinal=i,**w))
        for y in range(height):
            for x in range(width):
                src=at(x,y)
                if src not in WALK: continue
                node=(key,x,y); graph[node]
                for dx,dy,d in DIRS:
                    tx,ty=x+dx,y+dy; dst=at(tx,ty)
                    if d in HOPS.get(src,()) and dst=='WALL':
                        tx,ty=x+2*dx,y+2*dy; dst=at(tx,ty)
                        if dst in WALK:
                            hops.append((key,x,y,d,tx,ty))
                        else: continue
                    elif dst not in WALK:
                        if (x,y) in warps and src=='WARP_CARPET_'+d:
                            graph[node].add(dest(warps[x,y]))
                        continue
                    elif OPPOSITE[d] in HOPS.get(dst,()): continue
                    if dst in ('LADDER','WARP_PANEL'):
                        require((tx,ty) in warps, 'unregistered step warp '+key)
                        graph[node].add(dest(warps[tx,ty]))
                    else:
                        graph[node].add((key,tx,ty))
    for a,bs in graph.items():
        for b in bs: reverse[b].add(a)
    reached=bfs(graph,starts); returnable=bfs(reverse,[terminal]); per_map={}
    for key in maps:
        nodes={v for v in graph if v[0]==key}; live=nodes & reached
        per_map[key]=dict(potential_cells=len(nodes),reachable_cells=len(live),
                          reachable_without_return=sorted([list(v[1:]) for v in live-returnable]))
    return dict(routes=routes, city_entries=starts, hop_edges=hops,
                reachability=per_map, reachable_cells=len(reached-{terminal}),
                reachable_without_return=sorted(reached-returnable),
                note='Source-only directional graph, no NPC/story, city entries supplied as seeds and city return as terminal; no actual runtime or device validation.')


def snapshot(reference):
    reference=Path(reference)
    gold,gg,ga,gf,_=extract_crystal_maps(reference/'gold',MAPS,ROLES,edition='gold')
    crystal_specs=tuple(m for m in MAPS if m[2]!=159)
    require('ECRUTEAK_TIN_TOWER_BACK_ENTRANCE' not in (reference/'crystal/constants/map_constants.asm').read_text(),'Crystal back entrance unexpectedly present')
    crystal,cg,ca,cf,_=extract_crystal_maps(reference/'crystal',crystal_specs,ROLES,edition='crystal')
    city,_,_,_,_=extract_crystal_maps(reference/'gold',(CITY,),ROLES,edition='gold')
    city=city[CITY[0]]
    crystal_city=(reference/'crystal/maps/EcruteakCity.asm').read_text()
    require('WISE_TRIOS_ROOM' in crystal_city,'Crystal distinct rear route missing')
    require(len(gold)==12 and len(crystal)==11,'edition map counts')
    differences={}
    for key,c in crystal.items():
        g=gold[key]; name=g['name']; b=gf[f'{name}.gold.blk']; cb=cf[f'{name}.crystal.blk']
        differences[key]=dict(block_cells=sum(a!=b for a,b in zip(b,cb)),role_cells=sum(a!=b for a,b in zip(gg[key],cg[key])),warps_equal=g['warps']==c['warps'])
    counts=Counter(r for grid in gg.values() for r in grid)
    geo=topology(gold,gg,city)
    require(len(geo['routes'])==48,'Gold route count')
    require(counts['WARP_PANEL']==16,'Gold panel count')
    require(sum(counts.values())==4024,'Gold cell count')
    require(not geo['reachable_without_return'],'source graph has reachable no-return cells')
    require(all(v['reachable_cells']>0 for v in geo['reachability'].values()),'source graph has an unreachable map')
    return dict(status='INACTIVE_SOURCE_PREFLIGHT', role_encoding=ROLES, gold_maps=gold, crystal_maps=crystal,
                edition_differences=differences,gold_only=['ECRUTEAK_TIN_TOWER_BACK_ENTRANCE'],
                crystal_rear_route='WISE_TRIOS_ROOM', gold_city_warps=city['warps'],
                gold_atlases=ga,crystal_atlases=ca, assets={k:sha(v) for k,v in sorted({**gf,**cf}.items())},
                source_totals=dict(counts), geometry=geo)


def audit(root=ROOT, reference=None, overrides=None):
    from johto_warp_field_entry_gate import trace_arrival
    from johto_sprout_tower_387a import STAGE as SPROUT
    from johto_route27_380a_stage import strict_2bpp
    from PIL import Image
    root=Path(root); overrides=overrides or {}
    def text(p): return overrides[str(p)] if str(p) in overrides else (root/p).read_text()
    raw=read_asset(root/CONTRACT)
    require(sha(raw)==FROZEN_SHA,'source contract mismatch')
    if reference:
        require(raw==contract_bytes(snapshot(reference)),'source contract mismatch')
    c=json.loads(raw); stage=CONTRACT.parent
    ids=active_ids(text('data/johto_stable_id_slots.asm'))
    require(len(ids)==244 and all(ids.get(s[2])==112+i for i,s in enumerate(MAPS)),'active slot mismatch')
    for name,digest in c['assets'].items():
        require(sha(read_asset(root/stage/name))==digest,'resource drift '+name)
    for suffix in ('gold_96tiles.png','gold_metatiles.bin','gold_palette_map.asm','gold_collision.asm'):
        require(read_asset(root/stage/('tower.'+suffix))==read_asset(root/SPROUT/('tower.'+suffix)),'shared tower atlas mismatch '+suffix)
    runtime=text(stage/'runtime.asm'); pilot=text('engine/johto_pilot_runtime.asm'); ledges=text('engine/overworld/ledges.asm')
    route=registered_routes(pilot); sym=lambda x:'JOHTO_'+x+'_LOCAL_ID'; city={3:6,4:7,5:8,12:9}
    expected=[f'MAP_REGION_JOHTO,{sym(r["source"])},{city[r["ordinal"]] if r["source"]=="ECRUTEAK_CITY" else r["ordinal"]-1},MAP_REGION_JOHTO,{sym(r["target"])}' for r in c['geometry']['routes']]
    require(len(route)==len(set(route))==835 and set(r for r in route if 'TIN_TOWER' in r)==set(expected),'native warp route inventory')
    fixed=text('constants/johto_fixed_map_ids.asm')+'\n'+text('constants/region_map_constants.asm'); vert=text('data/johto_vertical_gate_runtime_314.asm')
    for key,name,ident,atlas,w,h,_ in MAPS:
        m=c['gold_maps'][key]; roles=read_asset(root/stage/f'{name}.gold_roles.bin'); blocks=read_asset(root/stage/f'{name}.gold.blk')
        require(len(roles)==4*w*h and len(blocks)==w*h,'map geometry size '+name)
        coll=[tuple(ROLES.index(v.strip()) if v.strip() in ROLES else 255 for v in row.split(',')) for row in re.findall(r'^\s*tilecoll\s+([^;\n]+)',text(stage/f'{atlas}.gold_collision.asm'),re.M)]
        require(bytes(coll[blocks[(y//2)*w+x//2]][(y%2)*2+x%2] for y in range(h*2) for x in range(w*2))==roles,'native roles '+name)
        body=runtime.split(f'Johto{name}RuntimeObjects::',1)[1].split(f'Johto{name}RuntimeRoles::',1)[0]
        rows=[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',body)]
        want=[(r['y'],r['x'],city[r['target_ordinal']] if r['target']=='ECRUTEAK_CITY' else r['target_ordinal']-1) for r in m['warps']]
        require(rows==want,'native warp coordinates/ordinal '+name)
        require(f'INCBIN "{stage}/{name}.gold.blk"' in runtime and f'INCBIN "{stage}/{name}.gold_roles.bin"' in runtime,'runtime geometry binding '+name)
        for r in m['warps']:
            require(roles[r['y']*2*w+r['x']]==ROLES.index(r['role']),'native warp role '+name)
            require(trace_arrival(pilot,vert,fixed,sym(key),r['x'],r['y'])==0,'tower arrival must remain stationary '+name)
    for r in c['geometry']['routes'][:4]:
        require(trace_arrival(pilot,vert,fixed,sym('ECRUTEAK_CITY'),r['x'],r['y'])==int(r['role']=='DOOR'),'city arrival direction')
    for floor in range(3,10):
        body=ledges.split(f'JohtoTinHops{floor-3}388A:',1)[1].split('db $ff',1)[0]
        rows=[(int(x),int(y),d) for x,y,d in re.findall(r'db (\d+), (\d+), PLAYER_DIR_(\w+)',body)]
        want=[tuple(r[1:4]) for r in c['geometry']['hop_edges'] if r[0]==f'TIN_TOWER_{floor}F']
        require(rows==want,'native hop edge inventory '+str(floor))
    # New table selection must not swallow the older Silver family dispatch.
    for prefix,old in [('Takeoff','silverRoom1385C'),('Landing','silverRoom1Guard385C')]:
        require(f'.notTin{prefix}388A\n    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID\n    jp z, .{old}' in ledges,'Silver hop dispatch preservation '+prefix)
    clear=text('engine/overworld/clear_variables.asm')
    require('cp JOHTO_TRADITIONAL_HOUSE\n    jr z, .arm380D' in clear and re.search(r'cp JOHTO_ECRUTEAK_CITY_LOCAL_ID\n    (?:jr|jp) z, \.arm380D', clear),'native carpet rearm')
    main=text('main.asm');require('SECTION "Fly Town Map Helpers", ROMX, BANK[$5F]' in main,'Town Map relocation')
    require('SECTION "Johto native Tin Tower 388A", ROMX, BANK[$5E]' in main,'tower bank placement')
    require('cp JOHTO_TIN_TOWER_ROOF_LOCAL_ID\n    jp z, .allowed' in text('home/rom0_relief_349.asm'),'roof bicycle policy')
    return c


if __name__=='__main__':
    import os
    p=argparse.ArgumentParser(); p.add_argument('--reference-root',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT')); p.add_argument('--root',type=Path,default=ROOT); a=p.parse_args()
    c=audit(a.root,a.reference_root)
    print('PASS Tin Tower source/runtime inventory: Gold 12 / Crystal 11; 48 directions; 16 panels; 120 hops; 4024 role cells.')
