#!/usr/bin/env python3
"""REF-381A original Crystal resources and original topology and active registration."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re

from johto_route27_380a_stage import (extract_crystal_maps, contract_bytes, one, sha,
    ROLES as OLD_ROLES, STAGE as OLD_STAGE, MAPS as OLD_MAPS)
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_route26_stage')
ROLES = OLD_ROLES + ('COUNTER',)
MAPS = (
    ('ROUTE_26', 'Route26', 192, 'johto', 10, 54, 5),
    ('ROUTE_26_HEAL_HOUSE', 'Route26HealHouse', 194, 'house', 4, 4, 0),
    ('DAY_OF_WEEK_SIBLINGS_HOUSE', 'DayOfWeekSiblingsHouse', 195, 'house', 4, 4, 0),
    ('VICTORY_ROAD_GATE', 'VictoryRoadGate', None, 'gate', 10, 9, 0),
)
CONTRACT_SHA256 = 'ca7f980fdf81e00e573ae6cf1e1983cebc3cbb98935281b8b48759779fdbf892'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def snapshot(crystal):
    crystal = Path(crystal)
    if not (crystal/'data/maps/maps.asm').is_file():
        crystal /= 'pokecrystal-master'
    maps, grids, atlases, assets, attrs = extract_crystal_maps(crystal, MAPS + (OLD_MAPS[1],), ROLES)
    # Route27 and common atlases already frozen in REF-380; never duplicate them.
    shared = {k: sha(assets.pop(k)) for k in tuple(assets)
              if k.startswith(('Route27.', 'johto.', 'house.'))}
    del maps['ROUTE_27']
    for direction, name, sym, expected in [('west','Route27','ROUTE_27',45), ('east','Route26','ROUTE_26',-45)]:
        require(int(one(rf'^\s*connection {direction}, {name}, {sym}, (-?\d+)\s*$', attrs)) == expected,
                'original Route26/27 offset mismatch')
    require(maps['ROUTE_26']['connections']=='WEST', 'Route26 connection flags')
    seam = [dict(route27_y=y, route26_y=y+90, route27_role=grids['ROUTE_27'][y*80+79],
                 route26_role=grids['ROUTE_26'][(y+90)*20]) for y in range(18)]
    require(all(row['route26_role']==row['route27_role'] for row in seam), 'original seam role mismatch')
    # These are source roles, not a claim that an existing RPP movement path can cross them.
    require(sum(len(m['warps']) for m in maps.values())==15, 'original Warp count')
    external = {}
    for sym,name in [('ROUTE_22','Route22'),('ROUTE_28','Route28'),('VICTORY_ROAD','VictoryRoad')]:
        external[sym] = [dict(x=int(x),y=int(y),target=t,target_ordinal=int(n))
                         for x,y,t,n in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',
                                                    (crystal/f'maps/{name}.asm').read_text(),re.M)]
    for sym,m in maps.items():
        for i,w in enumerate(m['warps'],1):
            require(w['role'] in ('DOOR','WARP_CARPET_DOWN'), f'{sym} #{i}: unknown Warp role')
            dest = maps[w['target']]['warps'] if w['target'] in maps else external[w['target']]
            n = w['target_ordinal']
            require(1 <= n <= len(dest), f'{sym} #{i}: invalid target ordinal')
            back=dest[n-1]
            require(back['target']==sym, f'{sym} #{i}: nonreturning target')
            # Adjacent paired carpets intentionally point back to the first tile.
            b=back['target_ordinal']
            require(b==i or (b==i-1 and m['warps'][i-2]['target']==w['target'] and
                    m['warps'][i-2]['target_ordinal']==n and m['warps'][i-2]['y']==w['y'] and
                    m['warps'][i-2]['x']==w['x']-1), f'{sym} #{i}: return ordinal mismatch')
    return dict(stage='REF-381A_INACTIVE_RESOURCES', maps=maps, role_encoding=list(ROLES), atlases=atlases,
                connection_offsets={'Route26_WEST':45,'Route27_EAST':-45}, seam_rows=seam,
                external_warps=external, shared_ref380_assets=shared,
                assets={k:sha(v) for k,v in sorted(assets.items())}), assets


def audit(root, crystal=None):
    root=Path(root)
    raw=(root/STAGE/'REF381A_crystal_contract.json').read_bytes()
    require(sha(raw)==CONTRACT_SHA256, 'REF381A frozen contract changed')
    contract=json.loads(raw)
    for key,stage in [('assets',STAGE),('shared_ref380_assets',OLD_STAGE)]:
        for name,digest in contract[key].items():
            require(sha((root/stage/name).read_bytes())==digest, f'changed resource: {name}')
    if crystal:
        original,assets=snapshot(crystal)
        require(contract_bytes(original)==raw, 'independent Crystal source differs')
        for name,b in assets.items():
            require((root/STAGE/name).read_bytes()==b, f'independent source differs: {name}')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()
    for sym,m in contract['maps'].items():
        if m['id'] is not None:
            require(int(one(rf'^DEF JOHTO_{sym}_LOCAL_ID EQU (\d+)',fixed))==m['id'], f'{sym}: fixed ID drift')
            require(ids.get(m['id'])=={'ROUTE_26':88,'ROUTE_26_HEAL_HOUSE':89,'DAY_OF_WEEK_SIBLINGS_HOUSE':90}[sym], f'{sym}: active slot mismatch')
        else:
            require(re.findall(r'^DEF JOHTO_VICTORY_ROAD_GATE_LOCAL_ID EQU (\d+)',fixed,re.M)==['223'],'gate ID assigned incorrectly or duplicated')
            require(ids.get(223)==91,'gate active slot mismatch')
    routes=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    pattern=r'JOHTO_(?:ROUTE_26(?:_HEAL_HOUSE)?|DAY_OF_WEEK_SIBLINGS_HOUSE|VICTORY_ROAD_GATE)_LOCAL_ID'
    expected=[f'MAP_REGION_JOHTO,JOHTO_{sym}_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_{w["target"]}_LOCAL_ID' for sym,m in contract['maps'].items() for i,w in enumerate(m['warps']) if w['target'] in contract['maps']]
    expected += [f'MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_GATE_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_LOCAL_ID' for i in (4,5)] + ['MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_LOCAL_ID,0,MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_GATE_LOCAL_ID']
    expected += [f"MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_GATE_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_ROUTE_28_LOCAL_ID" for i in (6,7)] + ["MAP_REGION_JOHTO,JOHTO_ROUTE_28_LOCAL_ID,1,MAP_REGION_JOHTO,JOHTO_VICTORY_ROAD_GATE_LOCAL_ID"]
    require(sorted(r for r in routes if re.search(pattern,r))==sorted(expected),'family Warp registration mismatch')
    source=(root/'data/johto_pilot_source_resources.asm').read_text()
    rows=source.split('JohtoPilotSourceRecords::',1)[1].split('JohtoPilotSourceRecordsEnd::',1)[0]
    expected_rows=[]
    for sym,label in [('ROUTE_26','JohtoRoute26OriginalBlocks381D'),('ROUTE_26_HEAL_HOUSE','JohtoRoute26HouseBlocks381B'),('DAY_OF_WEEK_SIBLINGS_HOUSE','JohtoRoute26HouseBlocks381B'),('VICTORY_ROAD_GATE','JohtoVictoryRoadGateBlocks381B')]:
        w,h=contract['maps'][sym]['size']
        expected_rows.append(f'db MAP_REGION_JOHTO, JOHTO_{sym}_LOCAL_ID, {w}, {h}\n    dw {label}\n    db BANK({label})')
    require(all(rows.count(x)==1 for x in expected_rows) and len(re.findall(pattern,rows))==4,'family source descriptor mismatch')
    links=source.split('JohtoPilotSourceConnections::',1)[1].split('JohtoPilotSourceConnectionsEnd::',1)[0]
    require(sorted(line.strip() for line in links.splitlines() if re.search(pattern,line))==sorted(['db MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID','db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID']),'family direct connection mismatch')
    header=(root/OLD_STAGE/'REF380B_runtime.asm').read_text().split('JohtoRoute27RuntimeHeader380B::',1)[1].split('JohtoRoute27HouseRuntimeHeader380B::',1)[0]
    require(re.search(r'^\s*db WEST\s*;',header,re.M) is not None,'Route27 east boundary opened before review')
    return contract


def crystal_cells(root, name):
    stage=root/STAGE
    raw=(stage/'REF381A_crystal_contract.json').read_bytes()
    require(sha(raw)==CONTRACT_SHA256,'Crystal contract drift')
    contract=json.loads(raw); m=next(v for v in contract['maps'].values() if v['name']==name)
    w,h=m['size']; p=name+'.crystal.blk'; q=name+'.crystal_roles.bin'
    blocks,roles=(stage/p).read_bytes(),(stage/q).read_bytes()
    require(len(blocks)==w*h and len(roles)==w*h*4 and all(sha((stage/x).read_bytes())==contract['assets'][x] for x in (p,q)),name+' Crystal role/layout drift')
    return {(x,y):dict(x=x,y=y,block_id=blocks[y//2*w+x//2],role=contract['role_encoding'][roles[y*2*w+x]]) for y in range(h*2) for x in range(w*2)}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--crystal-root',type=Path,default=os.environ.get('CRYSTAL_SOURCE_ROOT'))
    a=p.parse_args()
    if not __debug__:
        p.exit(1,'[FAIL] optimized Python not supported\n')
    try:
        c=audit(a.root,a.crystal_root)
    except (OSError,ValueError,AssertionError) as exc:
        p.exit(1,f'[FAIL] {exc}\n')
    print(f'[PASS] 4 active Crystal maps, 15 original Warp ordinals, 18 seam rows; independent source: {bool(a.crystal_root)}')


if __name__=='__main__':
    main()
