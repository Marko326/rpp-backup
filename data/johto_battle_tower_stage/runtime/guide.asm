; REF-411E escort candidate. Reuse the Pallet/Pewter synchronized sprite
; engine: wNPCMovementDirections2 advances the receptionist while the native
; simulated joypad list advances the player. No MoveSprite-per-cell loop.
; Map/warp/role data unchanged. This is the escort only, not a challenge.

JohtoTowerGuideEntry::
    ; Called after LoadMapData, before the first overworld sprite update.
    ; Normal return/Continue must not spawn an attendant on the arrival cell.
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz, JohtoTowerGuideClearState
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz, JohtoTowerGuideClearState
    ld a, [wCurLocalMapID]
    cp JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    jp z, .lobby
    cp JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID
    jp z, .interior
    cp JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID
    jp z, .interior
    cp JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID
    jp nz, .clear
    call JohtoTowerGuideValidArrival
    ret z
    jp .clear
.interior
    call JohtoTowerGuideValidArrival
    ret z
    ; Manual return uses the 411A arrival profile and no escort actor.
    call JohtoTowerGuideHide
    jp .clear
.lobby
    ; The original receptionist stands in the sole north/south passage.
    ; Keep the return path open on arrival from the elevator or old saves
    ; on the north side. Re-enter from outside to start another escort.
    ld a, [wYCoord]
    cp 7
    jp nc, .lobbySouth
    call JohtoTowerGuideHide
    jp .clear
.lobbySouth
    ; A 411B Continue can restore the former side-position actor from SRAM.
    ld a, [Sprite01PictureID]
    cp SPRITE_CABLE_CLUB_WOMAN
    jp nz, .clear
    ld a, 7 + 4
    ld [Sprite01MapX], a
    ld a, 6 + 4
    ld [Sprite01MapY], a
    ld a, DOWN
    ld [wMapSpriteData], a
    xor a
    ld [Sprite01MovementStatus], a
.clear
    jp JohtoTowerGuideClearState

JohtoTowerGuideValidArrival:
    call JohtoTowerGuideExpectedMap
    ret nz
    ld a, [wTowerGuideStep]
    and a
    ret

JohtoTowerGuideExpectedMap:
    ld a, [wTowerGuideState]
    and $f
    cp 5
    jp nc, .bad
    ld a, [wTowerGuideState]
    swap a
    and $f
    dec a
    cp 4
    jp nc, .bad
    add JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    ld b, a
    ld a, [wCurLocalMapID]
    cp b
    ret
.bad
    or 1
    ret

JohtoTowerGuideTexts:
    dw JohtoTowerGuideTalk
    dw JohtoTowerGuideDoorText
JohtoTowerGuideTalk:
    TX_ASM
    ld a, [wCurLocalMapID]
    cp JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    jp nz, .other
    ld bc, $0707 ; x=7, y=7, facing the original receptionist from below
    ld de, $0706 ; x=7, y=6
    call JohtoTowerGuideCheckStart
    jp nz, .position
    ld a, [wWalkBikeSurfState]
    and a
    jp nz, .position
    ld hl, JohtoTowerGuidePrompt
    call PrintText
    ; Same standard menu UI as existing ferry/tutor menus. These are actual
    ; Crystal level groups, not floors; no challenge is started in this slice.
    xor a
    ld [wCurrentMenuItem], a
    ld [wLastMenuItem], a
    ld [wMenuWrappingEnabled], a
    ld [wMenuJoypadPollCount], a
    ld a, A_BUTTON | B_BUTTON
    ld [wMenuWatchedKeys], a
    ld a, 4
    ld [wMaxMenuItem], a
    ld a, 2
    ld [wTopMenuItemY], a
    ld a, 1
    ld [wTopMenuItemX], a
    ld hl, wd730
    set 6, [hl]
    coord hl, 0, 0
    ld b, 10
    ld c, 13
    call TextBoxBorder
    call UpdateSprites
    coord hl, 2, 2
    ld de, JohtoTowerGuideLevelList
    call PlaceString
    ld hl, wd730
    res 6, [hl]
    call HandleMenuInput
    bit BIT_B_BUTTON, a
    jp nz, TextScriptEnd
    ld a, [wCurrentMenuItem]
    cp 5
    jp nc, TextScriptEnd
    or $10
    ld [wTowerGuideState], a
    xor a
    ld [wTowerGuideStep], a
    ld [wTowerGuideWait], a
    ld hl, JohtoTowerGuideFollowText
    jp PrintTextAndTextScriptEnd
.position
    ld hl, JohtoTowerGuidePositionText
    jp PrintTextAndTextScriptEnd
