; Gold Route23: native Johto stable ID214, independent KANTO art, no room access.
JohtoRoute23GFX383E:: INCBIN "gfx/tilesets/johto_route23.2bpp"
ASSERT @ - JohtoRoute23GFX383E == 96 * 16
JohtoRoute23Metatiles383E:: INCBIN "gfx/blocksets/johto_route23.bst"
ASSERT @ - JohtoRoute23Metatiles383E == 128 * 16
JohtoRoute23Blocks383E:: INCBIN "data/johto_route23_stage/Route23.gold.blk"
ASSERT @ - JohtoRoute23Blocks383E == 90
JohtoRoute23RuntimeHeader383E::
    db JOHTO_ROUTE23
    db 9, 10
    dw JohtoRoute23Blocks383E
    dw JohtoRoute23Text383E
    dw JohtoRoute23Script383E
    db 0
    dw JohtoRoute23Objects383E
ASSERT @ - JohtoRoute23RuntimeHeader383E == 12
JohtoRoute23Script383E::
    call EnableAutoTextBoxDrawing
    ret
JohtoRoute23Text383E:
JohtoRoute23Objects383E::
    db $0f
    db 4
    ; Gold #1/#2 enter the active lobby; #3/#4 still return to Victory Road.
    db 5, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 5, 10, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 9, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 10, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 0
    db 0
ASSERT @ - JohtoRoute23Objects383E == 20
ASSERT BANK(JohtoRoute23RuntimeHeader383E) == BANK(JohtoRoute23Blocks383E)
JohtoRoute23Roles383E:: INCBIN "data/johto_route23_stage/Route23.gold_roles.bin"
ASSERT @ - JohtoRoute23Roles383E == 360
JohtoRoute23MoveMasks383E:: INCBIN "data/johto_indigo_plateau_stage/Route23.lobby_candidate_move_masks.bin"
ASSERT @ - JohtoRoute23MoveMasks383E == 360
; Coordinate -> HL index, D direction, carry for in-bounds.
JohtoRoute23Index383E:
    ld a, [wYCoord]
    cp 18
    jr nc, .bad
    ld l, a
    ld h, 0
    add hl, hl
    add hl, hl
    ld b, h
    ld c, l
    add hl, hl
    add hl, hl
    add hl, bc
    ld a, [wXCoord]
    cp 20
    jr nc, .bad
    ld c, a
    ld b, 0
    add hl, bc
    scf
    ret
.bad
    and a
    ret
; All normal movement is governed by the exact native role-derived masks.
JohtoRoute23Land383E::
    ld e, 1
    call JohtoRoute23Index383E
    ret nc
    ld bc, JohtoRoute23MoveMasks383E
    add hl, bc
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .check
    cp PLAYER_DIR_DOWN
    jr z, .check
    cp PLAYER_DIR_LEFT
    jr z, .check
    cp PLAYER_DIR_RIGHT
    ret nz
.check
    and [hl]
    ret z
    ld e, 0
    ret
; The original outdoor map is isolated, with no direct connections.
JohtoRoute23Edge383E::
    ld e, 1
    call JohtoRoute23Index383E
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
    cp 19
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
    ld a, [wYCoord]
    cp 17
.test
    ret z
    ld e, 0
    ret
; Only exact north-facing building door step transfers; all other matched
; objects arm collision-only and skip generic door tile detection.
JohtoRoute23Mode383E::
    ld e, 1
    ld a, [wYCoord]
    cp 5
    ret nz
    ld a, [wXCoord]
    cp 9
    jr z, .door
    cp 10
    ret nz
.door
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld e, 2
    ret
JohtoRoute23Carpet383E::
    ld e, 0
    ld a, [wYCoord]
    cp 13
    ret nz
    ld a, [wXCoord]
    cp 9
    jr z, .lane
    cp 10
    ret nz
.lane
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
JohtoRoute23Bike383E::
    call JohtoRoute23Index383E
    ret nc
    ld bc, JohtoRoute23Roles383E
    add hl, bc
    ld a, [hl]
    cp 1
    jr z, .yes
    and a
    ret
.yes
    scf
    ret
; Only the two building doors auto-step south. Cave carpets stay stationary.
JohtoRoute23Arrival383E::
    ld e, 0
    ld a, [wYCoord]
    cp 5
    ret nz
    ld a, [wXCoord]
    cp 9
    jr z, .door
    cp 10
    ret nz
.door
    ld e, D_DOWN
    ret
