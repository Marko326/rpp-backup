; REF-375A: Mount Mortar 1F Outside (ID91, slot70).
; All nine Gold Warp ordinals are live: three Route42 mouths plus six
; same-floor / B1F / 2F connections. The original Gold role grid stays intact.
JohtoMtMortarOutsideRuntimeBlocks374L::
    INCBIN "data/johto_mount_mortar_stage/MountMortar1FOutside.gold.blk"
ASSERT @ - JohtoMtMortarOutsideRuntimeBlocks374L == 20 * 18
JohtoMtMortarOutsideGoldRoles374L::
    INCBIN "data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin"
ASSERT @ - JohtoMtMortarOutsideGoldRoles374L == 40 * 36

JohtoMtMortarOutsideRuntimeHeader374L::
    db JOHTO_DARK_CAVE
    db 18, 20
    dw JohtoMtMortarOutsideRuntimeBlocks374L
    dw JohtoMtMortarOutsideTextPointers374L
    dw JohtoMtMortarOutsideScript374L
    db 0 ; no connected map edges
    dw JohtoMtMortarOutsideObjects374L
JohtoMtMortarOutsideHeaderEnd374L::
ASSERT JohtoMtMortarOutsideHeaderEnd374L - JohtoMtMortarOutsideRuntimeHeader374L == 12
ASSERT BANK(JohtoMtMortarOutsideRuntimeHeader374L) == BANK(JohtoMtMortarOutsideRuntimeBlocks374L)
JohtoMtMortarOutsideScript374L::
    call EnableAutoTextBoxDrawing
    ret
JohtoMtMortarOutsideTextPointers374L:
JohtoMtMortarOutsideObjects374L::
    db $09 ; Gold Dark Cave border block
    db 9 ; preserve all Gold #1-#9 ordinal slots; only 2F/B1F disabled
    db 33, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; #1 -> Route42 #3
    db 33, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR ; #2 -> Route42 #4
    db 33, 37, 4, JOHTO_REGISTERED_WARP_SELECTOR ; #3 -> Route42 #5
    db 5, 17, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #4 -> 2F #1
    db 21, 11, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #5 -> 1F inside Gold #1
    db 21, 29, 1, JOHTO_REGISTERED_WARP_SELECTOR ; #6 -> 1F inside Gold #2
    db 29, 17, 1, JOHTO_REGISTERED_WARP_SELECTOR ; #7 -> B1F #2
    db 13, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; #8 -> 1F inside Gold #3
    db 13, 33, 3, JOHTO_REGISTERED_WARP_SELECTOR ; #9 -> 1F inside Gold #4
    db 0 ; no signs or items
    db 0 ; no NPC/events

; Role bytes are exactly K's Gold source contract:
; FLOOR=0 WALL=1 WATER=2 UP_WALL=3, WARP_CARPET_DOWN=6,
; unported CAVE=7 LADDER=8, WATERFALL=9.
; Input B=Y C=X, return A=role, out of bounds = WALL.
JohtoMtMortarOutsideRoleAt374L::
    ld a, b
    cp 36
    jr nc, .wall
    ld a, c
    cp 40
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    add hl, hl
    add hl, hl ; 8Y
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl ; 32Y
    add hl, de ; 40Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoMtMortarOutsideGoldRoles374L
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret

JohtoMtMortarOutsideRoleAhead374L::
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .bad
    inc c
    jr .probe
.up
    dec b
    jr .probe
.down
    inc b
    jr .probe
.left
    dec c
.probe
    call JohtoMtMortarOutsideRoleAt374L
    jr .done
.bad
    ld a, 1
.done
    pop hl
    pop bc
    ret

