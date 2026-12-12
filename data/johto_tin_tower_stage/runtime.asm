; REF-388A native Gold tower family: source geometry, no NPC/events.
JohtoEcruteakTinTowerEntranceRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/EcruteakTinTowerEntrance.gold.blk"
ASSERT @ - JohtoEcruteakTinTowerEntranceRuntimeBlocks == 90
JohtoEcruteakTinTowerEntranceRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoEcruteakTinTowerEntranceRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoEcruteakTinTowerEntranceRuntimeObjects
ASSERT @ - JohtoEcruteakTinTowerEntranceRuntimeHeader == 12
JohtoEcruteakTinTowerEntranceRuntimeObjects::
    db $00
    db 5
    db 17, 4, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 17, 5, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 17, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 17, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoEcruteakTinTowerEntranceRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/EcruteakTinTowerEntrance.gold_roles.bin"
ASSERT @ - JohtoEcruteakTinTowerEntranceRuntimeRoles == 360
JohtoEcruteakTinTowerBackEntranceRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/EcruteakTinTowerBackEntrance.gold.blk"
ASSERT @ - JohtoEcruteakTinTowerBackEntranceRuntimeBlocks == 16
JohtoEcruteakTinTowerBackEntranceRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 4
    dw JohtoEcruteakTinTowerBackEntranceRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoEcruteakTinTowerBackEntranceRuntimeObjects
ASSERT @ - JohtoEcruteakTinTowerBackEntranceRuntimeHeader == 12
JohtoEcruteakTinTowerBackEntranceRuntimeObjects::
    db $00
    db 3
    db 4, 7, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 5, 7, 8, JOHTO_REGISTERED_WARP_SELECTOR
    db 4, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoEcruteakTinTowerBackEntranceRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/EcruteakTinTowerBackEntrance.gold_roles.bin"
ASSERT @ - JohtoEcruteakTinTowerBackEntranceRuntimeRoles == 64
JohtoTinTower1FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower1F.gold.blk"
ASSERT @ - JohtoTinTower1FRuntimeBlocks == 90
JohtoTinTower1FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower1FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower1FRuntimeObjects
ASSERT @ - JohtoTinTower1FRuntimeHeader == 12
JohtoTinTower1FRuntimeObjects::
    db $00
    db 3
    db 15, 9, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 10, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 10, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower1FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower1F.gold_roles.bin"
ASSERT @ - JohtoTinTower1FRuntimeRoles == 360
JohtoTinTower2FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower2F.gold.blk"
ASSERT @ - JohtoTinTower2FRuntimeBlocks == 90
JohtoTinTower2FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower2FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower2FRuntimeObjects
ASSERT @ - JohtoTinTower2FRuntimeHeader == 12
JohtoTinTower2FRuntimeObjects::
    db $00
    db 2
    db 14, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 10, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower2FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower2F.gold_roles.bin"
ASSERT @ - JohtoTinTower2FRuntimeRoles == 360
JohtoTinTower3FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower3F.gold.blk"
ASSERT @ - JohtoTinTower3FRuntimeBlocks == 90
JohtoTinTower3FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower3FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower3FRuntimeObjects
ASSERT @ - JohtoTinTower3FRuntimeHeader == 12
JohtoTinTower3FRuntimeObjects::
    db $00
    db 2
    db 14, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 16, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower3FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower3F.gold_roles.bin"
ASSERT @ - JohtoTinTower3FRuntimeRoles == 360
JohtoTinTower4FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower4F.gold.blk"
ASSERT @ - JohtoTinTower4FRuntimeBlocks == 90
JohtoTinTower4FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower4FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower4FRuntimeObjects
ASSERT @ - JohtoTinTower4FRuntimeHeader == 12
JohtoTinTower4FRuntimeObjects::
    db $00
    db 4
    db 4, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 2, 16, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 14, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower4FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower4F.gold_roles.bin"
ASSERT @ - JohtoTinTower4FRuntimeRoles == 360
JohtoTinTower5FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower5F.gold.blk"
ASSERT @ - JohtoTinTower5FRuntimeBlocks == 90
JohtoTinTower5FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower5FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower5FRuntimeObjects
ASSERT @ - JohtoTinTower5FRuntimeHeader == 12
JohtoTinTower5FRuntimeObjects::
    db $00
    db 4
    db 15, 11, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 4, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 14, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower5FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower5F.gold_roles.bin"
ASSERT @ - JohtoTinTower5FRuntimeRoles == 360
JohtoTinTower6FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower6F.gold.blk"
ASSERT @ - JohtoTinTower6FRuntimeBlocks == 90
JohtoTinTower6FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower6FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower6FRuntimeObjects
ASSERT @ - JohtoTinTower6FRuntimeHeader == 12
JohtoTinTower6FRuntimeObjects::
    db $00
    db 2
    db 9, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 11, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower6FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower6F.gold_roles.bin"
