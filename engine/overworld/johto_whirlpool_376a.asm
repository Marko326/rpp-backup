; WHIRL-01 / REF-376A: Gold 1.01 Route41, physical terrain only.
; This file shares Bank $52 with the live west-sea collision dispatcher.
; No persistent flag, SRAM byte, island Warp, HM award or other event.

; Carry=1 and HL=live block for the exact upper-left Whirlpool quadrant
; ahead. The map identity guard is required even when called by collision.
; Uses the existing direction contract (A-button sets wPlayerDirection;
; Party Field Moves already use this same retained overworld direction).
JohtoWhirlpoolBlockAhead376A::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz, .no
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz, .no
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .supported379B
    cp JOHTO_ROUTE_41_LOCAL_ID
    jr z, .supported379B
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jp nz, .no
.supported379B
    ld a, [wXCoord]
    ld b, a
    ld a, [wYCoord]
    ld c, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jp nz, .no
    inc b
    jr .find
.up
    dec c
    jr .find
.down
    inc c
    jr .find
.left
    dec b
.find
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .route27Target380C
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jr nz, .route41Targets379B
    ld hl, .dragonTarget379B
    ld d, 1
    jr .loop
.route27Target380C
    ld hl, .route27TargetData380C
    ld d, 1
    jr .loop
.route41Targets379B
    ld hl, .targets
    ld d, 4
.loop
    ld a, [hli]
    cp b
    jr nz, .skipY
    ld a, [hli]
    cp c
    jr nz, .skipPointer
    ld a, [hli]
    ld h, [hl]
    ld l, a
    scf
    ret
.skipY
    inc hl
.skipPointer
    inc hl
    inc hl
    dec d
    jr nz, .loop
.no
    and a
    ret
.route27TargetData380C
    db 66, 14
    dw wOverworldMap + (14 / 2 + 3) * (40 + 6) + 66 / 2 + 3
.dragonTarget379B
    db 10, 20
    dw wOverworldMap + (20 / 2 + 3) * (20 + 6) + 10 / 2 + 3
.targets
    ; 16x16 coordinates; live 32x32 block address with 3-block border.
    db 22, 12
    dw wOverworldMap + (12 / 2 + 3) * (JOHTO_ROUTE_41_WIDTH + 6) + 22 / 2 + 3
    db 42, 24
    dw wOverworldMap + (24 / 2 + 3) * (JOHTO_ROUTE_41_WIDTH + 6) + 42 / 2 + 3
    db 6, 30
    dw wOverworldMap + (30 / 2 + 3) * (JOHTO_ROUTE_41_WIDTH + 6) + 6 / 2 + 3
    db 28, 48
    dw wOverworldMap + (48 / 2 + 3) * (JOHTO_ROUTE_41_WIDTH + 6) + 28 / 2 + 3

; Carry=1, HL=uncleared live block. Surf is mandatory; ordinary water and
; buoys are never targets. Gold requires Glacier Badge; this R2 candidate
; intentionally uses the existing Johto Waterfall/auto-Flash temporary
; move-only qualification until Johto badge acquisition is playable.
JohtoWhirlpoolActionTarget376A:
    ld a, [wWalkBikeSurfState]
    cp 2
    jr nz, .no
    call JohtoWhirlpoolBlockAhead376A
    ret nc
    ld a, [hl]
    cp $07
    jr nz, .no
    scf
    ret
.no
    and a
    ret

; REF-376D: both entrances converge on one map-owned performance.
; Z means A-button handled (including No and hint); NZ means not a target.
TryJohtoWhirlpool376A::
    call JohtoWhirlpoolActionTarget376A
    jr nc, .notTarget
    ld d, WHIRLPOOL
    callab HasPartyMove
    jr nz, .hint
    ld a, [wWhichPokemon]
    push af ; preserve the actual chosen user through prompt setup
    callab Text2_EnterTheText
    ld hl, WantWhirlpool376AText
    call PrintTextAndYesNoChoice
    jr nz, .closeUnchanged
    pop af
    ld [wWhichPokemon], a
    call JohtoWhirlpoolExecute376D
    xor a
    ret
.closeUnchanged
    pop af
    callab Text3_DrakesDeception
    xor a
    ret
.hint
    callab Text2_EnterTheText
    ld hl, WhirlpoolHint376AText
    call PrintText
    call ManualTextScroll
    callab Text3_DrakesDeception
    xor a
    ret
.notTarget
    ld a, 1
    and a
    ret

