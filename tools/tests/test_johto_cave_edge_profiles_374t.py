"""Wrong bounds, ID dispatch and role-table mutations must fail the 374T gate."""
from pathlib import Path
import pytest
from tools.johto_cave_edge_profiles_374t_audit import audit, CAVES, RUNTIME, VERSION

ROOT=Path(__file__).resolve().parents[2]


def test_all_eleven_cave_profiles_and_inside_floor_are_registered():
    assert len(CAVES)==11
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
    assert 'REF-375B@' in raw
    assert audit(ROOT,{VERSION:raw.replace('REF-375B@','REF-374S@')})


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
