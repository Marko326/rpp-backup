#!/usr/bin/env python3
"""Gold gym resources and live route/arrival audit; no ROM execution."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import io, json, os, re
from pathlib import Path
from collections import Counter, deque
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps, strict_2bpp, sha
from johto_gold_door_audit import GoldCollisionIndex
from johto_warp_field_entry_gate import active_ids, registered_routes, trace_arrival
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_gym_stage')
MAPS=(('VIOLET_GYM','VioletGym',130,'elite_four_room',5,8,0),('AZALEA_GYM','AzaleaGym',139,'elite_four_room',5,8,0),('GOLDENROD_GYM','GoldenrodGym',140,'elite_four_room',10,9,0),('ECRUTEAK_GYM','EcruteakGym',164,'tower',5,9,0),('CIANWOOD_GYM','CianwoodGym',41,'tower',5,9,0),('OLIVINE_GYM','OlivineGym',31,'champions_room',5,8,0),('MAHOGANY_GYM','MahoganyGym',76,'elite_four_room',5,9,0),('BLACKTHORN_GYM_1F','BlackthornGym1F',80,'elite_four_room',5,9,0),('BLACKTHORN_GYM_2F','BlackthornGym2F',81,'elite_four_room',5,9,0))
ROLES=('FLOOR','WALL','ICE','PIT','LADDER','WARP_CARPET_DOWN','UP_WALL')
CITY_OBJECTS=(('data/johto_pilot_map_headers.asm','JohtoPilotVioletRuntimeObjects'),('data/johto_south_runtime.asm','JohtoSouthAzaleaTownRuntimeObjects'),('data/johto_south_runtime.asm','JohtoSouthGoldenrodCityRuntimeObjects'),('data/johto_corridor_runtime_294.asm','JohtoEcruteakRuntimeObjects'),('data/johto_west_sea_runtime_299.asm','JohtoCianwoodRuntimeObjects'),('data/johto_west_runtime_297.asm','JohtoOlivineRuntimeObjects'),('data/johto_east_runtime_300.asm','JohtoMahoganyRuntimeObjects'),('data/johto_blackthorn_runtime_326.asm','JohtoBlackthornRuntimeObjects'))
DORMANT={('ECRUTEAK_GYM',2),('ECRUTEAK_GYM',7),('BLACKTHORN_GYM_1F',4),('BLACKTHORN_GYM_1F',5),('BLACKTHORN_GYM_1F',6)}
OMITTED={('ECRUTEAK_GYM',7)}
CHANGES=((8,2,0x3b),(2,4,0x3a),(8,6,0x3b))
def sym(k):return 'JOHTO_'+k+'_LOCAL_ID'
def require(ok,msg):
    if not ok:raise AssertionError(msg)
def objects(text,label):
    part=text.split(label+'::',1)[1];lines=[l.split(';')[0].strip() for l in part.splitlines() if l.split(';')[0].strip()];n=int(lines[1].split()[1]);require(n<=32,'WRAM Warp capacity');res=[]
    for l in lines[2:2+n]:
        row=re.fullmatch(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',l);require(row,'object '+l);res.append(tuple(map(int,row.groups())))
    return res

def live_gym_grid(root, rt, k, name, width, height, expected_file):
    """Read the actual ROM-side dispatch, pointer, DE bounds and header order.

    The original audit used Python MAPS dimensions only, masking a transposed
    DE value in every gym. D bounds X and is the row stride; E bounds Y.
    """
    dispatch=rt.split('JohtoGymGrid396A:',1)[1].split('JohtoGymTarget396A:',1)[0]
    branches=re.findall(r'^\s*cp '+re.escape(sym(k))+r'\s*\n\s*(?:jp|jr) z, (\.\w+)\s*$',dispatch,re.M)
    require(len(branches)==1,'live grid dispatch '+k)
    block=re.search(r'^'+re.escape(branches[0])+r'\s*\n\s*ld hl, (\w+)\s*\n(?:\s*call JohtoBlackthornSelectRoles396D\s*\n)?\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret\s*$',dispatch,re.M)
    require(block,'live grid register contract '+k)
    label,packed=block.groups(); d,e=divmod(int(packed,16),256)
    header=re.search(r'^Johto'+re.escape(name)+r'RuntimeHeader::\s*\n\s*db [^\n]+\n\s*db (\d+),\s*(\d+)',rt,re.M)
    require(header and tuple(map(int,header.groups()))==(height,width),'live header H,W '+k)
    require((d,e)==(2*width,2*height),f'live grid DE width/height {k}: D={d}, E={e}; expected D={2*width}, E={2*height}')
    require(label=='Johto'+name+'RuntimeRoles','live grid role pointer '+k)
    binding=re.search(r'^'+re.escape(label)+r'::\s*INCBIN "([^"\n]+)"',rt,re.M)
    require(binding and binding[1]==str(STAGE/expected_file),'live grid resource '+k)
    raw=read_asset(Path(root)/binding[1])
    require(len(raw)==d*e and all(v<len(ROLES) for v in raw),'live grid byte count '+k)
    return d,e,[ROLES[v] for v in raw]

def audit_cianwood_strength396c(root, rt, reference=None):
    """Cross-check the actual object table, native grid and shared push dispatch."""
    root=Path(root)
    section=rt.split('JohtoCianwoodGymRuntimeObjects::',1)[1].split('JohtoCianwoodGymRuntimeRoles::',1)[0]
    objects_=tuple((int(x),int(y),int(i,16)) for x,y,i in re.findall(
        r'^\s*object SPRITE_BOULDER, (\d+), (\d+), STAY, BOULDER_MOVEMENT_BYTE_2, \$([0-9a-f]+)',section,re.M))
    expected=((5,1,1),(3,7,2),(4,7,3),(5,7,4))
    require(objects_==expected and re.search(r'^\s*db 4 ; Gold Strength sprites',section,re.M),'Cianwood live object table')
    require(section.count('dw JohtoCianwoodGymStoneText396C, JohtoCianwoodGymStoneText396C')==2,'Cianwood text pointers')
    require('dw JohtoCianwoodGymTextPointers396C' in rt.split('JohtoCianwoodGymRuntimeHeader::',1)[1].split('JohtoCianwoodGymRuntimeObjects::',1)[0],'Cianwood text header')
    if reference:
        gold=(Path(reference)/'gold/maps/CianwoodGym.asm').read_text()
        orig=tuple((int(x),int(y)) for x,y in re.findall(r'object_event\s+(\d+),\s*(\d+), SPRITE_BOULDER,',gold))
        require(orig==tuple((x,y) for x,y,_ in objects_),'independent Gold Cianwood boulders')
    dispatch=(root/'data/johto_mount_mortar_stage/REF374N_1f_inside_runtime.asm').read_text()
    require('cp JOHTO_CIANWOOD_GYM_LOCAL_ID\n\tjr nz, .caveMaps396C\n\tjpab JohtoCianwoodStrengthPush396C' in dispatch,'Cianwood shared push dispatch')
    push=rt.split('JohtoCianwoodStrengthPush396C::',1)[1]
    for token in ('predef GetTileTwoStepsInFrontOfPlayer','call JohtoGymGrid396A','cp e','cp d','call JohtoGymRole396A','and a ; only Gold FLOOR','callba CheckForBoulderCollisionWithSprites','jr c, .blocked','ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a'):
        require(token in push,'Cianwood push runtime '+token)
    w,h,g=live_gym_grid(root,rt,'CIANWOOD_GYM','CianwoodGym',5,9,'CianwoodGym.gold_roles.bin')
    def role(x,y):
        return g[y*w+x] if 0<=x<w and 0<=y<h else 'WALL'
    def push_ok(x,y,occupied):
        return role(x,y)=='FLOOR' and (x,y) not in occupied
    directions=((0,-1),(0,1),(-1,0),(1,0))
    initial=frozenset((x,y) for x,y,_ in objects_)
    require(all(role(*q)=='FLOOR' for q in initial),'Cianwood source stones on FLOOR')
    # Enumerate all possible destination cells including the perimeter.
    n=0
    for y in range(-1,h+1):
        for x in range(-1,w+1):
            for dx,dy in directions:
                q=(x+dx,y+dy)
                require(push_ok(*q,initial)==(0<=q[0]<w and 0<=q[1]<h and g[q[1]*w+q[0]]=='FLOOR' and q not in initial),'Cianwood destination model')
                n+=1
    # Search possible player and stone positions until the upper area is reached.
    start=((4,17),initial)
    q=deque([start]); seen={start}; solved=None
    while q:
        player,occupied=q.popleft()
        if player[1]<=4:
            solved=(player,occupied);break
        for dx,dy in directions:
            x,y=player; target=(x+dx,y+dy)
            if role(*target)=='WALL' or (role(*player)=='WARP_CARPET_DOWN' and dy==1):continue
            new=occupied
            if target in occupied:
                dest=(target[0]+dx,target[1]+dy)
                if not push_ok(*dest,occupied):continue
                new=(occupied-{target})|{dest}
                # Stock push moves the stone first; next input walks into its old cell.
            state=(target,new)
            if state not in seen:seen.add(state);q.append(state)
    require(solved is not None,'Cianwood puzzle upper area unreachable')
    # Re-check exit path with the final stone arrangement, without pushing.
    q=deque([solved[0]]);visited={solved[0]};returned=False
    while q:
        x,y=q.popleft()
        if role(x,y)=='WARP_CARPET_DOWN':returned=True;break
        for dx,dy in directions:
            target=(x+dx,y+dy)
            if target not in visited and target not in solved[1] and role(*target)!='WALL':
                visited.add(target);q.append(target)
    require(returned,'Cianwood solved puzzle no return')
    return n

def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());m=c['maps'];rt=(st/'runtime.asm').read_text();pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text()
    require(c['roles']==list(ROLES) and set(map(tuple,c['dormant']))==DORMANT,'role and dormant contracts');require(set(map(tuple,c['omitted_original_events']))==OMITTED,'omitted Gold event contract')
    require(re.search(r'wWarpEntries::[^\n]*\n(?:;[^\n]*\n)*\s*ds 128\b',(root/'wram.asm').read_text()),'128-byte runtime Warp capacity')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==165+j for j,(_,_,i,*_) in enumerate(MAPS)),'stable slot inventory')
    for n,d in c['assets'].items():require(sha(read_asset(st/n))==d,'asset drift '+n)
    if reference:
        gold=Path(reference)/'gold';orig,grids,atlases,assets,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(orig))==m,'independent original map contract')
        for n,raw in assets.items():
            if n[0].isupper():require(read_asset(st/n)==raw,'Gold map bytes '+n);continue
            t=n.split('.')[0];folder='johto_sprout_tower_stage' if t=='tower' else 'johto_league_stage';p=root/'data'/folder/n
            if n.endswith('.png'):require(read_asset(p.parent/(t+'.gold_96tiles.bin'))==strict_2bpp(Image.open(io.BytesIO(raw)),96),'Gold runtime atlas '+t)
            else:require(read_asset(p)==raw,'Gold shared '+n)
        idx=GoldCollisionIndex(gold)
        for k,v in c['city_doors'].items():
            x,y=v['x'],v['y'];require(idx.role_at(v['name'],x,y)=='DOOR' and idx.role_at(v['name'],x,y+1)=='FLOOR','Gold door '+k)
            require(re.search(rf'warp_event\s+{x},\s*{y},\s*{v["gym"]},\s*1\b',(gold/'maps'/(v['name']+'.asm')).read_text()),'Gold city event '+k)
        text=(gold/'maps/BlackthornGym1F.asm').read_text()
        for x,y,b in CHANGES:require(re.search(rf'changeblock\s+{x},\s*{y},\s*\${b:02x}',text),'Gold boulder callback')
    expected=set();grids={};dest={};stats=Counter();doors=c['city_doors']
    for (k,v),(file,label) in zip(doors.items(),CITY_OBJECTS):
        x,y,j=v['x'],v['y'],v['ordinal'];require(objects((root/file).read_text(),label)[j]==(y,x,0),'live city door '+k);require(trace_arrival(pilot,vertical,fixed,sym(k),x,y)==1,'city step '+k)
        expected.add((sym(k),j,sym(v['gym'])))
    for k,n,i,t,w,h,_ in MAPS:
        folder='johto_sprout_tower_stage' if t=='tower' else 'johto_league_stage';coll=[tuple(x.strip() for x in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(root/'data'/folder/(t+'.gold_collision.asm')).read_text(),re.M)]
        blk=bytearray(read_asset(st/(n+'.gold.blk')));decode=lambda b:[coll[b[y//2*w+x//2]][2*(y%2)+x%2] for y in range(2*h) for x in range(2*w)]
        original=decode(blk);require(bytes(ROLES.index(v) for v in original)==read_asset(st/(n+'.gold_roles.bin')),'original role grid '+n)
        grid=original[:];actualfile=n+'.gold_roles.bin'
        if k=='ECRUTEAK_GYM':require(grid[46]=='PIT','unpaired pit');grid[46]='WALL';actualfile=n+'.runtime_roles.bin'
        if k=='BLACKTHORN_GYM_1F':
            for x,y,b in CHANGES:blk[y//2*w+x//2]=b
            require(bytes(blk)==read_asset(st/(n+'.runtime.blk')),'solved boulder map');grid=decode(blk);actualfile=n+'.runtime_roles.bin'
        require(bytes(ROLES.index(v) for v in grid)==read_asset(st/actualfile),'runtime role grid '+n);grids[k]=live_gym_grid(root,rt,k,n,w,h,actualfile);require(grids[k][2]==grid,'live grid role lookup '+n)
        stats.update(grid);want=[]
        for j,v in enumerate(m[k]['warps']):
            x,y,r,target=v['x'],v['y'],v['role'],v['target'];o=doors[target]['ordinal'] if target in doors else v['target_ordinal']-1
            require(original[y*2*w+x]==r,'original object role');require(grid[y*2*w+x]==r,'runtime object role '+n+str(j))
            if (k,j) in OMITTED:
                require(r=='FLOOR' and not any(q['target']==k and q['target_ordinal']==j+1 for row in m.values() for q in row['warps']),'omitted event has inbound reference');continue
            want.append((y,x,o));require(trace_arrival(pilot,vertical,fixed,sym(k),x,y)==0,'no false stair step '+n)
            if (k,j) not in DORMANT:expected.add((sym(k),j-1 if k=='ECRUTEAK_GYM' and j>=8 else j,sym(target)));dest[k,j]=(target,o)
            else:require(r=='FLOOR','receiver must be floor')
        require(objects(rt,'Johto'+n+'RuntimeObjects')==want,'live object ordinals '+n)
    rr=registered_routes(pilot);symbols={sym(k) for k,*_ in MAPS};require(len(rr)==len(set(rr))==835,'global routes');actual=set()
    for row in rr:
        a,b,o,d,e=row.split(',')
        if b in symbols or e in symbols:require(a==d=='MAP_REGION_JOHTO','region');actual.add((b,int(o),e))
    require(actual==expected and len(actual)==60,'gym route inventory');require(actual==set(map(tuple,c['routes'])),'frozen route contract')
    # Graph on step semantics. Slides continue on ICE until obstruction or non-ICE; pits and ladders redirect to original recipient.
    coords={(k,v['x'],v['y']):j for k in m for j,v in enumerate(m[k]['warps']) if (k,j) in dest};directions=((0,-1),(0,1),(-1,0),(1,0))
    def role(k,x,y):
        w,h,g=grids[k];return g[y*w+x] if 0<=x<w and 0<=y<h else 'WALL'
    def transit(k,x,y):
        j=coords.get((k,x,y));r=role(k,x,y)
        if j is not None and r in ('PIT','LADDER'):
            dst,o=dest[k,j];v=m[dst]['warps'][o];return dst,v['x'],v['y']
        return k,x,y
    def step(k,x,y,dx,dy):
        a=role(k,x,y);b=role(k,x+dx,y+dy)
        if a=='WARP_CARPET_DOWN' and dy==1:return None
        if b=='WALL' or a=='UP_WALL' and dy==-1 or b=='UP_WALL' and dy==1:return k,x,y
        xx,yy=x+dx,y+dy
        while role(k,xx,yy)=='ICE' and role(k,xx+dx,yy+dy) not in ('WALL',):
            if role(k,xx+dx,yy+dy)=='UP_WALL' and dy==1:break
            xx+=dx;yy+=dy
        return transit(k,xx,yy)
    entrance_checks=0
    for v in doors.values():
        k=v['gym']
        for entry in m[k]['warps'][:2]:
            x,y=entry['x'],entry['y']
            require(role(k,x,y)=='WARP_CARPET_DOWN','live entry carpet '+k)
            require(role(k,x,y-1)=='FLOOR' and step(k,x,y,0,-1)==(k,x,y-1),'live entry step UP '+k)
            require(step(k,x,y,0,1) is None,'live carpet return DOWN '+k)
            entrance_checks+=1
        w=m[k]['warps'][0];start=(k,w['x'],w['y']);seen={start};q=deque([start]);returned=False
        while q:
            state=q.popleft()
            for dx,dy in directions:
                p=step(*state,dx,dy)
                if p is None:returned=True;continue
                if p not in seen:seen.add(p);q.append(p)
        require(returned and any(y<grids[k][1]//2 for kk,x,y in seen if kk==k),'upper area not reachable '+k)
        if k=='BLACKTHORN_GYM_1F':require(any(kk=='BLACKTHORN_GYM_2F' for kk,x,y in seen),'2F reachable')
    require(stats['ICE']==102 and stats['PIT']==32 and stats['LADDER']==4,'special role count')
    for name,helper in [('engine/johto_ice_path_slide_368f.asm','JohtoGymIsIce396A'),('engine/johto_land_collision_gateway_272.asm','JohtoGymLand396A'),('data/johto_burned_tower/REF348_b1f_runtime.asm','.gymEcruteak396A')]:require(helper in (root/name).read_text(),'live hookup '+name)
    strength_checks=audit_cianwood_strength396c(root,rt,reference)
    from johto_blackthorn_strength_396d import audit as audit_blackthorn
    blackthorn=audit_blackthorn(root,reference)
    return dict(blackthorn=blackthorn,strength_checks=strength_checks,maps=9,roles=sum(stats.values()),routes=len(actual),ice=stats['ICE'],pit=stats['PIT'],ladders=stats['LADDER'],dormant=len(DORMANT),max_warps=32,live_grids=len(grids),entrance_checks=entrance_checks,source_checked=bool(reference))
if __name__=='__main__':print('PASS Gold gyms:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
