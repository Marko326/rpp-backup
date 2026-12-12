#!/usr/bin/env python3
"""Original Gold Violet interiors and live runtime grid audit."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import io,json,os,re
from pathlib import Path
from collections import deque
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps,strict_2bpp,sha
from johto_new_bark_397a import ROLES as OLD
from johto_gold_door_audit import GoldCollisionIndex
from johto_gyms_396a import require,objects,sym
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_violet_stage')
MAPS=(('VIOLET_MART','VioletMart',129,'mart',6,4,0),('EARLS_POKEMON_ACADEMY','EarlsPokemonAcademy',131,'lab',4,8,0),('VIOLET_NICKNAME_SPEECH_HOUSE','VioletNicknameSpeechHouse',132,'traditional_house',4,4,0),('VIOLET_KYLES_HOUSE','VioletKylesHouse',134,'traditional_house',4,4,0))
ROLES=OLD+('COUNTER','MART_SHELF','LADDER','INCENSE_BURNER')
DOORS=(('VIOLET_CITY',9,17,5,1),('VIOLET_CITY',30,17,6,0),('VIOLET_CITY',3,15,7,0),('VIOLET_CITY',21,29,8,0))
SHARED={'mart':('johto_dept_store_stage','JOHTO_DEPT_STORE'),'lab':('johto_new_bark_stage','JOHTO_NEW_BARK_LAB'),'traditional_house':('johto_tin_tower_stage','JOHTO_TRADITIONAL_HOUSE')}
def grid(root,rt,dispatch,k,n,i,t,w,h):
    require(re.search(r'cp '+sym(k)+r'\s*\n\s*jp z, \.map'+str(i)+r'\b',dispatch),'live branch '+k)
    m=re.search(r'^\.map'+str(i)+r'\s*\n\s*ld hl, (\w+)\s*\n\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret',dispatch,re.M)
    require(m and m[1]=='Johto'+n+'RuntimeRoles','live pointer '+k)
    d,e=divmod(int(m[2],16),256);require((d,e)==(2*w,2*h),'live DE width/height '+k)
    require(re.search(r'Johto'+n+r'RuntimeHeader::\s*\n\s*db '+SHARED[t][1]+r'\s*\n\s*db '+str(h)+', '+str(w)+r'\b',rt),'header H,W '+k)
    require(m[1]+':: INCBIN "'+str(STAGE/(n+'.gold_roles.bin'))+'"' in rt,'live INCBIN '+k)
    raw=read_asset(root/STAGE/(n+'.gold_roles.bin'));require(len(raw)==d*e and all(v<len(ROLES) for v in raw),'grid byte count '+k)
    return d,e,tuple(ROLES[v] for v in raw)
def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;contract=json.loads((st/'source_contract.json').read_text());rt=(st/'runtime.asm').read_text();maps=contract['maps'];require(contract['roles']==list(ROLES),'role encoding');require(contract['doors']==[list(d) for d in DOORS],'door contract')
    dispatch=(root/'data/johto_new_bark_stage/runtime.asm').read_text().split('JohtoNewBarkGrid397A:',1)[1].split('JohtoNewBarkTarget397A:',1)[0]
    for n,v in contract['source_hashes'].items():require(sha(read_asset(st/n))==v,'asset '+n)
    for t,(folder,_) in SHARED.items():require(sha(strict_2bpp(Image.open(root/'data'/folder/(t+'.gold_96tiles.png')),96))==contract['atlases'][t]['encoded_2bpp_sha256'],'shared atlas '+t)
    if reference:
        gold=Path(reference);orig,_,atlases,assets,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(orig))==maps,'independent Gold maps');require(atlases==contract['atlases'],'independent atlas digest')
        for n,v in assets.items():
            if n.endswith(('.blk','_roles.bin')):require(read_asset(st/n)==v,'independent map asset '+n)
            elif n.endswith(('metatiles.bin','palette_map.asm','collision.asm')):require(read_asset(root/'data'/SHARED[n.split('.')[0]][0]/n)==v,'independent reused atlas '+n)
        ix=GoldCollisionIndex(gold)
        for host,x,y,*_ in DOORS:
            name='VioletCity';require(ix.role_at(name,x,y)=='DOOR' and ix.role_at(name,x,y+1)=='FLOOR','Gold door and landing')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==184+j for j,(_,_,i,*_) in enumerate(MAPS)),'active roster')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();routes=registered_routes(pilot);require(len(routes)==len(set(routes))==835,'global route inventory');expected=set();steps=0;cells=0
    outdoor=(root/'data/johto_pilot_map_headers.asm').read_text();city=objects(outdoor,'JohtoPilotVioletRuntimeObjects');require(city[:5]==[(24,39,0),(25,39,1),(25,31,0),(5,23,0),(17,18,0)],'old Violet warp ordinals');require(len(city)==9,'outdoor object count')
    shared_code=(root/'data/johto_new_bark_stage/runtime.asm').read_text();door_table=(root/'data/johto_cherrygrove_stage/runtime.asm').read_text().rsplit('\n.doors\n',1)[1]
    require('ld a, [wPlayerDirection]\n    cp PLAYER_DIR_UP\n    ret nz' in shared_code,'UP-only shared door guard')
    for _,x,y,*_ in DOORS:require(f'db JOHTO_VIOLET_CITY_LOCAL_ID, {x}, {y}' in door_table,'live Violet door table')
    require('.violetCenterBefore\n    jp JohtoNewBarkDoorBeforeGateway397A' in pilot and '.violetCenterMatched\n    jp JohtoNewBarkDoorAfterGateway397A' in pilot,'live UP branches')
    for x,y in ((23,5),(18,17)):require(trace_arrival(pilot,vertical,fixed,sym('VIOLET_CITY'),x,y)==1,'old arrival preserved')
    for x,y in ((39,24),(39,25),(31,25)):require(trace_arrival(pilot,vertical,fixed,sym('VIOLET_CITY'),x,y)==0,'old gate arrival preserved')
    for j,(k,n,i,t,w,h,_) in enumerate(MAPS):
        host,x,y,o,a=DOORS[j];d,e,g=grid(root,rt,dispatch,k,n,i,t,w,h);cells+=d*e
        coll=[tuple(z.strip() for z in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(root/'data'/SHARED[t][0]/(t+'.gold_collision.asm')).read_text(),re.M)]
        blk=read_asset(st/(n+'.gold.blk'));require(tuple(coll[blk[yy//2*w+xx//2]][2*(yy%2)+xx%2] for yy in range(e) for xx in range(d))==g,'live decoded roles '+k)
        require(city[o]==(y,x,a),'outdoor ordinal '+k)
        require(trace_arrival(pilot,vertical,fixed,sym(host),x,y)==1,'outdoor arrival '+k);require(trace_arrival(pilot,vertical,fixed,sym(host),x,y+1)==0,'ordinary exterior floor stationary');steps+=1
        expected.add(','.join(('MAP_REGION_JOHTO',sym(host),str(o),'MAP_REGION_JOHTO',sym(k))))
        want=[];land=[]
        for j2,v in enumerate(maps[k]['warps']):
            xx,yy=v['x'],v['y'];require(g[yy*d+xx]=='WARP_CARPET_DOWN' and g[(yy-1)*d+xx]=='FLOOR','carpet / adjacent floor '+k)
            require(trace_arrival(pilot,vertical,fixed,sym(k),xx,yy)==0,'carpet stands '+k);steps+=1;want.append((yy,xx,o));land.append((xx,yy-1))
            expected.add(','.join(('MAP_REGION_JOHTO',sym(k),str(j2),'MAP_REGION_JOHTO',sym(host))))
        require(objects(rt,'Johto'+n+'RuntimeObjects')==want,'actual reciprocal ordinals '+k)
        seen={land[0]};q=deque(seen)
        while q:
            xx,yy=q.popleft()
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                a1,b1=xx+dx,yy+dy
                if 0<=a1<d and 0<=b1<e and g[b1*d+a1]=='FLOOR' and (a1,b1) not in seen:seen.add((a1,b1));q.append((a1,b1))
        require(set(land)<=seen,'both exit lanes reachable '+k)
        for file,token in [('data/johto_header_descriptors.asm','Johto'+n+'RuntimeHeader'),('data/johto_pilot_runtime_assets.asm','Johto'+n+'RuntimeDescriptor')]:require(token in (root/file).read_text(),'runtime binding '+k)
        for file,target in [('engine/johto_land_collision_gateway_272.asm','.newBark397A'),('engine/overworld/clear_variables.asm','.arm380D')]:require(f'cp {sym(k)}\n    jp z, {target}' in (root/file).read_text(),'runtime dispatch '+k)
    require(len(expected)==12 and {r for r in routes if set(sym(k) for k,*_ in MAPS).intersection(r.split(','))}==expected,'exact route set')
    return dict(maps=4,roles=cells,routes=len(expected),arrival_checks=steps,source_checked=bool(reference))
if __name__=='__main__':print('PASS Violet:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