ASSERT @ - JohtoTinTower6FRuntimeRoles == 360
JohtoTinTower7FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower7F.gold.blk"
ASSERT @ - JohtoTinTower7FRuntimeBlocks == 90
JohtoTinTower7FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower7FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower7FRuntimeObjects
ASSERT @ - JohtoTinTower7FRuntimeHeader == 12
JohtoTinTower7FRuntimeObjects::
    db $00
    db 5
    db 9, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 12, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 8, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 6, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower7FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower7F.gold_roles.bin"
ASSERT @ - JohtoTinTower7FRuntimeRoles == 360
JohtoTinTower8FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower8F.gold.blk"
ASSERT @ - JohtoTinTower8FRuntimeBlocks == 90
JohtoTinTower8FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower8FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower8FRuntimeObjects
ASSERT @ - JohtoTinTower8FRuntimeHeader == 12
JohtoTinTower8FRuntimeObjects::
    db $00
    db 6
    db 5, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 11, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 16, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 10, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 14, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 6, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower8FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower8F.gold_roles.bin"
ASSERT @ - JohtoTinTower8FRuntimeRoles == 360
JohtoTinTower9FRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTower9F.gold.blk"
ASSERT @ - JohtoTinTower9FRuntimeBlocks == 90
JohtoTinTower9FRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTower9FRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTower9FRuntimeObjects
ASSERT @ - JohtoTinTower9FRuntimeHeader == 12
JohtoTinTower9FRuntimeObjects::
    db $00
    db 7
    db 3, 12, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 5, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 12, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 16, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 6, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 8, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTower9FRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTower9F.gold_roles.bin"
ASSERT @ - JohtoTinTower9FRuntimeRoles == 360
JohtoTinTowerRoofRuntimeBlocks:: INCBIN "data/johto_tin_tower_stage/TinTowerRoof.gold.blk"
ASSERT @ - JohtoTinTowerRoofRuntimeBlocks == 90
JohtoTinTowerRoofRuntimeHeader::
    db JOHTO_TOWER
    db 9, 10
    dw JohtoTinTowerRoofRuntimeBlocks
    dw JohtoTinText388A
    dw JohtoTinScript388A
    db 0
    dw JohtoTinTowerRoofRuntimeObjects
ASSERT @ - JohtoTinTowerRoofRuntimeHeader == 12
JohtoTinTowerRoofRuntimeObjects::
    db $00
    db 1
    db 13, 9, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTinTowerRoofRuntimeRoles:: INCBIN "data/johto_tin_tower_stage/TinTowerRoof.gold_roles.bin"
ASSERT @ - JohtoTinTowerRoofRuntimeRoles == 360
JohtoTinText388A:
JohtoTinScript388A:
    call EnableAutoTextBoxDrawing
    ret
JohtoTinTraditionalGFX388A:: INCBIN "data/johto_tin_tower_stage/traditional_house.gold_96tiles.2bpp"
ASSERT @ - JohtoTinTraditionalGFX388A == $600
JohtoTinTraditionalMeta388A:: INCBIN "data/johto_tin_tower_stage/traditional_house.gold_metatiles.bin"
ASSERT @ - JohtoTinTraditionalMeta388A == 1024

; B=y, C=x. Fail closed on unknown map or out-of-bounds.
JohtoTinRole388A:
    ld a, [wCurLocalMapID]
    cp JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID
    jp z, .map0
    cp JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID
    jp z, .map1
    cp JOHTO_TIN_TOWER_1F_LOCAL_ID
    jp z, .map2
    cp JOHTO_TIN_TOWER_2F_LOCAL_ID
    jp z, .map3
    cp JOHTO_TIN_TOWER_3F_LOCAL_ID
    jp z, .map4
    cp JOHTO_TIN_TOWER_4F_LOCAL_ID
    jp z, .map5
    cp JOHTO_TIN_TOWER_5F_LOCAL_ID
    jp z, .map6
    cp JOHTO_TIN_TOWER_6F_LOCAL_ID
    jp z, .map7
    cp JOHTO_TIN_TOWER_7F_LOCAL_ID
    jp z, .map8
    cp JOHTO_TIN_TOWER_8F_LOCAL_ID
    jp z, .map9
    cp JOHTO_TIN_TOWER_9F_LOCAL_ID
    jp z, .map10
    cp JOHTO_TIN_TOWER_ROOF_LOCAL_ID
    jp z, .map11
    jp .wall
.map0
    ld hl, JohtoEcruteakTinTowerEntranceRuntimeRoles
    jp .large
.map1
    ld hl, JohtoEcruteakTinTowerBackEntranceRuntimeRoles
    jp .small
.map2
    ld hl, JohtoTinTower1FRuntimeRoles
    jp .large
.map3
    ld hl, JohtoTinTower2FRuntimeRoles
    jp .large
.map4
    ld hl, JohtoTinTower3FRuntimeRoles
    jp .large
.map5
    ld hl, JohtoTinTower4FRuntimeRoles
    jp .large
.map6
    ld hl, JohtoTinTower5FRuntimeRoles
    jp .large
.map7
    ld hl, JohtoTinTower6FRuntimeRoles
    jp .large
.map8
    ld hl, JohtoTinTower7FRuntimeRoles
    jp .large
