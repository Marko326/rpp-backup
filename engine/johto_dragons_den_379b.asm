; REF-379B: exact original spatial roles. All code/data in floating ROMX.
; B=Y C=X -> A=role, invalid coordinates/identity return WALL (1).
JohtoDragonsDenRoleAt379B::
    push de
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .wall
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .wall
    ld a, [wCurLocalMapID]
    cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
    jr z, .one
    cp JOHTO_DRAGON_SHRINE_LOCAL_ID
    jr z, .shrine379C
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jr nz, .wall
    ld a, b
    cp 36
    jr nc, .wall
    ld de, 40
    ld hl, JohtoDragonsDenB1FRoles379B
    jr .index
.one
    ld a, b
    cp 18
    jr nc, .wall
    ld de, 10
    ld hl, JohtoDragonsDen1FRoles379B
    jr .index
.shrine379C
    ld a, b
    cp 10
    jr nc, .wall
    ld de, 10
    ld hl, JohtoDragonShrineRoles379C
.index
    ld a, c
    cp e
    jr nc, .wall
    ld a, b
    and a
    jr z, .column
.row
    add hl, de
    dec a
    jr nz, .row
.column
    ld d, 0
    ld e, c
    add hl, de
    ld a, [hl]
    cp 14
    jr nz, .done
    ; Gold live Whirlpool clears $07 -> $36. Never alter frozen role data.
    ld a, [wOverworldMap + (20 / 2 + 3) * (20 + 6) + 10 / 2 + 3]
    cp $36
    ld a, 14
    jr nz, .done
    ld a, 2
.done
    pop de
    ret
.wall
    ld a, 1
    pop de
    ret

JohtoDragonsDenCurrentRole379B:
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoDragonsDenRoleAt379B
    pop hl
    pop bc
    ret

JohtoDragonsDenRoleAhead379B:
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
    jr nz, .wall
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
    call JohtoDragonsDenRoleAt379B
    jr .done
.wall
    ld a, 1
.done
    pop hl
    pop bc
    ret

; E=0 FLOOR / 1 blocked / 2 swimming. BUOY=13 is always blocked.
JohtoDragonsDenSurfDecision379B::
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .target
    call JohtoDragonsDenCurrentRole379B
    cp 3
    ret z
.target
    call JohtoDragonsDenRoleAhead379B
    cp 2
    jr z, .water
    cp 14
    jr z, .water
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
.water
    ld e, 2
    ret

JohtoDragonsDenLandDecision379B::
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .directionOK
    call JohtoDragonsDenCurrentRole379B
    cp 3
    ret z
.directionOK
    call JohtoDragonsDenSurfDecision379B
    ld a, e
    and a
    ret z
    cp 2
    jr nz, .special
    ld a, [wWalkBikeSurfState]
    cp 2
    jr z, .pass
    ld e, 1
    ret
.special
    call JohtoDragonsDenRoleAhead379B
    cp 7
    jr z, .pass
    cp 8
    jr z, .pass
    cp 15 ; Crystal DOOR
    ret nz
.pass
    ld e, 0
    ret

; Surf initiation cannot start on a live whirlpool or buoy.
JohtoDragonsDenWaterAhead379B::
    call JohtoDragonsDenRoleAhead379B
    cp 2
    jr z, .yes
    and a
    ret
.yes
    scf
    ret
JohtoDragonsDenBike379B::
    call JohtoDragonsDenCurrentRole379B
    and a
    jr z, .yes
    cp 6
    jr z, .yes
    and a
    ret
.yes
    scf
    ret
JohtoDragonsDenReverseRole379B::
    call JohtoDragonsDenRoleAhead379B
    ld e, a
    ret

JohtoDragonsDen1FRoles379B:
    INCBIN "data/johto_dragons_den_stage/DragonsDen1F.gold_roles.bin"
ASSERT @ - JohtoDragonsDen1FRoles379B == 10 * 18
JohtoDragonsDenB1FRoles379B:
    INCBIN "data/johto_dragons_den_stage/DragonsDenB1F.crystal_roles.bin"
ASSERT @ - JohtoDragonsDenB1FRoles379B == 40 * 36
JohtoDragonShrineRoles379C:
    INCBIN "data/johto_dragons_den_stage/DragonShrine.crystal_roles.bin"
ASSERT @ - JohtoDragonShrineRoles379C == 10 * 10
