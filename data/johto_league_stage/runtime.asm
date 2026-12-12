; REF-384H: native locked challenge rooms; no battle or completion events.
JohtoLeagueEliteFourGFX384E::
    INCBIN "data/johto_league_stage/elite_four_room.gold_96tiles.2bpp"
JohtoLeagueEliteFourMetatiles384E::
    INCBIN "data/johto_league_stage/elite_four_room.gold_metatiles.bin"
JohtoLeagueChampionGFX384E::
    INCBIN "data/johto_league_stage/champions_room.gold_96tiles.2bpp"
JohtoLeagueChampionMetatiles384E::
    INCBIN "data/johto_league_stage/champions_room.gold_metatiles.bin"
JohtoLeagueHallOfFameGFX384E::
    INCBIN "data/johto_league_stage/ice_path.gold_96tiles.2bpp"
JohtoLeagueHallOfFameMetatiles384E::
    INCBIN "data/johto_league_stage/ice_path.gold_metatiles.bin"
JohtoWillsRoom384EBlocks:: INCBIN "data/johto_league_stage/WillsRoom.gold.original.blk"
ASSERT @ - JohtoWillsRoom384EBlocks == 45
JohtoWillsRoom384EMasks:: INCBIN "data/johto_league_stage/WillsRoom.gold.entry_384h_masks.bin"
ASSERT @ - JohtoWillsRoom384EMasks == 180
JohtoWillsRoom384ERuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM, 9, 5
    dw JohtoWillsRoom384EBlocks
    dw JohtoWillsRoom384EText
    dw JohtoLeagueScript384E
    db 0
    dw JohtoWillsRoom384EObjects
ASSERT @ - JohtoWillsRoom384ERuntimeHeader == 12
JohtoWillsRoom384EText:
JohtoWillsRoom384EObjects::
    db $00
    db 3
    db 17, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoKogasRoom384EBlocks:: INCBIN "data/johto_league_stage/KogasRoom.gold.original.blk"
ASSERT @ - JohtoKogasRoom384EBlocks == 45
JohtoKogasRoom384EMasks:: INCBIN "data/johto_league_stage/KogasRoom.gold.entry_384h_masks.bin"
ASSERT @ - JohtoKogasRoom384EMasks == 180
JohtoKogasRoom384ERuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM, 9, 5
    dw JohtoKogasRoom384EBlocks
    dw JohtoKogasRoom384EText
    dw JohtoLeagueScript384E
    db 0
    dw JohtoKogasRoom384EObjects
ASSERT @ - JohtoKogasRoom384ERuntimeHeader == 12
JohtoKogasRoom384EText:
JohtoKogasRoom384EObjects::
    db $00
    db 4
    db 17, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 17, 5, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoBrunosRoom384EBlocks:: INCBIN "data/johto_league_stage/BrunosRoom.gold.original.blk"
ASSERT @ - JohtoBrunosRoom384EBlocks == 45
JohtoBrunosRoom384EMasks:: INCBIN "data/johto_league_stage/BrunosRoom.gold.entry_384h_masks.bin"
ASSERT @ - JohtoBrunosRoom384EMasks == 180
JohtoBrunosRoom384ERuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM, 9, 5
    dw JohtoBrunosRoom384EBlocks
    dw JohtoBrunosRoom384EText
    dw JohtoLeagueScript384E
    db 0
    dw JohtoBrunosRoom384EObjects
ASSERT @ - JohtoBrunosRoom384ERuntimeHeader == 12
JohtoBrunosRoom384EText:
JohtoBrunosRoom384EObjects::
    db $00
    db 4
    db 17, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 17, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoKarensRoom384EBlocks:: INCBIN "data/johto_league_stage/KarensRoom.gold.original.blk"
