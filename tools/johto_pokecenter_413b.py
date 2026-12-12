#!/usr/bin/env python3
"""Execute the small 413B LR35902 role/return helpers and verify their linked data.
This is a source test, not an emulator or an RGBDS build.
"""
import os,re,json
from pathlib import Path
from johto_pokecenter_413a import ROOT,STAGE,MAPS,PARENTS,audit as preflight,require
from johto_warp_field_entry_gate import registered_routes,warp_objects,active_ids,trace_arrival

# Independent expected outdoor identities, in the same order as the original 1F list.
ANCHORS=('OLIVINE_CITY','CIANWOOD_CITY','MAHOGANY_TOWN','BLACKTHORN_CITY','ROUTE_32','CHERRYGROVE','VIOLET_CITY','AZALEA_TOWN','GOLDENROD_CITY','ECRUTEAK_CITY','SILVER_CAVE_OUTSIDE','ROUTE_23')
PARENT_SYMBOLS=('OLIVINE_POKECENTER_1F','CIANWOOD_POKECENTER_1F','MAHOGANY_POKECENTER_1F','BLACKTHORN_POKECENTER_1F','ROUTE_32_POKECENTER_1F','CHERRYGROVE_POKECENTER_1F','VIOLET_POKECENTER_1F','AZALEA_POKECENTER_1F','GOLDENROD_POKECENTER_1F','ECRUTEAK_POKECENTER_1F','SILVER_CAVE_POKECENTER_1F','INDIGO_PLATEAU_POKECENTER_1F')
def symbol(n):return 'JOHTO_'+n+'_LOCAL_ID'

