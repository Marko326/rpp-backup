"""Wrong bounds, ID dispatch and role-table mutations must fail the 374T gate."""
from pathlib import Path
from tools.rpp_version import replace_active_db
import pytest
from tools.johto_cave_edge_profiles_374t_audit import audit, CAVES, RUNTIME, VERSION

ROOT=Path(__file__).resolve().parents[2]


def test_all_legacy_and_whirl_cave_profiles_are_registered():
    # Preserve every original cave and all eight Whirl Islands profiles.
    required = {
        "JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID",
        "JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID",
        "JOHTO_ICE_PATH_1F_LOCAL_ID",
        "JOHTO_ICE_PATH_B1F_LOCAL_ID",
        "JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID",
        "JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID",
        "JOHTO_ICE_PATH_B3F_LOCAL_ID",
        "JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID",
        "JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID",
        "JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID",
        "JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_SE_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_SW_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_NE_LOCAL_ID",
        "JOHTO_WHIRL_ISLAND_NW_LOCAL_ID",
    }
    assert required <= CAVES.keys()
    assert audit(ROOT)==[]


@pytest.mark.parametrize('original,wrong', [
    ('ld b, 5 * 2 - 1', 'ld b, 10 * 2 - 1'),
    ('ld b, 10 * 2 - 1', 'ld b, 20 * 2 - 1'),
    ('cp 9 * 2 - 1', 'cp 18 * 2 - 1'),
    ('cp 27 * 2 - 1', 'cp 18 * 2 - 1'),
    ('cp JOHTO_ICE_PATH_B1F_LOCAL_ID\n    jr z, .twentyCellIce374T',
     'cp JOHTO_ICE_PATH_1F_LOCAL_ID\n    jr z, .twentyCellIce374T'),
    ('cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\n    jr nz, .otherIceWidth374T',
     'cp JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID\n    jr nz, .otherIceWidth374T'),
    ('cp JOHTO_ICE_PATH_B3F_LOCAL_ID\n    jr z, .shortIceSouth374T',
     'cp JOHTO_ICE_PATH_1F_LOCAL_ID\n    jr z, .shortIceSouth374T'),
    ('jr nz, .darkCaveNormalSouthEdge374S', 'jr z, .darkCaveNormalSouthEdge374S'),
    ('jp nc, .closed\n    ret\n.shortIceSouth374T',
     'jp c, .closed\n    ret\n.shortIceSouth374T'),
])
def test_wrong_directional_edge_or_id_is_rejected(original,wrong):
    raw=(ROOT/RUNTIME).read_text()
    assert original in raw
    assert audit(ROOT,{RUNTIME:raw.replace(original,wrong,1)})


def test_mislabelled_version_cannot_claim_t_profile():
    raw=(ROOT/VERSION).read_text()
    assert audit(ROOT,{VERSION:replace_active_db(raw, 'db "REF-374S@"')})


@pytest.mark.parametrize('mid',list(CAVES))
def test_wrong_role_grid_length_caught(mid):
    filename=CAVES[mid][0]
    raw=(ROOT/filename).read_bytes()
    assert audit(ROOT,{filename:raw[:-1]})


def test_invalid_role_code_caught():
    filename=CAVES['JOHTO_ICE_PATH_B1F_LOCAL_ID'][0]
    raw=bytearray((ROOT/filename).read_bytes())
    raw[0]=0xff
    assert audit(ROOT,{filename:bytes(raw)})


@pytest.mark.parametrize('path,marker', [
    ('data/johto_pilot_source_resources.asm', 'db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_NW_LOCAL_ID,'),
    ('data/johto_pilot_runtime_assets.asm', 'db JOHTO_WHIRL_ISLAND_NW_LOCAL_ID,'),
    (RUNTIME, 'cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID\n    jp z, .darkCaveClosedEdge'),
])
def test_missing_live_cave_registration_or_dispatch(path, marker):
    assert audit(ROOT) == []
    text = (ROOT/path).read_text()
    assert text.count(marker) == 1
    broken = text.replace(marker, '; removed ' + marker.replace('\n', '\n; '), 1)
    assert any('registration' in issue or 'dispatch' in issue for issue in audit(ROOT, {path: broken}))
