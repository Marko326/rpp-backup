; REF-395A: Gold port and ship preview.
JohtoOlivinePortRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/OlivinePort.gold.blk"
ASSERT @ - JohtoOlivinePortRuntimeBlocks == 180
JohtoOlivinePortRuntimeHeader::
    db JOHTO_PORT
    db 18, 10
    dw JohtoOlivinePortRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoOlivinePortRuntimeObjects
ASSERT @ - JohtoOlivinePortRuntimeHeader == 12
JohtoOlivinePortRuntimeObjects::
    db $0a
    db 2
    db 7, 11, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 23, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 0, 0
JohtoOlivinePortRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/OlivinePort.gold_roles.bin"
ASSERT @ - JohtoOlivinePortRuntimeRoles == 720
JohtoOlivinePortPassageRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/OlivinePortPassage.gold.blk"
ASSERT @ - JohtoOlivinePortPassageRuntimeBlocks == 90
JohtoOlivinePortPassageRuntimeHeader::
    db JOHTO_ROCKET_UNDERGROUND
    db 9, 10
    dw JohtoOlivinePortPassageRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoOlivinePortPassageRuntimeObjects
ASSERT @ - JohtoOlivinePortPassageRuntimeHeader == 12
JohtoOlivinePortPassageRuntimeObjects::
    db $00
    db 5
    db 0, 15, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_UP
    db 0, 16, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_UP
    db 4, 15, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 2, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 LADDER
    db 14, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 LADDER
    db 0, 0
JohtoOlivinePortPassageRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/OlivinePortPassage.gold_roles.bin"
ASSERT @ - JohtoOlivinePortPassageRuntimeRoles == 360
JohtoVermilionPortRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/VermilionPort.gold.blk"
ASSERT @ - JohtoVermilionPortRuntimeBlocks == 180
JohtoVermilionPortRuntimeHeader::
    db JOHTO_PORT
    db 18, 10
    dw JohtoVermilionPortRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoVermilionPortRuntimeObjects
ASSERT @ - JohtoVermilionPortRuntimeHeader == 12
JohtoVermilionPortRuntimeObjects::
    db $0a
    db 2
    db 5, 9, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 255, 255, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 dormant, original (7,17)
    db 0, 0
JohtoVermilionPortRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/VermilionPort.gold_roles.bin"
ASSERT @ - JohtoVermilionPortRuntimeRoles == 720
JohtoFastShip1FRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/FastShip1F.gold.blk"
ASSERT @ - JohtoFastShip1FRuntimeBlocks == 144
JohtoFastShip1FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 9, 16
    dw JohtoFastShip1FRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoFastShip1FRuntimeObjects
ASSERT @ - JohtoFastShip1FRuntimeHeader == 12
JohtoFastShip1FRuntimeObjects::
    db $00
    db 12
    db 1, 25, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 8, 27, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 8, 23, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 WARP_CARPET_DOWN
    db 8, 19, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 WARP_CARPET_DOWN
    db 8, 15, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 WARP_CARPET_DOWN
    db 15, 15, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 STAIRCASE
    db 15, 19, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 STAIRCASE
    db 15, 23, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #8 STAIRCASE
    db 15, 27, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9 STAIRCASE
    db 13, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #10 STAIRCASE
    db 12, 6, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #11 LADDER
    db 14, 30, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #12 LADDER
    db 0, 0
JohtoFastShip1FRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/FastShip1F.gold_roles.bin"
ASSERT @ - JohtoFastShip1FRuntimeRoles == 576
JohtoFastShipCabins_NNW_NNE_NERuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/FastShipCabins_NNW_NNE_NE.gold.blk"
ASSERT @ - JohtoFastShipCabins_NNW_NNE_NERuntimeBlocks == 64
JohtoFastShipCabins_NNW_NNE_NERuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 16, 4
    dw JohtoFastShipCabins_NNW_NNE_NERuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoFastShipCabins_NNW_NNE_NERuntimeObjects
