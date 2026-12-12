#!/usr/bin/env python3
"""Gold Olivine/Route39 live source, collision, and reciprocal door audit."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import json,os,re
from pathlib import Path
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps,strict_2bpp,sha
from johto_gold_door_audit import GoldCollisionIndex
from johto_gyms_396a import require,objects,sym
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_ecruteak_402a import ROLES
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_olivine_stage')
MAPS=(('OLIVINE_TIMS_HOUSE','OlivineTimsHouse',32,'house',4,4,0),('OLIVINE_HOUSE_BETA','OlivineHouseBeta',33,'house',4,4,0),('OLIVINE_PUNISHMENT_SPEECH_HOUSE','OlivinePunishmentSpeechHouse',34,'house',4,4,0),('OLIVINE_GOOD_ROD_HOUSE','OlivineGoodRodHouse',35,'house',4,4,0),('OLIVINE_CAFE','OlivineCafe',36,'game_corner',4,4,0),('OLIVINE_MART','OlivineMart',37,'mart',6,4,0),('ROUTE_39_BARN','Route39Barn',38,'traditional_house',4,4,0),('ROUTE_39_FARMHOUSE','Route39Farmhouse',39,'house',4,4,0))
DOORS=(('OLIVINE_CITY',25,11,5,0),None,('OLIVINE_CITY',29,11,6,0),('OLIVINE_CITY',13,15,7,0),('OLIVINE_CITY',7,21,8,0),('OLIVINE_CITY',19,17,9,1),('ROUTE_39',1,3,0,0),('ROUTE_39',5,3,1,0))
SHARED={'house':('johto_silver_cave_stage','JOHTO_SILVER_HOUSE'),'game_corner':('johto_goldenrod_city_stage','JOHTO_GAME_CORNER'),'mart':('johto_dept_store_stage','JOHTO_DEPT_STORE'),'traditional_house':('johto_tin_tower_stage','JOHTO_TRADITIONAL_HOUSE')}
OLD_CITY=[(21,13,0),(27,29,0),(27,19,0),(27,20,1),(11,10,0)]
def grid(root,rt,dispatch,k,n,i,t,w,h):
    require(re.search(r'cp '+sym(k)+r'\s*\n\s*jp z, \.map'+str(i)+r'\b',dispatch),'live branch '+k)
    m=re.search(r'^\.map'+str(i)+r'\s*\n\s*ld hl, (\w+)\s*\n\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret',dispatch,re.M)
    require(m and m[1]=='Johto'+n+'RuntimeRoles','live pointer '+k)
    d,e=divmod(int(m[2],16),256);require((d,e)==(2*w,2*h),'live DE width/height '+k)
    require(re.search(r'Johto'+n+r'RuntimeHeader::\s*\n\s*db '+SHARED[t][1]+r'\s*\n\s*db '+str(h)+', '+str(w)+r'\b',rt),'header H,W '+k)
    require(m[1]+':: INCBIN "'+str(STAGE/(n+'.gold_roles.bin'))+'"' in rt,'live INCBIN '+k)
    raw=read_asset(root/STAGE/(n+'.gold_roles.bin'));require(len(raw)==d*e and all(v<len(ROLES) for v in raw),'grid byte count '+k)
    return d,e,tuple(ROLES[v] for v in raw)
def exterior_objects(west):
    require(objects(west,'JohtoOlivineRuntimeObjects')==OLD_CITY+[(y,x,a) for d in DOORS if d and d[0]=='OLIVINE_CITY' for city,x,y,o,a in [d]],'preserve five old city Warp ordinals and append exact Gold doors')
    require(objects(west,'JohtoRoute39RuntimeObjects')==[(3,1,0),(3,5,0)],'exact farm doors')
def beta_guard(rt,routes):
    require(objects(rt,'JohtoOlivineHouseBetaRuntimeObjects')==[],'beta house exits must stay sealed')
    require(not any(sym('OLIVINE_HOUSE_BETA') in r.split(',') for r in routes),'beta house cannot have live Warp')
def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());rt=(st/'runtime.asm').read_text();maps=c['maps'];require(c['roles']==list(ROLES) and c['doors']==[list(d) if d else None for d in DOORS],'Gold contract')
    shared=(root/'data/johto_new_bark_stage/runtime.asm').read_text();dispatch=shared.split('JohtoNewBarkGrid397A:',1)[1].split('JohtoNewBarkTarget397A:',1)[0]
    for n,v in c['source_hashes'].items():require(sha(read_asset(st/n))==v,'asset '+n)
    for t,(folder,_) in SHARED.items():
        png=root/'data'/folder/(t+'.gold_96tiles.png');raw=png.with_suffix('.bin');encoded=strict_2bpp(Image.open(png),96) if png.exists() else read_asset(raw)
        require(sha(encoded)==c['atlases'][t]['encoded_2bpp_sha256'],'atlas '+t)
        if raw.exists():require(read_asset(raw)==encoded,'runtime atlas '+t)
    if reference:
        gold=Path(reference);gold=gold/'gold' if (gold/'gold').is_dir() else gold
        orig,_,atlases,assets,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(orig))==maps and atlases==c['atlases'],'independent Gold maps/atlases')
        for n,v in assets.items():
            if n.endswith(('.blk','_roles.bin')):require(read_asset(st/n)==v,'independent map '+n)
            elif n.endswith(('metatiles.bin','palette_map.asm','collision.asm')):require(read_asset(root/'data'/SHARED[n.split('.')[0]][0]/n)==v,'independent atlas '+n)
        ix=GoldCollisionIndex(gold)
        require(re.search(r'warp_event\s+0,\s*0,\s*OLIVINE_HOUSE_BETA,\s*1\s*; inaccessible',(gold/'maps/OlivineCity.asm').read_text()),'Gold beta inaccessible')
        for (k,*_),door in zip(MAPS,DOORS):
            if not door:continue
            city,x,y,o,a=door;n='OlivineCity' if city=='OLIVINE_CITY' else 'Route39';source=(gold/f'maps/{n}.asm').read_text()
            require(re.search(rf'warp_event\s+{x},\s*{y},\s*{k},\s*{a+1}\b',source),'Gold exterior Warp '+k)
            require(ix.role_at(n,x,y)=='DOOR' and ix.role_at(n,x,y+1)=='FLOOR','Gold exterior door/landing '+k)
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==204+j for j,(_,_,i,*_) in enumerate(MAPS)),'active roster')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();routes=registered_routes(pilot);require(len(routes)==len(set(routes))==835,'route inventory')
    west=(root/'data/johto_west_runtime_297.asm').read_text();exterior_objects(west);beta_guard(rt,routes)
    table=(root/'data/johto_cherrygrove_stage/runtime.asm').read_text().rsplit('\n.doors\n',1)[1]
    for city in ('OLIVINE_CITY','ROUTE_39'):
        require(re.findall(r'^\s*db '+sym(city)+r', (\d+), (\d+)\s*$',table,re.M)==[(str(x),str(y)) for d in DOORS if d and d[0]==city for _,x,y,*_ in [d]],'exact exterior door matcher '+city)
    for tag in ('Before','After'):
        require(f'cp JOHTO_OLIVINE_CITY_LOCAL_ID\n    jr z, .westDoor{tag}403A\n    cp JOHTO_ROUTE_39_LOCAL_ID\n    jr nz, .notWestDoor{tag}403A\n.westDoor{tag}403A\n    callab JohtoNewBarkDoor{tag}397A\n    ld a, e\n    and a\n    ret nz' in pilot,'actual exterior dispatch '+tag)
    expected=set();cells=0;arrivals=0
    for (k,n,i,t,w,h,_),door in zip(MAPS,DOORS):
        d,e,g=grid(root,rt,dispatch,k,n,i,t,w,h);cells+=d*e
        coll=[tuple(z.strip() for z in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(root/'data'/SHARED[t][0]/(t+'.gold_collision.asm')).read_text(),re.M)];blk=read_asset(st/(n+'.gold.blk'));require(tuple(coll[blk[yy//2*w+xx//2]][2*(yy%2)+xx%2] for yy in range(e) for xx in range(d))==g,'decoded grid '+k)
        for p,token in [('data/johto_header_descriptors.asm','Johto'+n+'RuntimeHeader'),('data/johto_pilot_runtime_assets.asm','Johto'+n+'RuntimeDescriptor'),('data/johto_pilot_source_resources.asm','Johto'+n+'RuntimeBlocks')]:require(token in (root/p).read_text(),'runtime binding '+k)
        if not door:continue
        city,x,y,o,a=door;city=sym(city)
        require(trace_arrival(pilot,vertical,fixed,city,x,y,west=west)==1,'exterior arrival '+k);require(trace_arrival(pilot,vertical,fixed,city,x,y+1,west=west)==0,'ordinary floor stationary '+k);arrivals+=2
        expected.add(','.join(('MAP_REGION_JOHTO',city,str(o),'MAP_REGION_JOHTO',sym(k))));want=[]
        for j,v in enumerate(maps[k]['warps']):
            xx,yy=v['x'],v['y'];require(g[yy*d+xx]=='WARP_CARPET_DOWN' and g[(yy-1)*d+xx]=='FLOOR','carpet and inward floor '+k);require(trace_arrival(pilot,vertical,fixed,sym(k),xx,yy)==0,'stationary carpet '+k);arrivals+=1
            want.append((yy,xx,o));expected.add(','.join(('MAP_REGION_JOHTO',sym(k),str(j),'MAP_REGION_JOHTO',city)))
        require(objects(rt,'Johto'+n+'RuntimeObjects')==want,'reciprocal interior objects '+k)
    require(len(expected)==21 and {r for r in routes if set(sym(k) for k,*_ in MAPS).intersection(r.split(','))}==expected,'exact new route set')
    for p,targets in [('engine/johto_pilot_runtime.asm',('JohtoNewBarkEdgeGateway397A','.gymNoApproach396A','JohtoNewBarkModeGateway397A','JohtoNewBarkCarpetGateway397A')),('engine/johto_land_collision_gateway_272.asm',('.newBark397A',)),('engine/overworld/clear_variables.asm',('.arm380D',))]:
        s=(root/p).read_text()
        for target in targets:require(re.search(r'cp JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID\n    jr c, (\.notOlivineRange\d+403A)\n    cp JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID \+ 1\n    jp c, '+re.escape(target)+r'\n\1',s),'live range '+target)
    return dict(maps=8,reachable=7,roles=cells,routes=21,arrival_checks=arrivals,source_checked=bool(reference))
if __name__=='__main__':print('PASS Olivine:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
