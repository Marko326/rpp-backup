; REF-391A: Gold Mahogany shop and base, temporary open callback state.
JohtoMahoganyMart1FOriginalBlocks:: INCBIN "data/johto_rocket_stage/MahoganyMart1F.gold.blk"
JohtoMahoganyMart1FRuntimeBlocks:: INCBIN "data/johto_rocket_stage/MahoganyMart1F.runtime.blk"
ASSERT @ - JohtoMahoganyMart1FRuntimeBlocks == 16
JohtoMahoganyMart1FRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 4
    dw JohtoMahoganyMart1FRuntimeBlocks
    dw JohtoRocketText391A
    dw JohtoRocketScript391A
    db 0
    dw JohtoMahoganyMart1FRuntimeObjects
ASSERT @ - JohtoMahoganyMart1FRuntimeHeader == 12
JohtoMahoganyMart1FRuntimeObjects::
    db $00
    db 3
    db 7, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 7, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 3, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 0, 0
JohtoMahoganyMart1FRuntimeRoles:: INCBIN "data/johto_rocket_stage/MahoganyMart1F.runtime_roles.bin"
ASSERT @ - JohtoMahoganyMart1FRuntimeRoles == 64
JohtoTeamRocketBaseB1FRuntimeBlocks:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB1F.gold.blk"
ASSERT @ - JohtoTeamRocketBaseB1FRuntimeBlocks == 135
JohtoTeamRocketBaseB1FRuntimeHeader::
    db JOHTO_ROCKET_UNDERGROUND
    db 9, 15
    dw JohtoTeamRocketBaseB1FRuntimeBlocks
    dw JohtoRocketText391A
    dw JohtoRocketScript391A
    db 0
    dw JohtoTeamRocketBaseB1FRuntimeObjects
ASSERT @ - JohtoTeamRocketBaseB1FRuntimeHeader == 12
JohtoTeamRocketBaseB1FRuntimeObjects::
    db $00
    db 4
    db 2, 27, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 14, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 15, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 2, 25, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 destination only
    db 0, 0
JohtoTeamRocketBaseB1FRuntimeRoles:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB1F.runtime_roles.bin"
ASSERT @ - JohtoTeamRocketBaseB1FRuntimeRoles == 540
JohtoTeamRocketBaseB2FOriginalBlocks:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB2F.gold.blk"
JohtoTeamRocketBaseB2FRuntimeBlocks:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB2F.runtime.blk"
ASSERT @ - JohtoTeamRocketBaseB2FRuntimeBlocks == 135
JohtoTeamRocketBaseB2FRuntimeHeader::
    db JOHTO_ALPH_FACILITY
    db 9, 15
    dw JohtoTeamRocketBaseB2FRuntimeBlocks
    dw JohtoRocketText391A
    dw JohtoRocketScript391A
    db 0
    dw JohtoTeamRocketBaseB2FRuntimeObjects
ASSERT @ - JohtoTeamRocketBaseB2FRuntimeHeader == 12
JohtoTeamRocketBaseB2FRuntimeObjects::
    db $00
    db 5
    db 14, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 2, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 2, 27, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 6, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4
    db 14, 27, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5
    db 0, 0
JohtoTeamRocketBaseB2FRuntimeRoles:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB2F.runtime_roles.bin"
ASSERT @ - JohtoTeamRocketBaseB2FRuntimeRoles == 540
JohtoTeamRocketBaseB3FOriginalBlocks:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB3F.gold.blk"
JohtoTeamRocketBaseB3FRuntimeBlocks:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB3F.runtime.blk"
ASSERT @ - JohtoTeamRocketBaseB3FRuntimeBlocks == 135
JohtoTeamRocketBaseB3FRuntimeHeader::
    db JOHTO_ALPH_FACILITY
    db 9, 15
    dw JohtoTeamRocketBaseB3FRuntimeBlocks
    dw JohtoRocketText391A
    dw JohtoRocketScript391A
    db 0
    dw JohtoTeamRocketBaseB3FRuntimeObjects
ASSERT @ - JohtoTeamRocketBaseB3FRuntimeHeader == 12
JohtoTeamRocketBaseB3FRuntimeObjects::
    db $00
    db 4
    db 2, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 2, 27, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 6, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 14, 27, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4
    db 0, 0
JohtoTeamRocketBaseB3FRuntimeRoles:: INCBIN "data/johto_rocket_stage/TeamRocketBaseB3F.runtime_roles.bin"
ASSERT @ - JohtoTeamRocketBaseB3FRuntimeRoles == 540
JohtoRocketText391A:
JohtoRocketScript391A:
    call EnableAutoTextBoxDrawing
    ret
