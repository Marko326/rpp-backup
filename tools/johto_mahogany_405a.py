#!/usr/bin/env python3
"""Gold Mahogany/Lake of Rage live source, collision, and reciprocal door audit."""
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
STAGE=Path('data/johto_mahogany_stage')
MAPS=(('MAHOGANY_RED_GYARADOS_SPEECH_HOUSE','MahoganyRedGyaradosSpeechHouse',75,'house',4,4,0),('LAKE_OF_RAGE_HIDDEN_POWER_HOUSE','LakeOfRageHiddenPowerHouse',78,'house',4,4,0),('LAKE_OF_RAGE_MAGIKARP_HOUSE','LakeOfRageMagikarpHouse',79,'house',4,4,0))
DOORS=(('MAHOGANY_TOWN',17,7,4,0),('LAKE_OF_RAGE',7,3,0,0),('LAKE_OF_RAGE',27,31,1,0))
SHARED={'house':('johto_silver_cave_stage','JOHTO_SILVER_HOUSE')}
OLD_CITY=[(1,9,0),(13,15,0),(7,11,0),(13,6,0)]
def grid(root,rt,dispatch,k,n,i,t,w,h):
    require(re.search(r'cp '+sym(k)+r'\s*\n\s*jp z, \.map'+str(i)+r'\b',dispatch),'live branch '+k)
    m=re.search(r'^\.map'+str(i)+r'\s*\n\s*ld hl, (\w+)\s*\n\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret',dispatch,re.M)
    require(m and m[1]=='Johto'+n+'RuntimeRoles','live pointer '+k)
    d,e=divmod(int(m[2],16),256);require((d,e)==(2*w,2*h),'live DE width/height '+k)
    require(re.search(r'Johto'+n+r'RuntimeHeader::\s*\n\s*db '+SHARED[t][1]+r'\s*\n\s*db '+str(h)+', '+str(w)+r'\b',rt),'header H,W '+k)
    require(m[1]+':: INCBIN "'+str(STAGE/(n+'.gold_roles.bin'))+'"' in rt,'live INCBIN '+k)
    raw=read_asset(root/STAGE/(n+'.gold_roles.bin'));require(len(raw)==d*e and all(v<len(ROLES) for v in raw),'grid byte count '+k)
    return d,e,tuple(ROLES[v] for v in raw)
def exterior_objects(east,lake):
    require(objects(east,'JohtoMahoganyRuntimeObjects')==OLD_CITY+[(7,17,0)],'preserve gate, center, shop and gym ordinals; append exact Gold door')
    require(objects(lake,'JohtoLakeOfRageRuntimeObjects')==[(3,7,0),(31,27,0)],'exact Gold lake doors')
    part=lake.split('JohtoLakeOfRageRuntimeObjects::',1)[1].split('JohtoLakeOfRageTextPointers:',1)[0]
    rows=[l.split(';')[0].strip() for l in part.splitlines() if l.split(';')[0].strip()]
    require(rows[4:]==['db 2','db 27, 21, 1','db 31, 25, 2','db 0'],'two original signs and no story objects')

def door_dispatch(pilot,table):
    for city in ('MAHOGANY_TOWN','LAKE_OF_RAGE'):
        require(re.findall(r'^\s*db '+sym(city)+r', (\d+), (\d+)\s*$',table,re.M)==[(str(x),str(y)) for d in DOORS if d[0]==city for _,x,y,*_ in [d]],'exact exterior door matcher '+city)
    for tag in ('Before','After'):
        require(f'cp JOHTO_MAHOGANY_TOWN_LOCAL_ID\n    jr z, .eastHouseDoor{tag}405A\n    cp JOHTO_LAKE_OF_RAGE_LOCAL_ID\n    jr nz, .notEastHouseDoor{tag}405A\n.eastHouseDoor{tag}405A\n    callab JohtoNewBarkDoor{tag}397A\n    ld a, e\n    and a\n    ret nz' in pilot,'actual exterior dispatch '+tag)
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
        for (k,*_),door in zip(MAPS,DOORS):
            if not door:continue
            city,x,y,o,a=door;n='MahoganyTown' if city=='MAHOGANY_TOWN' else 'LakeOfRage';source=(gold/f'maps/{n}.asm').read_text()
            require(re.search(rf'warp_event\s+{x},\s*{y},\s*{k},\s*{a+1}\b',source),'Gold exterior Warp '+k)
            require(ix.role_at(n,x,y)=='DOOR' and ix.role_at(n,x,y+1)=='FLOOR','Gold exterior door/landing '+k)
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==216+j for j,(_,_,i,*_) in enumerate(MAPS)),'active roster')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();routes=registered_routes(pilot);require(len(routes)==len(set(routes))==835,'route inventory')
    east=(root/'data/johto_east_runtime_300.asm').read_text();lake=(root/'data/johto_lake_of_rage_321.asm').read_text();exterior_objects(east,lake);west=(root/'data/johto_west_runtime_297.asm').read_text()
    table=(root/'data/johto_cherrygrove_stage/runtime.asm').read_text().rsplit('\n.doors\n',1)[1];door_dispatch(pilot,table)
    matcher=(root/'data/johto_new_bark_stage/runtime.asm').read_text()
    require('ld a, [wPlayerDirection]\n    cp PLAYER_DIR_UP\n    ret nz' in matcher.split('JohtoNewBarkDoorMatch397A:',1)[1],'directional door matcher')
    roles=read_asset(root/'maps/johto_pilot/LakeOfRage.roles.bin');require(len(roles)==1440 and roles.count(2)==300 and roles[3*40+7]==roles[31*40+27]==1,'closed ordinary collision and exact water count')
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
    require(len(expected)==9 and {r for r in routes if set(sym(k) for k,*_ in MAPS).intersection(r.split(','))}==expected,'exact new route set')
    for p,targets in [('engine/johto_pilot_runtime.asm',('JohtoNewBarkEdgeGateway397A','.gymNoApproach396A','JohtoNewBarkModeGateway397A','JohtoNewBarkCarpetGateway397A')),('engine/johto_land_collision_gateway_272.asm',('.newBark397A',)),('engine/overworld/clear_variables.asm',('.arm380D',))]:
        s=(root/p).read_text()
        for target in targets:
            for k,*_ in MAPS:require(f'cp {sym(k)}\n    jp z, {target}' in s,'live indoor dispatch '+k+' '+target)
    for k,*_ in MAPS:require(f'cp {sym(k)}\n    ret z' in pilot,'stationary arrival dispatch '+k)
    return dict(maps=3,reachable=3,roles=cells,routes=9,arrival_checks=arrivals,source_checked=bool(reference))
if __name__=='__main__':print('PASS Mahogany/Lake of Rage:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
