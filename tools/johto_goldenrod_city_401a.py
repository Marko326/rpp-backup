#!/usr/bin/env python3
"""Original Gold Goldenrod city interiors, real grid bindings and south dispatcher trace."""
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
from johto_gyms_396a import require,objects,sym
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival,_asm
from johto_violet_399a import ROLES as OLD
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_goldenrod_city_stage')
ROLES=OLD+('WARP_CARPET_LEFT','DOOR','UP_WALL')
MAPS=(('GOLDENROD_BIKE_SHOP', 'GoldenrodBikeShop', 141, 'champions_room', 4, 4, 0), ('GOLDENROD_HAPPINESS_RATER', 'GoldenrodHappinessRater', 142, 'house', 4, 4, 0), ('BILLS_FAMILYS_HOUSE', 'BillsFamilysHouse', 143, 'house', 4, 4, 0), ('GOLDENROD_MAGNET_TRAIN_STATION', 'GoldenrodMagnetTrainStation', 144, 'train_station', 10, 9, 0), ('GOLDENROD_FLOWER_SHOP', 'GoldenrodFlowerShop', 145, 'house', 4, 4, 0), ('GOLDENROD_PP_SPEECH_HOUSE', 'GoldenrodPPSpeechHouse', 147, 'house', 4, 4, 0), ('GOLDENROD_NAME_RATER', 'GoldenrodNameRater', 148, 'house', 4, 4, 0), ('GOLDENROD_GAME_CORNER', 'GoldenrodGameCorner', 156, 'game_corner', 10, 7, 0), ('DAY_CARE', 'DayCare', 157, 'house', 5, 4, 0))
DOORS=(('GOLDENROD_CITY', 29, 29, 7, 0), ('GOLDENROD_CITY', 31, 21, 8, 0), ('GOLDENROD_CITY', 5, 25, 9, 0), ('GOLDENROD_CITY', 9, 13, 10, 1), ('GOLDENROD_CITY', 33, 5, 11, 0), ('GOLDENROD_CITY', 33, 9, 12, 0), ('GOLDENROD_CITY', 15, 7, 13, 0), ('GOLDENROD_CITY', 14, 21, 14, 0), ('ROUTE_34', 11, 14, 2, 0), ('ROUTE_34', 11, 15, 3, 1), ('ROUTE_34', 13, 15, 4, 2))
SHARED={'house': ['johto_silver_cave_stage', 'JOHTO_SILVER_HOUSE'], 'champions_room': ['johto_league_stage', 'JOHTO_CHAMPIONS_ROOM'], 'train_station': ['johto_goldenrod_city_stage', 'JOHTO_MAGNET_STATION'], 'game_corner': ['johto_goldenrod_city_stage', 'JOHTO_GAME_CORNER']}
def grid(root,rt,dispatch,k,n,i,t,w,h):
    require(re.search(r'cp '+sym(k)+r'\s*\n\s*jp z, \.map'+str(i)+r'\b',dispatch),'live branch '+k)
    m=re.search(r'^\.map'+str(i)+r'\s*\n\s*ld hl, (\w+)\s*\n\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret',dispatch,re.M)
    require(m and m[1]=='Johto'+n+'RuntimeRoles','live pointer '+k)
    d,e=divmod(int(m[2],16),256);require((d,e)==(2*w,2*h),'live DE width/height '+k)
    require(re.search(r'Johto'+n+r'RuntimeHeader::\s*\n\s*db '+SHARED[t][1]+r'\s*\n\s*db '+str(h)+', '+str(w)+r'\b',rt),'header H,W '+k)
    require(m[1]+':: INCBIN "'+str(STAGE/(n+'.gold_roles.bin'))+'"' in rt,'live INCBIN '+k)
    raw=read_asset(root/STAGE/(n+'.gold_roles.bin'));require(len(raw)==d*e and all(v<len(ROLES) for v in raw),'grid byte count '+k)
    return d,e,tuple(ROLES[v] for v in raw)
def south_trace(code,x,y,direction,host):
    ops,labels=code;pc=0;a=e=0;z=False;c=False
    # Only instructions on the southern execution path are permitted.
    memory={'[wCurLocalMapID]':host,'[wXCoord]':x,'[wYCoord]':y,'[wPlayerDirection]':('DOWN','UP','LEFT','RIGHT').index(direction)}
    values={'PLAYER_DIR_'+d:i for i,d in enumerate(('DOWN','UP','LEFT','RIGHT'))};values.update({'JOHTO_AZALEA_TOWN_LOCAL_ID':10,'JOHTO_GOLDENROD_CITY_LOCAL_ID':15,'JOHTO_ROUTE_34_LOCAL_ID':14,'JOHTO_ILEX_AZALEA_GATE_LOCAL_ID':11,'JOHTO_ILEX_FOREST_LOCAL_ID':12,'JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID':13,'JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID':18,'JOHTO_ROUTE_35_LOCAL_ID':17,'JOHTO_NATIONAL_PARK_LOCAL_ID':103,'JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID':104,'JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID':105,'D_DOWN':1})
    def val(v):return int(v) if v.isdecimal() else memory[v] if v in memory else values[v]
    for _ in range(100):
        op,arg=ops[pc];pc+=1
        if op=='ld':
            l,r=map(str.strip,arg.split(','));v=val(r)
            if l=='a':a=v
            elif l=='e':e=v
            else:raise AssertionError('unexpected load '+arg)
        elif op=='cp':v=val(arg);z=a==v;c=a<v
        elif op=='and' and arg=='a':z=a==0;c=False
        elif op in ('jp','jr'):
            f=list(map(str.strip,arg.split(',')));cond=f[0] if len(f)==2 else None
            if cond is None or {'z':z,'nz':not z,'c':c,'nc':not c}[cond]:pc=labels[f[-1]]
        elif op=='ret':
            if not arg or {'z':z,'nz':not z,'c':c,'nc':not c}[arg]:return e
        else:raise AssertionError('unexpected instruction '+op+' '+arg)
    raise AssertionError('southern trace limit')

