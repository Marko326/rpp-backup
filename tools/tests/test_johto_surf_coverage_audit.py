"""Discover active Gold water that a per-helper Surf preflight would miss."""
import os
import io
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import shutil
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from johto_surf_coverage_audit import read_active_maps, audit, main

GOLD = Path(os.environ['GOLD_SOURCE_ROOT']) if os.environ.get('GOLD_SOURCE_ROOT') else None


class CoverageTests(unittest.TestCase):
    def test_actual_live_descriptors_not_staged_assets(self):
        rows = read_active_maps(ROOT)
        self.assertEqual([(r['stable_id'], r['map']) for r in rows], [
            (0, 'NewBarkTown'), (1, 'Route29'), (2, 'CherrygroveCity'),
            (3, 'Route30'), (4, 'Route31'), (125, 'GuideGentsHouse'),
            (5, 'VioletCity'), (6, 'Route31VioletGate'), (7, 'Route32'), (102, 'Route32RuinsOfAlphGate'),
            (20, 'RuinsOfAlphOutside'), (19, 'Route36RuinsOfAlphGate'), (16, 'Route36'), (8, 'UnionCave1F'), (9, 'Route33'), (10, 'AzaleaTown'), (11, 'IlexForestAzaleaGate'),
            (12, 'IlexForest'), (13, 'Route34IlexForestGate'),
            (14, 'Route34'), (15, 'GoldenrodCity'), (18, 'Route35GoldenrodGate'), (17, 'Route35'), (103, 'NationalPark'), (104, 'Route35NationalParkGate'), (105, 'Route36NationalParkGate'), (21, 'Route37'), (22, 'EcruteakCity'),
            (23, 'Route38EcruteakGate'), (24, 'Route38'), (25, 'Route39'), (26, 'OlivineCity'), (27, 'Route40'), (28, 'Route41'), (29, 'CianwoodCity'), (62, 'Route42EcruteakGate'), (63, 'Route42'), (64, 'MahoganyTown'), (65, 'Route43MahoganyGate'), (67, 'Route43'), (66, 'Route43Gate'), (68, 'LakeOfRage'), (69, 'Route44'), (71, 'BlackthornCity'), (72, 'Route45'), (73, 'Route46'), (74, 'Route29Route46Gate'), (123, 'CherrygrovePokecenter1F'),
            (106, 'Route32Pokecenter1F'), (135, 'AzaleaPokecenter1F'),
            (133, 'VioletPokecenter1F'), (146, 'GoldenrodPokecenter1F'),
            (160, 'EcruteakPokecenter1F'), (30, 'OlivinePokecenter1F'),
            (42, 'CianwoodPokecenter1F'), (77, 'MahoganyPokecenter1F'),
            (85, 'BlackthornPokecenter1F'), (114, 'UnionCaveB1F'),
            (115, 'UnionCaveB2F'), (184, 'SlowpokeWellB1F'), (185, 'SlowpokeWellB2F'),
            (177, 'BurnedTower1F'), (178, 'BurnedTowerB1F'),             (190, 'DarkCaveVioletEntrance'),
            (99, 'DarkCaveBlackthornEntrance'),
            (70, 'IcePath1F'), (95, 'IcePathB1F'),
            (96, 'IcePathB2FMahoganySide'), (98, 'IcePathB3F'),
            (97, 'IcePathB2FBlackthornSide'),
            (91, 'MountMortar1FOutside'), (92, 'MountMortar1FInside'),
            (93, 'MountMortar2FInside'), (94, 'MountMortarB1F')])
        self.assertIn('UnionCave1F', [r['map'] for r in rows])

    def test_mutated_active_count_is_rejected(self):
        with TemporaryDirectory() as temp:
            dst = Path(temp)
            files = ('data/johto_pilot_source_resources.asm',
                     'data/johto_pilot_runtime_assets.asm',
                     'constants/region_map_constants.asm',
                     'constants/johto_fixed_map_ids.asm')
            for f in files:
                (dst / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / f, dst / f)
            p = dst / 'constants/region_map_constants.asm'
            src = p.read_text()
            self.assertIn('NUM_JOHTO_ACTIVE_MAPS EQU 74', src)
            p.write_text(src.replace('NUM_JOHTO_ACTIVE_MAPS EQU 74',
                                     'NUM_JOHTO_ACTIVE_MAPS EQU 10'))
            with self.assertRaisesRegex(ValueError, 'count'):
                read_active_maps(dst)

    @unittest.skipIf(GOLD is None, 'Gold reference not supplied')
    def test_full_inventory_distinguishes_registered_deferred_and_missing_water(self):
        result = audit(ROOT, GOLD, set())
        self.assertEqual([c['cells'] for c in next(r for r in result['rows'] if r['map']=='CherrygroveCity')['connected_water_areas']], [106, 15, 10, 8, 2, 1])
        self.assertEqual({r['map']: (r['gold_water_cells'], r['status'])
                          for r in result['rows']}, {
            'NewBarkTown': (8, 'REGISTERED'),
            'Route29': (0, 'NO_WATER'),
            'CherrygroveCity': (142, 'REGISTERED'),
            'Route30': (32, 'REGISTERED'),
            'Route31': (44, 'REGISTERED'),
            'GuideGentsHouse': (0, 'NO_WATER'),
            'VioletCity': (140, 'REGISTERED'),
            'Route31VioletGate': (0, 'NO_WATER'),
            'Route32': (278, 'REGISTERED'),
            'Route32RuinsOfAlphGate': (0, 'NO_WATER'),
            'RuinsOfAlphOutside': (48, 'REGISTERED'),
            'Route36RuinsOfAlphGate': (0, 'NO_WATER'),
            'Route36': (0, 'NO_WATER'),
            'UnionCave1F': (64, 'REGISTERED'),
            'Route33': (0, 'NO_WATER'),
            'AzaleaTown': (0, 'NO_WATER'),
            'IlexForestAzaleaGate': (0, 'NO_WATER'),
            'IlexForest': (32, 'REGISTERED'),
            'Route34IlexForestGate': (0, 'NO_WATER'),
            'Route34': (226, 'REGISTERED'),
            'GoldenrodCity': (84, 'REGISTERED'),
            'Route35GoldenrodGate': (0, 'NO_WATER'),
            'Route35': (32, 'REGISTERED'),
            'NationalPark': (0, 'NO_WATER'),
            'Route35NationalParkGate': (0, 'NO_WATER'),
            'Route36NationalParkGate': (0, 'NO_WATER'),
            'Route37': (0, 'NO_WATER'),
            'EcruteakCity': (20, 'REGISTERED'),
            'Route38EcruteakGate': (0, 'NO_WATER'),
            'Route38': (0, 'NO_WATER'),
            'Route39': (0, 'NO_WATER'),
            'OlivineCity': (406, 'REGISTERED'),
            'Route40': (466, 'REGISTERED'),
            'Route41': (1699, 'REGISTERED'),
            'CianwoodCity': (519, 'REGISTERED'),
            'Route42EcruteakGate': (0, 'NO_WATER'),
            'Route42': (120, 'REGISTERED'),
            'MahoganyTown': (0, 'NO_WATER'),
            'Route43MahoganyGate': (0, 'NO_WATER'),
            'Route43': (72, 'REGISTERED'),
            'Route43Gate': (0, 'NO_WATER'),
            'LakeOfRage': (300, 'REGISTERED'),
            'Route44': (120, 'REGISTERED'),
            'BlackthornCity': (80, 'REGISTERED'),
            'Route45': (16, 'REGISTERED'),
            'Route46': (0, 'NO_WATER'),
            'Route29Route46Gate': (0, 'NO_WATER'),
            'CherrygrovePokecenter1F': (0, 'NO_WATER'),
            'Route32Pokecenter1F': (0, 'NO_WATER'),
            'AzaleaPokecenter1F': (0, 'NO_WATER'),
            'VioletPokecenter1F': (0, 'NO_WATER'),
            'GoldenrodPokecenter1F': (0, 'NO_WATER'),
            'EcruteakPokecenter1F': (0, 'NO_WATER'),
            'OlivinePokecenter1F': (0, 'NO_WATER'),
            'CianwoodPokecenter1F': (0, 'NO_WATER'),
            'MahoganyPokecenter1F': (0, 'NO_WATER'),
            'BlackthornPokecenter1F': (0, 'NO_WATER'),
            'UnionCaveB1F': (60, 'REGISTERED'),
            'UnionCaveB2F': (168, 'REGISTERED'),
            'SlowpokeWellB1F': (32, 'REGISTERED'),
            'SlowpokeWellB2F': (100, 'REGISTERED'),
            # Gold TOWER PIT bytes are not Surf water.  The old frozen
            # inventory incorrectly classified Burned Tower pits as WATER.
            'BurnedTower1F': (0, 'NO_WATER'),
            'BurnedTowerB1F': (0, 'NO_WATER'),
            'DarkCaveVioletEntrance': (64, 'REGISTERED'),
            'DarkCaveBlackthornEntrance': (120, 'REGISTERED'),
            'IcePath1F': (0, 'NO_WATER'),
            'IcePathB1F': (0, 'NO_WATER'),
            'IcePathB2FMahoganySide': (0, 'NO_WATER'),
            'IcePathB3F': (0, 'NO_WATER'),
            'IcePathB2FBlackthornSide': (0, 'NO_WATER'),
            'MountMortar1FOutside': (268, 'REGISTERED'),
            'MountMortar1FInside': (0, 'NO_WATER'),
            'MountMortar2FInside': (172, 'REGISTERED'),
            'MountMortarB1F': (412, 'REGISTERED'),
        })

    @unittest.skipIf(GOLD is None, 'Gold reference not supplied')
    def test_require_implemented_cherrygrove_passes(self):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()) as err:
            result = main(['--root', str(ROOT), '--gold', str(GOLD),
                           '--require-map', 'CherrygroveCity'])
        self.assertEqual(0, result)
        self.assertEqual('', err.getvalue())

    @unittest.skipIf(GOLD is None, 'Gold reference not supplied')
    def test_invalid_skipped_map_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'skip map not active'):
            audit(ROOT, GOLD, {'NotAnActiveMap'})

    @unittest.skipIf(GOLD is None, 'Gold reference not supplied')
    def test_source_block_corruption_fails(self):
        # Overlay the complete current project read-only, then replace only
        # the one Gold source block being corrupted. The old 64-map fixture
        # accidentally left out subsequently activated Surf runtime assets.
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for path in ROOT.iterdir():
                if path.name != 'maps':
                    (root / path.name).symlink_to(path, target_is_directory=path.is_dir())
                    continue
                dst_maps = root / 'maps'
                dst_maps.mkdir()
                for subdir in path.iterdir():
                    if subdir.name != 'johto_pilot':
                        (dst_maps / subdir.name).symlink_to(subdir, target_is_directory=subdir.is_dir())
                        continue
                    dst_pilot = dst_maps / 'johto_pilot'
                    dst_pilot.mkdir()
                    for asset in subdir.iterdir():
                        dst = dst_pilot / asset.name
                        if asset.name == 'CherrygroveCity.gold.blk':
                            shutil.copyfile(asset, dst)
                        else:
                            dst.symlink_to(asset, target_is_directory=asset.is_dir())
            p = root / 'maps/johto_pilot/CherrygroveCity.gold.blk'
            assert p.exists() and not p.is_symlink()
            a = bytearray(p.read_bytes()); a[0] ^= 1
            p.write_bytes(a)
            with self.assertRaisesRegex(ValueError, 'differs from original Gold'):
                audit(root, GOLD, set())

    def test_mount_mortar_source_label_is_resolved_in_data_folder(self):
        rows = read_active_maps(ROOT)
        entry = next(r for r in rows if r['map'] == 'MountMortar1FInside')
        self.assertEqual(entry['source_asset'],
                         'data/johto_mount_mortar_stage/MountMortar1FInside.gold.blk')
        self.assertEqual(entry['slot'], 71)

    def test_invalid_non_asset_path_is_rejected(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            for f in ('data/johto_pilot_source_resources.asm',
                      'data/johto_pilot_runtime_assets.asm',
                      'constants/region_map_constants.asm',
                      'constants/johto_fixed_map_ids.asm'):
                dst=root/f
                dst.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(ROOT/f,dst)
            p=root/'data/johto_pilot_source_resources.asm'
            src=p.read_text()
            before='INCBIN "data/johto_mount_mortar_stage/MountMortar1FInside.gold.blk"'
            self.assertIn(before,src)
            p.write_text(src.replace(before,'INCBIN "misc/unchecked/Inner.blk"'))
            with self.assertRaisesRegex(ValueError,'unresolved stable ID or source'):
                read_active_maps(root)


if __name__ == '__main__':
    unittest.main()