.other
    ld hl, JohtoTowerGuideOtherText
    jp PrintTextAndTextScriptEnd
JohtoTowerGuideLevelList:
    db   "Lv.10 / 20"
    next "Lv.30 / 40"
    next "Lv.50 / 60"
    next "Lv.70 / 80"
    next "Lv.90 /100@"
JohtoTowerGuidePrompt:
    text "Choose a level"
    line "group to visit."
    done
    db "@"
JohtoTowerGuideFollowText:
    text "Please follow me."
    done
    db "@"
JohtoTowerGuidePositionText:
    text "Please speak to"
    line "me from below."
    done
    db "@"
JohtoTowerGuideOtherText:
    text "Welcome to the"
    line "BATTLE TOWER!"
    done
    db "@"
JohtoTowerGuideDoorText:
    text "Please step"
    line "this way."
    done
    db "@"

JohtoTowerGuideScript:
    call EnableAutoTextBoxDrawing
    ld a, [wTowerGuideState]
    and a
    ret z
    ld a, [wWalkCounter]
    and a
    ret nz
    call JohtoTowerGuideExpectedMap
    jp nz, JohtoTowerGuideAbort
    ld a, $ff
    ld [wJoyIgnore], a
    ld a, [wCurLocalMapID]
    cp JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    jp z, JohtoTowerGuideLobby
    cp JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID
    jp z, JohtoTowerGuideElevator
    cp JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID
    jp z, JohtoTowerGuideHallway
    jp JohtoTowerGuideRoom

; Check actual player and actor positions before starting scripted movement.
; BC = player x,y; DE = receptionist x,y. Z only on exact match.
JohtoTowerGuideCheckStart:
    call JohtoTowerGuideCheckPlayer
    ret nz
    ld a, [wNumSprites]
    cp 1
    ret nz
    ld a, [Sprite01PictureID]
    cp SPRITE_CABLE_CLUB_WOMAN
    ret nz
    ld a, [Sprite01MapX]
    sub 4
    cp d
    ret nz
    ld a, [Sprite01MapY]
    sub 4
    cp e
    ret
JohtoTowerGuideCheckPlayer:
    ld a, [wXCoord]
    cp b
    ret nz
    ld a, [wYCoord]
    cp c
    ret

JohtoTowerGuideLobby:
    ld a, [wTowerGuideStep]
    and a
    jp nz, .finish
    ld bc, $0707
    ld de, $0706
    call JohtoTowerGuideCheckStart
    jp nz, JohtoTowerGuideAbort
    ld hl, JohtoTowerGuideLobbyPlayer
    ld de, JohtoTowerGuideLobbyNPC
    jp JohtoTowerGuideStartPair
.finish
    call JohtoTowerGuidePairReady
    ret nc
    ld bc, $0701
    call JohtoTowerGuideCheckPlayer
    jp nz, JohtoTowerGuideAbort
    call JohtoTowerGuideStopMotion
    call JohtoTowerGuideHide
    ld a, D_UP
    jp JohtoTowerGuideNextMap

JohtoTowerGuideElevator:
    ld a, [wTowerGuideStep]
    and a
    jp z, .start
    cp 1
    jp nz, .exit
    call JohtoTowerGuidePairReady
    ret nc
    ld bc, $0102
    call JohtoTowerGuideCheckPlayer
    jp nz, JohtoTowerGuideAbort
    call JohtoTowerGuideStopMotion
    ; Commit the screen-only synchronized movement to the ordinary sprite
    ; coordinates before the elevator animation and its UpdateSprites call.
    ld bc, $0202
    ld a, DOWN
    call JohtoTowerGuideCommitNPC
    ld a, PLAYER_DIR_DOWN
    call JohtoTowerGuideFacePlayer
    callba ShakeBuildingElevator
    ld hl, JohtoTowerGuideElevatorOutPlayer
    ld de, JohtoTowerGuideElevatorOutNPC
    jp JohtoTowerGuideStartPair
.start
    ; The native arrival step is armed by RunNPCMovementScript immediately
    ; before this map script. Replace it with the original paired step.
    ld bc, $0103
    ld de, $0102
    call JohtoTowerGuideCheckStart
    jp nz, JohtoTowerGuideAbort
    ld hl, JohtoTowerGuideElevatorInPlayer
    ld de, JohtoTowerGuideElevatorInNPC
    jp JohtoTowerGuideStartPair
