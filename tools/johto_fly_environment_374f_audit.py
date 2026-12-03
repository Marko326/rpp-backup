#!/usr/bin/env python3
"""REF-374F: Flight requires an outside map (Gold ROUTE/TOWN) in all regions.

Static source contract + negative mutations, not ROM assembly or device testing.
Preserve the accepted slots; new maps must be checked against Gold, not
classified from their own runtime flags.
"""
from __future__ import annotations
import argparse
import json
import hashlib
import os
from pathlib import Path
import re

try:
    from .rpp_version import version_at_least
    from .johto_surf_coverage_audit import read_active_maps
except ImportError:  # CLI
    from rpp_version import version_at_least
    from johto_surf_coverage_audit import read_active_maps

ROOT = Path(__file__).resolve().parents[1]
MENU = 'engine/menu/start_sub_menus.asm'
HELPER = 'home/rom0_relief_349.asm'
RUNTIME = 'engine/johto_pilot_runtime.asm'
VERSION = 'data/game_version.asm'
ACCEPTED_SLOTS = 101
OUTDOOR_SLOTS = frozenset((0, 1, 2, 3, 4, 6, 8, 10, 12, 14, 15, 19, 20,
                           22, 23, 26, 27, 29, 30, 31, 32, 33, 34, 36,
                           37, 39, 41, 42, 43, 44, 45, 85, 88, 93))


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
        if not (test):
            raise AssertionError(msg)
        checks += 1

    require(version_at_least(version, 'REF-374F'), 'minimum REF-374F required')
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
    # Parse every row, including appended maps. Unsupported row syntax is an
    # error, not an opportunity to silently omit a map from the audit.
    records = [line.split(';', 1)[0].strip() for line in profiles.splitlines()]
    records = [line for line in records if line]
    parsed = [re.fullmatch(r'johto_map_profile\s+([01])\s*,\s*[^,]+,\s*[^,]+,\s*[^,]+', line)
              for line in records]
    require(all(parsed), 'invalid Johto map profile row')
    rows = [match[1] for match in parsed]
    maps = read_active_maps(root)
    require(len(rows) == len(maps) and len(rows) >= ACCEPTED_SLOTS and
            'NUM_JOHTO_ACTIVE_MAPS * JOHTO_MAP_PROFILE_BYTES' in runtime,
            'profile rows must cover all active maps and preserve accepted slots')
    outdoor = frozenset(i for i, bit in enumerate(rows) if bit == '1')
    require(outdoor.intersection(range(ACCEPTED_SLOTS)) == OUTDOOR_SLOTS,
            'accepted Gold environment flags changed')
    # REF-381E: four appended slots verified from frozen Crystal profiles,
    # not inferred from the runtime flag. Preserve the independent Gold gate
    # for any later activation. When Crystal supplied, compare original again.
    contract_path=root/'data/johto_route26_stage/REF381A_crystal_contract.json'
    raw=contract_path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()=='ca7f980fdf81e00e573ae6cf1e1983cebc3cbb98935281b8b48759779fdbf892','Crystal profile contract drift')
    crystal_profiles={m['name']:m['profile'] for m in json.loads(raw)['maps'].values()}
    require([(m['slot'],m['stable_id'],m['map']) for m in maps[88:92]]==[(88,192,'Route26'),(89,194,'Route26HealHouse'),(90,195,'DayOfWeekSiblingsHouse'),(91,223,'VictoryRoadGate')], 'Crystal slot identity drift')
    crystal_path=os.environ.get('CRYSTAL_SOURCE_ROOT')
    if crystal_path:
        source=Path(crystal_path)/'data/maps/maps.asm'
        if not source.is_file(): source=Path(crystal_path)/'pokecrystal-master/data/maps/maps.asm'
        profiles=dict(re.findall(r'^\s*map\s+(\w+),\s*([^;\n]+)',source.read_text(),re.M))
        for name,profile in crystal_profiles.items(): require(profiles.get(name,'').strip()==profile,f'{name}: Crystal profile differs')
    for m,bit in zip(maps[88:92],rows[88:92]):
        require((bit=='1')==(crystal_profiles[m['map']].split(', ')[1] in ('ROUTE','TOWN')),f'{m["map"]}: Fly differs from Crystal environment')
    vr=root/'data/johto_victory_road_stage/REF383A_source_contract.json'
    from johto_victory_road_383a_stage import CONTRACT_SHA
    raw=vr.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==CONTRACT_SHA,'Victory Road frozen profile drift')
    require((maps[92]['slot'],maps[92]['stable_id'],maps[92]['map'])==(92,206,'VictoryRoad') and json.loads(raw)['editions']['gold']['profile'].split(', ')[1]=='CAVE' and rows[92]=='0','Victory Road cave Fly policy')
    raw=(root/'data/johto_route23_stage/REF383E_source_contract.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest()=='cc9e98b2f77f55005745d979cdb5da4d38a3d46ce293114c7dcdf44ce8eec5e2','Route23 frozen profile drift')
    require((maps[93]['slot'],maps[93]['stable_id'],maps[93]['map'])==(93,214,'Route23') and json.loads(raw)['editions']['gold']['profile'].split(', ')[1]=='TOWN' and rows[93]=='1','Route23 outdoor Fly policy')
    from johto_indigo_plateau_384a_stage import CONTRACT_SHA
    raw=(root/'data/johto_indigo_plateau_stage/REF384A_source_contract.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest()==CONTRACT_SHA,'lobby frozen profile drift')
    require((maps[94]['slot'],maps[94]['stable_id'],maps[94]['map'])==(94,215,'IndigoPlateauPokecenter1F') and json.loads(raw)['editions']['gold']['profile'].split(', ')[1]=='INDOOR' and rows[94]=='0','Indigo Plateau indoor Fly policy')
    require(all(rows[i]=='0' for i in range(95,101)), 'league rooms must reject Fly')
    require(gold is not None or len(rows) == ACCEPTED_SLOTS,
            'new active slots require independent Gold environment verification')
    if gold is not None:
        source = (gold / 'data/maps/maps.asm').read_text(encoding='utf-8')
        gold_rows = re.findall(r'^\s*map\s+(\w+)\s*,\s*\w+\s*,\s*(\w+)\s*,', source, re.M)
        environments = dict(gold_rows)
        require(len(environments) == len(gold_rows), 'duplicate Gold map environment')
        environments["DragonShrine"] = "INDOOR"  # Crystal-only
        for item, bit in zip(maps, rows):
            name = item['map']
            require(name in environments and environments[name] in
                    ('TOWN', 'ROUTE', 'INDOOR', 'CAVE', 'ENVIRONMENT_5', 'GATE', 'DUNGEON'),
                    f'{name}: missing/unknown Gold environment')
            require((bit == '1') == (environments[name] in ('ROUTE', 'TOWN')),
                    f'{name}: Fly flag differs from Gold environment')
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
        (RUNTIME, 'johto_map_profile 0, 29, MUSIC_DUNGEON2, 0 ; slot81',
         'johto_map_profile 1, 29, MUSIC_DUNGEON2, 0 ; slot81'),
        (RUNTIME, 'johto_map_profile 0, 29, MUSIC_DUNGEON2, 0 ; slot81 Whirl Islands Lugia chamber', ''),
        (RUNTIME, 'ld a, [wCurLocalMapID]\n    ld e, a\n    call JohtoPilotGetMapProfile',
         'ld a, [wCurMap]\n    ld e, a\n    call JohtoPilotGetMapProfile'),
    ]
    for file, old, new in changes:
        if not (old in source[file]):
            raise AssertionError(('mutation not applicable', file, old))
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
