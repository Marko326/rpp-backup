; REF-385C: native outdoor pair and two buildings. All original exits except Center 2F.
JohtoRoute28385BBlocks:: INCBIN "data/johto_silver_cave_stage/Route28.gold.blk"
ASSERT @ - JohtoRoute28385BBlocks == 180
JohtoRoute28385BHeader::
    db JOHTO_ROUTE23
    db 9, 20
    dw JohtoRoute28385BBlocks
    dw JohtoSilver385BText
    dw JohtoSilver385BScript
    db WEST
    db JOHTO_RUNTIME_MAP_HANDLE
    dw JohtoSilverCaveOutside385BBlocks + 137
    dw wOverworldMap
    db 12, 20, 18, 39
    dw wOverworldMap + 46
    dw JohtoRoute28385BObjects
ASSERT @ - JohtoRoute28385BHeader == 23
JohtoRoute28385BObjects::
    db $2c
    db 2
    db 3, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 5, 33, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoRoute28385BRoles:: INCBIN "data/johto_silver_cave_stage/Route28.gold_roles.bin"
JohtoRoute28385BLand:: INCBIN "data/johto_silver_cave_stage/Route28.385b_land.bin"
JohtoRoute28385BWater:: INCBIN "data/johto_silver_cave_stage/Route28.385b_surf.bin"
JohtoSilverCaveOutside385BBlocks:: INCBIN "data/johto_silver_cave_stage/SilverCaveOutside.gold.blk"
ASSERT @ - JohtoSilverCaveOutside385BBlocks == 360
JohtoSilverCaveOutside385BHeader::
    db JOHTO_ROUTE23
    db 18, 20
    dw JohtoSilverCaveOutside385BBlocks
    dw JohtoSilver385BText
    dw JohtoSilver385BScript
    db EAST
    db JOHTO_RUNTIME_MAP_HANDLE
    dw JohtoRoute28385BBlocks
    dw wOverworldMap + 335
    db 9, 20, $ee, 0
    dw wOverworldMap + 27
    dw JohtoSilverCaveOutside385BObjects
ASSERT @ - JohtoSilverCaveOutside385BHeader == 23
JohtoSilverCaveOutside385BObjects::
    db $2c
    db 2
    db 19, 23, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 11, 18, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSilverCaveOutside385BRoles:: INCBIN "data/johto_silver_cave_stage/SilverCaveOutside.gold_roles.bin"
JohtoSilverCaveOutside385BLand:: INCBIN "data/johto_silver_cave_stage/SilverCaveOutside.385b_land.bin"
JohtoSilverCaveOutside385BWater:: INCBIN "data/johto_silver_cave_stage/SilverCaveOutside.385b_surf.bin"
JohtoSilverCavePokecenter1F385BBlocks:: INCBIN "data/johto_silver_cave_stage/SilverCavePokecenter1F.gold.blk"
ASSERT @ - JohtoSilverCavePokecenter1F385BBlocks == 20
JohtoSilverCavePokecenter1F385BHeader::
    db JOHTO_INDIGO_PLATEAU
    db 4, 5
    dw JohtoSilverCavePokecenter1F385BBlocks
    dw JohtoSilver385BText
    dw JohtoSilver385BScript
    db 0
    dw JohtoSilverCavePokecenter1F385BObjects
ASSERT @ - JohtoSilverCavePokecenter1F385BHeader == 12
JohtoSilverCavePokecenter1F385BObjects::
    db $00
    db 3
    db 7, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSilverCavePokecenter1F385BRoles:: INCBIN "data/johto_silver_cave_stage/SilverCavePokecenter1F.gold_roles.bin"
JohtoSilverCavePokecenter1F385BLand:: INCBIN "data/johto_silver_cave_stage/SilverCavePokecenter1F.385b_land.bin"
JohtoSilverCavePokecenter1F385BWater:: INCBIN "data/johto_silver_cave_stage/SilverCavePokecenter1F.385b_surf.bin"
JohtoRoute28SteelWingHouse385BBlocks:: INCBIN "data/johto_silver_cave_stage/Route28SteelWingHouse.gold.blk"
ASSERT @ - JohtoRoute28SteelWingHouse385BBlocks == 16
JohtoRoute28SteelWingHouse385BHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoRoute28SteelWingHouse385BBlocks
    dw JohtoSilver385BText
    dw JohtoSilver385BScript
    db 0
    dw JohtoRoute28SteelWingHouse385BObjects
ASSERT @ - JohtoRoute28SteelWingHouse385BHeader == 12
JohtoRoute28SteelWingHouse385BObjects::
    db $00
    db 2
    db 7, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoRoute28SteelWingHouse385BRoles:: INCBIN "data/johto_silver_cave_stage/Route28SteelWingHouse.gold_roles.bin"
