#!/usr/bin/env python3
"""REF-394A original map bytes, staircase and dynamic elevator source audit.
Source model, not a linked ROM or emulator test.
"""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import json, os, re
from pathlib import Path
from PIL import Image
from johto_rocket_391a import extract_crystal_maps, strict_2bpp, sha, sym, require
from johto_underground_393a import ROLES as BASE, trace_mode
from johto_warp_field_entry_gate import active_ids, registered_routes, trace_arrival
from johto_gold_door_audit import GoldCollisionIndex
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_dept_store_stage')
PREFIX='GOLDENROD_DEPT_STORE_'; ELEV=PREFIX+'ELEVATOR'; B1=PREFIX+'B1F'; CITY='GOLDENROD_CITY'
MAPS=tuple((PREFIX+str(i)+'F',f'GoldenrodDeptStore{i}F',148+i,'mart',8,4,0) for i in range(1,7))+((ELEV,'GoldenrodDeptStoreElevator',155,'mart',2,2,0),)
ROLES=BASE+('WARP_CARPET_LEFT','WARP_CARPET_RIGHT')
FLOORS={188:1,149:3,150:2,151:2,152:2,153:2,154:1}

def trace_resolve(source,source_id,target_id,stored,ordinal,constants):
    """Interpret the actual small resolver, including the validation helper."""
    code=source.split('JohtoDeptResolve394A::',1)[1].split('JohtoDeptElevatorScript394A:',1)[0]
    labels={};ins=[];scope='resolve'
    for raw in code.splitlines():
        line=raw.split(';')[0].strip()
        if not line:continue
        if line.endswith(':'):
            scope=line.rstrip(':');labels[scope]=len(ins);continue
        if line.startswith('.'):
            labels[scope+line]=len(ins);continue
        ins.append((scope,line))
    r={'a':0,'d':source_id,'e':target_id,'[wJohtoDeptElevatorFloor394A]':stored,'[wDestinationWarpID]':ordinal};z=c=False;stack=[];pc=0
    def val(arg):
        if arg in r:return r[arg]
        if arg.endswith(' + 1'):return val(arg[:-4])+1
        return constants[arg] if arg in constants else int(arg)
    for _ in range(100):
        scope,line=ins[pc];pc+=1
        op,_,arg=line.partition(' ')
        if op=='ld':
            a,b=arg.split(', ');r[a]=val(b)
        elif op=='cp':z=r['a']==val(arg);c=r['a']<val(arg)
        elif op in ('jr','jp'):
            f=arg.split(', ');cond=f[0] if len(f)>1 else '';tar=f[-1]
            if {'':True,'z':z,'nz':not z,'c':c,'nc':not c}[cond]:pc=labels[scope+tar if tar.startswith('.') else tar]
        elif op=='call':stack.append(pc);pc=labels[arg]
        elif op=='ret':
            if not {'':True,'z':z,'nz':not z,'c':c,'nc':not c}[arg]:continue
            if stack:pc=stack.pop()
            else:return r['e'],r['[wDestinationWarpID]'],r['[wJohtoDeptElevatorFloor394A]']
        else:raise ValueError(line)
    raise ValueError('resolver did not return')

