; REF-393A Gold underground: key door open, all 11 switch doors open; REF-394A elevator enabled.
JohtoGoldenrodUndergroundRuntimeBlocks:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodUnderground.gold.blk"
ASSERT @ - JohtoGoldenrodUndergroundRuntimeBlocks == 270
JohtoGoldenrodUndergroundRuntimeHeader::
    db JOHTO_GOLDENROD_UNDERGROUND_GATE
    db 18, 15
    dw JohtoGoldenrodUndergroundRuntimeBlocks
    dw JohtoUndergroundText393A
    dw JohtoUndergroundScript393A
    db 0
    dw JohtoGoldenrodUndergroundRuntimeObjects
ASSERT @ - JohtoGoldenrodUndergroundRuntimeHeader == 12
JohtoGoldenrodUndergroundRuntimeObjects::
    db $00
    db 6
    db 2, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 34, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 LADDER
    db 6, 18, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 DOOR
    db 31, 21, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 WARP_CARPET_DOWN
    db 31, 22, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 WARP_CARPET_DOWN
    db 27, 22, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 LADDER
    db 0, 0
JohtoGoldenrodUndergroundRuntimeRoles:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodUnderground.gold_roles.bin"
ASSERT @ - JohtoGoldenrodUndergroundRuntimeRoles == 1080
JohtoGoldenrodUndergroundSwitchRoomEntrancesOriginalBlocks:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodUndergroundSwitchRoomEntrances.gold.blk"
JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeBlocks:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodUndergroundSwitchRoomEntrances.runtime.blk"
ASSERT @ - JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeBlocks == 270
JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM
    db 18, 15
    dw JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeBlocks
    dw JohtoUndergroundText393A
    dw JohtoUndergroundScript393A
    db 0
    dw JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeObjects
ASSERT @ - JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeHeader == 12
JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeObjects::
    db $00
    db 9
    db 3, 23, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 10, 22, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 DOOR
    db 10, 23, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 DOOR
    db 25, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 LADDER
    db 29, 4, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 WARP_CARPET_DOWN
    db 29, 5, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 WARP_CARPET_DOWN
    db 25, 21, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 LADDER
    db 29, 20, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #8 WARP_CARPET_DOWN
    db 29, 21, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9 WARP_CARPET_DOWN
    db 0, 0
JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeRoles:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodUndergroundSwitchRoomEntrances.runtime_roles.bin"
ASSERT @ - JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeRoles == 1080
JohtoGoldenrodDeptStoreB1FOriginalBlocks:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodDeptStoreB1F.gold.blk"
JohtoGoldenrodDeptStoreB1FRuntimeBlocks:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodDeptStoreB1F.runtime.blk"
ASSERT @ - JohtoGoldenrodDeptStoreB1FRuntimeBlocks == 90
JohtoGoldenrodDeptStoreB1FRuntimeHeader::
    db JOHTO_ROCKET_UNDERGROUND
    db 9, 10
    dw JohtoGoldenrodDeptStoreB1FRuntimeBlocks
    dw JohtoUndergroundText393A
    dw JohtoUndergroundScript393A
    db 0
    dw JohtoGoldenrodDeptStoreB1FRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStoreB1FRuntimeHeader == 12
JohtoGoldenrodDeptStoreB1FRuntimeObjects::
    db $00
    db 3
    db 2, 17, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 4, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_UP (active elevator)
    db 4, 10, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 WARP_CARPET_UP (active elevator)
    db 0, 0
JohtoGoldenrodDeptStoreB1FRuntimeRoles:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodDeptStoreB1F.runtime_roles.bin"
ASSERT @ - JohtoGoldenrodDeptStoreB1FRuntimeRoles == 360
JohtoGoldenrodUndergroundWarehouseRuntimeBlocks:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodUndergroundWarehouse.gold.blk"
ASSERT @ - JohtoGoldenrodUndergroundWarehouseRuntimeBlocks == 90
JohtoGoldenrodUndergroundWarehouseRuntimeHeader::
    db JOHTO_ROCKET_UNDERGROUND
    db 9, 10
    dw JohtoGoldenrodUndergroundWarehouseRuntimeBlocks
    dw JohtoUndergroundText393A
    dw JohtoUndergroundScript393A
    db 0
    dw JohtoGoldenrodUndergroundWarehouseRuntimeObjects
ASSERT @ - JohtoGoldenrodUndergroundWarehouseRuntimeHeader == 12
JohtoGoldenrodUndergroundWarehouseRuntimeObjects::
    db $00
    db 3
    db 12, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 12, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 2, 17, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 0, 0
JohtoGoldenrodUndergroundWarehouseRuntimeRoles:: INCBIN "data/johto_goldenrod_underground_stage/GoldenrodUndergroundWarehouse.gold_roles.bin"
ASSERT @ - JohtoGoldenrodUndergroundWarehouseRuntimeRoles == 360
JohtoUndergroundText393A:
JohtoUndergroundScript393A:
    call EnableAutoTextBoxDrawing
    ret
JohtoUndergroundGrid393A:
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID
    jr z, .map186
    cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID
    jr z, .map187
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    jr z, .map188
    cp JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID
    jr z, .map189
    and a
    ret
.map186
    ld hl, JohtoGoldenrodUndergroundRuntimeRoles
    ld de, $1e24
    scf
    ret
.map187
    ld hl, JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeRoles
    ld de, $1e24
    scf
    ret
.map188
    ld hl, JohtoGoldenrodDeptStoreB1FRuntimeRoles
    ld de, $1412
    scf
    ret