JohtoRoute28SteelWingHouse385BLand:: INCBIN "data/johto_silver_cave_stage/Route28SteelWingHouse.385b_land.bin"
JohtoRoute28SteelWingHouse385BWater:: INCBIN "data/johto_silver_cave_stage/Route28SteelWingHouse.385b_surf.bin"
JohtoSilver385BText:
JohtoSilver385BScript:
    call EnableAutoTextBoxDrawing
    ret
JohtoSilverHouse385BGFX::
    INCBIN "data/johto_silver_cave_stage/house.gold_96tiles.2bpp"
JohtoSilverHouse385BMeta::
    INCBIN "data/johto_silver_cave_stage/house.gold_metatiles.bin"
JohtoSilverOutside385CTable:
    db 40, 18
    dw JohtoRoute28385BRoles, JohtoRoute28385BLand, JohtoRoute28385BWater
    db 40, 36
    dw JohtoSilverCaveOutside385BRoles, JohtoSilverCaveOutside385BLand, JohtoSilverCaveOutside385BWater
    db 10, 8
    dw JohtoSilverCavePokecenter1F385BRoles, JohtoSilverCavePokecenter1F385BLand, JohtoSilverCavePokecenter1F385BWater
    db 8, 8
    dw JohtoRoute28SteelWingHouse385BRoles, JohtoRoute28SteelWingHouse385BLand, JohtoRoute28SteelWingHouse385BWater
; State -> map descriptor. Inputs read from RAM; A/flags are volatile across farcalls.
JohtoSilverOutside385CDescriptor:
    ld a, [wCurLocalMapID]
    sub JOHTO_ROUTE_28_LOCAL_ID
    cp 4
    jr nc, .bad
    add a, a
    add a, a
    add a, a
    ld e, a
    ld d, 0
    ld hl, JohtoSilverOutside385CTable
    add hl, de
    scf
    ret
.bad
    and a
    ret
; Return HL descriptor, BC index. Carry iff current in bounds.
JohtoSilverOutside385CIndex:
    call JohtoSilverOutside385CDescriptor
    ret nc
    ld a, [hli]
    ld e, a
    ld d, 0
    ld a, [wYCoord]
    cp [hl]
    jr nc, .bad
    inc hl
    ld b, a
    ld a, [wXCoord]
    cp e
    jr nc, .bad
    ld c, a
    push hl
    ld h, 0
    ld l, c
    ld a, b
    and a
    jr z, .done
.row
    add hl, de
    dec a
    jr nz, .row
.done
    ld b, h
    ld c, l
    pop hl
    scf
    ret
.bad
    and a
    ret
; Return A = current role, 1 for invalid. Uses descriptor pointer.
JohtoSilverOutside385CRole:
    call JohtoSilverOutside385CIndex
    jr nc, .bad
    ld a, [hli]
    ld h, [hl]
    ld l, a
    add hl, bc
    ld a, [hl]
    ret
.bad
    ld a, 1
    ret
; E=0 land, E=1 blocked, E=2 water. Validate direction before testing masks.
JohtoSilverOutside385CStep::
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .dir
    cp PLAYER_DIR_DOWN
    jr z, .dir
    cp PLAYER_DIR_LEFT
    jr z, .dir
    cp PLAYER_DIR_RIGHT
    jr nz, .blocked
.dir
    push af
    call JohtoSilverOutside385CIndex
    jr nc, .invalid
    inc hl
    inc hl
    ld a, [hli]
    ld e, a
    ld a, [hli]
    ld d, a
    push hl
    ld h, d
    ld l, e
    add hl, bc
    ld e, [hl]
    pop hl
    ld a, [hli]
    ld h, [hl]
    ld l, a
    add hl, bc
    pop af
    ld d, a
    and [hl]
    jr nz, .water
    ld a, d
    and e
    jr z, .other
    ld e, 0
    ret
.water
    ld e, 2
    ret
.other
    ; D still holds the validated direction. Check dynamic terrain separately.
    jp JohtoSilverOutside385CExtraStep
.invalid
    pop af
.blocked
    ld e, 1
    ret
JohtoSilverOutside385CLand::
    call JohtoSilverOutside385CStep
    ld a, e
    cp 2
    ret nz
    ld e, 1
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    ld e, 0
    ret
JohtoSilverOutside385CWaterAhead::
    push de
    call JohtoSilverOutside385CIndex
    jr nc, .no
    inc hl
    inc hl
    inc hl
    inc hl
    ld a, [hli]
    ld h, [hl]
    ld l, a
    add hl, bc
    ld a, [wPlayerDirection]
    and [hl]
    jr z, .no
    pop de
    scf
    ret
.no
    pop de
    and a
    ret
; In-map wall collisions must not suppress the shared ledge executor.
JohtoSilverOutside385CEdge::
    call JohtoSilverOutside385CDescriptor
    jr nc, .deny
    ld a, [hli]
    ld b, a
    ld c, [hl]
    ld a, [wXCoord]
    cp b
    jr nc, .deny
    ld a, [wYCoord]
    cp c
    jr nc, .deny
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .deny
    ld a, [wXCoord]
    inc a
    cp b
    jr c, .allow
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    jr nz, .deny
    jr .seam
