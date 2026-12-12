#!/usr/bin/env python3
"""Fail-closed coverage gate for ALL *registered* Johto direct map connections.

This does not auto-repair seams and does not simulate VRAM. It forces every
new directed connection to receive an independently reviewed rendering / edge
contract before the comprehensive audit can pass. It also checks the five N/S narrow-to-wide and two E/W short-to-tall
connections against independently reviewed display-strip/source contracts.
Changing terrain widths or adding an edge without review fails closed.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

# Separate from EXPECTED_CONNECTIONS in the migration audit on purpose.
# Adding an edge to the registry or that list alone is NOT sufficient to pass.
APPROVED = {
    ('Route28','WEST','SilverCaveOutside'),('SilverCaveOutside','EAST','Route28'),
    ('Route27','EAST','Route26'),('Route26','WEST','Route27'),
    ('NewBarkTown','EAST','Route27'),('Route27','WEST','NewBarkTown'),
    ('NewBarkTown','WEST','Route29'),('Route29','EAST','NewBarkTown'),
    ('Route29','WEST','CherrygroveCity'),('CherrygroveCity','EAST','Route29'),
    ('CherrygroveCity','NORTH','Route30'),('Route30','SOUTH','CherrygroveCity'),
    ('Route30','NORTH','Route31'),('Route31','SOUTH','Route30'),
    ('Route31','WEST','VioletCity'),('VioletCity','EAST','Route31'),
    ('VioletCity','SOUTH','Route32'),('Route32','NORTH','VioletCity'),
    ('Route33','WEST','AzaleaTown'),('AzaleaTown','EAST','Route33'),
    ('Route34','NORTH','GoldenrodCity'),('GoldenrodCity','SOUTH','Route34'),
    ('Route35','NORTH','Route36'),('Route36','SOUTH','Route35'),
    ('Route36','EAST','VioletCity'),('VioletCity','WEST','Route36'),
    ('Route36','NORTH','Route37'),('Route37','SOUTH','Route36'),
    ('Route37','NORTH','EcruteakCity'),('EcruteakCity','SOUTH','Route37'),
    ('EcruteakCity','WEST','Route38'),('Route38','EAST','EcruteakCity'),
    ('Route38','WEST','Route39'),('Route39','EAST','Route38'),
    ('Route39','SOUTH','OlivineCity'),('OlivineCity','NORTH','Route39'),
    ('OlivineCity','WEST','Route40'),('Route40','EAST','OlivineCity'),
    ('Route40','SOUTH','Route41'),('Route41','NORTH','Route40'),
    ('Route41','WEST','CianwoodCity'),('CianwoodCity','EAST','Route41'),
    ('EcruteakCity','EAST','Route42'),('Route42','WEST','EcruteakCity'),
    ('Route42','EAST','MahoganyTown'),('MahoganyTown','WEST','Route42'),
    ('Route43','NORTH','LakeOfRage'),('LakeOfRage','SOUTH','Route43'),
    ('MahoganyTown','EAST','Route44'),('Route44','WEST','MahoganyTown'),
    ('Route44','EAST','BlackthornCity'),('BlackthornCity','WEST','Route44'),
    ('BlackthornCity','SOUTH','Route45'),('Route45','NORTH','BlackthornCity'),
    ('Route45','WEST','Route46'),('Route46','EAST','Route45'),
    ('Route46','SOUTH','Route29'),('Route29','NORTH','Route46'),
}
# Distinct Gold offsets mean a blanket 'source width + 3' would be wrong.
# The narrow-to-wider cases each require an explicitly inspected runtime width.
NARROW_SEAM_CONTRACTS = {
    ('Route45','NORTH','BlackthornCity'): (
        'data/johto_south_chain_runtime_328.asm',
        'JohtoRoute45RuntimeHeader::','JohtoRoute45HeaderEnd::',
        'db JOHTO_ROUTE_45_WIDTH + MAP_BORDER\n    db JOHTO_BLACKTHORN_CITY_WIDTH',
        'dw JohtoBlackthornBlocks + JOHTO_BLACKTHORN_CITY_WIDTH * (JOHTO_BLACKTHORN_CITY_HEIGHT - 3)'),
    ('Route46','SOUTH','Route29'): (
        'data/johto_south_chain_runtime_328.asm',
        'JohtoRoute46RuntimeHeader::','JohtoRoute46HeaderEnd::',
        'db JOHTO_ROUTE_46_WIDTH\n    db JOHTO_ROUTE_29_WIDTH',
        'dw JohtoRoute29Mirror + 10'),
    ('Route37','SOUTH','Route36'): (
        'data/johto_corridor_runtime_294.asm',
        'JohtoRoute37RuntimeHeader::','JohtoRoute37HeaderEnd::',
        'db JOHTO_ROUTE37_WIDTH + MAP_BORDER ; Gold south preview',
        'dw JohtoRoute37SouthRoute36Mirror + 10'),
    ('Route37','NORTH','EcruteakCity'): (
        'data/johto_corridor_runtime_294.asm',
        'JohtoRoute37RuntimeHeader::','JohtoRoute37HeaderEnd::',
        'db JOHTO_ROUTE37_WIDTH + MAP_BORDER ; Gold north preview',
        'dw JohtoRoute37NorthEcruteakMirror + JOHTO_ECRUTEAK_WIDTH * (JOHTO_ECRUTEAK_HEIGHT - 3) + 5'),
    ('Route30','NORTH','Route31'): (
        'data/johto_pilot_map_headers.asm',
        'JohtoPilotRoute30RuntimeHeader::','JohtoPilotRoute30RuntimeHeaderEnd::',
        'db JOHTO_ROUTE_30_WIDTH ; exactly ten columns',
        'dw JohtoPilotRoute31RuntimeBlocks + JOHTO_ROUTE_31_WIDTH * (JOHTO_ROUTE_31_HEIGHT - 3) + 10'),
    ('Route30','SOUTH','CherrygroveCity'): (
        'data/johto_pilot_map_headers.asm',
        'JohtoPilotRoute30RuntimeHeader::','JohtoPilotRoute30RuntimeHeaderEnd::',
        'db JOHTO_ROUTE_30_WIDTH + 6\n    db JOHTO_CHERRYGROVE_WIDTH',
        'dw JohtoPilotCherrygroveRuntimeBlocks + 2'),
    ('Route32','NORTH','VioletCity'): (
        'data/johto_route32_runtime.asm',
        'JohtoPilotRoute32RuntimeHeader::','JohtoPilotRoute32RuntimeHeaderEnd::',
        'db JOHTO_ROUTE_32_WIDTH + 3 ; visual margin needed for city beyond Route32 east edge',
        'dw JohtoPilotVioletRuntimeBlocks + JOHTO_VIOLET_CITY_WIDTH * (JOHTO_VIOLET_CITY_HEIGHT - 3)'),
    ('Route34','NORTH','GoldenrodCity'): (
        'data/johto_south_runtime.asm',
        'JohtoSouthRoute34RuntimeHeader::','JohtoSouthRoute34HeaderEnd::',
        'db 16\n    db 20',
        'dw JohtoSouthGoldenrodCityBlocks + 20 * (18 - 3) + 2'),
    ('Route35','NORTH','Route36'): (
        'data/johto_north_runtime_283.asm',
        'JohtoNorthRoute35RuntimeHeader::','JohtoNorthRoute35HeaderEnd::',
        'db JOHTO_ROUTE35_WIDTH + MAP_BORDER ; 13 visible columns, not 10',
        'dw JohtoRoute35NorthRoute36Mirror + JOHTO_ROUTE_36_WIDTH * (JOHTO_ROUTE_36_HEIGHT - 3)'),
    ('Route40','SOUTH','Route41'): (
        'data/johto_west_sea_runtime_299.asm',
        'JohtoRoute40RuntimeHeader::','JohtoRoute40HeaderEnd::',
        'db JOHTO_ROUTE_40_WIDTH + MAP_BORDER\n    db JOHTO_ROUTE_41_WIDTH',
        'dw JohtoRoute41Blocks + 12'),
    ('Route39','SOUTH','OlivineCity'): (
        'data/johto_west_runtime_297.asm',
        'JohtoRoute39RuntimeHeader::','JohtoRoute39HeaderEnd::',
        'db JOHTO_ROUTE_39_WIDTH\n    db JOHTO_OLIVINE_CITY_WIDTH',
        'dw JohtoRoute39SouthOlivineMirror + 5'),
    ('Route43','NORTH','LakeOfRage'): (
        'data/johto_route43_runtime_315.asm',
        'JohtoRoute43RuntimeHeader::','JohtoRoute43HeaderEnd::',
        'db JOHTO_ROUTE_43_WIDTH + 3',
        'dw JohtoRoute43LakeOfRagePreviewBlocks + 2 + JOHTO_LAKE_OF_RAGE_WIDTH * (JOHTO_LAKE_OF_RAGE_HEIGHT - 3)'),
}
# Same failure class exists on horizontal transitions when the destination is
# taller than the current map. Review currently active edges explicitly;
# future short-to-tall E/W edges must provide a contract before acceptance.
SIDE_SEAM_CONTRACTS = {
    ('Route28','WEST','SilverCaveOutside'): (
        'data/johto_silver_cave_stage/REF385B_runtime.asm',
        'JohtoRoute28385BHeader::','JohtoRoute28385BObjects::',
        'db 12, 20, 18, 39','dw JohtoSilverCaveOutside385BBlocks + 137'),
    ('Route27','EAST','Route26'): (
        'data/johto_route26_stage/REF381D_connections.asm',
        'JohtoRoute27ConnectedHeader381D::','JohtoRoute26ConnectedHeader381D::',
        'db 12, 10, 90, 0','dw JohtoRoute26ConnectionMirror381D + 420'),
    ('Route46','EAST','Route45'): (
        'data/johto_south_chain_runtime_328.asm',
        'JohtoRoute46RuntimeHeader::','JohtoRoute46HeaderEnd::',
        'db JOHTO_ROUTE_45_HEIGHT - 36 + MAP_BORDER\n    db JOHTO_ROUTE_45_WIDTH',
        'dw JohtoRoute45Blocks + JOHTO_ROUTE_45_WIDTH * 33'),
    ('Route44','EAST','BlackthornCity'): (
        'data/johto_route44_runtime_324.asm',
        'JohtoRoute44RuntimeHeader::','JohtoRoute44HeaderEnd::',
        'db JOHTO_ROUTE_44_HEIGHT + MAP_BORDER\n    db 20 ; Gold BlackthornCity width',
        'dw JohtoRoute44EastBlackthornPreview + 6 * 20'),
    ('Route31','WEST','VioletCity'): (
        'data/johto_pilot_map_headers.asm',
        'JohtoPilotRoute31RuntimeHeader::','JohtoPilotRoute31RuntimeHeaderEnd::',
        'db JOHTO_ROUTE_31_HEIGHT\n    db JOHTO_VIOLET_CITY_WIDTH',
        'dw JohtoPilotVioletRuntimeBlocks + JOHTO_VIOLET_CITY_WIDTH * 9 + JOHTO_VIOLET_CITY_WIDTH - 3'),
    ('Route36','EAST','VioletCity'): (
        'data/johto_ruins_north_runtime.asm',
        'JohtoPilotRoute36RuntimeHeader::','JohtoPilotRoute36RuntimeHeaderEnd::',
        'db JOHTO_ROUTE_36_HEIGHT ; map rows (the border is refilled by 3 extra rows)\n    db JOHTO_VIOLET_CITY_WIDTH',
        'dw JohtoRoute36EastVioletMirror'),
    ('Route38','EAST','EcruteakCity'): (
        'data/johto_west_runtime_297.asm',
        'JohtoRoute38RuntimeHeader::','JohtoRoute38HeaderEnd::',
        'db JOHTO_ROUTE_38_HEIGHT\n    db JOHTO_ECRUTEAK_WIDTH',
        'dw JohtoRoute38EastEcruteakMirror + JOHTO_ECRUTEAK_WIDTH * 5'),
    ('Route38','WEST','Route39'): (
        'data/johto_west_runtime_297.asm',
        'JohtoRoute38RuntimeHeader::','JohtoRoute38HeaderEnd::',
        'db JOHTO_ROUTE_38_HEIGHT\n    db JOHTO_ROUTE_39_WIDTH',
        'dw JohtoRoute38WestRoute39Mirror + JOHTO_ROUTE_39_WIDTH - 3'),
    ('Route42','WEST','EcruteakCity'): (
        'data/johto_east_runtime_300.asm',
        'JohtoRoute42RuntimeHeader::','JohtoRoute42HeaderEnd::',
        'db JOHTO_ROUTE_42_HEIGHT\n    db JOHTO_ECRUTEAK_WIDTH',
        'dw JohtoRoute42WestEcruteakMirror + 9 * JOHTO_ECRUTEAK_WIDTH + JOHTO_ECRUTEAK_WIDTH - 3'),
}
DIRECTIONS = {'NORTH':'SOUTH','SOUTH':'NORTH','WEST':'EAST','EAST':'WEST'}


def audit(project: Path, active_ids: list[int], layouts: dict[str,tuple[int,int]],
          registry_override: str | None = None, overrides: dict[str,str] | None = None) -> dict:
    p=Path(project); overrides=overrides or {}; errors=[]; checks=[]
    def test(name, ok, detail=''):
        checks.append({'check':name,'status':'PASS' if ok else 'FAIL','detail':detail})
        if not ok: errors.append(name+(': '+detail if detail else ''))
    def read(path):return overrides.get(path, (p/path).read_text())
    try:
        # Both active ID order and map layout insertion order belong to the
        # production migration audit. Fail if that contract itself drifts.
        test('active_id_layout_alignment',len(active_ids)==len(layouts),
             f'IDs={len(active_ids)} layouts={len(layouts)}')
        by_id=dict(zip(active_ids,layouts))
        defs=read('constants/region_map_constants.asm') + '\n' + read('constants/johto_fixed_map_ids.asm')
        id_by_const={m.group(1):int(m.group(2)) for m in re.finditer(
            r'^DEF\s+(JOHTO_\w+_LOCAL_ID)\s+EQU\s+(\d+)\b',defs,re.M)}
        src=(registry_override if registry_override is not None else
             read('data/johto_pilot_source_resources.asm'))
        body=src.split('JohtoPilotSourceConnections::',1)[1].split('JohtoPilotSourceConnectionsEnd::',1)[0]
        rows=re.findall(r'^\s*db\s+MAP_REGION_JOHTO,\s*(JOHTO_\w+_LOCAL_ID),\s*'
                        r'(NORTH|SOUTH|WEST|EAST),\s*MAP_REGION_JOHTO,\s*'
                        r'(JOHTO_\w+_LOCAL_ID)\s*(?:;.*)?$',body,re.M)
        entries=[]; unrecognized=[]
        for a,d,b in rows:
            if a not in id_by_const or b not in id_by_const or id_by_const[a] not in by_id or id_by_const[b] not in by_id:
                unrecognized.append((a,d,b));continue
            entries.append((by_id[id_by_const[a]],d,by_id[id_by_const[b]]))
        test('all_registry_rows_resolved',not unrecognized and len(rows)==len([
            x for x in body.splitlines() if x.strip().startswith('db MAP_REGION_JOHTO,')]),
            f'unrecognized={unrecognized[:3]} parsed={len(rows)}')
        actual=set(entries)
        test('new_connection_requires_visual_review',not(actual-APPROVED),
             'Unreviewed active seams='+str(sorted(actual-APPROVED)))
        test('approved_connections_not_lost',not(APPROVED-actual),
             'Removed review baseline='+str(sorted(APPROVED-actual)))
        test('registered_seams_unique',len(entries)==len(actual),
             f'registry={len(entries)} unique={len(actual)}')
        test('all_registered_seams_bidirectional',all((b,DIRECTIONS[d],a) in actual
             for a,d,b in actual))
        # Calculate risk *from all active widths*; no per-map selection here.
        risky={(a,d,b) for a,d,b in actual if d in ('NORTH','SOUTH') and layouts[b][0]>layouts[a][0]}
        test('narrow_to_wide_seams_have_review_contracts',not(risky-set(NARROW_SEAM_CONTRACTS)),
             'New narrow-to-wide seams needing viewport/copy-width review: '
             +str(sorted(risky-set(NARROW_SEAM_CONTRACTS))))
        test('risk_contracts_still_registered',not(set(NARROW_SEAM_CONTRACTS)-risky),
             str(sorted(set(NARROW_SEAM_CONTRACTS)-risky)))
        # East/west strips are measured in rows rather than columns. A newly
        # registered edge from a short map into a taller map is also a preview
        # risk, even if there is no N/S narrow-to-wide connection.
        risky_side={(a,d,b) for a,d,b in actual
                    if d in ('EAST','WEST') and layouts[b][1]>layouts[a][1]}
        test('short_to_tall_side_seams_have_review_contracts',
             not(risky_side-set(SIDE_SEAM_CONTRACTS)),
             'New E/W short-to-tall seams requiring strip/offset review: '
             +str(sorted(risky_side-set(SIDE_SEAM_CONTRACTS))))
        test('side_risk_contracts_still_registered',
             not(set(SIDE_SEAM_CONTRACTS)-risky_side),
             str(sorted(set(SIDE_SEAM_CONTRACTS)-risky_side)))
        test('all_high_risk_seams_have_distinct_contracts',
             not(risky.union(risky_side)-(set(NARROW_SEAM_CONTRACTS)|set(SIDE_SEAM_CONTRACTS))))
        for edge,(path,start,end,width,source) in {**NARROW_SEAM_CONTRACTS, **SIDE_SEAM_CONTRACTS}.items():
            text=read(path)
            segment=text.split(start,1)[1].split(end,1)[0]
            test('preview_width_and_source_reviewed_'+edge[0]+'_'+edge[1],
                 segment.count(width)==1 and segment.count(source)==1,
                 f'{edge[0]} {edge[1]} -> {edge[2]} exact reviewed strip length and source offset')
    except (OSError,KeyError,ValueError,IndexError) as e:
        test('coverage_source_parse',False,str(e))
    return {'status':'PASS_STATIC_ONLY' if not errors else 'FAIL',
            'checks':checks,'errors':errors}

# REF-376B: independent Gold macro geometry for every live registered seam.
# Only these previously reviewed clipped strips are intentionally retained;
# with Gold source, verify no missing non-border art intersects FLOOR/WATER
# viewports in the conservative static model. This is not a reachability proof.
LEGACY_CLIPPED = {
    ('Route30','NORTH','Route31'): (130,3,10),
    ('Route31','WEST','VioletCity'): (197,78,9),
    ('Route36','EAST','VioletCity'): (0,141,9),
    ('Route37','NORTH','EcruteakCity'): (305,3,13),
    ('Route37','SOUTH','Route36'): (10,195,13),
    ('Route38','WEST','Route39'): (7,78,9),
    ('Route38','EAST','EcruteakCity'): (100,101,9),
    ('Route39','SOUTH','OlivineCity'): (5,339,10),
    ('Route42','WEST','EcruteakCity'): (197,108,9),
    ('Route43','NORTH','LakeOfRage'): (302,0,13),
    ('Route46','SOUTH','Route29'): (10,339,10),
}


def audit_gold_geometry(project: Path, gold_root: Path | None = None, overrides=None):
    from johto_surf_coverage_audit import read_active_maps
    from johto_gold_connection_reference import frozen_gold_direct_seams
    from johto_gold_door_audit import GoldCollisionIndex
    project=Path(project); overrides=overrides or {}; errors=[]; rows=[]
    def read(path):
        return overrides.get(str(path), (project/path).read_text())
    const={'MAP_BORDER':3,'wOverworldMap':0}
    for p in (project/'constants').glob('*.asm'):
        for k,v in re.findall(r'^\s*DEF\s+(\w+)\s+EQU\s+(\d+)\s*(?:;.*)?$',read(p.relative_to(project)),re.M):
            const[k]=int(v)
    def value(s):
        s=re.sub(r'\$([\da-fA-F]+)',lambda m:str(int(m[1],16)),s)
        s=re.sub(r'\b[A-Za-z_]\w*\b',lambda m:str(const[m[0]]),s)
        if not re.fullmatch(r'[\d+*() \-]+',s): raise ValueError('unsupported expression '+s)
        return eval(s,{'__builtins__':{}})
    def strip(src,dst,length,sw,tw,direction):
        nr,nc=(3,length) if direction in ('NORTH','SOUTH') else (length,3)
        return {dst+r*(sw+6)+c:src+r*tw+c for r in range(nr) for c in range(nc)}
    try:
        maps=read_active_maps(project)
        desc=read('data/johto_header_descriptors.asm')
        section=desc.split('JohtoHeaderDescriptors::',1)[1].split('JohtoHeaderDescriptorsEnd::',1)[0]
        statements=[line.split(';',1)[0].strip() for line in section.splitlines()]
        statements=[line for line in statements if line and not re.fullmatch(r"\w+::",line)]
        if len(statements)!=2*len(maps): raise ValueError('header cardinality')
        headers=[]
        for pointer,bank in zip(statements[::2],statements[1::2]):
            match=re.fullmatch(r'dw\s+(\w+)',pointer)
            if not match or not re.fullmatch(r'db\s+BANK\(\s*'+re.escape(match[1])+r'\s*\)',bank):
                raise ValueError('header pointer/bank mismatch')
            headers.append(match[1])
        if len(set(headers))!=len(headers): raise ValueError('duplicate header pointer')
        combined='\n'.join(read(p.relative_to(project)) for p in sorted([*(project/'data').rglob('*.asm'),*(project/'engine').rglob('*.asm')]))
        by_name={m['map']:label for m,label in zip(maps,headers)}
        bodies={}
        for name in {n for a,d,b in APPROVED for n in (a,b)}:
            m=re.search(r'^'+re.escape(by_name[name])+r'::?\s*\n',combined,re.M)
            if not m: raise ValueError('missing header '+name)
            lines=[x.split(';')[0].strip() for x in combined[m.end():].splitlines()[:100]]
            bodies[name]=[x[3:] for x in lines if x.startswith(('dw ','db '))]
        # Cross-check the actual registry, rather than inferring it from headers.
        defs=read('constants/region_map_constants.asm')+'\n'+read('constants/johto_fixed_map_ids.asm')
        ids={k:int(v) for k,v in re.findall(r'^DEF\s+(JOHTO_\w+_LOCAL_ID)\s+EQU\s+(\d+)\b',defs,re.M)}
        by_id={m['stable_id']:m['map'] for m in maps}
        reg=read('data/johto_pilot_source_resources.asm').split('JohtoPilotSourceConnections::',1)[1].split('JohtoPilotSourceConnectionsEnd::',1)[0]
        records=re.findall(r'^\s*db MAP_REGION_JOHTO,\s*(JOHTO_\w+_LOCAL_ID),\s*(NORTH|SOUTH|WEST|EAST),\s*MAP_REGION_JOHTO,\s*(JOHTO_\w+_LOCAL_ID)',reg,re.M)
        actual={(by_id[ids[a]],d,by_id[ids[b]]) for a,d,b in records}
        if actual!=APPROVED or len(records)!=len(actual): raise ValueError('registered seam set changed; review required')
        gold=frozen_gold_direct_seams(); index=GoldCollisionIndex(Path(gold_root)) if gold_root else None
        if index:
            attrs={m[1]:int(m[2],16) for m in re.finditer(r'^\s*map_attributes\s+(\w+),\s*\w+,\s*\$([\da-fA-F]+)',(Path(gold_root)/'data/maps/attributes.asm').read_text(),re.M)}
            # Current Gold source must agree with the frozen reference offsets.
            raw_attrs=(Path(gold_root)/'data/maps/attributes.asm').read_text()
            actual_gold={}; name=None
            for line in raw_attrs.splitlines():
                m=re.match(r'\s*map_attributes\s+(\w+),',line)
                if m: name=m[1]
                m=re.match(r'\s*connection\s+(north|south|west|east),\s*(\w+),\s*\w+,\s*(-?\d+)\s*(?:;.*)?$',line)
                if m and name: actual_gold[name,m[1]]=(m[2],int(m[3]))
        for a,d,b in sorted(actual):
            edge=(a,d,b); lines=bodies[a]
            h,w=map(value,lines[1].split(',')); th,tw=map(value,bodies[b][1].split(','))
            target,offset=gold[a,d.lower()]
            if target!=b: raise ValueError('Gold target mismatch '+str(edge))
            if index:
                if actual_gold.get((a,d.lower()))!=(b,offset): raise ValueError('Gold offset mismatch '+str(edge))
                if index.dimensions[index.map_const[a]]!=(w,h) or index.dimensions[index.map_const[b]]!=(tw,th): raise ValueError('Gold dimension mismatch '+str(edge))
            src=max(0,-offset-3); dst=max(0,offset+3); ns=d in ('NORTH','SOUTH')
            length=min((w if ns else h)+3-offset,tw if ns else th)-src
            gs=(tw*(th-3)+src if d=='NORTH' else src if d=='SOUTH' else tw*src+tw-3 if d=='WEST' else tw*src)
            gd=(dst if d=='NORTH' else (w+6)*(h+3)+dst if d=='SOUTH' else (w+6)*dst if d=='WEST' else (w+6)*dst+w+3)
            expected=(gs,gd,length)
            dirs=[x.strip() for x in lines[5].split('|')]; i=dirs.index(d)
            flat=[v.strip() for line in lines[6:] for v in line.split(',')]
            rec=flat[8*i:8*(i+1)]
            if rec[0]!='JOHTO_RUNTIME_MAP_HANDLE' or value(rec[4])!=tw: raise ValueError('connection ABI '+str(edge))
            live=(value(re.sub(r'^\w+','0',rec[1])),value(rec[2]),value(rec[3]))
            # Check unchanged crossing coordinates and window pointer separately.
            yy=th*2-1 if d=='NORTH' else 0 if d=='SOUTH' else -offset*2
            xx=-offset*2 if ns else tw*2-1 if d=='WEST' else 0
            win=(tw+6)*th+1 if d=='NORTH' else (tw+6)*2-6 if d=='WEST' else tw+7
            if tuple(v%256 for v in map(value,rec[5:7]))!=(yy%256,xx%256) or value(rec[7])!=win: errors.append(f'{edge}: crossing ABI differs from Gold')
            if live!=LEGACY_CLIPPED.get(edge,expected): errors.append(f'{edge}: strip {live}, expected {LEGACY_CLIPPED.get(edge,expected)}')
            so,do,n=live; nr,nc=(3,n) if ns else (n,3)
            if not (n>0 and so>=0 and do>=0 and so%tw+nc<=tw and do%(w+6)+nc<=w+6 and so+(nr-1)*tw+nc<=tw*th and do+(nr-1)*(w+6)+nc<=min((w+6)*(h+6),1300)):
                errors.append(f'{edge}: source/WRAM strip overflow')
            missing_visible=0; poses=0
            if index and live!=expected:
                raw=(Path(gold_root)/'maps'/index.block_files[b]).read_bytes()
                gs_map=strip(*expected,w,tw,d); live_map=strip(*live,w,tw,d)
                missing={k for k,v in gs_map.items() if k not in live_map and raw[v]!=attrs[a]}
                seen_missing=set()
                for (x,y),cell in index.cells(a).items():
                    if cell['role'] not in ('FLOOR','WATER'): continue
                    view={(y//2+1+dy)*(w+6)+x//2+1+dx for dy in range(5) for dx in range(5+x%2)}
                    hit=missing&view
                    if hit: poses+=1; seen_missing.update(hit)
                missing_visible=len(seen_missing)
                if missing_visible: errors.append(f'{edge}: {missing_visible} missing non-border Gold blocks in {poses} potential viewports')
            rows.append(dict(edge=edge,live=live,gold=expected,legacy_clipped=live!=expected,missing_visible=missing_visible if index else None,viewport_poses=poses if index else None))
    except (OSError,KeyError,ValueError,IndexError,TypeError) as exc:
        errors.append(str(exc))
    return dict(status='FAIL' if errors else 'PASS_STATIC_ONLY',count=len(rows),legacy=sum(r['legacy_clipped'] for r in rows),rows=rows,errors=errors, gold_viewports=bool(gold_root))


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--project',type=Path,default=Path('.'))
    parser.add_argument('--gold-root',type=Path)
    parser.add_argument('--geometry',action='store_true')
    args=parser.parse_args()
    try:
        from johto_pilot_migration_audit import EXPECTED_ACTIVE_IDS, MAP_LAYOUTS
    except ImportError:
        from tools.johto_pilot_migration_audit import EXPECTED_ACTIVE_IDS, MAP_LAYOUTS
    result=audit_gold_geometry(args.project,args.gold_root) if args.geometry else audit(args.project,EXPECTED_ACTIVE_IDS,MAP_LAYOUTS)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(bool(result['errors']))
