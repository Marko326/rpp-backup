; REF-384C: activate the reviewed native lobby resources; only south doors live.
DEF JOHTO_INDIGO_PLATEAU_CANDIDATE_TILESET_384B EQU JOHTO_INDIGO_PLATEAU
ASSERT JOHTO_INDIGO_PLATEAU_CANDIDATE_TILESET_384B == 47
JohtoIndigoPlateauGFX384B::
    INCBIN "data/johto_indigo_plateau_stage/pokecenter.gold_96tiles.2bpp"
ASSERT @ - JohtoIndigoPlateauGFX384B == 96 * 16
JohtoIndigoPlateauMetatiles384B::
    INCBIN "data/johto_indigo_plateau_stage/pokecenter.gold_metatiles.bin"
ASSERT @ - JohtoIndigoPlateauMetatiles384B == 64 * 16
JohtoIndigoPlateauPalette384B::
    INCLUDE "data/johto_indigo_plateau_stage/pokecenter.gold_palette_map.asm"
ASSERT @ - JohtoIndigoPlateauPalette384B == 96
JohtoIndigoPlateauBlocks384B::
    INCBIN "data/johto_indigo_plateau_stage/IndigoPlateauPokecenter1F.gold.blk"
ASSERT @ - JohtoIndigoPlateauBlocks384B == 63
JohtoIndigoPlateauRuntimeHeader384B::
    db JOHTO_INDIGO_PLATEAU_CANDIDATE_TILESET_384B
    db 7, 9
    dw JohtoIndigoPlateauBlocks384B
    dw JohtoIndigoPlateauText384B
    dw JohtoIndigoPlateauScript384B
    db 0 ; no direct connections
    dw JohtoIndigoPlateauObjects384B
ASSERT @ - JohtoIndigoPlateauRuntimeHeader384B == 12
ASSERT BANK(JohtoIndigoPlateauRuntimeHeader384B) == BANK(JohtoIndigoPlateauBlocks384B)
JohtoIndigoPlateauScript384B::
    call EnableAutoTextBoxDrawing
    ret
JohtoIndigoPlateauText384B:
JohtoIndigoPlateauObjects384B::
    db $00
    db 4
    db 13, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> Route23 #1
    db 13, 6, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> Route23 #2
    db 13, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #3 live shared 2F stair
    db 3, 14, 0, JOHTO_REGISTERED_WARP_SELECTOR ; #4 live Will ladder
    db 0 ; no signs/items
    db 0 ; no NPC/events/services
ASSERT @ - JohtoIndigoPlateauObjects384B == 20
JohtoIndigoPlateauRoles384B::
    INCBIN "data/johto_indigo_plateau_stage/IndigoPlateauPokecenter1F.gold_roles.bin"
ASSERT @ - JohtoIndigoPlateauRoles384B == 252
JohtoIndigoPlateauMoveMasks384B::
    INCBIN "data/johto_league_stage/Lobby.live_masks.bin"
ASSERT @ - JohtoIndigoPlateauMoveMasks384B == 252
JohtoRoute23LobbyMoveMasks384B::
    INCBIN "data/johto_indigo_plateau_stage/Route23.lobby_candidate_move_masks.bin"
ASSERT @ - JohtoRoute23LobbyMoveMasks384B == 360

; Same-bank private ABI B=Y, C=X, D=direction. Preserve BC/D/HL.
; Index helper sets carry for valid coordinates, preserves DE.
JohtoIndigoPlateauIndex384B:
    ld a, b
    cp 14
    jr nc, .bad
    ld a, c
    cp 18
    jr nc, .bad
    push de
    ld l, b
    ld h, 0
    add hl, hl ; 2Y
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl
    add hl, hl ; 16Y
    add hl, de ; 18Y
    ld d, 0
    ld e, c
    add hl, de
    pop de
    scf
    ret
.bad
    and a
    ret
; A=raw source role; outside bounds = WALL.
JohtoIndigoPlateauRoleAt384B::
    push hl
    call JohtoIndigoPlateauIndex384B
    jr nc, .wall
    push de
    ld de, JohtoIndigoPlateauRoles384B
    add hl, de
    ld a, [hl]
    pop de
    pop hl
    ret
.wall
    xor a
    pop hl
    ret
; E=0 ordinary land, E=1 deny. No water or hop path.
JohtoIndigoPlateauLand384B::
    ld e, 1
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .valid
    cp PLAYER_DIR_DOWN
    jr z, .valid
    cp PLAYER_DIR_LEFT
    jr z, .valid
    cp PLAYER_DIR_RIGHT
    ret nz
.valid
    push hl
    call JohtoIndigoPlateauIndex384B
    jr nc, .done
    push de
    ld de, JohtoIndigoPlateauMoveMasks384B
    add hl, de
    pop de
    ld a, [hl]
    and d
    jr z, .done
    ld e, 0
.done
    pop hl
    ret
; E=1 DOWN collision only at the exact south carpets, otherwise E=0.
JohtoIndigoPlateauCarpet384B::
    ld e, 0
    ld a, b
    cp 13
    ret nz
    ld a, c
    cp 5
    jr z, .lane
    cp 6
    ret nz
.lane
    ld a, d
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
; Called only after matched Route23 object. E=2 UP step-in; E=0 deny.
; Frozen B reference predicate; C uses the equivalent state-based Route23 dispatch.
JohtoRoute23LobbyDoorMode384B::
    ld e, 0
    ld a, b
    cp 5
    ret nz
    ld a, c
    cp 9
    jr z, .lane
    cp 10
    ret nz
.lane
    ld a, d
    cp PLAYER_DIR_UP
    ret nz
    ld e, 2
    ret
; Frozen B reference rows; C registers exactly these four live routes.
JohtoIndigoPlateauWarpRows384B::
    db MAP_REGION_JOHTO, JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID
ASSERT @ - JohtoIndigoPlateauWarpRows384B == 4 * 5

; Active adapters. State coordinates are read in the owning bank, not passed
; through clobbered BC/HL across callab. E is the only result.
JohtoIndigoPlateauLoadState384C:
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    ld d, a
    ret
JohtoIndigoPlateauLandState384C::
    call JohtoIndigoPlateauLoadState384C
    jp JohtoIndigoPlateauLand384B
JohtoIndigoPlateauCarpetState384C::
    call JohtoIndigoPlateauLoadState384C
    jp JohtoIndigoPlateauCarpet384B
JohtoIndigoPlateauEdgeState384C::
    call JohtoIndigoPlateauLoadState384C
    ld e, 1
    call JohtoIndigoPlateauIndex384B
    ret nc
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    ret nz
    ld a, c
    cp 17
    jr .test
.left
    ld a, c
    and a
    jr .test
.up
    ld a, b
    and a
    jr .test
.down
    ld a, b
    cp 13
.test
    ret z
    ld e, 0
    ret
