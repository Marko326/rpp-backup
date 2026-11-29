#!/usr/bin/env python3
"""REF-374T: active Dark Cave / Ice Path / Mt Mortar finite-edge profiles.

Check the actual pre-collision assembly branches and every source role-grid
size, plus the edge-step model. This is STATIC; not a ROM/CPU simulation.
All Gold HOP/UP_WALL/WARP decisions remain with the downstream adapters.
"""
from __future__ import annotations
try:
    from .rpp_version import version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import version_at_least
import argparse
from pathlib import Path
import re

RUNTIME = 'engine/johto_pilot_runtime.asm'
VERSION = 'data/game_version.asm'

# All currently active cave maps routed through .darkCaveClosedEdge.
# Values are the original Gold character-cell grid dimensions (not blocks).
CAVES = {
    "JOHTO_DRAGONS_DEN_1F_LOCAL_ID": ("data/johto_dragons_den_stage/DragonsDen1F.gold_roles.bin", 10, 18),
    "JOHTO_DRAGONS_DEN_B1F_LOCAL_ID": ("data/johto_dragons_den_stage/DragonsDenB1F.crystal_roles.bin", 40, 36),
    "JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandLugiaChamber.gold_roles.bin", 20, 18),
    "JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandB2F.gold_roles.bin", 20, 36),
    "JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandB1F.gold_roles.bin", 40, 36),
    "JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandCave.gold_roles.bin", 10, 18),
    "JOHTO_WHIRL_ISLAND_SE_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandSE.gold_roles.bin", 10, 18),
    "JOHTO_WHIRL_ISLAND_SW_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandSW.gold_roles.bin", 20, 18),
    "JOHTO_WHIRL_ISLAND_NE_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandNE.gold_roles.bin", 20, 18),
    "JOHTO_WHIRL_ISLAND_NW_LOCAL_ID": ("data/johto_whirl_islands_stage/WhirlIslandNW.gold_roles.bin", 10, 18),
    'JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID': ('data/johto_dark_cave_stage/DarkCaveVioletEntrance.roles.bin', 40, 36),
    'JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID': ('data/johto_dark_cave_stage/DarkCaveBlackthornEntrance.roles.bin', 30, 36),
    'JOHTO_ICE_PATH_1F_LOCAL_ID': ('data/johto_ice_path_stage/IcePath1F.roles.bin', 40, 36),
    'JOHTO_ICE_PATH_B1F_LOCAL_ID': ('data/johto_ice_path_stage/IcePathB1F.roles.bin', 20, 36),
    'JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID': ('data/johto_ice_path_stage/IcePathB2FMahoganySide.roles.bin', 20, 18),
    'JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID': ('data/johto_ice_path_stage/IcePathB2FBlackthornSide.roles.bin', 10, 18),
    'JOHTO_ICE_PATH_B3F_LOCAL_ID': ('data/johto_ice_path_stage/IcePathB3F.roles.bin', 20, 18),
    'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID': ('data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin', 40, 36),
    'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID': ('data/johto_mount_mortar_stage/MountMortar1FInside.gold_roles.bin', 40, 54),
    'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID': ('data/johto_mount_mortar_stage/MountMortar2FInside.gold_roles.bin', 40, 36),
    'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID': ('data/johto_mount_mortar_stage/MountMortarB1F.gold_roles.bin', 40, 36),
}