ASSERT @ - JohtoKarensRoom384EBlocks == 45
JohtoKarensRoom384EMasks:: INCBIN "data/johto_league_stage/KarensRoom.gold.entry_384h_masks.bin"
ASSERT @ - JohtoKarensRoom384EMasks == 180
JohtoKarensRoom384ERuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM, 9, 5
    dw JohtoKarensRoom384EBlocks
    dw JohtoKarensRoom384EText
    dw JohtoLeagueScript384E
    db 0
    dw JohtoKarensRoom384EObjects
ASSERT @ - JohtoKarensRoom384ERuntimeHeader == 12
JohtoKarensRoom384EText:
JohtoKarensRoom384EObjects::
    db $00
    db 4
    db 17, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 17, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoLancesRoom384EBlocks:: INCBIN "data/johto_league_stage/LancesRoom.gold.original.blk"
ASSERT @ - JohtoLancesRoom384EBlocks == 60
JohtoLancesRoom384EMasks:: INCBIN "data/johto_league_stage/LancesRoom.gold.entry_384h_masks.bin"
ASSERT @ - JohtoLancesRoom384EMasks == 240
JohtoLancesRoom384ERuntimeHeader::
    db JOHTO_CHAMPIONS_ROOM, 12, 5
    dw JohtoLancesRoom384EBlocks
    dw JohtoLancesRoom384EText
    dw JohtoLeagueScript384E
    db 0
    dw JohtoLancesRoom384EObjects
ASSERT @ - JohtoLancesRoom384ERuntimeHeader == 12
JohtoLancesRoom384EText:
JohtoLancesRoom384EObjects::
    db $00
    db 4
    db 23, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 23, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoHallOfFame384EBlocks:: INCBIN "data/johto_league_stage/HallOfFame.gold.runtime.blk"
ASSERT @ - JohtoHallOfFame384EBlocks == 35
JohtoHallOfFame384EMasks:: INCBIN "data/johto_league_stage/HallOfFame.gold.masks.bin"
ASSERT @ - JohtoHallOfFame384EMasks == 140
JohtoHallOfFame384ERuntimeHeader::
    db JOHTO_HALL_OF_FAME, 7, 5
    dw JohtoHallOfFame384EBlocks
    dw JohtoHallOfFame384EText
    dw JohtoLeagueScript384E
    db 0
    dw JohtoHallOfFame384EObjects
ASSERT @ - JohtoHallOfFame384ERuntimeHeader == 12
JohtoHallOfFame384EText:
JohtoHallOfFame384EObjects::
    db $00
    db 2
    db 13, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoLeagueScript384E:
    call EnableAutoTextBoxDrawing
    jp JohtoLeagueEntryScene384G

; wCurrentMapScriptFlags bits 3/4 are local to these maps (not saved).
; 4 = fresh south Warp armed by ClearVariablesOnEnterMap; 3 = scripted walk.
; Never rely on wDestinationWarpID: IsPlayerStandingOnWarp overwrites it.
; D7CC bits 0..5 were unused placeholders, outside Kanto Elite4 reset range.
DEF JOHTO_LEAGUE_SCENE_BYTE_384H EQU EVENT_JOHTO_LEAGUE_WILL_ENTRY_DONE / 8
ASSERT EVENT_JOHTO_LEAGUE_WILL_ENTRY_DONE % 8 == 0
ASSERT EVENT_JOHTO_LEAGUE_KOGA_ENTRY_DONE == EVENT_JOHTO_LEAGUE_WILL_ENTRY_DONE + 1
ASSERT EVENT_JOHTO_LEAGUE_BRUNO_ENTRY_DONE == EVENT_JOHTO_LEAGUE_WILL_ENTRY_DONE + 2
ASSERT EVENT_JOHTO_LEAGUE_KAREN_ENTRY_DONE == EVENT_JOHTO_LEAGUE_WILL_ENTRY_DONE + 3
ASSERT EVENT_JOHTO_LEAGUE_LANCE_ENTRY_DONE == EVENT_JOHTO_LEAGUE_WILL_ENTRY_DONE + 4
ASSERT EVENT_JOHTO_LEAGUE_HALL_ENTRY_DONE == EVENT_JOHTO_LEAGUE_WILL_ENTRY_DONE + 5

