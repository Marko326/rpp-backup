; REF-374N: Gold Mt Mortar 1FInside stable ID92 / append slot71.
; Gold four 1FOutside links plus deep 2F and B1F warps are active as of REF-374O.
; No items/NPCs/story; original boulder is deferred with the rest of events.
JohtoMtMortarInsideRuntimeBlocks374N::
    INCBIN "data/johto_mount_mortar_stage/MountMortar1FInside.gold.blk"
ASSERT @ - JohtoMtMortarInsideRuntimeBlocks374N == 20 * 27
JohtoMtMortarInsideGoldRoles374N::
    INCBIN "data/johto_mount_mortar_stage/MountMortar1FInside.gold_roles.bin"
ASSERT @ - JohtoMtMortarInsideGoldRoles374N == 40 * 54

JohtoMtMortarInsideRuntimeHeader374N::
    db JOHTO_DARK_CAVE
    db 27, 20
    dw JohtoMtMortarInsideRuntimeBlocks374N
    dw JohtoMtMortarInsideTextPointers374N
    dw JohtoMtMortarInsideScript374N
    db 0 ; finite cave: no seamless map edges
    dw JohtoMtMortarInsideObjects374N
JohtoMtMortarInsideHeaderEnd374N::
ASSERT JohtoMtMortarInsideHeaderEnd374N - JohtoMtMortarInsideRuntimeHeader374N == 12
ASSERT BANK(JohtoMtMortarInsideRuntimeHeader374N) == BANK(JohtoMtMortarInsideRuntimeBlocks374N)
JohtoMtMortarInsideScript374N::
    call EnableAutoTextBoxDrawing
    ret
JohtoMtMortarInsideTextPointers374N:
JohtoMtMortarInsideObjects374N::
    db $09 ; Gold Dark Cave border
    db 6 ; Gold original #1..#6; last two connect B1F/2F as of REF-374O
    db 47, 11, 4, JOHTO_REGISTERED_WARP_SELECTOR ; #1 -> outside Gold #5
    db 47, 29, 5, JOHTO_REGISTERED_WARP_SELECTOR ; #2 -> outside Gold #6
    db 39, 5, 7, JOHTO_REGISTERED_WARP_SELECTOR ; #3 -> outside Gold #8
    db 41, 33, 8, JOHTO_REGISTERED_WARP_SELECTOR ; #4 -> outside Gold #9
    db 19, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #5 -> B1F #1
    db 9, 9, 1, JOHTO_REGISTERED_WARP_SELECTOR ; #6 -> 2F #2
    db 0 ; no items or signs
    db 1 ; Gold MountMortar1FInside (21,43) Strength boulder; no other NPCs
    object SPRITE_BOULDER, 21, 43, STAY, BOULDER_MOVEMENT_BYTE_2, $1

; Input B=Y, C=X. A=role, out-of-bounds=WALL.
JohtoMtMortarInsideRoleAt374N::
    ld a, b
    cp 54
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
    ld de, JohtoMtMortarInsideGoldRoles374N
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret

JohtoMtMortarInsideRoleAhead374N::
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
    jr .read
.up
    dec b
    jr .read
.down
    inc b
    jr .read
.left
    dec c
.read
    call JohtoMtMortarInsideRoleAt374N
    jr .done
.bad
    ld a, 1
.done
    pop hl
    pop bc
    ret

; E=0 legal land movement, E=1 blocked. HOP initiation and its exact
; two-cell landing guard are handled by the shared ledge executor.
JohtoMtMortarInsideLandDecision374N::
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .ahead
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarInsideRoleAt374N
    pop hl
    pop bc
    cp 3 ; cannot leave UP_WALL to north
    ret z
.ahead
    call JohtoMtMortarInsideRoleAhead374N
    and a ; FLOOR
    jp z, .allowed
    cp 6 ; Gold WARP_CARPET_DOWN, walk onto it; no auto warp
    jp z, .allowed
    cp 3 ; UP_WALL, never enter from above
    jr nz, .hop
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret z
    jp .allowed
