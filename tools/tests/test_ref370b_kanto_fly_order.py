"""REF-370B: preserve ROM-1.46 Kanto special-Fly order and RPP-only Moon Square.

The additional anchor-index table is intentionally independent of Fly browsing
order: moving Route 11 Diglett after Power Plant must not break city -> special.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
HELPERS = ROOT / 'engine' / 'fly_town_map_helpers.asm'
TOWN_ORDER = ROOT / 'data' / 'town_map_order.asm'

EXPECTED_ORDER = (
    'VIRIDIAN_FOREST', 'DIGLETTS_CAVE_EXIT', 'MT_MOON_3',
    'MT_MOON_SQUARE', 'UNKNOWN_DUNGEON_1', 'BILLS_HOUSE',
    'ROCK_TUNNEL_1', 'POWER_PLANT', 'DIGLETTS_CAVE_ENTRANCE',
    'CELADON_MART_ROOF', 'SAFARI_ZONE_ENTRANCE',
    'SEAFOAM_ISLANDS_1', 'UNUSED_MAP_F1', 'VICTORY_ROAD_1',
)

# Locked/unlocked state is owned by the old saved bit assignments, not browse order.
EXPECTED_FLAGS = {
    'VIRIDIAN_FOREST': (0, 0b00000100),
    'DIGLETTS_CAVE_EXIT': (0, 0b00001000),
    'MT_MOON_3': (1, 0b00000001),
    'MT_MOON_SQUARE': (1, 0b00000010),
    'UNKNOWN_DUNGEON_1': (1, 0b00100000),
    'BILLS_HOUSE': (1, 0b01000000),
    'ROCK_TUNNEL_1': (1, 0b00000100),
    'POWER_PLANT': (1, 0b00001000),
    'DIGLETTS_CAVE_ENTRANCE': (0, 0b00010000),
    'CELADON_MART_ROOF': (0, 0b00100000),
    'SAFARI_ZONE_ENTRANCE': (1, 0b10000000),
    'SEAFOAM_ISLANDS_1': (1, 0b00010000),
    'UNUSED_MAP_F1': (0, 0b00000010),
    'VICTORY_ROAD_1': (0, 0b00000001),
}


def section(source: str, start: str, end: str) -> str:
    return source.split(start, 1)[1].split(end, 1)[0]


def parse_entries(source: str):
    rows = []
    for raw in section(source, '\nSpecialFlyLocationEntries:', '\nSpecialFlyLocationEntriesEnd:').splitlines():
        line = raw.split(';', 1)[0].strip()
        if not line.startswith('db '):
            continue
        fields = [s.strip() for s in line[3:].split(',')]
        rows.append((fields[0], fields[1], int(fields[2]), int(fields[3].replace('%', ''), 2)))
    return rows


def parse_anchors(source: str):
    raw = section(source, '\nSpecialFlyAnchorIndices:', '\nSpecialFlyAnchorIndicesEnd:')
    return [int(x) for x in re.findall(r'\b\d+\b', raw.split('db ', 1)[1].splitlines()[0])]


def order_entries(source: str):
    raw = section(source, 'TownMapOrderEntries: MACRO', '\nENDM')
    return [m.group(1) for line in raw.splitlines()
            if (m := re.match(r'^\s*db\s+([A-Z][A-Z0-9_]+)', line))]


class KantoFly146Order(unittest.TestCase):
    def test_special_preferred_order(self):
        rows = parse_entries(HELPERS.read_text())
        self.assertEqual(tuple(row[0] for row in rows), EXPECTED_ORDER)
        self.assertEqual(len(rows), 14)

    def test_saved_unlock_bits_unchanged(self):
        rows = parse_entries(HELPERS.read_text())
        self.assertEqual({s: (byte, mask) for s, _, byte, mask in rows}, EXPECTED_FLAGS)

    def test_geographic_indices_follow_selector_anchors(self):
        rows = parse_entries(HELPERS.read_text())
        geo = order_entries(TOWN_ORDER.read_text())
        indices = parse_anchors(HELPERS.read_text())
        self.assertEqual(len(indices), len(rows))
        self.assertEqual([geo[i] for i in indices], [row[1] for row in rows])
        # ROM-1.46 intentionally lists Power Plant before Route 11 Diglett,
        # although its geographic anchor is later on the map.
        power = EXPECTED_ORDER.index('POWER_PLANT')
        self.assertLess(power, EXPECTED_ORDER.index('DIGLETTS_CAVE_ENTRANCE'))
        self.assertGreater(indices[power], indices[power + 1])

    def test_city_entry_scans_all_candidates_and_preserves_direction(self):
        src = HELPERS.read_text()
        routine = section(src, '\nBuildSpecialFlyLocationsListFromCityAnchor::', '\nSpecialFlyLocationEntries:')
        for required in ('ld hl, SpecialFlyAnchorIndices', 'ld de, wBuffer + 1',
                         'cp $fe', 'sub b', 'sub [hl]', 'cp c',
                         'ld [wBuffer + 25], a', 'dec de', 'inc de',
                         'scf', 'and a'):
            self.assertIn(required, routine)
        self.assertNotIn('IMPORTANT: SpecialFlyLocationEntries is kept in TownMapOrder order', routine)

    def test_negative_misaligned_or_swapped_entries_are_detected(self):
        src = HELPERS.read_text()
        entries = parse_entries(src)
        wrong_order = entries.copy()
        wrong_order[7], wrong_order[8] = wrong_order[8], wrong_order[7]
        self.assertNotEqual(tuple(row[0] for row in wrong_order), EXPECTED_ORDER)
        indices = parse_anchors(src)
        bad_indices = indices.copy()
        bad_indices[7], bad_indices[8] = bad_indices[8], bad_indices[7]
        geo = order_entries(TOWN_ORDER.read_text())
        self.assertNotEqual([geo[i] for i in bad_indices], [row[1] for row in entries])


if __name__ == '__main__':
    unittest.main()