.exit
    call JohtoTowerGuidePairReady
    ret nc
    ld bc, $0202
    call JohtoTowerGuideCheckPlayer
    jp nz, JohtoTowerGuideAbort
    call JohtoTowerGuideStopMotion
    call JohtoTowerGuideHide
    ld a, D_DOWN
    jp JohtoTowerGuideNextMap

JohtoTowerGuideHallway:
    ld a, [wTowerGuideStep]
    and a
    jp nz, .finish
    ld bc, $0b01
    ld de, $0b02
    call JohtoTowerGuideCheckStart
    jp nz, JohtoTowerGuideAbort
    call JohtoTowerGuideHallRecord
    ld a, [hli]
    ld e, a
    ld a, [hli]
    ld d, a ; DE = player movement
    ld a, [hli]
    ld h, [hl]
    ld l, a ; HL = NPC movement
    push hl
    ld h, d
    ld l, e
    pop de
    jp JohtoTowerGuideStartPair
.finish
    call JohtoTowerGuidePairReady
    ret nc
    call JohtoTowerGuideHallRecord
    inc hl
    inc hl
    inc hl
    inc hl
    ld a, [hli]
    ld b, a ; door x
    ld c, 1
    call JohtoTowerGuideCheckPlayer
    jp nz, JohtoTowerGuideAbort
    push hl
    call JohtoTowerGuideStopMotion
    pop hl
    ld a, [hli]
    ld b, a ; attendant x next to door
    ld c, 1
    ld a, [hli] ; attendant facing
    push hl
    call JohtoTowerGuideCommitNPC
    pop hl
    ld a, [hl] ; player faces attendant
    call JohtoTowerGuideFacePlayer
    ld a, $fc ; allow A/B for native text box; suppress field controls
    ld [wJoyIgnore], a
    ld a, 2
    ld [hSpriteIndexOrTextID], a
    call DisplayTextID
    ; Leave the attendant next to the door as in Crystal, not in the doorway.
    ld a, D_UP
    jp JohtoTowerGuideNextMap

JohtoTowerGuideHallRecord:
    ld a, [wTowerGuideState]
    and $f
    add a
    add a
    add a
    ld e, a
    ld d, 0
    ld hl, JohtoTowerGuideHallRecords
    add hl, de
    ret

JohtoTowerGuideRoom:
    ld a, [wTowerGuideStep]
    and a
    jp nz, .finish
    ld bc, $0307
    call JohtoTowerGuideCheckPlayer
    jp nz, JohtoTowerGuideAbort
    ld hl, wSimulatedJoypadStatesEnd
    ld de, JohtoTowerGuideRoomPlayer
    call DecodeRLEList
    dec a
    ld [wSimulatedJoypadStatesIndex], a
    ld a, 1
    ld [wTowerGuideStep], a
    jp StartSimulatingJoypadStates
.finish
    ld a, [wSimulatedJoypadStatesIndex]
    and a
    ret nz
    ld bc, $0303
    call JohtoTowerGuideCheckPlayer
    jp nz, JohtoTowerGuideAbort
    call JohtoTowerGuideStopMotion
    call JohtoTowerGuideClearState
    ld a, PLAYER_DIR_RIGHT
    jp JohtoTowerGuideFacePlayer

; Exactly the stock Pallet/Pewter simultaneous movement data interface.
; HL = player RLE list (reverse order, low-index idle marker), DE = NPC RLE
; list (forward order). The native sprite engine runs every frame, not one
; MoveSprite command followed by one joypad step.
JohtoTowerGuideStartPair:
    ; A new map may have a loaded actor/VRAM slot but only one ordinary
    ; UpdateNPCSprite pass (status initialized, screen pixels still zero).
    ; DoScriptedNPCMovement bypasses that normal pixel initialization.
    ; Rebase at EVERY paired start, including after the elevator shake.
    ld a, [Sprite01SpriteImageBaseOffset]
    and a
    jp z, JohtoTowerGuideAbort
    push hl
    push de
    call JohtoTowerGuideInitPairSprite
    pop de
    pop hl
    push de
    ld d, h
    ld e, l
    ld hl, wSimulatedJoypadStatesEnd
    call DecodeRLEList
    dec a
    ld [wSimulatedJoypadStatesIndex], a
    pop de
    ld hl, wNPCMovementDirections2
    call DecodeRLEList
    ; ToggleSprite60FPSPhase toggles once on initialization. Start at 1
    ; so the first actual movement frame has phase 1 and each cell is 16 px.
    ld a, 1
    ld [Sprite01SpriteStateData2 + $0a], a
    ld a, $ff
    ld [wJoyIgnore], a
    ld a, $10 ; sprite 1 offset, same as wSpriteIndex << 4 in stock guide
    ld [wNPCMovementScriptSpriteOffset], a
    xor a
    ld [wNPCMovementDirections2Index], a
    ld [wTowerGuideWait], a
    ld hl, wd72e
    res 7, [hl] ; initialize synchronized NPC engine on first update
    ld hl, wd736
    res 0, [hl]
    res 1, [hl] ; take ownership of the native arrival step
    ld hl, wTowerGuideStep
    inc [hl]
    jp StartSimulatingJoypadStates

