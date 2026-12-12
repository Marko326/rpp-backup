#!/usr/bin/env python3
"""Gold Ecruteak interiors, reciprocal Warp objects and exact stage hop contract."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import io,json,os,re
from pathlib import Path
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps,strict_2bpp,sha
from johto_gold_door_audit import GoldCollisionIndex
from johto_gyms_396a import require,objects,sym
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_goldenrod_city_401a import ROLES as OLD
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_ecruteak_stage')
MAPS=(('ECRUTEAK_LUGIA_SPEECH_HOUSE','EcruteakLugiaSpeechHouse',161,'traditional_house',4,4,0),('DANCE_THEATER','DanceTheater',162,'traditional_house',6,7,0),('ECRUTEAK_MART','EcruteakMart',163,'mart',6,4,0),('ECRUTEAK_ITEMFINDER_HOUSE','EcruteakItemfinderHouse',165,'traditional_house',4,4,0))
DOORS=((5,21,11,0),(23,21,12,0),(29,21,13,1),(13,27,14,0))
ROLES=OLD+('HOP_DOWN',)
SHARED={'traditional_house':('johto_tin_tower_stage','JOHTO_TRADITIONAL_HOUSE'),'mart':('johto_dept_store_stage','JOHTO_DEPT_STORE')}
HOP_ROLES=tuple((x,3) for x in range(12))
STAIRS=(1,10)
HOPS=tuple((x,3) for x in range(12) if x not in STAIRS)
DIRECTIONS=((0,-1),(0,1),(-1,0),(1,0))
CITY=sym('ECRUTEAK_CITY')
OLD_OBJECTS=[(18,0,2),(19,0,3),(26,35,0),(27,35,1),(27,23,0),(5,5,0),(11,18,0),(2,20,0),(3,20,1),(7,37,0),(27,6,0)]
def grid(root,rt,dispatch,k,n,i,t,w,h):
    require(re.search(r'cp '+sym(k)+r'\s*\n\s*jp z, \.map'+str(i)+r'\b',dispatch),'live branch '+k)
    m=re.search(r'^\.map'+str(i)+r'\s*\n\s*ld hl, (\w+)\s*\n\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret',dispatch,re.M)
    require(m and m[1]=='Johto'+n+'RuntimeRoles','live pointer '+k)
    d,e=divmod(int(m[2],16),256);require((d,e)==(2*w,2*h),'live DE width/height '+k)
    require(re.search(r'Johto'+n+r'RuntimeHeader::\s*\n\s*db '+SHARED[t][1]+r'\s*\n\s*db '+str(h)+', '+str(w)+r'\b',rt),'header H,W '+k)
    require(m[1]+':: INCBIN "'+str(STAGE/(n+'.gold_roles.bin'))+'"' in rt,'live INCBIN '+k)
    raw=read_asset(root/STAGE/(n+'.gold_roles.bin'));require(len(raw)==d*e and all(v<len(ROLES) for v in raw),'grid byte count '+k)
    return d,e,tuple(ROLES[v] for v in raw)
def instructions(text):
    return tuple(line.split(';',1)[0].strip() for line in text.splitlines() if line.split(';',1)[0].strip())

def stage_move(g,x,y,dx,dy,hops):
    # Model the audited interior collision and the dance-only step-first gateway.
    # Scope: stage rows 2..5; all other maps/roles retain their own contracts.
    def role(xx,yy):
        return g[yy*12+xx] if 0<=xx<12 and 0<=yy<14 else 'WALL'
    if role(x+dx,y+dy) in ('FLOOR','HOP_DOWN','STAIRCASE','WARP_CARPET_DOWN','WARP_CARPET_LEFT'):
        return 'walk'
    if (dx,dy)==(0,1) and (x,y) in hops and role(x,y+2)=='FLOOR':
        return 'hop'
    return 'block'

def hop_audit(ledges,land,shared,g):
    table=ledges.split('JohtoDanceTheaterGoldHops402A:\n',1)[1].split('    db $ff',1)[0]
    actual=tuple((int(x),int(y)) for x,y in re.findall(r'^\s*db (\d+), (\d+), PLAYER_DIR_DOWN\s*$',table,re.M))
    require(actual==HOPS and len(instructions(table))==10,'exact ten stage hop table')
    require(tuple((i%12,i//12) for i,v in enumerate(g) if v=='HOP_DOWN')==HOP_ROLES,'Gold HOP cells')
    require(all(g[(y+2)*12+x]=='FLOOR' for x,y in HOP_ROLES),'safe two-step landing')
    require(tuple(g[4*12+x] for x in range(12))==tuple('FLOOR' if x in STAIRS else 'WALL' for x in range(12)),'exact two original stage approach lanes and ten walls')
    for token in ('cp JOHTO_DANCE_THEATER_LOCAL_ID\n    jp z, .danceTakeoff402A','cp JOHTO_DANCE_THEATER_LOCAL_ID\n    jp z, .danceLanding402A','.danceTakeoff402A\n    ld hl, JohtoDanceTheaterGoldHops402A\n    jp .ruinsCoordinateHopLookup','.danceLanding402A\n    ld hl, JohtoDanceTheaterGoldHops402A\n    jp .scan'):
        require(token in ledges,'live hop dispatch '+token)
    require('cp JOHTO_DANCE_THEATER_LOCAL_ID\n    jp z, .dance402A' in land,'live dance land dispatch')
    gateway=land.split('\n.dance402A\n',1)[1].split('\n.newBark397A\n',1)[0]
    require(instructions(gateway)==('callab JohtoNewBarkLand397A','ld a, e','and a','ret z','callab HandleLedges','ld a, [wd736]','bit 6, a','jp nz, .allowJump','ld e, 1','ret'),'walk first, jump only when blocked, fail closed')
    body=shared.split('JohtoNewBarkLand397A::\n',1)[1].split('; Town door match:',1)[0]
    require(instructions(body)==('call JohtoNewBarkCarpet397A','ld a, e','and a','jr nz, .blocked','call JohtoNewBarkCurrentRole397A','cp 16','jr nz, .target401A','ld a, [wPlayerDirection]','cp PLAYER_DIR_UP','jr z, .blocked','.target401A','call JohtoNewBarkTarget397A','jr nc, .blocked','call JohtoNewBarkRole397A','and a','jr z, .allowed','cp 2','jr z, .allowed','cp 3','jr z, .allowed','cp 14','jr z, .allowed','cp 17','jr z, .allowed','cp 16','jr nz, .blocked','ld a, [wPlayerDirection]','cp PLAYER_DIR_DOWN','jr z, .blocked','.allowed','ld e, 0','ret','.blocked','ld e, 1','ret'),'shared HOP_DOWN walkable; original carpet and UP_WALL rules')
    checks=0
    for y in range(2,6):
        for x in range(12):
            if g[y*12+x] not in ('FLOOR','HOP_DOWN'):continue
            for dx,dy in DIRECTIONS:
                nx,ny=x+dx,y+dy
                target=g[ny*12+nx] if 0<=nx<12 and 0<=ny<14 else 'WALL'
                # Independent Gold stage expectation: TryStep on walkable land,
                # then south hop from the 12 HOP_DOWN roles only if step fails.
                expect='walk' if target in ('FLOOR','HOP_DOWN') else ('hop' if (x,y) in HOP_ROLES and (dx,dy)==(0,1) else 'block')
                require(stage_move(g,x,y,dx,dy,actual)==expect,f'stage direction {(x,y,dx,dy)}: {expect}')
                checks+=1
    return checks

def audit_gold_movement(gold):
    move=(gold/'engine/overworld/player_movement.asm').read_text()
    require(re.search(r'call \.TryStep\s+ret c\s+call \.TryJump\s+ret c',move),'Gold walks before jumping')
    require(re.search(r'db LAND_TILE\s*; COLL_HOP_DOWN\b',(gold/'data/collision/collision_permissions.asm').read_text()),'Gold HOP_DOWN is land')
    require(re.search(r'db FACE_DOWN\s*; COLL_HOP_DOWN\b',move),'Gold hop is downward only')

def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());rt=(st/'runtime.asm').read_text();maps=c['maps'];require(c['roles']==list(ROLES) and c['doors']==[list(d) for d in DOORS],'Gold source contract')
    shared=(root/'data/johto_new_bark_stage/runtime.asm').read_text();dispatch=shared.split('JohtoNewBarkGrid397A:',1)[1].split('JohtoNewBarkTarget397A:',1)[0]
    for n,v in c['source_hashes'].items():require(sha(read_asset(st/n))==v,'asset '+n)
    for t,(folder,_) in SHARED.items():
        png=root/'data'/folder/(t+'.gold_96tiles.png');raw=png.with_suffix('.bin');encoded=strict_2bpp(Image.open(png),96) if png.exists() else read_asset(raw)
        require(sha(encoded)==c['atlases'][t]['encoded_2bpp_sha256'],'atlas '+t)
        if raw.exists():require(read_asset(raw)==encoded,'runtime atlas '+t)
    if reference:
        gold=Path(reference);gold=gold/'gold' if (gold/'gold').is_dir() else gold
        audit_gold_movement(gold)
        orig,_,atlases,assets,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(orig))==maps and atlases==c['atlases'],'independent Gold maps/atlases')
        for n,v in assets.items():
            if n.endswith(('.blk','_roles.bin')):require(read_asset(st/n)==v,'independent map '+n)
            elif n.endswith(('metatiles.bin','palette_map.asm','collision.asm')):require(read_asset(root/'data'/SHARED[n.split('.')[0]][0]/n)==v,'independent shared atlas '+n)
        ix=GoldCollisionIndex(gold);source=(gold/'maps/EcruteakCity.asm').read_text()
        for (k,*_),(x,y,o,a) in zip(MAPS,DOORS):
            require(re.search(rf'warp_event\s+{x},\s*{y},\s*{k},\s*{a+1}\b',source),'Gold city Warp '+k)
            require(ix.role_at('EcruteakCity',x,y)=='DOOR' and ix.role_at('EcruteakCity',x,y+1)=='FLOOR','Gold city door/landing '+k)
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==200+j for j,(_,_,i,*_) in enumerate(MAPS)),'active roster')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();routes=registered_routes(pilot);require(len(routes)==len(set(routes))==835,'route inventory')
    city=objects((root/'data/johto_corridor_runtime_294.asm').read_text(),'JohtoEcruteakRuntimeObjects');require(city==OLD_OBJECTS+[(y,x,a) for x,y,o,a in DOORS],'preserve eleven old objects and new exact ordinals')
    table=(root/'data/johto_cherrygrove_stage/runtime.asm').read_text().rsplit('\n.doors\n',1)[1]
    require(re.findall(r'^\s*db '+CITY+r', (\d+), (\d+)\s*$',table,re.M)==[(str(x),str(y)) for x,y,*_ in DOORS],'exact city door matcher')
    for tag in ('Before','After'):
        require(f'cp {CITY}\n    jr nz, .notEcruteak{tag}402A\n    callab JohtoNewBarkDoor{tag}397A\n    ld a, e\n    and a\n    ret nz' in pilot,'actual city dispatch '+tag)
    expected=set();cells=0;arrivals=0;land=(root/'engine/johto_land_collision_gateway_272.asm').read_text()
    for (k,n,i,t,w,h,_),(x,y,o,a) in zip(MAPS,DOORS):
        d,e,g=grid(root,rt,dispatch,k,n,i,t,w,h);cells+=d*e
        coll=[tuple(z.strip() for z in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(root/'data'/SHARED[t][0]/(t+'.gold_collision.asm')).read_text(),re.M)];blk=read_asset(st/(n+'.gold.blk'));require(tuple(coll[blk[yy//2*w+xx//2]][2*(yy%2)+xx%2] for yy in range(e) for xx in range(d))==g,'decoded grid '+k)
        require(trace_arrival(pilot,vertical,fixed,CITY,x,y)==1,'city arrival '+k);require(trace_arrival(pilot,vertical,fixed,CITY,x,y+1,west=(root/'data/johto_west_runtime_297.asm').read_text())==0,'ordinary floor stationary '+k);arrivals+=2
        expected.add(','.join(('MAP_REGION_JOHTO',CITY,str(o),'MAP_REGION_JOHTO',sym(k))));want=[]
        for j,v in enumerate(maps[k]['warps']):
            xx,yy=v['x'],v['y'];require(g[yy*d+xx]=='WARP_CARPET_DOWN' and g[(yy-1)*d+xx]=='FLOOR','carpet and inward floor '+k);require(trace_arrival(pilot,vertical,fixed,sym(k),xx,yy)==0,'stationary carpet '+k);arrivals+=1
            want.append((yy,xx,o));expected.add(','.join(('MAP_REGION_JOHTO',sym(k),str(j),'MAP_REGION_JOHTO',CITY)))
        require(objects(rt,'Johto'+n+'RuntimeObjects')==want,'reciprocal interior objects '+k)
        for p,token in [('data/johto_header_descriptors.asm','Johto'+n+'RuntimeHeader'),('data/johto_pilot_runtime_assets.asm','Johto'+n+'RuntimeDescriptor'),('data/johto_pilot_source_resources.asm','Johto'+n+'RuntimeBlocks')]:require(token in (root/p).read_text(),'runtime binding '+k)
        require(f'cp {sym(k)}\n    jp z, '+('.dance402A' if i==162 else '.newBark397A') in land,'land dispatch '+k)
        require(f'cp {sym(k)}\n    jp z, .arm380D' in (root/'engine/overworld/clear_variables.asm').read_text(),'indoor initialization '+k)
        if i==162:movement_checks=hop_audit((root/'engine/overworld/ledges.asm').read_text(),land,shared,g)
    require(len(expected)==12 and {r for r in routes if set(sym(k) for k,*_ in MAPS).intersection(r.split(','))}==expected,'exact new route set')
    return dict(maps=4,roles=cells,routes=12,arrival_checks=arrivals,hops=10,hop_roles=12,stairs=2,movement_checks=movement_checks,source_checked=bool(reference))
if __name__=='__main__':print('PASS Ecruteak:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