def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());rt=(st/'runtime.asm').read_text();maps=c['maps']
    require(c['roles']==list(ROLES) and c['doors']==[list(d) for d in DOORS],'Gold source contract')
    dispatch=(root/'data/johto_new_bark_stage/runtime.asm').read_text();gdispatch=dispatch.split('JohtoNewBarkGrid397A:',1)[1].split('JohtoNewBarkTarget397A:',1)[0]
    for n,v in c['source_hashes'].items():require(sha(read_asset(st/n))==v,'asset '+n)
    for t,(folder,_) in SHARED.items():
        png=root/'data'/folder/(t+'.gold_96tiles.png');raw=png.with_suffix('.bin')
        if png.exists():encoded=strict_2bpp(Image.open(png),96)
        else:encoded=read_asset(raw)
        require(sha(encoded)==c['atlases'][t]['encoded_2bpp_sha256'],'atlas '+t)
        if raw.exists():require(read_asset(raw)==encoded,'runtime atlas '+t)
    if reference:
        gold=Path(reference);orig,_,atlases,assets,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(orig))==maps,'independent Gold map contracts');require(atlases==c['atlases'],'independent atlas')
        for n,v in assets.items():
            if n.endswith(('.blk','_roles.bin')):require(read_asset(st/n)==v,'independent map '+n)
            elif n.endswith(('metatiles.bin','palette_map.asm','collision.asm')):require(read_asset(root/'data'/SHARED[n.split('.')[0]][0]/n)==v,'independent atlas '+n)
        ix=GoldCollisionIndex(gold)
        for host,x,y,o,a in DOORS:
            name='GoldenrodCity' if host=='GOLDENROD_CITY' else 'Route34';side=host=='ROUTE_34' and o in (2,3)
            require(ix.role_at(name,x,y)==('WARP_CARPET_RIGHT' if side else 'DOOR'),'Gold exterior role')
            require(ix.role_at(name,x-1 if side else x,y if side else y+1)=='FLOOR','Gold exterior approach')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==191+j for j,(_,_,i,*_) in enumerate(MAPS)),'active roster')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();routes=registered_routes(pilot);require(len(routes)==len(set(routes))==835,'route inventory')
    outdoor=(root/'data/johto_south_runtime.asm').read_text();city=objects(outdoor,'JohtoSouthGoldenrodCityRuntimeObjects');road=objects(outdoor,'JohtoSouthRoute34RuntimeObjects')
    require(city[:7]==[(1,19,2),(27,15,0),(15,5,0),(5,9,7),(29,11,4),(27,24,0),(7,24,0)] and len(city)==15,'old Goldenrod Warp ordinals');require(road[:2]==[(37,13,0),(37,14,1)] and len(road)==5,'old Route34 Warp ordinals')
    south=(root/'engine/johto_south_portals.asm').read_text();before=_asm(south,'JohtoSouthPortalBeforeStep::','\x00');after=_asm(south,'JohtoSouthPortalAfterStep::','JohtoSouthPortalCollisionExit::');arrival=_asm(south,'JohtoSouthPortalArrivalStep::','JohtoSouthPortalBeforeStep::')
    require('callab JohtoSouthPortalBeforeStep' in pilot and 'callab JohtoSouthPortalAfterStep' in pilot and 'callab JohtoSouthPortalArrivalStep' in pilot,'live south gateways')
    expected=set();cells=checks=0
    old_city={(9,5),(11,29),(5,15),(24,27),(15,27),(19,1)};new_city={(x,y) for _,x,y,*_ in DOORS[:8]};city_all=old_city|new_city
    for mid,w,h in ((15,40,36),(14,20,54)):
        for y in range(h):
            for x in range(w):
                for direction in ('UP','DOWN','LEFT','RIGHT'):
                    if mid==15:
                        b=int(direction=='UP' and (x,y-1) in city_all);a=2*int(direction=='UP' and (x,y) in city_all)
                    else:
                        b=int(direction=='UP' and (x,y)==(13,16) or direction=='RIGHT' and x==10 and y in (14,15) or direction=='DOWN' and x in (13,14) and y==36)
                        a=2 if direction=='UP' and (x,y)==(13,15) else int(direction=='RIGHT' and x==11 and y in (14,15) or direction=='DOWN' and x in (13,14) and y==37)
                    require(south_trace(before,x,y,direction,mid)==b,'actual before '+str((mid,x,y,direction)));require(south_trace(after,x,y,direction,mid)==a,'actual after '+str((mid,x,y,direction)));checks+=2
                want=int((x,y) in (new_city|{(9,5),(11,29),(15,27),(19,1)}) if mid==15 else (x,y)==(13,15))
                require(south_trace(arrival,x,y,'UP',mid)==want,'actual arrival '+str((mid,x,y)));checks+=1
    for j,(k,n,i,t,w,h,_) in enumerate(MAPS):
        d,e,g=grid(root,rt,gdispatch,k,n,i,t,w,h);cells+=d*e;host='ROUTE_34' if i==157 else 'GOLDENROD_CITY';doors=DOORS[8:] if i==157 else [DOORS[j]];obj=road if i==157 else city
        coll=[tuple(z.strip() for z in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(root/'data'/SHARED[t][0]/(t+'.gold_collision.asm')).read_text(),re.M)]
        blk=read_asset(st/(n+'.gold.blk'));require(tuple(coll[blk[yy//2*w+xx//2]][2*(yy%2)+xx%2] for yy in range(e) for xx in range(d))==g,'decoded role grid '+k)
        for _,x,y,o,a in doors:
            require(obj[o]==(y,x,a),'outdoor reciprocal ordinal '+k);expected.add(','.join(('MAP_REGION_JOHTO',sym(host),str(o),'MAP_REGION_JOHTO',sym(k))))
            want=0 if i==157 and o in (2,3) else 1
            require(trace_arrival(pilot,vertical,fixed,sym(host),x,y,south=south)==want,'live exterior arrival '+k)
        ws=[v for v in maps[k]['warps'] if v['target']==host];want=[];land=[]
        for jj,v in enumerate(ws):
            x,y=v['x'],v['y'];side=v['role']=='WARP_CARPET_LEFT';require(g[y*d+x]==('WARP_CARPET_LEFT' if side else 'WARP_CARPET_DOWN'),'Gold interior carpet '+k)
            nxt=(x+1,y) if side else (x,y-1);require(g[nxt[1]*d+nxt[0]]=='FLOOR','carpet adjacent FLOOR '+k);land.append(nxt)
            require(trace_arrival(pilot,vertical,fixed,sym(k),x,y)==0,'live stationary carpet '+k)
            want.append((y,x,v['target_ordinal']-1 if i==157 else doors[0][3]));expected.add(','.join(('MAP_REGION_JOHTO',sym(k),str(jj),'MAP_REGION_JOHTO',sym(host))))
        require(objects(rt,'Johto'+n+'RuntimeObjects')==want,'actual interior Warp records '+k)
        seen={land[0]};q=deque(seen)
        while q:
            x,y=q.popleft()
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                xx,yy=x+dx,y+dy
                if 0<=xx<d and 0<=yy<e and g[yy*d+xx] in ('FLOOR','UP_WALL') and (xx,yy) not in seen and not (g[y*d+x]=='UP_WALL' and dy==-1 or g[yy*d+xx]=='UP_WALL' and dy==1):seen.add((xx,yy));q.append((xx,yy))
        require(set(land)<=seen,'all interior exits reachable '+k)
        for file,target in [('engine/johto_land_collision_gateway_272.asm','.newBark397A'),('engine/overworld/clear_variables.asm','.arm380D')]:require(f'cp {sym(k)}\n    jp z, {target}' in (root/file).read_text(),'live dispatch '+k)
        if i==144:
            require(len(maps[k]['warps'])==4 and len(ws)==2 and all(g[v['y']*d+v['x']]=='DOOR' for v in maps[k]['warps'][2:]),'train doors inactive')
    require(len(expected)==31 and {r for r in routes if set(sym(k) for k,*_ in MAPS).intersection(r.split(','))}==expected,'exact route set')
    for token in ('cp PLAYER_DIR_LEFT\n    jr z, .left401A','cp 14 ; original left carpet','cp 14 ; LEFT carpet','cp 16 ; UP_WALL: no upward departure','cp 16 ; UP_WALL: no downward entry'):
        require(token in dispatch,'live side carpet / directed wall '+token)
    require('INCLUDE "color/data/map_palette_assignments.asm"' not in (root/'color/loadpalettes.asm').read_text() and 'ld a, BANK(MapPaletteAssignments)\n    call FarCopyData2' in (root/'color/loadpalettes.asm').read_text(),'legacy palette bank-aware relocation')
    return dict(maps=9,roles=cells,routes=len(expected),south_dispatch_checks=checks,dormant_train_doors=2,source_checked=bool(reference))
if __name__=='__main__':print('PASS Goldenrod:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
