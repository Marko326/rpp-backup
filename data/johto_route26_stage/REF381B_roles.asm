; REF-381B: map-local raw Crystal collision roles, not public movement dispatch.
; A = private profile 0 Route26, 1 HealHouse, 2 SiblingsHouse, 3 Gate.
; B=Y C=X (16x16 cells). A=source role, out of bounds/unknown -> WALL.
; BC, DE, HL preserved. Profile numbers are NOT stable IDs.
; External gate exits retain their raw DOOR/CARPET role here; C must deny
; these six exits before any public movement or Warp routing can use them.
DEF ROUTE26_ROLE_COUNTER EQU 20
JohtoRoute26FamilyRoleAt381B::
    push de
    push hl
    cp 0
    jr z, .route
    cp 1
    jr z, .house
    cp 2
    jr z, .house
    cp 3
    jr nz, .wall
    ld a, b
    cp 18
    jr nc, .wall
    ld de, 20
    ld hl, JohtoVictoryRoadGateRoles381B
    jr .index
.route
    ld a, b
    cp 108
    jr nc, .wall
    ld de, 20
    ld hl, JohtoRoute26Roles381B
    jr .index
.house
    ld a, b
    cp 8
    jr nc, .wall
    ld de, 8
    ld hl, JohtoRoute26HouseRoles381B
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
    jr .done
.wall
    ld a, ROUTE27_ROLE_WALL
.done
    pop hl
    pop de
    ret

JohtoRoute26Roles381B::
    INCBIN "data/johto_route26_stage/Route26.crystal_roles.bin"
ASSERT @ - JohtoRoute26Roles381B == 2160

JohtoRoute26HouseRoles381B::
    INCBIN "data/johto_route26_stage/Route26HealHouse.crystal_roles.bin"
ASSERT @ - JohtoRoute26HouseRoles381B == 64

JohtoVictoryRoadGateRoles381B::
    INCBIN "data/johto_route26_stage/VictoryRoadGate.crystal_roles.bin"
ASSERT @ - JohtoVictoryRoadGateRoles381B == 360

; Directed takeoffs, verified two-cell landing; no shared ledge hook yet.
JohtoRoute26Hops381B::
    db 4, 10, PLAYER_DIR_DOWN
    db 5, 10, PLAYER_DIR_DOWN
    db 6, 10, PLAYER_DIR_DOWN
    db 7, 10, PLAYER_DIR_DOWN
    db 4, 12, PLAYER_DIR_DOWN
    db 5, 12, PLAYER_DIR_DOWN
    db 6, 12, PLAYER_DIR_DOWN
    db 7, 12, PLAYER_DIR_DOWN
    db 4, 16, PLAYER_DIR_DOWN
    db 5, 16, PLAYER_DIR_DOWN
    db 6, 16, PLAYER_DIR_DOWN
    db 7, 16, PLAYER_DIR_DOWN
    db 4, 18, PLAYER_DIR_DOWN
    db 5, 18, PLAYER_DIR_DOWN
    db 6, 18, PLAYER_DIR_DOWN
    db 7, 18, PLAYER_DIR_DOWN
    db 4, 22, PLAYER_DIR_DOWN
    db 5, 22, PLAYER_DIR_DOWN
    db 6, 22, PLAYER_DIR_DOWN
    db 7, 22, PLAYER_DIR_DOWN
    db 8, 22, PLAYER_DIR_DOWN
    db 9, 22, PLAYER_DIR_DOWN
    db 6, 58, PLAYER_DIR_DOWN
    db 7, 58, PLAYER_DIR_DOWN
    db 8, 58, PLAYER_DIR_DOWN
    db 9, 58, PLAYER_DIR_DOWN
    db 10, 58, PLAYER_DIR_DOWN
    db 11, 58, PLAYER_DIR_DOWN
    db 12, 58, PLAYER_DIR_DOWN
    db 13, 58, PLAYER_DIR_DOWN
    db 16, 58, PLAYER_DIR_DOWN
    db 17, 58, PLAYER_DIR_DOWN
    db 16, 70, PLAYER_DIR_DOWN
    db 17, 70, PLAYER_DIR_DOWN
    db 4, 76, PLAYER_DIR_DOWN
    db 5, 76, PLAYER_DIR_DOWN
    db 14, 76, PLAYER_DIR_DOWN
    db 15, 76, PLAYER_DIR_DOWN
    db 7, 80, PLAYER_DIR_DOWN
    db 7, 80, PLAYER_DIR_LEFT
    db 8, 80, PLAYER_DIR_DOWN
    db 9, 80, PLAYER_DIR_DOWN
    db 10, 80, PLAYER_DIR_DOWN
    db 11, 80, PLAYER_DIR_DOWN
    db 2, 84, PLAYER_DIR_DOWN
    db 3, 84, PLAYER_DIR_DOWN
    db 2, 90, PLAYER_DIR_DOWN
    db 3, 90, PLAYER_DIR_DOWN
    db $ff

; Gate-only helper for future dispatch. B=Y C=X; carry if the source
; external Warp tile is closed. Other coordinates return no carry.
; Preserve BC, DE, HL. Not yet called by the public movement gateway.
JohtoRoute26GateExternalExit381B::
    push hl
    ld hl, JohtoRoute26GateClosedExits381B
.loop
    ld a, [hli]
    cp $ff
    jr z, .open
    cp b
    ld a, [hli]
    jr nz, .loop
    cp c
    jr nz, .loop
    scf
    pop hl
    ret
.open
    and a
    pop hl
    ret
JohtoRoute26GateClosedExits381B::
    db 7, 17 ; #1 Route22
    db 7, 18 ; #2 Route22
    db 0, 9 ; #5 VictoryRoad
    db 0, 10 ; #6 VictoryRoad
    db 7, 1 ; #7 Route28
    db 7, 2 ; #8 Route28
    db $ff
