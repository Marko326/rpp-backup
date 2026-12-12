#!/usr/bin/env python3
"""Gold Radio Tower geometry, open shutter, and live source wiring (not emulation)."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import os,re,json
from pathlib import Path
from collections import defaultdict,Counter
from PIL import Image
from johto_rocket_391a import ROLES,extract_crystal_maps,strict_2bpp,sha,bfs,sym,require
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_gold_door_audit import GoldCollisionIndex
ROOT=Path(__file__).resolve().parents[1];STAGE=Path('data/johto_radio_stage')
MAPS=tuple((f'RADIO_TOWER_{i}F',f'RadioTower{i}F',178+i,'radio_tower',9,4,0) for i in range(1,6))
CHANGES=[(14,2,0x2a),(14,4,1)];CITY='GOLDENROD_CITY';OUT=(CITY,5,16);PASS={'FLOOR','STAIRCASE','WARP_CARPET_DOWN'}
def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;c=json.loads((st/'source_contract.json').read_text());maps=c['maps'];runtime=(st/'runtime.asm').read_text();pilot=(root/'engine/johto_pilot_runtime.asm').read_text()
    if reference:
        gold=Path(reference)/'gold';m,g,a,b,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold');require(json.loads(json.dumps(m))==maps,'Gold map contract')
        for n,v in b.items():require(read_asset(st/n)==v,'Gold asset '+n)
        for x,y,v in CHANGES:require(re.search(rf'changeblock\s+{x},\s*{y},\s*\${v:02x}',(gold/'maps/RadioTower3F.asm').read_text()),'Gold shutter callback')
        idx=GoldCollisionIndex(gold);require(idx.role_at('GoldenrodCity',5,15)=='DOOR' and idx.role_at('GoldenrodCity',5,16)=='FLOOR','Gold city door')
        require(re.search(r'warp_event\s+5,\s*15,\s*RADIO_TOWER_1F,\s*1',(gold/'maps/GoldenrodCity.asm').read_text()),'Gold city ordinal')
    require(c['roles']==list(ROLES) and c['changes']==[list(x) for x in CHANGES],'role/callback contract')
    for n,d in c['assets'].items():require(sha(read_asset(st/n))==d,'asset drift '+n)
    require(read_asset(st/'radio_tower.gold_96tiles.bin')==strict_2bpp(Image.open(st/'radio_tower.gold_96tiles.png'),96),'runtime 2bpp')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and all(ids.get(i)==i-39 for k,n,i,*_ in MAPS),'active slots')
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text();vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    require(trace_arrival(pilot,vert,fixed,sym(CITY),5,15)==1,'city emergence')
    obj=lambda s:[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',s)]
    cityobj=(root/'data/johto_south_runtime.asm').read_text().split('JohtoSouthGoldenrodCityRuntimeObjects::',1)[1].split('JohtoSouthScript::',1)[0]
    require(obj(cityobj)[:6]==[(1,19,2),(27,15,0),(15,5,0),(5,9,7),(29,11,4),(27,24,0)],'city ordinals')
    portal=(root/'engine/johto_south_portals.asm').read_text();geo=(root/'engine/johto_south_geometry.asm').read_text()
    require('cp 15\n    jp z, .door' in portal and 'cp 16\n    jp z, .allow' in portal and 'db JOHTO_GOLDENROD_CITY_LOCAL_ID, 5, 15' not in geo,'city door gate')
    coll=[tuple(p.strip() for p in r.split(',')) for r in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(st/'radio_tower.gold_collision.asm').read_text(),re.M)]
    expected={f'MAP_REGION_JOHTO,{sym(CITY)},2,MAP_REGION_JOHTO,{sym(MAPS[0][0])}'};active={};cells=set()
    for k,n,i,t,w,h,_ in MAPS:
        blocks=bytearray(read_asset(st/(n+'.gold.blk')))
        if i==181:
            for x,y,v in CHANGES:blocks[y//2*w+x//2]=v
            require(read_asset(st/(n+'.runtime.blk'))==blocks,'open shutter')
        grid=[coll[blocks[y//2*w+x//2]][y%2*2+x%2] for y in range(8) for x in range(18)];require(bytes(ROLES.index(v) for v in grid)==read_asset(st/(n+('.runtime_roles.bin' if i==181 else '.gold_roles.bin'))),'grid '+n)
        cells.update((k,x,y) for y in range(8) for x in range(18) if grid[y*18+x] in PASS)
        warps=maps[k]['warps'];body=runtime.split('Johto'+n+'RuntimeObjects::',1)[1].split('Johto'+n+'RuntimeRoles::',1)[0];require(obj(body)==[(v['y'],v['x'],2 if v['target']==CITY else v['target_ordinal']-1) for v in warps],'object ordinals '+n)
        coords=[]
        for j,v in enumerate(warps):
            x,y=v['x'],v['y'];role=grid[y*18+x];require(role==v['role'] and trace_arrival(pilot,vert,fixed,sym(k),x,y)==int(role=='STAIRCASE'),'arrival '+n)
            if role=='STAIRCASE':require(y+1<8 and grid[(y+1)*18+x]=='FLOOR','safe staircase south landing '+n)
            tar=v['target'];expected.add(f'MAP_REGION_JOHTO,{sym(k)},{j},MAP_REGION_JOHTO,{sym(tar)}')
            if tar==CITY:dest=OUT;require(role=='WARP_CARPET_DOWN','carpet')
            else:
                d=maps[tar]['warps'][v['target_ordinal']-1];dest=(tar,d['x'],d['y']+1);require(d['target']==k and d['target_ordinal']==j+1 and role==d['role']=='STAIRCASE','stairs reciprocal');coords.append((x,y))
            active[k,x,y]=(role,dest)
        for yy in range(8):
            for xx in range(18):require(trace_arrival(pilot,vert,fixed,sym(k),xx,yy)==int((xx,yy) in coords),'exact arrival dispatch '+str((k,xx,yy)))
        mode=runtime.split(f'\n.mode{i}\n',1)[1].split('\n    ret\n',1)[0];require([(int(x),int(y)) for x,y in re.findall(r'ld a, \[wXCoord\]\s+cp (\d+)\s+jr nz, [^\n]+\s+ld a, \[wYCoord\]\s+cp (\d+)\s+jp z, \.warp',mode)]==coords,'mode '+n)
    rr=registered_routes(pilot);interior={sym(k) for k,*_ in MAPS};require(len(rr)==len(set(rr))==835 and {r for r in rr if interior.intersection(r.split(','))}==expected and len(expected)==15,'route inventory')
    graph=defaultdict(set);graph[OUT].add((MAPS[0][0],2,7))
    for cell in cells:
        k,x,y=cell
        if active.get(cell,('',None))[0]=='WARP_CARPET_DOWN':graph[cell].add(OUT)
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nxt=(k,x+dx,y+dy)
            if nxt not in cells:continue
            role,dst=active.get(nxt,('',None));graph[cell].add(dst if role=='STAIRCASE' else nxt)
    seen=bfs(graph,[OUT]);rev=defaultdict(set)
    for a,bs in graph.items():
        for b in bs:rev[b].add(a)
    require(seen<=bfs(rev,[OUT]),'no model trap');require(all(any(v[0]==k for v in seen) for k,*_ in MAPS),'all five floors reachable');require(all((k,x,y+int(role=='STAIRCASE')) in seen for (k,x,y),(role,_) in active.items()),'all arrivals reachable')
    return dict(maps=5,routes=15,reachable=len(seen)-1,not_reached=len(cells-seen))
if __name__=='__main__':print('PASS Radio Tower:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
