#!/usr/bin/env python3
"""REF-374K: offline Gold Mount Mortar outside+inside resource/topology stage.

This intentionally does NOT enable Route42 mouths or count the caves active.
Gold original source is optional; with --gold-root we verify all source bytes,
warp ordinals and 16x16 collision roles against the provided Gold tree.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

STAGE = Path('data/johto_mount_mortar_stage')
ROLE_CODES = {"FLOOR":0,"WALL":1,"WATER":2,"UP_WALL":3,"HOP_DOWN":4,
 "HOP_LEFT":5,"WARP_CARPET_DOWN":6,"CAVE":7,"LADDER":8,"WATERFALL":9,
 "HOP_RIGHT":10,"HOP_DOWN_LEFT":11,"HOP_DOWN_RIGHT":12}
DIM = {'91': ('MountMortar1FOutside',20,18,9),
       '92': ('MountMortar1FInside',20,27,6)}
EXPECTED_EXTERIOR = [(3,33,'ROUTE_42',3),(17,33,'ROUTE_42',4),
                     (37,33,'ROUTE_42',5)]

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def audit(root: Path, gold_root: Path|None = None, overrides: dict[str,bytes|str]|None = None) -> list[str]:
    overrides=overrides or {}
    err=[]
    def check(ok, msg):
        if not ok:err.append(msg)
    def read(rel):
        v=overrides.get(str(rel))
        if v is not None: return v.encode('utf-8') if isinstance(v,str) else v
        return (root/rel).read_bytes()
    try:
        contract=json.loads(read(STAGE/'REF374K_mortar_gold_contract.json'))
        check(contract['phase']=='REF-374K_INACTIVE_GOLD_RESOURCE_STAGE' and contract['active'] is False,
              'stage must remain inactive until the runtime collision/warp gates are finished')
        check(contract['game_version']=='REF-374J@', 'staged-only work must not silently increment playable game version')
        check(contract['shared_gold_metatiles_sha256']==contract['shared_rpp_blockset_sha256'],
              'shared cave blockset not exact Gold')
        check(digest(read('gfx/blocksets/johto_dark_cave_violet_gold.bst'))==contract['shared_rpp_blockset_sha256'],
              'existing RPP blockset changed')
        id_defs=read('constants/johto_fixed_map_ids.asm').decode()
        slots=read('data/johto_stable_id_slots.asm').decode()
        main=read('engine/johto_pilot_runtime.asm').decode()
        route42=read('data/johto_east_runtime_300.asm').decode()
        for lid,(name,w,h,nwarps) in DIM.items():
            check(bool(re.search(rf'JOHTO_MOUNT_MORTAR_1F_{"OUTSIDE" if lid=="91" else "INSIDE"}_LOCAL_ID\s+EQU\s+{lid}\b',id_defs)),
                  f'{name}: stable fixed Gold ID drift')
            record=contract['map_ids'][lid]
            check(record['name']==name and record['size_blocks']==[w,h] and
                  record['size_collision_cells']==[2*w,2*h],name+': Gold geometry dimensions drift')
            blocks=read(STAGE/(name+'.gold.blk'))
            roles=read(STAGE/(name+'.gold_roles.bin'))
            check(len(blocks)==w*h,name+': layout length mismatch')
            check(len(roles)==4*w*h,name+': role grid length mismatch')
            check(digest(blocks)==record['gold_map_sha256'],name+': block data drift')
            check(digest(roles)==record['gold_roles_sha256'],name+': Gold collision role data drift')
            check(dict(sorted(Counter(next((key for key,val in ROLE_CODES.items() if val==x),'BAD')
                                       for x in roles).items()))==record['collision_roles'],name+': role distribution drift')
            warps=record['warps_gold_1_based_targets']
            check(len(warps)==nwarps,name+': Gold warp ordinal count mismatch')
            check(all(0<=r['x']<2*w and 0<=r['y']<2*h and
                      roles[r['y']*2*w+r['x']]==ROLE_CODES[r['source_gold_role']] for r in warps),
                  name+': warp collision role/dimensions mismatch')
            if gold_root is not None:
                orig=(gold_root/'maps'/f'{name}.blk').read_bytes()
                check(orig==blocks,name+': original Gold block byte mismatch')
                asm=(gold_root/'maps'/f'{name}.asm').read_text()
                actual=[(int(x),int(y),dest,int(n)) for x,y,dest,n in re.findall(
                    r'^\s*warp_event\s+(\d+),\s*(\d+),\s*([A-Z_0-9]+),\s*(\d+)',asm,re.M)]
                check(actual==[(r['x'],r['y'],r['destination'],r['destination_gold_warp']) for r in warps],
                      name+': warp index/destination drift from Gold')
        outside=contract['map_ids']['91']['warps_gold_1_based_targets']
        check([(r['x'],r['y'],r['destination'],r['destination_gold_warp']) for r in outside[:3]]
              ==EXPECTED_EXTERIOR,'Route42 three exterior mouths do not preserve Gold order')
        # The K archive remains the original *inactive resource contract*.
        # A later runtime must be explicitly reviewed by the dedicated L gate;
        # never silently weaken this guard just because it sees an active map.
        version=read('data/game_version.asm').decode()
        active_l=any(v in version for v in ('REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374Q@', 'REF-374R@', 'REF-374S@', 'REF-374U@', 'REF-374V@'))
        if active_l:
            check('JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in main and
                  'JOHTO_REGISTERED_WARP_COUNT' in main,
                  'L runtime must explicitly register the Gold cave')
            check('db 5 ; west gate plus all 3 exact Gold Mount Mortar mouths' in route42,
                  'L Route42 must add exactly three Gold exterior mouths')
            check(('NUM_JOHTO_ACTIVE_MAPS == 74' if ('REF-374O@' in version or ('REF-374P@' in version or ('REF-374Q@' in version or ('REF-374R@' in version or ('REF-374S@' in version or ('REF-374U@' in version or 'REF-374V@' in version)))))) else ('NUM_JOHTO_ACTIVE_MAPS == 72' if 'REF-374N@' in version else 'NUM_JOHTO_ACTIVE_MAPS == 71')) in slots,
                  'L/N runtime must append active slots without reindexing prior maps')
        else:
            check('JOHTO_REGISTERED_WARP_COUNT' in main and
                  'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' not in main,
                  'K stage may not silently enable live routes')
            check('db 2 ; west gate only; all three Mt Mortar cave entries stay sealed' in route42,
                  'K Route42 must keep three Gold cave mouths sealed')
            check('NUM_JOHTO_ACTIVE_MAPS == 70' in slots,
                  'K staging must preserve 70 active maps')
        if gold_root is not None:
            import sys
            sys.path.insert(0,str(root/'tools'))
            from johto_gold_tileset_semantics import collision_rows,resolve_tileset_resources
            meta=resolve_tileset_resources(gold_root,'TILESET_DARK_CAVE')['metatiles']
            check(read('gfx/blocksets/johto_dark_cave_violet_gold.bst') == (gold_root/meta).read_bytes(),
                  'Gold cave metatiles no longer exact match')
            table=collision_rows(gold_root,'TILESET_DARK_CAVE')
            for lid,(name,w,h,_) in DIM.items():
                b=read(STAGE/(name+'.gold.blk'))
                expected=bytes(ROLE_CODES[table[b[(y//2)*w+x//2]][(y%2)*2+x%2]]
                               for y in range(2*h) for x in range(2*w))
                check(read(STAGE/(name+'.gold_roles.bin'))==expected,
                      name+': Gold source quadrant collision drift')
    except (KeyError,ValueError,TypeError,IndexError,OSError,ImportError) as exc:
        err.append('failed to parse stage contract: '+str(exc))
    return err


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--gold-root',type=Path)
    args=ap.parse_args()
    err=audit(args.root.resolve(), args.gold_root.resolve() if args.gold_root else None)
    if err:
        for e in err: print('FAIL',e)
        return 1
    print('PASS REF-374K: Gold source blocks, roles, 15 warps and K/L stage lifecycle')
    return 0

if __name__=='__main__': raise SystemExit(main())
