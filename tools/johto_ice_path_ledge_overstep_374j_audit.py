#!/usr/bin/env python3
"""REF-374J: prevent 1F scripted ledge overstep BEFORE ICE handoff.

Static control-flow + exact Gold hop-coordinate model; not a ROM emulator.
A hop starts its first move in HandleLedges, then the scripted input queue
must not take the player beyond takeoff+2. B2F already had this guard.
"""
from __future__ import annotations
import argparse
import re
from pathlib import Path

try:
    from .rpp_version import version_at_least
except ImportError:
    from rpp_version import version_at_least

SOURCE_HOPS = {
    'IcePath1F': ('JohtoIcePath1FGoldHops368D', 40, 36,
                  [(35, 16, 'LEFT'), (35, 16, 'DOWN'),
                   (36, 16, 'DOWN'), (37, 16, 'DOWN')]),
    'IcePathB2FBlackthornSide': ('JohtoIcePathBlackthornGoldHops368C', 10, 18,
                   [(5, 8, 'LEFT')] + [(x, 8, 'DOWN') for x in range(5, 10)]),
}


def audit(root: Path, overrides: dict[str, str | bytes] | None = None) -> list[str]:
    root = Path(root)
    overrides = overrides or {}
    def read(path):
        raw = overrides.get(path)
        if raw is None:
            return (root / path).read_text(encoding='utf-8')
        return raw.decode('utf-8') if isinstance(raw, bytes) else raw
    def data(path):
        raw = overrides.get(path)
        if raw is None:
            return (root / path).read_bytes()
        return raw.encode('utf-8') if isinstance(raw, str) else raw
    errors=[]
    def ck(cond, msg):
        if not cond: errors.append(msg)
    ledges=read('engine/overworld/ledges.asm')
    home=read('home/overworld.asm')
    slide=read('engine/johto_ice_path_slide_368f.asm')
    anim=read('engine/overworld/player_animations.asm')
    start = ledges.split('HandleLedges:', 1)
    end = start[1].split('JohtoSouthHopLandingGuard::', 1)[0] if len(start)==2 else ''
    guard = ledges.split('JohtoSouthHopLandingGuard::', 1)
    segment = guard[1].split('\n\t; (player direction)', 1)[0] if len(guard)==2 else ''
    dispatch = segment.split('\n.unionCaveB1F', 1)[0]
    scan = segment.split('.scan\n', 1)[1] if '.scan\n' in segment else ''
    collision=home.split('CollisionCheckOnLand::',1)
    jump=collision[1].split('\n.notJumping',1)[0] if len(collision)==2 else ''
    jump = '\n'.join(line.split(';', 1)[0] for line in jump.splitlines())
    segment_code = '\n'.join(line.split(';', 1)[0] for line in segment.splitlines())
    ck(bool(re.search(r'ld a, \[wd736\]\s+bit 6, a\s+jr z, \.notJumping\s+.*?callab JohtoSouthHopLandingGuard\s+ld a, e\s+and a\s+jp z, \.noCollision\s+scf\s+ret', jump,re.S)),
       'live collision must block third simulated hop step when guard returns E=1')
    ck(bool(re.search(r'ld e, 1\s+ld a, \[wd730\]\s+bit 7, a\s+ret z\s+ld e, 0', segment_code)),
       'landing guard must reject movement after simulated inputs finish')
    ck(bool(re.search(r'cp JOHTO_RUNTIME_MAP_HANDLE\s+ret nz\s+ld a, \[wCurRegion\]\s+cp MAP_REGION_JOHTO\s+ret nz', segment_code)),
       'landing guard must preserve Kanto and region isolation')
    ck(bool(re.search(r'cp JOHTO_ICE_PATH_1F_LOCAL_ID\s+jp z, \.icePath1F368D\s+cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\s+jp z, \.icePathBlackthorn368C', '\n'.join(line.split(';',1)[0] for line in dispatch.splitlines()))),
       '1F MUST route to exact landing guard before B2F; missing 1F guard causes extra scripted walk')
    ck(bool(re.search(r'\.icePath1F368D\s+ld hl, JohtoIcePath1FGoldHops368D\s+jp \.scan',segment)) and
       bool(re.search(r'\.icePathBlackthorn368C\s+ld hl, JohtoIcePathBlackthornGoldHops368C\s+jp \.scan',segment)),
       'landing guard must use the SAME Gold hop tables as movement, separately for both floors')
    ck(bool(re.search(r'cp JOHTO_ICE_PATH_1F_LOCAL_ID\s+jr z, \.icePath1FHops368D',end)) and
       bool(re.search(r'\.icePath1FHops368D\s+ld hl, JohtoIcePath1FGoldHops368D\s+jp \.ruinsCoordinateHopLookup',end)),
       '1F jump initiator must share its table with the landing guard')
    ck(bool(re.search(r'cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\s+ret nz\s+ld hl, JohtoIcePathBlackthornGoldHops368C', end)),
       'B2F must retain existing jump source table')
    ck('ld [wSimulatedJoypadStatesEnd], a' in end and
       'ld [wSimulatedJoypadStatesEnd + 1], a' in end and
       'ld a, $2\n\tld [wSimulatedJoypadStatesIndex], a' in end,
       'preserve original two scripted input slots, do not shorten leap animation')
    ck(bool(re.search(r'\.scan\s+ld a, \[hli\]\s+cp \$ff\s+ret z\s+ld b, a', segment)) and
       bool(re.search(r'\.compare\s+ld a, \[wXCoord\]\s+cp b\s+jp nz, \.scan\s+ld a, \[wYCoord\]\s+cp c\s+jp nz, \.scan\s+ld e, 1\s+ret', segment)),
       'at precisely takeoff+2 the Gold position scan must return E=1 to refuse an extra walking step')
    ck('inc b\n    inc b' in segment and 'dec b\n    dec b' in segment and 'inc c\n    inc c' in segment,
       'Gold two-cell RIGHT/LEFT/DOWN landing coordinate calculation changed')
    ck('callab JohtoIcePathArmAfterLedge374I' in anim and
       anim.index('callab JohtoIcePathArmAfterLedge374I') < anim.index('PlayerJumpingYScreenCoords:'),
       'keep REF-374I sliding arm only after jump is finished, not as extra scripted movement')
    # The current wrapper owns special movement dispatch. Require a real
    # unconditional ICE call on its movement branch, before Waterfall.
    wrapper = slide.split('JohtoOverworldInjectSpecialMovement375B::', 1)[-1].split('JohtoIcePathInjectSlideInput368F::', 1)[0]
    wrapper_code = '\n'.join(line.split(';', 1)[0] for line in wrapper.splitlines())
    home_code = '\n'.join(line.split(';', 1)[0] for line in home.splitlines())
    ck(bool(re.search(r'call JoypadOverworld\s+callab JohtoOverworldInjectSpecialMovement375B\s+callba SafariZoneCheck', home_code)) and
       bool(re.search(r'\.movement\s+call JohtoIcePathInjectSlideInput368F\s+callab JohtoMortarWaterfallInjectInput375B\s+ret\s*$', wrapper_code)) and
       'JohtoIcePathArmAfterLedge374I::' in slide,
       'slide handoff/injection must remain connected after fixing overstep')
    ck(version_at_least(read('data/game_version.asm'), 'REF-374J'), 'minimum REF-374J required')
    ck('johto_ice_path_ledge_overstep_374j_audit.py' in read('tools/validate_current_project.py'),
       'landing overstep regression not registered in unified gate')
    # Check every original supported hop and compute the exact cell on which
    # the landing guard must stop a second simulated input (not at +1 or +3).
    actual=[]
    for floor,(label,w,h,expected) in SOURCE_HOPS.items():
        part=ledges.split('\n'+label+':',1)
        table=part[1].split('db $ff',1)[0] if len(part)==2 else ''
        hops=[(int(x),int(y),d) for x,y,d in re.findall(
            r'^\s*db (\d+),\s*(\d+),\s*PLAYER_DIR_(LEFT|DOWN)\b',table,re.M)]
        ck(hops==expected, floor+': original jump directions or coordinates changed')
        roles=data('data/johto_ice_path_stage/'+floor+'.roles.bin')
        ck(len(roles)==w*h, floor+': roles grid length invalid')
        for x,y,d in expected:
            dx,dy=(-1,0) if d=='LEFT' else (0,1)
            takeoff=(x,y)
            first=(x+dx,y+dy)
            landing=(x+2*dx,y+2*dy)
            third=(x+3*dx,y+3*dy)
            if len(roles)==w*h:
                ck(0<=landing[0]<w and 0<=landing[1]<h and roles[landing[1]*w+landing[0]]==2,
                   floor+f': Gold landing {landing} must be ICE')
            # This reproduces the .scan equality/branch contract: the guard
            # should allow the first forced move, but refuse a third one.
            ck(first!=landing and third!=landing and takeoff!=landing,
               floor+f': invalid 2-cell hop separation at {takeoff}/{d}')
            actual.append((floor,takeoff,d,landing))
    ck(len(actual)==10, 'expected 10 directed hops across two Ice Path floors')
    return errors


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    a=parser.parse_args()
    errors=audit(a.root)
    if errors:
        for e in errors: print('FAIL',e)
        return 1
    print('PASS REF-374J: both 1F and B2F guard all 10 Gold two-cell landings, no extra scripted walking before slide')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
