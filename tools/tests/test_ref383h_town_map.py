"""REF-383H/L: eastern Town Map anchors and two-line legend; source only."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]


def rows(source, start, end):
    body = source.split(start, 1)[1].split(end, 1)[0]
    return [(int(y), int(x), label) for y, x, label in re.findall(
        r"^\s*db\s+(\d+),\s*(\d+)[^\n]*\n\s*dw\s+(\w+)", body, re.M)]


def test_eastern_anchors_and_stable_indices():
    browse = (ROOT / "engine/johto_pilot_town_map_browse.asm").read_text()
    landmarks = rows(browse, "JohtoBrowseEntries:", "JohtoBrowseEntriesEnd:")
    assert len(landmarks) == 51
    assert landmarks[44:] == [
        (36, 156, "JohtoBrowseSilverCaveName"),
        (60, 156, "JohtoBrowseIndigoPlateauName"),
        (72, 156, "JohtoBrowseRoute23Name"),
        (84, 156, "JohtoBrowseVictoryRoadName"),
        (100, 156, "JohtoBrowseRoute26Name"),
        (108, 152, "JohtoBrowseTohjoFallsName"),
        (116, 156, "JohtoBrowseRoute27Name"),
    ]
    points = [(y, x) for y, x, _ in landmarks]
    assert len(set(points)) == len(points)
    # The 16px OAM sprite is shifted -9,-8 and screen OAM origin is 16,8.
    for y, x, _ in landmarks[44:]:
        assert 0 <= y - 25 <= 144 - 16
        assert 0 <= x - 16 <= 160 - 16
    assert landmarks[45][0] == landmarks[39][0] # Blackthorn
    assert [landmarks[i][0] for i in range(45,51)] == [60,72,84,100,108,116]
    town_y, town_x, _ = landmarks[0]
    route_y, route_x, _ = landmarks[50]
    falls_y, falls_x, _ = landmarks[49]
    assert route_y == town_y and route_x > town_x
    assert falls_x == (town_x + route_x) // 2 and falls_y == town_y - 8


def test_active_marker_and_browse_only_alliance():
    fly = (ROOT / "engine/fly_town_map_helpers.asm").read_text()
    entries = rows(fly, "JohtoPilotTownMapEntries::", "JohtoPilotTownMapEntriesEnd::")
    assert len(entries) == 224
    assert entries[85:94] == [(116, 156, "JohtoPilotRoute27Name")] * 2 + [
        (108, 152, "JohtoPilotTohjoFallsName")] + [(100, 156, "JohtoPilotRoute26Name")] * 4 + [
        (84, 156, "JohtoPilotVictoryRoadName"), (72, 156, "JohtoPilotRoute23Name")]
    runtime = (ROOT / "engine/johto_pilot_runtime.asm").read_text()
    profiles = runtime.split("JohtoPilotMapProfiles::", 1)[1].split("JohtoPilotMapProfilesEnd::", 1)[0]
    ids = [int(v) for v in re.findall(r"johto_map_profile\s+[01],\s*(\d+),", profiles)]
    assert len(ids) == 224 and ids[85:94] == [50, 50, 49, 48, 48, 48, 48, 47, 46]
    assert 44 not in ids[:101] and ids[94:101] == [45]*7 and entries[94:101] == [(60, 156, "JohtoPilotIndigoPlateauName")]*7
    assert ids[101:109] == [44]*8 and entries[101:109] == [(36, 156, "JohtoPilotSilverCave385BName")]*8
    assert ids[109:112] == [6]*3 and entries[109:112] == [(74, 93, "JohtoPilotSproutTower387AName")]*3
    assert ids[112:114] == [21]*2 and ids[114:124] == [22]*10
    assert ids[200:224] == [21]*4 + [26]*6 + [25]*2 + [31]*4 + [34] + [36]*2 + [39]*4 + [18]
    assert entries[200:224] == (
        [(60, 76, "JohtoPilotEcruteakName")]*4
        + [(76, 44, "JohtoPilotOlivineName")]*6
        + [(64, 44, "JohtoPilotRoute39Name")]*2
        + [(116, 28, "JohtoPilotCianwoodName")]*4
        + [(60, 116, "JohtoPilotMahoganyName")]
        + [(44, 116, "JohtoPilotLakeOfRageName")]*2
        + [(60, 140, "JohtoPilotBlackthornName")]*4
        + [(76, 60, "JohtoPilotNationalParkName")]
    )
    constants = (ROOT / "constants/region_map_constants.asm").read_text()
    assert re.search(r"DEF JOHTO_TOWNMAP_LANDMARK_COUNT EQU 51\b", constants)
    assert re.search(r"DEF NUM_JOHTO_ACTIVE_MAPS EQU 224\b", constants)


def test_browse_legend_fits_and_save_name_stays_flat():
    browse = (ROOT / "engine/johto_pilot_town_map_browse.asm").read_text()
    fly = (ROOT / "engine/fly_town_map_helpers.asm").read_text()
    names = dict(re.findall(r'(?m)^(\w+):\s*db "([^"]*)"', browse))
    assert names["JohtoBrowseVictoryRoadName"] == "Victory_Road@"
    assert names["JohtoBrowseIndigoPlateauName"] == "Indigo_Plateau@"
    assert 'JohtoPilotVictoryRoadName:: db "Victory_Road@"' in fly
    for _, _, label in rows(browse, "JohtoBrowseEntries:", "JohtoBrowseEntriesEnd:"):
        value = names[label]
        assert value.endswith("@") and value.count("@") == 1
        lines = value[:-1].split("_")
        assert len(lines) <= 2 and all(0 < len(line) <= 11 for line in lines)
    assert 'cp "_"' in browse and 'ld [hl], " "' in browse


def test_audit_rejects_original_overflow_and_overlap():
    from tools.johto_pilot_migration_audit import town_map_legend_issues
    browse = (ROOT / "engine/johto_pilot_town_map_browse.asm").read_text()
    names = dict(re.findall(r'(?m)^(\w+):\s*db "([^"]*)"', browse))
    landmarks = rows(browse, "JohtoBrowseEntries:", "JohtoBrowseEntriesEnd:")
    assert town_map_legend_issues(landmarks, names) == ([], [])
    names["JohtoBrowseVictoryRoadName"] = "Victory Road@"
    landmarks[44] = (84, 156, "JohtoBrowseSilverCaveName")
    assert town_map_legend_issues(landmarks, names) == (
        ["JohtoBrowseVictoryRoadName"], [(84, 156)])
    names["JohtoBrowseVictoryRoadName"] = "Victory_Road_Extra@"
    assert town_map_legend_issues(landmarks, names)[0] == ["JohtoBrowseVictoryRoadName"]


def test_ref383m_eastern_browse_cycle_both_directions():
    source = (ROOT / 'engine/town_map.asm').read_text()
    # Normal Town Map uses increment/decrement with modulo 51, not coordinates.
    assert re.search(r'\.pressedUp\s+ld a, \[wWhichTownMapLocation\]\s+inc a', source)
    assert re.search(r'\.johtoUp\s+ld a, c\s+cp JOHTO_TOWNMAP_LANDMARK_COUNT\s+jr c, \.storeUp\s+xor a', source)
    assert re.search(r'\.pressedDown\s+ld a, \[wWhichTownMapLocation\]\s+and a\s+jr z, \.downUnderflow\s+dec a', source)
    assert 'ld a, JOHTO_TOWNMAP_LANDMARK_COUNT - 1' in source
    browse = (ROOT / 'engine/johto_pilot_town_map_browse.asm').read_text()
    names = [label for _, _, label in rows(browse, 'JohtoBrowseEntries:', 'JohtoBrowseEntriesEnd:')]
    expected = ['JohtoNewBarkName'] + ['JohtoBrowse' + label + 'Name' for label in (
        'Route27', 'TohjoFalls', 'Route26', 'VictoryRoad', 'Route23', 'IndigoPlateau', 'SilverCave')]
    assert [names[(-i) % len(names)] for i in range(8)] == expected
    assert [names[(44+i) % len(names)] for i in range(8)] == expected[::-1]
    # Original westward route from New Bark remains unchanged.
    assert names[1] == 'JohtoRoute29TownMapName'
    # Both initialization paths must resolve the same map (including houses).
    fly = (ROOT / 'engine/fly_town_map_helpers.asm').read_text()
    section = fly.split('JohtoPilotTownMapBrowseIndexBySlot:', 1)[1].split('JohtoPilotTownMapBrowseIndexBySlotEnd:', 1)[0]
    indexes = [int(i) for line in section.splitlines() if line.strip().startswith('db ')
               for i in re.findall(r'\d+', line.split(';', 1)[0])]
    runtime = (ROOT / 'engine/johto_pilot_runtime.asm').read_text()
    profiles = runtime.split('JohtoPilotMapProfiles::', 1)[1].split('JohtoPilotMapProfilesEnd::', 1)[0]
    assert indexes == [int(v) for v in re.findall(r'johto_map_profile\s+[01],\s*(\d+),', profiles)]
    assert [names[i] for i in indexes[85:94]] == [expected[1]]*2 + [expected[2]] + [expected[3]]*4 + [expected[4], expected[5]]


def test_current_town_map_audit_real_source_and_faults(tmp_path):
    from tools.johto_pilot_migration_audit import audit_town_map_tables
    paths = ("constants/region_map_constants.asm", "constants/johto_fixed_map_ids.asm",
             "engine/fly_town_map_helpers.asm", "engine/johto_pilot_town_map_browse.asm",
             "engine/johto_pilot_runtime.asm", "text/map_names.asm")
    for rel in paths:
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes((ROOT / rel).read_bytes())
    def audit():
        errors, checks = [], []
        audit_town_map_tables(tmp_path, errors, checks)
        return {c["check"] for c in checks if c["status"] == "FAIL"}
    assert audit() == set()
    mutations = [
        (paths[3], 'Victory_Road@', 'Victory Road@', 'johto_town_map_legend_dimensions'),
        (paths[3], '36, 156', '84, 156', 'johto_town_map_unique_anchors'),
        (paths[2], 'dw JohtoPilotDragonShrineName', 'dw JohtoPilotRoute27Name', 'active_slot_town_map_tables'),
        (paths[2], 'db 52, 140 ; slot84', 'db 53, 140 ; slot84', 'active_slot_town_map_tables'),
        (paths[2], 'db 46 ; slot93', 'db 47 ; slot93', 'active_slot_town_map_tables'),
    ]
    for rel, old, new, expected in mutations:
        p = tmp_path / rel
        original = p.read_text()
        assert old in original, old
        p.write_text(original.replace(old, new, 1))
        assert expected in audit()
        p.write_text(original)
    assert audit() == set()
