"""REF-408 map-name sign policy regression tests."""
from __future__ import annotations
import json
import sys
import unittest
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from johto_map_name_sign_audit import audit

CONTRACT = ROOT / 'tools/johto_map_name_sign_contracts.json'
SIGN = ROOT / 'engine/overworld/map_name_sign.asm'


class MapNameSignPolicy408Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads(CONTRACT.read_text(encoding='utf-8'))
        cls.maps = {m['id']: m for m in cls.contract['active_maps']}
        cls.sign = SIGN.read_text(encoding='utf-8')

    def test_full_active_map_policy_audit(self):
        report = audit(ROOT)
        self.assertEqual(report['status'], 'PASS_STATIC_ONLY', report['errors'])
        self.assertEqual(len(self.maps), 244)
        self.assertEqual({r: sum(m['role'] == r for m in self.maps.values())
                          for r in ('named', 'inherit', 'neutral', 'dynamic_center')},
                         {'named': 192, 'inherit': 27, 'neutral': 21, 'dynamic_center': 4})

    def test_every_residential_map_has_its_own_name_and_parent(self):
        residences = [m for m in self.maps.values() if any(token in m['id']
                      for token in ('_HOUSE_', '_HOME_', 'FAMILYS', 'BARN', 'FARMHOUSE'))
                      and 'LIGHTHOUSE' not in m['id'] and 'WAREHOUSE' not in m['id']]
        self.assertEqual(len(residences), 35)
        for entry in residences:
            self.assertEqual(entry['role'], 'named', entry['id'])
            self.assertTrue(entry.get('name'), entry['id'])
            self.assertTrue(entry.get('parent_map_id'), entry['id'])

    def test_all_ordinary_marts_inherit_the_city_identity(self):
        expected = {
            'JOHTO_CHERRYGROVE_MART_LOCAL_ID': 'JOHTO_CHERRYGROVE_LOCAL_ID',
            'JOHTO_VIOLET_MART_LOCAL_ID': 'JOHTO_VIOLET_CITY_LOCAL_ID',
            'JOHTO_AZALEA_MART_LOCAL_ID': 'JOHTO_AZALEA_TOWN_LOCAL_ID',
            'JOHTO_ECRUTEAK_MART_LOCAL_ID': 'JOHTO_ECRUTEAK_CITY_LOCAL_ID',
            'JOHTO_OLIVINE_MART_LOCAL_ID': 'JOHTO_OLIVINE_CITY_LOCAL_ID',
            'JOHTO_BLACKTHORN_MART_LOCAL_ID': 'JOHTO_BLACKTHORN_CITY_LOCAL_ID',
        }
        for ident, parent in expected.items():
            self.assertEqual(self.maps[ident]['role'], 'inherit', ident)
            self.assertEqual(self.maps[ident]['parent_map_id'], parent, ident)

    def test_all_twelve_pokecenters_inherit(self):
        centers = [m for m in self.maps.values() if 'POKECENTER_1F' in m['id']]
        self.assertEqual(len(centers), 12)
        self.assertTrue(all(m['role'] == 'inherit' for m in centers))

    def test_bill_family_and_other_homes_have_distinct_dispatches(self):
        expected = {
            'JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID': '.johtoGoldenrod143401A',
            'JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID': '.johtoGuideGentsHouse408C',
            'JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID': '.johtoRoute26HealHouse408C',
            'JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID': '.johtoDayOfWeekSiblingsHouse408C',
            'JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID': '.johtoRoute27SandstormHouse408C',
            'JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID': '.johtoRoute28SteelWingHouse408C',
        }
        for ident, target in expected.items():
            self.assertRegex(self.sign, rf'(?m)^\s*cp {re.escape(ident)}\s*\n\s*jp z, {re.escape(target)}\s*$')

    def test_olivine_beta_house_uses_player_facing_name(self):
        self.assertEqual(self.maps['JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID']['name'], 'Olivine House')
        self.assertIn('.JohtoOlivine33403AName: db "Olivine House@"', self.sign)

    def test_switch_room_exit_to_goldenrod_is_directionally_silent(self):
        entry = self.maps['JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID']
        self.assertEqual(entry['role'], 'named')
        self.assertEqual(entry['parent_map_id'], 'JOHTO_GOLDENROD_CITY_LOCAL_ID')

    def test_department_store_keeps_b1f_and_1f_through_6f(self):
        floors = [self.maps[f'JOHTO_GOLDENROD_DEPT_STORE_{floor}_LOCAL_ID']
                  for floor in ('B1F', '1F', '2F', '3F', '4F', '5F', '6F')]
        self.assertTrue(all(m['role'] == 'named' and m['name'] == 'Dept Store' for m in floors))
        self.assertEqual([m['floor_tag'] for m in floors], ['$81', '1', '2', '3', '4', '5', '6'])
        self.assertEqual(self.maps['JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID']['role'], 'neutral')

    def test_all_nine_gym_maps_inherit_host_city(self):
        expected = {
            'JOHTO_VIOLET_GYM_LOCAL_ID': ('JOHTO_VIOLET_CITY_LOCAL_ID', '.johtoViolet'),
            'JOHTO_AZALEA_GYM_LOCAL_ID': ('JOHTO_AZALEA_TOWN_LOCAL_ID', '.johtoAzalea'),
            'JOHTO_GOLDENROD_GYM_LOCAL_ID': ('JOHTO_GOLDENROD_CITY_LOCAL_ID', '.johtoGoldenrod'),
            'JOHTO_ECRUTEAK_GYM_LOCAL_ID': ('JOHTO_ECRUTEAK_CITY_LOCAL_ID', '.johtoEcruteak'),
            'JOHTO_CIANWOOD_GYM_LOCAL_ID': ('JOHTO_CIANWOOD_CITY_LOCAL_ID', '.johtoCianwood'),
            'JOHTO_OLIVINE_GYM_LOCAL_ID': ('JOHTO_OLIVINE_CITY_LOCAL_ID', '.johtoOlivine'),
            'JOHTO_MAHOGANY_GYM_LOCAL_ID': ('JOHTO_MAHOGANY_TOWN_LOCAL_ID', '.johtoMahogany'),
            'JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID': ('JOHTO_BLACKTHORN_CITY_LOCAL_ID', '.johtoBlackthorn'),
            'JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID': ('JOHTO_BLACKTHORN_CITY_LOCAL_ID', '.johtoBlackthorn'),
        }
        for ident, (parent, target) in expected.items():
            with self.subTest(ident=ident):
                self.assertEqual(self.maps[ident]['role'], 'inherit')
                self.assertEqual(self.maps[ident]['parent_map_id'], parent)
                self.assertNotIn('floor_tag', self.maps[ident])
                for key in (ident, parent):
                    self.assertRegex(self.sign, rf'(?m)^\s*cp {re.escape(key)}\s*\n\s*jp z, {re.escape(target)}\s*$')

    def test_mahogany_unmarked_mart_retains_name_and_silent_return(self):
        ident = 'JOHTO_MAHOGANY_MART_1F_LOCAL_ID'
        entry = self.maps[ident]
        self.assertEqual(entry['role'], 'named')
        self.assertEqual(entry['name'], 'Mahogany Mart')
        self.assertEqual(entry['parent_map_id'], 'JOHTO_MAHOGANY_TOWN_LOCAL_ID')
        self.assertIn('cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID\n    jp z, .johtoMahoganyMart393C', self.sign)
        self.assertIn('db JOHTO_MAHOGANY_MART_1F_LOCAL_ID, JOHTO_MAHOGANY_TOWN_LOCAL_ID', self.sign)

    def test_policy_fault_injections_fail_closed(self):
        files = (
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
        cases = (
            ('db JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID, JOHTO_LAKE_OF_RAGE_LOCAL_ID',
             'db JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID, JOHTO_ROUTE_43_LOCAL_ID',
             'area_return_pairs'),
            ('cp JOHTO_VIOLET_GYM_LOCAL_ID\n    jp z, .johtoViolet',
             'cp JOHTO_VIOLET_GYM_LOCAL_ID\n    jp z, .johtoGym130396A',
             'gym_inherits_JOHTO_VIOLET_GYM_LOCAL_ID'),
            ('cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID\n    jp z, .johtoMahoganyMart393C',
             'cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID\n    jp z, .johtoMahogany',
             'mahogany_special_mart_named'),
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in files:
                dst = root / name
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, dst)
            for old, new, expected in cases:
                with self.subTest(expected=expected):
                    self.assertIn(old, self.sign)
                    (root / 'engine/overworld/map_name_sign.asm').write_text(
                        self.sign.replace(old, new, 1), encoding='utf-8')
                    report = audit(root)
                    self.assertEqual(report['status'], 'FAIL')
                    self.assertTrue(any(expected in e for e in report['errors']), report['errors'])

    def test_version_label_is_canonical(self):
        version = (ROOT / 'data/game_version.asm').read_text(encoding='utf-8')
        from rpp_version import canonical_matches
        self.assertTrue(canonical_matches(version))


if __name__ == '__main__':
    unittest.main()
