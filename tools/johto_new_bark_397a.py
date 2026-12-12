#!/usr/bin/env python3
"""Gold New Bark interior resource, live grid and reciprocal arrival audit."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import io,json,os,re
from pathlib import Path
from collections import deque
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps,strict_2bpp,sha
from johto_gold_door_audit import GoldCollisionIndex
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_gyms_396a import require,objects,sym
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_new_bark_stage')
MAPS=(('ELMS_LAB','ElmsLab',117,'lab',5,6,0),('PLAYERS_HOUSE_1F','PlayersHouse1F',118,'players_house',5,4,0),('PLAYERS_HOUSE_2F','PlayersHouse2F',119,'players_room',4,3,0),('PLAYERS_NEIGHBORS_HOUSE','PlayersNeighborsHouse',120,'house',4,4,0),('ELMS_HOUSE','ElmsHouse',121,'players_house',4,4,0))
ROLES=('FLOOR','WALL','STAIRCASE','WARP_CARPET_DOWN','BOOKSHELF','PC','RADIO','TOWN_MAP','TV','WINDOW')
def grid(root,rt,k,n,i,w,h):
    s=rt.split('JohtoNewBarkGrid397A:',1)[1].split('JohtoNewBarkTarget397A:',1)[0]
    require(re.search(r'cp '+sym(k)+r'\s*\n\s*j[pr] z, \.map'+str(i)+r'\b',s),'actual branch '+k)
    m=re.search(r'^\.map'+str(i)+r'\s*\n\s*ld hl, (\w+)\s*\n\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret',s,re.M)
    require(m and m[1]=='Johto'+n+'RuntimeRoles','live pointer '+k)
    d,e=divmod(int(m[2],16),256)
    require((d,e)==(2*w,2*h),'live DE width/height '+k)
    require(re.search(r'Johto'+n+r'RuntimeHeader::\s*\n\s*db \w+\s*\n\s*db '+str(h)+', '+str(w)+r'\b',rt),'header H,W '+k)
    require(m[1]+':: INCBIN "'+str(STAGE/(n+'.gold_roles.bin'))+'"' in rt,'live INCBIN '+k)
    raw=read_asset(root/STAGE/(n+'.gold_roles.bin'));require(len(raw)==d*e,'grid byte count '+k)
    return d,e,tuple(ROLES[v] for v in raw)
def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());rt=(st/'runtime.asm').read_text();m=c['maps'];require(c['roles']==list(ROLES),'role encoding')
    for n,d in c['source_hashes'].items():require(sha(read_asset(st/n))==d,'asset '+n)
    for t,v in c['atlases'].items():require(sha(read_asset(st/(t+'.gold_96tiles.bin')))==v['encoded_2bpp_sha256'],'atlas '+t)
    for kind in ('96tiles.bin','metatiles.bin','palette_map.asm','collision.asm'):
        n='house.gold_'+kind;require(read_asset(st/n)==read_asset(root/'data/johto_silver_cave_stage'/n),'shared house '+kind)
    if reference:
        gold=Path(reference);orig,_,_,assets,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(orig))==m,'independent Gold map contracts')
        for n,v in assets.items():require(read_asset(st/n)==v,'independent Gold asset '+n)
        ix=GoldCollisionIndex(gold)
        town=[dict(x=int(x),y=int(y),target=t,target_ordinal=int(o),role=ix.role_at('NewBarkTown',int(x),int(y))) for x,y,t,o in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',(gold/'maps/NewBarkTown.asm').read_text(),re.M)]
        require(town==c['town_warps'],'independent Gold town doors')
        require(all(ix.role_at('NewBarkTown',v['x'],v['y']+1)=='FLOOR' for v in town),'town step landing')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==174+j for j,(_,_,i,*_) in enumerate(MAPS)),'active slots')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text()
    routes=set(registered_routes(pilot));expected=set();grids={};ends={};nsteps=0
    def route(k,j,t):expected.add(','.join(('MAP_REGION_JOHTO',sym(k),str(j),'MAP_REGION_JOHTO',sym(t))))
    town=(root/'data/johto_pilot_map_headers.asm').read_text().split('JohtoPilotNewBarkRuntimeObjects::',1)[1];require('db $08, $11, $00, INSIDE_FERRY' in town and c['legacy_ferry_ordinal']==0,'legacy ferry preserved')
    actual=[tuple(map(int,z)) for z in re.findall(r'^\s*db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',town.split('db $04 ; signs')[0],re.M)]
    require(actual==[(v['y'],v['x'],v['target_ordinal']-1) for v in c['town_warps']],'actual town door table')
    for j,v in enumerate(c['town_warps'],1):
        route('NEW_BARK',j,v['target']);require(trace_arrival(pilot,vertical,fixed,sym('NEW_BARK'),v['x'],v['y'])==1,'door arrival');nsteps+=1
    for k,n,i,t,w,h,_ in MAPS:
        d,e,g=grid(root,rt,k,n,i,w,h);grids[k]=(d,e,g)
        coll=[tuple(x.strip() for x in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(st/(t+'.gold_collision.asm')).read_text(),re.M)]
        blk=read_asset(st/(n+'.gold.blk'));require(tuple(coll[blk[y//2*w+x//2]][2*(y%2)+x%2] for y in range(e) for x in range(d))==g,'live decoded grid '+k)
        want=[];cells=[]
        for j,v in enumerate(m[k]['warps']):
            x,y=v['x'],v['y'];r=g[y*d+x];require(r==v['role'],'warp role '+k);tgt='NEW_BARK' if v['target']=='NEW_BARK_TOWN' else v['target'];ordinal=v['target_ordinal']-(tgt!='NEW_BARK');want.append((y,x,ordinal));route(k,j,tgt)
            step=trace_arrival(pilot,vertical,fixed,sym(k),x,y);require(step==int(r=='STAIRCASE'),'arrival '+k);require(y>0 if r=='WARP_CARPET_DOWN' else y+1<e,'arrival bounds');q=(x,y-1 if r=='WARP_CARPET_DOWN' else y+1);require(g[q[1]*d+q[0]]=='FLOOR','arrival adjacent floor '+k);cells.append(q);nsteps+=1
        require(objects(rt,'Johto'+n+'RuntimeObjects')==want,'live object table '+k)
        # All arrival-adjacent cells mutually reachable through native floor.
        seen={cells[0]};queue=deque(seen)
        while queue:
            x,y=queue.popleft()
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=x+dx,y+dy
                if 0<=a<d and 0<=b<e and g[b*d+a]=='FLOOR' and (a,b) not in seen:seen.add((a,b));queue.append((a,b))
        require(set(cells)<=seen,'interior reachable '+k)
    require(len(expected)==14 and expected<=routes,'registered routes')
    for i,k in enumerate(('ELMS_LAB','PLAYERS_HOUSE_1F','PLAYERS_HOUSE_2F','PLAYERS_NEIGHBORS_HOUSE','ELMS_HOUSE')):
        for file,token in [('data/johto_header_descriptors.asm','Johto'+m[k]['name']+'RuntimeHeader'),('data/johto_pilot_runtime_assets.asm','Johto'+m[k]['name']+'RuntimeDescriptor')]:require(token in (root/file).read_text(),'runtime binding '+k)
    return dict(maps=5,roles=sum(d*e for d,e,g in grids.values()),routes=len(expected),arrival_checks=nsteps,source_checked=bool(reference))
if __name__=='__main__':print('PASS New Bark:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
