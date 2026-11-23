#!/usr/bin/env python3
"""REF-374I: source and Gold-role audit of hop->ICE handoff (not a ROM emulator)."""
from __future__ import annotations
import argparse
from pathlib import Path
import re

HOPS = {
    "IcePath1F": (40, 36, [(35, 16, "LEFT"), (35, 16, "DOWN"),
                             (36, 16, "DOWN"), (37, 16, "DOWN")]),
    "IcePathB2FBlackthornSide": (10, 18, [(5, 8, "LEFT")] +
                                 [(x, 8, "DOWN") for x in range(5, 10)]),
}


def audit(root: Path, overrides: dict[str, str | bytes] | None = None) -> list[str]:
    root = Path(root)
    overrides = overrides or {}
    errors: list[str] = []

    def read(rel: str) -> str:
        obj = overrides.get(rel)
        return (root / rel).read_text(encoding='utf-8') if obj is None else (
            obj.decode('utf-8') if isinstance(obj, bytes) else obj)

    def raw(rel: str) -> bytes:
        obj = overrides.get(rel)
        return (root / rel).read_bytes() if obj is None else (
            obj.encode() if isinstance(obj, str) else obj)

    def ck(ok: bool, msg: str) -> None:
        if not ok:
            errors.append(msg)

    anim = read('engine/overworld/player_animations.asm')
    slide = read('engine/johto_ice_path_slide_368f.asm')
    ledge = read('engine/overworld/ledges.asm')
    home = read('home/overworld.asm')
    pre = anim.split('_HandleMidJump:', 1)
    finished = pre[1].split('PlayerJumpingYScreenCoords:', 1)[0] if len(pre) == 2 else ''
    hook = 'callab JohtoIcePathArmAfterLedge374I'
    ck(len(pre) == 2 and finished.count(hook) == 1 and
       'cp $20' in finished and 'cp 0' in finished and
       'ret nz' in finished.split('.finishedJump', 1)[-1].split(hook)[0],
       'post-ledge hook must execute once only after full animation and two simulated steps')
    cleanup = ('res 6, [hl]', 'res 7, [hl]', 'ld [wSimulatedJoypadStatesIndex], a',
               'ld [wSimulatedJoypadStatesEnd], a', 'ld [wSimulatedJoypadStatesEnd + 1], a',
               'ld [wJoyIgnore], a')
    ck(hook in finished and all(t in finished and finished.index(t) < finished.index(hook)
                               for t in cleanup),
       'post-ledge hook must follow jump/script bit and terminal simulated-input cleanup')
    ck(finished.find(hook) > finished.find('call UpdateSprites') > 0,
       'post-ledge handoff must preserve original sprite-shadow completion')
    func = slide.split('JohtoIcePathArmAfterLedge374I::', 1)
    helper = func[1].split('JohtoIcePathInjectSlideInput368F::', 1)[0] if len(func) == 2 else ''
    ck(len(func) == 2 and slide.count('JohtoIcePathArmAfterLedge374I::') == 1 and
       'INCLUDE "engine/johto_ice_path_slide_368f.asm"' in read('main.asm') and
       'SECTION "Johto Ice Path Auto Slide 368F", ROMX' in read('main.asm'),
       'new handoff must be one linked ROMX function, not a ROM0 expansion')
    for guard in ('cp JOHTO_RUNTIME_MAP_HANDLE\n    ret nz',
                  'cp MAP_REGION_JOHTO\n    ret nz',
                  'cp JOHTO_ICE_PATH_1F_LOCAL_ID\n    jr z, .iceLedgeMap',
                  'cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\n    ret nz'):
        ck(guard in helper, 'handoff map/region/floor isolation missing: ' + guard.splitlines()[0])
    ck(helper.count('cp JOHTO_ICE_PATH_') == 2 and
       all(t in helper for t in ('cp PLAYER_DIR_LEFT', 'cp PLAYER_DIR_DOWN',
                                 'cp 2 ; no Surf', 'ld a, [wCurOpponent]', 'ret nz')) and
       not any('cp PLAYER_DIR_' + d in helper for d in ('UP', 'RIGHT')),
       'handoff only supports Gold LEFT/DOWN ledges, non-Surf, non-battle')
    ck(bool(re.search(r'ld a, \[wPlayerMovingDirection\]\s+cp PLAYER_DIR_LEFT\s+jr z, \.headingValid\s+cp PLAYER_DIR_DOWN\s+ret nz', helper)),
       'handoff must use original completed jump direction, never joypad input')
    ck(bool(re.search(r'\.headingValid\s+push af\s+call JohtoIcePathPlayerOnIce368F\s+jr nz, \.notIce\s+pop af\s+ld \[wIcePathSlideHeading\], a\s+ret\s+\.notIce\s+pop af\s+ret', re.sub(r';[^\n]*', '', helper))),
       'only ICE landing can arm; heading must survive farcall bank-A clobber and balanced stack')
    ck(not any(f'ld [{reg}], a' in helper for reg in ('wXCoord', 'wYCoord', 'hJoyHeld',
                                                      'wd730', 'wd736')),
       'handoff must never move player or spoof a new hop / button itself')
    normal = slide.split('JohtoIcePathArmAfterStep368F::', 1)[-1].split('JohtoIcePathArmAfterLedge374I::', 1)[0]
    injected = slide.split('JohtoIcePathInjectSlideInput368F::', 1)[-1].split('JohtoIcePathPlayerOnIce368F::', 1)[0]
    ck(all(t in normal for t in ('bit 7, a ; scripted movement', 'bit 6, a ; jumping',
                                 'ld [wIcePathSlideHeading], a')) and
       all(t in injected for t in ('bit 7, a ; scripts', 'bit 6, a',
                                   'call JohtoIcePathPlayerOnIce368F', 'ld [hJoyHeld], a')),
       'ordinary step and simulated ledge must remain isolated until post-hop rearm')
    ck(('callab JohtoIcePathInjectSlideInput368F' in home or
        ('callab JohtoOverworldInjectSpecialMovement375B' in home and
         'call JohtoIcePathInjectSlideInput368F' in slide)) and
       'call CollisionCheckOnLand' in home and
       'callab JohtoIcePathArmAfterStep368F' in home and
       re.search(r'\.collision\s+(?:callab JohtoMortarWaterfallStop375B\s+)?;[^\n]*\n\s*;[^\n]*\n\s*xor a\s+ld \[wIcePathSlideHeading\], a',home) is not None,
       'forced ICE steps must retain normal collision and disarm on wall/sprite')
    ck(any(f'db "{v}"' in read('data/game_version.asm') for v in ('REF-374I@', 'REF-374J@', 'REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374U@', 'REF-374V@', 'REF-375A@', 'REF-375B@')), 'expected REF-374I/J development version')
    ck('johto_ice_path_ledge_slide_374i_audit.py' in read('tools/validate_current_project.py'),
       'new regression must be included in standard validation entry')
    expected_labels = {
        'IcePath1F': 'JohtoIcePath1FGoldHops368D:',
        'IcePathB2FBlackthornSide': 'JohtoIcePathBlackthornGoldHops368C:'
    }
    for name, (width, height, hops) in HOPS.items():
        label = expected_labels[name]
        section = ledge.split('\n' + label, 1)
        data = section[1].split('db $ff', 1)[0] if len(section) == 2 else ''
        parsed = [(int(x), int(y), d) for x, y, d in
                  re.findall(r'^\s*db (\d+),\s*(\d+),\s*PLAYER_DIR_(LEFT|DOWN)\b',
                             data, re.M)]
        ck(parsed == hops, f'{name}: Gold ledge table and 10 allowed directions must remain exact')
        roles = raw(f'data/johto_ice_path_stage/{name}.roles.bin')
        ck(len(roles) == width * height, f'{name}: Gold role grid length changed')
        if len(roles) != width * height:
            continue
        for x, y, d in hops:
            dx, dy = (-1, 0) if d == 'LEFT' else (0, 1)
            lx, ly = x + 2 * dx, y + 2 * dy
            fx, fy = lx + dx, ly + dy
            ck(0 <= lx < width and 0 <= ly < height and roles[ly*width+lx] == 2,
               f'{name}: Gold post-ledge landing ({lx},{ly}) must remain ICE')
            ck(0 <= fx < width and 0 <= fy < height and roles[fy*width+fx] == 2,
               f'{name}: Gold first glide cell ({fx},{fy}) must remain ICE')
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errs = audit(args.root)
    if errs:
        for err in errs: print('FAIL', err)
        return 1
    print('PASS REF-374I Ice Path 1F / B2F Blackthorn hop-to-ICE handoff: 10 Gold directions')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
