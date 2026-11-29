#!/usr/bin/env python3
"""REF-375N optional Flash entry prompt source audit (NOT a ROM execution test)."""
from __future__ import annotations
try:
    from .rpp_version import version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import version_at_least
import argparse
import re
from pathlib import Path

FILES = (
    'engine/johto_pilot_runtime.asm',
    'engine/johto_dark_cave_stage2.asm',
    'home/overworld.asm',
    'engine/menu/start_sub_menus.asm',
    'data/game_version.asm',
    'engine/overworld/map_name_sign.asm',
    'wram.asm',
    'constants/music_constants.asm',
    'crysaudio/rbsfx.asm',
    'crysaudio/sfx.asm',
    'home/fade.asm',
    'color/vblank.asm',
)
JOHTO = (
    'JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID',
    'JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID',
    'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
    'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',
    'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',
    'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',
)


def audit(root: Path, overrides: dict[str, str] | None = None) -> list[str]:
    overrides = overrides or {}
    src = {p: overrides.get(p, (root / p).read_text()) for p in FILES}
    errs: list[str] = []
    def gate(ok: bool, why: str) -> None:
        if not ok:
            errs.append(why)

    runtime, cave, home, menu, version, sign, wram = (src[p] for p in FILES[:7])
    sfx_ids, sfx_pointers, sfx_data, fade = (src[p] for p in FILES[7:11])
    cgb_vblank = src[FILES[11]]
    entry = cave.split('TryAutoFlashBeforeMapPalette375N::', 1)[-1].split('; Field Flash eligibility shared', 1)[0]
    prepare = entry.split('GetFlashCaveGroup375N::', 1)[0]
    group = entry.split('GetFlashCaveGroup375N::', 1)[-1].split('FindFlashPartyMonIndex375N::', 1)[0]
    scan = entry.split('FindFlashPartyMonIndex375N::', 1)[-1].split('JohtoFlashEntryPrompt375N::', 1)[0]
    prompt = entry.split('JohtoFlashEntryPrompt375N::', 1)[-1]
    bridge = runtime.split('JohtoPilotSyncMapIdentity::',1)[-1].split('; Resolve a warp target',1)[0]
    load = home.split('LoadMapData::',1)[-1].split('; HAX: Padding',1)[0]
    header = home.split('LoadMapHeader::',1)[-1].split('; function to',1)[0]
    normal = sign.split('UpdateMapNameSign::',1)[-1].split('A raw map change',1)[0]
    early = sign.split('PrimeMapNameSignForWarpPad::',1)[-1].split('UpdateMapNameSign::',1)[0]
    frame = home.split('OverworldLoopLessDelay::',1)[-1].split('call JoypadOverworld',1)[0]

    gate(version_at_least(version, 'REF-375'), 'unsupported Flash contract version')
    gate('callab TryAutoFlashBeforeMapPalette375N' in bridge and
         bridge.count('callab TryAutoFlashBeforeMapPalette375N') == 1,
         'both physical regions must prepare through one early map-header hook')
    gate('callab JohtoPilotSyncMapIdentity' in header and
         'call LoadMapHeader' in load and 'call RunPaletteCommand' in load and
         load.index('call LoadMapHeader') < load.index('call RunPaletteCommand'),
         'map identity and pending state must precede cave palette loading')
    gate('ld [wFlashCaveVisitState], a ; an outdoor/other map ends this cave visit' in prepare and
         'and $3f' in prepare and 'cp b' in prepare and 'ret z' in prepare,
         'six-bit same-cave visit guard, transient handoff mask and outdoor reset absent')
    gate('ld [wFlashCaveVisitState], a ; no prompt unless all gates succeed' in prepare and
         'set 7, [hl]' in prepare and 'call FindFlashPartyMonIndex375N' in prepare and
         'ld [wMapPalOffset]' not in prepare,
         'map header must schedule a prompt, NOT directly illuminate')
    gate('cp 12 ; unlit Gold Johto cave BG' in prepare and
         'cp 6 ; original Rock Tunnel unlit palette' in prepare and
         'ld a, [wObtainedKantoBadges]\n    bit 0, a ; Boulder Badge' in prepare and
         'wObtainedJohtoBadges' not in prepare,
         'Kanto badge / Johto badge-free automatic prompt conditions changed')
    # Check the actual branch sequence, not merely the presence of its operands.
    # Strip comments so an obsolete annotation cannot satisfy the contract.
    def instructions(text: str) -> list[str]:
        return [line for raw in text.splitlines()
                if (line := raw.split(';', 1)[0].strip())]
    expected_prepare = [
        'call GetFlashCaveGroup375N', 'and a', 'jr nz, .inside',
        'ld [wFlashCaveVisitState], a', 'ret', '.inside', 'ld b, a',
        'ld a, [wFlashCaveVisitState]', 'and $3f', 'cp b', 'ret z',
        'ld a, b', 'ld [wFlashCaveVisitState], a', 'cp 1', 'jr z, .kanto',
        'ld a, [wMapPalOffset]', 'cp 12', 'ret nz', 'jr .party',
        '.kanto', 'ld a, [wMapPalOffset]', 'cp 6', 'ret nz',
        'ld a, [wObtainedKantoBadges]', 'bit 0, a', 'ret z', '.party',
        'call FindFlashPartyMonIndex375N', 'ret nc',
        'ld hl, wFlashCaveVisitState', 'set 7, [hl]', 'ret',
    ]
    gate(instructions(prepare) == expected_prepare,
         'actual Flash entry control flow must retain the region-specific gates and pending latch')
    for ident in JOHTO:
        gate('cp ' + ident in group, 'missing Gold cave ID ' + ident)
    for ident in ('ROCK_TUNNEL_1', 'ROCK_TUNNEL_2'):
        gate('cp ' + ident in group, 'missing Rock Tunnel cave ID ' + ident)
    gate('ld a, 2' in group and 'ld a, 3' in group and 'ld a, 1' in group,
         'separate dark-cave families must retain distinct visit state')
    gate('ld a, [wPartyCount]' in scan and 'cp PARTY_LENGTH + 1' in scan and
         'ld hl, wPartyMon1Moves' in scan and 'ld c, NUM_MOVES' in scan and
         'cp FLASH' in scan and 'dec c' in scan and
         'ld de, wPartyMon2 - wPartyMon1 - NUM_MOVES' in scan and
         'sub b' in scan and 'scf' in scan and
         'ld [wWhichPokemon]' not in scan,
         'first real Flash Pokemon scan and party-menu isolation missing')
    gate('bit 7, a' in prompt and 'res 7, a' in prompt and
         'callab Text2_EnterTheText' in prompt and
         'call PrintTextAndYesNoChoice' in prompt and
         'jr nz, .close' in prompt and 'jr nc, .close ; party may have changed: fail closed' in prompt,
         'pending state must be consumed before the Yes/No text lifecycle')
    gate('call FindFlashPartyMonIndex375N' in prompt and
         'call GetPartyMonName' in prompt and
         'ld hl, wPartyMonNicks' in prompt and
         'TX_RAM wcd6d' in prompt and
         'text " used"' in prompt and 'line "Flash!@@"' in prompt,
         'dynamic Pokemon nickname and used-Flash text missing')
    # Only the affirmative arm gets Gold's SFX and full white-out / white-in.
    # The order here is a source-level boundary: dark -> sound -> white -> lit -> reveal.
    gold_seq = (
        'jr nz, .close', 'ld hl, .used', 'call PrintText',
        'call WaitForSoundToFinish', 'ld a, GSSFX_FLASH',
        'call PlaySound', 'call WaitForSoundToFinish',
        'call GBFadeOutToWhite', 'ld [wMapPalOffset], a',
        'call RunPaletteCommand', 'call GBFadeInFromWhite', '.close',
    )
    cursor = -1
    for code in gold_seq:
        pos = prompt.find(code, cursor + 1)
        gate(pos >= 0, 'Gold Flash order missing or changed at ' + code)
        if pos >= 0:
            cursor = pos
    gate('call LoadGBPal' not in prompt.split('JohtoFlashEntryPrompt375N::', 1)[-1].split('.question', 1)[0],
         'do not abruptly restore normal palette before the Gold white-in animation')
    gate('GBFadeOutToWhite::' in fade and 'GBFadeInFromWhite::' in fade and
         'callab DoorwayFadePreparePalette' in fade,
         'reuse the validated palette fade hooks, including existing CGB pathway')
    gate('const GSSFX_FLASH' in sfx_ids and
         sfx_ids.index('const GSSFX_BURNED_TOWER_STRENGTH') < sfx_ids.index('const GSSFX_FLASH'),
         'append the new Flash SFX ID without renumbering existing music/SFX IDs')
    gate('dbw BANK(Sfx_RPPGoldFlash), Sfx_RPPGoldFlash' in sfx_pointers,
         'Flash SFX missing from the existing audio bridge pointer table')
    flash_data = sfx_data.split('Sfx_RPPGoldFlash_Ch5:', 1)[-1]
    expected_sfx = [
        'dutycycle $1', 'soundinput $ef',
        'sound $01, $40, $07e8', 'sound $01, $60, $07e8',
        'sound $02, $80, $07e8', 'sound $05, $a0, $07e8',
        'sound $06, $a0, $07e8', 'sound $07, $80, $07e8',
        'sound $08, $60, $07e8', 'sound $09, $30, $07e8',
        'sound $0f, $12, $07e8', 'soundinput $08', 'endchannel',
    ]
    seq = [line.strip().split(' ;', 1)[0] for line in flash_data.splitlines()
           if line.strip() and not line.lstrip().startswith(';')]
    gate(seq[:len(expected_sfx)] == expected_sfx,
         'Flash pulse/sweep notes must match Gold 1.01 source exactly')
    gate('Sfx_RPPGoldFlash:\n    dbw $04, Sfx_RPPGoldFlash_Ch5' in sfx_data,
         'Gen-II Flash must use the pulse channel 5 header')
    gate('call ManualTextScroll' not in prompt and
         'call PrintText\n    ; PrintText returns' in prompt and
         0 <= prompt.find('call PrintText', prompt.find('ld hl, .used')) < prompt.find('ld a, GSSFX_FLASH'),
         'used Flash must play its SFX without a second confirmation press')
    close = prompt.split('\n.close\n', 1)[-1].split('\n.question\n', 1)[0]
    gate('ld a, [H_LOADEDROMBANK]\n    push af\n    jp CloseTextDisplay' in close and
         'callab UpdateMapNameSign' not in prompt and
         'jp CloseTextDisplayAfterWindowHide' not in prompt and
         'call LoadGBPal' not in close and
         'call SwitchToMapRomBank' not in close,
         'Flash must use the standard non-returning text close (one bank byte), never a recursive name sign')
    # REF-375Q: a prepared bank-1 sign is handed directly to the normal HOME
    # sprite/map restore without ever hiding Window. No other text caller may
    # use that one-shot path. This tests the old 5-frame Window gap rather than
    # merely the final location string.
    handoff = sign.split('FlashPromptPrepareMapNameSign375Q::', 1)[-1].split('UpdateMapNameSign::', 1)[0]
    std_close_before_tail = overrides.get('home.asm', (root / 'home.asm').read_text()).split('CloseTextDisplay::', 1)[-1].split('CloseTextDisplayAfterWindowHide::', 1)[0]
    gate('callab FlashPromptPrepareMapNameSign375Q' in close and
         'call UpdateMapNameSign.mapChanged' in handoff and
         'callab UpdateMapNameSign' not in handoff and
         'ld [H_AUTOBGTRANSFERENABLED],a' in handoff and
         'ld [wMapNameSignTimer],a' in handoff and
         'set 6,[hl]' in handoff and
         'res 6,[hl]' in handoff,
         'Flash sign must be resolved once in the pure renderer, before text close')
    gate('ld hl,wFlashCaveVisitState' in std_close_before_tail and
         'bit 6,[hl]' in std_close_before_tail and
         'res 6,[hl]' in std_close_before_tail and
         'jr z,.hideWindowNormally' in std_close_before_tail and
         'jr .restoreTextOwner' in std_close_before_tail and
         'call SwitchToMapRomBank' in std_close_before_tail and
         'call DelayFrame' in std_close_before_tail and
         'call LoadGBPal' in std_close_before_tail,
         'normal HOME close must retain full restoration and skip hide only for a prepared sign')
    # REF-375S: Yes retains the Window while Gold white-out rises, swaps to
    # the prepared name sign only under the ALL-WHITE palette, and then fades
    # both the lit map and the sign in together. No retains Q's direct swap.
    white_out = prompt.find('call GBFadeOutToWhite')
    run_pal = prompt.find('call RunPaletteCommand')
    sign_at_white = prompt.find('callab FlashPromptPrepareMapNameSign375Q')
    white_in = prompt.find('call GBFadeInFromWhite')
    prepared_jump = prompt.find('jr .closePrepared')
    no_sign = prompt.find('callab FlashPromptPrepareMapNameSign375Q', sign_at_white + 1)
    tail = prompt.find('\n.closePrepared\n')
    gate(0 <= white_out < run_pal < sign_at_white < white_in < prepared_jump < no_sign < tail and
         prompt.count('callab FlashPromptPrepareMapNameSign375Q') == 2 and
         'ld a, [FadePal6]' not in prompt and
         not re.search(r'ld\s*\[\s*(?:hWY|rWY)\s*\]\s*,\s*a', prompt.split('\n.close\n',1)[0], re.I) and
         'jr .closePrepared' in prompt,
         'Yes sign must be rendered at full white BEFORE fade-in without hiding Window; No keeps direct handoff')
    # CGB attribute 7 is the textbox/sign palette. $FE must only darken
    # environment slots 0..6. Do not change global rBGP (DMG darkness).
    vblank_color = cgb_vblank.split('RefreshPalettesPreVBlank:',1)[-1].split('\n.checkSprPalettes',1)[0]
    special = vblank_color.split('; REF-375R:',1)[-1].split('\n.checkFadeIdentity375R',1)[0]
    gate('cp PAL_BG_TEXT' in special and 'cp $fe' in special and
         'ld d,$e4' in special and 'jr nz,.checkFadeIdentity375R' in special and
         'ld [rBGP]' not in special and
         'ld [rSVBK]' not in special and
         'ld a,MAP_NAME_SIGN_ATTR' not in special and
         'MAP_NAME_SIGN_ATTR        EQU PAL_BG_TEXT' in sign,
         'CGB dark $FE must preserve only UI palette 7, leaving Gold scene palette and DMG mapping intact')
    gate('wFlashCaveVisitState:: ; cc95, bits 0-5 cave family, bit6 sign ready, bit7 pending' in wram,
         'Flash visit state must document all disjoint bit assignments')
    # Regression: the outer sign routine owns its single call to the Flash prompt.
    # Recursive sign drawing must not occur while the prompt still owns Window.
    gate(normal.count('callab JohtoFlashEntryPrompt375N') == 1 and
         'callab UpdateMapNameSign' not in prompt and
         'wMapNameSignTimer' not in prompt,
         'Flash must not recursively invoke the name-sign update or overwrite identity')
    gate(not any('ld [' + k + '], a' in prompt for k in ('wCurMap', 'wCurRegion', 'wCurLocalMapID')),
         'Flash prompt must not overwrite physical map identity')
    home_text = (root / 'home.asm').read_text()
    std_close = home_text.split('CloseTextDisplay::', 1)[-1].split('DisplayPokemartDialogue::', 1)[0]
    gate('call SwitchToMapRomBank' in std_close and
         'CloseTextDisplayAfterWindowHide::' in std_close and
         'pop af' in std_close and 'jp UpdateSprites' in std_close,
         'standard text close must restore map sprites then consume the saved ROM Bank')
    gate('callab JohtoFlashEntryPrompt375N' in normal and
         'res 7, a' in prompt and 'ret z' in prompt and
         'callab UpdateMapNameSign' in frame and
         'callab PrimeMapNameSignForWarpPad' in home,
         'one outer name-sign invocation must follow completed Flash restore; retain warp-pad deferral')
    gate('text "It\'s pitch-black!"' in prompt and 'line "Use Flash?@@"' in prompt,
         'Flash optional prompt copy missing')
    gate('ld a, [wFlashCaveVisitState]' in early and
         'ld a, [wFlashCaveVisitState]\n\tbit 7, a\n\tret nz' in early and
         'jp UpdateMapNameSign' in early,
         'warp-pad early sign must wait for Flash question')
    gate('callab JohtoFlashEntryPrompt375N' in normal and
         'call LoadGBPal' in frame and 'callab UpdateMapNameSign' in frame and
         'callab PrimeMapNameSignForWarpPad' in home,
         'normal sign must invoke the prompt after map load and preserve warp-pad path')
    gate('wFlashCaveVisitState:: ; cc95' in wram and
         'ASSERT wFlashCaveVisitState == $cc95' in wram and
         'ASSERT wMapNameSignLastRegion == $cc96' in wram,
         'independent WRAM0 prompt byte / map-sign alignment drifted')
    manual = cave.split('JohtoFlashEligibility349::',1)[-1].split('WaitForFlashAOnly349::',1)[0]
    gate('bit 0, a ; Zephyr Badge' in manual and
         'bit 0, a ; original RBY Boulder Badge' in manual and
         'callab JohtoFlashEligibility349' in menu,
         'manual Party Flash badge behavior must not change')
    return errs


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument('--root', type=Path, default=Path('.'))
    args = p.parse_args()
    errors = audit(args.root)
    for error in errors:
        print('FAIL', error)
    if errors:
        return 1
    print('PASS REF-375: Flash question + white-peak sign handoff (source only)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
