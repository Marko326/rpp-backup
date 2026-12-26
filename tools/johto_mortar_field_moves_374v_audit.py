#!/usr/bin/env python3
"""REF-374V: exact Gold cave boulders, Strength/Fog gates, cave Surf paths.

This is a SOURCE audit, not an RGBDS build or mobile playthrough.  Independent
Gold map-source and quadrant role files are required when --gold is supplied.
"""
from __future__ import annotations
try:
    from .rpp_version import version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import version_at_least
import argparse
import os
from pathlib import Path
import re

BOULDERS = (
    ('MountMortar1FInside', 'mount_mortar_1f_inside_runtime.asm',
     'JohtoMtMortarInsideObjects374N', 21, 43, 40, 54),
    ('MountMortarB1F', 'mount_mortar_deep_floors_runtime.asm',
     'JohtoMtMortarB1FObjects374O', 9, 10, 40, 36),
)
STAGE = 'data/johto_mount_mortar_stage/'


def audit(root: Path, gold: Path | None = None, overrides: dict[str, str] | None = None) -> list[str]:
    overrides = overrides or {}
    def get(name: str) -> str:
        return overrides.get(name, (root/name).read_text(encoding='utf-8'))
    errors: list[str] = []
    def check(cond: bool, desc: str) -> None:
        if not cond: errors.append(desc)
    check(version_at_least(get('data/game_version.asm'), 'REF-374V'), 'version must be REF-374V@')
    for name, filename, label, x, y, width, height in BOULDERS:
        src = get(STAGE+filename)
        block = src.split(label+'::', 1)
        check(len(block)==2, name+' object table missing')
        if len(block)!=2: continue
        obj = block[1].split('\n; In:',1)[0].split('JohtoMtMortarInsideRoleAt374N::',1)[0]
        boulders = re.findall(
            r'(?m)^\s*object SPRITE_BOULDER,\s*(\d+),\s*(\d+),\s*STAY,\s*BOULDER_MOVEMENT_BYTE_2,\s*\$1\s*$', obj)
        check(boulders==[(str(x),str(y))], name+' exact live Strength object / no extras')
        check(re.search(r'(?m)^\s*db 1 ; Gold MountMortar', obj) is not None,
              name+' runtime sprite count must be exactly one')
        roles=(root/STAGE/(name+'.gold_roles.bin')).read_bytes()
        check(len(roles)==width*height and roles[y*width+x]==0,
              name+' boulder must stand on original FLOOR')
        if gold:
            reference=(gold/'maps'/(name+'.asm')).read_text()
            expected=re.findall(r'(?m)^\s*object_event\s+(\d+),\s+(\d+),\s+SPRITE_BOULDER,\s+SPRITEMOVEDATA_STRENGTH_BOULDER', reference)
            check(expected==[(str(x),str(y))], name+' original Gold Strength boulder mismatch')
            # Never rewrite original Gold geography to fit the new objects.
            from johto_gold_door_audit import GoldCollisionIndex
            cells=GoldCollisionIndex(gold).cells(name)
            check(len(roles)==width*height and all(
                roles[v['y']*width+v['x']]== {'FLOOR':0,'WALL':1,'WATER':2,'UP_WALL':3,
                'HOP_DOWN':4,'HOP_LEFT':5,'WARP_CARPET_DOWN':6,'CAVE':7,
                'LADDER':8,'WATERFALL':9,'HOP_RIGHT':10,
                'HOP_DOWN_LEFT':11,'HOP_DOWN_RIGHT':12}.get(v['role'],255)
                for v in cells.values()), name+' Gold role bytes changed')

    player=get('engine/overworld/player_state.asm')
    block=player.split('CheckForCollisionWhenPushingBoulder:',1)[1].split('CheckForCollisionWhenPushingBoulderLegacy:',1)[0]
    if 'jpab JohtoCaveStrengthPushDispatch376M' in block:
        block=get(STAGE+'mount_mortar_1f_inside_runtime.asm').split('JohtoCaveStrengthPushDispatch376M::',1)[-1]
    check(all(s in block for s in (
        'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',
        'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',
        'callab JohtoMtMortarStrengthCheckPush374V',
        'cp JOHTO_ICE_PATH_B1F_LOCAL_ID',
        'callab JohtoBurnedTowerB1FCheckForCollisionWhenPushingBoulder',
        'callab JohtoIcePathB1FCheckPush369B')),
        'ROM0 Strength boulder dispatcher must scope exactly Mount Mortar; protect other caves')
    inside=get(STAGE+'mount_mortar_1f_inside_runtime.asm')
    push=inside.split('JohtoMtMortarStrengthCheckPush374V::',1)
    check(len(push)==2, 'Strength helper missing')
    if len(push)==2:
        push=push[1]
        requirements=(
            'predef GetTileTwoStepsInFrontOfPlayer', 'ld b, d', 'ld c, e',
            'bit 0, a', 'bit 1, a', 'bit 2, a', 'bit 3, a',
            '.down\n    inc b', '.up\n    dec b',
            '.left\n    dec c', '.right\n    inc c',
            'call JohtoMtMortarInsideRoleAt374N',
            'ld d, b\n    ld e, c\n    callab JohtoMtMortarB1FPushFloor374V',
            'ld a, e', 'and a', 'callba CheckForBoulderCollisionWithSprites',
            'jr c, .blocked', 'ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a',
            'ld a, $ff',
        )
        check(all(t in push for t in requirements),
              'Gold push target must use 2nd cell / role FLOOR / sprite collision / carry ABI')
    deep=get(STAGE+'mount_mortar_deep_floors_runtime.asm')
    b1f=deep.split('JohtoMtMortarB1FPushFloor374V::',1)
    check(len(b1f)==2 and all(t in b1f[-1] for t in (
        'ld b, d', 'ld c, e', 'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',
        'call JohtoMtMortarDeepRoleAt374O', 'ld e, 1', 'ld e, 0')), 'B1F bank-safe E return / role FLOOR')
    badges=get('engine/johto_dark_cave_stage2.asm')
    strength=badges.split('JohtoStrengthBadgeAllowed374V::',1)
    check(len(strength)==2 and all(t in strength[1] for t in (
        'cp JOHTO_RUNTIME_MAP_HANDLE', 'cp MAP_REGION_JOHTO',
        'ld a, [wObtainedJohtoBadges]', 'bit 2, a ; Plain Badge',
        'ld a, [wObtainedKantoBadges]', 'bit 3, a ; Rainbow Badge',
        'scf', 'ret')), 'Plain Badge / legacy Rainbow Strength eligibility')
    check('ld bc,.Return' in get('home.asm')
          and 'ld b, BANK(\\1)' in get('macros/asm_macros.asm'),
          'Bank switch ABI: farcall overwrites BC, so destination must travel in DE')
    check('callab JohtoStrengthBadgeAllowed374V' in get('engine/menu/start_sub_menus.asm')
          and 'callab JohtoStrengthBadgeAllowed374V' in get('engine/overworld/field_moves.asm'),
          'Both START and facing-boulder A-button must enforce same Strength badge')
    surf=badges.split('JohtoSurfBadgeAllowed349::',1)[1].split('; Field Flash eligibility',1)[0]
    check(all(t in surf for t in ('cp JOHTO_UNION_CAVE','cp JOHTO_DARK_CAVE',
          'cp MAP_REGION_JOHTO','bit 3, a ; Fog Badge', 'bit 4, a ; Soul Badge')),
          'Gold Fog cave badge with Soul fallback / map and tileset guards')
    check('cp 2 ; WATER: only while surfing' in get(STAGE+'mount_mortar_1f_outside_runtime.asm')
          or 'cp 2 ; WATER: only while Surf is active' in get(STAGE+'mount_mortar_1f_outside_runtime.asm'),
          'Mt Mortar surf-only WATER guard retained')
    outside=get(STAGE+'mount_mortar_1f_outside_runtime.asm')
    if version_at_least(get('data/game_version.asm'), 'REF-375B'):
        check('ret nz ; ordinary WATERFALL stays blocked here' in outside and
              'cp JOHTO_MORTAR_WATERFALL_MOVING' in outside and
              'callab JohtoMortarWaterfallTarget375B' in get('engine/overworld/field_moves.asm'),
              'Waterfall must be blocked unless authorized upward movement')
    else:
        check('ret nz ; includes WALL/WATERFALL' in outside,
              'unimplemented Waterfall must remain blocked')
    if gold:
        from johto_surf_coverage_audit import audit as surf_audit
        try:
            inventory=surf_audit(root,gold,set())
            cave_names={r['map']:r['status'] for r in inventory['rows']}
            for name in ('DarkCaveVioletEntrance','DarkCaveBlackthornEntrance',
                         'MountMortar1FOutside','MountMortar2FInside','MountMortarB1F'):
                check(cave_names.get(name)=='REGISTERED',name+' active Surf registration')
            check(cave_names.get('MountMortar1FInside')=='NO_WATER',
                  'Gold inner 1F must not pretend to have Surf')
        except (ValueError,OSError,KeyError) as exc:
            errors.append('Gold Surf active inventory invalid: '+str(exc))
    return errors


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--gold',type=Path,default=Path(os.environ['GOLD_SOURCE_ROOT'])
                        if os.environ.get('GOLD_SOURCE_ROOT') else None)
    args=parser.parse_args()
    problems=audit(args.root.resolve(),args.gold.resolve() if args.gold else None)
    if problems:
        for issue in problems:print('FAIL:',issue)
        return 1
    print('PASS REF-374V: two Gold Strength rocks, exact push/direction/occupancy,'
          ' Plain/Fog field badge gates, five existing cave Surf contracts (static only)')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