; Initialize the actor from its already-checked map cell, before publishing
; wNPCMovementScriptSpriteOffset. Same projection as the native
; InitializeSpriteScreenPosition: ((MapY-playerY)*16)-4, (MapX-playerX)*16.
; MapX/MapY are already biased by +4. Do not advance either movement stream.
JohtoTowerGuideInitPairSprite:
    ld a, [wYCoord]
    ld b, a
    ld a, [Sprite01MapY]
    sub b
    swap a
    sub 4
    ld [Sprite01YPixels], a
    ld a, [wXCoord]
    ld b, a
    ld a, [Sprite01MapX]
    sub b
    swap a
    ld [Sprite01XPixels], a
    ; Match the native standing sprite's state, without relying on a
    ; second ordinary update or letting the arrival joypad step run early.
    xor a
    ld [Sprite01YStepVector], a
    ld [Sprite01XStepVector], a
    ld [Sprite01IntraAnimFrameCounter], a
    ld [Sprite01AnimFrameCounter], a
    ld [hSpriteAnimFrameCounter], a
    ld a, 8
    ld [Sprite01YDisplacement], a
    ld [Sprite01XDisplacement], a
    ld a, 1
    ld [Sprite01MovementStatus], a
    ; Standing movement byte DOWN..RIGHT ($d0..$d3) -> facing 0,4,8,12.
    ld a, [wMapSpriteData]
    and 3
    add a
    add a
    ld [Sprite01FacingDirection], a
    ld b, a
    ld a, [Sprite01SpriteImageBaseOffset]
    dec a
    swap a
    add b
    ld [Sprite01SpriteImageIdx], a
    ret

; Carry only when BOTH streams are finished. Keep a native zero-input frame
; available for the NPC's initialization/final pixel; do not let simulated
; joypad exhaustion turn off the shared synchronization bit prematurely.
JohtoTowerGuidePairReady:
    ld hl, wd730
    bit 7, [hl]
    jp z, .timeout
    ld hl, wTowerGuideWait
    inc [hl]
    jp z, .timeout
    ld a, [wSimulatedJoypadStatesIndex]
    cp 2
    jp nc, .waiting
    ld a, [wNPCMovementDirections2Index]
    ld e, a
    ld d, 0
    ld hl, wNPCMovementDirections2
    add hl, de
    ld a, [hl]
    cp $ff
    jp z, .ready
    ld a, 1
    ld [wSimulatedJoypadStatesIndex], a
.waiting
    and a
    ret
.ready
    scf
    ret
.timeout
    call JohtoTowerGuideAbort
    and a
    ret

JohtoTowerGuideStopMotion:
    call EndNPCMovementScript
    xor a
    ld [wJoyIgnore], a
    ld [hJoyHeld], a
    ret

; Native synchronized movement updates screen pixels, not NPC map coordinates.
; Persist the checked endpoint before returning to normal sprite updates.
; BC=x,y, A=ordinary standing direction (DOWN/LEFT/RIGHT).
JohtoTowerGuideCommitNPC:
    ld [wMapSpriteData], a
    ld a, b
    add 4
    ld [Sprite01MapX], a
    ld a, c
    add 4
    ld [Sprite01MapY], a
    ld a, STAY
    ld [Sprite01MovementByte1], a
    xor a
    ld [Sprite01MovementStatus], a
    call UpdateSprites
    jp UpdateSprites

JohtoTowerGuideFacePlayer:
    ld [wPlayerDirection], a
    ld [wPlayerMovingDirection], a
    jp UpdateSprites

JohtoTowerGuideNextMap:
    ; Arm next map before the single native warp step. If the expected warp
    ; does not happen, ExpectedMap fails on the next script tick and unlocks.
    push af
    ld hl, wTowerGuideState
    ld a, [hl]
    add $10
    ld [hl], a
    xor a
    ld [wTowerGuideStep], a
    ld [wTowerGuideWait], a
    ld a, $ff
    ld [wJoyIgnore], a
    pop af
    ld [wSimulatedJoypadStatesEnd], a
    ld a, 1
    ld [wSimulatedJoypadStatesIndex], a
    jp StartSimulatingJoypadStates

