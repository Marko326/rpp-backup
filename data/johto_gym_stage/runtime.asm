; REF-396A: eight Gold gyms, nine maps. No trainer/badge/Strength storyline.
JohtoVioletGymRuntimeBlocks:: INCBIN "data/johto_gym_stage/VioletGym.gold.blk"
ASSERT @ - JohtoVioletGymRuntimeBlocks == 40
JohtoVioletGymRuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM
    db 8, 5
    dw JohtoVioletGymRuntimeBlocks
    dw JohtoGymText396A
    dw JohtoGymText396A
    db 0
    dw JohtoVioletGymRuntimeObjects
ASSERT @ - JohtoVioletGymRuntimeHeader == 12
JohtoVioletGymRuntimeObjects::
    db $00
    db 2
    db 15, 4, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 15, 5, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
ASSERT @ - JohtoVioletGymRuntimeObjects == 2 + 2 * 4
ASSERT 2 * 4 <= 128
    db 0, 0
JohtoVioletGymRuntimeRoles:: INCBIN "data/johto_gym_stage/VioletGym.gold_roles.bin"
ASSERT @ - JohtoVioletGymRuntimeRoles == 160
JohtoAzaleaGymRuntimeBlocks:: INCBIN "data/johto_gym_stage/AzaleaGym.gold.blk"
ASSERT @ - JohtoAzaleaGymRuntimeBlocks == 40
JohtoAzaleaGymRuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM
    db 8, 5
    dw JohtoAzaleaGymRuntimeBlocks
    dw JohtoGymText396A
    dw JohtoGymText396A
    db 0
    dw JohtoAzaleaGymRuntimeObjects
ASSERT @ - JohtoAzaleaGymRuntimeHeader == 12
JohtoAzaleaGymRuntimeObjects::
    db $00
    db 2
    db 15, 4, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 15, 5, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
ASSERT @ - JohtoAzaleaGymRuntimeObjects == 2 + 2 * 4
ASSERT 2 * 4 <= 128
    db 0, 0
JohtoAzaleaGymRuntimeRoles:: INCBIN "data/johto_gym_stage/AzaleaGym.gold_roles.bin"
ASSERT @ - JohtoAzaleaGymRuntimeRoles == 160
JohtoGoldenrodGymRuntimeBlocks:: INCBIN "data/johto_gym_stage/GoldenrodGym.gold.blk"
ASSERT @ - JohtoGoldenrodGymRuntimeBlocks == 90
JohtoGoldenrodGymRuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 10
    dw JohtoGoldenrodGymRuntimeBlocks
    dw JohtoGymText396A
    dw JohtoGymText396A
    db 0
    dw JohtoGoldenrodGymRuntimeObjects
ASSERT @ - JohtoGoldenrodGymRuntimeHeader == 12
JohtoGoldenrodGymRuntimeObjects::
    db $00
    db 2
    db 17, 2, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 17, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
ASSERT @ - JohtoGoldenrodGymRuntimeObjects == 2 + 2 * 4
ASSERT 2 * 4 <= 128
    db 0, 0
JohtoGoldenrodGymRuntimeRoles:: INCBIN "data/johto_gym_stage/GoldenrodGym.gold_roles.bin"
ASSERT @ - JohtoGoldenrodGymRuntimeRoles == 360
JohtoEcruteakGymRuntimeBlocks:: INCBIN "data/johto_gym_stage/EcruteakGym.gold.blk"
ASSERT @ - JohtoEcruteakGymRuntimeBlocks == 45
JohtoEcruteakGymRuntimeHeader::
    db JOHTO_TOWER
    db 9, 5
    dw JohtoEcruteakGymRuntimeBlocks
    dw JohtoGymText396A
    dw JohtoGymText396A
    db 0
    dw JohtoEcruteakGymRuntimeObjects