def cpu(root=ROOT,test=False):
    root=Path(root);stage=root/STAGE; text=(stage/'runtime.asm').read_text()
    constants={k:int(v) for k,v in re.findall(r'DEF (JOHTO_\w+_LOCAL_ID) EQU (\d+)',(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text())}
    vals={**constants,'MAP_REGION_JOHTO':1,'JOHTO_RUNTIME_MAP_HANDLE':252,'D_UP':64,'D_DOWN':128,'PLAYER_DIR_RIGHT':1,'PLAYER_DIR_LEFT':2,'PLAYER_DIR_DOWN':4,'PLAYER_DIR_UP':8}
    mem={};addr=0x4000
    def put(name,raw):
        nonlocal addr
        vals[name]=addr;mem.update({addr+i:v for i,v in enumerate(raw)});addr+=len(raw)
    table=text.split('JohtoCenterParentTable413::',1)[1].split('JohtoCenterParentTableEnd413::',1)[0]
    put('JohtoCenterParentTable413',[vals[v] for row in re.findall(r'(?m)^\s*db (\w+), (\w+)',table) for v in row])
    for name in MAPS:put('Johto'+name+'Roles413',(stage/f'{name}.gold.roles.bin').read_bytes())
    text='JohtoCenterFindAnchor413:\n'+text.split('JohtoCenterFindAnchor413:',1)[1]
    ins=[];labels={};scope=''; enabled=True
    for raw in text.splitlines():
        line=raw.split(';',1)[0].strip()
        if not line:continue
        if line.startswith('IF '):enabled=test;continue
        if line=='ENDC':enabled=True;continue
        if not enabled:continue
        if line.startswith('.') and ' ' not in line:labels[scope+line.rstrip(':')]=len(ins);continue
        if line.endswith(':'):scope=line.rstrip(':');labels[scope]=len(ins);continue
        ins.append((scope,line))
    def execute(entry,mid=240,x=0,y=0,direction=0,source=0,e=0,variables=None):
        r=dict.fromkeys('abcdehl',0);r['d']=source;r['e']=e;z=c=False;stack=[];pc=labels[entry]
        v={'wCurLocalMapID':mid,'wXCoord':x,'wYCoord':y,'wPlayerDirection':direction,'wLastMap':252,'wLastRegion':1,'wLastLocalMapID':255,'wCurRegion':1,'wDestinationWarpID':0}
        if variables:v.update(variables)
        def get(a):
            if a in r:return r[a]
            if a in ('hl','de','bc'):return r[a[0]]*256+r[a[1]]
            if a=='[hl]':return mem[get('hl')]
            if a.startswith('['):return v[a[1:-1]]
            if ' + ' in a:return sum(get(p) for p in a.split(' + '))
            if a in vals:return vals[a]
            return int(a.replace('$','0x'),0)
        def setreg(a,n):
            if a.startswith('['):v[a[1:-1]]=n&255
            elif a in ('hl','de','bc'):r[a[0]]=(n>>8)&255;r[a[1]]=n&255
            else:r[a]=n&255
        def cond(k):return {'z':z,'nz':not z,'c':c,'nc':not c}[k]
        for _ in range(1000):
            sc,line=ins[pc];pc+=1;op,*tail=line.split(' ',1);args=[a.strip() for a in tail[0].split(',')] if tail else []
            if op=='ld':setreg(args[0],get(args[1]))
            elif op=='cp':n=get(args[0]);z=r['a']==n;c=r['a']<n
            elif op=='and':r['a']&=get(args[0]);z=r['a']==0;c=False
            elif op in ('inc','dec'):
                setreg(args[0],get(args[0])+(1 if op=='inc' else -1))
                if args[0] not in ('hl','de','bc'):z=get(args[0])==0
            elif op=='add' and args[0]=='hl':n=get('hl')+get(args[1]);c=n>65535;setreg('hl',n)
            elif op in ('jp','jr'):
                if len(args)==1 or cond(args[0]):
                    target=args[-1]
                    if target=='SoftReset':return None,v
                    pc=labels[sc+target if target.startswith('.') else target]
            elif op=='call':stack.append(pc);pc=labels[args[0]]
            elif op=='ret':
                if not args or cond(args[0]):
                    if not stack:return r['e'],v
                    pc=stack.pop()
            else:raise AssertionError('unsupported instruction '+line)
        raise AssertionError('helper did not return')
    return execute,vals

def audit(root=ROOT,reference=None):
    root=Path(root);p=root/STAGE;res=preflight(root,reference)
    require((res['active_maps'],res['registered_routes'])==(244,835),'runtime roster')
    asm=(p/'runtime.asm').read_text(); pilot=(root/'engine/johto_pilot_runtime.asm').read_text(); slots=active_ids((root/'data/johto_stable_id_slots.asm').read_text());routes=registered_routes(pilot)
    require(len(set(routes))==835 and set(slots)==set(range(244)),'unique roster/routes')
    hall=symbol('POKECENTER_2F');fam={symbol(m[0]) for m in MAPS.values()};row=lambda a,i,b:f'MAP_REGION_JOHTO,{a},{i},MAP_REGION_JOHTO,{b}'
    expected={row(symbol(n),2,hall) for n in PARENT_SYMBOLS}
    for i,n in enumerate(('TRADE_CENTER','COLOSSEUM','TIME_CAPSULE'),1):expected|={row(hall,i,symbol(n)),row(symbol(n),0,hall),row(symbol(n),1,hall)}
    require({r for r in routes if fam.intersection(r.split(','))}==expected,'exact 21 static routes')
    require('callab JohtoCenterReturn413\n    ret' in pilot and 'callab JohtoCenterRemember413' in pilot,'dynamic route hooks')
    for file,body in [('data/johto_header_descriptors.asm','Header'),('data/johto_pilot_runtime_assets.asm','Blocks'),('data/johto_pilot_source_resources.asm','Blocks')]:
        txt=(root/file).read_text()
        for name in MAPS:require(f'dw Johto{name}Runtime{body}\n    db BANK(Johto{name}Runtime{body})' in txt,'descriptor '+file+' '+name)
    for name,(n,ts,mid,w,h) in MAPS.items():
        expected_objects=[(0,7,2),(5,0,0),(9,0,0),(13,2,0)] if mid==240 else [(4,7,mid-240),(5,7,mid-240)]
        require(warp_objects(asm,'Johto'+name+'RuntimeObjects')==expected_objects,'objects '+name)
    parents=(root/'engine/johto_shared_pokecenter.asm').read_text()
    require(parents.count('db 7, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #3 upstairs')==10,'ten shared center stairs')
    # Full arrival dispatcher must not apply a different legacy profile.
    ids_source=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text()
    vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    for name in PARENT_SYMBOLS+('POKECENTER_2F',):
        if name=='SILVER_CAVE_POKECENTER_1F':continue # separate native role lookup below
        y=13 if name=='INDIGO_PLATEAU_POKECENTER_1F' else 7
        require(trace_arrival(pilot,vertical,ids_source,symbol(name),0,y)==0,'live ladder arrival '+name)
    for x,y in ((5,0),(9,0),(13,2)):
        require(trace_arrival(pilot,vertical,ids_source,hall,x,y)==1,'live room door arrival')
    # Silver dispatch is banked and the generic tracer does not interpret its
    # role reader. Verify actual live dispatch, role and exact leaf policy.
    silver=root/'data/johto_silver_cave_stage'
    silver_asm=(silver/'REF385B_runtime.asm').read_text()
    require((silver/'SilverCavePokecenter1F.gold_roles.bin').read_bytes()[70]==4,'Silver ladder role')
    require('cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID\n    jp c, JohtoSilverOutside385CArrival' in silver_asm,'Silver parent arrival dispatch')
    require('call JohtoSilverOutside385CRole\n    ld e, 0\n    cp 11\n    jr z, .step\n    cp 10\n    ret nz' in silver_asm,'Silver ladder no step')
    require('callab JohtoSilver385BArrival\n    ret' in pilot,'Silver arrival gateway')
    # The stock door step fallback only recognizes explicitly listed tilesets.
    doors=(root/'engine/overworld/doors.asm').read_text().split('DoorTileIDPointers:',1)[1].split('db $FF',1)[0]
    require(not re.search(r'\bJOHTO_(?:POKECENTER|INDIGO_PLATEAU|CENTER_LINK_ROOM)\b',doors),'native ladders must not fall into stock door step')
    require('callab JohtoCenterStairApproach413\n    ld a, e\n    and a\n    ret nz' in pilot,'live ladder collision override')
    require('callab JohtoPilotGateDoorApproachAllowed\n    ld a, e\n    and a\n    jp nz, .noCollision' in (root/'home/overworld.asm').read_text(),'ladder exit must bypass old masks')
    cases=0;returns=0;ladder_edges=0
    for test in (False,True):
        run,vals=cpu(root,test)
        for name,(n,ts,mid,w,h) in MAPS.items():
            w*=2;h*=2;roles=(p/f'{name}.gold.roles.bin').read_bytes()
            for y in range(h):
                for x in range(w):
                    for d,dx,dy in ((1,1,0),(2,-1,0),(4,0,1),(8,0,-1)):
                        nx,ny=x+dx,y+dy;role=roles[ny*w+nx] if 0<=nx<w and 0<=ny<h else 0
                        exp=0 if role in (1,5,6) or test and role==4 and d==8 else 1
                        require(run('JohtoCenterLand413',mid,x,y,d)[0]==exp,f'land {name} {x},{y} {d} TEST={test}');cases+=1
                        exp=2 if mid==240 and ((x,y)==(0,7) or test and d==8 and (x,y) in ((5,0),(9,0),(13,2))) else 1
                        require(run('JohtoCenterMode413',mid,x,y,d)[0]==exp,'mode');cases+=1
                        exp=int(mid!=240 and y==7 and x in (4,5) and d==4)
                        require(run('JohtoCenterCarpet413',mid,x,y,d)[0]==exp,'carpet');cases+=1
            for x,y,d in ((255,0,1),(0,255,4),(w,0,2),(0,h,8),(0,0,0)):
                require(run('JohtoCenterLand413',mid,x,y,d)[0]==1,'invalid coordinate/direction');cases+=1
        for name,anchor in zip(PARENT_SYMBOLS,ANCHORS):
            mid=vals[symbol(name)];aid=vals[symbol(anchor)];y=13 if mid==215 else 7
            # Exhaust all parent coordinates/directions; only four original
            # entry/exit edges may bypass the ordinary collision decision.
            for yy in range(y+1):
                for xx in range(18 if mid==215 else 10):
                    for dd in (1,2,4,8):
                        exp=int((xx,yy,dd) in ((0,y-1,4),(1,y,2),(0,y,8),(0,y,1)))
                        require(run('JohtoCenterStairApproach413',mid,xx,yy,dd)[0]==exp,'exact ladder edge')
                        ladder_edges+=1
            require(run('JohtoCenterParentMode413',mid,0,y)[0]==2,'stair mode');require(run('JohtoCenterArrival413',mid,0,y)[0]==0,'parent ladder must stay')
            _,v=run('JohtoCenterRemember413',source=mid,variables={'wLastMap':0,'wLastRegion':0,'wLastLocalMapID':0})
            require((v['wLastMap'],v['wLastRegion'],v['wLastLocalMapID'])==(252,1,aid),'saved origin')
            for room in (241,242,243):
                _,vv=run('JohtoCenterRemember413',source=room,variables=v);require(vv['wLastLocalMapID']==aid,'room overwrote origin')
                e,vv=run('JohtoCenterReturn413',variables=vv);require(e==252 and vv['wCurLocalMapID']==mid and vv['wDestinationWarpID']==2,'return exact parent');returns+=1
            require(run('JohtoCenterLocation413',e=240,variables=v)[0]==mid,'geographic identity')
        require(run('JohtoCenterReturn413')[0] is None,'invalid anchor must not choose a city')
        require(run('JohtoCenterArrival413',240,0,7)[0]==0,'hall ladder must stay')
        for x,y in ((5,0),(9,0),(13,2)):require(run('JohtoCenterArrival413',240,x,y)[0]==128,'hall door arrival')
    return {'maps':244,'static_routes':835,'dynamic_return_handlers':1,'movement_cases':cases,'return_cases':returns,'ladder_edge_cases':ladder_edges,'ROM_built':False}
if __name__=='__main__':print('PASS',json.dumps(audit(reference=os.environ.get('RPP_GOLD_ROOT') or os.environ.get('GOLD_SOURCE_ROOT'))))
