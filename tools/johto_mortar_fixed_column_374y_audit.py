#!/usr/bin/env python3
"""REF-374Z: both Mt. Mortar 1F region signs shift right together by one tile.

Static ASM branch/identity and 20-tile-window guard, not a ROM emulator.
Supports source overrides for negative regression tests.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re

SIGN = 'engine/overworld/map_name_sign.asm'
VERSION = 'data/game_version.asm'
ONE_F_NAMES = ('Mt.Mortar Outside', 'Mt.Mortar Inside')
OTHER_F_NAMES = ('Mt.Mortar B1F', 'Mt.Mortar 2F')
PREFIX = 'Mt.Mortar '
FIXED_X = 2
SCREEN_WIDTH = 20


def centered_x(name: str) -> int:
    return (SCREEN_WIDTH - len(name)) // 2


def audit(root: Path, overrides: dict[str, str] | None = None) -> list[str]:
    root = Path(root)
    overrides = overrides or {}
    def read(path: str) -> str:
        return overrides.get(path, (root / path).read_text(encoding='utf-8'))
    src, version = read(SIGN), read(VERSION)
    failures: list[str] = []
    def check(condition: bool, key: str) -> None:
        if not condition:
            failures.append(key)

    check(any(f'db "{v}@"' in version for v in ('REF-374Z', 'REF-375A', 'REF-375B', 'REF-374', 'REF-375N', 'REF-375P', 'REF-375Q', 'REF-375R', 'REF-375', 'REF-376E', 'REF-376K', 'REF-376O', 'REF-376P', 'REF-376')), '374Z-development-version')
    names = {
        '.MortarOutsideName': ONE_F_NAMES[0],
        '.MortarInsideName': ONE_F_NAMES[1],
        '.JohtoMtMortarName': 'Mt.Mortar',
    }
    for label, name in names.items():
        check(bool(re.search(rf'(?m)^{re.escape(label)}:?\s*db "{re.escape(name)}@"(?:\s*;[^\n]*)?$', src)),
              'unchanged-name:' + label)
    check('dw .MortarOutsideName\n\tdw .MortarInsideName' in src,
          'distinct-special-text-pointers')
    check('DEF MAP_NAME_SIGN_MORTAR_OUTSIDE EQU MAP_NAME_SIGN_SPECIAL | 11' in src and
          'DEF MAP_NAME_SIGN_MORTAR_INSIDE  EQU MAP_NAME_SIGN_SPECIAL | 12' in src,
          'stable-disjoint-1F-tags')
    for label, tag in (('.johtoMtMortar1FOutside', 'MAP_NAME_SIGN_MORTAR_OUTSIDE'),
                       ('.johtoMtMortar1FInside', 'MAP_NAME_SIGN_MORTAR_INSIDE')):
        check(f'{label}\n    ld hl, .JohtoMtMortarName\n    ld b, {tag}\n    ret' in src,
              'physical-map-tag:' + label)
    for label, tag in (('.johtoMtMortarB1F374O', 'MAP_NAME_SIGN_BASEMENT | 1'),
                       ('.johtoMtMortar2F374O', '2')):
        check(f'{label}\n    ld hl, .JohtoMtMortarName\n    ld b, {tag}\n    ret' in src,
              'unmodified-other-floor:' + label)

    for name in ONE_F_NAMES:
        check(len(name) <= 18 and FIXED_X + len(name) <= 19,
              '1F-label-inside-frame:' + name)
        check(name.startswith(PREFIX) and FIXED_X + len(PREFIX) == 12,
              '1F-prefix-and-I/O-alignment:' + name)
    for name, expected_x in zip(OTHER_F_NAMES, (3, 4)):
        check(centered_x(name) == expected_x and expected_x != FIXED_X,
              'other-floor-must-remain-centered:' + name)

    match = re.search(r'(?s)\n\.BuildMapNameSign\n(.*?)\n\.CopyMapNameSignToWindow\n', src)
    block = match.group(1) if match else ''
    fixed_branch = (
        '.haveLength\n'
        '\t; The two 1F region tags are distinct from normal floor numbers.\n'
        "\t; Both 1F strings start at x=2, with I/O in column 12.\n"
        '\t; Guard physical Johto identity so unrelated signs cannot use this rule.\n'
        '\tld a, [wCurMap]\n'
        '\tcp JOHTO_RUNTIME_MAP_HANDLE\n'
        '\tjr nz, .centerName\n'
        '\tld a, [wCurRegion]\n'
        '\tcp MAP_REGION_JOHTO\n'
        '\tjr nz, .centerName\n'
        '\tld a, [wMapNameSignFloor]\n'
        '\tcp MAP_NAME_SIGN_MORTAR_OUTSIDE\n'
        '\tjr z, .mortar1FColumn\n'
        '\tcp MAP_NAME_SIGN_MORTAR_INSIDE\n'
        '\tjr nz, .centerName\n'
        '.mortar1FColumn\n'
        '\tld c, 2\n'
        '\tjr .positionName\n'
        '.centerName\n'
        '\tld a, SCREEN_WIDTH\n'
        '\tsub c\n'
        '\tsrl a\n'
        '\tld c, a\n'
        '.positionName\n'
        '\tld b, 0\n'
        '\tld hl, wTileMapBackup2 + 2 * SCREEN_WIDTH\n'
        '\tadd hl, bc'
    )
    check(fixed_branch in block,
          '1F-only-layout-branch-plus-original-other-floor-centering')
    check('\tld b, 2\n\tld c, SCREEN_WIDTH - 2\n\tcall TextBoxBorder' in block and
          '\tld de, wTileMapBackup2 + 4 * SCREEN_WIDTH' in block and
          '\tcall PlaceString' in block and
          'push af\n\tset 6, a\n\tld [wd730], a' in block and
          'pop af\n\tld [wd730], a' in block,
          'original-one-line-window-and-font-flags')
    check('.mortarOutsideTwoLines' not in block and '.mortarInsideTwoLines' not in block,
          'no-two-line-layout-regression')
    return failures


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path('.'))
    args = parser.parse_args()
    issues = audit(args.root)
    for issue in issues:
        print('FAIL', issue)
    if issues:
        raise SystemExit(1)
    print('PASS REF-374Z: 1F Outside/Inside both x=2, suffix x=12; B1F x=3, 2F x=4; all others center')


if __name__ == '__main__':
    main()