ASSERT @ - JohtoFastShipCabins_NNW_NNE_NERuntimeHeader == 12
JohtoFastShipCabins_NNW_NNE_NERuntimeObjects::
    db $00
    db 3
    db 0, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 12, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 STAIRCASE
    db 24, 2, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 STAIRCASE
    db 0, 0
JohtoFastShipCabins_NNW_NNE_NERuntimeRoles:: INCBIN "data/johto_fast_ship_stage/FastShipCabins_NNW_NNE_NE.gold_roles.bin"
ASSERT @ - JohtoFastShipCabins_NNW_NNE_NERuntimeRoles == 256
JohtoFastShipCabins_SW_SSW_NWRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/FastShipCabins_SW_SSW_NW.gold.blk"
ASSERT @ - JohtoFastShipCabins_SW_SSW_NWRuntimeBlocks == 64
JohtoFastShipCabins_SW_SSW_NWRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 16, 4
    dw JohtoFastShipCabins_SW_SSW_NWRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoFastShipCabins_SW_SSW_NWRuntimeObjects
ASSERT @ - JohtoFastShipCabins_SW_SSW_NWRuntimeHeader == 12
JohtoFastShipCabins_SW_SSW_NWRuntimeObjects::
    db $00
    db 5
    db 0, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 19, 2, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 19, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 WARP_CARPET_DOWN
    db 31, 2, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 WARP_CARPET_DOWN
    db 31, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 WARP_CARPET_DOWN
    db 0, 0
JohtoFastShipCabins_SW_SSW_NWRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/FastShipCabins_SW_SSW_NW.gold_roles.bin"
ASSERT @ - JohtoFastShipCabins_SW_SSW_NWRuntimeRoles == 256
JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/FastShipCabins_SE_SSE_CaptainsCabin.gold.blk"
ASSERT @ - JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeBlocks == 85
JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 17, 5
    dw JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeObjects
ASSERT @ - JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeHeader == 12
JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeObjects::
    db $00
    db 6
    db 7, 2, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 7, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 19, 2, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 WARP_CARPET_DOWN
    db 19, 3, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 WARP_CARPET_DOWN
    db 33, 2, 9, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 WARP_CARPET_DOWN
    db 33, 3, 9, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 WARP_CARPET_DOWN
    db 0, 0
JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/FastShipCabins_SE_SSE_CaptainsCabin.gold_roles.bin"
ASSERT @ - JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeRoles == 340
JohtoFastShipB1FRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/FastShipB1F.gold.blk"
ASSERT @ - JohtoFastShipB1FRuntimeBlocks == 128
JohtoFastShipB1FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 8, 16
    dw JohtoFastShipB1FRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoFastShipB1FRuntimeObjects
ASSERT @ - JohtoFastShipB1FRuntimeHeader == 12
JohtoFastShipB1FRuntimeObjects::
    db $00
    db 2
    db 11, 5, 10, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 13, 31, 11, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 LADDER
    db 0, 0
JohtoFastShipB1FRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/FastShipB1F.gold_roles.bin"
ASSERT @ - JohtoFastShipB1FRuntimeRoles == 512
JohtoVermilionPortPassageRuntimeBlocks:: INCBIN "data/johto_fast_ship_stage/VermilionPortPassage.gold.blk"
ASSERT @ - JohtoVermilionPortPassageRuntimeBlocks == 90
JohtoVermilionPortPassageRuntimeHeader::
    db JOHTO_ROCKET_UNDERGROUND
    db 9, 10
    dw JohtoVermilionPortPassageRuntimeBlocks
    dw JohtoShipText395A
    dw JohtoShipText395A
    db 0
    dw JohtoVermilionPortPassageRuntimeObjects
ASSERT @ - JohtoVermilionPortPassageRuntimeHeader == 12
JohtoVermilionPortPassageRuntimeObjects::
    db $00
    db 5
    db 255, 255, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 dormant, original (15,0)
    db 255, 255, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 dormant, original (16,0)
    db 4, 15, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 2, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 LADDER
    db 14, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 LADDER
    db 0, 0