JohtoTowerGuideAbort:
    call JohtoTowerGuideStopMotion
    ; Never leave a stale escort actor blocking the original one-cell passage.
    ld a, [wCurLocalMapID]
    cp JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID
    call nz, JohtoTowerGuideHide
JohtoTowerGuideClearState:
    xor a
    ld [wTowerGuideState], a
    ld [wTowerGuideStep], a
    ld [wTowerGuideWait], a
    ret

JohtoTowerGuideHide:
    ; One actor in each of these maps. Remove its picture AND active VRAM
    ; slot so collision, UpdateSprites and text reload cannot resurrect it.
    xor a
    ld [wNumSprites], a
    ld [Sprite01PictureID], a
    ld [Sprite01SpriteImageBaseOffset], a
    dec a
    ld [Sprite01SpriteImageIdx], a
    ret

; Forward NPC streams, reverse joypad streams. Initial/final actor positions
; and level mapping come from Crystal's BattleTower1F/Elevator/Hallway scripts.
JohtoTowerGuideLobbyNPC:
    db NPC_MOVEMENT_UP, 6, $ff
JohtoTowerGuideLobbyPlayer:
    db 0, 1, D_UP, 6, $ff
JohtoTowerGuideElevatorInNPC:
    db NPC_MOVEMENT_RIGHT, 1, $ff
JohtoTowerGuideElevatorInPlayer:
    db 0, 1, D_UP, 1, $ff
JohtoTowerGuideElevatorOutNPC:
    db NPC_MOVEMENT_DOWN, 1, $ff
JohtoTowerGuideElevatorOutPlayer:
    db 0, 1, D_RIGHT, 1, $ff
JohtoTowerGuideRoomPlayer:
    db D_UP, 4, $ff

; Level groups ascending (10/20 -> door 15; 90/100 -> door 5).
; 8-byte record: player list, NPC list, door x, NPC end x, NPC/player facing.
JohtoTowerGuideHallRecords:
    dw JohtoTowerGuideHall15Player, JohtoTowerGuideHall15NPC
    db 15, 16, LEFT, PLAYER_DIR_RIGHT
    dw JohtoTowerGuideHall13Player, JohtoTowerGuideHall13NPC
    db 13, 14, LEFT, PLAYER_DIR_RIGHT
    dw JohtoTowerGuideHall9Player, JohtoTowerGuideHall9NPC
    db 9, 8, RIGHT, PLAYER_DIR_LEFT
    dw JohtoTowerGuideHall7Player, JohtoTowerGuideHall7NPC
    db 7, 6, RIGHT, PLAYER_DIR_LEFT
    dw JohtoTowerGuideHall5Player, JohtoTowerGuideHall5NPC
    db 5, 4, RIGHT, PLAYER_DIR_LEFT
ASSERT @ - JohtoTowerGuideHallRecords == 5 * 8
JohtoTowerGuideHall15NPC:
    db NPC_MOVEMENT_RIGHT, 4, NPC_MOVEMENT_UP, 1, NPC_MOVEMENT_RIGHT, 1, $ff
JohtoTowerGuideHall15Player:
    db 0, 1, D_UP, 1, D_RIGHT, 4, D_DOWN, 1, $ff
JohtoTowerGuideHall13NPC:
    db NPC_MOVEMENT_RIGHT, 2, NPC_MOVEMENT_UP, 1, NPC_MOVEMENT_RIGHT, 1, $ff
JohtoTowerGuideHall13Player:
    db 0, 1, D_UP, 1, D_RIGHT, 2, D_DOWN, 1, $ff
JohtoTowerGuideHall9NPC:
    db NPC_MOVEMENT_LEFT, 2, NPC_MOVEMENT_UP, 1, NPC_MOVEMENT_LEFT, 1, $ff
JohtoTowerGuideHall9Player:
    db 0, 1, D_UP, 1, D_LEFT, 2, D_DOWN, 1, $ff
JohtoTowerGuideHall7NPC:
    db NPC_MOVEMENT_LEFT, 4, NPC_MOVEMENT_UP, 1, NPC_MOVEMENT_LEFT, 1, $ff
JohtoTowerGuideHall7Player:
    db 0, 1, D_UP, 1, D_LEFT, 4, D_DOWN, 1, $ff
JohtoTowerGuideHall5NPC:
    db NPC_MOVEMENT_LEFT, 6, NPC_MOVEMENT_UP, 1, NPC_MOVEMENT_LEFT, 1, $ff
JohtoTowerGuideHall5Player:
    db 0, 1, D_UP, 1, D_LEFT, 6, D_DOWN, 1, $ff
