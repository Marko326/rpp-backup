#!/usr/bin/env python3
"""REF-374Q: source-level proof of Mt Mortar reverse cave-mouth transitions.

The known REF-374P regression was: a return warped onto a Gold CAVE tile
(x11/29,y21 or x17,y5) and remained standing on the upper lip because the
arrival-step dispatcher explicitly returned without a DOWN step.  Compare
REF-365C Dark Cave, where only the CAVE return cell receives this movement.
This is NOT an emulator/ROM verification.
"""
from __future__ import annotations
import argparse
from pathlib import Path


def chunk(text, first, last):
    if first not in text or last not in text:
        return ""
    return text.split(first, 1)[1].split(last, 1)[0]


def check(root: Path, overrides: dict[str, str] | None = None):
    overrides = overrides or {}
    def read(path):
        return overrides.get(path, (root / path).read_text())
    runtime = read("engine/johto_pilot_runtime.asm")
    inside = read("data/johto_mount_mortar_stage/REF374N_1f_inside_runtime.asm")
    enter = read("home/overworld.asm")
    ver = read("data/game_version.asm")
    arrival = chunk(runtime, "JohtoPilotGateArrivalStep::", "JohtoPilotGateDoorApproachAllowed::")
    if not arrival:  # branches between arrival and later code may differ
        arrival = chunk(runtime, "JohtoPilotGateArrivalStep::", "JohtoPilotGateDoorWarpMatched::")
    fixed = chunk(arrival, "cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID", "cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID")
    warp = chunk(runtime,"JohtoPilotGateDoorWarpMatched::", "JohtoMtMortarDeepDownCarpetGateway374O::")
    ext = chunk(runtime,"JohtoPilotGateExteriorCollisionAllowed::", "JohtoPilotGateCollisionExitAllowed::")
    col = chunk(runtime,"JohtoPilotGateCollisionExitAllowed::", "JohtoDarkCaveDownCarpet349::")
    approach = chunk(inside,"JohtoMtMortarOutsideInternalAheadAllowed374N::", "JohtoMtMortar")
    if len(approach) < 80:
        approach = inside.split("JohtoMtMortarOutsideInternalAheadAllowed374N::",1)[-1]
    rearm = chunk(enter, ".checkCaveCarpetArrival", "\n.noJohtoCarpetArrival")
    def has_all(s,*parts): return all(part in s for part in parts)
    results = {
      'Q-version': ('REF-374Q@' in ver or ('REF-374R@' in ver or ('REF-374S@' in ver or ('REF-374U@' in ver or ('REF-374V@' in ver or ('REF-374W@' in ver or ('REF-374X@' in ver or ('REF-374Y@' in ver or ('REF-374Z@' in ver or ('REF-374@' in ver or ('REF-375N@' in ver or ('REF-375R@' in ver or ('REF-375@' in ver or ('REF-376E@' in ver or 'REF-376K@' in ver or 'REF-376P@' in ver or 'REF-376O@' in ver or 'REF-376@' in ver)))))))))))))),
      'dark-cave-reference-still-present': has_all(arrival,'cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID','cp 17','cp 1','ld e, D_DOWN'),
      'outside-Gold-cave-arrival-positions': has_all(fixed,'cp 17','cp 5','cp 11','cp 29','cp 21','ld e, D_DOWN'),
      'outside-other-arrivals-stand': has_all(fixed,'ret nz','.notMortarOutsideArrival374Q') and not ('ld e, D_DOWN\n    ret\n    cp JOHTO' in fixed),
      'inside-and-deep-arrival-still-stand': has_all(arrival,'cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID','cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID','cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID'),
      'warp-door-region-isolation': has_all(chunk(warp, '.notRoute42Mortar374L', 'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID'), 'ld a, [wCurMap]','cp JOHTO_RUNTIME_MAP_HANDLE','ld a, [wCurRegion]','cp MAP_REGION_JOHTO'),
      'precollide-region-isolation': has_all(ext[:450], 'ld a, [wCurMap]', 'cp JOHTO_RUNTIME_MAP_HANDLE','ld a, [wCurRegion]','cp MAP_REGION_JOHTO'),
      'collision-region-isolation': has_all(col[:450], 'ld a, [wCurMap]', 'cp JOHTO_RUNTIME_MAP_HANDLE','ld a, [wCurRegion]','cp MAP_REGION_JOHTO'),
      'carpet-rearm-on-map-entry': has_all(rearm,'cp JOHTO_UNION_CAVE','cp JOHTO_DARK_CAVE','cp JOHTO_RUNTIME_MAP_HANDLE','cp MAP_REGION_JOHTO','cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID','cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID','cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID','cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jr z,.armJohtoCarpetArrival'),
      'carpet-rearm-uses-known-engine': 'callba IsPlayerStandingOnWarp' in enter,
      'outside-ladder-target-based': has_all(approach,'.ladder374U','cp PLAYER_DIR_DOWN','cp 13','cp 29','cp 7','cp 33','cp 17','jr nz, .ladderBlocked374U','pop bc'),
      'P-stair-immediate-transfer-kept': has_all(warp,'ld e, 2 ; E=2: immediate STEP_ON','ld e, 2 ; E=2: four return/deep ladders'),
      'three-cave-mouths-original': has_all(read('data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm'),'db 21, 11,', 'db 21, 29,','db 5, 17,'),
    }
    roles=(root/'data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin').read_bytes()
    for x,y in [(17,5),(11,21),(29,21)]:
        results[f'Gold-CAVE-{x}-{y}-safe-FLOOR-south'] = roles[40*y+x]==7 and roles[40*(y+1)+x]==0
    for x,y in [(3,33),(17,33),(37,33)]:
        results[f'Gold-exit-carpet-{x}-{y}-blocked-south'] = roles[40*y+x]==6 and roles[40*(y+1)+x]==1
    results['Gold-east-ladder-floor-north'] = roles[40*13+33]==8 and roles[40*12+33]==0
    return results


def verify(root, overrides=None):
    result=check(root,overrides)
    bad=[k for k,v in result.items() if not v]
    if bad: raise AssertionError('REF-374Q rejected: ' + ', '.join(bad))
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=Path('.'))
    args=parser.parse_args()
    tests=verify(args.root)
    print(f"PASS REF-374Q: {len(tests)} checks for cave-mouth arrival, carpets, ladders and Kanto isolation; source-only")