ASSERT @ - JohtoEcruteakGymRuntimeHeader == 12
JohtoEcruteakGymRuntimeObjects::
    db $00
    db 32 ; omit unreferenced original Gold #8 FLOOR to respect 128-byte wWarpEntries
    db 17, 4, 10, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 17, 5, 10, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 14, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 arrival only FLOOR
    db 4, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT
    db 4, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 PIT
    db 4, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 PIT
    db 5, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 PIT
    db 4, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9 PIT
    db 6, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #10 PIT
    db 6, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #11 PIT
    db 6, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #12 PIT
    db 6, 5, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #13 PIT
    db 6, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #14 PIT
    db 7, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #15 PIT
    db 8, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #16 PIT
    db 8, 5, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #17 PIT
    db 8, 6, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #18 PIT
    db 8, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #19 PIT
    db 8, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #20 PIT
    db 9, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #21 PIT
    db 10, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #22 PIT
    db 11, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #23 PIT
    db 10, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #24 PIT
    db 10, 5, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #25 PIT
    db 12, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #26 PIT
    db 12, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #27 PIT
    db 12, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #28 PIT
    db 12, 5, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #29 PIT
    db 10, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #30 PIT
    db 11, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #31 PIT
    db 12, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #32 PIT
    db 13, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #33 PIT
ASSERT @ - JohtoEcruteakGymRuntimeObjects == 2 + 32 * 4
ASSERT 32 * 4 <= 128
    db 0, 0
JohtoEcruteakGymRuntimeRoles:: INCBIN "data/johto_gym_stage/EcruteakGym.runtime_roles.bin"
ASSERT @ - JohtoEcruteakGymRuntimeRoles == 180
JohtoCianwoodGymRuntimeBlocks:: INCBIN "data/johto_gym_stage/CianwoodGym.gold.blk"
ASSERT @ - JohtoCianwoodGymRuntimeBlocks == 45
JohtoCianwoodGymRuntimeHeader::
    db JOHTO_TOWER
    db 9, 5
    dw JohtoCianwoodGymRuntimeBlocks
    dw JohtoCianwoodGymTextPointers396C
    dw JohtoGymText396A
    db 0
    dw JohtoCianwoodGymRuntimeObjects
ASSERT @ - JohtoCianwoodGymRuntimeHeader == 12
JohtoCianwoodGymRuntimeObjects::
    db $00
    db 2
    db 17, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 17, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
ASSERT @ - JohtoCianwoodGymRuntimeObjects == 2 + 2 * 4
ASSERT 2 * 4 <= 128
    db 0 ; no signs
    db 4 ; Gold Strength sprites, including the stone near Chuck
    object SPRITE_BOULDER, 5, 1, STAY, BOULDER_MOVEMENT_BYTE_2, $1
    object SPRITE_BOULDER, 3, 7, STAY, BOULDER_MOVEMENT_BYTE_2, $2
    object SPRITE_BOULDER, 4, 7, STAY, BOULDER_MOVEMENT_BYTE_2, $3
    object SPRITE_BOULDER, 5, 7, STAY, BOULDER_MOVEMENT_BYTE_2, $4
JohtoCianwoodGymTextPointers396C:
    dw JohtoCianwoodGymStoneText396C, JohtoCianwoodGymStoneText396C
    dw JohtoCianwoodGymStoneText396C, JohtoCianwoodGymStoneText396C
JohtoCianwoodGymStoneText396C:
    text "A heavy boulder."
    line "It won't budge."
    done
    db "@"
JohtoCianwoodGymRuntimeRoles:: INCBIN "data/johto_gym_stage/CianwoodGym.gold_roles.bin"
ASSERT @ - JohtoCianwoodGymRuntimeRoles == 180
JohtoOlivineGymRuntimeBlocks:: INCBIN "data/johto_gym_stage/OlivineGym.gold.blk"
ASSERT @ - JohtoOlivineGymRuntimeBlocks == 40
JohtoOlivineGymRuntimeHeader::
    db JOHTO_CHAMPIONS_ROOM
    db 8, 5
    dw JohtoOlivineGymRuntimeBlocks
    dw JohtoGymText396A
    dw JohtoGymText396A
    db 0
    dw JohtoOlivineGymRuntimeObjects