JohtoRocketGrid391A:
    ld a, [wCurLocalMapID]
    cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID
    jr z, .map87
    cp JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID
    jr z, .map88
    cp JOHTO_TEAM_ROCKET_BASE_B2F_LOCAL_ID
    jr z, .map89
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID
    jr z, .map90
    and a
    ret
.map87
    ld hl, JohtoMahoganyMart1FRuntimeRoles
    ld de, $0808
    scf
    ret
.map88
    ld hl, JohtoTeamRocketBaseB1FRuntimeRoles
    ld de, $1e12
    scf
    ret
.map89
    ld hl, JohtoTeamRocketBaseB2FRuntimeRoles
    ld de, $1e12
    scf
    ret
.map90
    ld hl, JohtoTeamRocketBaseB3FRuntimeRoles
    ld de, $1e12
    scf
    ret
JohtoRocketTarget391A:
    call JohtoRocketGrid391A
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
JohtoRocketEdge391A::
    call JohtoRocketTarget391A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoRocketRole391A:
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
JohtoRocketLand391A::
    call JohtoRocketTarget391A
    jr nc, .blocked
    call JohtoRocketRole391A
    and a
    jr z, .allowed
    cp 4 ; LADDER
    jr z, .allowed
    cp 14 ; DOWN carpet
    jr z, .allowed
    cp 31 ; single B1F warp panel
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoRocketMode391A::
    ld e, 1
    ld a, [wCurLocalMapID]
    cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID
    jr z, .mode87
    cp JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID
    jr z, .mode88
    cp JOHTO_TEAM_ROCKET_BASE_B2F_LOCAL_ID
    jr z, .mode89
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID
    jp z, .mode90
    ret
.mode87
    ld a, [wXCoord]
    cp 7
    jr nz, .next87_2
    ld a, [wYCoord]
    cp 3
    jp z, .warp
.next87_2
    ret
.mode88
    ld a, [wXCoord]
    cp 27
    jr nz, .next88_0
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next88_0
    ld a, [wXCoord]
    cp 3
    jr nz, .next88_1
    ld a, [wYCoord]
    cp 14
    jp z, .warp
.next88_1
    ld a, [wXCoord]
    cp 5
    jr nz, .next88_2
    ld a, [wYCoord]
    cp 15
    jp z, .warp
.next88_2
    ret
.mode89
    ld a, [wXCoord]
    cp 3
    jr nz, .next89_0
    ld a, [wYCoord]
    cp 14
    jp z, .warp
.next89_0
    ld a, [wXCoord]
    cp 3
    jr nz, .next89_1
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next89_1
    ld a, [wXCoord]
    cp 27
    jr nz, .next89_2
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next89_2
    ld a, [wXCoord]
    cp 3
    jr nz, .next89_3
    ld a, [wYCoord]
    cp 6
    jp z, .warp
.next89_3
    ld a, [wXCoord]
    cp 27
    jr nz, .next89_4
    ld a, [wYCoord]
    cp 14
    jp z, .warp
.next89_4
    ret
.mode90
    ld a, [wXCoord]
    cp 3
    jr nz, .next90_0
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next90_0
    ld a, [wXCoord]
    cp 27
    jr nz, .next90_1
    ld a, [wYCoord]
    cp 2
    jp z, .warp
.next90_1
    ld a, [wXCoord]
    cp 3
    jr nz, .next90_2
    ld a, [wYCoord]
    cp 6
    jp z, .warp
.next90_2
    ld a, [wXCoord]
    cp 27
    jr nz, .next90_3
    ld a, [wYCoord]
    cp 14
    jp z, .warp
.next90_3
    ret
.warp
    ld e, 2
    ret
JohtoRocketCarpet391A::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 7
    ret nz
    ld a, [wXCoord]
    cp 3
    jr z, .yes
    cp 4
    ret nz
.yes
    ld e, 1
    ret
JohtoRocketUndergroundGFX391A:: INCBIN "data/johto_rocket_stage/underground.gold_96tiles.2bpp"
ASSERT @ - JohtoRocketUndergroundGFX391A == $600
JohtoRocketUndergroundMeta391A:: INCBIN "data/johto_rocket_stage/underground.gold_metatiles.bin"
ASSERT @ - JohtoRocketUndergroundMeta391A == $400