.hop
    cp 4 ; HOP_DOWN
    jp z, .allowed
    cp 5 ; HOP_LEFT
    jp z, .allowed
    cp 10 ; HOP_RIGHT
    jp z, .allowed
    cp 11 ; HOP_DOWN_LEFT
    jp z, .allowed
    cp 12 ; HOP_DOWN_RIGHT
    jp z, .allowed
    cp 8 ; LADDER: only Gold #3/#4 return ladders are active.
    ret nz ; non-ladder terrain remains blocked
    ; Compute the *target* cell, not the current player's coordinate.
    ; Both deep-floor ladders and the two 1FOutside return ladders are active.
    push bc
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .ladderUp
    cp PLAYER_DIR_DOWN
    jr z, .ladderDown
    cp PLAYER_DIR_LEFT
    jr z, .ladderLeft
    cp PLAYER_DIR_RIGHT
    jr nz, .ladderBlocked
    inc c
    jr .ladderTarget
.ladderUp
    dec b
    jr .ladderTarget
.ladderDown
    inc b
    jr .ladderTarget
.ladderLeft
    dec c
.ladderTarget
    ld a, c
    cp 3
    jr nz, .checkUpperLadder
    ld a, b
    cp 19
    jr z, .ladderAllowed
.checkUpperLadder
    ld a, c
    cp 9
    jr nz, .checkWestLadder
    ld a, b
    cp 9
    jr z, .ladderAllowed
.checkWestLadder
    ld a, c
    cp 5
    jr nz, .checkEastLadder
    ld a, b
    cp 39
    jr z, .ladderAllowed
.checkEastLadder
    ld a, c
    cp 33
    jr nz, .ladderBlocked
    ld a, b
    cp 41
    jr nz, .ladderBlocked
.ladderAllowed
    pop bc
    jp .allowed
.ladderBlocked
    pop bc
    ret
.allowed
    ld e, 0
    ret

; E=1 for a carpet warp matched while *standing* (do not teleport on arrival),
; E=0 for the ladder warp; ladder triggers as soon as it is stepped onto.
JohtoMtMortarInsideCarpetStand374N::
    ld e, 0
    ld a, [wYCoord]
    cp 47
    ret nz
    ld a, [wXCoord]
    cp 11
    jr z, .yes
    cp 29
    ret nz
.yes
    ld e, 1
    ret

; E=1 ONLY if voluntarily facing DOWN on an active inside carpet.
JohtoMtMortarInsideDownCarpet374N::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    jp JohtoMtMortarInsideCarpetStand374N

; Do not permit fresh bike mount on HOP, ladder, wall or carpet.
JohtoMtMortarInsideBikeFloor374N::
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarInsideRoleAt374N
    pop hl
    pop bc
    and a
    ret nz
    scf
    ret

; The outside map has nine Gold source warp ordinal slots. E=1 only for
; standing on the three external DOWN carpets; an inner CAVE or LADDER is
; intentionally a STEP_ON warp and must return E=0 in CheckWarpsNoCollision.
JohtoMtMortarOutsideCarpetStand374N::
    ld e, 0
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

; Gold 1FOutside CAVE #4/#5/#6 are approached from below (UP only).
; LADDER #7/#8/#9 are entered by stepping onto the *target* Gold cell,
; regardless of the approach direction.  In particular, (7,12) and
; (17,28) are UP_WALL, not FLOOR: their DOWN step back to the ladder is
; legal even though leaving those same source cells toward UP is forbidden.
; The caller already checked the next Gold role is CAVE/LADDER and applies
; normal role / UP_WALL-source direction guards before reaching here.
; E=0 only for a registered Gold internal entrance, never a generic wall.
JohtoMtMortarOutsideInternalAheadAllowed374N::
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .ladder374U
    ld a, [wYCoord]
    cp 22 ; two 1FInside CAVE mouths at (11,21)/(29,21)
    jr nz, .deepCave374O
    ld a, [wXCoord]
    cp 11
    jp z, .allowed
    cp 29
    jp z, .allowed
    jr .ladder374U
.deepCave374O
    cp 6 ; Outside #4 -> 2F #1, CAVE at (17,5)
    jr nz, .ladder374U
    ld a, [wXCoord]
    cp 17
    jp z, .allowed
