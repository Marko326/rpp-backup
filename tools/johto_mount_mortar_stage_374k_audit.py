#!/usr/bin/env python3
"""REF-374K: offline Gold Mount Mortar outside+inside resource/topology stage.

The archived K contract stays inactive; later stages must prove the actual
activation and retain the original source bytes.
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

try:
    from .rpp_version import active_label, version_at_least
except ImportError:
    from rpp_version import active_label, version_at_least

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


def active_table_contract(read, minimum: int, *, exact: bool = False) -> tuple[int, list[str]]:
    """Check active count against independent source/runtime record identities.

    The caller supplies the same reader as its audit, including fault overrides.
    This checks the actual record rows, not only numeric ASSERTs.
    """
    issues=[]
    def require(ok, message):
        if not ok:
            issues.append(message)
    constants=read('constants/region_map_constants.asm')
    values=re.findall(r'(?m)^DEF\s+NUM_JOHTO_ACTIVE_MAPS\s+EQU\s+([0-9]+)\s*(?:;[^\n]*)?$', constants)
    if len(values)!=1:
        return 0, ['missing or duplicate active map count']
    count=int(values[0])
    require(count==minimum if exact else count>=minimum, 'active map count below reviewed activation stage')
    for path in ('data/johto_stable_id_slots.asm','data/johto_pilot_runtime_assets.asm'):
        checks=re.findall(r'(?m)^ASSERT\s+NUM_JOHTO_ACTIVE_MAPS\s*==\s*([0-9]+)\s*(?:;[^\n]*)?$',read(path))
        require(checks==[str(count)],path+' active table assertion mismatch')
    src=read('data/johto_pilot_source_resources.asm')
    runtime=read('data/johto_pilot_runtime_assets.asm')
    require(re.findall(r'(?m)^DEF\s+JOHTO_PILOT_SOURCE_COUNT\s+EQU\s+([0-9]+)\s*(?:;[^\n]*)?$',src)==[str(count)],'source table row count mismatch')
    def section(text, start, end):
        if text.count(start)!=1 or text.count(end)!=1 or text.index(start)>text.index(end):
            issues.append('missing/ambiguous table boundaries: '+start)
            return ''
        return text.split(start,1)[1].split(end,1)[0]
    def record_ids(text, *, runtime_table):
        # Current ABI: 4 bytes, 1 word, bank byte (7 bytes per record).
        # Runtime rows have one descriptor label; source rows have none.
        # Reject directives, conditional assembly and stray data inside the
        # table instead of silently counting only matching db lines.
        lines=[line.split(';',1)[0].strip() for line in text.splitlines()]
        lines=[line for line in lines if line]
        stride=4 if runtime_table else 3
        kind='runtime' if runtime_table else 'source'
        def invalid():
            issues.append(kind+' active descriptor record syntax/size mismatch')
            return []
        if len(lines)%stride:
            return invalid()
        ids=[]
        labels=set()
        symbol=r'[A-Za-z_][A-Za-z_0-9]*'
        operand=r'(?:[A-Za-z_][A-Za-z_0-9]*|[0-9]+|\$[0-9A-Fa-f]+)'
        for offset in range(0,len(lines),stride):
            row=lines[offset:offset+stride]
            if runtime_table:
                label=re.fullmatch(r'('+symbol+r')::',row.pop(0))
                if not label or label[1] in labels:
                    return invalid()
                labels.add(label[1])
                pattern=r'db\s+(JOHTO_\w+_LOCAL_ID)\s*,\s*'+operand
            else:
                pattern=r'db\s+MAP_REGION_JOHTO\s*,\s*(JOHTO_\w+_LOCAL_ID)'
            fields=re.fullmatch(pattern+r'\s*,\s*'+operand+r'\s*,\s*'+operand,row[0])
            pointer=re.fullmatch(r'dw\s+('+symbol+r')',row[1])
            if not fields or not pointer or not re.fullmatch(r'db\s+BANK\(\s*'+re.escape(pointer[1])+r'\s*\)',row[2]):
                return invalid()
            ids.append(fields[1])
        return ids
    source_ids=record_ids(section(src,'JohtoPilotSourceRecords::','JohtoPilotSourceRecordsEnd::'),runtime_table=False)
    runtime_ids=record_ids(section(runtime,'JohtoPilotRuntimeResourceDescriptors::','JohtoPilotRuntimeResourceDescriptorsEnd::'),runtime_table=True)
    require(re.findall(r'(?m)^DEF JOHTO_PILOT_SOURCE_RECORD_BYTES EQU ([0-9]+)\s*$',src)==['7'],
            'source active descriptor record ABI changed')
    require(re.findall(r'(?m)^DEF JOHTO_PILOT_RUNTIME_RECORD_SIZE EQU ([0-9]+)\s*$',runtime)==['7'],
            'runtime active descriptor record ABI changed')
    require(len(source_ids)==count and len(set(source_ids))==count and runtime_ids==source_ids,
            'active source/runtime descriptor count or identity mismatch')
    expected=['JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID','JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID','JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID','JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID']
    require(source_ids[70:min(74,minimum)]==expected[:min(4,minimum-70)], 'reviewed Mortar source/runtime slots changed')
    return count,issues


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
        # The immutable K resource archive is not the active runtime phase.
        version=read('data/game_version.asm').decode()
        label=active_label(version)
        active_l=version_at_least(version, 'REF-374L')
        if active_l:
            check('JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in main and
                  'JOHTO_REGISTERED_WARP_COUNT' in main,
                  'L runtime must explicitly register the Gold cave')
            # Check executable object rows, not just the historical comment.
            objects=route42.split('JohtoRoute42RuntimeObjects::',1)[1].split('JohtoMahoganyRuntimeObjects::',1)[0]
            rows=[line.split(';',1)[0].strip() for line in objects.splitlines() if line.split(';',1)[0].strip()]
            expected=['db 5','db 8, 0, 2, JOHTO_REGISTERED_WARP_SELECTOR',
                      'db 9, 0, 3, JOHTO_REGISTERED_WARP_SELECTOR',
                      'db 5, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR',
                      'db 9, 28, 1, JOHTO_REGISTERED_WARP_SELECTOR',
                      'db 7, 46, 2, JOHTO_REGISTERED_WARP_SELECTOR']
            check(rows[1:7]==expected, 'L Route42 must add exactly three Gold exterior mouths')
            stage_o=version_at_least(version, 'REF-374O')
            stage_n=version_at_least(version, 'REF-374N')
            count, issues=active_table_contract(lambda rel: read(rel).decode(),
                                                74 if stage_o else 72 if stage_n else 71,
                                                exact=not stage_o)
            err.extend(issues)
            row=next(line for line in slots.splitlines() if '; $50-$5f' in line)
            entries=[x.strip() for x in row.split(';',1)[0].split('db',1)[1].split(',')]
            want=['70', '71' if stage_n else 'JOHTO_INVALID_ACTIVE_SLOT',
                  '72' if stage_o else 'JOHTO_INVALID_ACTIVE_SLOT',
                  '73' if stage_o else 'JOHTO_INVALID_ACTIVE_SLOT', '66']
            check(len(entries)==16 and entries[11:16]==want,
                  'Mortar stable IDs 91-95 must retain reviewed slot identities')
        else:
            check(label=='REF-374J@', 'inactive K staging requires exact REF-374J game identity')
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
    except (KeyError,ValueError,TypeError,IndexError,StopIteration,OSError,ImportError) as exc:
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