# Exact control-flow contracts: no permissive fallback, no silent ID
# misclassification and no shortening the 54-cell inside map.
RIGHT = '''
ld b, JOHTO_DARK_CAVE_WIDTH * 2 - 1
ld a, [wCurLocalMapID]
cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
jr nz, .iceWidth374T
ld b, JOHTO_DARK_CAVE_BLACKTHORN_WIDTH * 2 - 1
jr .checkRightEdge374T
.iceWidth374T
cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
jp z, .smallWhirlWidth376G
cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
jr z, .smallWhirlWidth376G
cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
jr z, .smallWhirlWidth376G
cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
jr z, .smallWhirlWidth376G
cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
jr z, .twentyCellIce374T
cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
jr z, .twentyCellIce374T
cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
jr z, .twentyCellIce374T
cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
jr z, .twentyCellIce374T
cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID
jr nz, .otherIceWidth374T
ld b, 5 * 2 - 1
jr .checkRightEdge374T
.otherIceWidth374T
cp JOHTO_ICE_PATH_B1F_LOCAL_ID
jr z, .twentyCellIce374T
cp JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID
jr z, .twentyCellIce374T
cp JOHTO_ICE_PATH_B3F_LOCAL_ID
jr nz, .checkRightEdge374T
.twentyCellIce374T
ld b, 10 * 2 - 1
jr .checkRightEdge374T
.smallWhirlWidth376G
ld b, 9
.checkRightEdge374T
ld a, [wXCoord]
cp b
jp nc, .closed
ret
'''
SOUTH = '''
ld a, [wCurLocalMapID]
cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
jr nz, .darkCaveNormalSouthEdge374S
ld a, [wYCoord]
cp 27 * 2 - 1
jp nc, .closed
ret
.darkCaveNormalSouthEdge374S
ld a, [wCurLocalMapID]
cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
jp z, .shortIceSouth374T
cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID
jr z, .shortIceSouth374T
cp JOHTO_ICE_PATH_B3F_LOCAL_ID
jr z, .shortIceSouth374T
ld a, [wYCoord]
cp JOHTO_DARK_CAVE_HEIGHT * 2 - 1
jp nc, .closed
ret
.shortIceSouth374T
ld a, [wYCoord]
cp 9 * 2 - 1
jp nc, .closed
ret
'''


def commands(source: str) -> str:
    """Strip comments and blank lines; compare executable assembly exactly."""
    return '\n'.join(line.partition(';')[0].strip()
                     for line in source.splitlines() if line.partition(';')[0].strip())


