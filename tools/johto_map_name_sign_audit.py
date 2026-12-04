#!/usr/bin/env python3
"""Fail-closed preflight for *all active* Johto map-name popups.

Checks the stable-ID runtime roster, the neutral-gate filter, each named
landmark dispatch, literal and explicit floor identity, and the Town Map name table used for Save/Continue.
This is an ASM source audit; it does not emulate the ROM.

Usage: python tools/johto_map_name_sign_audit.py --project .
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

CONTRACT = 'tools/johto_map_name_sign_contracts.json'
# A location card can use the host city while the physical room popup uses its
# own name. Keep these exceptions explicit: never permit an arbitrary mismatch.
TOWN_MAP_HOST_EXCEPTIONS = {
    "JOHTO_TIN_TOWER_ROOF_LOCAL_ID": ("Tin Tower Roof", "Tin Tower"),
    # The existing Silver Cave proxy remains the browse/save anchor.
    'JOHTO_ROUTE_28_LOCAL_ID': ('Route 28', 'Silver Cave'),
    'JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID': ('Route 28', 'Silver Cave'),
    'JOHTO_BURNED_TOWER_1F_LOCAL_ID': ('Burned Tower', 'Ecruteak City'),
    'JOHTO_BURNED_TOWER_B1F_LOCAL_ID': ('Burned Tower', 'Ecruteak City'),
    'JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID': ('Dark Cave', 'Route 31'),
    'JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID': ('Dark Cave', 'Route 45'),
    'JOHTO_WILLS_ROOM_LOCAL_ID': ("Will's Room", 'Indigo Plateau'),
    'JOHTO_KOGAS_ROOM_LOCAL_ID': ("Koga's Room", 'Indigo Plateau'),
    'JOHTO_BRUNOS_ROOM_LOCAL_ID': ("Bruno's Room", 'Indigo Plateau'),
    'JOHTO_KARENS_ROOM_LOCAL_ID': ("Karen's Room", 'Indigo Plateau'),
    'JOHTO_LANCES_ROOM_LOCAL_ID': ("Lance's Room", 'Indigo Plateau'),
    'JOHTO_HALL_OF_FAME_LOCAL_ID': ("Hall of Fame", 'Indigo Plateau'),
}



def section(source: str, label: str, end: str) -> str:
    start_match = re.search(r'(?m)^' + re.escape(label) + r'(?:::?)?\s*$', source)
    if not start_match:
        raise ValueError(f'missing label: {label}')
    end_match = re.search(r'(?m)^' + re.escape(end) + r'(?:::?)?\s*$', source[start_match.end():])
    if not end_match:
        raise ValueError(f'missing terminating label: {end}')
    return source[start_match.end():start_match.end() + end_match.start()]


def name_text(value: str) -> str:
    return ' '.join(value.removesuffix('@').replace('_', ' ').split()).casefold()


def audit(root: Path) -> dict:
    root = Path(root)
    errors: list[str] = []
    checks: list[dict] = []

    def check(label: str, condition: bool, message: str) -> None:
        checks.append({'check': label, 'status': 'PASS' if condition else 'FAIL', 'detail': message})
        if not condition:
            errors.append(f'{label}: {message}')

    try:
        contract = json.loads((root / CONTRACT).read_text(encoding='utf-8'))
        sign = (root / 'engine/overworld/map_name_sign.asm').read_text(encoding='utf-8')
        fly = (root / 'engine/fly_town_map_helpers.asm').read_text(encoding='utf-8')
        map_names = (root / 'text/map_names.asm').read_text(encoding='utf-8')
        assets = (root / 'data/johto_pilot_runtime_assets.asm').read_text(encoding='utf-8')
        constants = (root / 'constants/region_map_constants.asm').read_text(encoding='utf-8')
        fixed = (root / 'constants/johto_fixed_map_ids.asm').read_text(encoding='utf-8')
        maps = contract['active_maps']
        if not (contract['schema'] == 'johto-map-sign-contract-v1'):
            raise AssertionError("contract['schema'] == 'johto-map-sign-contract-v1'")
        if not (isinstance(maps, list)):
            raise AssertionError('isinstance(maps, list)')
        desc = section(assets, 'JohtoPilotRuntimeResourceDescriptors', 'JohtoPilotRuntimeResourceDescriptorsEnd')
        active = re.findall(r'(?m)^\s*db\s+(JOHTO_\w+_LOCAL_ID)\s*,', desc)
        count = int(re.search(r'DEF\s+NUM_JOHTO_ACTIVE_MAPS\s+EQU\s+(\d+)', constants).group(1))
        all_ids = set(re.findall(r'(?m)^\s*DEF\s+(JOHTO_\w+_LOCAL_ID)\s+EQU\s+', fixed + '\n' + constants))
        ids = [m['id'] for m in maps]
        check('active_map_coverage', len(active) == count and ids == active and
              len(set(ids)) == len(ids) and all(i in all_ids for i in ids),
              f'active source slots={len(active)}, contract slots={len(ids)}, count={count}; '
              'each newly activated map must have exactly one sign policy')
        for m in maps:
            check('contract_policy_' + m['id'],
                  set(m) == ({'id', 'role', 'name', 'town_map_name', 'floor_tag'} if m.get('role') == 'named'
                             else {'id', 'role', 'town_map_name'}) and
                  m.get('role') in ('neutral', 'named') and
                  (m['id'].endswith('_GATE_LOCAL_ID') == (m.get('role') == 'neutral')),
                  'active gate must be neutral; all other maps need a named and explicit floor policy')

        neutral = section(sign, '.IsNeutralMap', '.legacyNeutralMap')
        resolve = section(sign, '.ResolvePhysicalLandmark', '.resolveLegacyLandmark')
        sign_texts = dict(re.findall(r'(?m)^\s*(\.Johto\w+Name):\s*db\s+"([^"\n]+)"', sign))
        town_texts = dict(re.findall(r'(?m)^\s*(JohtoPilot\w+Name)::?\s*\n?\s*db\s+"([^"\n]+)"', fly + '\n' + map_names))
        entries = section(fly, 'JohtoPilotTownMapEntries', 'JohtoPilotTownMapEntriesEnd')
        town_labels = re.findall(r'(?m)^\s*dw\s+(JohtoPilot\w+Name)\s*$', entries)
        check('town_map_slot_count', len(town_labels) == len(active),
              'Town Map/Save/Continue name entries must match active slot count')

        guard = (re.search(r'(?s)ld a,\s*\[wCurMap\]\s*cp JOHTO_RUNTIME_MAP_HANDLE\s*jr nz, \.legacyNeutralMap'
                           r'.*?ld a,\s*\[wCurRegion\]\s*cp MAP_REGION_JOHTO\s*jr nz, \.legacyNeutralMap'
                           r'.*?ld a,\s*\[wCurLocalMapID\]', neutral) is not None)
        resolve_guard = (re.search(r'(?s)ld a,\s*\[wCurMap\]\s*cp JOHTO_RUNTIME_MAP_HANDLE\s*j[pr] nz, \.resolveLegacyLandmark'
                                   r'.*?ld a,\s*\[wCurRegion\]\s*cp MAP_REGION_JOHTO\s*j[pr] nz, \.resolveLegacyLandmark'
                                   r'.*?ld a,\s*\[wCurLocalMapID\]', resolve) is not None)
        check('region_handle_guard', guard and resolve_guard,
              'both neutral filter and native name resolver must use region + $FC handle + stable ID')

        neutral_symbols = re.findall(r'(?m)^\s*cp\s+(JOHTO_\w+_LOCAL_ID)\s*\n\s*ret z\b', neutral)
        neutral_expected = [m['id'] for m in maps if m.get('role') == 'neutral']
        check('all_neutral_gates', set(neutral_symbols) == set(neutral_expected) and
              len(neutral_symbols) == len(neutral_expected),
              f'neutral IDs in ASM={neutral_symbols}; required={neutral_expected}')

        dispatch = dict(re.findall(r'(?m)^\s*cp\s+(JOHTO_\w+_LOCAL_ID)\s*\n\s*j[pr] z,\s*(\.johto\w+)[ \t]*(?:;[^\n]*)?$', resolve))
        named_expected = [m['id'] for m in maps if m.get('role') == 'named']
        check('all_named_dispatches', set(dispatch) == set(named_expected) and
              len(dispatch) == len(named_expected),
              f'named stable-ID branches={list(dispatch)}; required={named_expected}')

        label_targets: dict[str, str] = {}
        # Standalone local target labels, including the final .johtoRoute32 fallthrough.
        for target, label in re.findall(r'(?m)^(\.johto\w+)\s*\n\s*ld hl,\s*(\.Johto\w+Name)\s*$', resolve):
            label_targets[target] = label

        # Parse the actual return path, including the shared floor-zero handler.
        # Do not infer a floor from a target label or from a Town Map name.
        code = '\n'.join(line.split(';', 1)[0].strip() for line in resolve.splitlines()
                         if line.split(';', 1)[0].strip())
        handlers = dict(re.findall(r'(?ms)^(\.johto\w+)\n(.*?)(?=^\.\w+\s*$|\Z)', code))
        zero_handler = handlers.get('.johtoResolved', '').strip() == 'ld b, 0\nret'
        check('shared_zero_floor_handler', zero_handler, 'shared no-floor path must set B=0 and return')

        def returned_floor(target):
            body = handlers.get(target, '').strip()
            if target == '.johtoRoute32' and body == 'ld hl, .JohtoRoute32Name' and zero_handler:
                # This is the sole intentional fallthrough to .johtoResolved.
                if 'ld hl, .JohtoRoute32Name\n.johtoResolved\n' in code:
                    return '0'
            if re.fullmatch(r'ld hl, \.Johto\w+Name\n(?:jr|jp) \.johtoResolved', body) and zero_handler:
                return '0'
            result = re.fullmatch(r'ld hl, \.Johto\w+Name\nld b, ([^\n]+)\nret', body)
            return result.group(1) if result else None

        # The name pointer AND floor identity must control popup suppression.
        transition = section(sign, '.resolveLandmark', '.newLandmark')
        transition = '\n'.join(line.split(';', 1)[0].strip() for line in transition.splitlines()
                               if line.split(';', 1)[0].strip())
        check('floor_change_identity',
              'ld a, [wMapNameSignNamePtr]\ncp l\njr nz, .newLandmark\n'
              'ld a, [wMapNameSignNamePtr + 1]\ncp h\njr nz, .newLandmark\n'
              'ld a, [wMapNameSignFloor]\ncp b\njr nz, .newLandmark\njp .sameLandmark' in transition,
              'different floors must show a new sign; same name and floor must not duplicate')
        def instructions(block):
            return [line.split(';', 1)[0].strip() for line in block.splitlines()
                    if line.split(';', 1)[0].strip()]

        # Each entry must commit the complete name/floor tuple before rendering
        # or cancellation. A store in only one branch cannot cover the other.
        stores = ['ld a, l', 'ld [wMapNameSignNamePtr], a',
                  'ld a, h', 'ld [wMapNameSignNamePtr + 1], a',
                  'ld a, b', 'ld [wMapNameSignFloor], a']
        new = instructions(section(sign, '.newLandmark', '.storeWithoutShowing'))
        silent = instructions(section(sign, '.storeWithoutShowing', '.sameLandmark'))
        check('floor_store_new_landmark', new[:len(stores)] == stores,
              'new landmark must store resolved HL and B before any render/cancel branch')
        check('floor_store_without_showing', silent == stores,
              'silent initial resolution must store resolved HL and B before same-landmark cancellation')
        check('floor_initial_resolution', instructions(section(sign, '.resolveLandmark', '.newLandmark'))[:4] ==
              ['call .ResolvePhysicalLandmark', 'ld a, [wMapNameSignNamePtr + 1]',
               'and a', 'jr z, .storeWithoutShowing'],
              'first named map must initialize the tuple without showing a sign')
        check('floor_cancel_no_stale_popup', instructions(section(sign, '.sameLandmark', '.CompareNamePointer')) ==
              ['jp .cancel'] and instructions(section(sign, '.cancel', '.mapChanged')) ==
              ['xor a', 'ld [wMapNameSignTimer], a', 'jr .hide'],
              'same/neutral transition retires the visible sign without overwriting the identity')
        suffix = instructions(section(sign, '.appendFloor', '.copySpecialName'))
        # Freeze the complete small renderer control flow, not isolated writes:
        # the two long-name exceptions omit ONLY the basement separator.
        expected_suffix = [
            'ld a, [wMapNameSignFloor]', 'and a', 'ret z', 'ld c, a',
            'bit 7, a', 'jr z, .writeFloorSeparator',
            'ld de, PokemonMansionName', 'call .CompareNamePointer', 'jr z, .omitFloorSeparator',
            'ld de, SeafoamIslandsName', 'call .CompareNamePointer', 'jr z, .omitFloorSeparator',
            '.writeFloorSeparator', 'ld a, c', 'ld [hl], " "', 'inc hl',
            '.omitFloorSeparator', 'ld a, c', '.checkBasementPrefix',
            'bit 7, a', 'jr z, .floorNumberReady', 'ld [hl], "B"', 'inc hl', 'and $7f',
            '.floorNumberReady', 'ld b, a', 'ld c, 0', 'ld a, b', '.countFloorTens',
            'cp 10', 'jr c, .writeFloorDigits', 'sub 10', 'inc c', 'jr .countFloorTens',
            '.writeFloorDigits', 'ld b, a', 'ld a, c', 'and a', 'jr z, .writeFloorOnes',
            'add "0"', 'ld [hli], a', '.writeFloorOnes', 'ld a, b', 'add "0"',
            'ld [hli], a', 'ld [hl], "F"', 'inc hl', 'ld [hl], "@"', 'ret',
        ]
        check('floor_suffix_render', suffix == expected_suffix,
              'floor renderer must preserve separator exceptions, basement branch, decimal digits and terminator')
        for slot, entry in enumerate(maps):
            ident = entry['id']
            if slot >= len(town_labels):
                check('town_name_' + ident, False, 'missing Town Map/Save entry for slot')
                continue
            town_label = town_labels[slot]
            town_name = town_texts.get(town_label)
            check('town_name_' + ident, town_name is not None and
                  name_text(town_name) == name_text(entry['town_map_name']),
                  f'slot {slot} uses {town_label}={town_name!r}, expected {entry["town_map_name"]!r}')
            if entry['role'] == 'named':
                actual_floor = returned_floor(dispatch.get(ident, ''))
                check('popup_floor_' + ident, actual_floor is not None and actual_floor == entry.get('floor_tag'),
                      f'actual floor={actual_floor!r}; expected={entry.get("floor_tag")!r}')
                label = label_targets.get(dispatch.get(ident, ''))
                actual_name = sign_texts.get(label)
                check('popup_name_' + ident, actual_name is not None and
                      name_text(actual_name) == name_text(entry['name']) and
                      (name_text(actual_name) == name_text(town_name or '') or
                       (ident in TOWN_MAP_HOST_EXCEPTIONS and
                        (entry['name'], entry['town_map_name']) == TOWN_MAP_HOST_EXCEPTIONS[ident])),
                      f'dispatch={dispatch.get(ident)}, label={label}, popup={actual_name!r}, '
                      f'Town Map={town_name!r}, expected={entry["name"]!r}; no Johto fallback')
            else:
                check('neutral_has_no_named_dispatch_' + ident, ident not in dispatch,
                      f'gate {ident} must inherit previous landmark, not display fallback Johto')

        init = section(sign, '.mapChanged', '.resolveLandmark')
        check('neutral_popup_inherits_previous',
              re.search(r'call \.IsNeutralMap\s*jr nz, \.resolveLandmark', init) is not None and
              re.search(r'jp nz, \.cancel', init) is not None and
              re.search(r'call \.ResolvePhysicalLandmark\s*jp \.storeWithoutShowing', init) is not None,
              'neutral transitions must cancel popup, and Continue inside gate must not display fallback')
    except (OSError, ValueError, TypeError, KeyError, AssertionError, AttributeError) as exc:
        check('read_and_parse', False, str(exc))

    return {'schema': 'johto-map-sign-audit-v1', 'status': 'PASS_STATIC_ONLY' if not errors else 'FAIL',
            'errors': errors, 'checks': checks, 'runtime_verified': False, 'rom_built': False}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    parser.add_argument('--json-out', type=Path)
    args = parser.parse_args()
    report = audit(args.project)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'status': report['status'], 'checked': len(report['checks']),
                      'errors': report['errors']}, ensure_ascii=False, indent=2))
    return 0 if not report['errors'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