; Room is already validated by caller. HL=event byte, C=room bit.
JohtoLeagueSceneBit384H:
    ld a, [wCurLocalMapID]
    sub JOHTO_WILLS_ROOM_LOCAL_ID
    ld c, 1
    and a
    jr z, .ready
.loop
    sla c
    dec a
    jr nz, .loop
.ready
    ld hl, wEventFlags + JOHTO_LEAGUE_SCENE_BYTE_384H
    ret

JohtoLeagueMarkEntry384H:
    call JohtoLeagueSceneBit384H
    ld a, [hl]
    or c
    ld [hl], a
    ret

; The existing lobby EnterMap hook is the challenge reset boundary.
JohtoLeagueReset384H::
    ld hl, wEventFlags + JOHTO_LEAGUE_SCENE_BYTE_384H
    ld a, [hl]
    and %11000000
    ld [hl], a
    ret

; Existing tileset finalizer runs after blockmap load, before first view draw.
; Restore saved shutters without animation, VRAM writes or ROM0 growth.
; Called also by menu graphics reload: idempotent, never clears saved events.
JohtoLeagueRestoreGates384H::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    sub JOHTO_WILLS_ROOM_LOCAL_ID
    cp 5
    ret nc
    call JohtoLeagueSceneBit384H
    ld a, [hl]
    and c
    ret z
    call JohtoLeagueGateInfo384G
    ld [hl], d
    ret

JohtoLeagueArmEntry384G::
    ld hl, wCurrentMapScriptFlags
    res 3, [hl]
    res 4, [hl]
    call JohtoLeagueSceneBit384H
    ld a, [hl]
    and c
    ret nz ; scene already completed in this challenge
    ld a, [wd736]
    bit 0, a ; actual WarpFound2 arrival, before RunNPCMovementScript consumes it
    ret z
    call JohtoLeagueHeight384E
    ; Height helper returns B.
    dec b
    ld a, [wYCoord]
    cp b
    ret nz
    ld a, [wXCoord]
    cp 5
    jr z, .arm
    cp 4
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_WILLS_ROOM_LOCAL_ID
    ret z ; Will has only the right lane
.arm
    ld hl, wCurrentMapScriptFlags
    set 4, [hl]
    ret

JohtoLeagueEntryScene384G:
    ld hl, wCurrentMapScriptFlags
    bit 3, [hl]
    jp nz, .walkPending
    bit 4, [hl]
    ret z ; no held-key gate reopening
    res 4, [hl]
    set 3, [hl]
    ld b, 4 ; Gold/Crystal: four UP steps in each challenge room
    ld a, [wCurLocalMapID]
    cp JOHTO_HALL_OF_FAME_LOCAL_ID
    jr nz, .startWalk
    ld b, 8 ; physical preview of the Hall escort, no Lance/NPC event
.startWalk
    ld a, b
    ld [wSimulatedJoypadStatesIndex], a
    ld hl, wSimulatedJoypadStatesEnd
    ld a, D_UP
.fill
    ld [hli], a
    dec b
    jr nz, .fill
    xor a
    ld [hJoyHeld], a
    ld [hJoyPressed], a
    ld [hJoyReleased], a
    call StartSimulatingJoypadStates
    ld a, $ff
    ld [wJoyIgnore], a
    ret
.walkPending
    ld a, [wSimulatedJoypadStatesIndex]
    and a
    ret nz
    ; RunMapScript executes only at a completed step boundary. Release
    ; via the stock JoypadOverworld .doneSimulating after this scene returns.
    res 3, [hl]
    ld a, [wCurLocalMapID]
    cp JOHTO_HALL_OF_FAME_LOCAL_ID
    jp z, JohtoLeagueMarkEntry384H ; no shutter or quake in the Hall of Fame
    call JohtoLeagueGateInfo384G
    ld a, [wYCoord]
    cp b
    ret nz ; fail safe: never close if the expected walk did not complete
    ld a, [wXCoord]
    cp 4
    jr z, .close
    cp 5
    ret nz