ASSERT @ - JohtoOlivineGymRuntimeHeader == 12
JohtoOlivineGymRuntimeObjects::
    db $00
    db 2
    db 15, 4, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 15, 5, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
ASSERT @ - JohtoOlivineGymRuntimeObjects == 2 + 2 * 4
ASSERT 2 * 4 <= 128
    db 0, 0
JohtoOlivineGymRuntimeRoles:: INCBIN "data/johto_gym_stage/OlivineGym.gold_roles.bin"
ASSERT @ - JohtoOlivineGymRuntimeRoles == 160
JohtoMahoganyGymRuntimeBlocks:: INCBIN "data/johto_gym_stage/MahoganyGym.gold.blk"
ASSERT @ - JohtoMahoganyGymRuntimeBlocks == 45
JohtoMahoganyGymRuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoMahoganyGymRuntimeBlocks
    dw JohtoGymText396A
    dw JohtoGymText396A
    db 0
    dw JohtoMahoganyGymRuntimeObjects
ASSERT @ - JohtoMahoganyGymRuntimeHeader == 12
JohtoMahoganyGymRuntimeObjects::
    db $00
    db 2
    db 17, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 17, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
ASSERT @ - JohtoMahoganyGymRuntimeObjects == 2 + 2 * 4
ASSERT 2 * 4 <= 128
    db 0, 0
JohtoMahoganyGymRuntimeRoles:: INCBIN "data/johto_gym_stage/MahoganyGym.gold_roles.bin"
ASSERT @ - JohtoMahoganyGymRuntimeRoles == 180
JohtoBlackthornGym1FRuntimeOriginalBlocks:: INCBIN "data/johto_gym_stage/BlackthornGym1F.gold.blk"
JohtoBlackthornGym1FRuntimeBlocks:: INCBIN "data/johto_gym_stage/BlackthornGym1F.runtime.blk"
ASSERT @ - JohtoBlackthornGym1FRuntimeBlocks == 45
JohtoBlackthornGym1FRuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornGym1FRuntimeBlocks
    dw JohtoGymText396A
    dw JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornGym1FRuntimeHeader == 12
JohtoBlackthornGym1FRuntimeObjects::
    db $00
    db 7
    db 17, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 17, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 7, 1, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 9, 7, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 LADDER
    db 6, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 arrival only FLOOR
    db 7, 7, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 arrival only FLOOR
    db 6, 7, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 arrival only FLOOR
ASSERT @ - JohtoBlackthornGym1FRuntimeObjects == 2 + 7 * 4
ASSERT 7 * 4 <= 128
    db 0, 0
JohtoBlackthornGym1FRuntimeRoles:: INCBIN "data/johto_gym_stage/BlackthornGym1F.runtime_roles.bin"
ASSERT @ - JohtoBlackthornGym1FRuntimeRoles == 180
JohtoBlackthornGym2FRuntimeBlocks:: INCBIN "data/johto_gym_stage/BlackthornGym2F.gold.blk"
ASSERT @ - JohtoBlackthornGym2FRuntimeBlocks == 45
JohtoBlackthornGym2FRuntimeHeader::
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornGym2FRuntimeBlocks
    dw JohtoBlackthornTextPointers396D
    dw JohtoBlackthornScript396D
    db 0
    dw JohtoBlackthornGym2FRuntimeObjects
ASSERT @ - JohtoBlackthornGym2FRuntimeHeader == 12
JohtoBlackthornGym2FRuntimeObjects::
    db $00
    db 5
    db 7, 1, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 9, 7, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 LADDER
    db 5, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT
    db 7, 8, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT
    db 3, 8, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 PIT
