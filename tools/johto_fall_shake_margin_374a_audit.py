#!/usr/bin/env python3
"""REF-374A live BG margin gate for Burned Tower / Ice Path fall quakes.

Source-order and 32x32 BG torus checks only. No ROM build, VRAM capture or
phone acceptance. Intentional string mutations prove the checker rejects
missing/misplaced preparation and changed Gold quake pacing.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELD = Path('engine/overworld/field_moves.asm')
BURNED = Path('data/johto_burned_tower/REF348_b1f_runtime.asm')
ICE = Path('data/johto_ice_path_stage/ice_path_b1f_runtime_367k.asm')
VERSION = Path('data/game_version.asm')
CALL = 'callab RockSmashPrepareVerticalMargins373O'


class AuditError(Exception):
    pass


def require(condition: bool, why: str) -> None:
    if not condition:
        raise AuditError(why)


def section(source: str, start: str, end: str) -> str:
    require(source.count(start) == 1 and source.count(end) == 1,
            f'missing or duplicate section marker: {start} / {end}')
    return source.split(start, 1)[1].split(end, 1)[0]


def in_order(code: str, parts: tuple[str, ...], label: str) -> None:
    cursor = 0
    for part in parts:
        pos = code.find(part, cursor)
        require(pos >= 0, f'{label}: action absent or out of order after offset {cursor}: {part}')
        cursor = pos + len(part)


def audit(sources: dict[Path, str]) -> None:
    field, burned, ice, version = (sources[p] for p in (FIELD, BURNED, ICE, VERSION))
    require(any(f'db "{v}"' in version for v in ('REF-374A@', 'REF-374B@', 'REF-374C@', 'REF-374D@', 'REF-374E@', 'REF-374F@', 'REF-374G@', 'REF-374H@', 'REF-374I@', 'REF-374J@', 'REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374U@', 'REF-374V@')), 'development version must be REF-374A/B/C/D/E/F@')
    guard = section(field, 'RockSmashPrepareVerticalMargins373O::',
                    'WantToSmashRockText373A:')
    require(field.count('call RockSmashPrepareVerticalMargins373O') == 1,
            'Rock Smash must retain its one direct guard call')
    in_order(field.split('RockSmashObjectInteraction373A:', 1)[-1].split(
        'RockSmashPrepareVerticalMargins373O::', 1)[0],
        ('call Text3_DrakesDeception', 'call RockSmashPrepareVerticalMargins373O',
         'callba JohtoRockSmashGoldQuake373F'), 'Rock Smash after close')
    for token in ('and $0f', 'and $20', 'wMapViewVRAMPointer',
                  'wRedrawRowOrColumnSrcTiles', 'ld de, -2 * BG_MAP_WIDTH',
                  'ld de, SCREEN_HEIGHT * BG_MAP_WIDTH',
                  'ld a, REDRAW_ROW', 'call DelayFrame', 'jp DelayFrame'):
        require(token in guard, f'live BG row guard lost {token}')
    require(guard.count('call .scheduleGuardRow') == 2,
            'guard must enqueue top and bottom BG row pairs')
    require(not any(x in guard for x in ('rVBK', 'rLCDC', 'vBGMap1',
                'ld [wTileMapBackup2]', 'ld [wBattleAnimRasterMode]')),
            'guard must avoid Window/text/VRAM register side-effects')

    dispatch = section(burned, 'JohtoEnterMapAnimationDispatcher::',
                       'JohtoBurnedTowerFallEntryAnim::')
    require('call JohtoBurnedTowerFallEntryAnim' in dispatch and
            'callba EnterMapAnim' in dispatch,
            'pitfall selector must not replace ordinary ladder/warp entry')
    fall = section(burned, 'JohtoBurnedTowerFallEntryAnim::', '\n.SkyfallOffsets\n')
    require(fall.count(CALL) == 1 and burned.count(CALL) == 1,
            'exactly one player-fall guard, shared by both PIT maps')
    in_order(fall, ('call GBFadeInFromBlack', 'ld c, 16\n    call DelayFrames',
                    '.skyfallLoop', 'ld c, 2', 'call DelayFrames',
                    'dec b\n    jr nz, .skyfallLoop', CALL,
                    'ld a, GSSFX_BURNED_TOWER_STRENGTH',
                    'call PlaySound', 'call JohtoBurnedTowerEarthquake16',
                    'ld c, 32'), 'player land/fade/quake sequence')
    player_quake = burned.split('JohtoBurnedTowerEarthquake16::', 1)[-1]
    for token in ('ld e, 1', 'ld b, 16', 'ld c, 2', 'xor $fe',
                  'ld [hSCY], a'):
        require(token in player_quake, f'player quake cadence changed: {token}')

    stone = section(ice, 'JohtoIcePathB1FCheckStoneDrop369B::', '\n.pitCoords\n')
    require(stone.count(CALL) == 1 and ice.count(CALL) == 1,
            'exactly one boulder-drop guard in the real fall branch')
    in_order(stone, ('call JohtoIcePathB1FHideDropped369B',
                     'ld c, 60\n    call DelayFrames', CALL,
                     'ld a, GSSFX_BURNED_TOWER_STRENGTH',
                     'call PlaySound', 'call JohtoIcePathGoldQuake369M',
                     'ld c, 16\n    call DelayFrames',
                     'jp DisplayTextID'), 'boulder fall feedback sequence')
    quake = section(ice, 'JohtoIcePathGoldQuake369M::',
                    '; Distinguish Gold PIT')
    for token in ('ld b, 16', 'ld c, 2', 'ld e, 2', 'xor $fc',
                  'ld [hSCY], a'):
        require(token in quake, f'boulder quake cadence changed: {token}')
    require('callab JohtoIcePathGoldQuake369M' not in stone,
            'stone quake must remain local, not a duplicate far call')
    # Original Ice Path B2F sprite/Save sync is deliberately separate.
    require('callab JohtoIcePathB2FMahoganySyncLanded369B' in dispatch and
            'call UpdateSprites' not in dispatch,
            'do not resurrect failed REF-369U pre-fade UpdateSprites')

    # DrawMapRow writes TWO rows into the 32x32 torus. A guard must never
    # overlap the visible 18 tile rows at any legitimate even-row origin.
    for origin in range(0, 32, 2):
        visible = {(origin + j) % 32 for j in range(18)}
        for offset in (-2, 18):
            rows = [(origin + offset + j) % 32 for j in range(2)]
            require(not visible.intersection(rows) and rows[0] % 2 == 0,
                    'guard would overwrite a visible or odd BG ring row')


def load() -> dict[Path, str]:
    return {p: (ROOT / p).read_text(encoding='utf-8')
            for p in (FIELD, BURNED, ICE, VERSION)}


def negative_injections(sources: dict[Path, str]) -> int:
    mutations = (
        (BURNED, CALL, 'nop', 'deleted player preparation'),
        (ICE, CALL, 'nop', 'deleted boulder preparation'),
        (BURNED, 'call GBFadeInFromBlack', CALL + '\n    call GBFadeInFromBlack',
         'pre-fade guard inserted'),
        (ICE, 'ld c, 60\n    call DelayFrames', 'ld c, 30\n    call DelayFrames',
         'boulder pre-shake timing changed'),
        (FIELD, 'ld de, -2 * BG_MAP_WIDTH', 'ld de, -1 * BG_MAP_WIDTH',
         'top guard overlaps visible row'),
        (FIELD, 'ld de, SCREEN_HEIGHT * BG_MAP_WIDTH',
         'ld de, (SCREEN_HEIGHT - 1) * BG_MAP_WIDTH',
         'bottom guard overlaps visible row'),
    )
    for path, old, replacement, name in mutations:
        require(old in sources[path], f'negative fixture not found: {name}')
        faulty = dict(sources)
        faulty[path] = faulty[path].replace(old, replacement, 1)
        try:
            audit(faulty)
        except AuditError:
            continue
        raise AuditError(f'negative injection unexpectedly passed: {name}')
    return len(mutations)


def main() -> int:
    try:
        sources = load()
        audit(sources)
        count = negative_injections(sources)
    except AuditError as exc:
        print(f'FAIL REF-374A shake margins: {exc}')
        return 1
    print('PASS: both actual fall-quake paths guard BG margins after fade/pause, before SFX')
    print('PASS: Rock Smash, original Gold quake steps, B2F sprite sync, ordinary warps preserved')
    print(f'PASS: {count} intentional fault injections detected; no ROM build or phone test')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
