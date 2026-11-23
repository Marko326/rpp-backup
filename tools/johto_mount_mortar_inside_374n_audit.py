#!/usr/bin/env python3
"""REF-374N: safe Gold Mount Mortar 1FInside activation, four reciprocal exits.

Static source/data audit; NOT a ROM build or proof of hardware behavior.
"""
from __future__ import annotations
import argparse, hashlib, json, re
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = 'data/johto_mount_mortar_stage/'
OUTSIDE='JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'
INSIDE='JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID'


def audit(root=ROOT, overrides=None):
    root=Path(root)
    overrides=overrides or {}
    errors=[]
    def ck(ok, label):
        if not ok: errors.append(label)
    def binary(path):
        v=overrides.get(path)
        return (root/path).read_bytes() if v is None else v if isinstance(v, bytes) else v.encode('utf-8')
    def get(path):return binary(path).decode('utf-8')
    v=get('data/game_version.asm')
    core=get('engine/johto_pilot_runtime.asm')
    run=get(DIR+'REF374N_1f_inside_runtime.asm')
    out=get(DIR+'REF374L_1f_outside_runtime.asm')
    source=get('data/johto_pilot_source_resources.asm')
    descriptors=get('data/johto_pilot_runtime_assets.asm')
    slots=get('data/johto_stable_id_slots.asm')
    headers=get('data/johto_header_descriptors.asm')
    ledges=get('engine/overworld/ledges.asm')
    collision=get('engine/johto_land_collision_gateway_272.asm')
    bike=get('home/rom0_relief_349.asm')
    surf=get('engine/johto_violet_field_skills.asm')
    sign=get('engine/overworld/map_name_sign.asm')
    gate=get('tools/johto_warp_field_entry_contracts.json')
    roles=binary(DIR+'MountMortar1FInside.gold_roles.bin')
    blocks=binary(DIR+'MountMortar1FInside.gold.blk')
    gold=json.loads(get(DIR+'REF374K_mortar_gold_contract.json'))['map_ids']['92']
    ck(any(tag in v for tag in ('REF-374N@','REF-374O@', 'REF-374P@', 'REF-374Q@', 'REF-374R@', 'REF-374S@', 'REF-374U@', 'REF-374V@', 'REF-374W@', 'REF-374X@', 'REF-374Y@', 'REF-374Z@')), 'expected version N or O')
    ck(('DEF NUM_JOHTO_ACTIVE_MAPS EQU 74' if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else 'DEF NUM_JOHTO_ACTIVE_MAPS EQU 72') in get('constants/region_map_constants.asm'), 'map count must be 72')
    ck(('ASSERT NUM_JOHTO_ACTIVE_MAPS == 74' if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else 'ASSERT NUM_JOHTO_ACTIVE_MAPS == 72') in slots and ('ASSERT NUM_JOHTO_ACTIVE_MAPS == 74' if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else 'ASSERT NUM_JOHTO_ACTIVE_MAPS == 72') in descriptors,'active map table length assertions')
    row=next(x for x in slots.splitlines() if '; $50-$5f' in x)
    entries=[x.strip() for x in row.split('db',1)[1].split(';',1)[0].split(',')]
    ck(len(entries)==16 and entries[11:13]==['70','71'] and (entries[13:15]==['72','73'] if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else entries[13:15]==['JOHTO_INVALID_ACTIVE_SLOT']*2) and entries[15]=='66', 'stable ids 91/92 must be append slots 70/71; older fixed id95 unchanged')
    ck('JohtoMtMortarInsideRuntimeHeader374N' in headers and 'JohtoMtMortarInsideRuntimeDescriptor374N' in descriptors, 'new header / banked resource descriptor')
    ck('JohtoMtMortarInsideSourceGoldBlocks374N' in source and ('JOHTO_PILOT_SOURCE_COUNT EQU 74' if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else 'JOHTO_PILOT_SOURCE_COUNT EQU 72') in source,'Gold source resource append')
    ck('JohtoMtMortarInsideRuntimeHeader374N::' in run and 'db JOHTO_DARK_CAVE\n    db 27, 20' in run,'1FInside Gold 20x27 header / cave type')
    ck('INCLUDE "'+DIR+'REF374N_1f_inside_runtime.asm"' in get('main.asm'), 'ROMX runtime section missing')
    ck('johto_map_profile 0, 32, MUSIC_DUNGEON2, 0 ; slot71' in core,'must forbid Fly in inside cave')
    ck(len(roles)==40*54 and len(blocks)==20*27 and hashlib.sha256(roles).hexdigest()==gold['gold_roles_sha256'] and hashlib.sha256(blocks).hexdigest()==gold['gold_map_sha256'], 'Gold inside map / roles bytes drift')
    o=out.split('JohtoMtMortarOutsideObjects374L::',1)[1].split('; Role bytes',1)[0]
    i=run.split('JohtoMtMortarInsideObjects374N::',1)[1].split('JohtoMtMortarInsideRoleAt374N::',1)[0]
    def warp_rows(s):
        return [(int(m[1]) if m[1]!='$ff' else 255,int(m[2]) if m[2]!='$ff' else 255,int(m[3])) for m in re.finditer(r'^\s*db\s+(\d+|\$ff),\s*(\d+|\$ff),\s*(\d+),\s*JOHTO_REGISTERED_WARP_SELECTOR',s,re.M)]
    outrows=warp_rows(o);inrows=warp_rows(i)
    ck('db 9 ; preserve all Gold' in o and 'db 6 ; Gold original #1..#6' in i,'Gold ordinal slot count 9/6')
    ck(outrows==[(33,3,2),(33,17,3),(33,37,4), *(([(5,17,0)] if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else [(255,255,0)])),(21,11,0),(21,29,1), *(([(29,17,1)] if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else [(255,255,0)])),(13,7,2),(13,33,3)],'outside Gold indexed route / B1F/2F inert placeholders')
    ck(inrows==[(47,11,4),(47,29,5),(39,5,7),(41,33,8), *(([(19,3,0),(9,9,1)] if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))) else [(255,255,0),(255,255,0)]))],'inside four Gold returns / unported floor sentinels')
    routes=core.split('JohtoRegisteredWarpRoutes::',1)[1].split('JohtoRegisteredWarpRoutesEnd::',1)[0]
    act=[]
    for line in routes.splitlines():
        line=line.partition(';')[0].strip()
        if line.startswith('db MAP_REGION_JOHTO'):
            vs=[v.strip() for v in line[3:].split(',')]
            if OUTSIDE in vs or INSIDE in vs:act.append(tuple(vs))
    expected=[]
    for old,new in [(4,0),(5,1),(7,2),(8,3)]:
        expected.extend([( 'MAP_REGION_JOHTO',OUTSIDE,str(old),'MAP_REGION_JOHTO',INSIDE),('MAP_REGION_JOHTO',INSIDE,str(new),'MAP_REGION_JOHTO',OUTSIDE)])
    for ordinal in range(3):
        expected.append(('MAP_REGION_JOHTO','JOHTO_ROUTE_42_LOCAL_ID',str(ordinal+2),'MAP_REGION_JOHTO',OUTSIDE))
        expected.append(('MAP_REGION_JOHTO',OUTSIDE,str(ordinal),'MAP_REGION_JOHTO','JOHTO_ROUTE_42_LOCAL_ID'))
    if ('REF-374O@' in v or ('REF-374P@' in v or ('REF-374Q@' in v or ('REF-374R@' in v or ('REF-374S@' in v or ('REF-374U@' in v or ('REF-374V@' in v or ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v)))))))))):
        for src,idx,dst in [('JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',3,'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID'),
                            ('JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',0,'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'),
                            ('JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',5,'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID'),
                            ('JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',1,'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID'),
                            ('JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',6,'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID'),
                            ('JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',1,'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'),
                            ('JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',4,'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID'),
                            ('JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',0,'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID')]:
            expected.append(('MAP_REGION_JOHTO',src,str(idx),'MAP_REGION_JOHTO',dst))
    ck(sorted(act)==sorted(expected), 'live routes exactly 3 external and 4 bidirectional internal pairs plus activated deep floors')
    g=json.loads(gate)
    ck(any(q['stable_id']==92 for q in g['new_map_activation_reviews']) and any(q['name']=='REF374N_MOUNT_MORTAR_1F_INNER_FOUR_PAIRS' for q in g['approved_route_groups']),'field/warp audit registration')
    ck('callab JohtoMtMortarOutsideCarpetStand374N' in core and 'callab JohtoMtMortarInsideCarpetStand374N' in core, 'step-in warp versus stand-on exit carpet separation')
    ck(core.count('jp z, JohtoMtMortarInsideDownCarpetGateway374N')==2 and 'callab JohtoMtMortarInsideDownCarpet374N' in core, 'bank-safe interior exit carpet gating (both checks)')
    ck('callab JohtoMtMortarInsideLandDecision374N' in collision and 'callab JohtoMtMortarOutsideInternalAheadAllowed374N' in out, 'inner/outside movement collision guards')
    ck('cp 8 ; LADDER: only Gold #3/#4 return ladders are active.' in run and ('cp 5\n    jr nz, .checkEastLadder' in run and 'cp 33\n    jr nz, .ladderBlocked' in run) if 'REF-374N@' in v else ('cp 3\n    jr nz, .checkUpperLadder' in run and 'cp 9\n    jr nz, .checkWestLadder' in run and 'cp 33\n    jr nz, .ladderBlocked' in run), 'only two Gold active ladder destinations')
    ck(('cp 7 ; CAVE (two Gold inner mouths only)' in out and 'cp 8 ; LADDER (two Gold inner ladders only)' in out) if 'REF-374N@' in v else ('cp 7 ; CAVE including the Gold 2F ascent' in out and 'cp 8 ; LADDER including Gold B1F descent' in out) and 'ret nz ; includes WALL/WATERFALL' in out, 'outside CAVE/LADDER exact gate and waterfall barrier')
    ck('cp 8 ; LADDER: only Gold #3/#4 return ladders are active.' in run, 'Gold ladder collision role remains type 8 after opening deep floors')
    ck('JohtoMtMortarInsideGoldHops374N:' in ledges and 'jp z, .mortarInsideGuard374N' in ledges and 'jr z, .mortarInside374N' in ledges,'shared ledge handler and precise simulated landing guard')
    table=ledges.split('JohtoMtMortarInsideGoldHops374N:',1)[1].split('db $ff',1)[0]
    actual=[(int(x),int(y),d) for x,y,d in re.findall(r'\bdb\s+(\d+),\s*(\d+),\s*(PLAYER_DIR_(?:LEFT|RIGHT|DOWN))',table)]
    direction={4:[('PLAYER_DIR_DOWN',0,1)],5:[('PLAYER_DIR_LEFT',-1,0)],10:[('PLAYER_DIR_RIGHT',1,0)],11:[('PLAYER_DIR_DOWN',0,1),('PLAYER_DIR_LEFT',-1,0)],12:[('PLAYER_DIR_DOWN',0,1),('PLAYER_DIR_RIGHT',1,0)]}
    exp=[]
    for y in range(54):
        for x in range(40):
            for name,dx,dy in direction.get(roles[y*40+x],[]):
                nx,ny=x+2*dx,y+2*dy
                if 0<=nx<40 and 0<=ny<54 and roles[ny*40+nx]!=1:exp.append((x,y,name))
    ck(len(exp)==57 and sorted(actual)==sorted(exp), 'all Gold directed hops and exactly guarded two-cell landings')
    ck('callab JohtoMtMortarInsideBikeFloor374N' in bike and 'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID' in surf,'bike/Surf explicitly isolated to Gold roles')
    ck(('cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FInside' if ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v))) else 'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FOutside') in sign, 'native Mt.Mortar 1F Inside resolver must match supported name identity')
    ck(('JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID' in get('engine/johto_escape_374g.asm') if ('REF-374W@' in v or ('REF-374X@' in v or ('REF-374Y@' in v or 'REF-374Z@' in v))) else 'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID' not in get('engine/johto_escape_374g.asm')), 'no unvalidated Dig/escape exit unless source-anchored in 374W')
    ck('cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in get('color/vblank.asm') and 'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID' not in get('color/vblank.asm'), 'water animation must stay outside only: inside has no water')
    # Four interior portals are Gold dry-reachable and through them each can
    # reach a valid outside Route42 exit, even when Outside's upper pockets
    # lack direct ground paths to the Route42 carpets.
    land={0,3,6,8}
    carpet={(11,47),(29,47),(5,39),(33,41)}
    reach=set([next(iter(carpet))]); todo=list(reach)
    while todo:
        x,y=todo.pop()
        for xx,yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if (xx,yy) not in reach and 0<=xx<40 and 0<=yy<54 and roles[yy*40+xx] in land:
                reach.add((xx,yy));todo.append((xx,yy))
    ck(carpet <= reach and len(reach)>800,'four inside ports share traversable Gold dry core')
    ck(all(roles[y*40+x]==r for x,y,r in [(11,47,6),(29,47,6),(5,39,8),(33,41,8),(3,19,8),(9,9,8)]), 'all six Gold interior warp collision roles intact')
    return errors


def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);args=p.parse_args()
    errors=audit(args.root)
    if errors:
        for s in errors:print('FAIL',s)
        raise SystemExit(1)
    print('PASS REF-374N: inside Gold 1F, 4 reciprocal links, 2 sealed stairs, 57 hops, all field/warp guards (static only)')
if __name__=='__main__':main()
