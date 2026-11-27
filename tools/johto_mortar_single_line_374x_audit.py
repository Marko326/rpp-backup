#!/usr/bin/env python3
"""REF-374X/Y: full single-line Mt. Mortar region names with shared regular one-line fallback.

Static ASM/label/width audit. Does NOT build or emulate the ROM.
Overrides allow negative-source fault injection without touching the worktree.
"""
from __future__ import annotations
from pathlib import Path
import argparse
import re

SIGN = 'engine/overworld/map_name_sign.asm'
VERSION = 'data/game_version.asm'
EXPECTED = (
    ('MAP_NAME_SIGN_MORTAR_OUTSIDE', '.MortarOutsideName', 'Mt.Mortar Outside'),
    ('MAP_NAME_SIGN_MORTAR_INSIDE', '.MortarInsideName', 'Mt.Mortar Inside'),
)


def audit(root: Path, overrides: dict[str, str] | None = None) -> list[str]:
    root = Path(root)
    overrides = overrides or {}
    def read(file: str) -> str:
        return overrides.get(file, (root / file).read_text(encoding='utf-8'))
    src = read(SIGN)
    version = read(VERSION)
    issues: list[str] = []
    def check(condition: bool, label: str) -> None:
        if not condition: issues.append(label)
    check(any(f'db "{v}@"' in version for v in ('REF-374X', 'REF-374Y', 'REF-374Z', 'REF-375A', 'REF-375B', 'REF-374', 'REF-375N', 'REF-375P', 'REF-375Q', 'REF-375R', 'REF-375', 'REF-376E', 'REF-376K', 'REF-376O', 'REF-376P', 'REF-376')), '374X-version')
    # Two distinct special identities remain. Real Gold 1F Inside/Outside map IDs
    # must continue resolving to separate keys; B1F and 2F have normal floors.
    for identity, label, text in EXPECTED:
        check(f'ld b, {identity}' in src, f'missing-{identity}-identity')
        check(re.search(rf'(?m)^\s*{re.escape(label)}\s*\n\s*db "{re.escape(text)}@"$', src) is not None,
              f'full-label:{text}')
        check(len(text) <= 18 and 1 <= (20 - len(text))//2 and
              (20 - len(text))//2 + len(text) <= 19, f'20x4-width:{text}')
    check('cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FOutside' in src and
          'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FInside' in src,
          'correct-physical-map-dispatch')
    special = src.split('\n.SpecialNameTable\n', 1)[-1].split('\n.GameCornerName\n', 1)[0]
    entries = re.findall(r'(?m)^\s*dw (\.\w+)\s*$', special)
    check(len(entries) == 13 and entries[11:13] == [i[1] for i in EXPECTED],
          'stable-special-name-table-indices')
    build = src.split('\n.BuildMapNameSign\n',1)[-1].split('\n.CopyMapNameSignToWindow\n',1)[0]
    # Keep the centered fallback for all other landmarks; 374Y adds a separate
    # prefix-pointer comparison for Mt.Mortar only. Frame and text API unchanged.
    check('ld b, 2\n\tld c, SCREEN_WIDTH - 2\n\tcall TextBoxBorder' in build,
          'standard-20x4-frame')
    check(all(part in build for part in (
        '.countName', 'cp "@"', 'jr z, .haveLength',
        'ld a, SCREEN_WIDTH\n\tsub c\n\tsrl a',
        'ld hl, wTileMapBackup2 + 2 * SCREEN_WIDTH',
        'ld de, wTileMapBackup2 + 4 * SCREEN_WIDTH',
        'call PlaceString', 'push af\n\tset 6, a\n\tld [wd730], a',
        'pop af\n\tld [wd730], a',
    )), 'normal-one-line-centered-render')
    check(not any(tag in src for tag in (
        '.mortarOutsideTwoLines', '.mortarInsideTwoLines',
        '.MortarOutsideLine2', '.MortarInsideLine2', '.Mortar1FName')),
        'remove-old-two-line-only-branch')
    # Retain normal floor identities and region changes: do not change map IDs,
    # Warp triggers, or force the sign to appear on every movement.
    check('.johtoMtMortarB1F374O\n    ld hl, .JohtoMtMortarName\n    ld b, MAP_NAME_SIGN_BASEMENT | 1\n    ret' in src and
          '.johtoMtMortar2F374O\n    ld hl, .JohtoMtMortarName\n    ld b, 2\n    ret' in src and 'jp .sameLandmark' in src,
          'normal-deep-floor-and-no-duplicate-behavior')
    return issues


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument('--root', type=Path, default=Path('.'))
    args = p.parse_args()
    errors = audit(args.root)
    for err in errors: print('FAIL:',err)
    if errors: raise SystemExit(1)
    print('PASS REF-374X/Y: full one-row Mt.Mortar names + shared normal-center fallback')


if __name__ == '__main__': main()