JohtoVermilionPortPassageRuntimeRoles:: INCBIN "data/johto_fast_ship_stage/VermilionPortPassage.gold_roles.bin"
ASSERT @ - JohtoVermilionPortPassageRuntimeRoles == 360
JohtoShipText395A:
    call EnableAutoTextBoxDrawing
    ret
JohtoShipGrid395A:
    ld a, [wCurLocalMapID]
    cp JOHTO_OLIVINE_PORT_LOCAL_ID
    jp z, .map60
    cp JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID
    jp z, .map61
    cp JOHTO_VERMILION_PORT_LOCAL_ID
    jp z, .map207
    cp JOHTO_FAST_SHIP_1F_LOCAL_ID
    jp z, .map208
    cp JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID
    jp z, .map209
    cp JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID
    jp z, .map210
    cp JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID
    jp z, .map211
    cp JOHTO_FAST_SHIP_B1F_LOCAL_ID
    jp z, .map212
    cp JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID
    jp z, .map213
    and a
    ret
.map60
    ld hl, JohtoOlivinePortRuntimeRoles
    ld de, $1424
    scf
    ret
.map61
    ld hl, JohtoOlivinePortPassageRuntimeRoles
    ld de, $1412
    scf
    ret
.map207
    ld hl, JohtoVermilionPortRuntimeRoles
    ld de, $1424
    scf
    ret
.map208
    ld hl, JohtoFastShip1FRuntimeRoles
    ld de, $2012
    scf
    ret
.map209
    ld hl, JohtoFastShipCabins_NNW_NNE_NERuntimeRoles
    ld de, $0820
    scf
    ret
.map210
    ld hl, JohtoFastShipCabins_SW_SSW_NWRuntimeRoles
    ld de, $0820
    scf
    ret
.map211
    ld hl, JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeRoles
    ld de, $0a22
    scf
    ret
.map212
    ld hl, JohtoFastShipB1FRuntimeRoles
    ld de, $2010
    scf
    ret
.map213
    ld hl, JohtoVermilionPortPassageRuntimeRoles
    ld de, $1412
    scf
    ret
JohtoShipTarget395A:
    call JohtoShipGrid395A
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
JohtoShipEdge395A::
    call JohtoShipTarget395A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoShipRole395A:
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
JohtoShipLand395A::
    call JohtoShipCarpet395A
    ld a, e
    and a
    jr nz, .blocked
    call JohtoShipTarget395A
    jr nc, .blocked
    call JohtoShipRole395A
    and a
    jr z, .allowed
    cp 4
    jr z, .allowed
    cp 5
    jr z, .allowed
    cp 6
    jr z, .allowed
    cp 7
    jr z, .allowed
.blocked
    ld e, 1
    ret
.allowed
    ld e, 0
    ret
JohtoShipMode395A::
    ld e, 1
    ld a, [wCurLocalMapID]
    cp JOHTO_OLIVINE_PORT_LOCAL_ID
    jp z, .map60
    cp JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID
    jp z, .map61
    cp JOHTO_VERMILION_PORT_LOCAL_ID
    jp z, .map207
    cp JOHTO_FAST_SHIP_1F_LOCAL_ID
    jp z, .map208
    cp JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID
    jp z, .map209
    cp JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID
    jp z, .map210
    cp JOHTO_FAST_SHIP_B1F_LOCAL_ID
    jp z, .map212
    cp JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID
    jp z, .map213
    ret
.map60
    ld a, [wYCoord]
    cp 7
    jr nz, .next60_0
    ld a, [wXCoord]
    cp 11
    jr nz, .next60_0
    ld e, 2
    ret
.next60_0
    ret
.map61
    ld a, [wYCoord]
    cp 4
    jr nz, .next61_0
    ld a, [wXCoord]
    cp 15
    jr nz, .next61_0
    ld e, 2
    ret