; REF-375B/C: Gold Mount Mortar 1F Outside has 48 WATERFALL cells.
; A party Pokemon knowing Waterfall authorizes UP ascent; no badge gate; Surf
; can enter the exact WATERFALL cells from WATER/WATERFALL in a vertical
; direction and Gold's CURRENT_DOWN pushes the player downstream.
JohtoMortarWaterfallTarget375B::
    ld e, 0
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jp z, .silver385C
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, .tohjo380C
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .map376J
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    ret nz
.map376J
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wWalkBikeSurfState]
    cp 2 ; Waterfall is entered from the Surf state only
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .whirl376J
    call JohtoMtMortarOutsideRoleAhead374L
    cp 9 ; Gold WATERFALL only, never ordinary WATER(2)
    jr .role376J
.whirl376J
    callab JohtoWhirlB2FWaterfallAhead376J
.role376J
    ret nz
    ld e, 1
    ret
.silver385C
    callab JohtoSilverWaterfallTarget385C
    ret
.tohjo380C
    callab JohtoTohjoFallsWaterfallTarget380B
    ld e, 0
    ret nc
    ld e, 1
    ret

JohtoMortarWaterfallStart375B::
    ld a, JOHTO_MORTAR_WATERFALL_ARMED
    ld [wWaterfallClimbing], a
    ret

; Called after JoypadOverworld at each step boundary. It overrides steering
; only while a Mount Mortar Waterfall climb is armed/in progress.
JohtoMortarWaterfallInjectInput375B::
    push bc
    push de
    push hl
    ; A Pokemon knowing Waterfall uses scripted UP ascent; no badge gate.
    ; Otherwise, Gold's CURRENT_DOWN role automatically carries a surfing
    ; player back DOWN after they enter the waterfall (no move required).
.checkMap
    ld a, [wd730]
    bit 7, a ; never steal input from scripted movement
    jp nz, .stop
    ld a, [wd736]
    bit 6, a ; never override a ledge jump
    jp nz, .stop
    ld a, [wCurOpponent]
    and a ; no forced input during battle or pending trainer event
    jp nz, .stop
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz, .stop
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz, .stop
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr z, .map376J
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr z, .map376J
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .map376J
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jp nz, .stop
.map376J
    ld a, [wWalkBikeSurfState]
    cp 2
    jp nz, .stop
    ld a, [wWaterfallClimbing]
    cp JOHTO_MORTAR_WATERFALL_ARMED
    jr z, .ascent
    cp JOHTO_MORTAR_WATERFALL_MOVING
    jr z, .ascent
    ; Never force the downstream current from neighbouring ordinary water,
    ; from other cave maps, or while a scripted/ledge move owns input.
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr z, .silverCurrent385C
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr z, .tohjoCurrent380C
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .whirl376J
    call JohtoMtMortarOutsideRoleAt374L
    cp 9 ; Gold WATERFALL / CURRENT_DOWN
    jr .role376J
.silverCurrent385C
    callab JohtoSilverWaterfallCurrent385C
    jr .role376J
.tohjoCurrent380C
    callab JohtoTohjoFallsWaterfallCurrent380C
    jr .role376J
.whirl376J
    callab JohtoWhirlB2FWaterfallCurrent376J
.role376J
    jr nz, .done
    ; REF-377A: forced water moves use normal Surf cadence, not fast Surf.
    ld a, D_DOWN
    jr .inject
.ascent
    ld a, JOHTO_MORTAR_WATERFALL_MOVING
    ld [wWaterfallClimbing], a
    ld a, D_UP
.inject
    ld [hJoyHeld], a
    xor a
    ld [hJoyPressed], a
    ld [hJoyReleased], a
    jr .done
.stop
    xor a
    ld [wWaterfallClimbing], a
.done
    pop hl
    pop de
    pop bc
    ret

; After each forced step, continue only while the player's current Gold role
; is still WATERFALL. The first ordinary WATER tile at the top ends the climb.
JohtoMortarWaterfallAfterStep375B::
    push bc
    push de
    push hl
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz, .stop
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz, .stop
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr z, .map376J
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr z, .map376J
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .map376J
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jp nz, .stop
.map376J
    ld a, [wWalkBikeSurfState]
    cp 2
    jp nz, .stop
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr z, .silverCurrent385C
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr z, .tohjoCurrent380C
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .whirl376J
    call JohtoMtMortarOutsideRoleAt374L
    cp 9
    jr .role376J