.left
    ld a, [wXCoord]
    and a
    jr nz, .allow
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_28_LOCAL_ID
    jr nz, .deny
.seam
    call JohtoSilverOutside385CStep
    ld a, e
    and a
    jr z, .allow
    jr .deny
.up
    ld a, [wYCoord]
    and a
    jr nz, .allow
    jr .deny
.down
    ld a, [wYCoord]
    inc a
    cp c
    jr c, .allow
.deny
    ld e, 1
    ret
.allow
    ld e, 0
    ret
; Actual matching Warp is separately verified by the registered router.
JohtoSilverOutside385CMode::
    call JohtoSilverOutside385CRole
    ld e, 1 ; collision-only by default, bypass legacy tile test
    cp 11 ; DOOR
    jr z, .door
    cp 10 ; CAVE
    ret nz
.door
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld e, 2
    ret
JohtoSilverOutside385CCarpet::
    call JohtoSilverOutside385CRole
    ld e, 0
    cp 14
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
JohtoSilverOutside385CArrival::
    call JohtoSilverOutside385CRole
    ld e, 0
    cp 11
    jr z, .step
    cp 10
    ret nz
.step
    ld e, D_DOWN
    ret
JohtoSilverOutside385CBike::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID
    jr z, .no
    cp JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID
    jr z, .no
    ld a, [wWalkBikeSurfState]
    cp 1
    jr z, .yes
    call JohtoSilverOutside385CRole
    ; Gold LAND_TILE permission, matching Route27/Tohjo's role-based bike.
    and a ; FLOOR
    jr z, .yes
    cp 3 ; UP_WALL
    jr z, .yes
    cp 5 ; TALL_GRASS
    jr z, .yes
    cp 8 ; HOP_DOWN
    jr z, .yes
    cp 9 ; HOP_DOWN_LEFT
    jr z, .yes
    cp 10 ; CAVE
    jr z, .yes
    cp 11 ; DOOR
    jr z, .yes
    cp 22 ; HOP_LEFT
    jr z, .yes
    cp 23 ; HOP_RIGHT
    jr z, .yes
    cp 24 ; HOP_DOWN_RIGHT
    jr z, .yes
.no
    and a
    ret
.yes
    scf
    ret
JohtoSilverOutside385CExtraStep::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    jr nz, .no
    ld hl, JohtoSilverCutSteps385C
.scan
    ld a, [hli]
    cp $ff
    jr z, .no
    ld b, a
    ld a, [wYCoord]
    cp b
    jr nz, .skip5
    ld a, [hli]
    ld b, a
    ld a, [wXCoord]
    cp b
    jr nz, .skip4
    ld a, [hli]
    ld b, a
    ld a, [wPlayerDirection]
    cp b
    jr nz, .skip3
    ld a, [hli] ; block Y
    ld b, a
    ld a, [hli] ; block X
    ld c, a
    ld a, [hl] ; exact cleared original block
    push af
    ld hl, wOverworldMap + 3 * 26 + 3
    ld de, 26
    ld a, b
    and a
    jr z, .column
.row
    add hl, de
    dec a
    jr nz, .row
.column
    ld b, 0
    add hl, bc
    pop af
    cp [hl]
    jr nz, .no
    ld e, 0
    ret
.skip5
    inc hl
.skip4
    inc hl
.skip3
    inc hl
    inc hl
    inc hl
    jr .scan
.no
    ld e, 1
    ret
JohtoSilverCutSteps385C:
    db 23, 34, 4, 11, 17, 110
    db 24, 34, 8, 11, 17, 110
    db 23, 34, 8, 11, 17, 110
    db 22, 34, 4, 11, 17, 110
    db 24, 31, 2, 12, 15, 76
    db 24, 30, 1, 12, 15, 76
    db 24, 31, 4, 12, 15, 76
    db 25, 31, 8, 12, 15, 76
    db 24, 31, 8, 12, 15, 76
    db 23, 31, 4, 12, 15, 76
    db $ff

JohtoSilver385BStep::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CStep
    callab JohtoSilverCave385CStep
    ret

JohtoSilver385BLand::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CLand
    callab JohtoSilverCave385CLand
    ret

JohtoSilver385BWaterAhead::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CWaterAhead
    callab JohtoSilverCave385CWaterAhead
    ret

JohtoSilver385BEdge::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CEdge
    callab JohtoSilverCave385CEdge
    ret

JohtoSilver385BMode::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CMode
    callab JohtoSilverCave385CMode
    ret

JohtoSilver385BCarpet::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CCarpet
    callab JohtoSilverCave385CCarpet
    ret

JohtoSilver385BArrival::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CArrival
    callab JohtoSilverCave385CArrival
    ret

JohtoSilver385BBike::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp c, JohtoSilverOutside385CBike
    callab JohtoSilverCave385CBike
    ret