.next61_0
    ld a, [wYCoord]
    cp 2
    jr nz, .next61_1
    ld a, [wXCoord]
    cp 3
    jr nz, .next61_1
    ld e, 2
    ret
.next61_1
    ld a, [wYCoord]
    cp 14
    jr nz, .next61_2
    ld a, [wXCoord]
    cp 3
    jr nz, .next61_2
    ld e, 2
    ret
.next61_2
    ret
.map207
    ld a, [wYCoord]
    cp 5
    jr nz, .next207_0
    ld a, [wXCoord]
    cp 9
    jr nz, .next207_0
    ld e, 2
    ret
.next207_0
    ret
.map208
    ld a, [wYCoord]
    cp 1
    jr nz, .next208_0
    ld a, [wXCoord]
    cp 25
    jr nz, .next208_0
    ld e, 2
    ret
.next208_0
    ld a, [wYCoord]
    cp 15
    jr nz, .next208_1
    ld a, [wXCoord]
    cp 15
    jr nz, .next208_1
    ld e, 2
    ret
.next208_1
    ld a, [wYCoord]
    cp 15
    jr nz, .next208_2
    ld a, [wXCoord]
    cp 19
    jr nz, .next208_2
    ld e, 2
    ret
.next208_2
    ld a, [wYCoord]
    cp 15
    jr nz, .next208_3
    ld a, [wXCoord]
    cp 23
    jr nz, .next208_3
    ld e, 2
    ret
.next208_3
    ld a, [wYCoord]
    cp 15
    jr nz, .next208_4
    ld a, [wXCoord]
    cp 27
    jr nz, .next208_4
    ld e, 2
    ret
.next208_4
    ld a, [wYCoord]
    cp 13
    jr nz, .next208_5
    ld a, [wXCoord]
    cp 3
    jr nz, .next208_5
    ld e, 2
    ret
.next208_5
    ld a, [wYCoord]
    cp 12
    jr nz, .next208_6
    ld a, [wXCoord]
    cp 6
    jr nz, .next208_6
    ld e, 2
    ret
.next208_6
    ld a, [wYCoord]
    cp 14
    jr nz, .next208_7
    ld a, [wXCoord]
    cp 30
    jr nz, .next208_7
    ld e, 2
    ret
.next208_7
    ret
.map209
    ld a, [wYCoord]
    cp 0
    jr nz, .next209_0
    ld a, [wXCoord]
    cp 2
    jr nz, .next209_0
    ld e, 2
    ret
.next209_0
    ld a, [wYCoord]
    cp 12
    jr nz, .next209_1
    ld a, [wXCoord]
    cp 2
    jr nz, .next209_1
    ld e, 2
    ret
.next209_1
    ld a, [wYCoord]
    cp 24
    jr nz, .next209_2
    ld a, [wXCoord]
    cp 2
    jr nz, .next209_2
    ld e, 2
    ret
.next209_2
    ret
.map210
    ld a, [wYCoord]
    cp 0
    jr nz, .next210_0
    ld a, [wXCoord]
    cp 2
    jr nz, .next210_0
    ld e, 2
    ret
.next210_0
    ret
.map212
    ld a, [wYCoord]
    cp 11
    jr nz, .next212_0
    ld a, [wXCoord]
    cp 5
    jr nz, .next212_0
    ld e, 2
    ret
.next212_0
    ld a, [wYCoord]
    cp 13
    jr nz, .next212_1
    ld a, [wXCoord]
    cp 31
    jr nz, .next212_1
    ld e, 2
    ret
.next212_1
    ret
.map213
    ld a, [wYCoord]
    cp 4
    jr nz, .next213_0
    ld a, [wXCoord]
    cp 15
    jr nz, .next213_0
    ld e, 2
    ret
.next213_0
    ld a, [wYCoord]
    cp 2
    jr nz, .next213_1
    ld a, [wXCoord]
    cp 3
    jr nz, .next213_1
    ld e, 2
    ret
.next213_1
    ld a, [wYCoord]
    cp 14
    jr nz, .next213_2
    ld a, [wXCoord]
    cp 3
    jr nz, .next213_2
    ld e, 2
    ret
