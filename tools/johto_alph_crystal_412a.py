#!/usr/bin/env python3
"""REF-412A: deterministic preflight of four puzzle states and hidden-room routes.
No linked assets, active IDs, save flags, or runtime hooks are changed.
"""
from __future__ import annotations
try:
    from tools.johto_png_assets import read_asset, write_asset, source_path
except ImportError:
    from johto_png_assets import read_asset, write_asset, source_path
import argparse
from collections import Counter, deque
import json, os
from pathlib import Path
from johto_alph_crystal_409e import (ROOT, STAGE, GOLD_STAGE, FAMILIES, BASE_PREFIX,
    ROLE_NAMES, candidates, collisions, roles, require, digest, json_bytes, audit as audit409)
from johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects
from johto_alph_390a import ROLES as GOLD_ROLES

OUT = Path('data/johto_alph_crystal_preflight')
PUZZLE_ROLES = ROLE_NAMES + ('CAVE',)
STATES = ('closed_unsolved', 'open_unsolved', 'closed_solved', 'open_solved')

def reachable(grid, w, h, start, target, terminal):
    """No traversing a pit or exit on the way to another exit."""
    seen={start}; queue=deque([start])
    while queue:
        x,y=queue.popleft()
        if (x,y)==target: return True
        if (x,y) in terminal and (x,y)!=start: continue
        for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if 0<=nx<w and 0<=ny<h and grid[ny*w+nx]!='WALL' and (nx,ny) not in seen:
                seen.add((nx,ny));queue.append((nx,ny))
    return False

