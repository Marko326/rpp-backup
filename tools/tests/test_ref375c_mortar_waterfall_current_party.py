"""REF-375C Gold waterfall-current feedback and Johto-only Party Field Move.

Source and role-grid guard tests. These do not execute ROM frames; in-game
animation and all four ROM/MAP builds remain device-owner acceptance tasks.
"""
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
CAVE = ROOT / 'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm'
MOVES = ROOT / 'engine/menu/text_box.asm'
ROLES = ROOT / 'data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin'


def source():
    code = CAVE.read_text()
    menu = MOVES.read_text()
    return {
        'inject': code.split('JohtoMortarWaterfallInjectInput375B::', 1)[1].split('JohtoMortarWaterfallAfterStep375B::', 1)[0],
        'land': code.split('JohtoMtMortarOutsideLandDecision374L::', 1)[1].split('JohtoMtMortarOutsideSurfDecision374L::', 1)[0],
        'surf': code.split('JohtoMtMortarOutsideSurfDecision374L::', 1)[1].split('JohtoMtMortarOutsideBikeFloor374L::', 1)[0],
        'menu': menu.split('GetMonFieldMoves:', 1)[1].split('FieldMoveDisplayData:', 1)[0],
        'name': menu.split('FieldMoveDisplayData:', 1)[1].split('db $ff', 1)[0],
        'version': (ROOT / 'data/game_version.asm').read_text(),
    }


def validate(s):
    errors = []
    def require(ok, label):
        if not ok:
            errors.append(label)

    require(any('db "'+v+'"' in s['version'] for v in ('REF-375C@','REF-375D@','REF-375E@','REF-375F@','REF-375G@', 'REF-375H@', 'REF-375I@', 'REF-375J@', 'REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')), 'correct developer version')
    menu = s['menu']
    # Guard must occur on the actual per-Pokemon move scan, not only after
    # choosing an item from the already drawn menu.
    idx = menu.find('cp WATERFALL')
    require(idx >= 0 and idx < menu.find('ld hl, FieldMoveDisplayData'), 'field scan guard ordering')
    require('ld a, [wCurRegion]\n\tcp MAP_REGION_JOHTO\n\tjr nz, .nextMove' in menu,
            'Kanto Waterfall must not appear in Party move selection')
    require('db WATERFALL, $03, $09' in s['name'], 'Waterfall display still indexed')
    inj = s['inject']
    for x in ('bit 7, a ; never steal input from scripted movement',
              'bit 6, a ; never override a ledge jump',
              'cp JOHTO_RUNTIME_MAP_HANDLE', 'cp MAP_REGION_JOHTO',
              'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
              'cp 2', 'cp JOHTO_MORTAR_WATERFALL_ARMED',
              'cp JOHTO_MORTAR_WATERFALL_MOVING',
              'call JohtoMtMortarOutsideRoleAt374L',
              'cp 9 ; Gold WATERFALL / CURRENT_DOWN',
              'ld a, D_DOWN | B_BUTTON', 'ld a, D_UP | B_BUTTON',
              'ld [hJoyHeld], a', 'ld [hJoyPressed], a',
              'ld [hJoyReleased], a'):
        require(x in inj, 'inject missing ' + x)
    require(0 <= inj.find('cp JOHTO_MORTAR_WATERFALL_ARMED') < inj.find('ld a, D_DOWN | B_BUTTON'),
            'climb state keeps priority over downstream current')
    for name in ('land', 'surf'):
        code = s[name]
        if name == 'land':
            scoped = code.split('\n.ordinaryTarget\n', 1)[-1].split('\n.ordinaryRole\n', 1)[0]
        else:
            scoped = code.split('\n.waterfallSource\n', 1)[-1].split('\n.water\n', 1)[0]
        for x in ('cp 2', 'call JohtoMtMortarOutsideRoleAt374L'):
            require(x in scoped, name + ' source check missing ' + x)
        for x in ('cp 9', 'cp PLAYER_DIR_UP', 'cp PLAYER_DIR_DOWN'):
            require(x in code, name + ' missing ' + x)
        if name == 'land':
            require('cp PLAYER_DIR_DOWN' in scoped, 'land downstream entry disabled')
        else:
            require('cp PLAYER_DIR_DOWN' in code.split('\n.waterfallSource\n', 1)[0],
                    'surf downstream entry disabled')
            require('cp 9' in code.split('\n.waterfallSource\n', 1)[0],
                    'surf current must be WATERFALL')
    require('cp JOHTO_MORTAR_WATERFALL_MOVING' in s['land'], 'powered ascent must stay gated')
    require('ret nz ; ordinary WATERFALL stays blocked here' in s['land'], 'wall fallback preserved')
    return errors


def test_guards_and_gold_waterfall_topology():
    assert validate(source()) == []
    roles = ROLES.read_bytes()
    assert len(roles) == 40 * 36
    fall = {(i % 40, i // 40) for i, r in enumerate(roles) if r == 9}
    assert fall == {(x, y) for x in range(16, 24) for y in range(18, 24)}
    # Only the eight cells on either side lead from WATER into WATERFALL.
    water_to_fall = {(x, y, dy) for y in range(36) for x in range(40)
                     for dy in (-1, 1) if 0 <= y + dy < 36
                     and roles[y * 40 + x] == 2 and roles[(y + dy) * 40 + x] == 9}
    assert water_to_fall == ({(x, 17, 1) for x in range(16, 24)} |
                             {(x, 24, -1) for x in range(16, 24)})


@pytest.mark.parametrize('key,original,broken', [
    ('menu', 'cp MAP_REGION_JOHTO', 'cp MAP_REGION_KANTO'),
    ('menu', 'cp WATERFALL', 'cp SURF'),
    ('menu', 'jr nz, .nextMove', 'jr z, .nextMove'),
    ('inject', 'cp 9 ; Gold WATERFALL / CURRENT_DOWN', 'cp 2 ; normal WATER'),
    ('inject', 'ld a, D_DOWN | B_BUTTON', 'ld a, D_UP | B_BUTTON'),
    ('inject', 'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID', 'cp JOHTO_ICE_PATH_1F_LOCAL_ID'),
    ('inject', 'bit 7, a ; never steal input from scripted movement', 'bit 4, a'),
    ('land', 'cp PLAYER_DIR_DOWN', 'cp PLAYER_DIR_LEFT'),
    ('surf', 'cp PLAYER_DIR_DOWN', 'cp PLAYER_DIR_LEFT'),
    ('land', 'call JohtoMtMortarOutsideRoleAt374L\n    pop hl\n    pop bc\n    cp 2 ; ordinary WATER source',
     'call JohtoMtMortarOutsideRoleAhead374L\n    pop hl\n    pop bc\n    cp 2 ; ordinary WATER source'),
    ('surf', 'call JohtoMtMortarOutsideRoleAt374L', 'call JohtoMtMortarOutsideRoleAhead374L'),
])
def test_mutated_guards_rejected(key, original, broken):
    s = source()
    assert original in s[key]
    s[key] = s[key].replace(original, broken, 1)
    assert validate(s), (key, original)


def test_kanto_hidden_but_other_field_moves_not_removed():
    m = source()['menu']
    assert 'cp WATERFALL' in m
    # The new region branch applies only to WATERFALL.
    assert m.index('cp WATERFALL') < m.index('ld a, [wCurRegion]') < m.index('ld hl, FieldMoveDisplayData')
    assert 'jr nz, .lookupFieldMove' in m