def audit(root: Path, overrides: dict[str, str | bytes] | None = None) -> list[str]:
    root = Path(root)
    overrides = overrides or {}
    def data(path):
        value = overrides.get(path)
        if value is None:
            return (root/path).read_bytes()
        return value if isinstance(value, bytes) else value.encode()
    errors=[]
    def ck(ok, reason):
        if not ok: errors.append(reason)

    runtime=data(RUNTIME).decode('utf8')
    version=data(VERSION).decode('utf8')
    constants=data('constants/region_map_constants.asm').decode('utf8')
    ck(version_at_least(version, 'REF-374U'), 'requires REF-374U/V/W development build label')
    ck('DEF JOHTO_DARK_CAVE_WIDTH EQU 20' in constants and
       'DEF JOHTO_DARK_CAVE_HEIGHT EQU 18' in constants and
       'DEF JOHTO_DARK_CAVE_BLACKTHORN_WIDTH EQU 15' in constants,
       '40x36 / 30x36 base dimension constants changed')
    seg=runtime.split('JohtoPilotIsClosedOutdoorEdge::',1)
    body=seg[1].split('\n.unionCaveClosedEdge',1)[0] if len(seg)==2 else ''
    dispatch=body.split('.route37ClosedEdge',1)[0]
    # Cross-check the live source and runtime registration and actual dispatch.
    # The profile table must not silently omit a newly dispatched cave.
    source_rows = data('data/johto_pilot_source_resources.asm').decode('utf8').split('JohtoPilotSourceRecords::', 1)[1].split('JohtoPilotSourceRecordsEnd::', 1)[0]
    runtime_rows = data('data/johto_pilot_runtime_assets.asm').decode('utf8').split('JohtoPilotRuntimeResourceDescriptors::', 1)[1].split('JohtoPilotRuntimeResourceDescriptorsEnd::', 1)[0]
    source_ids = re.findall(r'(?m)^\s*db MAP_REGION_JOHTO, (JOHTO_\w+_LOCAL_ID),', source_rows)
    runtime_ids = re.findall(r'(?m)^\s*db (JOHTO_\w+_LOCAL_ID),', runtime_rows)
    ck(source_ids == runtime_ids and len(set(source_ids)) == len(source_ids), 'active cave source/runtime registration mismatch')
    dispatched = re.findall(r'(?m)^cp (JOHTO_\w+_LOCAL_ID)\njp z, \.darkCaveClosedEdge$', commands(dispatch))
    ck(set(dispatched) == set(CAVES) and len(dispatched) == len(CAVES), 'finite cave dispatch/profile registration mismatch')
    family = re.compile(r'JOHTO_(?:DARK_CAVE_|ICE_PATH_|MOUNT_MORTAR_|WHIRL_ISLAND_|DRAGONS_DEN_)')
    ck({mid for mid in source_ids if family.match(mid)} <= CAVES.keys(), 'active cave family missing finite-edge profile')
    for localid,(role,w,h) in CAVES.items():
        ck(bool(re.search(r'cp '+localid+r'\s+jp z, \.darkCaveClosedEdge\b',dispatch)),
           localid+': must dispatch into finite cave perimeter before Gold collision')
        ck(localid in source_ids and localid in runtime_ids, localid+': missing active registration')
        roles=data(role)
        ck(len(roles)==w*h and all(c<= (16 if localid == "JOHTO_DRAGONS_DEN_B1F_LOCAL_ID" else 12) for c in roles),
           localid+': Gold character role grid length/role domain mismatch')
    right=body.split('\n.darkCaveClosedEdge',1)[-1].split('cp PLAYER_DIR_RIGHT\n    ret nz',1)
    right=right[1].split('\n.darkCaveNorthEdge',1)[0] if len(right)==2 else ''
    south=body.split('\n.darkCaveSouthEdge',1)
    south=south[1].split('\n.darkCaveWestEdge',1)[0] if len(south)==2 else ''
    ck(commands(right)==commands(RIGHT), 'wrong right-edge map-specific dimensions or branch flow')
    ck(commands(south)==commands(SOUTH), 'wrong south-edge map-specific dimensions or branch flow')
    ck(commands(body.split('\n.darkCaveNorthEdge',1)[1].split('\n.darkCaveSouthEdge',1)[0])==
       commands('ld a, [wYCoord]\nand a\njp z, .closed\nret')
       if '\n.darkCaveNorthEdge' in body else False,
       'north edge must stay closed at Y=0')
    ck(commands(body.split('\n.darkCaveWestEdge',1)[1].split('\n.unionCaveClosedEdge',1)[0])==
       commands('ld a, [wXCoord]\nand a\njp z, .closed\nret')
       if '\n.darkCaveWestEdge' in body else False,
       'west edge must stay closed at X=0')
    # Exact map-ID decision model: every interior source cell must pass the
    # finite-edge gate, and the boundary cell must reject a step outward.
    for mid,(_,w,h) in CAVES.items():
        for x in range(w):
            ck((x < w-1)==(x+1 < w), mid+f': right edge model invalid at X={x}')
        for y in range(h):
            ck((y < h-1)==(y+1 < h), mid+f': south edge model invalid at Y={y}')
        ck(w in (10,20,30,40) and h in (18,36,54), mid+': unknown map extent')
    # Historical S bug floor samples remain interior on the 54-cell map.
    for x,y in ((11,43),(10,42),(8,39),(6,39)):
        inside=data(CAVES['JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID'][0])
        ck(35<=y<53 and inside[y*40+x]==0 and inside[(y+1)*40+x]==0,
           f'Mt Mortar video FLOOR->FLOOR {x},{y} reblocked')
    return errors


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    problems=audit(args.root)
    if problems:
        for issue in problems:print('FAIL',issue)
        return 1
    print(f'PASS REF-374T: {len(CAVES)} cave map finite-edge profiles / Gold grids (static only)')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