ASSERT @ - JohtoBlackthornGym2FRuntimeObjects == 2 + 5 * 4
ASSERT 5 * 4 <= 128
    db 0 ; no signs
    db 6 ; all original Gold Strength stones, original stone order
    object SPRITE_BOULDER, 8, 2, STAY, BOULDER_MOVEMENT_BYTE_2, $1
    object SPRITE_BOULDER, 2, 3, STAY, BOULDER_MOVEMENT_BYTE_2, $2
    object SPRITE_BOULDER, 6, 16, STAY, BOULDER_MOVEMENT_BYTE_2, $3
    object SPRITE_BOULDER, 3, 3, STAY, BOULDER_MOVEMENT_BYTE_2, $4
    object SPRITE_BOULDER, 6, 1, STAY, BOULDER_MOVEMENT_BYTE_2, $5
    object SPRITE_BOULDER, 8, 14, STAY, BOULDER_MOVEMENT_BYTE_2, $6
JohtoBlackthornGym2FRuntimeRoles:: INCBIN "data/johto_gym_stage/BlackthornGym2F.gold_roles.bin"
ASSERT @ - JohtoBlackthornGym2FRuntimeRoles == 180
JohtoGymText396A:
    call EnableAutoTextBoxDrawing
    ret
; DE packs character-grid dimensions: D = width (X), E = height (Y).
; The header stores height first, width second; do not copy its order into DE.
JohtoGymGrid396A:
    ld a, [wCurLocalMapID]
    cp JOHTO_VIOLET_GYM_LOCAL_ID
    jp z, .map130
    cp JOHTO_AZALEA_GYM_LOCAL_ID
    jp z, .map139
    cp JOHTO_GOLDENROD_GYM_LOCAL_ID
    jp z, .map140
    cp JOHTO_ECRUTEAK_GYM_LOCAL_ID
    jp z, .map164
    cp JOHTO_CIANWOOD_GYM_LOCAL_ID
    jp z, .map41
    cp JOHTO_OLIVINE_GYM_LOCAL_ID
    jp z, .map31
    cp JOHTO_MAHOGANY_GYM_LOCAL_ID
    jp z, .map76
    cp JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID
    jp z, .map80
    cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
    jp z, .map81
    and a
    ret
.map130
    ld hl, JohtoVioletGymRuntimeRoles
    ld de, $0a10
    scf
    ret
.map139
    ld hl, JohtoAzaleaGymRuntimeRoles
    ld de, $0a10
    scf
    ret
.map140
    ld hl, JohtoGoldenrodGymRuntimeRoles
    ld de, $1412
    scf
    ret
.map164
    ld hl, JohtoEcruteakGymRuntimeRoles
    ld de, $0a12
    scf
    ret
.map41
    ld hl, JohtoCianwoodGymRuntimeRoles
    ld de, $0a12
    scf
    ret
.map31
    ld hl, JohtoOlivineGymRuntimeRoles
    ld de, $0a10
    scf
    ret
.map76
    ld hl, JohtoMahoganyGymRuntimeRoles
    ld de, $0a12
    scf
    ret
.map80
    ld hl, JohtoBlackthornGym1FRuntimeRoles
    call JohtoBlackthornSelectRoles396D
    ld de, $0a12
    scf
    ret
.map81
    ld hl, JohtoBlackthornGym2FRuntimeRoles
    ld de, $0a12
    scf
    ret
JohtoGymTarget396A:
    call JohtoGymGrid396A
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
JohtoGymEdge396A::
    call JohtoGymTarget396A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoGymRole396A:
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
JohtoGymCurrentRole396A:
    call JohtoGymGrid396A
    jr nc, .bad
    ld a, [wYCoord]
    cp e
    jr nc, .bad
    ld b, a
    ld a, [wXCoord]
    cp d
    jr nc, .bad
    ld c, a
    call JohtoGymRole396A
    ret
.bad
    ld a, 1 ; WALL
    ret
JohtoGymCarpet396A::
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr nz, .no
    call JohtoGymCurrentRole396A
    cp 5
    jr nz, .no
    ld e, 1
    ret
.no
    ld e, 0
    ret
