#!/usr/bin/env python3
"""Gold port/ship source audit, not a ROM or sailing-story test."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import io,json,os,re
from pathlib import Path
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps,strict_2bpp,sha
from johto_underground_393a import trace_mode
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_gold_door_audit import GoldCollisionIndex
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_fast_ship_stage')
MAPS=(('OLIVINE_PORT','OlivinePort',60,'port',10,18,10),('OLIVINE_PORT_PASSAGE','OlivinePortPassage',61,'underground',10,9,0),('VERMILION_PORT','VermilionPort',207,'port',10,18,10),('FAST_SHIP_1F','FastShip1F',208,'lighthouse',16,9,0),('FAST_SHIP_CABINS_NNW_NNE_NE','FastShipCabins_NNW_NNE_NE',209,'lighthouse',4,16,0),('FAST_SHIP_CABINS_SW_SSW_NW','FastShipCabins_SW_SSW_NW',210,'lighthouse',4,16,0),('FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN','FastShipCabins_SE_SSE_CaptainsCabin',211,'lighthouse',5,17,0),('FAST_SHIP_B1F','FastShipB1F',212,'lighthouse',16,8,0),('VERMILION_PORT_PASSAGE','VermilionPortPassage',213,'underground',10,9,0))
ROLES=('FLOOR','WALL','WATER','WATER_21','LADDER','STAIRCASE','WARP_CARPET_UP','WARP_CARPET_DOWN','BOOKSHELF','PC')
def sym(k):return 'JOHTO_'+k+'_LOCAL_ID'
def require(ok,message):
    if not ok:raise AssertionError(message)
# Keep original Gold warp objects in the source contract, but never install
# the three external Vermilion exits as live map coordinates.
DORMANT={('VERMILION_PORT',1),('VERMILION_PORT_PASSAGE',0),('VERMILION_PORT_PASSAGE',1)}
def audit(root=ROOT,reference=None):
    root=Path(root);stage=root/STAGE;c=json.loads((stage/'source_contract.json').read_text());maps=c['maps'];runtime=(stage/'runtime.asm').read_text();pilot=(root/'engine/johto_pilot_runtime.asm').read_text();ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();vertical=(root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    require(c['roles']==list(ROLES),'role codec');require(len(ids)==244 and all(ids[i]==156+j for j,(k,n,i,*_) in enumerate(MAPS)),'active slots')
    if reference:
        gold=Path(reference)/'gold';m,g,a,b,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');w=m['FAST_SHIP_1F']['warps'];require(re.search(r'warp_event\s+25,\s*1,\s*FAST_SHIP_1F,\s*-1',(gold/'maps/FastShip1F.asm').read_text()),'original dynamic exit');w.insert(0,dict(x=25,y=1,target='FAST_SHIP_1F',target_ordinal=-1,role=g['FAST_SHIP_1F'][57]));require(json.loads(json.dumps(m))==maps,'independent map source')
        for name,raw in b.items():
            dest=stage/name
            if name.startswith('lighthouse.'):dest=root/'data/johto_lighthouse_stage'/name
            if name.startswith('underground.'):dest=root/'data/johto_rocket_stage'/name
            if name.endswith('.png'):require(strict_2bpp(Image.open(dest),96)==strict_2bpp(Image.open(io.BytesIO(raw)),96),'atlas '+name)
            else:require(read_asset(dest)==raw,'original bytes '+name)
        idx=GoldCollisionIndex(gold)
        for x in (19,20):require(idx.role_at('OlivineCity',x,27)=='WARP_CARPET_DOWN' and idx.role_at('OlivineCity',x,26)=='FLOOR','city entrance role')
    for name,digest in c['assets'].items():require(sha(read_asset(stage/name))==digest,'hash '+name)
    require(read_asset(stage/'port.gold_96tiles.bin')==strict_2bpp(Image.open(stage/'port.gold_96tiles.png'),96),'runtime port graphics')
    expected={'MAP_REGION_JOHTO,JOHTO_OLIVINE_CITY_LOCAL_ID,2,MAP_REGION_JOHTO,JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID','MAP_REGION_JOHTO,JOHTO_OLIVINE_CITY_LOCAL_ID,3,MAP_REGION_JOHTO,JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID'}
    stairs=coords=cases=0
    for k,n,i,t,w,h,border in MAPS:
        src=stage if t=='port' else root/'data'/('johto_lighthouse_stage' if t=='lighthouse' else 'johto_rocket_stage');coll=[tuple(x.strip() for x in v.split(',')) for v in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(src/(t+'.gold_collision.asm')).read_text(),re.M)];blk=read_asset(stage/(n+'.gold.blk'));grid=[coll[blk[y//2*w+x//2]][2*(y%2)+x%2] for y in range(2*h) for x in range(2*w)];require(bytes(ROLES.index(v) for v in grid)==read_asset(stage/(n+'.gold_roles.bin')),'role grid '+n);coords+=len(grid)
        warps=maps[k]['warps'];actual=[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',runtime.split('Johto'+n+'RuntimeObjects::',1)[1].split('Johto'+n+'RuntimeRoles::',1)[0])];want=[];byxy={}
        for j,v in enumerate(warps):
            x,y,role=v['x'],v['y'],v['role'];target=v['target'];ordinal=v['target_ordinal']-1;tr='JOHTO';targetsym=sym(target)
            if target=='OLIVINE_CITY':ordinal=2+j
            if target=='VERMILION_CITY':ordinal=3;tr='KANTO';targetsym='VERMILION_FERRY_DOCK'
            if k=='FAST_SHIP_1F' and j==0:ordinal=1;targetsym=sym('OLIVINE_PORT')
            require(grid[y*2*w+x]==role,'original warp role')
            if (k,j) in DORMANT:
                want.append((255,255,ordinal));continue
            want.append((y,x,ordinal));expected.add(f'MAP_REGION_JOHTO,{sym(k)},{j},MAP_REGION_{tr},{targetsym}');byxy[x,y]=role;require(grid[y*2*w+x]==role,'warp role')
            step=1 if role=='STAIRCASE' else 2 if t=='port' and role=='WARP_CARPET_DOWN' else 0
            require(trace_arrival(pilot,vertical,fixed,sym(k),x,y)==step,'arrival '+n+str((x,y)))
            if step:require(grid[(y+(1 if step==1 else -1))*2*w+x]=='FLOOR','safe arrival '+n);stairs+=step==1
        require(actual==want,'warp objects '+n)
        for y in range(2*h):
            for x in range(2*w):
                role=byxy.get((x,y))
                for d in ('UP','DOWN','LEFT','RIGHT'):
                    require(trace_mode(runtime,'JohtoShipMode395A',k,x,y,d)==(2 if role in ('LADDER','STAIRCASE') else 1),'mode '+n)
                    require(trace_mode(runtime,'JohtoShipCarpet395A',k,x,y,d)==int(role=='WARP_CARPET_'+d),'carpet '+n);cases+=1
    rr=registered_routes(pilot);symbols={sym(k) for k,*_ in MAPS};require(len(rr)==len(set(rr))==835 and {r for r in rr if symbols.intersection(r.split(','))}==expected and len(expected)==41,'route inventory')
    # Live source and object ordinal must fix the exit to Olivine #2, with
    # no saved destination or dynamic resolution left in the actual call path.
    require('MAP_REGION_JOHTO,JOHTO_FAST_SHIP_1F_LOCAL_ID,0,MAP_REGION_JOHTO,JOHTO_OLIVINE_PORT_LOCAL_ID' in rr,'fixed return')
    require('db 1, 25, 1, JOHTO_REGISTERED_WARP_SELECTOR' in runtime,'Olivine destination ordinal')
    require('JohtoShipResolve395A' not in pilot+runtime and 'wJohtoShipDestination395A' not in (root/'wram.asm').read_text(),'no dynamic destination or save field')
    # Original RBY ferry layout restored, no fourth warp or preview block.
    dock=(root/'data/mapObjects/VermilionFerryDock.asm').read_text()
    require(re.search(r'db \$3 ; warps\s+db \$0, \$5, \$9, VERMILION_CITY\s+db \$0, \$6, \$a, VERMILION_CITY\s+db \$5, \$6, \$0, INSIDE_FERRY',dock),'old dock objects')
    require('dw VermilionFerryBlocks,' in (root/'data/mapHeaders/VermilionFerryDock.asm').read_text() and 'VermilionAquaDock' not in (root/'main.asm').read_text() and not (root/'maps/VermilionAquaDock395A.blk').exists(),'old dock blocks')
    # No registered route between the isolated Vermilion pair and any other
    # map, including Kanto. No route from any new map to Kanto.
    isolated={sym('VERMILION_PORT'),sym('VERMILION_PORT_PASSAGE')}
    for row in rr:
        sr,src,ordinal,tr,dst=row.split(',')
        if src in isolated or dst in isolated:require(src in isolated and dst in isolated and sr==tr=='MAP_REGION_JOHTO','isolated port leak '+row)
        if src in symbols or dst in symbols:require(sr==tr=='MAP_REGION_JOHTO','cross-region ship route '+row)
    require(stairs==10,'stair total')
    return dict(maps=9,routes=41,roles=coords,stairs=stairs,direction_cases=cases,dormant_warps=3)
if __name__=='__main__':print('PASS Fast Ship:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
