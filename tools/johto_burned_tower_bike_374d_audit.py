#!/usr/bin/env python3
"""REF-374D BIKE-01: Burned Tower B1F Gold CAVE FLOOR-only mount gate.

Source-level check, not an RGBDS build or device test. Includes deterministic
negative mutations so a silently removed/loosened guard fails the same gate.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BIKE = 'home/rom0_relief_349.asm'
B1F = 'data/johto_burned_tower/REF348_b1f_runtime.asm'
ROLES = 'maps/johto_pilot/BurnedTowerB1F.gold_roles.bin'
GOLD_ROLES_SHA = '4938d44658712191e12424efa128537161a2d657e7982183d7fc1fbd18e48b97'


def check(ok: bool, name: str) -> None:
    if not ok:
        raise AssertionError(name)


def audit(root: Path = ROOT, *, overrides: dict[str, str] | None = None, gold: Path | None = None) -> int:
    overrides = overrides or {}
    def read(rel: str) -> str:
        return overrides.get(rel, (root / rel).read_text(encoding='utf-8'))

    bike = read(BIKE)
    below = read(B1F)
    roles = (root / ROLES).read_bytes()
    check(len(roles) == 20 * 18 and sha256(roles).hexdigest() == GOLD_ROLES_SHA,
          'Gold B1F role grid length / unchanged hash')
    role_counts = Counter(roles)
    check(role_counts == {0:178, 1:16, 2:1, 3:8, 4:4, 5:1, 6:26, 7:126},
          'Gold role classification changed')

    section = bike.split('IsBikeRidingAllowed::', 1)[1].split('INCLUDE "data/bike_riding_tilesets.asm"', 1)[0]
    dispatch = section.split('\n.legacyBike\n', 1)[0]
    new_entry = re.search(r'cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID\s+jp z, \.burnedTowerBike', dispatch)
    check(new_entry is not None and dispatch.count('cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID') == 1,
          'exact B1F stable-ID dispatch before legacy tileset fallback')
    check('cp JOHTO_BURNED_TOWER_1F_LOCAL_ID' not in dispatch and
          'JOHTO_BURNED_TOWER_B1F' not in read('data/bike_riding_tilesets.asm') and
          'JOHTO_BURNED_TOWER_1F' not in read('data/bike_riding_tilesets.asm'),
          'do not whitelist entire tower/tileset or enable 1F DUNGEON')
    check('cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID' in dispatch and
          'cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID' in dispatch and
          dispatch.count('jp z, .darkCaveBike') == 2 and
          'cp JOHTO_ICE_PATH_1F_LOCAL_ID' in dispatch,
          'other cave / Ice Path bike paths must survive')
    branch = section.split('\n.burnedTowerBike\n', 1)[1].split('\n.icePathBike\n', 1)[0]
    check(bool(re.search(r'ld a, \[wWalkBikeSurfState\]\s+cp 1\s+jr z, \.allowed\s+callab JohtoBurnedTowerB1FBikeFloorAllowed374D\s+ret', branch)),
          'mounted cave transfer preserved; new mount calls B1F floor guard')
    check('johtoBurnedTower' not in section.split('\n.darkCaveBike\n',1)[1].split('\n.burnedTowerBike\n',1)[0],
          'dark-cave logic must remain independent')

    helper = below.split('JohtoBurnedTowerB1FBikeFloorAllowed374D::', 1)[1].split('\n; Boulder push collision wrapper:', 1)[0]
    check(bool(re.search(r'ld a, \[wCurMap\]\s+cp JOHTO_RUNTIME_MAP_HANDLE\s+jr nz, \.deny', helper)) and
          bool(re.search(r'ld a, \[wCurRegion\]\s+cp MAP_REGION_JOHTO\s+jr nz, \.deny', helper)) and
          bool(re.search(r'ld a, \[wCurLocalMapID\]\s+cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID\s+jr nz, \.deny', helper)),
          'B1F guard must fail closed on map and region')
    helper_code = '\n'.join(line.split(';', 1)[0] for line in helper.splitlines())
    check(bool(re.search(r'push bc\s+push hl\s+ld a, \[wYCoord\]\s+ld b, a\s+ld a, \[wXCoord\]\s+ld c, a\s+call JohtoBurnedTowerB1FGetRoleAtBC\s+pop hl\s+pop bc\s+and a\s+jr z, \.allowed', helper_code)),
          'new mount must read current XY Gold role and accept only zero FLOOR')
    check(bool(re.search(r'\.deny\s+and a\s+ret\s+\.allowed\s+scf\s+ret', helper_code)),
          'return Carry=0 on deny, Carry=1 only on floor')
    check('DEF JOHTO_BURNED_TOWER_B1F_ROLE_FLOOR EQU 0' in below and
          'DEF JOHTO_BURNED_TOWER_B1F_ROLE_LADDER EQU 5' in below and
          'DEF JOHTO_BURNED_TOWER_B1F_ROLE_WALL EQU 7' in below,
          'role ABI unchanged')
    check(any(f'db "{v}"' in read('data/game_version.asm') for v in ('REF-374D@', 'REF-374E@', 'REF-374F@', 'REF-374G@', 'REF-374H@', 'REF-374I@', 'REF-374J@', 'REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374U@', 'REF-374V@')), 'development version')
    if gold:
        maps = (gold / 'data/maps/maps.asm').read_text()
        check(bool(re.search(r'map BurnedTowerB1F, TILESET_CAVE, CAVE, ', maps)) and
              bool(re.search(r'map BurnedTower1F, TILESET_TOWER, DUNGEON, ', maps)),
              'Gold original B1F CAVE vs 1F DUNGEON environments')
    return 9


def test_negative_injections(root: Path = ROOT, gold: Path | None = None) -> int:
    bike = (root / BIKE).read_text()
    below = (root / B1F).read_text()
    injections = [
        ({BIKE: bike.replace('cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID\n\tjp z, .burnedTowerBike',
                                   'cp JOHTO_BURNED_TOWER_1F_LOCAL_ID\n\tjp z, .burnedTowerBike', 1)}, '1F wrongly allowed'),
        ({BIKE: bike.replace('cp 1\n\tjr z, .allowed\n\tcallab JohtoBurnedTowerB1FBikeFloorAllowed374D',
                                   'cp 1\n\tjr z, .allowed\n\tjr .allowed\n\tcallab JohtoBurnedTowerB1FBikeFloorAllowed374D', 1)}, 'new mount bypasses floor'),
        ({B1F: below.replace('call JohtoBurnedTowerB1FGetRoleAtBC\n    pop hl\n    pop bc\n    and a ; zero only for Gold FLOOR role',
                                   'ld a, 0 ; forged floor\n    pop hl\n    pop bc\n    and a ; zero only for Gold FLOOR role', 1)}, 'wrong role lookup'),
        ({B1F: below.replace('and a ; zero only for Gold FLOOR role\n    jr z, .allowed',
                                   'cp 5 ; ladder becomes allowed\n    jr z, .allowed', 1)}, 'ladder permit'),
        ({B1F: below.replace('cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID\n    jr nz, .deny',
                                   'cp JOHTO_BURNED_TOWER_1F_LOCAL_ID\n    jr nz, .deny', 1)}, 'wrong map guard'),
        ({BIKE: bike.replace('jp z, .burnedTowerBike', 'jp z, .allowed', 1)}, 'B1F unconditional allow'),
    ]
    for override, label in injections:
        check(any(original != override.get(rel, original) for rel, original in ((BIKE,bike),(B1F,below))),
              'negative mutation did not change source: ' + label)
        try:
            audit(root, overrides=override, gold=gold)
        except AssertionError:
            continue
        raise AssertionError('injected fault escaped audit: ' + label)
    return len(injections)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--gold-root', type=Path, default=None)
    ap.add_argument('--skip-negative', action='store_true')
    args = ap.parse_args()
    n = audit(args.root, gold=args.gold_root)
    m = 0 if args.skip_negative else test_negative_injections(args.root, args.gold_root)
    print(f'REF-374D BIKE-01 PASS: {n} contract groups, {m} negative mutations rejected; no ROM build')
