#!/usr/bin/env python3
"""Audit Surf, Cut and ledge coverage across every active Johto pilot map.

Read-only source/Gold audit. It intentionally excludes staged-only maps and
never claims ROM-link or phone acceptance. Gold collision coordinates are read
from the supplied original Gold source through the shared decoder.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys

from johto_gold_door_audit import GoldCollisionIndex
from johto_surf_coverage_audit import read_active_maps, reference_cells
from johto_surf_preflight import check_project

HOP_ROLES = {
    'HOP_DOWN', 'HOP_DOWN_LEFT', 'HOP_DOWN_RIGHT',
    'HOP_LEFT', 'HOP_RIGHT', 'HOP_UP', 'HOP_UP_LEFT', 'HOP_UP_RIGHT',
}
LEDGE_TABLES = {
    'Route29': ('JOHTO_ROUTE_29_LOCAL_ID', 'JohtoPilotRoute29LedgeTiles'),
    'Route30': ('JOHTO_ROUTE_30_LOCAL_ID', 'JohtoPilotRoute29LedgeTiles'),
    'VioletCity': ('JOHTO_VIOLET_CITY_LOCAL_ID', 'JohtoPilotRoute29LedgeTiles'),
    'Route31': ('JOHTO_ROUTE_31_LOCAL_ID', 'JohtoPilotRoute31LedgeTiles'),
    'Route32': ('JOHTO_ROUTE_32_LOCAL_ID', 'JohtoPilotRoute31LedgeTiles'),
}
DUNGEON_LEDGE_TABLES = {
    'UnionCaveB1F': ('JOHTO_UNION_CAVE', 'JOHTO_UNION_CAVE_B1F_LOCAL_ID',
                    '.unionCaveB1F', 'JohtoUnionCaveB1FGoldHops'),
    'BurnedTowerB1F': ('JOHTO_BURNED_TOWER_B1F', 'JOHTO_BURNED_TOWER_B1F_LOCAL_ID',
                      '.burnedTowerB1F', 'JohtoBurnedTowerB1FGoldHops'),
    'DarkCaveVioletEntrance': ('JOHTO_DARK_CAVE', 'JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID',
                               '.darkCave', 'JohtoDarkCaveGoldHops'),
}
LEDGE_COORDINATE_TABLES = {
    'RuinsOfAlphOutside': ('JOHTO_RUINS_OF_ALPH_LOCAL_ID', 'JohtoAlphSouthHops',
                           '.ruinsHopTable', '.ruinsCoordinateHopLookup'),
    'Route33': ('JOHTO_ROUTE_33_LOCAL_ID', 'JohtoRoute33Hops', '.route33Modern', '.ruinsCoordinateHopLookup'),
    'Route37': ('JOHTO_ROUTE_37_LOCAL_ID', 'JohtoRoute37GoldHops', '.route37Gold', '.ruinsCoordinateHopLookup'),
    'Route38': ('JOHTO_ROUTE_38_LOCAL_ID', 'JohtoRoute38GoldHops', '.route38Gold', '.ruinsCoordinateHopLookup'),
    'Route39': ('JOHTO_ROUTE_39_LOCAL_ID', 'JohtoRoute39GoldHops', '.route39Gold', '.ruinsCoordinateHopLookup'),
    'EcruteakCity': ('JOHTO_ECRUTEAK_CITY_LOCAL_ID', 'JohtoEcruteakGoldHops', '.ecruteakGold', '.ruinsCoordinateHopLookup'),
    'AzaleaTown': ('JOHTO_AZALEA_TOWN_LOCAL_ID', 'JohtoAzaleaGoldHops', '.route33Modern', '.ruinsCoordinateHopLookup'),
    'MahoganyTown': ('JOHTO_MAHOGANY_TOWN_LOCAL_ID', 'JohtoMahoganyGoldHops', '.mahoganyGold', '.ruinsCoordinateHopLookup'),
    'Route43': ('JOHTO_ROUTE_43_LOCAL_ID', 'JohtoRoute43GoldHops', '.route43Gold', '.ruinsCoordinateHopLookup'),
    'LakeOfRage': ('JOHTO_LAKE_OF_RAGE_LOCAL_ID', 'JohtoLakeOfRageGoldHops', '.lakeOfRageGold', '.ruinsCoordinateHopLookup'),
    'Route44': ('JOHTO_ROUTE_44_LOCAL_ID', 'JohtoRoute44GoldHops', '.route44Gold', '.ruinsCoordinateHopLookup'),
    'BlackthornCity': ('JOHTO_BLACKTHORN_CITY_LOCAL_ID', 'JohtoBlackthornGoldHops', '.blackthornGold', '.ruinsCoordinateHopLookup'),
    'Route45': ('JOHTO_ROUTE_45_LOCAL_ID', 'JohtoRoute45GoldHops', '.route45Gold', '.ruinsCoordinateHopLookup'),
    'Route46': ('JOHTO_ROUTE_46_LOCAL_ID', 'JohtoRoute46GoldHops', '.route46Gold', '.ruinsCoordinateHopLookup'),
}


def _id_values(root: Path) -> dict[str, int]:
    text = '\n'.join((root / f).read_text(encoding='utf8') for f in (
        'constants/region_map_constants.asm', 'constants/johto_fixed_map_ids.asm'))
    values = {}
    for symbol, raw in re.findall(
            r'^DEF\s+(JOHTO_\w+_LOCAL_ID)\s+EQU\s+(\$[\da-fA-F]+|\d+)\b', text, re.M):
        values[symbol] = int(raw[1:], 16) if raw.startswith('$') else int(raw)
    return values


def _cut_records(root: Path, active: list[dict]) -> tuple[dict[str, set[tuple[int, int, int]]], list[str]]:
    source = (root / 'engine/johto_violet_field_skills.asm').read_text(encoding='utf8')
    ids = _id_values(root)
    active_by_id = {r['stable_id']: r['map'] for r in active}
    records: dict[str, set[tuple[int, int, int]]] = {r['map']: set() for r in active}
    errors: list[str] = []
    try:
        body = source.split('JohtoRoutesGoldCutCells::', 1)[1].split(
            'JohtoRoutesGoldCutCellsEnd::', 1)[0]
    except IndexError:
        return records, ['missing JohtoRoutesGoldCutCells table']
    for symbol, y, x, block in re.findall(
            r'(?m)^\s*db\s+(JOHTO_\w+_LOCAL_ID)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*\$([\da-fA-F]+)', body):
        if symbol not in ids or ids[symbol] not in active_by_id:
            errors.append(f'Cut record uses non-active ID symbol: {symbol}')
            continue
        records[active_by_id[ids[symbol]]].add((int(y), int(x), int(block, 16)))
    # Violet's long-standing single tree uses its dedicated helper instead of
    # the shared route table; its full coordinate/live-block contract has its
    # own regression test and is checked here as an explicit exact record.
    violet = source.split('JohtoVioletCutTreeAhead::', 1)
    if len(violet) != 2:
        errors.append('missing JohtoVioletCutTreeAhead')
    else:
        body = violet[1].split('\nJohtoRoutesGoldCutCells::', 1)[0]
        required = ('call JohtoVioletIsActive', 'cp 36', 'cp 18', 'cp 20',
                    'cp 37', 'cp 19', 'cp 35', 'cp $63')
        missing = [x for x in required if x not in body]
        if missing:
            errors.append('Violet Cut helper missing exact Gold guard(s): ' + ', '.join(missing))
        elif 'VioletCity' in records:
            records['VioletCity'].add((19, 36, 0x63))
    return records, errors


def _ledge_table_for_map(source: str, map_name: str) -> str | None:
    # Route33/Azalea retain coordinate guarding, while accepted ILEX-217
    # uses real cloned front-tile pairs to trigger the common executor.
    if map_name == 'IlexForest':
        body=source.split('\n.ilexForestModern\n', 1)[1].split('\n.johtoPilot', 1)[0]
        required=('cp JOHTO_ILEX_FOREST_LOCAL_ID','ld hl, JohtoIlexForestLedgeTiles',
                  'jp .checkPairs')
        if not all(part in body for part in required):
            return None
        block=source.split('JohtoIlexForestLedgeTiles:',1)[-1].split('JohtoIlexForestGoldHops:',1)[0]
        expected=(('DOWN','$05','$40','DOWN'),('LEFT','$05','$41','LEFT'),('RIGHT','$05','$42','RIGHT'))
        pairs=re.findall(r'db\s+SPRITE_FACING_(DOWN|LEFT|RIGHT)\s*,\s*(\$[\da-fA-F]+)\s*,\s*(\$[\da-fA-F]+)\s*,\s*D_(DOWN|LEFT|RIGHT)',block)
        if tuple(pairs)!=expected:
            return None
        return 'JohtoIlexForestLedgeTiles'
    if map_name in ('Route33', 'AzaleaTown'):
        expected = {'Route33': ('JOHTO_MODERN', 'JOHTO_ROUTE_33_LOCAL_ID', 'JohtoRoute33Hops'),
                    'AzaleaTown': ('JOHTO_MODERN', 'JOHTO_AZALEA_TOWN_LOCAL_ID', 'JohtoAzaleaGoldHops')}
        tileset, local, table = expected[map_name]
        body = source.split('HandleLedges:', 1)[-1].split('LedgeTiles:', 1)[0]
        if not re.search(rf'(?m)^\s*cp {re.escape(tileset)}\s*$', body):
            return None
        if not re.search(rf'(?m)^\s*cp {re.escape(local)}\s*$', body):
            return None
        if not re.search(rf'(?m)^\s*ld hl, {re.escape(table)}\s*\n\s*jp \.ruinsCoordinateHopLookup', body):
            return None
        return table
    if map_name in DUNGEON_LEDGE_TABLES:
        tileset, symbol, label, table = DUNGEON_LEDGE_TABLES[map_name]
        head = source.split('HandleLedges:', 1)[1].split('\n.route33Modern\n', 1)[0]
        dispatch = (re.search(rf'(?m)^\s*cp {re.escape(tileset)}\s*\n\s*jp z, {re.escape(label)}\s*$', head)
                    and re.search(rf'(?ms)^{re.escape(label)}\s*$\n(?:(?!^\.).*\n)*?\s*cp {re.escape(symbol)}\s*\n\s*ret nz\s*\n\s*ld hl, {re.escape(table)}\s*\n\s*jp \.ruinsCoordinateHopLookup', head))
        return table if dispatch else None
    if map_name in LEDGE_COORDINATE_TABLES:
        symbol, table, dispatch_label, lookup_label = LEDGE_COORDINATE_TABLES[map_name]
        body = source.split('HandleLedges:', 1)[1]
        dispatch = re.search(
            rf'(?m)^\s*cp {re.escape(symbol)}\s*\n\s*(?:jr|jp) z, {re.escape(dispatch_label)}\s*$',
            body)
        if not dispatch:
            return None
        # Match the actual label, not the `jr/jp z, .label` branch operand.
        # Otherwise a preceding handler can cause a false negative.
        target_label = re.search(rf'(?m)^{re.escape(dispatch_label)}\s*$', source)
        if not target_label:
            return None
        target = source[target_label.end():]
        if re.search(rf'(?m)^\s*ld hl, {re.escape(table)}\s*\n\s*(?:jr|jp) {re.escape(lookup_label)}\s*$', target):
            return table
        return None
    if map_name not in LEDGE_TABLES:
        return None
    symbol, table = LEDGE_TABLES[map_name]
    body = source.split('HandleLedges:', 1)[1]
    match = re.search(r'(?ms)^\.johtoPilot\s*$\n(.*?)(?=^\.checkPairs\s*$)', body)
    if not match:
        return None
    dispatch = match.group(1)
    if map_name in ('Route29', 'Route30', 'VioletCity'):
        if re.search(rf'(?m)^\s*cp {re.escape(symbol)}\s*\n\s*(?:jr|jp) z, \.supportedJohtoLedges\s*$', dispatch):
            return table if table in dispatch else None
        return None
    if map_name == 'Route31':
        if re.search(rf'(?m)^\s*cp {re.escape(symbol)}\s*\n\s*(?:jr|jp) z, \.route31PairTable\s*$', dispatch):
            return table if table in dispatch else None
        return None
    if re.search(rf'(?m)^\s*cp {re.escape(symbol)}\s*\n\s*(?:jr|jp) z, \.route31PairTable\s*$', dispatch):
        return table if table in dispatch else None
    return None


def _landing_guard_has_route_table(source: str, map_name: str) -> bool:
    """Confirm the shared post-hop overrun guard dispatches the exact Gold table."""
    expected = {
        'UnionCaveB1F': ('JOHTO_UNION_CAVE_B1F_LOCAL_ID', '.unionCaveB1F', 'JohtoUnionCaveB1FGoldHops'),
        'BurnedTowerB1F': ('JOHTO_BURNED_TOWER_B1F_LOCAL_ID', '.burnedTowerB1F', 'JohtoBurnedTowerB1FGoldHops'),
        'DarkCaveVioletEntrance': ('JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID', '.darkCave', 'JohtoDarkCaveGoldHops'),
        'Route45': ('JOHTO_ROUTE_45_LOCAL_ID', '.route45', 'JohtoRoute45GoldHops'),
        'Route46': ('JOHTO_ROUTE_46_LOCAL_ID', '.route46', 'JohtoRoute46GoldHops'),
    }.get(map_name)
    if expected is None:
        return True
    symbol, label, table = expected
    if 'JohtoSouthHopLandingGuard::' not in source:
        return False
    tail = source.split('JohtoSouthHopLandingGuard::', 1)[1]
    end = re.search(r'(?m)^LoadHoppingShadowOAM::?\s*$', tail)
    if not end:
        return False
    body = tail[:end.start()]
    dispatch = re.search(rf'(?m)^\s*cp {re.escape(symbol)}\s*\n\s*jp z, {re.escape(label)}\s*$', body)
    if not dispatch:
        return False
    target = re.search(rf'(?m)^{re.escape(label)}\s*\n\s*ld hl, {re.escape(table)}\s*\n\s*jp \.scan\s*$', body)
    return target is not None


def _coordinate_hop_entries(source: str, table: str) -> set[tuple[int, int, str]]:
    match = re.search(
        rf'(?ms)^{re.escape(table)}:\s*\n(.*?)(?=^[A-Za-z][A-Za-z0-9]*Hops:|^LoadHoppingShadowOAM:)',
        source)
    if not match:
        return set()
    return {(int(x), int(y), direction) for x, y, direction in re.findall(
        r'(?m)^\s*db\s+(\d+)\s*,\s*(\d+)\s*,\s*PLAYER_DIR_(DOWN|LEFT|RIGHT)\s*$',
        match.group(1))}


def _gold_safe_hop_directions(cells: dict[tuple[int, int], dict]) -> set[tuple[int, int, str]]:
    """Return Gold-directed HOPs with a solid intervening barrier and safe landing.

    Downhill chains may land on another Gold HOP only when each following tier
    has its own wall and eventually reaches ordinary floor. Sideways jumps
    must land directly on FLOOR/TALL_GRASS.
    """
    width = max(x for x, _ in cells) + 1
    height = max(y for _, y in cells) + 1
    roles = {
        'HOP_DOWN': ((0, 1, 'DOWN'),),
        'HOP_LEFT': ((-1, 0, 'LEFT'),),
        'HOP_RIGHT': ((1, 0, 'RIGHT'),),
        'HOP_DOWN_LEFT': ((0, 1, 'DOWN'), (-1, 0, 'LEFT')),
        'HOP_DOWN_RIGHT': ((0, 1, 'DOWN'), (1, 0, 'RIGHT')),
    }

    def role_at(x: int, y: int) -> str | None:
        cell = cells.get((x, y))
        return cell['role'] if cell else None

    def safe_down_chain(x: int, y: int) -> bool:
        for _ in range(height // 2 + 1):
            role = role_at(x, y)
            if role in {'FLOOR', 'TALL_GRASS'}:
                return True
            if role not in {'HOP_DOWN', 'HOP_DOWN_LEFT', 'HOP_DOWN_RIGHT'}:
                return False
            if y + 2 >= height or role_at(x, y + 1) not in {'WALL', 'UP_WALL'}:
                return False
            y += 2
        return False

    result = set()
    for (x, y), cell in cells.items():
        for dx, dy, direction in roles.get(cell['role'], ()):
            barrier = role_at(x + dx, y + dy)
            landing = role_at(x + 2 * dx, y + 2 * dy)
            if barrier not in {'WALL', 'UP_WALL'}:
                continue
            if dy == 1:
                safe = safe_down_chain(x + 2 * dx, y + 2 * dy)
            else:
                safe = landing in {'FLOOR', 'TALL_GRASS'}
            if safe:
                result.add((x, y, direction))
    return result


def audit(root: Path, gold_root: Path) -> dict:
    root, gold_root = root.resolve(), gold_root.resolve()
    active = read_active_maps(root)
    gold = GoldCollisionIndex(gold_root)
    contract = json.loads((root / 'tools/johto_surf_contracts.json').read_text(encoding='utf8'))
    surf_errors = check_project(root, contract, gold_root)
    if surf_errors:
        raise ValueError('Surf preflight failed: ' + '; '.join(surf_errors))
    surf_maps = {entry['gold_map']: entry for entry in contract['maps']}
    # The new south maps use a strict Gold quadrant role-grid predicate,
    # audited separately across every Gold WATER cell in all Surf entrypaths.
    from johto_south_spatial_surf_audit import audit as audit_south_spatial
    spatial = audit_south_spatial(root, gold_root)
    if spatial['status'] != 'PASS_STATIC_ONLY':
        raise ValueError('South spatial Surf audit: ' + '; '.join(spatial['errors']))
    for name in ('IlexForest', 'Route34', 'GoldenrodCity'):
        surf_maps[name] = {'gold_map': name, 'dispatch': 'JohtoSouthGoldWaterProbe'}
    # MAP-283: Route35 is scanned with the same Gold WATER predicate as
    # the mature southern maps; a missing active-map dispatch is an error.
    spatial_dispatch = (root / 'engine/johto_south_geometry.asm').read_text(encoding='utf8')
    if ('cp JOHTO_ROUTE_35_LOCAL_ID' in spatial_dispatch and
        'JohtoNorthRoute35Roles:: INCBIN "maps/johto_pilot/Route35.roles.bin"' in spatial_dispatch and
        any(r['map'] == 'Route35' for r in active)):
        surf_maps['Route35'] = {'gold_map': 'Route35', 'dispatch': 'JohtoSouthGoldWaterProbe'}
    # Ecruteak 20 Gold WATER cells are represented by numeric role=2, not generic tile ID.
    # Validate both runtime role source AND reachable Gold water helper before registering.
    spatial = (root / 'engine/johto_south_geometry.asm').read_text(encoding='utf8')
    surf_runtime = (root / 'engine/johto_violet_field_skills.asm').read_text(encoding='utf8')
    if (any(r['map'] == 'EcruteakCity' for r in active)
        and 'cp JOHTO_ECRUTEAK_CITY_LOCAL_ID' in spatial
        and 'JohtoEcruteakRoles:: INCBIN "maps/johto_pilot/EcruteakCity.roles.bin"' in spatial
        and 'JohtoSouthGoldWaterProbe' in surf_runtime
        and (root / 'maps/johto_pilot/EcruteakCity.roles.bin').is_file()
        and (root / 'maps/johto_pilot/EcruteakCity.roles.bin').read_bytes().count(2) == 20):
        surf_maps['EcruteakCity'] = {'gold_map': 'EcruteakCity', 'dispatch': 'JohtoSouthGoldWaterProbe'}
    # MAP-297: Olivine uses the same numeric Gold role-grid Surf path.
    if (any(r['map'] == 'OlivineCity' for r in active)
        and 'cp JOHTO_OLIVINE_CITY_LOCAL_ID' in spatial
        and 'JohtoOlivineRoles:: INCBIN "maps/johto_pilot/OlivineCity.roles.bin"' in spatial
        and 'cp JOHTO_OLIVINE_CITY_LOCAL_ID' in surf_runtime
        and 'JohtoSouthGoldWaterProbe' in surf_runtime
        and (root / 'maps/johto_pilot/OlivineCity.roles.bin').is_file()
        and (root / 'maps/johto_pilot/OlivineCity.roles.bin').read_bytes().count(2) == 406):
        surf_maps['OlivineCity'] = {'gold_map': 'OlivineCity', 'dispatch': 'JohtoSouthGoldWaterProbe'}
    # MAP-299: Route40/41/Cianwood use the dedicated Bank $52 west-sea
    # role-grid probe. Register only when the live selector, movement branch,
    # exact role grid and expected Gold WATER cardinality are all present.
    west = (root / 'data/johto_west_sea_runtime_299.asm').read_text(encoding='utf8')
    west_contracts = (
        ('Route40', 'JOHTO_ROUTE_40_LOCAL_ID', 466),
        ('Route41', 'JOHTO_ROUTE_41_LOCAL_ID', 1699),
        ('CianwoodCity', 'JOHTO_CIANWOOD_CITY_LOCAL_ID', 519),
    )
    for map_name, symbol, water_count in west_contracts:
        grid = root / 'maps/johto_pilot' / f'{map_name}.roles.bin'
        if (any(r['map'] == map_name for r in active)
            and f'cp {symbol}' in west
            and f'INCBIN "maps/johto_pilot/{map_name}.roles.bin"' in west
            and f'cp {symbol}' in surf_runtime
            and 'JohtoWestSeaGoldWaterProbe' in surf_runtime
            and grid.is_file() and grid.read_bytes().count(2) == water_count):
            surf_maps[map_name] = {'gold_map': map_name, 'dispatch': 'JohtoWestSeaGoldWaterProbe'}
    # MAP-300: Route42's 120 Gold WATER cells use the dedicated Bank $53 east
    # role-grid predicate.  The gate and Mahogany are dry and need no Surf row.
    east = (root / 'data/johto_east_runtime_300.asm').read_text(encoding='utf8')
    route42_grid = root / 'maps/johto_pilot/Route42.roles.bin'
    if (any(r['map'] == 'Route42' for r in active)
        and 'cp JOHTO_ROUTE_42_LOCAL_ID' in east
        and 'INCBIN "maps/johto_pilot/Route42.roles.bin"' in east
        and 'cp JOHTO_ROUTE_42_LOCAL_ID' in surf_runtime
        and 'JohtoEastGoldWaterProbe' in surf_runtime
        and route42_grid.is_file() and route42_grid.read_bytes().count(2) == 120):
        surf_maps['Route42'] = {'gold_map': 'Route42', 'dispatch': 'JohtoEastGoldWaterProbe'}
    # REF-317/318: Route43 and Lake of Rage extend the same Bank $53 role-grid
    # Surf path. Register only when the live selector and exact role cardinality
    # agree, so a missing dispatch cannot be hidden by the separate manifest audit.
    for map_name, symbol, water_count in (
        ('Route43', 'JOHTO_ROUTE_43_LOCAL_ID', 72),
        ('LakeOfRage', 'JOHTO_LAKE_OF_RAGE_LOCAL_ID', 300),
        ('Route44', 'JOHTO_ROUTE_44_LOCAL_ID', 120),
        ('BlackthornCity', 'JOHTO_BLACKTHORN_CITY_LOCAL_ID', 80),
        ('Route45', 'JOHTO_ROUTE_45_LOCAL_ID', 16),
    ):
        grid = root / 'maps/johto_pilot' / f'{map_name}.roles.bin'
        role_source = (east + ((root/'data/johto_blackthorn_runtime_326.asm').read_text() if (root/'data/johto_blackthorn_runtime_326.asm').is_file() else '') +
                       ((root/'data/johto_south_chain_runtime_328.asm').read_text() if (root/'data/johto_south_chain_runtime_328.asm').is_file() else ''))
        if (any(r['map'] == map_name for r in active)
            and f'cp {symbol}' in east
            and f'INCBIN "maps/johto_pilot/{map_name}.roles.bin"' in role_source
            and f'cp {symbol}' in surf_runtime
            and 'JohtoEastGoldWaterProbe' in surf_runtime
            and grid.is_file() and grid.read_bytes().count(2) == water_count):
            surf_maps[map_name] = {'gold_map': map_name, 'dispatch': 'JohtoEastGoldWaterProbe'}
    # REF-349: register dedicated cave Surf only after a strict Gold role-grid
    # and executable A/item, movement/shore, and exit/ledge audit passes.
    if any(r['map']=='DarkCaveVioletEntrance' for r in active):
        from johto_dark_cave_stage2_audit import check as check_dark_cave
        if not check_dark_cave(root):
            surf_maps['DarkCaveVioletEntrance'] = {'gold_map':'DarkCaveVioletEntrance', 'dispatch':'JohtoDarkCaveSurfDecision'}
    cut_records, cut_errors = _cut_records(root, active)
    ledges = (root / 'engine/overworld/ledges.asm').read_text(encoding='utf8')
    rows = []
    errors = list(cut_errors)
    for item in active:
        name = item['map']
        cells = reference_cells(root, item, gold)
        water = {(c['y'], c['x']) for c in cells.values() if c['role'] == 'WATER'}
        trees = {(c['y'], c['x'], c['block_id']) for c in cells.values()
                 if c['role'] == 'CUT_TREE'}
        hops = [c for c in cells.values() if c['role'] in HOP_ROLES]
        if item['exact_gold']:
            source_path = root / item['source_asset']
            original = gold.gold / 'maps' / gold.block_files[name]
            if source_path.read_bytes() != original.read_bytes():
                errors.append(f'{name}: Gold source .blk mismatch')
        if not water:
            surf_status = 'NO_WATER'
        elif name in surf_maps:
            surf_status = 'REGISTERED'
        else:
            surf_status = 'MISSING_SURF'
            errors.append(f'{name}: {len(water)} Gold WATER cells lack Surf contract')
        if not trees:
            cut_status = 'NO_CUT_TREE'
        elif cut_records.get(name, set()) == trees:
            cut_status = 'REGISTERED'
        else:
            cut_status = 'MISSING_OR_MISMATCHED_CUT'
            errors.append(f'{name}: Cut mismatch; expected {sorted(trees)}, got {sorted(cut_records.get(name, set()))}')
        if not hops:
            ledge_status = 'NO_HOPS'
            ledge_table = None
        else:
            ledge_table = _ledge_table_for_map(ledges, name)
            if not ledge_table:
                ledge_status = 'MISSING_LEDGE_DISPATCH'
                errors.append(f'{name}: {len(hops)} Gold HOP cells lack a map-specific ledge handler')
            elif name == 'IlexForest':
                # Exact clone/pair proof is performed by the source and
                # geometry audits; Gold still supplies all 10 legal hops.
                if len(_gold_safe_hop_directions(cells)) == 10:
                    ledge_status = 'REGISTERED'
                else:
                    ledge_status = 'MISMATCHED_GOLD_HOPS'
                    errors.append('IlexForest: expected exactly ten Gold-directed hops')
            elif name == 'DarkCaveVioletEntrance':
                # Runtime takeoff is adjacent to the Gold HOP cell. The
                # dedicated stage2 audit derives and verifies all 26 takeoffs,
                # the executable map dispatch and shared landing guard.
                from johto_dark_cave_stage2_audit import check as check_dark_cave
                issues=check_dark_cave(root)
                if issues:
                    ledge_status='MISMATCHED_GOLD_HOPS'
                    errors.extend(f'{name}: '+msg for msg in issues)
                else:
                    ledge_status='REGISTERED'
            elif name in LEDGE_COORDINATE_TABLES or name in DUNGEON_LEDGE_TABLES:
                actual = _coordinate_hop_entries(ledges, ledge_table)
                expected = _gold_safe_hop_directions(cells)
                landing_guard_ok = _landing_guard_has_route_table(ledges, name)
                if actual == expected and landing_guard_ok:
                    ledge_status = 'REGISTERED'
                else:
                    ledge_status = 'MISSING_OR_MISMATCHED_COORDINATE_HOPS'
                    missing = sorted(expected - actual)
                    extra = sorted(actual - expected)
                    errors.append(f'{name}: Gold directed HOP mismatch; missing={missing}, extra={extra}')
                    if not landing_guard_ok:
                        errors.append(f'{name}: shared post-hop landing guard does not dispatch {ledge_table}')
            else:
                ledge_status = 'REGISTERED'
        rows.append({
            'slot': item['slot'], 'stable_id': item['stable_id'], 'map': name,
            'water_cells': len(water), 'surf': surf_status,
            'cut_trees': len(trees), 'cut': cut_status,
            'hop_cells': len(hops), 'ledge': ledge_status, 'ledge_table': ledge_table,
            **({'safe_hop_directions': len(_gold_safe_hop_directions(cells))}
               if name in LEDGE_COORDINATE_TABLES or name in DUNGEON_LEDGE_TABLES and hops else {}),
        })
    totals = {
        'active_maps': len(active),
        'water_cells': sum(r['water_cells'] for r in rows),
        'cut_trees': sum(r['cut_trees'] for r in rows),
        'hop_cells': sum(r['hop_cells'] for r in rows),
    }
    return {
        'schema_version': 1,
        'gold_root': str(gold.gold),
        'status': 'PASS' if not errors else 'FAIL',
        'totals': totals, 'rows': rows, 'errors': errors,
        'runtime_verified': False, 'rom_built': False, 'phone_accepted': False,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--gold', type=Path, default=Path(os.environ['GOLD_SOURCE_ROOT'])
                        if os.environ.get('GOLD_SOURCE_ROOT') else None)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    if args.gold is None:
        parser.error('--gold /path/to/pokegold required')
    try:
        result = audit(args.root, args.gold)
    except (OSError, ValueError, KeyError, IndexError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print('Active Johto field-move coverage (Gold source vs current project):')
        print('Map                  WATER Surf          CUT Cut                HOP Ledge')
        for r in result['rows']:
            print(f"{r['map']:<21} {r['water_cells']:>5} {r['surf']:<14} "
                  f"{r['cut_trees']:>3} {r['cut']:<21} {r['hop_cells']:>3} {r['ledge']}")
        print('Totals:', json.dumps(result['totals'], ensure_ascii=False))
        print('Status:', result['status'])
        if result['errors']:
            for err in result['errors']:
                print('FAIL:', err, file=sys.stderr)
        print('NOTE: source/static coverage only; no ROM build or phone acceptance')
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
