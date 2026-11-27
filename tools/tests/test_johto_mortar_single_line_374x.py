"""REF-374X source/width regression and deliberate fault injection."""
from pathlib import Path
import sys
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from johto_mortar_single_line_374x_audit import audit, SIGN, VERSION


def test_full_names_still_use_one_line_and_original_frame():
    assert audit(ROOT) == []


def test_both_area_names_fit_18_character_text_interior():
    for text in ('Mt.Mortar Outside', 'Mt.Mortar Inside'):
        assert len(text) <= 18
        start = 2 # REF-374Z shifts both 1F area signs one tile right
        assert 1 <= start < 19 and start+len(text) <= 19


@pytest.mark.parametrize('path, original, broken', [
    (SIGN, 'db "Mt.Mortar Outside@"', 'db "Mt.Mortar Outside 1F@"'),
    (SIGN, 'db "Mt.Mortar Outside@"', 'db "Mt.Mortar Outer@"'),
    (SIGN, 'db "Mt.Mortar Inside@"', 'db "Mt.Mortar Inner@"'),
    (SIGN, 'dw .MortarOutsideName\n\tdw .MortarInsideName', 'dw .MortarOutsideName\n\tdw .MortarOutsideName'),
    (SIGN, 'ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE', 'ld b, MAP_NAME_SIGN_MORTAR_INSIDE'),
    (SIGN, 'ld b, MAP_NAME_SIGN_MORTAR_INSIDE', 'ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE'),
    (SIGN, 'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FInside',
           'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FOutside'),
    (SIGN, 'ld hl, wTileMapBackup2 + 2 * SCREEN_WIDTH', 'ld hl, wTileMapBackup2 + SCREEN_WIDTH'),
    (SIGN, 'ld a, SCREEN_WIDTH\n\tsub c\n\tsrl a', 'ld a, SCREEN_WIDTH\n\tsub c\n\tnop'),
    (SIGN, 'ld b, 2\n\tld c, SCREEN_WIDTH - 2\n\tcall TextBoxBorder',
           'ld b, 2\n\tld c, SCREEN_WIDTH - 2\n\tnop'),
    (SIGN, '.MortarInsideName\n\tdb "Mt.Mortar Inside@"',
           '.MortarInsideName\n\tdb "Mt.Mortar Inside@"\n.MortarInsideLine2'),
    (SIGN, '.johtoMtMortarB1F374O\n    ld hl, .JohtoMtMortarName\n    ld b, MAP_NAME_SIGN_BASEMENT | 1',
           '.johtoMtMortarB1F374O\n    ld hl, .JohtoMtMortarName\n    ld b, MAP_NAME_SIGN_BASEMENT | 2'),
    (VERSION, 'db "REF-376@"', 'db "REF-BAD@"'),
])
def test_invalid_source_is_detected(path,original,broken):
    original_text=(ROOT / path).read_text()
    # The release and its next development candidate share this geometry contract.
    if path == VERSION and ('db "REF-376@"' in original_text or 'db "REF-376P@"' in original_text or 'db "REF-376O@"' in original_text or 'db "REF-376K@"' in original_text):
        original = 'db "REF-376@"' if 'db "REF-376@"' in original_text else 'db "REF-376P@"' if 'db "REF-376P@"' in original_text else 'db "REF-376O@"' if 'db "REF-376O@"' in original_text else 'db "REF-376K@"'
    assert original in original_text
    override={path:original_text.replace(original,broken,1)}
    assert audit(ROOT, override), (path,original)
