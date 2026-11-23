#!/usr/bin/env python3
"""REF-374L: 1F Outside R2 source/warp/role/static-safe activation audit.

This is STATIC ONLY: no RGBDS ROM build, gameplay timing or hardware acceptance.
The REF-374K source-byte contract remains unchanged and separately audited.
"""
from __future__ import annotations
import argparse
from collections import deque
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def audit(root:Path=ROOT, gold_root:Path|None=None,
          overrides:dict[str,str|bytes]|None=None)->list[str]:
    overrides=overrides or {}
    errors=[]
    def ck(test,msg):
        if not test: errors.append(msg)
    def data(path):
        if path in overrides:
            b=overrides[path]
            return b if isinstance(b,bytes) else b.encode('utf-8')
        return (root/path).read_bytes()
    def read(path):return data(path).decode('utf-8')
    try:
        c=json.loads(read('data/johto_mount_mortar_stage/REF374K_mortar_gold_contract.json'))
        runtime=read('data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm')
        core=read('engine/johto_pilot_runtime.asm')
        route=read('data/johto_east_runtime_300.asm')
        symbol=read('data/johto_stable_id_slots.asm')
        header=read('data/johto_header_descriptors.asm')
        resources=read('data/johto_pilot_runtime_assets.asm')
        source=read('data/johto_pilot_source_resources.asm')
        collision=read('engine/johto_land_collision_gateway_272.asm')
        surf=read('engine/johto_violet_field_skills.asm')
        bike=read('home/rom0_relief_349.asm')
        rope=read('engine/johto_escape_374g.asm')
        version=read('data/game_version.asm')
        roles=data('data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin')
        blocks=data('data/johto_mount_mortar_stage/MountMortar1FOutside.gold.blk')
        ck(any(tag in version for tag in ('REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374Q@', 'REF-374R@', 'REF-374S@', 'REF-374U@', 'REF-374V@', 'REF-374W@', 'REF-374X@', 'REF-374Y@', 'REF-374Z@')), 'Mount Mortar activation requires REF-374L@ or the successor REF-374M@')
        stage_o=('REF-374O@' in version or ('REF-374P@' in version or ('REF-374Q@' in version or ('REF-374R@' in version or ('REF-374S@' in version or ('REF-374U@' in version or ('REF-374V@' in version or ('REF-374W@' in version or ('REF-374X@' in version or ('REF-374Y@' in version or 'REF-374Z@' in version))))))))))
        stage_n=('REF-374N@' in version or stage_o)
        ck(('DEF NUM_JOHTO_ACTIVE_MAPS EQU 74' if stage_o else ('DEF NUM_JOHTO_ACTIVE_MAPS EQU 72' if stage_n else 'DEF NUM_JOHTO_ACTIVE_MAPS EQU 71')) in read('constants/region_map_constants.asm'),'count must append without reindexing')
        ck(('ASSERT NUM_JOHTO_ACTIVE_MAPS == 74' if stage_o else ('ASSERT NUM_JOHTO_ACTIVE_MAPS == 72' if stage_n else 'ASSERT NUM_JOHTO_ACTIVE_MAPS == 71')) in symbol,'stable table must assert current map count')
        row=next((x for x in symbol.splitlines() if '; $50-$5f' in x),'')
        vals=[x.strip() for x in row.partition(';')[0].split('db',1)[1].split(',')]
        ck(len(vals)==16 and vals[11]=='70','stable ID91 must map exactly to append-only slot70')
        ck('JohtoMtMortarOutsideRuntimeHeader374L' in header,'new header descriptor missing')
        ck('JohtoMtMortarOutsideRuntimeDescriptor374L' in resources,'new runtime source descriptor missing')
        ck('JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID, 20, 18' in source,'Gold source map missing or wrong dimensions')
        ck('johto_map_profile 0, 32, MUSIC_DUNGEON2, 0 ; slot70' in core,'cave must be non-outdoor (Fly blocked)')
        ck('JohtoMtMortarOutsideRuntimeHeader374L::' in runtime and
           'db JOHTO_DARK_CAVE\n    db 18, 20' in runtime,'Gold cave tileset/header dimensions wrong')
        ck(('db 9 ; preserve all Gold #1-#9 ordinal slots' if stage_n else 'db 3 ; Gold #1/#2/#3 downward carpets') in runtime,
           'Gold outside Warp ordinal staging mismatch')
        ck('db 5 ; west gate plus all 3 exact Gold Mount Mortar mouths' in route,
           'Route42 must have existing gate pair and three Mt Mortar mouths')
        ck(len(roles)==40*36 and len(blocks)==20*18,'Gold raw role/block size drift')
        try:
            import hashlib
            entry=c['map_ids']['91']
            ck(hashlib.sha256(roles).hexdigest()==entry['gold_roles_sha256'],'Gold 1F Outside roles changed')
            ck(hashlib.sha256(blocks).hexdigest()==entry['gold_map_sha256'],'Gold 1F Outside blocks changed')
        except KeyError:ck(False,'missing K physical contract')
        # Exact three Gold exteriors; source object rows are (Y, X, target index).
        route_objects=route.split('JohtoRoute42RuntimeObjects::',1)[1].split('JohtoMahoganyRuntimeObjects::',1)[0]
        cave_objects=runtime.split('JohtoMtMortarOutsideObjects374L::',1)[1].split('; Role bytes',1)[0]
        for y,x,index in [(5,10,0),(9,28,1),(7,46,2)]:
            ck(bool(re.search(rf'\bdb\s+{y},\s*{x},\s*{index},\s*JOHTO_REGISTERED_WARP_SELECTOR\b',route_objects)),
               f'Route42 Gold mouth ({x},{y}) wrong or missing')
        for y,x,index in [(33,3,2),(33,17,3),(33,37,4)]:
            ck(bool(re.search(rf'\bdb\s+{y},\s*{x},\s*{index},\s*JOHTO_REGISTERED_WARP_SELECTOR\b',cave_objects)),
               f'cave Gold exit ({x},{y}) wrong or missing')
        ck(re.search(r'\bdb\s+'+ ('9' if stage_n else '3')+r'\s*;\s*'+ ('preserve all Gold' if stage_n else r'Gold\s+#1/#2/#3'),cave_objects) is not None,
           'outside warp count/Gold ordinal contract invalid')
        registered=core.split('JohtoRegisteredWarpRoutes::',1)[1].split('JohtoRegisteredWarpRoutesEnd::',1)[0]
        rows=[]
        for line in registered.splitlines():
            line=line.partition(';')[0].strip()
            if line.startswith('db MAP_REGION_'):
                rows.append(','.join(x.strip() for x in line[3:].split(',')))
        actual=[row for row in rows if 'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in row]
        expected=[]
        for i in range(3):
            expected.append(f'MAP_REGION_JOHTO,JOHTO_ROUTE_42_LOCAL_ID,{i+2},MAP_REGION_JOHTO,JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID')
            expected.append(f'MAP_REGION_JOHTO,JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_ROUTE_42_LOCAL_ID')
        if stage_n:
            for i,j in ((4,0),(5,1),(7,2),(8,3)):
                expected.append(f'MAP_REGION_JOHTO,JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID')
                expected.append(f'MAP_REGION_JOHTO,JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID,{j},MAP_REGION_JOHTO,JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID')
        if stage_o:
            for src,idx,dst in [('JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',3,'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID'),
                                ('JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',0,'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'),
                                ('JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',5,'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID'),
                                ('JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',1,'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID'),
                                ('JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',6,'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID'),
                                ('JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',1,'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'),
                                ('JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',4,'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID'),
                                ('JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',0,'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID')]:
                if 'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in (src,dst):
                    expected.append(f'MAP_REGION_JOHTO,{src},{idx},MAP_REGION_JOHTO,{dst}')
        ck(sorted(actual)==sorted(expected),'live routes must equal reviewed Gold exterior and interior pairs')
        ck('INCLUDE "data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm"' in read('main.asm'),'new map runtime not INCLUDed')
        ck('JohtoMtMortarOutsideLandDecision374L' in collision,
           '1FOutside land collision missing')
        ck('JohtoMtMortarRoute42Approach374L' in route and
           'call JohtoMtMortarRoute42Approach374L' in route,
           'Route42 cave approach must match ONLY three coordinates')
        ck('callab JohtoMtMortarRoute42DoorBeforeStep374L' in core and
           'callab JohtoMtMortarRoute42DoorAfterStep374L' in core,
           'Route42 before/after warp must be deliberately gated')
        ck('callab JohtoMtMortarOutsideDownCarpet374L' in core and
           'jp z, JohtoMtMortarOutsideDownCarpetGateway374L' in core,
           'cave carpet must use BANKED gateway (no direct cross-bank JP)')
        ck(re.search(r'\bjp\s+z,\s*JohtoMtMortarOutsideDownCarpet374L\b', core) is None,
           'unsafe direct ROMX cross-bank jump')
        ck('callab JohtoMtMortarOutsideLandDecision374L' in collision,
           '1FOutside role collider omitted')
        ck('cp 9 ; exit carpet' not in runtime and
           'cp 6 ; exit carpet' in runtime and
           'cp 2 ; WATER' in runtime,
           'collision roles must permit FLOOR/carpets and Surf water')
        ck(('callab JohtoMtMortarOutsideInternalAheadAllowed374N' if stage_n else 'ret nz ; includes WALL/CAVE/LADDER/WATERFALL') in runtime,
           'internal entrances must remain blocked before N and exact gated after N')
        ck('callab JohtoMtMortarOutsideSurfDecision374L' in surf and
           'callab JohtoMtMortarOutsideWaterAhead374L' in surf,
           'Surf mounting and board movement must share Gold WATER predicate')
        surf_probe=surf.split('JohtoVioletWaterAhead::',1)[1].split('JohtoNewBarkWaterAhead::',1)[0]
        near_mortar=surf_probe.split('callab JohtoMtMortarOutsideWaterAhead374L',1)[0].rsplit('call JohtoUnionCaveWaterAhead',1)[-1]
        ck('cp JOHTO_RUNTIME_MAP_HANDLE' in near_mortar and
           'cp MAP_REGION_JOHTO' in near_mortar and
           'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in near_mortar,
           'Mt Mortar Surf probe must not capture stale Kanto local IDs')
        ck('callab JohtoMtMortarOutsideBikeFloor374L' in bike,
           'CAVE bike floor gate omitted')
        ck(('cp JOHTO_ROUTE_42_LOCAL_ID\n    ret nz' in rope and 'and $39' in rope and
            'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in rope if ('REF-374W@' in version or ('REF-374X@' in version or ('REF-374Y@' in version or 'REF-374Z@' in version)))
            else 'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' not in rope),
           'Dig/Escape Rope must have independent saved Route42 outdoor source before opening Mt Mortar')
        for xy in [(3,33),(17,33),(37,33)]:
            x,y=xy
            ck(roles[y*40+x]==6 and roles[(y-1)*40+x]==0 and roles[(y+1)*40+x]==1,
               f'Gold exit {xy} needs floor before / wall after')
        # Dry traversal: all three entrance carpets share a connected
        # reachable FLOOR/UP_WALL region. No player can fall into an unported warp.
        good={0,3,6}
        carpet={(3,33),(17,33),(37,33)}
        seen=set(carpet)
        stack=list(carpet)
        while stack:
            x,y=stack.pop()
            for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if 0<=a<40 and 0<=b<36 and (a,b) not in seen and roles[b*40+a] in good:
                    seen.add((a,b));stack.append((a,b))
        ck(len(seen)>=230,'accessible dry Mount Mortar area not connected to all three exits')
        ck(all(roles[y*40+x]==6 for x,y in carpet),'three exits not dry Gold carpets')
        ck(sum(x==9 for x in roles)==48,'all 48 original WATERFALL role cells must remain present')
        ck(all(roles[y*40+x] in (7,8) for x,y in [(17,5),(11,21),(29,21),(17,29)]),
           'unported internal CAVE/LADDER geometry changed')
        if gold_root:
            ck(blocks==(gold_root/'maps/MountMortar1FOutside.blk').read_bytes(),
               'Gold 1F Outside blocks no longer match original')
    except (ValueError, OSError, KeyError, TypeError, IndexError) as ex:
        errors.append('audit parse error: '+repr(ex))
    return errors


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--gold-root',type=Path)
    args=p.parse_args()
    errors=audit(args.root,args.gold_root)
    if errors:
        for e in errors: print('FAIL',e)
        return 1
    print('PASS REF-374L: Mount Mortar ID91 slot70, three Gold Route42 entrances and exits, finite 1FOutside roles, Surf/Bike/Fly/Dig guards')
    return 0
if __name__=='__main__':sys.exit(main())
