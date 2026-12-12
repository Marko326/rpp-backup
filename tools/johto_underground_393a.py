#!/usr/bin/env python3
"""Gold four-map Underground: original assets, callback-open preview, exact direction policy.
Source/model only: not ROM emulation or proof of linked capacity.
"""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import os,re,json
from collections import defaultdict
from pathlib import Path
from PIL import Image
from johto_rocket_391a import ROLES as BASE,extract_crystal_maps,strict_2bpp,sha,bfs,sym,require
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_gold_door_audit import GoldCollisionIndex
ROOT=Path(__file__).resolve().parents[1]; STAGE=Path('data/johto_goldenrod_underground_stage')
ROLES=BASE+('WARP_CARPET_UP',)
MAPS=(('GOLDENROD_UNDERGROUND','GoldenrodUnderground',186,'gate',15,18,0),('GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES','GoldenrodUndergroundSwitchRoomEntrances',187,'elite_four_room',15,18,0),('GOLDENROD_DEPT_STORE_B1F','GoldenrodDeptStoreB1F',188,'underground',10,9,0),('GOLDENROD_UNDERGROUND_WAREHOUSE','GoldenrodUndergroundWarehouse',189,'underground',10,9,0))
CHANGES={187:[(16,6,0x2d),(10,6,0x2d),(2,6,0x2d),(2,10,0x2d),(10,10,0x2d),(16,10,0x2d),(12,6,0x2a),(12,8,0x2d),(6,6,0x2a),(6,8,0x2d),(12,10,0x2a),(12,12,0x2d),(6,10,0x2a),(6,12,0x2d),(18,10,0x2a),(18,12,0x2d)],188:[(16,4,0x0d),(10,8,0x0d)]}
CITY='GOLDENROD_CITY'; SWITCH=MAPS[1][0]; ELEVATOR='GOLDENROD_DEPT_STORE_ELEVATOR'; OUT={14:(CITY,9,6),15:(CITY,11,30)}
DIRECTIONS={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
PASS={'FLOOR','LADDER','DOOR','WARP_CARPET_DOWN','WARP_CARPET_UP'}

def trace_mode(source,label,k,x,y,direction):
    """Execute the restricted actual coordinate dispatch (no assumed branch fallthrough)."""
    code=source.split(label+'::',1)[1].split('\nJohto',1)[0]
    ins=[]; labels={}
    for raw in code.splitlines():
        line=raw.split(';')[0].strip()
        if not line:continue
        if line.startswith('.'):labels[line]=len(ins);continue
        ins.append(line)
    a=None;e=None;z=False;pc=0
    mem={'[wCurLocalMapID]':sym(k),'[wXCoord]':str(x),'[wYCoord]':str(y),'[wPlayerDirection]':'PLAYER_DIR_'+direction}
    for _ in range(150):
        line=ins[pc];pc+=1
        if line.startswith('ld a, '):a=mem[line[6:]]
        elif line.startswith('ld e, '):e=int(line[6:])
        elif line.startswith('cp '):z=a==line[3:]
        elif line=='and a':z=a=='0'
        elif line=='ret' or line=='ret nz' and not z:return e
        elif line=='ret z' and z:return e
        elif line in ('ret nz','ret z'):pass
        elif line.startswith(('jr ','jp ')):
            if ', ' not in line[3:]:pc=labels[line[3:]];continue
            cond,tar=line[3:].split(', ');require(cond in ('z','nz'),'trace unsupported branch');
            if z==(cond=='z'):pc=labels[tar]
        else:raise ValueError('unsupported dispatch '+line)
    raise ValueError('dispatch did not return')

def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());maps=c['maps'];runtime=(st/'runtime.asm').read_text();pilot=(root/'engine/johto_pilot_runtime.asm').read_text()
    require(c['roles']==list(ROLES) and c['changes']=={str(k):[list(x) for x in v] for k,v in CHANGES.items()},'role/callback contract')
    if reference:
        gold=Path(reference)/'gold';m,g,a,b,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(m))==maps,'Gold map contract')
        for n,v in b.items():require(read_asset(st/n)==v,'Gold asset '+n)
        switch=(gold/'maps/GoldenrodUndergroundSwitchRoomEntrances.asm').read_text();opens=[]
        for row in re.findall(r'^\s*ugdoor_def\s+([^;\n]+)',switch,re.M):
            values=[int(s.strip().replace('$','0x'),0) for s in row.split(',')]
            opens.extend((values[i],values[i+1],values[i+3]) for i in range(0,len(values),4))
        require(opens==CHANGES[187],'Gold 11 switch door callbacks')
        main=(gold/'maps/GoldenrodUnderground.asm').read_text();require(re.search(r'changeblock\s+18,\s*6,\s*\$2e',main),'Gold key door open tile')
        b1=(gold/'maps/GoldenrodDeptStoreB1F.asm').read_text()
        for x,y,v in CHANGES[188]:require(re.search(rf'changeblock\s+{x},\s*{y},\s*\${v:02x}',b1),'Gold B1F callback')
        idx=GoldCollisionIndex(gold)
        for x,y in [(9,5),(11,29)]:require(idx.role_at('GoldenrodCity',x,y)=='DOOR' and idx.role_at('GoldenrodCity',x,y+1)=='FLOOR','Gold city door and landing')
        city=(gold/'maps/GoldenrodCity.asm').read_text()
        for x,y,j in [(9,5,8),(11,29,5)]:require(re.search(rf'warp_event\s+{x},\s*{y},\s*{SWITCH},\s*{j}',city),'Gold city warp')
    for n,d in c['assets'].items():require(sha(read_asset(st/n))==d,'asset drift '+n)
    for t in ('gate','elite_four_room','underground'):
        require(read_asset(st/(t+'.gold_96tiles.bin'))==strict_2bpp(Image.open(st/(t+'.gold_96tiles.png')),96),'runtime 2bpp '+t)
    for t,folder in [('elite_four_room','johto_league_stage'),('underground','johto_rocket_stage')]:
        for suffix in ('.gold_96tiles.bin','.gold_metatiles.bin','.gold_palette_map.asm','.gold_collision.asm'):
            require(read_asset(st/(t+suffix))==read_asset(root/'data'/folder/(t+suffix)),'shared resource '+t+suffix)
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==i-41 for k,n,i,*_ in MAPS),'active slots')
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    for x,y,step in [(9,5,1),(11,29,1),(5,15,1)]:require(trace_arrival(pilot,vert,fixed,sym(CITY),x,y)==step,'city arrival '+str((x,y)))
    obj=lambda s:[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',s)]
    cityobj=(root/'data/johto_south_runtime.asm').read_text().split('JohtoSouthGoldenrodCityRuntimeObjects::',1)[1].split('JohtoSouthScript::',1)[0]
    require(obj(cityobj)[:6]==[(1,19,2),(27,15,0),(15,5,0),(5,9,7),(29,11,4),(27,24,0)],'preserve old city ordinals')
    require('cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID\n    jp z, .arm380D' in (root/'engine/overworld/clear_variables.asm').read_text(),'shared elite atlas must bypass League scene')
    expected={f'MAP_REGION_JOHTO,{sym(CITY)},{j},MAP_REGION_JOHTO,{sym(SWITCH)}' for j in (3,4)};active={};cells={};all_cells=set();disabled=set();directions=0
    for k,n,i,t,w,h,_ in MAPS:
        blocks=bytearray(read_asset(st/(n+'.gold.blk')))
        for x,y,v in CHANGES.get(i,[]):blocks[y//2*w+x//2]=v
        if i in CHANGES:require(read_asset(st/(n+'.runtime.blk'))==blocks,'runtime callback '+n)
        if i==186:require(blocks[3*w+9]==0x2e,'original key door unlocked block')
        coll=[tuple(p.strip() for p in r.split(',')) for r in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(st/(t+'.gold_collision.asm')).read_text(),re.M)]
        grid=[coll[blocks[y//2*w+x//2]][y%2*2+x%2] for y in range(h*2) for x in range(w*2)];require(bytes(ROLES.index(v) for v in grid)==read_asset(st/(n+('.runtime_roles.bin' if i in CHANGES else '.gold_roles.bin'))),'grid '+n)
        require(max(v for z in set(blocks) for v in read_asset(st/(t+'.gold_metatiles.bin'))[z*16:z*16+16])<96,'runtime atlas window')
        cells.update({(k,x,y):grid[y*w*2+x] for y in range(h*2) for x in range(w*2) if grid[y*w*2+x] in PASS});all_cells.update((k,x,y) for y in range(h*2) for x in range(w*2))
        warps=maps[k]['warps'];body=runtime.split('Johto'+n+'RuntimeObjects::',1)[1].split('Johto'+n+'RuntimeRoles::',1)[0];require(obj(body)==[(v['y'],v['x'],{14:3,15:4}[v['target_ordinal']] if v['target']==CITY else v['target_ordinal']-1) for v in warps],'warp ordinals '+n)
        for j,v in enumerate(warps):
            x,y=v['x'],v['y'];role=grid[y*w*2+x];tar=v['target'];require(role==v['role'],'original role '+n)
            step=trace_arrival(pilot,vert,fixed,sym(k),x,y);require(step==(1 if role=='DOOR' else 0),'arrival '+str((k,x,y)))
            if tar==ELEVATOR:require(role=='WARP_CARPET_UP','active elevator');disabled.add((k,x,y));expected.add(f'MAP_REGION_JOHTO,{sym(k)},{j},MAP_REGION_JOHTO,{sym(tar)}');continue
            expected.add(f'MAP_REGION_JOHTO,{sym(k)},{j},MAP_REGION_JOHTO,{sym(tar)}')
            if tar==CITY:dest=OUT[v['target_ordinal']]
            else:
                d=maps[tar]['warps'][v['target_ordinal']-1];require(d['target']==k,'reverse destination '+n);dest=(tar,d['x'],d['y']+(d['role']=='DOOR'))
            active[k,x,y]=(role,dest)
        # Full coordinate x direction test of actual ASM warp mode and carpet code.
        for y in range(h*2):
            for x in range(w*2):
                role,_=active.get((k,x,y),('',None))
                for direction in DIRECTIONS:
                    require(trace_mode(runtime,'JohtoUndergroundMode393A',k,x,y,direction)==(2 if role=='LADDER' or role=='DOOR' and direction=='UP' else 1),'mode '+str((k,x,y,direction)))
                    require(trace_mode(runtime,'JohtoUndergroundCarpet393A',k,x,y,direction)==int(role=='WARP_CARPET_DOWN' and direction=='DOWN' or (k,x,y) in disabled and direction=='UP'),'carpet '+str((k,x,y,direction)))
                    directions+=1
    rr=registered_routes(pilot);interior={sym(k) for k,*_ in MAPS};require(len(rr)==len(set(rr))==835 and {r for r in rr if interior.intersection(r.split(','))}==expected and len(expected)==23,'route inventory')
    require(disabled=={(MAPS[2][0],9,4),(MAPS[2][0],10,4)} and disabled<=set(cells),'elevator must be accessible')
    land=runtime.split('JohtoUndergroundLand393A::',1)[1].split('JohtoUndergroundMode393A::',1)[0]
    require(re.search(r'cp 4 ; LADDER\s+jr z, \.allowed\s+cp 14 ; DOWN carpet\s+jr z, \.allowed\s+cp 32 ; UP carpet at B1F elevator\s+jr z, \.allowed\s+cp 11 ; DOOR, only from south\s+jr nz, \.blocked\s+ld a, \[wPlayerDirection\]\s+cp PLAYER_DIR_UP\s+jr nz, \.blocked',land),'land role/direction fence')
    graph=defaultdict(set)
    for ordinal,indoor in [(14,7),(15,4)]:
        d=maps[SWITCH]['warps'][indoor];graph[OUT[ordinal]].add((SWITCH,d['x'],d['y']))
    for cell,role in cells.items():
        k,x,y=cell
        if role=='WARP_CARPET_DOWN':graph[cell].add(active[cell][1])
        for direction,(dx,dy) in DIRECTIONS.items():
            nxt=(k,x+dx,y+dy)
            if nxt not in cells or cells[nxt]=='DOOR' and direction!='UP':continue
            rr,dst=active.get(nxt,('',None));graph[cell].add(dst if rr in ('LADDER','DOOR') else nxt)
    seen=bfs(graph,list(OUT.values()));rev=defaultdict(set)
    for a,bs in graph.items():
        for b in bs:rev[b].add(a)
    require(seen<=bfs(rev,list(OUT.values())),'no model-reachable trap')
    for k,*_ in MAPS:require(any(v[0]==k for v in seen),'all four maps reachable')
    require(all(dest in seen for _,dest in active.values()),'all destinations reachable')
    return dict(maps=4,routes=23,reachable=len(seen)-2,not_reached=len(set(cells)-seen),direction_cases=directions)

if __name__=='__main__':print('PASS Goldenrod Underground:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