.map189
    ld hl, JohtoGoldenrodUndergroundWarehouseRuntimeRoles
    ld de, $1412
    scf
    ret
JohtoUndergroundTarget393A:
    call JohtoUndergroundGrid393A
    ret nc
    ld a, [wYCoord]
    cp e
    jr nc, .bad
    ld b, a
    ld a, [wXCoord]
    cp d
    jr nc, .bad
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
    jr .check
.up
    dec b
    jr .check
.down
    inc b
    jr .check
.left
    dec c
.check
    ld a, b
    cp e
    jr nc, .bad
    ld a, c
    cp d
    jr nc, .bad
    scf
    ret
.bad
    and a
    ret
JohtoUndergroundEdge393A::
    call JohtoUndergroundTarget393A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoUndergroundRole393A:
    ld a, d
    ld d, 0
    ld e, c
    add hl, de
    ld e, a
    ld a, b
    and a
    jr z, .done
.row
    add hl, de
    dec a
    jr nz, .row
.done
    ld a, [hl]
    ret
JohtoUndergroundLand393A::
    call JohtoUndergroundTarget393A
    jr nc, .blocked
    call JohtoUndergroundRole393A
    and a
    jr z, .allowed
    cp 4 ; LADDER
    jr z, .allowed
    cp 14 ; DOWN carpet
    jr z, .allowed
    cp 32 ; UP carpet at B1F elevator
    jr z, .allowed
    cp 11 ; DOOR, only from south
    jr nz, .blocked
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoUndergroundMode393A::
    ld e, 1
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID
    jp z, .mode186
    cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID
    jp z, .mode187
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    jp z, .mode188
    cp JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID
    jp z, .mode189
    ret
.mode186
    ld a, [wXCoord]
    cp 3
    jr nz, .next186_0
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next186_0
    ld a, [wXCoord]
    cp 3
    jr nz, .next186_1
    ld a, [wYCoord]
    cp 34
    jp z, .warp
.next186_1
    ld a, [wXCoord]
    cp 18
    jr nz, .next186_2
    ld a, [wYCoord]
    cp 6
    jp z, .door
.next186_2
    ld a, [wXCoord]
    cp 22
    jr nz, .next186_5
    ld a, [wYCoord]
    cp 27
    jp z, .warp
.next186_5
    ret
.mode187
    ld a, [wXCoord]
    cp 23
    jr nz, .next187_0
    ld a, [wYCoord]
    cp 3
    jp z, .warp
.next187_0
    ld a, [wXCoord]
    cp 22
    jr nz, .next187_1
    ld a, [wYCoord]
    cp 10
    jp z, .door
.next187_1
    ld a, [wXCoord]
    cp 23
    jr nz, .next187_2
    ld a, [wYCoord]
    cp 10
    jp z, .door
.next187_2
    ld a, [wXCoord]
    cp 5
    jr nz, .next187_3
    ld a, [wYCoord]
    cp 25
    jp z, .warp
.next187_3
    ld a, [wXCoord]
    cp 21
    jr nz, .next187_6
    ld a, [wYCoord]
    cp 25
    jp z, .warp
.next187_6
    ret
.mode188
    ld a, [wXCoord]
    cp 17
    jr nz, .next188_0
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next188_0
    ret
.mode189
    ld a, [wXCoord]
    cp 17
    jr nz, .next189_2
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next189_2
    ret
.door
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
.warp
    ld e, 2
    ret
JohtoUndergroundCarpet393A::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    jr nz, .oldCarpet394A
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wYCoord]
    cp 4
    ret nz
    ld a, [wXCoord]
    cp 9
    jr z, .yesB1394A
    cp 10
    ret nz
.yesB1394A
    ld e, 1
    ret
.oldCarpet394A
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID
    jr z, .map186
    cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID
    jr z, .map187
    cp JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID
    jr z, .map189
    ret
.map186
    ld a, [wXCoord]
    cp 21
    jr nz, .next186_0
    ld a, [wYCoord]
    cp 31
    jr z, .yes
.next186_0
    ld a, [wXCoord]
    cp 22
    jr nz, .next186_1
    ld a, [wYCoord]
    cp 31
    jr z, .yes
.next186_1
    ret
.map187
    ld a, [wXCoord]
    cp 4
    jr nz, .next187_0
    ld a, [wYCoord]
    cp 29
    jr z, .yes
.next187_0
    ld a, [wXCoord]
    cp 5
    jr nz, .next187_1
    ld a, [wYCoord]
    cp 29
    jr z, .yes
.next187_1
    ld a, [wXCoord]
    cp 20
    jr nz, .next187_2
    ld a, [wYCoord]
    cp 29
    jr z, .yes
.next187_2
    ld a, [wXCoord]
    cp 21
    jr nz, .next187_3
    ld a, [wYCoord]
    cp 29
    jr z, .yes
.next187_3
    ret
.map189
    ld a, [wXCoord]
    cp 2
    jr nz, .next189_0
    ld a, [wYCoord]
    cp 12
    jr z, .yes
.next189_0
    ld a, [wXCoord]
    cp 3
    jr nz, .next189_1
    ld a, [wYCoord]
    cp 12
    jr z, .yes
.next189_1
    ret
.yes
    ld e, 1
    ret
JohtoUndergroundGateGFX393A:: INCBIN "data/johto_goldenrod_underground_stage/gate.gold_96tiles.2bpp"
ASSERT @ - JohtoUndergroundGateGFX393A == $600
JohtoUndergroundGateMeta393A:: INCBIN "data/johto_goldenrod_underground_stage/gate.gold_metatiles.bin"
ASSERT @ - JohtoUndergroundGateMeta393A == $400
