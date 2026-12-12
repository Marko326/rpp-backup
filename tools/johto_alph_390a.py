#!/usr/bin/env python3
"""Gold Alph source and unsolved puzzle runtime audit; static, not emulation."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import os, re, json
from pathlib import Path
from collections import deque
from io import BytesIO
from PIL import Image
from johto_lighthouse_389a import ROLES, sym, require
from johto_route27_380a_stage import extract_crystal_maps, strict_2bpp, sha
from johto_warp_field_entry_gate import active_ids, registered_routes, trace_arrival
from johto_gold_door_audit import GoldCollisionIndex
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_alph_stage')
MAPS=tuple(('RUINS_OF_ALPH_'+k,'RuinsOfAlph'+n,108+i,t,w,h,0) for i,(k,n,t,w,h) in enumerate([('RESEARCH_CENTER','ResearchCenter','facility',4,4),('KABUTO_CHAMBER','KabutoChamber','ruins_of_alph',4,5),('OMANYTE_CHAMBER','OmanyteChamber','ruins_of_alph',4,5),('AERODACTYL_CHAMBER','AerodactylChamber','ruins_of_alph',4,5),('HO_OH_CHAMBER','HoOhChamber','ruins_of_alph',4,5),('INNER_CHAMBER','InnerChamber','ruins_of_alph',10,14)]))
OUTSIDE='JOHTO_RUINS_OF_ALPH_LOCAL_ID'
def audit(root=ROOT,reference=None):
    root=Path(root); stage=root/STAGE; c=json.loads((stage/'source_contract.json').read_text()); maps=c['maps']; ext=c['outside']; runtime=(stage/'runtime.asm').read_text(); pilot=(root/'engine/johto_pilot_runtime.asm').read_text()
    if reference:
        gold=Path(reference)/'gold'; m,g,a,b,_=extract_crystal_maps(gold,MAPS,ROLES,edition='gold'); require(json.loads(json.dumps(m))==maps,'Gold map contract')
        for n,v in b.items(): require(read_asset(stage/n)==v,'Gold asset '+n)
        events=re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',(gold/'maps/RuinsOfAlphOutside.asm').read_text(),re.M)
        require(ext==[[int(x),int(y),k,int(o)] for x,y,k,o in events[:6]],'outside Gold warps')
        idx=GoldCollisionIndex(gold)
        for x,y,k,o in ext:
            require(idx.role_at('RuinsOfAlphOutside',x,y) in ('CAVE','DOOR'),'outside entrance role')
            require(idx.role_at('RuinsOfAlphOutside',x,y+1)==('HOP_DOWN' if k.endswith('HO_OH_CHAMBER') else 'FLOOR'),'outside return role')
        for k,n,i,*_ in MAPS[1:5]:
            script=(gold/'maps'/f'{n}.asm').read_text(); require('changeblock 2, 2, $01' in script and 'changeblock 4, 2, $02' in script,'unsolved callback')
    for n,d in c['assets'].items(): require(sha(read_asset(stage/n))==d,'asset drift '+n)
    for t in ('facility','ruins_of_alph'):
        require(read_asset(stage/(t+'.gold_96tiles.bin'))==strict_2bpp(Image.open(stage/(t+'.gold_96tiles.png')),96),'runtime 2bpp '+t)
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text()); require(len(ids)==244 and all(ids.get(i)==i+22 for k,n,i,*_ in MAPS),'active slots')
    expected=set(); external=(root/'data/johto_ruins_south_runtime.asm').read_text().split('JohtoPilotAlphOutsideRuntimeObjects::',1)[1]; obj=lambda s:[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',s)]
    require(obj(external)[5:]==[(y,x,o-1) for x,y,k,o in ext],'outside object mapping')
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text(); vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text()
    for j,(x,y,k,o) in enumerate(ext):
        expected.add(f'MAP_REGION_JOHTO,{OUTSIDE},{j+5},MAP_REGION_JOHTO,{sym(k)}'); require(trace_arrival(pilot,vert,fixed,OUTSIDE,x,y)==1,'outdoor step')
    counts={}
    for k,n,i,t,w,h,_ in MAPS:
        raw=read_asset(stage/(n+'.gold.blk')); puzzle=109<=i<=112; blocks=read_asset(stage/(n+'.runtime.blk')) if puzzle else raw; roles=read_asset(stage/(n+('.runtime_roles.bin' if puzzle else '.gold_roles.bin'))); require(len(blocks)==w*h and len(roles)==w*h*4,'dims '+n)
        if puzzle:
            require(raw[5:7]==b'\x18\x19' and blocks==raw[:5]+b'\x01\x02'+raw[7:],'unsolved layout '+n)
        coll=[tuple(p.strip() for p in r.split(',')) for r in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(stage/(t+'.gold_collision.asm')).read_text(),re.M)]
        grid=[coll[blocks[y//2*w+x//2]][y%2*2+x%2] for y in range(h*2) for x in range(w*2)]; require([ROLES[v] for v in roles]==grid,'runtime collision '+n)
        body=runtime.split('Johto'+n+'RuntimeObjects::',1)[1].split('Johto'+n+'RuntimeRoles::',1)[0]; warps=maps[k]['warps']; require(obj(body)==[(v['y'],v['x'],v['target_ordinal']-1+(5 if v['target']=='RUINS_OF_ALPH_OUTSIDE' else 0)) for v in warps],'warp objects '+n)
        for j,v in enumerate(warps):
            x,y=v['x'],v['y']; role=grid[y*w*2+x]
            if v['target']=='RUINS_OF_ALPH_OUTSIDE':
                expected.add(f'MAP_REGION_JOHTO,{sym(k)},{j},MAP_REGION_JOHTO,{OUTSIDE}'); require(role in ('LADDER','WARP_CARPET_DOWN'),'active role '+n)
                require(trace_arrival(pilot,vert,fixed,sym(k),x,y)==0,'stationary arrival '+n)
            else: require(role=='FLOOR','dormant branch '+n)
        # All legal cells are connected to at least one exterior exit; no puzzle fall is needed.
        walk={(x,y) for y in range(2*h) for x in range(2*w) if grid[y*w*2+x] in ('FLOOR','LADDER','WARP_CARPET_DOWN')}; exits={(v['x'],v['y']) for v in warps if v['target']=='RUINS_OF_ALPH_OUTSIDE'}; seen=set(exits); q=deque(exits)
        while q:
            x,y=q.popleft()
            for p in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if p in walk and p not in seen: seen.add(p); q.append(p)
        require(seen==walk,'isolated walkable cells '+n); counts[n]=len(seen)
    rr=registered_routes(pilot); require(len(rr)==len(set(rr))==835,'total routes'); interior={sym(k) for k,*_ in MAPS}
    require(len(expected)==17,'Gold routes')
    plan=json.loads((root/'data/johto_alph_crystal_preflight/contract.json').read_text())
    added={f"MAP_REGION_JOHTO,{sym(a['from'])},{a['source_index']},MAP_REGION_JOHTO,{sym(a['target'])}" for a in plan['routes'] if a['trigger_policy']!='ARRIVAL_ONLY'}
    require({r for r in rr if interior.intersection(r.split(','))}==expected|{r for r in added if interior.intersection(r.split(','))},'Alph active route set')
    return counts
if __name__=='__main__': print('PASS Alph 6 maps, 17 directional routes, 16 dormant puzzle branches:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