def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;contract=json.loads((st/'source_contract.json').read_text());maps=contract['maps'];runtime=(st/'runtime.asm').read_text();pilot=(root/'engine/johto_pilot_runtime.asm').read_text()
    require(contract['roles']==list(ROLES),'role encoding')
    if reference:
        gold=Path(reference)/'gold';m,g,a,b,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold')
        e=(gold/'maps/GoldenrodDeptStoreElevator.asm').read_text()
        m[ELEV]['warps']=[dict(x=int(x),y=int(y),target=t,target_ordinal=int(o),role='WARP_CARPET_DOWN') for x,y,t,o in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(-1)',e,re.M)]
        require(json.loads(json.dumps(m))==maps,'independent Gold maps')
        for n,v in b.items():require(read_asset(st/n)==v,'Gold asset '+n)
        floors=[[t,int(o)-1] for o,t in re.findall(r'elevfloor\s+FLOOR_\w+,\s*(\d+),\s*(\w+)',e)]
        require(floors==contract['dynamic_floors'],'Gold dynamic floor table')
        idx=GoldCollisionIndex(gold)
        require(idx.role_at('GoldenrodCity',24,27)=='DOOR' and idx.role_at('GoldenrodCity',24,28)=='FLOOR','city door landing')
        require(re.search(r'warp_event\s+24,\s*27,\s*GOLDENROD_DEPT_STORE_1F,\s*1',(gold/'maps/GoldenrodCity.asm').read_text()),'Gold city warp')
    for n,d in contract['assets'].items():require(sha(read_asset(st/n))==d,'frozen asset '+n)
    require(read_asset(st/'mart.gold_96tiles.bin')==strict_2bpp(Image.open(st/'mart.gold_96tiles.png'),96),'runtime 2bpp')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==i for _,_,i,*_ in MAPS),'stable slot roster')
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();constants={k:int(v) for k,v in re.findall(r'DEF\s+(JOHTO_\w+_LOCAL_ID)\s+EQU\s+(\d+)',fixed)}
    vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    require(trace_arrival(pilot,vert,fixed,sym(CITY),24,27)==1,'city auto-step')
    expected={f'MAP_REGION_JOHTO,{sym(CITY)},5,MAP_REGION_JOHTO,{sym(PREFIX+"1F")}',*(f'MAP_REGION_JOHTO,{sym(B1)},{i},MAP_REGION_JOHTO,{sym(ELEV)}' for i in (1,2))}
    stairs=0;coords=0;directions=0
    # Derive every collision role from original blocks and collision table.
    coll=[tuple(x.strip() for x in v.split(',')) for v in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(st/'mart.gold_collision.asm').read_text(),re.M)]
    for k,n,i,t,w,h,_ in MAPS:
        blk=read_asset(st/(n+'.gold.blk'));grid=[coll[blk[y//2*w+x//2]][2*(y%2)+x%2] for y in range(2*h) for x in range(2*w)]
        require(bytes(ROLES.index(v) for v in grid)==read_asset(st/(n+'.gold_roles.bin')),'role grid '+n);coords+=len(grid)
        warps=list(maps[k]['warps'])
        if i==154:
            from johto_dept_roof_409a import runtime_grid
            grid=runtime_grid(root,'6F')
            warps.append(dict(x=13,y=0,target='GOLDENROD_DEPT_STORE_ROOF',target_ordinal=1,role='STAIRCASE'))
            expected.add(f'MAP_REGION_JOHTO,{sym("GOLDENROD_DEPT_STORE_ROOF")},0,MAP_REGION_JOHTO,{sym(k)}')
        body=runtime.split('Johto'+n+'RuntimeObjects::',1)[1].split('Johto'+n+'RuntimeRoles::',1)[0]
        actual=[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',body)]
        want=[(v['y'],v['x'],5 if v['target']==CITY else 3 if k==ELEV else v['target_ordinal']-1) for v in warps];require(actual==want,'object Warp order '+n)
        for j,v in enumerate(warps):
            x,y,role=v['x'],v['y'],v['role'];require(grid[y*2*w+x]==role,'source role '+n)
            expected.add(f'MAP_REGION_JOHTO,{sym(k)},{j},MAP_REGION_JOHTO,{sym(v["target"])}')
            require(trace_arrival(pilot,vert,fixed,sym(k),x,y)==int(role=='STAIRCASE'),'stair arrival '+n)
            if role=='STAIRCASE':require(grid[(y+1)*2*w+x]=='FLOOR','safe down step '+n);stairs+=1
        for y in range(2*h):
            for x in range(2*w):
                for d in ('UP','DOWN','LEFT','RIGHT'):
                    stair=any(v['x']==x and v['y']==y and v['role']=='STAIRCASE' for v in warps)
                    require(trace_mode(runtime,'JohtoDeptMode394A',k,x,y,d)==(2 if stair else 1),'exact warp mode')
                    carpet=any(v['x']==x and v['y']==y and v['role']=='WARP_CARPET_DOWN' for v in warps)
                    require(trace_mode(runtime,'JohtoDeptCarpet394A',k,x,y,d)==int(carpet and d=='DOWN'),'exact carpet')
                    directions+=1
    routes=registered_routes(pilot);interior={sym(k) for k,*_ in MAPS};require(len(routes)==len(set(routes))==835 and {r for r in routes if interior.intersection(r.split(','))}==expected and len(expected)==25,'route set')
    require(stairs==17,'17 stairs including roof')
    for i in range(256):
        target=i if i in FLOORS else 149
        for ordinal in (0,1):require(trace_resolve(runtime,155,149,i,ordinal,constants)==(target,FLOORS[target],i),'dynamic destination')
    for i in FLOORS:require(trace_resolve(runtime,i,155,0,0,constants)==(155,0,i),'record entering floor')
    require('callab JohtoDeptResolve394A' in pilot and 'ld [wDestinationWarpID], a' in runtime,'live resolver wiring')
    require('wJohtoDeptElevatorFloor394A::\n\tds 1' in (root/'wram.asm').read_text(),'single reused byte')
    return dict(maps=7,routes=25,roles=coords,stairs=stairs,direction_cases=directions,resolver_cases=519)
if __name__=='__main__':print('PASS Goldenrod Dept Store:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
