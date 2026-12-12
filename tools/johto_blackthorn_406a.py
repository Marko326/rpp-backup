#!/usr/bin/env python3
"""Gold Blackthorn live source, collision, and reciprocal door audit."""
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
STAGE=Path('data/johto_blackthorn_stage')
MAPS=(('BLACKTHORN_DRAGON_SPEECH_HOUSE','BlackthornDragonSpeechHouse',82,'house',4,4,0),('BLACKTHORN_EMYS_HOUSE','BlackthornEmysHouse',83,'house',4,4,0),('BLACKTHORN_MART','BlackthornMart',84,'mart',6,4,0),('MOVE_DELETERS_HOUSE','MoveDeletersHouse',86,'house',4,4,0))
DOORS=(('BLACKTHORN_CITY',13,21,4,0),('BLACKTHORN_CITY',29,23,5,0),('BLACKTHORN_CITY',15,29,6,1),('BLACKTHORN_CITY',9,31,7,0))
SHARED={'house':('johto_silver_cave_stage','JOHTO_SILVER_HOUSE'),'mart':('johto_dept_store_stage','JOHTO_DEPT_STORE')}
OLD_CITY=[(29,21,0),(9,36,1),(1,20,0),(11,18,0)]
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
    require(objects(west,'JohtoBlackthornRuntimeObjects')==OLD_CITY+[(y,x,a) for city,x,y,o,a in DOORS],'preserve center, Ice Path, Dragon Den and gym ordinals; append exact Gold doors')
def descriptor_bank(root,main,descriptor):
    require(main.count('INCLUDE "data/johto_header_descriptors.asm"')==1,'unique descriptor include')
    require('SECTION "Relocated Johto Header Descriptors 406A", ROMX, BANK[$44]\nINCLUDE "data/johto_header_descriptors.asm"' in main,'descriptor bank $44')
    require('SECTION "Johto Stable Map ID Lookup", ROMX, BANK[$41]\nINCLUDE "data/johto_stable_id_slots.asm"\nINCLUDE "engine/johto_region_state.asm"\nINCLUDE "engine/johto_pilot_runtime.asm"' in main,'mapper stays bank $41')
    require('push bc\n\tcallab GetJohtoActiveSlot ; E=slot / $ff; D preserved\n\tpop bc' in descriptor,'far mapper ABI and BC preservation')
    require('callab JohtoBlackthornHeader396D' in descriptor,'dynamic gym header ABI retained')
    require((root/'home/overworld.asm').read_text().count('callab ResolveJohtoHeaderDescriptor')==2,'two original far resolver callers')
    require('JohtoHeaderDescriptorsEnd - JohtoHeaderDescriptors == NUM_JOHTO_ACTIVE_MAPS * JOHTO_HEADER_DESCRIPTOR_BYTES' in descriptor,'descriptor length ASSERT')

def door_dispatch(pilot,table):
    require(re.findall(r'^\s*db '+sym('BLACKTHORN_CITY')+r', (\d+), (\d+)\s*$',table,re.M)==[(str(x),str(y)) for _,x,y,*_ in DOORS],'exact exterior door matcher')
    for tag in ('Before','After'):
        require(f'cp JOHTO_BLACKTHORN_CITY_LOCAL_ID\n    jr nz, .notBlackthornDoor{tag}406A\n    callab JohtoNewBarkDoor{tag}397A\n    ld a, e\n    and a\n    ret nz' in pilot,'actual exterior dispatch '+tag)
def audit(root=ROOT,reference=None):
    root=Path(root);descriptor_bank(root,(root/'main.asm').read_text(),(root/'data/johto_header_descriptors.asm').read_text());st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());rt=(st/'runtime.asm').read_text();maps=c['maps'];require(c['roles']==list(ROLES) and c['doors']==[list(d) if d else None for d in DOORS],'Gold contract')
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
            city,x,y,o,a=door;n='BlackthornCity';source=(gold/f'maps/{n}.asm').read_text()
            require(re.search(rf'warp_event\s+{x},\s*{y},\s*{k},\s*{a+1}\b',source),'Gold exterior Warp '+k)
            require(ix.role_at(n,x,y)=='DOOR' and ix.role_at(n,x,y+1)=='FLOOR','Gold exterior door/landing '+k)
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==219+j for j,(_,_,i,*_) in enumerate(MAPS)),'active roster')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();routes=registered_routes(pilot);require(len(routes)==len(set(routes))==835,'route inventory')
    sea=(root/'data/johto_blackthorn_runtime_326.asm').read_text();exterior_objects(sea);west=(root/'data/johto_west_runtime_297.asm').read_text()
    table=(root/'data/johto_cherrygrove_stage/runtime.asm').read_text().rsplit('\n.doors\n',1)[1]
    door_dispatch(pilot,table)
    matcher=(root/'data/johto_new_bark_stage/runtime.asm').read_text()
    require('ld a, [wPlayerDirection]\n    cp PLAYER_DIR_UP\n    ret nz' in matcher.split('JohtoNewBarkDoorMatch397A:',1)[1],'UP-only door matcher')
    roles=read_asset(root/'maps/johto_pilot/BlackthornCity.roles.bin')
    require(len(roles)==1440 and roles.count(2)==80 and all(roles[y*40+x]==1 for _,x,y,_,_ in DOORS),'ordinary collision unchanged and exact water count')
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
    require(len(expected)==12 and {r for r in routes if set(sym(k) for k,*_ in MAPS).intersection(r.split(','))}==expected,'exact new route set')
    for p,targets in [('engine/johto_pilot_runtime.asm',('JohtoNewBarkEdgeGateway397A','.gymNoApproach396A','JohtoNewBarkModeGateway397A','JohtoNewBarkCarpetGateway397A')),('engine/johto_land_collision_gateway_272.asm',('.newBark397A',)),('engine/overworld/clear_variables.asm',('.arm380D',))]:
        s=(root/p).read_text()
        for target in targets:
            for k,*_ in MAPS:require(f'cp {sym(k)}\n    jp z, {target}' in s,'live indoor dispatch '+k+' '+target)
    for k,*_ in MAPS:require(f'cp {sym(k)}\n    ret z' in pilot,'stationary arrival dispatch '+k)
    return dict(maps=4,reachable=4,roles=cells,routes=12,arrival_checks=arrivals,source_checked=bool(reference))
if __name__=='__main__':print('PASS Blackthorn:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
