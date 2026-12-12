"""Static guard for Johto Save/Continue names crossing ROM banks.

The project forbids assistant ROM builds. These tests inspect the actual ASM
contract, not a simulated game runtime; phone/ROM validation remains separate.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class JohtoSaveLocationTests(unittest.TestCase):
    def test_both_continue_and_save_call_same_safe_helper(self):
        menu = read("engine/menu/main_menu.asm")
        self.assertEqual(menu.count("callba GetCurrentMapNameForSaveScreen"), 2)
        self.assertNotIn("callba GetMapNameForSaveScreen", menu)

    def test_helper_is_in_floating_johto_browse_bank(self):
        main = read("main.asm")
        self.assertRegex(main, r'SECTION "Johto Gold Town Map Browse", ROMX\s+INCLUDE "engine/johto_pilot_town_map_browse.asm"')
        browse = read("engine/johto_pilot_town_map_browse.asm")
        helper = browse.split("GetCurrentMapNameForSaveScreen::", 1)[1].split("; Gold original browse order", 1)[0]
        self.assertIn("cp JOHTO_RUNTIME_MAP_HANDLE", helper)
        self.assertIn("cp MAP_REGION_JOHTO", helper)
        self.assertIn("callab JohtoPilotGetTownMapLandmark", helper)
        self.assertIn("call LoadJohtoBrowseEntry", helper)
        self.assertIn("ld hl, wBuffer", helper)
        self.assertIn('ld [hl], " "', helper)
        self.assertIn("callab GetMapNameForSaveScreen", helper)
        # Do not feed a cross-bank HL into the old direct-name copy routine.
        self.assertNotIn("call LoadTownMapEntry", helper)

    def test_active_slot_names_fit_save_continue_line(self):
        runtime = read("engine/johto_pilot_runtime.asm")
        section = runtime.split("JohtoPilotMapProfiles::", 1)[1].split("JohtoPilotMapProfilesEnd::", 1)[0]
        landmark_ids = [int(i) for i in re.findall(r"johto_map_profile\s+[01],\s*(\d+),", section)]
        self.assertEqual(landmark_ids, [0, 1, 2, 3, 4, 2, 5, 4, 7, 7, 8, 19, 19, 9, 10, 11, 11, 13, 14, 14, 15, 17, 17, 18, 17, 19, 20, 21, 24, 24, 25, 26, 28, 30, 31, 32, 32, 34, 34, 35, 35, 36, 37, 39, 41, 43, 1, 2, 7, 11, 5, 15, 21, 26, 31, 34, 39, 9, 9, 12, 12, 21, 21, 4, 41, 38, 38, 38, 38, 38, 33, 33, 33, 33, 29, 29, 29, 29, 29, 29, 29, 29, 40, 40, 40, 50, 50, 49, 48, 48, 48, 48, 47, 46, 45] + [45] * 6 + [44] * 8 + [6] * 3 + [21]*2 + [22]*10 + [27]*6 + [8]*6 + [34]*4
            + [15]*16 + [26]*9 + [5, 11, 15, 21, 31, 26, 34, 39, 39]
            + [0]*5 + [2]*3 + [3]*2 + [5]*4 + [11]*3 + [15]*8 + [14]
            + [21]*4 + [26]*6 + [25]*2 + [31]*4 + [34, 36, 36] + [39]*4 + [18] + [15, 31] + [28]*6 + [8]*8 + [2]*4)  # shared Center family: bounded fallback; live source resolved separately
        browse = read("engine/johto_pilot_town_map_browse.asm")
        entries = browse.split("JohtoBrowseEntries:", 1)[1].split("JohtoBrowseEntriesEnd:", 1)[0]
        labels = re.findall(r"^\s*dw (\w+)\s*$", entries, flags=re.M)
        self.assertEqual(len(labels), 51)
        for i in set(landmark_ids):
            name = labels[i]
            match = re.search(r"^" + re.escape(name) + r':\s*db "([^"]+)@"', browse, flags=re.M)
            self.assertIsNotNone(match, name)
            text = match.group(1).replace("_", " ")
            self.assertLessEqual(len(text), 16, (i, text))

    def test_original_kanto_lookup_and_test_version_remain(self):
        town = read("engine/town_map.asm")
        self.assertIn("GetMapNameForSaveScreen:", town)
        self.assertIn("call LoadTownMapEntry", town.split("GetMapNameForSaveScreen:", 1)[1])
        version = read("data/game_version.asm")
        # All build flavors use one compact ROM label; canonical release ID stays in project docs.
        match = re.search(r'db "REF-(\d+)[A-Z]?@"', version)
        self.assertIsNotNone(match)
        self.assertGreaterEqual(int(match.group(1)), 240)
        self.assertNotIn("TEST-", version)


if __name__ == "__main__":
    unittest.main()
