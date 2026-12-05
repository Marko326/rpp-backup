"""REF-338 Surf/forest border bug: full Gold active-map negative tests."""
from __future__ import annotations
import os, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_gold_outdoor_border_audit_339 import audit
GOLD=Path(os.environ.get('GOLD_SOURCE_ROOT','/mnt/data/ref338_visual_sources'))

@unittest.skipUnless((GOLD/'data/maps/attributes.asm').exists(),'requires real Gold attributes')
class ActiveGoldBorders339(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clean=audit(ROOT,GOLD)
    def check_mutation(self,path,old,new,expected_map):
        src=(ROOT/path).read_text()
        self.assertEqual(src.count(old),1,path)
        result=audit(ROOT,GOLD,{path:src.replace(old,new,1)})
        self.assertEqual('FAIL',result['status'])
        self.assertTrue(any(expected_map+':' in e for e in result['errors']),result['errors'])
    def test_full_active_maps_and_all_shared_borders(self):
        r=self.clean
        self.assertEqual('PASS_STATIC_ONLY',r['status'],r['errors'])
        self.assertEqual(224,r['active_maps'])
        self.assertEqual(224,len(r['rows']))
        self.assertEqual(list(range(224)), [row['slot'] for row in r['rows']])
        self.assertEqual(
            ['EcruteakLugiaSpeechHouse', 'DanceTheater', 'EcruteakMart', 'EcruteakItemfinderHouse',
             'OlivineTimsHouse', 'OlivineHouseBeta', 'OlivinePunishmentSpeechHouse',
             'OlivineGoodRodHouse', 'OlivineCafe', 'OlivineMart', 'Route39Barn',
             'Route39Farmhouse', 'ManiasHouse', 'CianwoodPharmacy', 'CianwoodPhotoStudio',
             'CianwoodLugiaSpeechHouse', 'MahoganyRedGyaradosSpeechHouse',
             'LakeOfRageHiddenPowerHouse', 'LakeOfRageMagikarpHouse',
             'BlackthornDragonSpeechHouse', 'BlackthornEmysHouse', 'BlackthornMart',
             'MoveDeletersHouse', 'NationalParkBugContest'],
            [row['map'] for row in r['rows'][200:224]])
        self.assertTrue(all(row['runtime_border'] == '$00' for row in r['rows'][200:224]))
        self.assertGreaterEqual(r['outdoor_shared_count'],25)
        self.assertTrue(all(row['verdict']=='PASS' for row in r['rows'] if row['tileset']=='JOHTO_PILOT'))
    def test_connected_headers_keep_active_slot_identity_and_border(self):
        rows = self.clean['rows']
        self.assertEqual([(85, 'Route27', '$35'), (86, 'Route27SandstormHouse', '$00'),
                          (87, 'TohjoFalls', '$09'), (88, 'Route26', '$05'),
                          (89, 'Route26HealHouse', '$00'), (90, 'DayOfWeekSiblingsHouse', '$00'),
                          (91, 'VictoryRoadGate', '$00'), (92, 'VictoryRoad', '$1d'), (93, 'Route23', '$0f'), (94, 'IndigoPlateauPokecenter1F', '$00')],
                         [(r['slot'], r['map'], r['runtime_border']) for r in rows[85:95]])
        self.assertEqual([(95,'WillsRoom','$00'),(96,'KogasRoom','$00'),(97,'BrunosRoom','$00'),(98,'KarensRoom','$00'),(99,'LancesRoom','$00'),(100,'HallOfFame','$00')], [(r['slot'],r['map'],r['runtime_border']) for r in rows[95:101]])
        self.assertEqual([(101,'Route28','$2c'),(102,'SilverCaveOutside','$2c'),(103,'SilverCavePokecenter1F','$00'),(104,'Route28SteelWingHouse','$00'),(105,'SilverCaveRoom1','$09'),(106,'SilverCaveRoom2','$09'),(107,'SilverCaveRoom3','$09'),(108,'SilverCaveItemRooms','$09')], [(r['slot'],r['map'],r['runtime_border']) for r in rows[101:109]])
        self.assertEqual([(109,'SproutTower1F','$00'),(110,'SproutTower2F','$00'),(111,'SproutTower3F','$00')], [(r['slot'],r['map'],r['runtime_border']) for r in rows[109:112]])
        self.assertEqual([(112,"EcruteakTinTowerEntrance","$00"),(113,"EcruteakTinTowerBackEntrance","$00")]+[(113+i,f"TinTower{i}F","$00") for i in range(1,10)]+[(123,"TinTowerRoof","$00")], [(r["slot"],r["map"],r["runtime_border"]) for r in rows[112:124]])
        self.assertEqual([(123+i,f"OlivineLighthouse{i}F","$00") for i in range(1,7)], [(r["slot"],r["map"],r["runtime_border"]) for r in rows[124:130]])
        self.assertEqual([(130, 'RuinsOfAlphResearchCenter', '$00'), (131, 'RuinsOfAlphKabutoChamber', '$00'), (132, 'RuinsOfAlphOmanyteChamber', '$00'), (133, 'RuinsOfAlphAerodactylChamber', '$00'), (134, 'RuinsOfAlphHoOhChamber', '$00'), (135, 'RuinsOfAlphInnerChamber', '$00')], [(r["slot"],r["map"],r["runtime_border"]) for r in rows[130:136]])
        self.assertEqual([(136,'MahoganyMart1F','$00'),(137,'TeamRocketBaseB1F','$00'),(138,'TeamRocketBaseB2F','$00'),(139,'TeamRocketBaseB3F','$00')], [(r['slot'],r['map'],r['runtime_border']) for r in rows[136:140]])
        self.assertEqual([(140, 'RadioTower1F', '$00'), (141, 'RadioTower2F', '$00'), (142, 'RadioTower3F', '$00'), (143, 'RadioTower4F', '$00'), (144, 'RadioTower5F', '$00')], [(r["slot"],r["map"],r["runtime_border"]) for r in rows[140:145]])
        self.assertEqual([(145, 'GoldenrodUnderground', '$00'), (146, 'GoldenrodUndergroundSwitchRoomEntrances', '$00'), (147, 'GoldenrodDeptStoreB1F', '$00'), (148, 'GoldenrodUndergroundWarehouse', '$00')], [(r["slot"],r["map"],r["runtime_border"]) for r in rows[145:149]])
        self.check_mutation('data/johto_route26_stage/REF381D_connections.asm',
            'JohtoRoute26ConnectedObjects381D::\n    db $05',
            'JohtoRoute26ConnectedObjects381D::\n    db $35', 'Route26')
        self.check_mutation('data/johto_route27_stage/REF380B_runtime.asm',
            'JohtoRoute27RuntimeObjects380B::\n    db $35',
            'JohtoRoute27RuntimeObjects380B::\n    db $05', 'Route27')

    def test_missing_or_mismatched_connected_descriptor_fails_without_slot_shift(self):
        path = 'data/johto_header_descriptors.asm'
        src = (ROOT/path).read_text()
        pair = '    dw JohtoRoute26ConnectedHeader381D\n    db BANK(JohtoRoute26ConnectedHeader381D)\n'
        self.assertIn(pair, src)
        for changed, expected in [(src.replace(pair, '', 1), 'header descriptor statements'),
                                  (src.replace('db BANK(JohtoRoute26ConnectedHeader381D)',
                                               'db BANK(JohtoRoute27ConnectedHeader381D)', 1), 'Route26: malformed')]:
            with self.subTest(expected=expected):
                result = audit(ROOT, GOLD, {path: changed})
                self.assertEqual('FAIL', result['status'])
                self.assertTrue(any(expected in error for error in result['errors']), result['errors'])
                self.assertEqual([], result['rows'])

    def test_cherrygrove_142_surf_viewports_in_block_buffer(self):
        r=self.clean
        self.assertEqual(142,r['water_viewports'])
        self.assertEqual(4260,r['viewport_blocks'])
        self.assertGreater(r['outside_viewport_blocks'],700)
        self.assertEqual('$35',next(x for x in r['rows'] if x['map']=='CherrygroveCity')['runtime_border'])
    def test_all_six_previous_wrong_borders_rejected(self):
        cases=[
            ('data/johto_pilot_map_headers.asm','JohtoPilotCherrygroveRuntimeObjects::\n    db $35','JohtoPilotCherrygroveRuntimeObjects::\n    db $05','CherrygroveCity'),
            ('data/johto_west_runtime_297.asm','JohtoOlivineRuntimeObjects::\n    db $35','JohtoOlivineRuntimeObjects::\n    db $05','OlivineCity'),
            ('data/johto_west_sea_runtime_299.asm','JohtoRoute40RuntimeObjects::\n    db $35','JohtoRoute40RuntimeObjects::\n    db $05','Route40'),
            ('data/johto_west_sea_runtime_299.asm','JohtoRoute41RuntimeObjects::\n    db $35','JohtoRoute41RuntimeObjects::\n    db $05','Route41'),
            ('data/johto_west_sea_runtime_299.asm','JohtoCianwoodRuntimeObjects::\n    db $35','JohtoCianwoodRuntimeObjects::\n    db $05','CianwoodCity'),
            ('data/johto_east_runtime_300.asm','JohtoMahoganyRuntimeObjects::\n    db $71','JohtoMahoganyRuntimeObjects::\n    db $05','MahoganyTown'),
        ]
        for args in cases:
            with self.subTest(map=args[-1]): self.check_mutation(*args)
    def test_mature_ilex_border_cannot_be_replaced_by_raw_gold_id(self):
        self.check_mutation('data/johto_south_runtime.asm',
            'JohtoSouthIlexForestRuntimeObjects::\n    db $00',
            'JohtoSouthIlexForestRuntimeObjects::\n    db $05','IlexForest')
    def test_map_background_fill_source_is_required(self):
        path='home/overworld.asm';src=(ROOT/path).read_text()
        self.assertIn('ld a,[wMapBackgroundTile]',src)
        result=audit(ROOT,GOLD,{path:src.replace('ld a,[wMapBackgroundTile]','xor a ; broken fill',1)})
        self.assertIn('out-of-map border fill or post-load renderer changed',result['errors'])
    def test_none_of_existing_surf_contracts_or_existing_center_tables_changed(self):
        self.assertEqual('PASS_STATIC_ONLY',self.clean['status'])
        for name in ['Route29','Route30','Route31','Route32','VioletCity','Route34','Route35','Route42','Route43','Route44','BlackthornCity']:
            row=next(x for x in self.clean['rows'] if x['map']==name)
            self.assertIn(row['verdict'],('PASS','REMAP_IDENTICAL'),name)

if __name__=='__main__':unittest.main()
