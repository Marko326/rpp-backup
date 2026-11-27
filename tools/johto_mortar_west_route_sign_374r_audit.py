#!/usr/bin/env python3
"""REF-374R: Gold west-entrance route + physical-map-change name sign.

Offline source / directed-role graph check, NOT an emulator or a proof that
all visible paths are walkable on device. No ROM is built by this tool.
"""
from __future__ import annotations
import argparse
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAPSIGN = 'engine/overworld/map_name_sign.asm'
CORE = 'engine/johto_pilot_runtime.asm'
OUT = 'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm'
INSIDE = 'data/johto_mount_mortar_stage/REF374N_1f_inside_runtime.asm'
DIR = 'data/johto_mount_mortar_stage/'


def check(root=ROOT, overrides=None):
    root=Path(root)
    overrides=overrides or {}
    def data(rel):return overrides.get(rel, (root/rel).read_bytes())
    def txt(rel):
        o=data(rel)
        return o.decode() if isinstance(o,bytes) else o
    results={}
    def ck(k,condition):results[k]=bool(condition)
    name=txt(MAPSIGN)
    body=name.split('UpdateMapNameSign::',1)[1].split('.CompareNamePointer',1)[0]
    sign_block=body.split('ld a, [wMapNameSignFloor]',1)[-1].split('\n.newLandmark\n',1)[0]
    ck('target-version', any(tag in txt('data/game_version.asm') for tag in ('REF-374R@','REF-374S@','REF-374U@','REF-374V@','REF-374W@', 'REF-374X@', 'REF-374Y@', 'REF-374Z@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376E@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')))
    ck('current-raw-map-change-detected', 'call .GetIdentityKey' in body and 'ld [wMapNameSignLastMap], a' in body)
    ck('popup-only-on-identity-change', 'jr nz, .mapChanged' in body and
       'cp b\n\tjr nz, .newLandmark' in body and 'jp .sameLandmark' in sign_block)
    ident=name.split('\n.GetIdentityKey\n',1)[1].split('\n.legacyIdentityKey\n',1)[0]
    ck('Mt-Mortar-real-map-guard',
       'cp JOHTO_RUNTIME_MAP_HANDLE\n\tjr nz, .legacyIdentityKey' in ident)
    ck('Mt-Mortar-Johto-region-guard',
       'cp MAP_REGION_JOHTO\n\tjr nz, .legacyIdentityKey' in ident)
    ck('outside-is-eligible', 'ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE' in name and
       'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in name)
    ck('inside-is-eligible', 'ld b, MAP_NAME_SIGN_MORTAR_INSIDE' in name and
       'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID' in name)
    ck('keeps-neutral-and-no-duplicate-for-other-maps', '.IsNeutralMap' in body and '.sameLandmark' in body and 'jp .cancel' in name)
    ck('all-three-floor-labels-still-resolve', all(v in name for v in (
        'cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',
        'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',
        'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',
        'ld b, MAP_NAME_SIGN_BASEMENT | 1',
        'ld b, 2', 'ld b, 1')))
    ck('reuses-existing-window-animation', 'call .BuildMapNameSign' in name and 'call .CopyMapNameSignToWindow' in name)
    outside=txt(OUT);inside=txt(INSIDE);core=txt(CORE)
    ck('west-most-Route42-to-outside', 'db 33, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR' in outside)
    ck('west-outside-entrance-to-inside', 'db 21, 11, 0, JOHTO_REGISTERED_WARP_SELECTOR' in outside)
    ck('inside-west-landing-is-down-carpet', 'db 47, 11, 4, JOHTO_REGISTERED_WARP_SELECTOR' in inside)
    ck('west-route-exits-remain-paired', all(x in core for x in (
        'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID, 4, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',
        'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID')))
    ck('normal-FLOOR-remains-passable',
       'and a ; FLOOR\n    jp z, .allowed' in inside and
       'and a ; FLOOR\n    jr z, .pass' in outside)
    # Derive directed dry-walk reachability using the same Gold role data and
    # directional UP_WALL rules. This checks the claimed western 2-cave route
    # without pretending a video-only air wall can be localized by static data.
    outside_roles=data(DIR+'MountMortar1FOutside.gold_roles.bin')
    inside_roles=data(DIR+'MountMortar1FInside.gold_roles.bin')
    def reach(roles,w,h,src):
        def at(x,y):return roles[y*w+x] if 0<=x<w and 0<=y<h else 1
        seen={src};todo=deque([src])
        while todo:
            x,y=todo.popleft()
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                xx,yy=x+dx,y+dy
                val=at(xx,yy)
                # No surfing or unavailable exit: Gold walls/cave/ladder must be
                # exact entries, but two cave objects on this map are enabled.
                if val in (1,2,9):continue
                if at(x,y)==3 and dy<0 or val==3 and dy>0:continue
                if (xx,yy) not in seen:seen.add((xx,yy));todo.append((xx,yy))
        return seen
    ck('outside-map-roles-complete', len(outside_roles)==40*36)
    ck('inside-map-roles-complete', len(inside_roles)==40*54)
    if len(outside_roles)==40*36:
        west=reach(outside_roles,40,36,(3,33))
        ck('Route42-west-mouth-to-inner-mouth-dry-reachable', (11,21) in west)
    else:ck('Route42-west-mouth-to-inner-mouth-dry-reachable', False)
    if len(inside_roles)==40*54:
        lower=reach(inside_roles,40,54,(11,47))
        ck('inner-west-carpet-to-safe-floor', (11,46) in lower and inside_roles[46*40+11]==0)
        ck('inner-west-region-can-reach-four-lower-returns', {(11,47),(29,47),(5,39),(33,41)}<=lower)
    else:
        ck('inner-west-carpet-to-safe-floor',False)
        ck('inner-west-region-can-reach-four-lower-returns',False)
    return results


def verify(root=ROOT,overrides=None):
    results=check(root,overrides)
    failed=[x for x,v in results.items() if not v]
    if failed: raise AssertionError('REF-374R source/Gold check failed: '+', '.join(failed))
    return results

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);a=p.parse_args()
    print(f'PASS REF-374R: {len(verify(a.root))} source/Gold-path checks; not a ROM or real-time collision test')
