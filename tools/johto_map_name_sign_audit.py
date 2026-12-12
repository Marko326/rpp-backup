#!/usr/bin/env python3
"""Fail-closed preflight for *all active* Johto map-name popups.

Checks the stable-ID runtime roster, named/inherited/neutral policies, directional
parent-area returns, explicit floor identity, and the Town Map name table used for Save/Continue.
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
ALPH_HIDDEN_NAMES_413G = {
    f'JOHTO_RUINS_OF_ALPH_{family}_{kind}_ROOM_LOCAL_ID': (f'Alph {kind.title()} Room', 'Ruins Of Alph')
    for family in ('KABUTO', 'OMANYTE', 'AERODACTYL', 'HO_OH')
    for kind in ('ITEM', 'WORD')
}
TOWN_MAP_HOST_EXCEPTIONS = {
 **ALPH_HIDDEN_NAMES_413G,
 'JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID': ('Alph Research Ctr', 'Ruins Of Alph'),
 'JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID': ('Kabuto Chamber', 'Ruins Of Alph'),
 'JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID': ('Omanyte Chamber', 'Ruins Of Alph'),
 'JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID': ('Aerodactyl Chamber', 'Ruins Of Alph'),
 'JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID': ('Ho-Oh Chamber', 'Ruins Of Alph'),
 'JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID': ('Alph Inner Chamber', 'Ruins Of Alph'),
 'JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID': ('Battle Tower', 'Route 40'),
 'JOHTO_BATTLE_TOWER_1F_LOCAL_ID': ('Battle Tower', 'Route 40'),
 'JOHTO_POKE_SEERS_HOUSE_LOCAL_ID': ("Poke Seer's House", "Cianwood City"),
 'JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID': ('Dept Store Roof', 'Goldenrod City'),'JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID': ('Pokemon Academy', 'Violet City'),
 'JOHTO_CHARCOAL_KILN_LOCAL_ID': ('Charcoal Kiln', 'Azalea Town'),
 'JOHTO_KURTS_HOUSE_LOCAL_ID': ("Kurt's House", 'Azalea Town'),
 'JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID': ('Bike Shop', 'Goldenrod City'),
 'JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID': ('Happiness Rater', 'Goldenrod City'),
 'JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID': ('Magnet Train', 'Goldenrod City'),
 'JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID': ('Flower Shop', 'Goldenrod City'),
 'JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID': ('PP House', 'Goldenrod City'),
 'JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID': ('Name Rater', 'Goldenrod City'),
 'JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID': ('Game Corner', 'Goldenrod City'),
 'JOHTO_DANCE_THEATER_LOCAL_ID': ('Dance Theater', 'Ecruteak City'),
 'JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID': ('Itemfinder House', 'Ecruteak City'),
 'JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID': ('Good Rod House', 'Olivine City'),
 'JOHTO_OLIVINE_CAFE_LOCAL_ID': ('Olivine Cafe', 'Olivine City'),
 'JOHTO_ROUTE_39_BARN_LOCAL_ID': ('Moomoo Barn', 'Route 39'),
 'JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID': ('Moomoo Farmhouse', 'Route 39'),
 'JOHTO_MANIAS_HOUSE_LOCAL_ID': ("Mania's House", 'Cianwood City'),
 'JOHTO_CIANWOOD_PHARMACY_LOCAL_ID': ('Pharmacy', 'Cianwood City'),
 'JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID': ('Photo Studio', 'Cianwood City'),
 'JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID': ('Hidden Power House', 'Lake of Rage'),
 'JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID': ('Magikarp House', 'Lake of Rage'),
 'JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID': ('Move Deleter House', 'Blackthorn City'),
 'JOHTO_DAY_CARE_LOCAL_ID': ('Day Care', 'Route 34'),
 'JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID': ('Berry House', 'Route 30'),
 'JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID': ("Mr.Pokemon's House", 'Route 30'),
 'JOHTO_ELMS_LAB_LOCAL_ID': ("Elm's Lab", 'New Bark Town'),
 'JOHTO_MAHOGANY_MART_1F_LOCAL_ID': ('Mahogany Mart', 'Mahogany Town'),
 'JOHTO_OLIVINE_PORT_LOCAL_ID': ('Olivine Port', 'Olivine City'),
 'JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID': ('Aqua North Cabins', 'S.S. Aqua'),
 'JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID': ('Aqua West Cabins', 'S.S. Aqua'),
 'JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID': ('Aqua East Cabins', 'S.S. Aqua'),
 'JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID': ('Dept Store', 'Goldenrod City'),
 'JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID': ('Dept Store', 'Goldenrod City'),
 'JOHTO_GOLDENROD_DEPT_STORE_3F_LOCAL_ID': ('Dept Store', 'Goldenrod City'),
 'JOHTO_GOLDENROD_DEPT_STORE_4F_LOCAL_ID': ('Dept Store', 'Goldenrod City'),
 'JOHTO_GOLDENROD_DEPT_STORE_5F_LOCAL_ID': ('Dept Store', 'Goldenrod City'),
 'JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID': ('Dept Store', 'Goldenrod City'),
 'JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID': ('Silver Cave Room 1', 'Silver Cave'),
 'JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID': ('Silver Cave Room 2', 'Silver Cave'),
 'JOHTO_SILVER_CAVE_ROOM_3_LOCAL_ID': ('Silver Cave Room 3', 'Silver Cave'),
 'JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID': ('Silver Cave Annex', 'Silver Cave'),
 'JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID': ('Tin Tower Entry', 'Ecruteak City'),
 'JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID': ('Tin Tower Back', 'Ecruteak City'),
 'JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID': ('Lugia Chamber', 'Whirl Islands'),
 'JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID': ('Underground', 'Goldenrod City'),
 'JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID': ('Switch Room', 'Goldenrod City'),
 'JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID': ('Dept Store', 'Goldenrod City'),
 'JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID': ('Warehouse', 'Goldenrod City'),
 'JOHTO_RADIO_TOWER_1F_LOCAL_ID': ('Radio Tower', 'Goldenrod City'),
 'JOHTO_RADIO_TOWER_2F_LOCAL_ID': ('Radio Tower', 'Goldenrod City'),
 'JOHTO_RADIO_TOWER_3F_LOCAL_ID': ('Radio Tower', 'Goldenrod City'),
 'JOHTO_RADIO_TOWER_4F_LOCAL_ID': ('Radio Tower', 'Goldenrod City'),
 'JOHTO_RADIO_TOWER_5F_LOCAL_ID': ('Radio Tower', 'Goldenrod City'),
 'JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID': ('Rocket Base', 'Mahogany Town'),
 'JOHTO_TEAM_ROCKET_BASE_B2F_LOCAL_ID': ('Rocket Base', 'Mahogany Town'),
 'JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID': ('Rocket Base', 'Mahogany Town'),
 'JOHTO_TIN_TOWER_ROOF_LOCAL_ID': ('Tin Tower Roof', 'Tin Tower'),
 'JOHTO_ROUTE_28_LOCAL_ID': ('Route 28', 'Silver Cave'),
 'JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID': ('Steel Wing House', 'Silver Cave'),
 'JOHTO_BURNED_TOWER_1F_LOCAL_ID': ('Burned Tower', 'Ecruteak City'),
 'JOHTO_BURNED_TOWER_B1F_LOCAL_ID': ('Burned Tower', 'Ecruteak City'),
 'JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID': ('Dark Cave', 'Route 31'),
 'JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID': ('Dark Cave', 'Route 45'),
 'JOHTO_WILLS_ROOM_LOCAL_ID': ("Will's Room", 'Indigo Plateau'),
 'JOHTO_KOGAS_ROOM_LOCAL_ID': ("Koga's Room", 'Indigo Plateau'),
 'JOHTO_BRUNOS_ROOM_LOCAL_ID': ("Bruno's Room", 'Indigo Plateau'),
 'JOHTO_KARENS_ROOM_LOCAL_ID': ("Karen's Room", 'Indigo Plateau'),
 'JOHTO_LANCES_ROOM_LOCAL_ID': ("Lance's Room", 'Indigo Plateau'),
 'JOHTO_HALL_OF_FAME_LOCAL_ID': ('Hall of Fame', 'Indigo Plateau'),
 'JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID': ("Guide Gent's House", 'Cherrygrove City'),
 'JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID': ('Sandstorm House', 'Route 27'),
 'JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID': ('Heal House', 'Route 26'),
 'JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID': ('Day-of-Week House', 'Route 26'),
 'JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID': ("Player's House", 'New Bark Town'),
 'JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID': ("Player's House", 'New Bark Town'),
 'JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID': ("Neighbor's House", 'New Bark Town'),
 'JOHTO_ELMS_HOUSE_LOCAL_ID': ("Elm's House", 'New Bark Town'),
 'JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID': ('Gym Speech House', 'Cherrygrove City'),
 'JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID': ('Evolution House', 'Cherrygrove City'),
 'JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID': ('Nickname House', 'Violet City'),
 'JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID': ("Kyle's House", 'Violet City'),
 'JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID': ("Bill's Family", 'Goldenrod City'),
 'JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID': ('Lugia Speech House', 'Ecruteak City'),
 'JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID': ("Tim's House", 'Olivine City'),
 'JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID': ('Olivine House', 'Olivine City'),
 'JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID': ('Speech House', 'Olivine City'),
 'JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID': ('Speech House', 'Cianwood City'),
 'JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID': ('Speech House', 'Mahogany Town'),
 'JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID': ('Dragon Speech Hse', 'Blackthorn City'),
 'JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID': ("Emy's House", 'Blackthorn City')}
# These physical landmarks were reviewed independently of the old shared-name
# roster. Do not allow changing both the dispatch and JSON back to the host name.
REQUIRED_DISTINCT_393C = {
    'JOHTO_' + suffix + '_LOCAL_ID' for suffix in (
        'RUINS_OF_ALPH_RESEARCH_CENTER', 'RUINS_OF_ALPH_KABUTO_CHAMBER',
        'RUINS_OF_ALPH_OMANYTE_CHAMBER', 'RUINS_OF_ALPH_AERODACTYL_CHAMBER',
        'RUINS_OF_ALPH_HO_OH_CHAMBER', 'RUINS_OF_ALPH_INNER_CHAMBER',
        'SILVER_CAVE_ROOM_1', 'SILVER_CAVE_ROOM_2', 'SILVER_CAVE_ROOM_3',
        'SILVER_CAVE_ITEM_ROOMS', 'ECRUTEAK_TIN_TOWER_ENTRANCE',
        'ECRUTEAK_TIN_TOWER_BACK_ENTRANCE',
        'GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES', 'WHIRL_ISLAND_LUGIA_CHAMBER',
    )
}
KANTO_LEAGUE_393C = (
    ('LORELEIS_ROOM', 'LORELEI', "Lorelei's Room"),
    ('BRUNOS_ROOM', 'BRUNO', "Bruno's Room"),
    ('AGATHAS_ROOM', 'AGATHA', "Agatha's Room"),
    ('LANCES_ROOM', 'LANCE', "Lance's Room"),
    ('CHAMPIONS_ROOM', 'CHAMPION', "Champion's Room"),
    ('HALL_OF_FAME', 'HALL_OF_FAME', 'Hall of Fame'),
)


def rendered_johto_name(name: str, tag: str) -> str:
    if tag == 'MAP_NAME_SIGN_MORTAR_OUTSIDE':
        return 'Mt.Mortar Outside'
    if tag == 'MAP_NAME_SIGN_MORTAR_INSIDE':
        return 'Mt.Mortar Inside'
    if tag.startswith('MAP_NAME_SIGN_BASEMENT | '):
        return f"{name} B{tag.split('|')[1].strip()}F"
    floor = int(tag[1:], 16) if tag.startswith('$') else int(tag)
    if not floor:
        return name
    return f"{name} {'B' if floor & 0x80 else ''}{floor & 0x7f}F"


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
        if not (contract['schema'] == 'johto-map-sign-contract-v2'):
            raise AssertionError("contract['schema'] == 'johto-map-sign-contract-v2'")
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
            role = m.get('role')
            allowed = {
                'named': {'id', 'role', 'name', 'town_map_name', 'floor_tag'},
                'inherit': {'id', 'role', 'town_map_name'},
                'neutral': {'id', 'role', 'town_map_name', 'neutral_reason'},
                'dynamic_center': {'id', 'role', 'town_map_name'},
            }.get(role, set())
            expected_keys = allowed | ({'parent_map_id'} if 'parent_map_id' in m else set())
            parent_ok = ('parent_map_id' not in m or m.get('parent_map_id') in set(ids))
            gate_ok = (not m['id'].endswith('_GATE_LOCAL_ID') or role == 'neutral')
            neutral_reason_ok = (role != 'neutral' or
                                 (isinstance(m.get('neutral_reason'), str) and bool(m['neutral_reason'].strip())))
            inherit_ok = (role != 'inherit' or 'name' not in m and 'floor_tag' not in m)
            check('contract_policy_' + m['id'],
                  set(m) == expected_keys and role in ('named', 'inherit', 'neutral', 'dynamic_center') and
                  parent_ok and gate_ok and neutral_reason_ok and inherit_ok,
                  'each active map must be explicitly named, inherit a parent identity, or be neutral; '
                  'gatehouses must remain neutral and parent IDs must be active')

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
              f'all neutral map IDs in ASM={neutral_symbols}; required={neutral_expected}')

        dispatch = dict(re.findall(r'(?m)^\s*cp\s+(JOHTO_\w+_LOCAL_ID)\s*\n\s*j[pr] z,\s*(\.johto\w+)[ \t]*(?:;[^\n]*)?$', resolve))
        landmark_expected = [m['id'] for m in maps if m.get('role') in ('named', 'inherit')]
        check('all_named_dispatches', set(dispatch) == set(landmark_expected) and
              len(dispatch) == len(landmark_expected),
              f'named/inherited stable-ID branches={list(dispatch)}; required={landmark_expected}')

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
            elif entry['role'] == 'inherit':
                target = dispatch.get(ident, '')
                label = label_targets.get(target)
                actual_name = sign_texts.get(label)
                actual_floor = returned_floor(target)
                parent = entry.get('parent_map_id')
                if parent:
                    parent_target = dispatch.get(parent, '')
                    identity_ok = bool(parent_target) and target == parent_target
                    expected_detail = f'parent={parent}, target={parent_target}'
                else:
                    identity_ok = (actual_name is not None and
                                   name_text(actual_name) == name_text(town_name or '') and
                                   actual_floor == '0')
                    expected_detail = f'no active parent map; expected identity={town_name!r}'
                check('inherit_identity_' + ident,
                      identity_ok and actual_floor == '0',
                      f'target={target}, label={label}, popup={actual_name!r}, floor={actual_floor!r}; '
                      f'{expected_detail}')
            elif entry['role'] == 'dynamic_center':
                # The fallback table is only a bounds-safe entry. Verify every valid
                # saved anchor resolves to an explicitly audited 1F sign identity.
                from johto_pokecenter_413b import cpu, PARENT_SYMBOLS, ANCHORS, symbol
                run,vals=cpu(root); ok=ident in {symbol(n) for n in ('POKECENTER_2F','TRADE_CENTER','COLOSSEUM','TIME_CAPSULE')}
                for parent,anchor in zip(PARENT_SYMBOLS,ANCHORS):
                    actual=run('JohtoCenterLocation413',e=vals[ident],variables={'wLastLocalMapID':vals[symbol(anchor)]})[0]
                    ok=ok and actual==vals[symbol(parent)] and symbol(parent) in dispatch
                check('dynamic_center_identity_'+ident,ok and 'callab JohtoCenterLocation413' in resolve and fly.count('callab JohtoCenterLocation413')>=2,'must use original 1F identity for sign and saved geographic location')
            else:
                check('neutral_has_no_named_dispatch_' + ident, ident not in dispatch,
                      f'neutral map {ident} must preserve the previous landmark and have no named dispatch')

        alph = [m['id'] for m in maps if m['id'].startswith('JOHTO_RUINS_OF_ALPH_')]
        alph_rooms = {i for i in REQUIRED_DISTINCT_393C if i.startswith('JOHTO_RUINS_OF_ALPH_')}
        alph_parent = 'JOHTO_RUINS_OF_ALPH_LOCAL_ID'
        hidden = set(ALPH_HIDDEN_NAMES_413G)
        check('alph_directional_identity', len(alph) == 15 and len(alph_rooms) == 6 and
            set(alph) == alph_rooms | hidden | {alph_parent} and
            all(dispatch.get(i) != '.johtoRuins' for i in alph_rooms | hidden) and
            dispatch.get(alph_parent) == '.johtoRuins' and
            all(m.get('parent_map_id') == alph_parent for m in maps if m['id'] in alph_rooms | hidden),
            'preserve six independent room names, two hidden-room identities and exact outdoor returns')
        for kind, expected in (('ITEM', 'Alph Item Room'), ('WORD', 'Alph Word Room')):
            members = {i for i in hidden if i.endswith(f'_{kind}_ROOM_LOCAL_ID')}
            labels = {label_targets.get(dispatch.get(i, '')) for i in members}
            check('alph_hidden_identity_' + kind, len(members) == 4 and len(labels) == 1 and
                None not in labels and all(name_text(sign_texts.get(label, '')) == name_text(expected) for label in labels) and
                {i for i, target in dispatch.items() if label_targets.get(target) in labels} == members and
                all(returned_floor(dispatch.get(i, '')) == '0' for i in members),
                'four rooms of this type share one exclusive no-floor popup pointer')
        legacy_table = section(sign, '.LegacyAreaRoomReturns413E', '.LegacyAreaRoomReturnsEnd413E')
        legacy_pairs = re.findall(r'(?m)^\s*db\s+(\w+),\s*(\w+)\s*$', legacy_table)
        legacy_expected = [('MUSEUM_1F','PEWTER_CITY'),('CELADON_MART_1','CELADON_CITY'),
            ('CELADON_MANSION_1','CELADON_CITY'),('GAME_CORNER','CELADON_CITY'),
            ('POKEMONTOWER_1','LAVENDER_TOWN'),('MANSION_1','CINNABAR_ISLAND'),('SILPH_CO_1F','SAFFRON_CITY')]
        legacy_code = section(sign, '.legacyAreaRoomReturn413E', '.AreaRoomReturns408B')
        check('legacy_local_returns', legacy_pairs == legacy_expected == [tuple(v) for v in contract['legacy_local_returns']] and
            'ld a, [wCurRegion]\n\tcp MAP_REGION_KANTO\n\tjr nz, .notAreaRoomReturn408B' in legacy_code and
            'ld a, [wMapNameSignLastRegion]\n\tcp MAP_REGION_KANTO\n\tjr nz, .notAreaRoomReturn408B' in legacy_code and
            'jr .areaRoomReturnLoop408B' in legacy_code and
            'cp JOHTO_RUNTIME_MAP_HANDLE\n\tjr nz, .legacyAreaRoomReturn413E' in sign,
            'legacy return whitelist uses exact source/destination and both region guards')
        # Check actual pointer identity, not just the displayed name or a dispatch count.
        for ident in sorted(REQUIRED_DISTINCT_393C):
            label = label_targets.get(dispatch.get(ident, ''))
            name = sign_texts.get(label, '')
            expected, host = TOWN_MAP_HOST_EXCEPTIONS[ident]
            check('distinct_popup_' + ident,
                  label is not None and name_text(name) == name_text(expected) and
                  sum(label_targets.get(target) == label for target in dispatch.values()) == 1,
                  'reviewed physical location must own a distinct name pointer, not the host landmark')
        for entry in maps:
            if entry['role'] != 'named':
                continue
            ident = entry['id']
            label = label_targets.get(dispatch.get(ident, ''))
            actual_name = sign_texts.get(label, '').removesuffix('@')
            tag = returned_floor(dispatch.get(ident, ''))
            if actual_name and tag is not None:
                try:
                    rendered = rendered_johto_name(actual_name, tag)
                    fits = len(rendered) <= 18
                except ValueError:
                    rendered, fits = tag, False
                check('popup_width_' + ident, fits, f'{rendered!r} must fit 18 interior columns')

        # Every contract parent return must exist exactly once in the directional ASM table.
        return_table = section(sign, '.AreaRoomReturns408B', '.AreaRoomReturnsEnd408B')
        actual_pairs = re.findall(r'(?m)^\s*db\s+(JOHTO_\w+_LOCAL_ID),\s*(JOHTO_\w+_LOCAL_ID)\s*$', return_table)
        expected_pairs = [(m['id'], m['parent_map_id']) for m in maps if m.get('parent_map_id')]
        check('area_return_pairs', actual_pairs == expected_pairs and len(actual_pairs) == len(set(actual_pairs)),
              f'ASM directional pairs={len(actual_pairs)}, contract pairs={len(expected_pairs)}; '
              'each indoor source must match only its exact parent destination')
        map_change = section(sign, '.mapChanged', '.resolveLandmark')
        map_change_code = '\n'.join(line.split(';', 1)[0].strip() for line in map_change.splitlines()
                                      if line.split(';', 1)[0].strip())
        check('area_return_hook_order',
              re.search(r'call \.IsAreaRoomReturn408B\s*push af\s*call \.GetIdentityKey\s*ld \[wMapNameSignLastMap\], a', map_change_code) is not None and
              re.search(r'pop af\s*jr nc, \.normalMapChanged408B\s*call \.ResolvePhysicalLandmark\s*jp \.storeWithoutShowing', map_change_code) is not None,
              'the exact return check must run before overwriting the previous map and silently store the parent identity')
        helper = section(sign, '.IsAreaRoomReturn408B', '.AreaRoomReturns408B')
        check('area_return_region_guard',
              'cp JOHTO_RUNTIME_MAP_HANDLE' in helper and 'cp MAP_REGION_JOHTO' in helper and
              'ld a, [wMapNameSignLastRegion]' in helper and 'cp MAP_REGION_JOHTO' in helper,
              'directional suppression must require both source and destination to be native Johto maps')

        # Ordinary town Marts and Pokecenters have exterior signage: inherit the area indoors.
        expected_marts = {
            'JOHTO_CHERRYGROVE_MART_LOCAL_ID': 'JOHTO_CHERRYGROVE_LOCAL_ID',
            'JOHTO_VIOLET_MART_LOCAL_ID': 'JOHTO_VIOLET_CITY_LOCAL_ID',
            'JOHTO_AZALEA_MART_LOCAL_ID': 'JOHTO_AZALEA_TOWN_LOCAL_ID',
            'JOHTO_ECRUTEAK_MART_LOCAL_ID': 'JOHTO_ECRUTEAK_CITY_LOCAL_ID',
            'JOHTO_OLIVINE_MART_LOCAL_ID': 'JOHTO_OLIVINE_CITY_LOCAL_ID',
            'JOHTO_BLACKTHORN_MART_LOCAL_ID': 'JOHTO_BLACKTHORN_CITY_LOCAL_ID',
        }
        for ident, parent in expected_marts.items():
            entry = next((m for m in maps if m['id'] == ident), {})
            target = dispatch.get(ident, '')
            parent_target = dispatch.get(parent, '')
            check('mart_inherits_' + ident,
                  entry.get('role') == 'inherit' and entry.get('parent_map_id') == parent and
                  bool(parent_target) and target == parent_target and returned_floor(target) == '0',
                  f'role={entry.get("role")}, parent={entry.get("parent_map_id")}, target={target}, parent target={parent_target}')

        pokecenters = [m for m in maps if 'POKECENTER_1F' in m['id']]
        check('all_pokecenters_inherit', len(pokecenters) == 12 and
              all(m['role'] == 'inherit' for m in pokecenters),
              f'Pokecenter maps={len(pokecenters)}; all must inherit the outdoor area')

        # REF-408: all eight exterior-marked Gyms (nine maps) inherit the host city.
        expected_gyms = {
            'JOHTO_VIOLET_GYM_LOCAL_ID': 'JOHTO_VIOLET_CITY_LOCAL_ID',
            'JOHTO_AZALEA_GYM_LOCAL_ID': 'JOHTO_AZALEA_TOWN_LOCAL_ID',
            'JOHTO_GOLDENROD_GYM_LOCAL_ID': 'JOHTO_GOLDENROD_CITY_LOCAL_ID',
            'JOHTO_ECRUTEAK_GYM_LOCAL_ID': 'JOHTO_ECRUTEAK_CITY_LOCAL_ID',
            'JOHTO_CIANWOOD_GYM_LOCAL_ID': 'JOHTO_CIANWOOD_CITY_LOCAL_ID',
            'JOHTO_OLIVINE_GYM_LOCAL_ID': 'JOHTO_OLIVINE_CITY_LOCAL_ID',
            'JOHTO_MAHOGANY_GYM_LOCAL_ID': 'JOHTO_MAHOGANY_TOWN_LOCAL_ID',
            'JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID': 'JOHTO_BLACKTHORN_CITY_LOCAL_ID',
            'JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID': 'JOHTO_BLACKTHORN_CITY_LOCAL_ID',
        }
        for ident, parent in expected_gyms.items():
            entry = next((m for m in maps if m['id'] == ident), {})
            target = dispatch.get(ident, '')
            parent_target = dispatch.get(parent, '')
            check('gym_inherits_' + ident,
                  entry.get('role') == 'inherit' and entry.get('parent_map_id') == parent and
                  bool(parent_target) and target == parent_target and returned_floor(target) == '0',
                  f'role={entry.get("role")}, parent={entry.get("parent_map_id")}, target={target}, parent target={parent_target}')

        special_id = 'JOHTO_MAHOGANY_MART_1F_LOCAL_ID'
        special = next((m for m in maps if m['id'] == special_id), {})
        special_target = dispatch.get(special_id, '')
        special_label = label_targets.get(special_target)
        check('mahogany_special_mart_named',
              special.get('role') == 'named' and special.get('name') == 'Mahogany Mart' and
              special.get('parent_map_id') == 'JOHTO_MAHOGANY_TOWN_LOCAL_ID' and
              special_target != dispatch.get('JOHTO_MAHOGANY_TOWN_LOCAL_ID') and
              sign_texts.get(special_label) == 'Mahogany Mart@' and returned_floor(special_target) == '0',
              'unmarked Mahogany souvenir shop must retain its own name and silent return to town')

        inherit_expected = set(expected_marts) | set(expected_gyms) | {m['id'] for m in pokecenters}
        inherit_actual = {m['id'] for m in maps if m['role'] == 'inherit'}
        check('inherit_policy_exact', inherit_actual == inherit_expected,
              f'inherit maps={len(inherit_actual)}; expected only 6 ordinary Marts + 12 Pokecenters + 9 Gym maps')

        residential = [m for m in maps if any(token in m['id'] for token in
                       ('_HOUSE_', '_HOME_', 'FAMILYS', 'BARN', 'FARMHOUSE')) and
                       'LIGHTHOUSE' not in m['id'] and 'WAREHOUSE' not in m['id']]
        check('all_residences_named', len(residential) == 35 and
              all(m['role'] == 'named' and bool(m.get('name')) and bool(m.get('parent_map_id'))
                  for m in residential),
              f'residential maps={len(residential)}; every house/barn/farmhouse must have its own name and exact parent')

        switch_room = next((m for m in maps if m['id'] ==
                            'JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID'), {})
        check('switch_room_returns_to_goldenrod_silently',
              switch_room.get('role') == 'named' and
              switch_room.get('parent_map_id') == 'JOHTO_GOLDENROD_CITY_LOCAL_ID',
              f'Switch Room policy={switch_room}')

        dept_elevator = next((m for m in maps if m['id'] == 'JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID'), {})
        dept_floors = [m for m in maps if m['id'].startswith('JOHTO_GOLDENROD_DEPT_STORE_') and
                       m['id'] not in ('JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID', 'JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID')]
        check('dept_store_floor_signs_preserved',
              dept_elevator.get('role') == 'neutral' and len(dept_floors) == 7 and
              all(m['role'] == 'named' and m.get('name') == 'Dept Store' for m in dept_floors),
              'B1F and 1F-6F retain separate Dept Store floor signs; elevator remains neutral')
        # Legacy Kanto rooms use the established special-name namespace. Verify
        # the actual map-to-tag lookup and the numeric index-to-string lookup.
        floor_table = section(sign, '.KnownFloorMapList', '.IsNeutralMap')
        special_table = section(sign, '.SpecialNameTable', '.GameCornerName')
        special_labels = re.findall(r'(?m)^\s*dw\s+(\.\w+)\s*$', special_table)
        for index, (ident, key, name) in enumerate(KANTO_LEAGUE_393C, 13):
            tag = 'MAP_NAME_SIGN_LEAGUE_' + key
            label = '.KantoLeague' + key + '393CName'
            check('kanto_league_popup_' + ident,
                  re.search(rf'(?m)^DEF {tag} EQU MAP_NAME_SIGN_SPECIAL \| {index}$', sign) is not None and
                  re.search(rf'(?m)^\s*db {ident}, {tag}\s*\n\s*dw PokemonLeagueName\s*$', floor_table) is not None and
                  len(re.findall(rf'(?m)^\s*db {ident},', floor_table)) == 1 and
                  len(special_labels) > index and special_labels[index] == label and
                  re.search(rf'(?m)^{re.escape(label)}\s*\n\s*db "{re.escape(name)}@"$', sign) is not None and
                  len(name) <= 18,
                  f'{ident} must resolve to private tag {index} and render {name!r}')

        init = section(sign, '.mapChanged', '.resolveLandmark')
        check('neutral_popup_inherits_previous',
              re.search(r'call \.IsNeutralMap\s*jr nz, \.resolveLandmark', init) is not None and
              re.search(r'jp nz, \.cancel', init) is not None and
              re.search(r'call \.ResolvePhysicalLandmark\s*jp \.storeWithoutShowing', init) is not None,
              'neutral transitions must cancel popup, and Continue inside gate must not display fallback')
    except (OSError, ValueError, TypeError, KeyError, AssertionError, AttributeError) as exc:
        check('read_and_parse', False, str(exc))

    return {'schema': 'johto-map-sign-audit-v2', 'status': 'PASS_STATIC_ONLY' if not errors else 'FAIL',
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
