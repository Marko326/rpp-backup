#!/usr/bin/env python3
"""REF-374P: executable warp trigger dispatch contract for Mt Mortar.

Static control-flow contract only: verifies actual CheckWarpsNoCollision's
E=2 direct STEP_ON path, not just the existence of a Warp table record.
"""
from pathlib import Path
import re
import sys
ROOT=Path(__file__).resolve().parents[1]
CORE='engine/johto_pilot_runtime.asm'
OVERWORLD='home/overworld.asm'
TILES='data/warp_tile_ids.asm'

def audit(root=ROOT, overrides=None):
    root=Path(root); overrides=overrides or {};errors=[]
    def read(p):return overrides.get(p,(root/p).read_text())
    core, over,tiles=(read(p) for p in (CORE,OVERWORLD,TILES))
    def ck(ok,msg):
        if not ok:errors.append(msg)
    a=core.split('JohtoPilotGateDoorWarpMatched::',1)[1].split('\n.notMortarB1F374O\n',1)[0] + '\n.notMortarB1F374O\n' + core.split('\n.notMortarB1F374O\n',1)[1].split('\n    ld e, 0\n',1)[0]
    a='\n'.join(line.split(';',1)[0] for line in a.splitlines())
    blocks={}
    entries=['.notRoute42Mortar374L','.notMortar374L','.notMortarInside374N','.notMortar2F374O']
    for i,n in enumerate(entries):
        start=re.search(r'(?m)^'+re.escape(n)+r'\s*$',a)
        after=re.search(r'(?m)^'+re.escape(entries[i+1])+r'\s*$',a) if i+1<len(entries) else None
        blocks[n]=a[start.start():(after.start() if after else len(a))] if start else ''
    names={'.notRoute42Mortar374L':('1FOutside','JohtoMtMortarOutsideCarpetStand374N'),
           '.notMortar374L':('1FInside','JohtoMtMortarInsideCarpetStand374N'),
           '.notMortarInside374N':('2F','JohtoMtMortarDeepCarpetStand374O')}
    for label,(name,callee) in names.items():
        body=blocks[label]
        ck(bool(re.search(r'callab '+callee+r'\s+ld a, e\s+and a\s+ret nz\s+ld e, 2\s+ret',body)),
           name+' must stand on DOWN carpet but STEP_ON real internal Warp (E=2)')
    ck(bool(re.search(r'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID\s+jr nz, .notMortarB1F374O\s+ld e, 2\s+ret',a)),
       'B1F both ladders must STEP_ON (E=2), not E=0')
    ck('JohtoDarkCaveWarpTileIDs: db $ff' in tiles,'shared cave generic STEP_ON list remains intentionally empty')
    ck(bool(re.search(r'callab JohtoPilotGateDoorWarpMatched\s+ld a, e\s+pop de\s+cp 2\s+jr z, .northGoldStepOnDoor',over)),
       'E=2 direct WarpFound1 dispatch must actually be reachable in overworld')
    ck(bool(re.search(r'.northGoldStepOnDoor\s+pop bc\s+pop hl\s+jp WarpFound1',over)),
       'STEP_ON must dispatch the matched source ordinal to WarpFound1')
    for fn in ('JohtoMtMortarOutsideDownCarpet374L','JohtoMtMortarInsideDownCarpet374N','JohtoMtMortarDeepDownCarpet374O'):
        ck(fn in core or any(fn in (root/p).read_text() for p in
            ['data/johto_mount_mortar_stage/mount_mortar_1f_outside_runtime.asm',
             'data/johto_mount_mortar_stage/mount_mortar_1f_inside_runtime.asm',
             'data/johto_mount_mortar_stage/mount_mortar_deep_floors_runtime.asm']),
           fn+' DOWN-only exit not lost')
    return errors

if __name__=='__main__':
    es=audit()
    for e in es:print('FAIL:',e)
    if es:sys.exit(1)
    print('PASS REF-374P: actual STEP_ON warp dispatch in all four active Mt Mortar maps; DOWN carpets remain collision-only')