; Party menu only arms the action; START must own its ordinary tail-close.
; Store selected party index + 1, not a map pointer or a shared nickname.
JohtoWhirlpoolParty376A::
    call JohtoWhirlpoolActionTarget376A
    jr nc, .invalid
    ld a, [wWhichPokemon]
    inc a
    ld [wJohtoWhirlpoolPending], a
    scf
    ret
.invalid
    ld hl, WhirlpoolCannotUse376AText
    call PrintText
    call ManualTextScroll
    and a
    ret

; Called at the completed-step input boundary AFTER START has returned.
; Consume once, revalidate map, direction, surfing, live block and party index.
; Carry means this frame's input was consumed (even if revalidation failed).
JohtoWhirlpoolResume376D::
    ld a, [wJohtoWhirlpoolPending]
    and a
    ret z
    ld c, a
    xor a
    ld [wJohtoWhirlpoolPending], a
    ld a, [wPartyCount]
    cp c
    jr c, .consumed
    dec c
    push bc
    call JohtoWhirlpoolActionTarget376A
    pop bc
    jr nc, .consumed
    push bc
    ; Restore the ordinary overworld before opening a NEW text context.
    callab RedrawMapView
    callab Text2_EnterTheText
    pop bc
    ld a, c
    ld [wWhichPokemon], a
    call JohtoWhirlpoolExecute376D
.consumed
    xor a
    ld [hJoyPressed], a
    ld [hJoyHeld], a
    ld [hJoyReleased], a
    scf
    ret

; Both paths enter with map text open. Close through the established wrapper,
; never CALL the stack-consuming HOME CloseTextDisplay directly.
; Gold prepares the replacement before SFX but commits the BG after SFX.
JohtoWhirlpoolExecute376D:
    call GetPartyMonName2
    ld hl, UsedWhirlpool376AText
    call PrintText
    call ManualTextScroll
    callab Text3_DrakesDeception
    call JohtoWhirlpoolActionTarget376A
    ret nc
    ld [hl], $36 ; original Gold replacement; buoys remain buoys
    call LoadCurrentMapView ; prepare WRAM, leave old BG visible during sound
    call WaitForSoundToFinish
    ld a, GSSFX_WHIRLPOOL
    call PlaySound
    call WaitForSoundToFinish
    callab RedrawMapView ; publish new BG only after the sound has finished
    ret

WantWhirlpool376AText:
    text "Want to use"
    line "Whirlpool?@@"
UsedWhirlpool376AText:
    TX_RAM wcd6d
    text " used"
    line "Whirlpool!@@"
WhirlpoolHint376AText:
    text "It's a vicious"
    line "whirlpool!"
    para "A #mon may be"
    line "able to pass it.@@"
WhirlpoolCannotUse376AText:
    text "Can't use"
    line "Whirlpool here!@@"

; REF-376E: Gold Script_ForcedMovement, not the WHIRLPOOL field move.
; Called ONLY by the existing completed physical step hook, not on arrival.
; No pending state or new WRAM; Route41 has no active warps or sprites.
; The four exact upper-left cells are live $07, not $36 or a buoy.
JohtoWhirlpoolForceAfterStep376E::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .supported379B
    cp JOHTO_ROUTE_41_LOCAL_ID
    jr z, .supported379B
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    ret nz
.supported379B
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    ld a, [wWalkCounter]
    and a
    ret nz
    ld a, [wCurOpponent]
    and a
    ret nz
    ld a, [wIsInBattle]
    and a
    ret nz
    ld a, [wXCoord]
    ld b, a
    ld a, [wYCoord]
    ld c, a
    call JohtoWhirlpoolBlockAhead376A.find
    ret nc
    ld a, [hl]
    cp $07
    ret nz
    ; BC = entry facing / opposite facing. DE = reverse Y / X delta.
    ld a, [wPlayerMovingDirection]
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    ret nz
    ld a, PLAYER_DIR_LEFT
    lb bc, SPRITE_FACING_RIGHT, SPRITE_FACING_LEFT
    lb de, 0, -1
    jr .reverse
.down
    ld a, PLAYER_DIR_UP
    lb bc, SPRITE_FACING_DOWN, SPRITE_FACING_UP
    lb de, -1, 0
    jr .reverse
.up
    ld a, PLAYER_DIR_DOWN
    lb bc, SPRITE_FACING_UP, SPRITE_FACING_DOWN
    lb de, 1, 0
    jr .reverse
