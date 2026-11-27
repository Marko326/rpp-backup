#!/usr/bin/env python3
"""REF-374M: native Mt. Mortar name/floors and isolated CAVE water/waterfall animation.

Source-only and map-contract audit. Does NOT assemble a ROM, prove VBlank timing,
or establish phone/video results.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

FLOORS = {
    'JOHTO_UNION_CAVE_1F_LOCAL_ID': ('.johtoUnionCave1F', '.JohtoUnionCaveName', '1'),
    'JOHTO_UNION_CAVE_B1F_LOCAL_ID': ('.johtoUnionCaveB1F', '.JohtoUnionCaveName', 'MAP_NAME_SIGN_BASEMENT | 1'),
    'JOHTO_UNION_CAVE_B2F_LOCAL_ID': ('.johtoUnionCaveB2F', '.JohtoUnionCaveName', 'MAP_NAME_SIGN_BASEMENT | 2'),
    'JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID': ('.johtoSlowpokeWellB1F', '.JohtoSlowpokeWellName', 'MAP_NAME_SIGN_BASEMENT | 1'),
    'JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID': ('.johtoSlowpokeWellB2F', '.JohtoSlowpokeWellName', 'MAP_NAME_SIGN_BASEMENT | 2'),
    'JOHTO_BURNED_TOWER_1F_LOCAL_ID': ('.johtoBurnedTower1F', '.JohtoBurnedTowerName', '1'),
    'JOHTO_BURNED_TOWER_B1F_LOCAL_ID': ('.johtoBurnedTowerB1F', '.JohtoBurnedTowerName', 'MAP_NAME_SIGN_BASEMENT | 1'),
    'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID': ('.johtoMtMortar1FOutside', '.JohtoMtMortarName', '1'),
    'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID': ('.johtoMtMortar1FOutside', '.JohtoMtMortarName', '1'),
}


def audit(root: Path = ROOT, overrides: dict[str, str | bytes] | None = None) -> list[str]:
    overrides = overrides or {}
    problems = []
    def check(ok, message):
        if not ok:
            problems.append(message)
    def read(path):
        data = overrides.get(path)
        if data is None:
            data = (root / path).read_bytes()
        return data if isinstance(data, bytes) else data.encode('utf-8')
    sign = read('engine/overworld/map_name_sign.asm').decode('utf-8')
    vb = read('color/vblank.asm').decode('utf-8')
    header = read('data/tileset_headers.asm').decode('utf-8')
    roles = read('data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin')
    blocks = read('gfx/blocksets/johto_dark_cave_violet_gold.bst')
    runtime = read('data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm').decode('utf-8')
    version = read('data/game_version.asm').decode('utf-8')

    check(any(v in version for v in ('REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374Q@', 'REF-374R@', 'REF-374S@', 'REF-374U@', 'REF-374V@', 'REF-374W@', 'REF-374X@', 'REF-374Y@', 'REF-374Z@', 'REF-375A@', 'REF-375B@', 'REF-375C@', 'REF-375D@', 'REF-375E@', 'REF-375F@', 'REF-375G@', 'REF-375H@', 'REF-375I@', 'REF-375J@', 'REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376E@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')), 'missing REF-374M/N game version')
    check('db "Mt.Mortar@"' in sign, 'Mt. Mortar Gold name not in sign local strings')
    display_branch = re.search(r'(?ms)^\.ResolvePhysicalLandmark\s*$\n(.*?)(?=^\.resolveLegacyLandmark\s*$)', sign).group(1)
    floor_contract = dict(FLOORS)
    if ('REF-374W@' in version or ('REF-374X@' in version or ('REF-374Y@' in version or ('REF-374Z@' in version or ('REF-375A@' in version or any(v in version for v in ('REF-375B@','REF-375C@','REF-375D@','REF-375E@','REF-375F@','REF-375G@','REF-375H@','REF-375I@','REF-375J@', 'REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376E@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@'))))))):
        # In REF-374W the two 1F areas share Gold 1F but carry different
        # special-name keys to render complete Inner/Outer text on row 2.
        floor_contract['JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'] = ('.johtoMtMortar1FOutside', '.JohtoMtMortarName', 'MAP_NAME_SIGN_MORTAR_OUTSIDE')
        floor_contract['JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID'] = ('.johtoMtMortar1FInside', '.JohtoMtMortarName', 'MAP_NAME_SIGN_MORTAR_INSIDE')
    for mid, (label, base, suffix) in floor_contract.items():
        matcher = re.escape('cp '+mid)+r'\s+\bjp z, '+re.escape(label)
        check(re.search(matcher, display_branch) is not None, f'identity dispatch absent: {mid}')
        body = re.search(r'^'+re.escape(label)+r'\n(.*?)(?=^\.\w+\n|\Z)', sign, re.M | re.S)
        check(body is not None and 'ld hl, '+base in body.group(1) and
              'ld b, '+suffix in body.group(1) and '\n    ret' in body.group(1),
              f'wrong landmark/floor source: {mid}')
    check('db "Johto@"' in sign, 'do not delete unknown-city fallback')
    # Existing native Ice Path floor identities and the legacy map-sign engine stay intact.
    for tag in ('JOHTO_ICE_PATH_B1F_LOCAL_ID', 'JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID',
                'JOHTO_ICE_PATH_B3F_LOCAL_ID', 'MAP_NAME_SIGN_BASEMENT', '.ResolveKnownFloor'):
        check(tag in sign, f'existing floor mechanism lost: {tag}')

    # Ensure no global CAVE switch: hTilesetType=1 on all maps using the cave art
    # would corrupt rock/house graphics where tile $14 is NOT water.
    check(re.search(r'tileset JohtoDarkCave_Block,.*\bINDOOR\b', header) is not None,
          'native cave graphics mode must remain INDOOR; only Mt Mortar and Whirl B2F use the isolated Gold waterfall animator')
    check('db JOHTO_DARK_CAVE\n    db 18, 20' in runtime,
          'Mount Mortar outside must still use Gold Dark Cave tileset')
    check(len(roles) == 40*36 and roles.count(9) == 48 and roles.count(2) == 268,
          'Gold water/waterfall terrain roles changed or incomplete')
    check(len(blocks) == 64*16 and blocks[15*16:16*16] == bytes([0x14])*16 and
          blocks[44*16:45*16] == bytes([0x40])*16,
          'Gold tile $14 water / $40 waterfall art contract changed')
    check('call UpdateMovingBgTiles ; keep stock Kanto OUTDOOR/CAVE animation' in vb or
          '.stockMovingBg376D\n    call JohtoSeaRestorePalette376D\n    call UpdateMovingBgTiles' in vb,
          'stock Kanto water animation must stay active')
    hook = '\n'.join(line.split(';',1)[0].strip() for line in vb.split('GbcVBlankHook:', 1)[1].split('; If necessary, copy palettes', 1)[0].splitlines() if line.split(';',1)[0].strip())
    check('call JohtoMtMortarAnimateCaveWater374M\ncall JohtoSeaAnimationMap376D' in hook and
          'ldh a,[hMapLoadVRAMSafeFlag]\nand a\njr nz,.mapLoadMovingBg376D' in hook,
          'waterfall must run first after the map-load guard in the VBlank hook')
    body = vb.split('JohtoMtMortarAnimateCaveWater374M:\n', 1)[1].split('; This is the last vblank', 1)[0] if 'JohtoMtMortarAnimateCaveWater374M:\n' in vb else ''
    check('cp $98 ; allow through LY=151; two full VBlank lines remain for one 16-byte transfer' in body,
          'waterfall must keep the two-line-safe VBlank window')
    for token in ('cp JOHTO_RUNTIME_MAP_HANDLE', 'cp MAP_REGION_JOHTO',
                  'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
                  'ld a, [wIsInBattle]', 'ld a, [H_AUTOBGTRANSFERENABLED]', 'ld a, [hTilesetType]',
                  'push bc', 'push de', 'push hl', 'pop hl', 'pop de', 'pop bc',
                  'ld de, W2_MortarWaterfallTileBuffer', 'ld de, vTileset + $40 * $10', 'ld hl, vTileset + $14 * $10',
                  'ld b, 7', 'ld c, $10', 'cp 19', 'and 15', 'rrca', 'rlca'):
        check(token in body, f'VBlank isolation or tile animation operation lost: {token}')
    check('.bufferRow\n' in body and 'jr nz, .bufferRow' in body and
          'ld [W2_MortarWaterfallAnimPhase], a' in body,
          'Gold 19-tileframe buffered waterfall animation loop broken')
    check('ret nz ; menu/text transfer owns BG VRAM' in body and
          'ret nz ; do not affect independent animation mode' in body,
          'do not animate while an independent menu/tile mode owns the screen')
    land = runtime.split('JohtoMtMortarOutsideLandDecision374L::',1)[1].split('JohtoMtMortarOutsideSurfDecision374L::',1)[0]
    if any(v in version for v in ('REF-375B@','REF-375C@','REF-375D@','REF-375E@','REF-375F@','REF-375G@','REF-375H@','REF-375I@','REF-375J@', 'REF-375K@', 'REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376E@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')):
        check('ret nz ; ordinary WATERFALL stays blocked here' in land and
              'cp JOHTO_MORTAR_WATERFALL_MOVING' in land and
              'cp PLAYER_DIR_UP' in land and 'cp 9' in land,
              'Gold waterfall must remain blocked except authorized upward climb')
    else:
        check(('ret nz ; includes WALL/WATERFALL' if any(v in version for v in
               ('REF-374N@','REF-374O@','REF-374P@','REF-374Q@','REF-374R@',
                'REF-374S@','REF-374U@','REF-374V@','REF-374W@','REF-374X@',
                'REF-374Y@','REF-374Z@','REF-375A@'))
               else 'ret nz ; includes WALL/CAVE/LADDER/WATERFALL') in runtime and
              'cp 9' not in land, 'unimplemented waterfall must remain blocked')
    return problems


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--root', type=Path, default=ROOT)
    opts=p.parse_args()
    errors=audit(opts.root)
    if errors:
        print('FAIL:', '\n'.join(errors))
        raise SystemExit(1)
    print('PASS: REF-374M native 8 floor identities, Mt.Mortar, scoped water + waterfall graphics')
    print('NOTE: static only, ROM/VRAM/video timing not validated')

if __name__=='__main__':
    main()