JohtoGymMode396A::
    call JohtoGymCurrentRole396A
    cp 3 ; PIT
    jr z, .immediate
    cp 4 ; LADDER
    jr z, .immediate
    ld e, 1 ; floor receiver or directional carpet never auto-warps
    ret
.immediate
    ld e, 2
    ret
JohtoGymLand396A::
    call JohtoGymCarpet396A
    ld a, e
    and a
    jr nz, .blocked
    ; Gold UP_WALL blocks UP on departure and DOWN on entry.
    call JohtoGymCurrentRole396A
    cp 6
    jr nz, .target
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .blocked
.target
    call JohtoGymTarget396A
    jr nc, .blocked
    call JohtoGymRole396A
    cp 1
    jr z, .blocked
    cp 6
    jr nz, .allowed
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoGymIsIce396A::
    call JohtoGymCurrentRole396A
    cp 2 ; return Z only on actual ICE
    ret
JohtoGymCityBefore396A::
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, JohtoGymCityNo396A
    ld c, 1
    jr JohtoGymCityMatch396A
JohtoGymCityAfter396A::
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, JohtoGymCityNo396A
    ld c, 0
    call JohtoGymCityMatch396A
    ld a, e
    and a
    ret z
    ld e, 2
    ret
JohtoGymCityNo396A:
    ld e, 0
    ret
JohtoGymCityMatch396A:
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_VIOLET_CITY_LOCAL_ID
    jr z, .city0
    cp JOHTO_AZALEA_TOWN_LOCAL_ID
    jr z, .city1
    cp JOHTO_GOLDENROD_CITY_LOCAL_ID
    jr z, .city2
    cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
    jr z, .city3
    cp JOHTO_CIANWOOD_CITY_LOCAL_ID
    jr z, .city4
    cp JOHTO_OLIVINE_CITY_LOCAL_ID
    jr z, .city5
    cp JOHTO_MAHOGANY_TOWN_LOCAL_ID
    jr z, .city6
    cp JOHTO_BLACKTHORN_CITY_LOCAL_ID
    jr z, .city7
    ret
.city0
    ld b, 18
    ld d, 17
    jr .match
.city1
    ld b, 10
    ld d, 15
    jr .match
.city2
    ld b, 24
    ld d, 7
    jr .match
.city3
    ld b, 6
    ld d, 27
    jr .match
.city4
    ld b, 8
    ld d, 43
    jr .match
.city5
    ld b, 10
    ld d, 11
    jr .match
.city6
    ld b, 6
    ld d, 13
    jr .match
.city7
    ld b, 18
    ld d, 11
    jr .match
.match
    ld a, [wXCoord]
    cp b
    ret nz
    ld a, d
    add c
    ld b, a
    ld a, [wYCoord]
    cp b
    ret nz
    ld e, 1
    ret

; REF-396C: Cianwood Strength uses Gold character-cell geometry, not RBY
; metatile passability. The shared push executor owns movement/dust/SFX.
; Stock predef returns D=stone Y, E=stone X, $ffdb direction bits.
JohtoCianwoodStrengthPush396C::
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
    ; Preserve target BC: the grid selector changes HL/DE/A only.
    call JohtoGymGrid396A
    jr nc, .blocked
    ld a, b
    cp e
    jr nc, .blocked
    ld a, c
    cp d
    jr nc, .blocked
    call JohtoGymRole396A
    and a ; only Gold FLOOR for Cianwood; Blackthorn has three designated PIT drops
    jr z, .sprites
    cp 3
    jr nz, .blocked
    ld a, [wCurLocalMapID]
    cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
    jr nz, .blocked
    call JohtoBlackthornCanDrop396D
    jr nc, .blocked
.sprites
    callba CheckForBoulderCollisionWithSprites
    jr c, .blocked
    xor a
    ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a
    ret
.blocked
    ld a, $ff
    ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a
    ret

INCLUDE "data/johto_gym_stage/blackthorn_strength_396d.asm"
