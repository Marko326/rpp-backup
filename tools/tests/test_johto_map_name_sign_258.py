"""Regression/fault-injection: missing any future Johto gate or route popup must fail."""
from __future__ import annotations
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from johto_map_name_sign_audit import audit
from johto_pilot_migration_audit import audit_project

FILES = (
    'tools/johto_map_name_sign_contracts.json',
    'engine/overworld/map_name_sign.asm',
    'engine/fly_town_map_helpers.asm',
    'text/map_names.asm',
    'data/johto_pilot_runtime_assets.asm',
    'constants/region_map_constants.asm',
    'constants/johto_fixed_map_ids.asm',
    'data/johto_pokecenter_2f_stage/runtime.asm',
    'data/johto_pokecenter_2f_stage/Pokecenter2F.gold.roles.bin',
    'data/johto_pokecenter_2f_stage/TradeCenter.gold.roles.bin',
    'data/johto_pokecenter_2f_stage/Colosseum.gold.roles.bin',
    'data/johto_pokecenter_2f_stage/TimeCapsule.gold.roles.bin',
)


class MapNameSign258Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for relative in FILES:
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, target)

    def tearDown(self):
        self.tmp.cleanup()

    def mutate(self, relative: str, old: str, new: str) -> None:
        path = self.root / relative
        source = path.read_text(encoding='utf-8')
        self.assertIn(old, source, f'fixture has changed: {old}')
        path.write_text(source.replace(old, new, 1), encoding='utf-8')

    def expect_fails(self, name: str):
        report = audit(self.root)
        self.assertEqual(report['status'], 'FAIL')
        self.assertTrue(any(name in error for error in report['errors']), report['errors'])

    def test_all_active_map_signs_and_save_names_pass(self):
        report = audit(self.root)
        self.assertEqual(report['status'], 'PASS_STATIC_ONLY', report['errors'])
        self.assertEqual(len([c for c in report['checks'] if c['check'].startswith('town_name_')]),
                         len(json.loads((self.root / 'tools/johto_map_name_sign_contracts.json').read_text())['active_maps']))

    def test_missing_north_gate_reproduces_257_bug(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '\tcp JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID\n\tret z\n', '')
        self.expect_fails('all_neutral_gates')

    def test_losing_a_previously_working_south_gate_also_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '\tcp JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID\n\tret z\n', '')
        self.expect_fails('all_neutral_gates')

    def test_added_runtime_slot_without_contract_fails_closed(self):
        self.mutate('data/johto_pilot_runtime_assets.asm',
                    'JohtoPilotRuntimeResourceDescriptors::',
                    'JohtoPilotRuntimeResourceDescriptors::\n    db JOHTO_ROUTE_37_LOCAL_ID, 0, 0, 0')
        self.expect_fails('active_map_coverage')

    def test_contract_missing_existing_route_fails_closed(self):
        path = self.root / 'tools/johto_map_name_sign_contracts.json'
        data = json.loads(path.read_text())
        data['active_maps'] = [m for m in data['active_maps'] if m['id'] != 'JOHTO_ROUTE_36_LOCAL_ID']
        path.write_text(json.dumps(data), encoding='utf-8')
        self.expect_fails('active_map_coverage')

    def test_new_route_missing_popup_dispatch_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '\tcp JOHTO_ROUTE_36_LOCAL_ID\n\tjp z, .johtoRoute36', '')
        self.expect_fails('all_named_dispatches')

    def test_popup_jumps_to_generic_johto_fallback_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '\tld hl, .JohtoRoute36Name', '\tld hl, .JohtoUnknownName')
        self.expect_fails('popup_name_JOHTO_ROUTE_36_LOCAL_ID')

    def test_wrong_popup_literal_fails_even_if_dispatch_is_present(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '.JohtoRoute36Name: db "Route 36@"', '.JohtoRoute36Name: db "Johto@"')
        self.expect_fails('popup_name_JOHTO_ROUTE_36_LOCAL_ID')

    def test_save_and_town_map_label_mismatch_fails(self):
        self.mutate('engine/fly_town_map_helpers.asm',
                    'JohtoPilotRoute36Name:: db "Route 36@"',
                    'JohtoPilotRoute36Name:: db "Johto@"')
        self.expect_fails('town_name_JOHTO_ROUTE_36_LOCAL_ID')

    def test_region_guard_removed_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '\tcp MAP_REGION_JOHTO\n\tjr nz, .legacyNeutralMap',
                    '\tcp MAP_REGION_JOHTO\n\tnop')
        self.expect_fails('region_handle_guard')

    def test_neutral_gate_misclassified_as_road_fails(self):
        path = self.root / 'tools/johto_map_name_sign_contracts.json'
        data = json.loads(path.read_text())
        gate = next(m for m in data['active_maps'] if m['id'] == 'JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID')
        gate['role'] = 'named'
        gate['name'] = 'Route 36'
        path.write_text(json.dumps(data), encoding='utf-8')
        self.expect_fails('contract_policy_JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID')

    def test_whirl_all_eight_floor_tags_and_one_line_width(self):
        maps = json.loads((self.root / 'tools/johto_map_name_sign_contracts.json').read_text())['active_maps']
        expected = {'NW': '1', 'NE': '1', 'SW': '1', 'SE': '1',
                    'CAVE': 'MAP_NAME_SIGN_BASEMENT | 1', 'B1F': 'MAP_NAME_SIGN_BASEMENT | 1',
                    'B2F': 'MAP_NAME_SIGN_BASEMENT | 2', 'LUGIA_CHAMBER': 'MAP_NAME_SIGN_BASEMENT | 2'}
        actual = {m['id'].removeprefix('JOHTO_WHIRL_ISLAND_').removesuffix('_LOCAL_ID'): m['floor_tag']
                  for m in maps if m['id'].startswith('JOHTO_WHIRL_ISLAND_')}
        self.assertEqual(actual, expected)
        for suffix in ('1F', 'B1F', 'B2F'):
            self.assertLessEqual(len('Whirl Islands ' + suffix), 18)
        self.assertEqual(audit(self.root)['status'], 'PASS_STATIC_ONLY')

    def test_missing_surface_floor_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '.johtoWhirl1F376N\n    ld hl, .JohtoWhirlIslandsName\n    ld b, 1',
                    '.johtoWhirl1F376N\n    ld hl, .JohtoWhirlIslandsName\n    ld b, 0')
        self.expect_fails('popup_floor_JOHTO_WHIRL_ISLAND_NW_LOCAL_ID')

    def test_connector_routed_to_wrong_floor_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID\n    jp z, .johtoWhirlB1F376M',
                    'cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID\n    jp z, .johtoWhirl1F376N')
        self.expect_fails('popup_floor_JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID')

    def test_chamber_routed_to_wrong_floor_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID\n    jp z, .johtoWhirlLugia393C',
                    'cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID\n    jp z, .johtoWhirlB1F376M')
        self.expect_fails('popup_floor_JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID')

    def test_existing_union_cave_floor_cannot_disappear(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '.johtoUnionCave1F\n    ld hl, .JohtoUnionCaveName\n    ld b, 1',
                    '.johtoUnionCave1F\n    ld hl, .JohtoUnionCaveName\n    ld b, 0')
        self.expect_fails('popup_floor_JOHTO_UNION_CAVE_1F_LOCAL_ID')

    def test_floor_transition_compare_cannot_be_removed(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'ld a, [wMapNameSignFloor]\n\tcp b\n\tjr nz, .newLandmark',
                    'ld a, [wMapNameSignFloor]\n\tcp b\n\tnop')
        self.expect_fails('floor_change_identity')

    def test_new_landmark_floor_store_cannot_disappear(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '.newLandmark\n\tld a, l\n\tld [wMapNameSignNamePtr], a\n\tld a, h\n\tld [wMapNameSignNamePtr + 1], a\n\tld a, b\n\tld [wMapNameSignFloor], a',
                    '.newLandmark\n\tld a, l\n\tld [wMapNameSignNamePtr], a\n\tld a, h\n\tld [wMapNameSignNamePtr + 1], a\n\tld a, b')
        self.expect_fails('floor_store_new_landmark')

    def test_silent_floor_store_cannot_disappear(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '.storeWithoutShowing\n\tld a, l\n\tld [wMapNameSignNamePtr], a\n\tld a, h\n\tld [wMapNameSignNamePtr + 1], a\n\tld a, b\n\tld [wMapNameSignFloor], a',
                    '.storeWithoutShowing\n\tld a, l\n\tld [wMapNameSignNamePtr], a\n\tld a, h\n\tld [wMapNameSignNamePtr + 1], a\n\tld a, b')
        self.expect_fails('floor_store_without_showing')

    def test_initial_resolution_cannot_skip_silent_store(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'jr z, .storeWithoutShowing', 'jr z, .sameLandmark')
        self.expect_fails('floor_initial_resolution')

    def test_cancel_cannot_keep_stale_timer(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '.cancel\n\txor a\n\tld [wMapNameSignTimer], a', '.cancel\n\txor a')
        self.expect_fails('floor_cancel_no_stale_popup')

    def test_floor_suffix_cannot_lose_basement_prefix(self):
        self.mutate('engine/overworld/map_name_sign.asm', 'ld [hl], "B"', 'ld [hl], " "')
        self.expect_fails('floor_suffix_render')

    def test_floor_suffix_inverted_basement_branch_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'jr z, .floorNumberReady', 'jr nz, .floorNumberReady')
        self.expect_fails('floor_suffix_render')

    def test_floor_suffix_missing_separator_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'ld [hl], " "\n\tinc hl\n.omitFloorSeparator', '.omitFloorSeparator')
        self.expect_fails('floor_suffix_render')

    def test_floor_suffix_wrong_long_name_exception_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'ld de, SeafoamIslandsName\n\tcall .CompareNamePointer',
                    'ld de, PokemonMansionName\n\tcall .CompareNamePointer')
        self.expect_fails('floor_suffix_render')

    def test_floor_suffix_inverted_separator_branch_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'jr z, .writeFloorSeparator', 'jr nz, .writeFloorSeparator')
        self.expect_fails('floor_suffix_render')

    def test_floor_suffix_decimal_tens_fails(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'jr c, .writeFloorDigits', 'jr nc, .writeFloorDigits')
        self.expect_fails('floor_suffix_render')

    def test_missing_floor_policy_fails_closed(self):
        path = self.root / 'tools/johto_map_name_sign_contracts.json'
        data = json.loads(path.read_text())
        entry = next(m for m in data['active_maps'] if m['id'] == 'JOHTO_WHIRL_ISLAND_SE_LOCAL_ID')
        del entry['floor_tag']
        path.write_text(json.dumps(data), encoding='utf-8')
        self.expect_fails('contract_policy_JOHTO_WHIRL_ISLAND_SE_LOCAL_ID')

    def test_alph_chamber_cannot_lose_separate_identity(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID\n    jp z, .johtoAlphKabuto393C',
                    'cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID\n    jp z, .johtoRuins')
        self.expect_fails('alph_directional_identity')

    def test_silver_room_cannot_collapse_to_outside(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID\n    jp z, .johtoSilverRoom2393C',
                    'cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID\n    jp z, .johtoSilver385B')
        self.expect_fails('distinct_popup_JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID')

    def test_long_popup_is_rejected(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    '.JohtoSilverRoom1393CName: db "Silver Cave Room 1@"',
                    '.JohtoSilverRoom1393CName: db "Silver Cave Room One@"')
        self.expect_fails('popup_width_JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID')

    def test_legacy_league_special_index_is_checked(self):
        self.mutate('engine/overworld/map_name_sign.asm',
                    'dw .KantoLeagueBRUNO393CName', 'dw .KantoLeagueAGATHA393CName')
        self.expect_fails('kanto_league_popup_BRUNOS_ROOM')

    def test_integrated_migration_report_contains_sign_check(self):
        # Check the main audit has been wired up: use full project rather than
        # replacing dozens of unrelated Gold/map assets in this small fixture.
        report = audit_project(ROOT)
        sign_checks = [c for c in report['checks'] if c['check'] == 'johto_map_sign_all_neutral_gates']
        self.assertTrue(sign_checks, 'main audit no longer wires the map-sign gate')
        self.assertTrue(all(c['status'] == 'PASS' for c in sign_checks), sign_checks)


if __name__ == '__main__':
    unittest.main()