def make(root):
    stage=root/STAGE
    prior=json.loads((stage/'contract.json').read_text())
    sources={k:read_asset(stage/k) for k in prior['assets'] if k.startswith('source/')}
    original=sources['source/PuzzleChamber.blk']; coll=collisions(sources['source/ItemRoom.collision.asm'])
    # Pack one atlas across all four state combinations. Gold art wins by exact pixel and tag.
    states={}
    for name in STATES:
        b=bytearray(original)
        if name.startswith('closed'): b[2]=0x2e
        if name.endswith('unsolved'): b[5:7]=b'\x01\x02'
        states[name]=bytes(b)
    for ext in ('metatiles.bin','collision.asm','palette.asm'):
        sources['source/PuzzleStates.'+ext]=sources['source/ItemRoom.'+ext]
    sources['source/PuzzleStates.blk']=b''.join(states.values())
    packed, reviews, _, _=candidates(root,sources, [('PuzzleStates','ruins_of_alph',4,20)], PUZZLE_ROLES)
    outputs={k.removeprefix('candidate/'):v for k,v in packed.items() if not k.endswith(('.blk','.roles.bin'))}
    state_reviews={}
    for name,b in states.items():
        grid=roles(b,4,5,coll)
        require(grid[4]==('CAVE' if name.startswith('open') else 'WALL'), 'wall state role')
        require([grid[3*8+x] for x in (3,4)]==(['FLOOR']*2 if name.endswith('unsolved') else ['PIT']*2),'puzzle state independence')
        if name.startswith('open'):
            terminal={(3,3),(4,3)} if name.endswith('_solved') else set()
            require(all(reachable(grid,8,10,(x,9),(4,1),terminal) for x in (3,4)), 'hidden door unreachable without fall')
        outputs[name+'.blk']=b
        outputs[name+'.roles.bin']=bytes(PUZZLE_ROLES.index(x) for x in grid)
        state_reviews[name]={'wall':b[2],'floor_blocks':list(b[5:7]),'collision_counts':dict(Counter(grid))}
    records=json.loads(sources['source/events.json'])
    fixed=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    require(set(fixed.values())==set(range(232)) or (set(fixed)==set(range(244)) and set(fixed.values())==set(range(244)) and all(fixed[i]==i for i in range(232,240))),'REF-411 active slots drift or proposed IDs already occupied')
    if set(fixed.values())==set(range(232)):
        require(not set(range(232,240))&set(fixed),'proposed IDs already occupied')
    idmap={BASE_PREFIX+'INNER_CHAMBER':113}
    maps=[]
    for i,(name,symbol,_) in enumerate(FAMILIES):
        idmap[BASE_PREFIX+symbol+'_CHAMBER']=109+i
        for j,kind in enumerate(('ITEM_ROOM','WORD_ROOM')):
            key=BASE_PREFIX+symbol+'_'+kind; mid=232+i*2+j; idmap[key]=mid
            rec=records[key]; layout=rec['layout']; w=rec['width_blocks']*2;h=rec['height_blocks']*2
            grid=[ROLE_NAMES[v] for v in read_asset(stage/'candidate'/f'{layout}.roles.bin')]
            require(len(grid)==w*h,'room role dimensions')
            # Independent exits: all arrivals can reach every legal exit without another PIT.
            arrivals=[(v['x'],v['y']) for v in rec['warps'][:2]]
            exits=[(v['x'],v['y']) for v in rec['warps'] if grid[v['y']*w+v['x']] in ('PIT','WARP_CARPET_DOWN')]
            require(all(reachable(grid,w,h,a,t,set(exits)) for a in arrivals for t in exits),'blocked room escape '+key)
            for x,y in exits:
                if grid[y*w+x]=='WARP_CARPET_DOWN':
                    require(grid[(y-1)*w+x]=='FLOOR' and all(reachable(grid,w,h,a,(x,y-1),set(exits)) for a in arrivals),'no DOWN carpet approach '+key)
            maps.append({'symbol':key,'proposed_id':mid,'proposed_slot':mid,'layout':layout,'width_blocks':w//2,'height_blocks':h//2,'arrivals':[list(x) for x in arrivals], 'exits':[list(x) for x in exits]})
    inner=records[BASE_PREFIX+'INNER_CHAMBER']
    obj=warp_objects((root/GOLD_STAGE/'runtime.asm').read_text(),'JohtoRuinsOfAlphInnerChamberRuntimeObjects')
    require([(x,y) for x,y,_ in obj]==[(v['x'],v['y']) for v in inner['warps']],'existing inner-chamber ordinal drift')
    innergrid=[GOLD_ROLES[v] for v in read_asset(root/GOLD_STAGE/'RuinsOfAlphInnerChamber.gold_roles.bin')]
    routes=[]
    for r in prior['routes']:
        role=r['role']; trigger={'CONDITIONAL_HIDDEN_WALL':'UP_STEP_IF_OPEN','WARP_CARPET_DOWN':'DOWN_ONLY','PIT':'STEP_IN_FALL','FLOOR':'ARRIVAL_ONLY'}[role]
        target_xy=r['target_xy']; entry=list(target_xy)
        if role=='WARP_CARPET_DOWN':
            # Original cave event at (4,0): RPP must land one cell inside, not on the warp.
            entry=[4,1]
            require(roles(states['open_unsolved'],4,5,coll)[entry[1]*8+entry[0]]=='FLOOR','unsafe puzzle return')
        if role=='PIT' and r['target']==BASE_PREFIX+'INNER_CHAMBER':
            x,y=target_xy; require(innergrid[y*20+x]=='FLOOR','unsafe inner landing')
            require(reachable(innergrid,20,28,(x,y),(10,13),{(10,13)}),'no inner exit')
        routes.append({**r,'source_id':idmap[r['from']],'source_index':r['source_ordinal']-1,
                       'target_id':idmap[r['target']],'target_index':r['target_ordinal']-1,
                       'trigger_policy':trigger,'proposed_arrival_xy':entry})
    require(Counter(r['trigger_policy'] for r in routes)=={'UP_STEP_IF_OPEN':4,'DOWN_ONLY':8,'STEP_IN_FALL':12,'ARRIVAL_ONLY':8},'trigger counts')
    require(len({(r['source_id'],r['source_index']) for r in routes})==32,'duplicate source ordinals')
    # 6 independently packed tilesets, grouped into two candidate banks. Reserve room for code.
    # Per layout: 1536 gfx + 1024 metatile + 96-byte conservative palette budget;
    # add actual block/grid lengths and per-map headers/objects allowance below.
    groups={'$6C':['PuzzleStates','ItemRoom','KabutoWordRoom'],'$6D':['OmanyteWordRoom','AerodactylWordRoom','HoOhWordRoom']}
    banks={}
    for bank,layouts in groups.items():
        amount=0
        for layout in layouts:
            amount+=1536+1024+96
            if layout=='PuzzleStates': amount+=4*(20+80)
            else:
                amount+=len(read_asset(stage/'candidate'/f'{layout}.blk'))+len(read_asset(stage/'candidate'/f'{layout}.roles.bin'))
        amount+=512 # header/object budget; not linked measurement
        require(amount+2048<=16384,'candidate bank budget exceeds reserve')
        banks[bank]={'layouts':layouts,'estimated_data_bytes':amount,'reserved_code_bytes':2048,'remaining_after_reserve':16384-amount-2048}
    require(len(registered_routes((root/'engine/johto_pilot_runtime.asm').read_text()))==835,'live route count drift')
    contract={'status':'PREFLIGHT_NOT_LINKED','base':'REF-411','active_maps':232,'active_routes':790,'proposed_maps':240,'proposed_routes_if_all_triggers_registered':814,
              'proposed_maps_detail':maps,'routes':routes,'puzzle_states':state_reviews,'puzzle_atlas':reviews['PuzzleStates'],'puzzle_role_encoding':PUZZLE_ROLES,
              'bank_budget':banks,'assets':{k:digest(v) for k,v in sorted(outputs.items())}}
    return outputs,contract

def verify_reference(reference):
    """Source evidence for arrival-only FLOOR vs PIT and directional carpet."""
    p=Path(reference)/'crystal/engine/overworld'
    text=(p/'tile_events.asm').read_text(); ev=(p/'events.asm').read_text()
    block=text.split('CheckWarpCollision::',1)[1].split('CheckDirectionalWarp::',1)[0]
    require('cp COLL_PIT' in block and 'cp HI_NYBBLE_WARPS' in block and 'COLL_FLOOR' not in block,'original warp collision semantics')
    require('cp COLL_WARP_CARPET_DOWN' in text.split('CheckDirectionalWarp::',1)[1].split('CheckWarpFacingDown:',1)[0],'original carpet semantics')
    home=(Path(reference)/'crystal/home/map.asm').read_text()
    dest=home.split('GetDestinationWarpNumber::',1)[1].split('.GetDestinationWarpNumber:',1)[0]
    require('farcall CheckWarpCollision' in dest and 'ret nc' in dest,'original warp collision gate')
    require('call CheckPitTile' in ev and 'ld a, PLAYEREVENT_FALL' in ev,'original PIT event semantics')

def audit(root=ROOT, reference=None):
    root=Path(root); audit409(root,reference)
    if reference: verify_reference(reference)
    files,contract=make(root); out=root/OUT
    require(read_asset(out/'contract.json')==json_bytes(contract),'412A preflight contract drift')
    require({p.name for p in out.iterdir()}=={source_path(out/k).name for k in files}|{'contract.json'},'412A unexpected files')
    for k,v in files.items(): require(read_asset(out/k)==v,'412A asset drift '+k)
    for folder in ('data','engine','color','home','maps','scripts'):
        for path in (root/folder).rglob('*.asm'):
            require(str(OUT) not in path.read_text(errors='replace'),'unreviewed 412A live reference '+str(path))
    require(str(OUT) not in (root/'main.asm').read_text(),'unreviewed 412A main link')
    return contract

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--reference',default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));p.add_argument('--write',action='store_true');args=p.parse_args()
    if args.write:
        files,c=make(ROOT); out=ROOT/OUT;out.mkdir(exist_ok=True)
        for k,v in files.items(): write_asset(out/k, v)
        write_asset(out/'contract.json', json_bytes(c))
    c=audit(ROOT,args.reference);print('PASS REF-412A: 4 puzzle states,',c['puzzle_atlas']['compact_tiles'],'/96 tiles; 8 proposed IDs, 24 triggers + 8 arrival-only; historical preflight resources isolated')

if __name__=='__main__': main()
