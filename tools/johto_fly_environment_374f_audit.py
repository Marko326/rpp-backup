#!/usr/bin/env python3
"""REF-374F: Flight requires an outside map (Gold ROUTE/TOWN) in all regions.

Static source contract + negative mutations, not ROM assembly or device testing.
The original 70 slots are frozen; slot70 is Mt Mortar CAVE, not a newly
invented whitelist; a newly activated map must update this contract deliberately.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MENU = 'engine/menu/start_sub_menus.asm'
HELPER = 'home/rom0_relief_349.asm'
RUNTIME = 'engine/johto_pilot_runtime.asm'
VERSION = 'data/game_version.asm'
OUTDOOR_SLOTS = frozenset((0, 1, 2, 3, 4, 6, 8, 10, 12, 14, 15, 19, 20,
                           22, 23, 26, 27, 29, 30, 31, 32, 33, 34, 36,
                           37, 39, 41, 42, 43, 44, 45))


def read(root: Path, rel: str, overrides: dict[str, str]):
    return overrides.get(rel, (root / rel).read_text(encoding='utf-8'))


def instructions(source: str):
    """Normalize ASM spacing and strip comments without changing branch order."""
    return [re.sub(r'\s+', '', line.split(';', 1)[0]) for line in source.splitlines()
            if line.split(';', 1)[0].strip()]


def audit(root: Path = ROOT, overrides: dict[str, str] | None = None, gold: Path | None = None):
    overrides = overrides or {}
    menu = read(root, MENU, overrides)
    helper = read(root, HELPER, overrides)
    runtime = read(root, RUNTIME, overrides)
    version = read(root, VERSION, overrides)
    checks = 0

    def require(test, msg):
        nonlocal checks
        assert test, msg
        checks += 1

    require(any(f'db "{v}"' in version for v in ('REF-374F@', 'REF-374G@', 'REF-374H@', 'REF-374I@', 'REF-374J@', 'REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374U@', 'REF-374V@')), 'REF-374F/G development version required')
    fly = menu.split('\n.fly\n', 1)[1].split('\n.cannotFlyHere\n', 1)[0]
    # Verifies badge -> 3 historical Kanto exceptions -> shared outdoor gate.
    # Any direct Johto/region bypass or inverted Z condition changes this trace.
    require(instructions(fly) == [
        'bit2,a', 'jpz,.newBadgeRequired', 'lda,[wCurMap]',
        'cpMT_MOON_SQUARE', 'jrz,.canFly',
        'cpVIRIDIAN_FOREST', 'jrz,.canFly',
        'cpCELADON_MART_ROOF', 'jrz,.canFly',
        'callabCheckIfInOutsideMap', 'jrz,.canFly',
    ], 'Fly permission trace must be badge + three Kanto exceptions + outdoor check')
    require('call ChooseFlyDestination' in menu.split('\n.canFly\n', 1)[1].split('\n.cut\n', 1)[0],
            'Fly destination selection must stay intact')
    require('ld hl,.cannotFlyHereText' in menu.split('\n.cannotFlyHere\n',1)[1].split('\n.canFly\n',1)[0],
            'Denied Fly must show original text')

    outside = helper.split('CheckIfInOutsideMap::', 1)[1].split('IsBikeRidingAllowed::', 1)[0]
    want = ['lda,[wCurMap]', 'cpJOHTO_RUNTIME_MAP_HANDLE', 'jrnz,.legacyTileset',
            'lda,[wCurRegion]', 'cpMAP_REGION_JOHTO', 'jrnz,.legacyTileset',
            'callabJohtoPilotGetOutdoorFlag', 'lda,e', 'cp1', 'ret',
            '.legacyTileset', 'lda,[wCurMapTileset]', 'anda', 'retz',
            'cpPLATEAU', 'ret']
    require(instructions(outside) == want, 'Outside helper must query stable Johto map ID and retain Kanto tileset rule')
    get_flag = runtime.split('JohtoPilotGetOutdoorFlag::',1)[1].split('JohtoPilotGetTownMapLandmark::',1)[0]
    require(instructions(get_flag) == [
        'lda,[wCurRegion]', 'cpMAP_REGION_JOHTO', 'jpnz,SoftReset',
        'lda,[wCurLocalMapID]', 'lde,a', 'callJohtoPilotGetMapProfile',
        'lde,[hl]', 'ret'
    ], 'Outdoor lookup must use local stable map ID and fail closed')
    lookup = runtime.split('JohtoPilotGetMapProfile::',1)[1].split('JohtoPilotGetOutdoorFlag::',1)[0]
    require('cp JOHTO_INVALID_ACTIVE_SLOT' in lookup and 'jp z, SoftReset' in lookup,
            'Unregistered local maps must not be accepted')
    profiles = runtime.split('JohtoPilotMapProfiles::', 1)[1].split('JohtoPilotMapProfilesEnd::', 1)[0]
    rows = re.findall(r'(?m)^\s*johto_map_profile\s+([01])\s*,', profiles)
    require(len(rows) == 74 and 'NUM_JOHTO_ACTIVE_MAPS * JOHTO_MAP_PROFILE_BYTES' in runtime,
            '72 active maps with append-only slot71 CAVE outdoor=0')
    outdoor = frozenset(i for i, bit in enumerate(rows) if bit == '1')
    require(outdoor == OUTDOOR_SLOTS, 'Gold environment flags must match registered 31 outdoor / 40 non-outdoor maps')
    require(all((i in OUTDOOR_SLOTS) == (rows[i] == '1') for i in range(74)),
            'Every registered Johto slot must return correct flight permission')
    require(all(rows[i] == '0' for i in (70,71,72,73)), 'Mt Mortar both Gold CAVE maps must reject Fly')
    # Critical explicit representative coverage: caves, gates, tower, centers.
    require(all(rows[i] == '0' for i in (5, 7, 13, 17, 21, 24, 40, 47, 57, 59, 61, 62, 63, 64, 65, 66, 67, 68, 69)),
            'Houses/gates/caves/Ice Path/Burned Tower must all reject Fly')
    require(all(rows[i] == '1' for i in (0, 4, 22, 31, 32, 33, 34, 41, 43, 44, 45)),
            'Towns and active routes must remain eligible')
    if gold is not None:
        evt = (gold / 'engine/events/overworld.asm').read_text(encoding='utf-8')
        home = (gold / 'home/map.asm').read_text(encoding='utf-8')
        require('call GetMapEnvironment\n\tcall CheckOutdoorMap' in evt and
                'CheckOutdoorMap::\n\tcp ROUTE\n\tret z\n\tcp TOWN\n\tret' in home,
                'Gold should allow Fly on ROUTE/TOWN, not CAVE/DUNGEON/INDOOR')
    return checks, len(outdoor), len(rows) - len(outdoor)


def negatives(root: Path = ROOT, gold: Path | None = None):
    source = {f: (root / f).read_text(encoding='utf-8') for f in (MENU, HELPER, RUNTIME)}
    changes = [
        # Re-introduce a Johto-wide bypass, even while keeping the normal gate.
        (MENU, '\tcallab CheckIfInOutsideMap',
         '\tld a, [wCurRegion]\n\tcp MAP_REGION_JOHTO\n\tjr z, .canFly\n\tcallab CheckIfInOutsideMap'),
        (MENU, '\tcallab CheckIfInOutsideMap\n\tjr z,.canFly',
         '\tcallab CheckIfInOutsideMap\n\tjr nz,.canFly'),
        (MENU, '\tcallab CheckIfInOutsideMap', '\tjp .canFly'),
        (MENU, '\tjp z,.newBadgeRequired', '\tjp nz,.newBadgeRequired'),
        (MENU, '\tcp CELADON_MART_ROOF\n\tjr z, .canFly', '\tcp CELADON_MART_ROOF\n\tjr nz, .canFly'),
        (HELPER, '\tld a, e\n\tcp 1\n\tret', '\tld a, e\n\tcp 0\n\tret'),
        (RUNTIME, 'johto_map_profile 0, 4, MUSIC_DUNGEON2, 0 ; slot63',
         'johto_map_profile 1, 4, MUSIC_DUNGEON2, 0 ; slot63'),
        (RUNTIME, 'johto_map_profile 1, 28, MUSIC_ROUTES1, 0 ; slot32',
         'johto_map_profile 0, 28, MUSIC_ROUTES1, 0 ; slot32'),
        (RUNTIME, 'ld a, [wCurLocalMapID]\n    ld e, a\n    call JohtoPilotGetMapProfile',
         'ld a, [wCurMap]\n    ld e, a\n    call JohtoPilotGetMapProfile'),
    ]
    for file, old, new in changes:
        assert old in source[file], ('mutation not applicable', file, old)
        overrides = {file: source[file].replace(old, new, 1)}
        try:
            audit(root, overrides, gold)
        except AssertionError:
            continue
        raise AssertionError('negative mutation escaped audit: ' + file + ' ' + old)
    return len(changes)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--gold-root', type=Path)
    args = p.parse_args()
    n, outs, ins = audit(args.root, gold=args.gold_root)
    m = negatives(args.root, gold=args.gold_root)
    print(f'REF-374F FLY-01 PASS: {n} source/Gold contracts, {outs} outdoor, {ins} non-outdoor, {m} negative mutations blocked; not a ROM build')


if __name__ == '__main__':
    main()