.next213_2
    ret
JohtoShipCarpet395A::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_OLIVINE_PORT_LOCAL_ID
    jp z, .map60
    cp JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID
    jp z, .map61
    cp JOHTO_FAST_SHIP_1F_LOCAL_ID
    jp z, .map208
    cp JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID
    jp z, .map210
    cp JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID
    jp z, .map211
    ret
.map60
    ld a, [wYCoord]
    cp 23
    jr nz, .next60_0
    ld a, [wXCoord]
    cp 7
    jr nz, .next60_0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next60_0
    ret
.map61
    ld a, [wYCoord]
    cp 0
    jr nz, .next61_0
    ld a, [wXCoord]
    cp 15
    jr nz, .next61_0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld e, 1
    ret
.next61_0
    ld a, [wYCoord]
    cp 0
    jr nz, .next61_1
    ld a, [wXCoord]
    cp 16
    jr nz, .next61_1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld e, 1
    ret
.next61_1
    ret
.map208
    ld a, [wYCoord]
    cp 8
    jr nz, .next208_0
    ld a, [wXCoord]
    cp 27
    jr nz, .next208_0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next208_0
    ld a, [wYCoord]
    cp 8
    jr nz, .next208_1
    ld a, [wXCoord]
    cp 23
    jr nz, .next208_1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next208_1
    ld a, [wYCoord]
    cp 8
    jr nz, .next208_2
    ld a, [wXCoord]
    cp 19
    jr nz, .next208_2
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next208_2
    ld a, [wYCoord]
    cp 8
    jr nz, .next208_3
    ld a, [wXCoord]
    cp 15
    jr nz, .next208_3
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next208_3
    ret
.map210
    ld a, [wYCoord]
    cp 19
    jr nz, .next210_0
    ld a, [wXCoord]
    cp 2
    jr nz, .next210_0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next210_0
    ld a, [wYCoord]
    cp 19
    jr nz, .next210_1
    ld a, [wXCoord]
    cp 3
    jr nz, .next210_1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next210_1
    ld a, [wYCoord]
    cp 31
    jr nz, .next210_2
    ld a, [wXCoord]
    cp 2
    jr nz, .next210_2
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next210_2
    ld a, [wYCoord]
    cp 31
    jr nz, .next210_3
    ld a, [wXCoord]
    cp 3
    jr nz, .next210_3
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next210_3
    ret
.map211
    ld a, [wYCoord]
    cp 7
    jr nz, .next211_0
    ld a, [wXCoord]
    cp 2
    jr nz, .next211_0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next211_0
    ld a, [wYCoord]
    cp 7
    jr nz, .next211_1
    ld a, [wXCoord]
    cp 3
    jr nz, .next211_1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next211_1
    ld a, [wYCoord]
    cp 19
    jr nz, .next211_2
    ld a, [wXCoord]
    cp 2
    jr nz, .next211_2
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next211_2
    ld a, [wYCoord]
    cp 19
    jr nz, .next211_3
    ld a, [wXCoord]
    cp 3
    jr nz, .next211_3
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next211_3
    ld a, [wYCoord]
    cp 33
    jr nz, .next211_4
    ld a, [wXCoord]
    cp 2
    jr nz, .next211_4
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next211_4
    ld a, [wYCoord]
    cp 33
    jr nz, .next211_5
    ld a, [wXCoord]
    cp 3
    jr nz, .next211_5
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.next211_5
    ret
JohtoShipCityCarpet395A::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
JohtoShipCityMode395A::
    ld e, 1
    ret
; REF-395B: no dynamic sailing target. Ship exit #1 statically returns to Olivine Port #2.
JohtoPortGFX395A:: INCBIN "data/johto_fast_ship_stage/port.gold_96tiles.2bpp"
ASSERT @ - JohtoPortGFX395A == $600
JohtoPortMeta395A:: INCBIN "data/johto_fast_ship_stage/port.gold_metatiles.bin"