.silverCurrent385C
    callab JohtoSilverWaterfallCurrent385C
    jr .role376J
.tohjoCurrent380C
    callab JohtoTohjoFallsWaterfallCurrent380C
    jr .role376J
.whirl376J
    callab JohtoWhirlB2FWaterfallCurrent376J
.role376J
    jr nz, .stop
    ld a, JOHTO_MORTAR_WATERFALL_ARMED
    ld [wWaterfallClimbing], a
    jr .done
.stop
    xor a
    ld [wWaterfallClimbing], a
.done
    pop hl
    pop de
    pop bc
    ret

; The normal land/water collision path owns every step. If it reports a
; collision (including a blocking sprite), cancel the climb immediately.
JohtoMortarWaterfallStop375B::
    ld a, [wWaterfallClimbing]
    cp JOHTO_MORTAR_WATERFALL_ARMED
    jr z, .clear
    cp JOHTO_MORTAR_WATERFALL_MOVING
    ret nz
.clear
    xor a
    ld [wWaterfallClimbing], a
    ret

; During a Waterfall step, Gold script movement does not tick poison/daycare
; or start a random encounter. Other overworld movement keeps the normal call.
JohtoMortarWaterfallPoisonTick375B::
    ld a, [wWaterfallClimbing]
    cp JOHTO_MORTAR_WATERFALL_MOVING
    ret z
    predef ApplyOutOfBattlePoisonDamage
    ret

; Replaces the ordinary NewBattle call at the end of a completed step. While
; climbing, check the current role and clear the one-step counter-suppression
; marker before returning carry clear; otherwise run the original NewBattle.
JohtoMortarWaterfallStepOrNewBattle375B::
    ld a, [wWaterfallClimbing]
    cp JOHTO_MORTAR_WATERFALL_MOVING
    jr nz, .normal
    call JohtoMortarWaterfallAfterStep375B
    ld hl, wd730
    res 7, [hl]
    and a ; no battle during the scripted climb
    ret
.normal
    jp NewBattle

; Output E=0 pass / 1 wall, preserving inherited Kanto role fallback elsewhere.
JohtoMtMortarOutsideLandDecision374L::
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .target
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarOutsideRoleAt374L
    pop hl
    pop bc
    cp 3 ; UP_WALL source cannot walk north
    ret z
.target
    ld a, [wWaterfallClimbing]
    cp JOHTO_MORTAR_WATERFALL_MOVING
    jr nz, .ordinaryTarget
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .ordinaryTarget
    call JohtoMtMortarOutsideRoleAhead374L
    cp 9 ; only the exact Gold WATERFALL role is climbable
    jr nz, .ordinaryTarget
    ld e, 0
    ret
.ordinaryTarget
    ; REF-375C: Gold lets a surfing player enter the waterfall as water;
    ; its CURRENT_DOWN collision then pushes them downstream. A scripted
    ; ascent still overrides this via the MOVING path above.
    call JohtoMtMortarOutsideRoleAhead374L
    cp 9
    jr nz, .ordinaryRole
    ld a, [wWalkBikeSurfState]
    cp 2
    jr nz, .ordinaryRole
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .checkCurrentSource
    cp PLAYER_DIR_DOWN
    jr nz, .ordinaryRole
.checkCurrentSource
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarOutsideRoleAt374L
    pop hl
    pop bc
    cp 2 ; ordinary WATER source
    jr z, .pass
    cp 9 ; or an already entered WATERFALL source
    jr z, .pass
