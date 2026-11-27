"""374U: source-executed Gold Mount Mortar ladder movement and faults."""
from pathlib import Path
import pytest

from tools.johto_mortar_all_ladders_374u_audit import (
    audit, verify, CORE, OUT, DEEP, SOURCE,
)

ROOT = Path(__file__).resolve().parents[2]


def test_all_ten_gold_ladders_four_directions_and_adjacent_walls():
    assert verify(ROOT) >= 200


def test_old_direction_whitelist_regression_is_rejected():
    # Recreate 374T's restricted DOWN case without external file fixtures.
    source = (ROOT/CORE).read_text()
    old = '    cp PLAYER_DIR_DOWN\n    jr z, .ladderDown374U'
    assert old in source
    legacy = source.replace(old,
                            '    cp PLAYER_DIR_DOWN\n    jr z, .legacyDown374U', 1)
    legacy_branch = ('.legacyDown374U\n'
                     '    ld a, [wYCoord]\n'
                     '    cp 12\n'
                     '    jr nz, .ladderBlocked374U\n'
                     '    ld a, [wXCoord]\n'
                     '    cp 33\n'
                     '    jr nz, .ladderBlocked374U\n'
                     '    jp .ladderAllowed374U\n')
    legacy = legacy.replace('\n.ladderUp374U\n', '\n' + legacy_branch + '.ladderUp374U\n', 1)
    errors, _ = audit(ROOT, {CORE: legacy})
    assert len(errors) == 2, errors
    assert 'Outside (7,13) DOWN:' in '; '.join(errors)
    assert 'Outside (17,29) DOWN:' in '; '.join(errors)


@pytest.mark.parametrize('old,new', [
    ('cp 7\n    jr z, .ladderAllowed374U',
     'cp 6\n    jr z, .ladderAllowed374U'),
    ('cp 33\n    jr nz, .ladderBlocked374U',
     'cp 32\n    jr nz, .ladderBlocked374U'),
    ('cp 17\n    jr z, .ladderAllowed374U',
     'cp 18\n    jr z, .ladderAllowed374U'),
    ('cp 13\n    jr z, .upperLadders374U',
     'cp 12\n    jr z, .upperLadders374U'),
    ('cp 29\n    jr nz, .ladderBlocked374U',
     'cp 30\n    jr nz, .ladderBlocked374U'),
    ('cp PLAYER_DIR_DOWN\n    jr z, .ladderDown374U',
     'cp PLAYER_DIR_RIGHT\n    jr z, .ladderDown374U'),
    ('cp PLAYER_DIR_LEFT\n    jr z, .ladderLeft374U',
     'cp PLAYER_DIR_DOWN\n    jr z, .ladderLeft374U'),
    ('    inc b\n    jr .ladderTarget374U',
     '    dec b\n    jr .ladderTarget374U'),
    ('    inc c\n    jr .ladderTarget374U',
     '    dec c\n    jr .ladderTarget374U'),
    ('    ld e, 0\n    ret\n',
     '    ld e, 1\n    ret\n'),
])
def test_outside_gate_direction_and_coordinate_mutations_are_rejected(old, new):
    # Do not accept an accidental no-op mutation.
    source = (ROOT/CORE).read_text()
    assert old in source
    errors, _ = audit(ROOT, {CORE: source.replace(old, new, 1)})
    assert errors, f'mutation escaped 374U gate: {old}'


@pytest.mark.parametrize('map_name,filename,px,py', [
    ('Outside', 'MountMortar1FOutside', 7, 13),
    ('Outside', 'MountMortar1FOutside', 17, 29),
    ('Inside', 'MountMortar1FInside', 9, 9),
    ('Inside', 'MountMortar1FInside', 33, 41),
    ('B1F', 'MountMortarB1F', 19, 29),
    ('2F', 'MountMortar2FInside', 3, 5),
])
def test_any_gold_ladder_tile_becoming_wall_is_rejected(map_name, filename, px, py):
    path = SOURCE + filename + '.gold_roles.bin'
    roles = bytearray((ROOT/path).read_bytes())
    assert roles[py*40+px] == 8
    roles[py*40+px] = 1
    errors, _ = audit(ROOT, {path: bytes(roles)})
    assert errors, f'{map_name} ({px},{py}) mutation was not detected'


@pytest.mark.parametrize('path,old,new', [
    (OUT, 'db 13, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR',
     'db 13, 6, 2, JOHTO_REGISTERED_WARP_SELECTOR'),
    (CORE, 'db 41, 33, 8, JOHTO_REGISTERED_WARP_SELECTOR',
     'db 41, 32, 8, JOHTO_REGISTERED_WARP_SELECTOR'),
    (DEEP, 'db 29, 19, 6, JOHTO_REGISTERED_WARP_SELECTOR',
     'db 29, 18, 6, JOHTO_REGISTERED_WARP_SELECTOR'),
])
def test_ladder_warp_source_coordinate_mutation_rejected(path, old, new):
    source = (ROOT/path).read_text()
    assert old in source
    assert audit(ROOT, {path: source.replace(old, new, 1)})[0]


def test_wrong_version_rejected():
    path = 'data/game_version.asm'
    text = (ROOT/path).read_text()
    marker = 'db "REF-376@"' if 'db "REF-376@"' in text else 'db "REF-376P@"' if 'db "REF-376P@"' in text else 'db "REF-376O@"' if 'db "REF-376O@"' in text else ('db "REF-376K@"' if 'db "REF-376K@"' in text else 'db "REF-374@"')
    assert marker in text
    assert audit(ROOT, {path: text.replace(marker, 'db "REF-BAD@"', 1)})[0]
