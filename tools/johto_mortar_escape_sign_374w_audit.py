#!/usr/bin/env python3
"""REF-374W/X: validate Mt Mortar Dig/Rope routing and 1F region signs.

Static source + original Gold role-grid preflight; NOT a ROM/CPU/device test.
Accept in-memory source overrides to prove corruption is rejected.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re

FILES = {
    'escape': 'engine/johto_escape_374g.asm',
    'items': 'engine/items/items.asm',
    'warps': 'engine/fly_town_map_helpers.asm',
    'runtime': 'engine/johto_pilot_runtime.asm',
    'events': 'constants/event_constants.asm',
    'sign': 'engine/overworld/map_name_sign.asm',
    'version': 'data/game_version.asm',
}
MAPS = (
    'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
    'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',
    'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',
    'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',
)
LANDINGS = ((2, 10, 6, 'mortarWestData'),
            (3, 28, 10, 'mortarCenterData'),
            (4, 46, 8, 'mortarEastData'))


def audit(root: Path, overrides: dict[str, str] | None = None) -> list[str]:
    root = Path(root)
    overrides = overrides or {}
    def get(key):
        path = FILES[key]
        return overrides.get(path, (root / path).read_text())
    errors: list[str] = []
    def check(ok, label):
        if not ok: errors.append(label)
    esc, item, warp, runtime, events, sign, version = (get(k) for k in FILES)
    check(any(f'db "{v}"' in version for v in ('REF-374W@','REF-374X@', 'REF-374Y@', 'REF-374Z@', 'REF-375A@', 'REF-375B@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376E@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')), '374W-or-X-development-version')
    for sym, bit in (('MAGIC_A', 0), ('WEST', 3), ('CENTER', 4), ('MAGIC_B', 5)):
        symbol = 'EVENT_JOHTO_MORTAR_ESCAPE_' + sym
        check(bool(re.search(r'(?m)^\s*const\s+' + symbol + r'\s', events)), 'reserved-' + sym)
        check(f'ASSERT ({symbol} % 8) == {bit}' in esc, 'flag-position-' + sym)
    check('DEF JOHTO_MORTAR_ESCAPE_BYTE EQU EVENT_JOHTO_MORTAR_ESCAPE_MAGIC_A / 8' in esc, 'saved-byte-location')
    remember = esc.split('JohtoEscapeRememberOutdoorSource374G::', 1)[-1].split('JohtoEscapeIsTarget374G::', 1)[0]
    check('cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID\n    jp z, .mortar' in remember,
          'outside-source-destination-dispatch')
    mortar = remember.split('\n.mortar\n', 1)[-1].split('\n.ilex\n', 1)[0]
    check('ld a, d\n    cp JOHTO_ROUTE_42_LOCAL_ID\n    ret nz' in mortar,
          'only-Route42-can-set-anchor')
    check('ld a, [wWarpedFromWhichWarp]' in mortar and all(
        f'cp {ordinal} ' in mortar for ordinal, *_ in LANDINGS), 'three-Gold-source-ordinals')
    check(all(code in mortar for code in ('ld b, $08', 'ld b, $10', 'ld b, $18')),
          'unique-west-center-east-codes')
    check('and $c6' in mortar and 'or b\n    or $21' in mortar,
          'preserve-unrelated-events-and-write-both-validity-bits')
    check('callab JohtoEscapeRememberOutdoorSource374G' in runtime and
          'ld d, c\n    ld e, [hl]' in runtime, 'bankswitch-safe-source-D-destination-E')
    targets = esc.split('JohtoEscapeIsTarget374G::', 1)[-1].split('JohtoEscapeAllowed374G::', 1)[0]
    check(all('cp ' + m in targets for m in MAPS) and
          'cp JOHTO_RUNTIME_MAP_HANDLE' in targets and 'cp MAP_REGION_JOHTO' in targets,
          'four-floors-are-eligible-only-in-Johto')
    allowed = esc.split('JohtoEscapeAllowed374G::', 1)[-1].split('JohtoEscapeApply374G::', 1)[0]
    check(all('cp ' + m in allowed for m in MAPS) and
          allowed.index('jp z, .mortar') < allowed.index('JOHTO_ESCAPE_MAGIC_A_BYTE'),
          'mortar-independent-of-other-cave-markers')
    check('and $39\n    cp $29\n    jr z, .allow\n    cp $31\n    jr z, .allow\n    cp $39\n    jp nz, .deny' in allowed,
          'deny-zero-or-corrupt-or-unmarked-old-save')
    can = item.split('CanUseEscapeRope::', 1)[-1].split('EscapeRopeTilesets:', 1)[0]
    check('callab JohtoEscapeIsTarget374G\n    jr nc, .otherCave374W\n'
          '    callab JohtoEscapeAllowed374G\n    ret' in can and
          can.index('callab JohtoEscapeIsTarget374G') < can.index('cp JOHTO_DARK_CAVE') and
          can.index('callab JohtoEscapeIsTarget374G') < can.index('cp JOHTO_ICE_PATH'),
          'stable-map-ID-before-shared-Dark-Cave-tileset')
    check('ItemUseEscapeRope:\n\tcall CanUseEscapeRope' in item and
          'also used for Dig out-of-battle effect' in item,
          'Dig-and-Rope-share-item-gate')
    special = warp.split('TryLoadSpecialFlyWarpData::', 1)[-1].split('SpecialFlyWarpData:', 1)[0]
    check('callab JohtoEscapeIsTarget374G' in special and
          'callab JohtoEscapeAllowed374G' in special and
          'callab JohtoEscapeApply374G' in special and 'jp nc, SoftReset' in special and
          special.index('callab JohtoEscapeApply374G') < special.index('callab JohtoDarkCaveEscapeAllowed365'),
          'special-warp-safe-destination-dispatch')
    apply = esc.split('JohtoEscapeApply374G::', 1)[-1]
    check(all('cp ' + m in apply for m in MAPS) and
          'call JohtoEscapeAllowed374G\n    jp nc, SoftReset' in apply,
          'all-four-floors-apply-only-after-qualification')
    for ordinal, x, y, symbol in LANDINGS:
        check(f'.{symbol}\n    FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, {y}, {x}' in apply,
              f'safe-landing-route42-{ordinal}')
        data = (root/'maps/johto_pilot/Route42.roles.bin').read_bytes()
        check(len(data) == 60*18 and data[y*60+x] == 0 and data[(y-1)*60+x] != 0,
              f'Gold-outdoor-FLOOR-landing-{ordinal}')
    check('ld [wCurLocalMapID], a' in apply and 'ld [wDestinationMap], a' in apply and
          'ld [wCurRegion], a' in apply and 'ld c, 6' in apply,
          'complete-special-warp-payload')
    check('DEF MAP_NAME_SIGN_MORTAR_OUTSIDE EQU MAP_NAME_SIGN_SPECIAL | 11' in sign and
          'DEF MAP_NAME_SIGN_MORTAR_INSIDE  EQU MAP_NAME_SIGN_SPECIAL | 12' in sign,
          'distinct-1F-region-identity')
    check(all('cp ' + m in sign for m in MAPS) and
          'ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE' in sign and
          'ld b, MAP_NAME_SIGN_MORTAR_INSIDE' in sign and
          'ld b, MAP_NAME_SIGN_BASEMENT | 1' in sign and 'ld b, 2' in sign,
          '1F-regions-plus-unchanged-other-floors')
    # This release restores normal one-line signs; the gold source, saved
    # entrance tracking, and Dig/Rope guards above remain unchanged.
    check('dw .MortarOutsideName\n\tdw .MortarInsideName' in sign and
          '.MortarOutsideName\n\tdb "Mt.Mortar Outside@"' in sign and
          '.MortarInsideName\n\tdb "Mt.Mortar Inside@"' in sign,
          'distinct-full-one-line-region-names')
    signbuild = sign.split('\n.BuildMapNameSign\n', 1)[-1].split('\n.CopyMapNameSignToWindow\n', 1)[0]
    check('ld b, 2\n\tld c, SCREEN_WIDTH - 2\n\tcall TextBoxBorder' in signbuild and
          'ld hl, wTileMapBackup2 + 2 * SCREEN_WIDTH' in signbuild and
          'call PlaceString' in signbuild and 'ld [wd730], a' in signbuild and
          '.mortarOutsideTwoLines' not in signbuild and
          '.mortarInsideTwoLines' not in signbuild,
          'standard-single-row-render-and-text-flags')
    check('jp .sameLandmark' in sign.split('\n.mapChanged\n',1)[-1].split('\n.newLandmark\n',1)[0] and
          'cp b\n\tjr nz, .newLandmark' in sign,
          'no-duplicate-same-region-and-different-region-retriggers')
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path('.'))
    args = parser.parse_args()
    errors = audit(args.root)
    for e in errors: print('FAIL', e)
    if errors: raise SystemExit(1)
    print('PASS REF-374W: 3 Route42 source anchors, 4 floors, Dig/Rope shared route, single-line Inside/Outside')

if __name__ == '__main__':
    main()