.close
    ; Gold/Crystal earthquake 80 = 16 +/-2px shake steps, two frames each.
    ; Reuse existing live BG margin preparation and native Strength SFX.
    callab RockSmashPrepareVerticalMargins373O
    ld a, GSSFX_BURNED_TOWER_STRENGTH
    call PlaySound
    callab JohtoIcePathGoldQuake369M
    ld c, 16 ; original quake rest
    call DelayFrames
    call JohtoLeagueMarkEntry384H
    call JohtoLeagueGateInfo384G
    ld a, d ; native closed metatile
    call JohtoLeagueReplaceGate384G
    ld a, [wCurLocalMapID]
    cp JOHTO_LANCES_ROOM_LOCAL_ID
    ret z ; original Champion scene does not wait for SFX here
    jp WaitForSoundToFinish

; HL = current padded block byte, B = expected four-step endpoint,
; D/E = original closed/open tile IDs. All rooms are width five blocks.
JohtoLeagueGateInfo384G:
    ld a, [wCurLocalMapID]
    cp JOHTO_LANCES_ROOM_LOCAL_ID
    ld hl, wOverworldMap + (MAP_BORDER + 7) * (5 + 2 * MAP_BORDER) + MAP_BORDER + 2
    ld b, 13
    ld d, $2a
    ld e, $2d
    ret nz
    ld hl, wOverworldMap + (MAP_BORDER + 11) * (5 + 2 * MAP_BORDER) + MAP_BORDER + 2
    ld b, 19
    ld d, $34
    ld e, $3f
    ret

JohtoLeagueReplaceGate384G:
    ld [wNewTileBlockID], a
    ld a, [wCurLocalMapID]
    cp JOHTO_LANCES_ROOM_LOCAL_ID
    lb bc, 7, 2
    jr nz, .replace
    lb bc, 11, 2
.replace
    predef ReplaceTileBlock
    ret

; Input state from WRAM; output E=1 deny / E=0 allow.
; Native north shutter remains closed until future battle/exit event integration.
JohtoLeagueLand384E::
    ld e, 1
    ld a, [wCurLocalMapID]
    sub JOHTO_WILLS_ROOM_LOCAL_ID
    cp 6
    ret nc
    push af ; zero-based room index
    cp 5
    ld bc, JohtoLeagueMasks384E
    jr z, .maskTable ; Hall has no shutter
    call JohtoLeagueGateInfo384G
    ld a, [hl]
    cp d
    ld bc, JohtoLeagueMasks384E
    jr nz, .maskTable
    ld bc, JohtoLeagueClosedMasks384G
.maskTable
    pop af
    ld e, 1
    ld l, a
    ld h, 0
    add hl, hl
    add hl, bc
    ld a, [hli]
    ld h, [hl]
    ld l, a
    push hl
    ld a, [wCurLocalMapID]
    cp JOHTO_LANCES_ROOM_LOCAL_ID
    ld b, 18
    jr c, .height
    ld b, 24
    jr z, .height
    ld b, 14
.height
    ld a, [wYCoord]
    cp b
    jr nc, .deny
    ld l, a
    ld h, 0
    add hl, hl
    ld b, h
    ld c, l
    add hl, hl
    add hl, hl
    add hl, bc
    ld a, [wXCoord]
    cp 10
    jr nc, .deny
    ld c, a
    ld b, 0
    add hl, bc
    pop bc
    add hl, bc
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .dir
    cp PLAYER_DIR_DOWN
    jr z, .dir
    cp PLAYER_DIR_LEFT
    jr z, .dir
    cp PLAYER_DIR_RIGHT
    ret nz
.dir
    and [hl]
    ret z
    ld e, 0
    ret
.deny
    pop hl
    ret
JohtoLeagueMasks384E:
    dw JohtoWillsRoom384EMasks
    dw JohtoKogasRoom384EMasks
    dw JohtoBrunosRoom384EMasks
    dw JohtoKarensRoom384EMasks
    dw JohtoLancesRoom384EMasks
    dw JohtoHallOfFame384EMasks
