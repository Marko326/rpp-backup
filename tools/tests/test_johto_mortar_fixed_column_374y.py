"""REF-374Z: shift one tile right, align only Mt. Mortar 1F Inside/Outside, never B1F/2F."""
from pathlib import Path
import sys
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from johto_mortar_fixed_column_374y_audit import (
    audit, SIGN, VERSION, ONE_F_NAMES, OTHER_F_NAMES, PREFIX, FIXED_X,
    centered_x,
)


def test_one_f_names_share_m_and_region_start_columns():
    assert audit(ROOT) == []
    assert [centered_x(n) for n in ONE_F_NAMES] == [1, 2]
    assert [FIXED_X] * 2 == [2, 2]
    assert [FIXED_X + len(PREFIX)] * 2 == [12, 12]
    assert max(FIXED_X + len(n) for n in ONE_F_NAMES) <= 19


def test_b1f_and_2f_keep_original_individual_centering():
    assert [centered_x(n) for n in OTHER_F_NAMES] == [3, 4]
    assert [centered_x(n) + len(PREFIX) for n in OTHER_F_NAMES] == [13, 14]


@pytest.mark.parametrize('path,old,new', [
    (SIGN, '\tld a, [wMapNameSignFloor]\n\tcp MAP_NAME_SIGN_MORTAR_OUTSIDE',
           '\tld a, [wMapNameSignFloor]\n\tcp MAP_NAME_SIGN_BASEMENT | 1'),
    (SIGN, '\tcp MAP_NAME_SIGN_MORTAR_INSIDE\n\tjr nz, .centerName',
           '\tcp MAP_NAME_SIGN_MORTAR_INSIDE\n\tjr z, .centerName'),
    (SIGN, '\tcp MAP_NAME_SIGN_MORTAR_OUTSIDE\n\tjr z, .mortar1FColumn',
           '\tcp MAP_NAME_SIGN_MORTAR_OUTSIDE\n\tjr nz, .mortar1FColumn'),
    (SIGN, '\tld c, 2\n\tjr .positionName',
           '\tld c, 1\n\tjr .positionName'),
    (SIGN, '\tld c, 2\n\tjr .positionName',
           '\tld c, 3\n\tjr .positionName'),
    (SIGN, '\tjr .positionName\n.centerName',
           '\tjr .centerName\n.centerName'),
    (SIGN, '\tld a, [wCurRegion]\n\tcp MAP_REGION_JOHTO\n\tjr nz, .centerName',
           '\tld a, [wCurRegion]\n\tcp MAP_REGION_KANTO\n\tjr nz, .centerName'),
    (SIGN, '\tld a, [wCurMap]\n\tcp JOHTO_RUNTIME_MAP_HANDLE\n\tjr nz, .centerName',
           '\tld a, [wCurMap]\n\tcp $fe\n\tjr nz, .centerName'),
    (SIGN, '.centerName\n\tld a, SCREEN_WIDTH\n\tsub c\n\tsrl a',
           '.centerName\n\tld a, SCREEN_WIDTH\n\tsub c\n\tnop'),
    (SIGN, '.johtoMtMortarB1F374O\n    ld hl, .JohtoMtMortarName',
           '.johtoMtMortarB1F374O\n    ld hl, .JohtoRoute42Name'),
    (SIGN, '.johtoMtMortar2F374O\n    ld hl, .JohtoMtMortarName',
           '.johtoMtMortar2F374O\n    ld hl, .JohtoRoute42Name'),
    (SIGN, '.MortarOutsideName\n\tdb "Mt.Mortar Outside@"',
           '.MortarOutsideName\n\tdb "Mt.Mortar Huge Outside@"'),
    (SIGN, '.MortarInsideName\n\tdb "Mt.Mortar Inside@"',
           '.MortarInsideName\n\tdb "Mt.Mortar Inner@"'),
    (SIGN, '\tld hl, wTileMapBackup2 + 2 * SCREEN_WIDTH\n\tadd hl, bc',
           '\tld hl, wTileMapBackup2 + SCREEN_WIDTH\n\tadd hl, bc'),
    (SIGN, '\tcall PlaceString', '\tnop ;call PlaceString'),
    (VERSION, 'db "REF-376@"', 'db "REF-BAD@"'),
])
def test_bad_branches_and_scope_are_rejected(path, old, new):
    source = (ROOT / path).read_text()
    # The release and its next development candidate share this geometry contract.
    if path == VERSION and ('db "REF-376@"' in source or 'db "REF-376P@"' in source or 'db "REF-376O@"' in source or 'db "REF-376K@"' in source):
        old = 'db "REF-376@"' if 'db "REF-376@"' in source else 'db "REF-376P@"' if 'db "REF-376P@"' in source else 'db "REF-376O@"' if 'db "REF-376O@"' in source else 'db "REF-376K@"'
    assert old in source
    assert audit(ROOT, {path: source.replace(old, new, 1)}), (path, old)