.map9
    ld hl, JohtoTinTower8FRuntimeRoles
    jp .large
.map10
    ld hl, JohtoTinTower9FRuntimeRoles
    jp .large
.map11
    ld hl, JohtoTinTowerRoofRuntimeRoles
    jp .large
.large
    ld d, 18
    ld e, 20
    jr .bounds
.small
    ld d, 8
    ld e, 8
.bounds
    ld a, b
    cp d
    jr nc, .wall
    ld a, c
    cp e
    jr nc, .wall
    ld d, 0
    push de
    ld e, c
    add hl, de
    pop de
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
.wall
    ld a, 1
    ret

; B=y, C=x for next position. Carry indicates valid direction, not passability.
JohtoTinTarget388A:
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
    jr .ok
.up
    dec b
    jr .ok
.down
    inc b
    jr .ok
.left
    dec c
.ok
    scf
    ret
.bad
    and a
    ret
JohtoTinEdge388A::
    call JohtoTinTarget388A
    ld e, 1
    ret nc
    ld a, [wCurLocalMapID]
    cp JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID
    jr z, .small
    ld a, b
    cp 18
    ret nc
    ld a, c
    cp 20
    ret nc
    jr .ok
.small
    ld a, b
    cp 8
    ret nc
    ld a, c
    cp 8
    ret nc
.ok
    ld e, 0
    ret

; Ordinary walking: reject WALL and entering a ledge against its Gold facing.
; Actual two-cell jump executes via the shared native coordinate hop executor.
JohtoTinLand388A::
    call JohtoTinTarget388A
    jr nc, .blocked
    call JohtoTinRole388A
    and a
    jr z, .allow
    cp 4
    jr z, .allow
    cp 14
    jr z, .allow
    cp 26
    jr z, .allow
    cp 28
    jr z, .allow
    ld c, a
    ld a, [wPlayerDirection]
    ld b, a
    ld a, c
    cp 8 ; HOP_DOWN
    jr z, .down
    cp 9 ; HOP_DOWN_LEFT
    jr z, .downLeft
    cp 22 ; HOP_LEFT
    jr z, .left
    cp 23 ; HOP_RIGHT
    jr z, .right
    cp 24 ; HOP_DOWN_RIGHT
    jr z, .downRight
    jr .blocked
.downLeft
    ld a, b
    cp PLAYER_DIR_RIGHT
    jr z, .blocked
    jr .down
.downRight
    ld a, b
    cp PLAYER_DIR_LEFT
    jr z, .blocked
.down
    ld a, b
    cp PLAYER_DIR_UP
    jr z, .blocked
    jr .allow
.left
    ld a, b
    cp PLAYER_DIR_RIGHT
    jr z, .blocked
    jr .allow
.right
    ld a, b
    cp PLAYER_DIR_LEFT
    jr z, .blocked
.allow
    ld e, 0
    ret
.blocked
    ld e, 1
    ret

; Called after a registered object matched, not for arbitrary tiles.
JohtoTinCurrentRole388A:
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    jp JohtoTinRole388A
JohtoTinMode388A::
    call JohtoTinCurrentRole388A
    ld e, 2
    cp 4
    ret z
    cp 26
    ret z
    ld e, 1
    ret
JohtoTinCarpet388A::
    call JohtoTinCurrentRole388A
    ld e, 0
    cp 14
    jr z, .down
    cp 28
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_RIGHT
    jr .check
.down
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
.check
    ret nz
    ld e, 1
    ret

; City ingress only: two north-facing doors and the paired internal LEFT carpet.
; Stand on either rear carpet, including lateral lane change, before colliding LEFT.
JohtoTinCityBefore388A::
    ld e, 0
    ld a, [wXCoord]
    cp 18
    jr z, .front
    cp 37
    jr z, .tower
    cp 21
    jr z, .fromEast
    cp 20
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .laneDown
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wYCoord]
    cp 3
    jr .check
.laneDown
    ld a, [wYCoord]
    cp 2
    jr .check
.fromEast
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_LEFT
    ret nz
    ld a, [wYCoord]
    cp 2
    jr z, .yes
    cp 3
    jr .check
.front
    ld a, [wYCoord]
    cp 12
    ret nz
    jr .up
.tower
    ld a, [wYCoord]
    cp 8
    ret nz
.up
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
.check
    ret nz
.yes
    ld e, 1
    ret
JohtoTinCityMode388A::
    ld e, 0
    ld a, [wXCoord]
    cp 20
    jr z, .carpet
    cp 18
    jr z, .front
    cp 37
    ret nz
    ld a, [wYCoord]
    cp 7
    jr .door
.front
    ld a, [wYCoord]
    cp 11
.door
    ret nz
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    inc e
    ret
.carpet
    ld a, [wYCoord]
    cp 2
    jr z, .stand
    cp 3
    ret nz
.stand
    ld e, 1
    ret
JohtoTinCityCarpet388A::
    ld e, 0
    ld a, [wXCoord]
    cp 20
    ret nz
    ld a, [wYCoord]
    cp 2
    jr z, .face
    cp 3
    ret nz
.face
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_LEFT
    ret nz
    ld e, 1
    ret