JohtoLeagueClosedMasks384G:
    dw JohtoWillsRoomClosedMasks384G
    dw JohtoKogasRoomClosedMasks384G
    dw JohtoBrunosRoomClosedMasks384G
    dw JohtoKarensRoomClosedMasks384G
    dw JohtoLancesRoomClosedMasks384G
JohtoWillsRoomClosedMasks384G:: INCBIN "data/johto_league_stage/WillsRoom.gold.locked_384h_masks.bin"
ASSERT @ - JohtoWillsRoomClosedMasks384G == 180
JohtoKogasRoomClosedMasks384G:: INCBIN "data/johto_league_stage/KogasRoom.gold.locked_384h_masks.bin"
ASSERT @ - JohtoKogasRoomClosedMasks384G == 180
JohtoBrunosRoomClosedMasks384G:: INCBIN "data/johto_league_stage/BrunosRoom.gold.locked_384h_masks.bin"
ASSERT @ - JohtoBrunosRoomClosedMasks384G == 180
JohtoKarensRoomClosedMasks384G:: INCBIN "data/johto_league_stage/KarensRoom.gold.locked_384h_masks.bin"
ASSERT @ - JohtoKarensRoomClosedMasks384G == 180
JohtoLancesRoomClosedMasks384G:: INCBIN "data/johto_league_stage/LancesRoom.gold.locked_384h_masks.bin"
ASSERT @ - JohtoLancesRoomClosedMasks384G == 240
JohtoWillsRoom384EOriginal:: INCBIN "data/johto_league_stage/WillsRoom.gold.original.blk"
JohtoKogasRoom384EOriginal:: INCBIN "data/johto_league_stage/KogasRoom.gold.original.blk"
JohtoBrunosRoom384EOriginal:: INCBIN "data/johto_league_stage/BrunosRoom.gold.original.blk"
JohtoKarensRoom384EOriginal:: INCBIN "data/johto_league_stage/KarensRoom.gold.original.blk"
JohtoLancesRoom384EOriginal:: INCBIN "data/johto_league_stage/LancesRoom.gold.original.blk"
JohtoHallOfFame384EOriginal:: INCBIN "data/johto_league_stage/HallOfFame.gold.original.blk"

; League step-on ladders versus DOWN-only carpets; no generic tile fallthrough.
JohtoLeagueModeState384E::
    ld e, 2
    ld a, [wCurLocalMapID]
    cp JOHTO_WILLS_ROOM_LOCAL_ID
    ret z
    ld e, 1
    cp JOHTO_HALL_OF_FAME_LOCAL_ID
    ret z
    ld a, [wYCoord]
    cp 2
    jr z, .north
    and a
    ret nz
.north
    ld e, 2
    ret
JohtoLeagueCarpetState384E::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_WILLS_ROOM_LOCAL_ID
    ret z
    call JohtoLeagueHeight384E
    dec b
    ld a, [wYCoord]
    cp b
    ret nz
    ld a, [wXCoord]
    cp 4
    jr z, .lane
    cp 5
    ret nz
.lane
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
JohtoLeagueHeight384E:
    ld a, [wCurLocalMapID]
    cp JOHTO_LANCES_ROOM_LOCAL_ID
    ld b, 18
    ret c
    ld b, 24
    ret z
    ld b, 14
    ret
JohtoLeagueEdgeState384E::
    ld e, 1
    call JohtoLeagueHeight384E
    ld a, [wYCoord]
    cp b
    ret nc
    ld a, [wXCoord]
    cp 10
    ret nc
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    ret nz
    ld a, [wXCoord]
    cp 9
    jr .test
.left
    ld a, [wXCoord]
    and a
    jr .test
.up
    ld a, [wYCoord]
    and a
    jr .test
.down
    dec b
    ld a, [wYCoord]
    cp b
.test
    ret z
    ld e, 0
    ret
