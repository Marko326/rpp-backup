#!/usr/bin/env python3
"""REF-374B: five-floor Gold grid parity and B2F Blackthorn false-wall guard.

Source-only; does NOT assemble a ROM or prove sprite/event movement on hardware.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import sys

MAPS = {
    'IcePath1F': (20,18),
    'IcePathB1F': (10,18),
    'IcePathB2FMahoganySide': (10,9),
    'IcePathB2FBlackthornSide': (5,9),
    'IcePathB3F': (10,9),
}
ROLES = {'FLOOR':0,'WALL':1,'ICE':2,'PIT':3,'LADDER':4,'WARP_CARPET_DOWN':5,
         'UP_WALL':6,'HOP_DOWN':7,'HOP_DOWN_LEFT':8,'HOP_DOWN_RIGHT':9,
         'HOP_LEFT':10,'HOP_RIGHT':11,'CAVE':12}
ASM = 'data/johto_ice_path_stage/ice_path_b2f_blackthorn_runtime_368c.asm'


def audit(root: Path, overrides: dict[str,str | bytes] | None = None) -> list[str]:
    overrides = overrides or {}
    issues: list[str] = []
    def get(path: str) -> bytes:
        if path in overrides:
            data=overrides[path]
            return data.encode() if isinstance(data,str) else data
        return (root/path).read_bytes()
    def require(ok: bool, msg: str) -> None:
        if not ok: issues.append(msg)
    collision_path='data/johto_ice_path_stage/ice_path_collision.gold.asm'
    source=get(collision_path).decode()
    entries=[]
    for line in source.splitlines():
        m=re.search(r'^\s*tilecoll\s+([^;]+);',line)
        if m:
            names=[a.strip() for a in m.group(1).split(',')]
            if any(a not in ROLES for a in names) or len(names)!=4:
                issues.append('Gold collision tile roles corrupted')
                return issues
            entries.append(tuple(ROLES[a] for a in names))
    require(len(entries)==64,'Gold 64-metatile collision table changed')
    if len(entries)!=64:return issues
    grid={}
    for name,(width,height) in MAPS.items():
        prefix='maps/johto_ice_path_stage/'+name
        base=get(prefix+'.gold.blk')
        runtime=get(prefix+'.runtime.blk')
        require(base==runtime, name+' Gold/live map block bytes diverged')
        require(len(base)==width*height,name+' map size incorrect')
        if len(base)!=width*height:continue
        expected=bytearray(width*height*4)
        for by in range(height):
            for bx in range(width):
                tile=base[by*width+bx]
                if tile>=64:
                    issues.append(name+' illegal tile index')
                    return issues
                roles=entries[tile]
                for oy in range(2):
                    for ox in range(2):
                        expected[(2*by+oy)*(2*width)+(2*bx+ox)]=roles[2*oy+ox]
        actual=get('data/johto_ice_path_stage/'+name+'.roles.bin')
        require(actual==expected,name+' Gold collision role grid mismatch')
        grid[name]=(2*width,2*height,bytes(expected))
    if len(grid)!=5:return issues

    # Gold's collision_permissions.asm assigns LAND_TILE to both HOP variants.
    # Legal jump headings are handled separately by HandleLedges. A normal
    # step from those cells (if the destination is passable) cannot be blocked.
    w,h,roles=grid['IcePathB2FBlackthornSide']
    required=[((5,8),'R',(6,8),8,7)]
    required += [((x,8),'U',(x,7),7,2) for x in range(6,10)]
    for (x,y),direction,(nx,ny),start,target in required:
        require(roles[y*w+x]==start and roles[ny*w+nx]==target,
                'Gold B2F ledge/ICE adjacency corrupted at '+str((x,y,direction)))
    asm=get(ASM).decode()
    segment=asm.split('JohtoIcePathB2FBlackthornLandDecision368C::',1)
    if len(segment)!=2:
        issues.append('B2F land collision entry missing')
        return issues
    segment=segment[1].split('JohtoIcePathB2FBlackthornBikeFloorAllowed368C::',1)[0]
    before=segment.split('.target\n    call JohtoIcePathB2FBlackthornRoleAhead368C',1)
    require(len(before)==2,'B2F collision target land check missing')
    if len(before)==2:
        pre=before[0]
        # Prove the only current-cell directional reject is Gold UP_WALL north.
        required_source=(
            'call JohtoIcePathB2FBlackthornRoleAt368C\n'
            '    pop hl\n'
            '    ; Gold HOP_DOWN/HOP_DOWN_LEFT are LAND when the facing direction\n'
        )
        require(required_source in pre,'B2F current role lookup must precede UP_WALL policy')
        code='\n'.join(line.split(';')[0].strip() for line in pre.splitlines() if line.strip() and not line.lstrip().startswith(';'))
        require(re.search(r'cp 6\n?jr nz, \.target\n?ld a, \[wPlayerDirection\]\n?cp PLAYER_DIR_UP\n?ret z\s*$',code) is not None,
                'B2F HOP source must allow normal RIGHT/UP steps; only UP_WALL blocks north')
        require(not re.search(r'cp (?:7|8)\s|\.currentDown(?:Left)?Hop',code),
                'B2F HOP source cannot be treated as a one-way wall')
    require('cp 1 ; WALL' in segment and 'ret z' in segment and 'cp 4 ; Gold LADDER' in segment,
            'B2F wall/warp target guard lost')
    ledges=get('engine/overworld/ledges.asm').decode()
    hopping=ledges.split('JohtoIcePathBlackthornGoldHops368C:',1)[-1].split('JohtoUnionCaveB1FGoldHops:',1)[0]
    for line in ('db 5, 8, PLAYER_DIR_LEFT', 'db 5, 8, PLAYER_DIR_DOWN',
                 'db 6, 8, PLAYER_DIR_DOWN', 'db 7, 8, PLAYER_DIR_DOWN',
                 'db 8, 8, PLAYER_DIR_DOWN', 'db 9, 8, PLAYER_DIR_DOWN'):
        require(line in hopping,'B2F legitimate Gold jump direction lost: '+line)
    gateway=get('engine/johto_land_collision_gateway_272.asm').decode()
    route=gateway.split('.icePathB2FBlackthorn\n',1)[-1].split('.darkCave\n',1)[0]
    require('callab HandleLedges' in route and
            'callab JohtoIcePathB2FBlackthornLandDecision368C' in route,
            'B2F jump execution must precede ordinary land collision')
    require(any(f'db "{v}"' in get('data/game_version.asm').decode() for v in ('REF-374B@','REF-374C@', 'REF-374D@','REF-374E@', 'REF-374F@', 'REF-374G@', 'REF-374H@', 'REF-374I@', 'REF-374J@', 'REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374U@', 'REF-374V@')),
            'REF-374B/C/D/E developer version missing')
    return issues


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    issues=audit(args.root)
    for issue in issues: print('FAIL:',issue)
    if issues:return 1
    print('PASS: five Ice Path Gold blocks/roles preserved; Blackthorn B2F HOP exit false-wall removed')
    print('PASS: 5 Gold-legal directions remain walkable; 6 legitimate ledge triggers retained')
    return 0

if __name__=='__main__':
    sys.exit(main())