.ladder374U
    ; Derive target (X,Y) rather than maintaining per-source direction lists.
    ; Only three actual Outside ladder targets are valid: (7,13),
    ; (33,13), (17,29).  Non-ladder Gold roles never reach this branch.
    push bc
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .ladderUp374U
    cp PLAYER_DIR_DOWN
    jr z, .ladderDown374U
    cp PLAYER_DIR_LEFT
    jr z, .ladderLeft374U
    cp PLAYER_DIR_RIGHT
    jr nz, .ladderBlocked374U
    inc c
    jr .ladderTarget374U
.ladderUp374U
    dec b
    jr .ladderTarget374U
.ladderDown374U
    inc b
    jr .ladderTarget374U
.ladderLeft374U
    dec c
.ladderTarget374U
    ld a, b
    cp 13
    jr z, .upperLadders374U
    cp 29
    jr nz, .ladderBlocked374U
    ld a, c
    cp 17
    jr z, .ladderAllowed374U
    jr .ladderBlocked374U
.upperLadders374U
    ld a, c
    cp 7
    jr z, .ladderAllowed374U
    cp 33
    jr nz, .ladderBlocked374U
.ladderAllowed374U
    pop bc
    jr .allowed
.ladderBlocked374U
    pop bc
    ret
.allowed
    ld e, 0
    ret


; REF-374V Gold Strength boulders on 1F Inside and B1F share this exact
; destination-cell gate. Stock GetTileTwoSteps... leaves D/E on the BOULDER,
; not its destination.  Use the original one-step direction flags to find the
; next cell.  Accept FLOOR only, then reject sprite occupancy.  Both Gold
; grids fail closed for out-of-bounds; other roles (LADDER/WATER/HOP/UP_WALL)
; are never boulder destinations.  Writes the original Kanto result byte.
JohtoMtMortarStrengthCheckPush374V::
    predef GetTileTwoStepsInFrontOfPlayer
    ld b, d
    ld c, e
    ld a, [$ffdb]
    bit 0, a
    jr nz, .down
    bit 1, a
    jr nz, .up
    bit 2, a
    jr nz, .left
    bit 3, a
    jr nz, .right
    jr .blocked
.down
    inc b
    jr .role
.up
    dec b
    jr .role
.left
    dec c
    jr .role
.right
    inc c
.role
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jr z, .whirl376M
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jr z, .basement
    call JohtoMtMortarInsideRoleAt374N
    and a ; Gold FLOOR = 0
    jr nz, .blocked
    jr .sprites
.basement
    ; Bankswitch clobbers BC and HL. Send B=Y, C=X in preserved DE.
    ; Callee returns its predicate in E; A is overwritten on bank restore.
    ld d, b
    ld e, c
    callab JohtoMtMortarB1FPushFloor374V
    ld a, e
    and a
    jr nz, .blocked
    jr .sprites
.whirl376M
    ld d, b
    ld e, c
    callab JohtoWhirlB1FPushFloor376M
    ld a, e
    and a
    jr nz, .blocked
.sprites
    callba CheckForBoulderCollisionWithSprites
    jr c, .blocked ; farcall preserves carry, not A
    xor a
    ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a
    ret
.blocked
    ld a, $ff
    ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a
    ret

; Floating ROMX dispatcher, preserves the predef result-byte contract.
JohtoCaveStrengthPushDispatch376M::
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .legacy
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .legacy
	ld a, [wCurLocalMapID]
	cp JOHTO_CIANWOOD_GYM_LOCAL_ID
	jr nz, .caveMaps396C
	jpab JohtoCianwoodStrengthPush396C
.caveMaps396C
	cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
	jr nz, .oldCaveMaps396D
	jpab JohtoCianwoodStrengthPush396C ; common gym geometry; PIT policy is map-specific
.oldCaveMaps396D
	cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID
	jr z, .burnedTower
	cp JOHTO_ICE_PATH_B1F_LOCAL_ID
	jr z, .icePath
	cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
	jr z, .mountMortar
	cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
	jr z, .mountMortar
	cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
	jr nz, .legacy
.mountMortar
	callab JohtoMtMortarStrengthCheckPush374V
	ret
.icePath
	callab JohtoIcePathB1FCheckPush369B
	ret
.burnedTower
	callab JohtoBurnedTowerB1FCheckForCollisionWhenPushingBoulder
	ret
.legacy
	jpab CheckForCollisionWhenPushingBoulderLegacy