.left
    ld a, PLAYER_DIR_RIGHT
    lb bc, SPRITE_FACING_LEFT, SPRITE_FACING_RIGHT
    lb de, 0, 1
.reverse
    ld [wPlayerDirection], a
    ; Validate the reverse cell with the existing spatial role lookup.
    ; It is the water cell just entered from; never move through a buoy.
    push bc
    push de
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .route27Reverse380C
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jr nz, .westSeaReverse379B
    callab JohtoDragonsDenReverseRole379B
    jr .reverseRole379B
.route27Reverse380C
    callab JohtoRoute27FamilyRoleAhead380B
    jr .reverseRole379B
.westSeaReverse379B
    call JohtoWestSeaSpatialRoleAhead
.reverseRole379B
    ld a, e
    cp 2
    pop de
    pop bc
    jp nz, .cancel
    ; We own the whole 16 + 8 + 16 frame performance synchronously.
    ; No main-loop joypad, script, collision, warp or battle re-entry.
    xor a
    ld [wPlayerMovingDirection], a
    ld [wSpriteStateData1 + 3], a
    ld [wSpriteStateData1 + 5], a
    push bc
    push de
    ld a, b
    ld c, 16
    call JohtoWhirlpoolSpinFrames376E
    pop de
    pop bc
    ; Gold turn_in = STEP_WALK: 2 pixels per frame for 8 frames.
    ; RPP AdvancePlayerSprite is 1 pixel/update, so use two updates per
    ; VBlank exactly like the existing Surf speedup. This also updates
    ; the block pointer, scheduled VRAM row/column, camera and coordinates.
    ld a, d
    ld [wSpriteStateData1 + 3], a
    ld a, e
    ld [wSpriteStateData1 + 5], a
    ld a, $10
    ld [wWalkCounter], a
    push bc
    ld a, c
    ld c, 8
    call JohtoWhirlpoolSpinFrames376E
    pop bc
    xor a
    ld [wSpriteStateData1 + 3], a
    ld [wSpriteStateData1 + 5], a
    push bc
    ld a, c
    ld c, 16
    call JohtoWhirlpoolSpinFrames376E
    pop bc
    ; Gold turn_head: finish facing the direction of retreat.
    ld a, c
    ld [wSpriteStateData1 + 9], a
    ld [wSpriteStateData1 + 2], a
    ld a, [wPlayerDirection]
    ld [wPlayerLastStopDirection], a
    xor a
    ld [wPlayerMovingDirection], a
    ld [wCheckFor180DegreeTurn], a
    ld [wSpriteStateData1 + 7], a
    ld [wSpriteStateData1 + 8], a
    ld [hJoyHeld], a
    ld [hJoyPressed], a
    ld [hJoyReleased], a
    ret
.cancel
    ld a, [wPlayerMovingDirection]
    ld [wPlayerDirection], a
    ret

; A = initial facing, C = frame count (multiple of four).
; Gold CounterclockwiseSpinAction: DOWN, RIGHT, UP, LEFT, four frames each.
; UpdateSprites may recalculate the image; publish the standing pose AFTER
; it and BEFORE DelayFrameHook builds OAM. Do not set stock spin-tile flags
; (those load Rocket Hideout arrow tiles). Surf graphics stay loaded.
JohtoWhirlpoolSpinFrames376E:
    ld b, a
.frame
    push bc
    ld a, [wWalkCounter]
    and a
    jr z, .stationary
    call AdvancePlayerSprite
    call AdvancePlayerSprite
.stationary
    call UpdateSprites
    pop bc
    ld a, b
    ld [wSpriteStateData1 + 9], a
    ld [wSpriteStateData1 + 2], a
    push bc
    call DelayFrame
    pop bc
    dec c
    ret z
    ld a, c
    and 3
    jr nz, .frame
    ld a, b
    cp SPRITE_FACING_DOWN
    jr z, .faceRight
    cp SPRITE_FACING_RIGHT
    jr z, .faceUp
    cp SPRITE_FACING_UP
    jr z, .faceLeft
    ld b, SPRITE_FACING_DOWN
    jr .frame
.faceRight
    ld b, SPRITE_FACING_RIGHT
    jr .frame
.faceUp
    ld b, SPRITE_FACING_UP
    jr .frame
.faceLeft
    ld b, SPRITE_FACING_LEFT
    jr .frame

ASSERT BANK(JohtoWhirlpoolBlockAhead376A) == BANK(JohtoWestSeaSpatialRoleAhead)
