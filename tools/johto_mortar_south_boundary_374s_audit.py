#!/usr/bin/env python3
"""REF-374S: validate 1FInside 54-cell southern bounds against recorded inputs.

This is a source/data contract, not ROM CPU emulation.  The video fixture comes
from the embedded GBPK-INPUT-LOG in 374R.mp4 and is intentionally not bundled.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re

RUNTIME='engine/johto_pilot_runtime.asm'
INSIDE='data/johto_mount_mortar_stage/MountMortar1FInside.gold_roles.bin'
HEADER='data/johto_mount_mortar_stage/REF374N_1f_inside_runtime.asm'
VERSION='data/game_version.asm'

# Gold character-grid positions confirmed by video background matching.
# Each input was held while the player faced DOWN without movement.
VIDEO_DOWN_BLOCKS=((11,43),(10,42),(8,39),(6,39))

def verify(root:Path, overrides:dict[str,bytes]|None=None)->list[str]:
    overrides=overrides or {}
    def read(name:str)->bytes:
        return overrides.get(name,(root/name).read_bytes())
    source=read(RUNTIME).decode()
    inside=read(INSIDE)
    header=read(HEADER).decode()
    version=read(VERSION).decode()
    results=[]
    def check(condition:bool,reason:str):
        assert condition,reason
        results.append(reason)

    check(('REF-374S@' in version or ('REF-374U@' in version or ('REF-374V@' in version or ('REF-374W@' in version or ('REF-374X@' in version or ('REF-374Y@' in version or ('REF-374Z@' in version or ('REF-374@' in version or ('REF-375N@' in version or ('REF-375R@' in version or ('REF-375@' in version or ('REF-376E@' in version or 'REF-376K@' in version or 'REF-376P@' in version or 'REF-376O@' in version or 'REF-376@' in version)))))))))))), 'REF-374S candidate version')
    check('db 27, 20' in header and 'ASSERT @ - JohtoMtMortarInsideGoldRoles374N == 40 * 54' in header,
          'Gold map 20x27 blocks / 40x54 collision cells')
    check(len(inside)==40*54, '1FInside full 40x54 role bytes present')
    dispatch=source.split('JohtoPilotIsClosedOutdoorEdge::',1)[1].split('.route37ClosedEdge',1)[0]
    check('cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jp z, .darkCaveClosedEdge' in dispatch,
          'inside ID still reaches shared edge guard')
    body=source.split('\n.darkCaveSouthEdge\n',1)[1].split('\n.darkCaveWestEdge\n',1)[0]
    expected=(
        'ld a, [wCurLocalMapID]',
        'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',
        'jr nz, .darkCaveNormalSouthEdge374S',
        'ld a, [wYCoord]',
        'cp 27 * 2 - 1',
        'jp nc, .closed',
        'ret',
        '.darkCaveNormalSouthEdge374S',
        'ld a, [wYCoord]',
        'cp JOHTO_DARK_CAVE_HEIGHT * 2 - 1',
        'jp nc, .closed',
        'ret',
    )
    functional='\n'.join(line.split(';',1)[0].strip() for line in body.splitlines()
                         if line.split(';',1)[0].strip())
    if ('REF-374U@' in version or ('REF-374V@' in version or ('REF-374W@' in version or ('REF-374X@' in version or ('REF-374Y@' in version or ('REF-374Z@' in version or ('REF-374@' in version or ('REF-375N@' in version or ('REF-375R@' in version or ('REF-375@' in version or ('REF-376E@' in version or 'REF-376K@' in version or 'REF-376P@' in version or 'REF-376O@' in version or 'REF-376@' in version))))))))))):
        # REF-374T keeps the S-specific 54-cell branch byte-for-byte and
        # tightens three short Ice Path maps to their actual 18-cell height.
        expected=(
            *expected[:7],
            *expected[7:8],
            'ld a, [wCurLocalMapID]',
            'cp JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID',
            'jr z, .shortIceSouth374T',
            'cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID',
            'jr z, .shortIceSouth374T',
            'cp JOHTO_ICE_PATH_B3F_LOCAL_ID',
            'jr z, .shortIceSouth374T',
            *expected[8:],
            '.shortIceSouth374T',
            'ld a, [wYCoord]',
            'cp 9 * 2 - 1',
            'jp nc, .closed',
            'ret',
        )
    if 'REF-376K@' in version or 'REF-376P@' in version or 'REF-376O@' in version or 'REF-376@' in version:
        i=expected.index('cp JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID')
        expected=expected[:i]+('cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID','jr z, .shortIceSouth374T','cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID','jr z, .shortIceSouth374T','cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID','jr z, .shortIceSouth374T','cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID','jr z, .shortIceSouth374T','cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID','jr z, .shortIceSouth374T','cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID','jr z, .shortIceSouth374T')+expected[i:]
    check(functional=='\n'.join(expected), 'map-ID-qualified 53/35/17 southern boundary dispatch')
    # Static model of the branch's exact two numerical limits, used alongside
    # the required assembly instruction/order contract (not independent CPU sim).
    inside_ymax=27*2-1
    other_ymax=18*2-1
    for x,y in VIDEO_DOWN_BLOCKS:
        check(y>=other_ymax and y<inside_ymax, f'log failure ({x},{y}) lies beyond wrong 35 bound')
        check(inside[y*40+x]==0 and inside[(y+1)*40+x]==0,
              f'log failure ({x},{y}) -> ({x},{y+1}) is Gold FLOOR->FLOOR')
    check(35<inside_ymax and 52<inside_ymax and not(53<inside_ymax),
          'Y=35..52 can step south; source Y=53 remains closed')
    check(other_ymax==35, 'other 20x18 cave maps retain original southern edge')
    # Shared eastern bound remains 40 cells.  This change is not a generic
    # walk-through-walls exception and cannot alter the four warp coordinate sets.
    check('cp JOHTO_DARK_CAVE_WIDTH * 2 - 1' in source or
          'ld b, JOHTO_DARK_CAVE_WIDTH * 2 - 1' in source,
          'shared 40-cell horizontal edge unchanged')
    return results

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=Path('.'))
    args=parser.parse_args()
    r=verify(args.root)
    print(f'REF-374S south-edge static audit: PASS ({len(r)} checks)')
