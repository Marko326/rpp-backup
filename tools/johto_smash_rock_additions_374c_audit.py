#!/usr/bin/env python3
"""REF-374C: assert Gold-accurate Route40/Burned Tower 1F smashable-rock objects.

Source-only: no ROM assembly, bank-space proof, or phone verification. The
original Gold source may also be supplied via --gold-root for cross-validation.
"""
from __future__ import annotations
try:
    from .rpp_version import version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import version_at_least

import argparse
from pathlib import Path
import re

ROUTE = 'data/johto_west_sea_runtime.asm'
TOWER = 'data/johto_burned_tower/burned_tower_1f_runtime.asm'
FIELD = 'engine/overworld/field_moves.asm'
VERSION = 'data/game_version.asm'
ROUTE_ROLES = 'maps/johto_pilot/Route40.roles.bin'
TOWER_ROLES = 'maps/johto_pilot/BurnedTower1F.gold_roles.bin'
ORIGINAL = {
    ROUTE: [(7, 11), (6, 9), (7, 8)],
    TOWER: [(4, 3), (16, 13)],
}
OBJECT_RE = re.compile(
    r'^\s*object\s+SPRITE_SMASHABLE_ROCK\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*'
    r'STAY\s*,\s*SMASHABLE_ROCK_MOVEMENT_BYTE_2\s*,\s*(\$\w+)\s*(?:;.*)?$', re.M
)
ANY_OBJECT_RE = re.compile(r'^\s*object\s+[^\n]*SPRITE_SMASHABLE_ROCK[^\n]*$', re.M)


def segment(source: str, start: str, end: str) -> str:
    try:
        return source.split(start, 1)[1].split(end, 1)[0]
    except IndexError:
        return ''