.ordinaryRole
    call JohtoMtMortarOutsideRoleAhead374L
    and a ; FLOOR
    jr z, .pass
    cp 6 ; exit carpet: LAND, DOWN collision only
    jr z, .pass
    cp 2 ; WATER: only while surfing
    jr nz, .notWater
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    jr .pass
.notWater
    cp 7 ; CAVE including the Gold 2F ascent
    jr z, .inner
    cp 8 ; LADDER including Gold B1F descent
    jr z, .inner
    cp 3 ; UP_WALL cannot be entered moving DOWN
    ret nz ; ordinary WATERFALL stays blocked here; the dedicated climb is above
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret z
    jr .pass
.inner
    callab JohtoMtMortarOutsideInternalAheadAllowed374N
    ret
.pass
    ld e, 0
    ret

; E=2 WATER, E=0 safe dry shore, E=1 blocked.
; Stop-surfing and directional Surf use the same Gold role predicate.
JohtoMtMortarOutsideSurfDecision374L::
    ld e, 1
    call JohtoMtMortarOutsideRoleAhead374L
    cp 2
    jr z, .water
    cp 9 ; Gold WATERFALL: Waterfall ascent or natural downstream current
    jr nz, .shore
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .waterfallSource
    cp PLAYER_DIR_DOWN
    jr nz, .blocked
.waterfallSource
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarOutsideRoleAt374L
    pop hl
    pop bc
    cp 2 ; WATER
    jr z, .water
    cp 9 ; already on WATERFALL
    jr nz, .blocked
.water
    ld e, 2
    ret
.blocked
    ld e, 1
    ret
.shore
    and a
    jr z, .floor
    cp 6
    jr z, .floor
    cp 3
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret z
.floor
    ld e, 0
    ret

; New bike mount only on Gold FLOOR; preserving already ridden state is
; handled by caller, as on other Gold CAVE maps.
JohtoMtMortarOutsideBikeFloor374L::
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarOutsideRoleAt374L
    pop hl
    pop bc
    and a
    jr z, .bike
    cp 6 ; carpet counts as LAND in Gold
    jr z, .bike
    and a
    ret
.bike
    scf
    ret

; Only three original exit carpets are valid, and only while facing DOWN.
; E=1 allows the matched outward collision warp, E=0 refuses it.
JohtoMtMortarOutsideDownCarpet374L::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 33
    ret nz
    ld a, [wXCoord]
    cp 3
    jr z, .yes
    cp 17
    jr z, .yes
    cp 37
    ret nz
.yes
    ld e, 1
    ret

; Runtime after-step permission: Route42 CAVE STEP_IN only UP at the exact
; three Gold mouths. Returned E=2 means a matched STEP_ON warp.
JohtoMtMortarRoute42DoorAfterStep374L::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    cp 10
    jr z, .west
    cp 28
    jr z, .mid
    cp 46
    ret nz
    ld a, b
    cp 7
    jr z, .yes
    ret
.west
    ld a, b
    cp 5
    jr z, .yes
    ret
.mid
    ld a, b
    cp 9
    ret nz
.yes
    ld e, 2
    ret

; Route42 exact BEFORE-step mouth source: X,Y=(10,6),(28,10),(46,8)
; facing UP only. This is a collision exception, not an unconditional warp.
; E=1 only when stepping onto one of Gold's three exterior CAVE blocks.
JohtoMtMortarRoute42DoorBeforeStep374L::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wXCoord]
    cp 10
    jr z, .west
    cp 28
    jr z, .center
    cp 46
    ret nz
    ld a, [wYCoord]
    cp 8
    jr z, .yes
    ret
.west
    ld a, [wYCoord]
    cp 6
    jr z, .yes
    ret
.center
    ld a, [wYCoord]
    cp 10
    ret nz
.yes
    ld e, 1
    ret

; Surf used from player party / tile probe calls this via Bank 3 gateway.
; Carry set only for water in front on Gold Mount Mortar outside.
JohtoMtMortarOutsideWaterAhead374L::
    call JohtoMtMortarOutsideRoleAhead374L
    cp 2
    jr z, .yes
    and a
    ret
.yes
    scf
    ret
