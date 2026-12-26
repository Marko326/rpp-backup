#!/usr/bin/env python3
"""Audit the native Indigo Plateau lobby resources and active registration."""
try:
    from tools.johto_png_assets import read_asset, runtime_path
except ImportError:
    from johto_png_assets import read_asset, runtime_path
from pathlib import Path
import argparse
import os
import re
from johto_indigo_plateau_384a_stage import audit as source_audit, require, STAGE, NAME
from johto_route26_381b_runtime import body, instructions
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT=Path(__file__).resolve().parents[1]
RUNTIME=STAGE/'indigo_plateau_runtime.asm'
LOBBY='JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID'
ROUTE='JOHTO_ROUTE_23_LOCAL_ID'
DIRECTIONS=((1,1,0),(2,-1,0),(4,0,1),(8,0,-1))


def audit(root=ROOT, reference=None):
    root=Path(root); source_audit(root, reference); stage=root/STAGE
    g=read_asset(stage/f'{NAME}.gold_roles.bin')
    m=read_asset(stage/f'{NAME}.runtime_move_masks.bin')
    require(len(g)==len(m)==252,'lobby grid size')
    def cell(x,y): return g[y*18+x] if 0<=x<18 and 0<=y<14 else 0
    for y in range(14):
        for x in range(18):
            expected=sum(d for d,dx,dy in DIRECTIONS if cell(x,y) in (1,5) and cell(x+dx,y+dy) in (1,5))
            require(m[y*18+x]==expected,f'lobby movement mask at {(x,y)}')
    # A graph derived from the runtime masks, not the source reachability graph.
    seen={(5,13),(6,13)}; work=list(seen)
    while work:
        x,y=work.pop()
        for d,dx,dy in DIRECTIONS:
            dest=(x+dx,y+dy)
            if m[y*18+x]&d and dest not in seen:
                seen.add(dest);work.append(dest)
    require(len(seen)==117 and (0,13) not in seen and (14,3) not in seen,'closed ladder or reachable floor drift')
    require(sum(v.bit_count() for v in m)==402,'directed lobby movement count')
    rdir=root/'data/johto_route23_stage'
    raw=read_asset(rdir/'Route23.gold_roles.bin')
    base=read_asset(rdir/'Route23.move_masks.bin')
    candidate=read_asset(stage/'Route23.lobby_candidate_move_masks.bin')
    require(len(raw)==len(base)==len(candidate)==360,'Route23 movement size')
    for i in range(360):
        want=base[i]
        if i in (109,110):
            require(raw[i]==4 and base[i]==0,'frozen pre-activation door mask drift')
            want=4
        elif i in (129,130):
            require(raw[i]==1 and base[i]==7,'frozen pre-activation approach mask drift')
            want|=8
        require(candidate[i]==want,f'Route23 candidate mask at {i}')
    asm=(root/RUNTIME).read_text()
    for suffix,name,size in [('GFX','pokecenter.gold_96tiles.bin',1536),('Metatiles','pokecenter.gold_metatiles.bin',1024),('Blocks',NAME+'.gold.blk',63),('Roles',NAME+'.gold_roles.bin',252),('MoveMasks',NAME+'.runtime_move_masks.bin',252)]:
        label='JohtoIndigoPlateau'+suffix+'384B'
        if suffix=='MoveMasks':
            require(f'INCBIN "data/johto_league_stage/Lobby.live_masks.bin"' in asm,'live lobby mask reference')
            continue
        require(re.search(rf'^{label}::\s*\n\s*INCBIN "{STAGE}/{re.escape(runtime_path(STAGE/name).name)}"$',asm,re.M) is not None and len(read_asset(stage/name))==size,f'{label}: runtime asset mismatch')
    require(body(asm,'JohtoIndigoPlateauPalette384B')==[f'INCLUDE "{STAGE}/pokecenter.gold_palette_map.asm"','ASSERT @ - JohtoIndigoPlateauPalette384B == 96'],'private palette window')
    require('DEF JOHTO_INDIGO_PLATEAU_CANDIDATE_TILESET_384B EQU JOHTO_INDIGO_PLATEAU' in asm and 'ASSERT JOHTO_INDIGO_PLATEAU_CANDIDATE_TILESET_384B == 47' in asm,'proposed tileset index')
    require(body(asm,'JohtoIndigoPlateauRuntimeHeader384B')==instructions('''db JOHTO_INDIGO_PLATEAU_CANDIDATE_TILESET_384B
 db 7, 9
 dw JohtoIndigoPlateauBlocks384B
 dw JohtoIndigoPlateauText384B
 dw JohtoIndigoPlateauScript384B
 db 0
 dw JohtoIndigoPlateauObjects384B
 ASSERT @ - JohtoIndigoPlateauRuntimeHeader384B == 12
 ASSERT BANK(JohtoIndigoPlateauRuntimeHeader384B) == BANK(JohtoIndigoPlateauBlocks384B)'''),'private header mismatch')
    require(body(asm,'JohtoIndigoPlateauObjects384B')==instructions('''db $00
 db 4
 db 13, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR
 db 13, 6, 1, JOHTO_REGISTERED_WARP_SELECTOR
 db 13, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR
 db 3, 14, 0, JOHTO_REGISTERED_WARP_SELECTOR
 db 0
 db 0
 ASSERT @ - JohtoIndigoPlateauObjects384B == 20'''),'private object ordinal mismatch')
    require(body(asm,'JohtoIndigoPlateauCarpet384B')==instructions('''ld e, 0
 ld a, b
 cp 13
 ret nz
 ld a, c
 cp 5
 jr z, .lane
 cp 6
 ret nz
 .lane
 ld a, d
 cp PLAYER_DIR_DOWN
 ret nz
 ld e, 1
 ret'''),'lobby carpet direction or lane')
    require(body(asm,'JohtoRoute23LobbyDoorMode384B')==instructions('''ld e, 0
 ld a, b
 cp 5
 ret nz
 ld a, c
 cp 9
 jr z, .lane
 cp 10
 ret nz
 .lane
 ld a, d
 cp PLAYER_DIR_UP
 ret nz
 ld e, 2
 ret'''),'Route23 door direction or lane')
    require(body(asm,'JohtoIndigoPlateauLand384B')==instructions('''ld e, 1
 ld a, d
 cp PLAYER_DIR_UP
 jr z, .valid
 cp PLAYER_DIR_DOWN
 jr z, .valid
 cp PLAYER_DIR_LEFT
 jr z, .valid
 cp PLAYER_DIR_RIGHT
 ret nz
 .valid
 push hl
 call JohtoIndigoPlateauIndex384B
 jr nc, .done
 push de
 ld de, JohtoIndigoPlateauMoveMasks384B
 add hl, de
 pop de
 ld a, [hl]
 and d
 jr z, .done
 ld e, 0
 .done
 pop hl
 ret'''),'land lookup policy mismatch')
    index=asm.split('JohtoIndigoPlateauIndex384B:',1)[1].split('JohtoIndigoPlateauRoleAt384B::',1)[0]
    require(instructions(index)==instructions('''ld a, b
 cp 14
 jr nc, .bad
 ld a, c
 cp 18
 jr nc, .bad
 push de
 ld l, b
 ld h, 0
 add hl, hl
 ld d, h
 ld e, l
 add hl, hl
 add hl, hl
 add hl, hl
 add hl, de
 ld d, 0
 ld e, c
 add hl, de
 pop de
 scf
 ret
 .bad
 and a
 ret'''),'index bounds or stride mismatch')
    expected=[f'db MAP_REGION_JOHTO, {src}, {i}, MAP_REGION_JOHTO, {dst}' for src,dst in ((LOBBY,ROUTE),(ROUTE,LOBBY)) for i in (0,1)]
    require(body(asm,'JohtoIndigoPlateauWarpRows384B')==expected+['ASSERT @ - JohtoIndigoPlateauWarpRows384B == 4 * 5'],'private reciprocal Warp rows')
    main=(root/'main.asm').read_text()
    section=f'''SECTION "Johto Gold Indigo Plateau lobby candidate 384B", ROMX, BANK[$58]
JohtoIndigoPlateauCandidateStart384B::
INCLUDE "{RUNTIME}"
JohtoIndigoPlateauCandidateEnd384B::
ASSERT JohtoIndigoPlateauCandidateEnd384B - JohtoIndigoPlateauCandidateStart384B <= $1000'''
    require(main.count(section)==1 and main.count('BANK[$58]')==1,'private bank reservation mismatch')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    require(len(ids)==244 and ids.get(214)==93 and ids.get(215)==94,'active slot changed')
    routes=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    require(len(routes)==835,'live Warp count changed')
    # Only the reviewed public files may reference the private resource labels.
    allowed={'data/johto_header_descriptors.asm','data/johto_pilot_runtime_assets.asm','data/johto_pilot_source_resources.asm','data/tileset_headers.asm','engine/johto_pilot_runtime.asm','engine/johto_land_collision_gateway.asm'}
    symbol=re.compile(r'\b(?:JohtoIndigoPlateau\w*384B|JohtoRoute23Lobby\w*384B|JOHTO_INDIGO_PLATEAU_CANDIDATE_TILESET_384B)\b')
    for path in root.rglob('*.asm'):
        if path in (root/RUNTIME,root/'main.asm') or STAGE in path.relative_to(root).parents or str(path.relative_to(root)) in allowed:
            continue
        require(not symbol.search(path.read_text(errors='replace')),f'unreviewed public reference: {path.relative_to(root)}')
    return len(seen)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--reference-root',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'))
    args=p.parse_args()
    if not __debug__:
        p.exit(1,'[FAIL] optimized Python not supported\n')
    try: reached=audit(args.root,args.reference_root)
    except (OSError,ValueError,KeyError,IndexError) as exc: p.exit(1,f'[FAIL] {exc}\n')
    print(f'[PASS] Indigo Plateau active BANK $58 runtime: {reached} reachable cells, 402 directed moves, 4 south Warp rows, 156 active maps; frozen closed-stair masks')

if __name__=='__main__':main()