def audit(root: Path, overrides: dict[str, str | bytes] | None = None,
          gold_root: Path | None = None) -> list[str]:
    overrides = overrides or {}
    issues: list[str] = []

    def read(path: str) -> bytes:
        source = overrides.get(path)
        return (source.encode() if isinstance(source, str) else source) if source is not None else (root / path).read_bytes()

    def require(ok: bool, detail: str) -> None:
        if not ok:
            issues.append(detail)

    route, tower, field, version = [read(x).decode() for x in (ROUTE, TOWER, FIELD, VERSION)]
    require(version_at_least(version, 'REF-374C'), 'REF-374C/D/E/F developer version incorrect')
    require('INCLUDE "data/johto_burned_tower/burned_tower_1f_runtime.asm"' in read('main.asm').decode(),
            'active Burned Tower 1F runtime was unlinked')
    require('INCLUDE "data/johto_west_sea_runtime.asm"' in read('main.asm').decode(),
            'active Route40 runtime was unlinked')

    for path, source, symbol, end, expected, marker, fallback, role_path, w, h, text_id in (
        (ROUTE, route, 'JohtoRoute40RuntimeObjects::', 'JohtoRoute41RuntimeObjects::', ORIGINAL[ROUTE],
         'db 3 ; Crystal Route40 rock positions, retain Gold smashable-rock object', 'dw JohtoRoute40SmashRockText374C', ROUTE_ROLES, 20, 36, '$2'),
        (TOWER, tower, 'JohtoBurnedTower1FRuntimeObjects::', '; Original Gold 16x16 role grid:', ORIGINAL[TOWER],
         'db 2 ; Gold breakable rocks only', 'dw JohtoBurnedTower1FSmashRockText374C', TOWER_ROLES, 20, 18, '$1'),
    ):
        obj = segment(source, symbol, end)
        require(bool(obj), path + ' active object section missing')
        require(marker in obj, path + ' object cardinality wrong')
        require(fallback in source, path + ' rock fallback text pointer missing')
        actual = [(int(x), int(y)) for x, y, ptr in OBJECT_RE.findall(obj)]
        require(actual == expected, path + ' Gold rock coordinates or order wrong (object macro is X,Y)')
        require(len(ANY_OBJECT_RE.findall(obj)) == len(expected), path + ' invalid rock sprite/codec/movement')
        require(all(ptr == text_id for _, _, ptr in OBJECT_RE.findall(obj)), path + ' wrong rock text ID')
        require(not re.search(r'\b(?:BOULDER_MOVEMENT_BYTE_2|SPRITE_BOULDER)\b', obj),
                path + ' Rock Smash objects must not be Strength boulders')
        grid = read(role_path)
        require(len(grid) == w * h, path + ' role table size changed')
        if len(grid) == w * h:
            for x, y in expected:
                require(grid[y * w + x] == 0, path + f' Gold rock at {(x,y)} no longer on FLOOR')

    route_obj = segment(route, 'JohtoRoute40RuntimeObjects::', 'JohtoRoute41RuntimeObjects::')
    require('db 1 ; Crystal Battle Tower entrance' in route_obj and 'db 1 ; Crystal Route40 sign position' in route_obj and
            'db 10, 14, 1' in route_obj, 'Route40 Crystal entrance/sign position contract changed')
    tower_obj = segment(tower, 'JohtoBurnedTower1FRuntimeObjects::', '; Original Gold 16x16 role grid:')
    require('db 14 ; Gold order:' in tower_obj and len(re.findall(r'JOHTO_REGISTERED_WARP_SELECTOR', tower_obj)) == 14,
            'Burned Tower original 14 warp ordinals changed')
    require('db 0 ; no signs' in tower_obj, 'Burned Tower sign contract changed')
    require('JohtoBurnedTowerFallEntryAnim' in read('data/johto_burned_tower/burned_tower_b1f_runtime.asm').decode(),
            'Burned Tower fall animations disconnected')

    interaction = segment(field, 'HandleBoulderInteraction::', 'RockSmashObjectInteraction373A:')
    for token in ('cp SMASHABLE_ROCK_MOVEMENT_BYTE_2', 'call RockSmashObjectInteraction373A'):
        require(token in interaction, 'common Rock Smash movement dispatch lost: ' + token)
    smash = segment(field, 'RockSmashObjectInteraction373A:', 'RockSmashPrepareVerticalMargins373O::')
    for token in ('call Text3_DrakesDeception', 'call RockSmashPrepareVerticalMargins373O',
                  'callba JohtoRockSmashGoldQuake373F', 'call RockSmashBlink373G'):
        require(token in smash, 'common rock shake/blink handler lost: ' + token)
    require(smash.find('call Text3_DrakesDeception') < smash.find('call RockSmashPrepareVerticalMargins373O')
            < smash.find('callba JohtoRockSmashGoldQuake373F'),
            'common rock text/edge-preparation/quake order changed')
    moon = read('data/mapObjects/MtMoonSquare.asm').decode()
    require('db $3 ; people' in moon and 'SPRITE_ROCK' not in moon and
            'SMASHABLE_ROCK_MOVEMENT_BYTE_2' not in moon,
            'MtMoonSquare must remain unchanged and without Gold Rock Smash object')

    if gold_root:
        for path, name in ((ROUTE, 'Route40.asm'), (TOWER, 'BurnedTower1F.asm')):
            gold_file = gold_root / 'maps' / name
            if not gold_file.is_file():
                issues.append(str(gold_file) + ' missing original Gold map')
                continue
            gold = segment(gold_file.read_text(), 'def_object_events', '\n\tdef_coord_events')
            if not gold:  # Gold has coord events before objects; parse through file end.
                gold = gold_file.read_text().split('def_object_events', 1)[-1]
            gold_coords = [(int(x), int(y)) for x, y in re.findall(
                r'^\s*object_event\s+(\d+)\s*,\s*(\d+)\s*,\s*SPRITE_ROCK\s*,\s*'
                r'SPRITEMOVEDATA_SMASHABLE_ROCK', gold, re.M)]
            require(gold_coords == ORIGINAL[path], name + ' original Gold rock coordinates changed')

    return issues


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument('--gold-root', type=Path)
    args = p.parse_args()
    problems = audit(args.root, gold_root=args.gold_root)
    for item in problems:
        print('FAIL:', item)
    if problems:
        return 1
    print('PASS: Route40 3 + Burned Tower 1F 2 Gold rocks, all FLOOR and common Rock Smash')
    print('PASS: Route40 sign / Burned Tower 14 warp ordinals preserved; Moon Square deferred')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
