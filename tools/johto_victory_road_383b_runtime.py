#!/usr/bin/env python3
"""Audit the active Victory Road runtime and authorized Route23 exit."""
from pathlib import Path
import argparse, os, re
from johto_victory_road_383a_stage import audit as source_audit, STAGE, require
from johto_warp_field_entry_gate import registered_routes
ROOT=Path(__file__).resolve().parents[1]

def lines(text, label, end):
    return [line.split(';',1)[0].strip() for line in text.split(label+'::',1)[1].split(end,1)[0].splitlines() if line.split(';',1)[0].strip()]

def audit(root=ROOT, reference=None):
    root=Path(root); c=source_audit(root,reference); stage=root/STAGE
    orig=(stage/'VictoryRoad.gold.blk').read_bytes(); runtime=(stage/'VictoryRoad.runtime.blk').read_bytes()
    require(len(runtime)==360 and runtime==orig,'restored north block mismatch')
    atlas=(root/'gfx/blocksets/johto_dark_cave_violet_gold.bst').read_bytes()
    original=(stage/'VictoryRoad.gold_roles.bin').read_bytes(); g=(stage/'VictoryRoad.runtime_roles.bin').read_bytes(); m=(stage/'VictoryRoad.runtime_move_masks.bin').read_bytes()
    require(len(g)==len(m)==1440 and g==original,'restored north role mismatch')
    if reference:
        rows=[tuple(x.strip() for x in row.split(',')) for row in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(Path(reference)/'gold/data/tilesets/cave_collision.asm').read_text(),re.M)]
        names=c['role_encoding']; require(bytes(names.index(rows[runtime[y//2*10+x//2]][y%2*2+x%2]) for y in range(72) for x in range(20))==g,'independent runtime collision mismatch')
    def cell(x,y):return g[y*20+x] if 0<=x<20 and 0<=y<72 else 0
    hops=[]
    for y in range(72):
        for x in range(20):
            a=cell(x,y); value=m[y*20+x]
            for d,dx,dy in [(1,1,0),(2,-1,0),(4,0,1),(8,0,-1)]:
                b=cell(x+dx,y+dy); hop=(a,d) in ((3,4),(4,2),(5,1)) and b==0 and cell(x+2*dx,y+2*dy)==1
                blocked=a in (0,7,9) or b in (0,9) or (a,d)==(2,8) or (b,d) in ((2,4),(3,8),(4,1),(5,2))
                if (x,y,d) in ((13,6,8),(13,5,4)):blocked=False
                require(bool(value & (d<<4))==hop and bool(value&d)==(not blocked and not hop),'movement mask mismatch')
                if hop:hops.append((x,y,d))
    require(len(hops)==16 and m[113]==4 and m[133]&8,'ledge count / north exit standability')
    for x,y,d in ((12,5,1),(14,5,2),(13,4,4)):
        require(not m[y*20+x]&d,'north exit approach open')
    asm=(stage/'victory_road_runtime.asm').read_text(); ws=c['editions']['gold']['warps']
    expected=['db $1d','db 10']+[f'db {w["y"]}, {w["x"]}, {w["ordinal"]-1}, JOHTO_REGISTERED_WARP_SELECTOR' for w in ws]+['db 0','db 0']
    require(lines(asm,'JohtoVictoryRoadObjects383B','ASSERT @')==expected,'runtime objects / north exit')
    modes=asm.split('JohtoVictoryRoadWarpModes383B:',1)[1].split('JohtoVictoryRoadWarpRows383B::',1)[0]
    require([l.split(';')[0].strip() for l in modes.splitlines() if l.split(';')[0].strip()]==[f'db {w["y"]}, {w["x"]}, {1 if i==0 else 2}' for i,w in enumerate(ws[:8])]+['db 5, 13, 3','db $ff'],'warp policy: receive-only or closed exit')
    rows=lines(asm,'JohtoVictoryRoadWarpRows383B','ASSERT @')
    expected=[f'db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, {i}, MAP_REGION_JOHTO, '+('JOHTO_VICTORY_ROAD_GATE_LOCAL_ID' if i==0 else 'JOHTO_VICTORY_ROAD_LOCAL_ID') for i in range(8)]+[f'db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, {i}, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID' for i in (4,5)]
    expected += ['db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 9, MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID']+[f'db MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID, {i}, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID' for i in (2,3)]
    require(rows==expected,'candidate registered routes include prohibited exit')
    require(lines(asm,'JohtoVictoryRoadRuntimeHeader383B','ASSERT @')==['db JOHTO_DARK_CAVE','db 36, 10','dw JohtoVictoryRoadBlocks383B','dw JohtoVictoryRoadText383B','dw JohtoVictoryRoadScript383B','db 0','dw JohtoVictoryRoadObjects383B'],'runtime header mismatch')
    for label,asset,n in [('Blocks','VictoryRoad.runtime.blk',360),('Roles','VictoryRoad.runtime_roles.bin',1440),('MoveMasks','VictoryRoad.runtime_move_masks.bin',1440)]:
        require(lines(asm,f'JohtoVictoryRoad{label}383B','ASSERT @')==[f'INCBIN "{STAGE}/{asset}"'] and f'ASSERT @ - JohtoVictoryRoad{label}383B == {n}' in asm,'runtime INCBIN mismatch')
    gate=(root/'data/johto_route26_stage/route26_roles.asm').read_text()
    require(lines(gate,'JohtoRoute26GateClosedExits381B','db $ff')==['db 7, 17','db 7, 18'],'existing gate closure changed')
    policy=(root/'data/johto_route26_stage/route26_policy.asm').read_text()
    require(policy.count('call JohtoRoute26GateExternalExit381B')==2,'gate source/target collision guard missing')
    live=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    gate_id='JOHTO_VICTORY_ROAD_GATE_LOCAL_ID'
    require([row for row in live if row.split(',')[1]==gate_id]==[f'MAP_REGION_JOHTO,{gate_id},{i},MAP_REGION_JOHTO,JOHTO_ROUTE_26_LOCAL_ID' for i in (2,3)]+[f'MAP_REGION_JOHTO,{gate_id},{i},MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_LOCAL_ID' for i in (4,5)]+[f'MAP_REGION_JOHTO,{gate_id},{i},MAP_REGION_JOHTO,JOHTO_ROUTE_28_LOCAL_ID' for i in (6,7)],'live gate routing mismatch')
    main=(root/'main.asm').read_text(); require('SECTION "Johto Gold Victory Road candidate 383B", ROMX, BANK[$56]\nJohtoVictoryRoadCandidateStart383B::\nINCLUDE "data/johto_victory_road_stage/victory_road_runtime.asm"' in main,'candidate ROMX bank mismatch')
    return len(hops)

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--root',type=Path,default=ROOT); p.add_argument('--reference-root',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT')); args=p.parse_args()
    if not __debug__:p.exit(1,'[FAIL] optimized Python not supported\n')
    try:hops=audit(args.root,args.reference_root)
    except (OSError,ValueError,KeyError,IndexError) as exc:p.exit(1,f'[FAIL] {exc}\n')
    print(f'[PASS] restored Route23 exit, {hops} directed hops, 10 objects, 13 registered routes; Gate east closed; west Route28 open')
if __name__=='__main__':main()
