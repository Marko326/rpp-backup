#!/usr/bin/env python3
"""Original Gold Azalea interiors and live runtime grid audit."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import io,json,os,re
from pathlib import Path
from collections import deque
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps,strict_2bpp,sha
from johto_violet_399a import ROLES
from johto_gold_door_audit import GoldCollisionIndex
from johto_gyms_396a import require,objects,sym
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_azalea_stage')
MAPS=(('CHARCOAL_KILN','CharcoalKiln',136,'house',4,4,0),('AZALEA_MART','AzaleaMart',137,'mart',6,4,0),('KURTS_HOUSE','KurtsHouse',138,'traditional_house',8,4,0))
DOORS=(('AZALEA_TOWN',21,13,5,0),('AZALEA_TOWN',21,5,6,1),('AZALEA_TOWN',9,5,7,0))
SHARED={'mart':('johto_dept_store_stage','JOHTO_DEPT_STORE'),'house':('johto_silver_cave_stage','JOHTO_SILVER_HOUSE'),'traditional_house':('johto_tin_tower_stage','JOHTO_TRADITIONAL_HOUSE')}

def grid(root,rt,dispatch,k,n,i,t,w,h):
    require(re.search(r'cp '+sym(k)+r'\s*\n\s*jp z, \.map'+str(i)+r'\b',dispatch),'live branch '+k)
    m=re.search(r'^\.map'+str(i)+r'\s*\n\s*ld hl, (\w+)\s*\n\s*ld de, \$([0-9a-fA-F]{4})\s*\n\s*scf\s*\n\s*ret',dispatch,re.M)
    require(m and m[1]=='Johto'+n+'RuntimeRoles','live pointer '+k)
    d,e=divmod(int(m[2],16),256);require((d,e)==(2*w,2*h),'live DE width/height '+k)
    require(re.search(r'Johto'+n+r'RuntimeHeader::\s*\n\s*db '+SHARED[t][1]+r'\s*\n\s*db '+str(h)+', '+str(w)+r'\b',rt),'header H,W '+k)
    require(m[1]+':: INCBIN "'+str(STAGE/(n+'.gold_roles.bin'))+'"' in rt,'live INCBIN '+k)
    raw=read_asset(root/STAGE/(n+'.gold_roles.bin'));require(len(raw)==d*e and all(v<len(ROLES) for v in raw),'grid byte count '+k)
    return d,e,tuple(ROLES[v] for v in raw)
def south_trace(code,x,y,direction):
    ops,labels=code;pc=0;a=e=0;z=False;c=False
    # Only instructions on the Azalea execution path are permitted.
    memory={'[wCurLocalMapID]':10,'[wXCoord]':x,'[wYCoord]':y,'[wPlayerDirection]':('DOWN','UP','LEFT','RIGHT').index(direction)}
    values={'PLAYER_DIR_'+d:i for i,d in enumerate(('DOWN','UP','LEFT','RIGHT'))};values.update({'JOHTO_AZALEA_TOWN_LOCAL_ID':10,'D_DOWN':1})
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
            name='AzaleaTown';require(ix.role_at(name,x,y)=='DOOR' and ix.role_at(name,x,y+1)=='FLOOR','Gold door and landing')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==188+j for j,(_,_,i,*_) in enumerate(MAPS)),'active roster')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text();fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();routes=registered_routes(pilot);require(len(routes)==len(set(routes))==835,'global route inventory');expected=set();steps=0;cells=0
    outdoor=(root/'data/johto_south_runtime.asm').read_text();city=objects(outdoor,'JohtoSouthAzaleaTownRuntimeObjects');require(city[:5]==[(10,2,2),(11,2,3),(9,15,0),(7,31,0),(15,10,0)],'old Azalea warp ordinals');require(len(city)==8,'outdoor object count')
    south=(root/'engine/johto_south_portals.asm').read_text()
    # Trace actual southern dispatcher instructions over the entire town, not just selected door cells.
    from johto_warp_field_entry_gate import _asm
    before=_asm(south,'JohtoSouthPortalBeforeStep::','\x00');after=_asm(south,'JohtoSouthPortalAfterStep::','JohtoSouthPortalCollisionExit::');arrival=_asm(south,'JohtoSouthPortalArrivalStep::','JohtoSouthPortalBeforeStep::')
    require('callab JohtoSouthPortalBeforeStep' in pilot and 'callab JohtoSouthPortalAfterStep' in pilot and 'callab JohtoSouthPortalArrivalStep' in pilot,'live southern gateway')
    new_doors={(x,y) for _,x,y,*_ in DOORS};old_doors={(15,9),(31,7)};all_doors=new_doors|old_doors
    for y0 in range(18):
        for x0 in range(40):
            for direction in ('UP','DOWN','LEFT','RIGHT'):
                expect_before=int(direction=='UP' and (x0,y0-1) in all_doors or direction=='LEFT' and x0==3 and y0 in (10,11))
                expect_after=2 if direction=='UP' and (x0,y0) in all_doors else int(direction=='LEFT' and x0==2 and y0 in (10,11))
                require(south_trace(before,x0,y0,direction)==expect_before,'actual south before '+str((x0,y0,direction)))
                require(south_trace(after,x0,y0,direction)==expect_after,'actual south after '+str((x0,y0,direction)))
            require(south_trace(arrival,x0,y0,'UP')==int((x0,y0) in all_doors),'actual south arrival '+str((x0,y0)))
    require(trace_arrival(pilot,vertical,fixed,sym('AZALEA_TOWN'),10,15)==1,'old gym arrival')
    for j,(k,n,i,t,w,h,_) in enumerate(MAPS):
        host,x,y,o,a=DOORS[j];d,e,g=grid(root,rt,dispatch,k,n,i,t,w,h);cells+=d*e
        coll=[tuple(z.strip() for z in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(root/'data'/SHARED[t][0]/(t+'.gold_collision.asm')).read_text(),re.M)]
        blk=read_asset(st/(n+'.gold.blk'));require(tuple(coll[blk[yy//2*w+xx//2]][2*(yy%2)+xx%2] for yy in range(e) for xx in range(d))==g,'live decoded roles '+k)
        require(city[o]==(y,x,a),'outdoor ordinal '+k)
        require(trace_arrival(pilot,vertical,fixed,sym(host),x,y,south=south)==1,'outdoor arrival '+k);require(trace_arrival(pilot,vertical,fixed,sym(host),x,y+1,south=south)==0,'ordinary exterior floor stationary');steps+=1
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
    require(len(expected)==9 and {r for r in routes if set(sym(k) for k,*_ in MAPS).intersection(r.split(','))}==expected,'exact route set')
    return dict(maps=3,roles=cells,routes=len(expected),arrival_checks=steps,source_checked=bool(reference))
if __name__=='__main__':print('PASS Azalea:',audit(reference=os.environ.get('GOLD_SOURCE_ROOT')))
