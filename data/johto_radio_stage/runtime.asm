; REF-392A Gold Radio Tower, temporarily open Card Key shutter.
JohtoRadioTower1FRuntimeBlocks:: INCBIN "data/johto_radio_stage/RadioTower1F.gold.blk"
ASSERT @ - JohtoRadioTower1FRuntimeBlocks == 36
JohtoRadioTower1FRuntimeHeader::
    db JOHTO_RADIO_TOWER
    db 4, 9
    dw JohtoRadioTower1FRuntimeBlocks
    dw JohtoRadioText392A
    dw JohtoRadioScript392A
    db 0
    dw JohtoRadioTower1FRuntimeObjects
ASSERT @ - JohtoRadioTower1FRuntimeHeader == 12
JohtoRadioTower1FRuntimeObjects::
    db $00
    db 3
    db 7, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 7, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 0, 15, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 0, 0
JohtoRadioTower1FRuntimeRoles:: INCBIN "data/johto_radio_stage/RadioTower1F.gold_roles.bin"
ASSERT @ - JohtoRadioTower1FRuntimeRoles == 144
JohtoRadioTower2FRuntimeBlocks:: INCBIN "data/johto_radio_stage/RadioTower2F.gold.blk"
ASSERT @ - JohtoRadioTower2FRuntimeBlocks == 36
JohtoRadioTower2FRuntimeHeader::
    db JOHTO_RADIO_TOWER
    db 4, 9
    dw JohtoRadioTower2FRuntimeBlocks
    dw JohtoRadioText392A
    dw JohtoRadioScript392A
    db 0
    dw JohtoRadioTower2FRuntimeObjects
ASSERT @ - JohtoRadioTower2FRuntimeHeader == 12
JohtoRadioTower2FRuntimeObjects::
    db $00
    db 2
    db 0, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 0, 15, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 0, 0
JohtoRadioTower2FRuntimeRoles:: INCBIN "data/johto_radio_stage/RadioTower2F.gold_roles.bin"
ASSERT @ - JohtoRadioTower2FRuntimeRoles == 144
JohtoRadioTower3FOriginalBlocks:: INCBIN "data/johto_radio_stage/RadioTower3F.gold.blk"
JohtoRadioTower3FRuntimeBlocks:: INCBIN "data/johto_radio_stage/RadioTower3F.runtime.blk"
ASSERT @ - JohtoRadioTower3FRuntimeBlocks == 36
JohtoRadioTower3FRuntimeHeader::
    db JOHTO_RADIO_TOWER
    db 4, 9
    dw JohtoRadioTower3FRuntimeBlocks
    dw JohtoRadioText392A
    dw JohtoRadioScript392A
    db 0
    dw JohtoRadioTower3FRuntimeObjects
ASSERT @ - JohtoRadioTower3FRuntimeHeader == 12
JohtoRadioTower3FRuntimeObjects::
    db $00
    db 3
    db 0, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 0, 7, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 0, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 0, 0
JohtoRadioTower3FRuntimeRoles:: INCBIN "data/johto_radio_stage/RadioTower3F.runtime_roles.bin"
ASSERT @ - JohtoRadioTower3FRuntimeRoles == 144
JohtoRadioTower4FRuntimeBlocks:: INCBIN "data/johto_radio_stage/RadioTower4F.gold.blk"
ASSERT @ - JohtoRadioTower4FRuntimeBlocks == 36
JohtoRadioTower4FRuntimeHeader::
    db JOHTO_RADIO_TOWER
    db 4, 9
    dw JohtoRadioTower4FRuntimeBlocks
    dw JohtoRadioText392A
    dw JohtoRadioScript392A
    db 0
    dw JohtoRadioTower4FRuntimeObjects
ASSERT @ - JohtoRadioTower4FRuntimeHeader == 12
JohtoRadioTower4FRuntimeObjects::
    db $00
    db 4
    db 0, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 0, 9, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 0, 12, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 0, 17, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4
    db 0, 0
JohtoRadioTower4FRuntimeRoles:: INCBIN "data/johto_radio_stage/RadioTower4F.gold_roles.bin"
ASSERT @ - JohtoRadioTower4FRuntimeRoles == 144
JohtoRadioTower5FRuntimeBlocks:: INCBIN "data/johto_radio_stage/RadioTower5F.gold.blk"
ASSERT @ - JohtoRadioTower5FRuntimeBlocks == 36
JohtoRadioTower5FRuntimeHeader::
    db JOHTO_RADIO_TOWER
    db 4, 9
    dw JohtoRadioTower5FRuntimeBlocks
    dw JohtoRadioText392A
    dw JohtoRadioScript392A
    db 0
    dw JohtoRadioTower5FRuntimeObjects
ASSERT @ - JohtoRadioTower5FRuntimeHeader == 12
JohtoRadioTower5FRuntimeObjects::
    db $00
    db 2
    db 0, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 0, 12, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 0, 0
JohtoRadioTower5FRuntimeRoles:: INCBIN "data/johto_radio_stage/RadioTower5F.gold_roles.bin"
ASSERT @ - JohtoRadioTower5FRuntimeRoles == 144
JohtoRadioText392A:
JohtoRadioScript392A:
    call EnableAutoTextBoxDrawing
    ret
JohtoRadioGrid392A:
    ld a, [wCurLocalMapID]
    cp JOHTO_RADIO_TOWER_1F_LOCAL_ID
    jr z, .map179
    cp JOHTO_RADIO_TOWER_2F_LOCAL_ID
    jr z, .map180
    cp JOHTO_RADIO_TOWER_3F_LOCAL_ID
    jr z, .map181
    cp JOHTO_RADIO_TOWER_4F_LOCAL_ID
    jr z, .map182
    cp JOHTO_RADIO_TOWER_5F_LOCAL_ID
    jr z, .map183
    and a
    ret
.map179
    ld hl, JohtoRadioTower1FRuntimeRoles
    ld de, $1208
    scf
    ret
.map180
    ld hl, JohtoRadioTower2FRuntimeRoles
    ld de, $1208
    scf
    ret
.map181
    ld hl, JohtoRadioTower3FRuntimeRoles
    ld de, $1208
    scf
    ret
.map182
    ld hl, JohtoRadioTower4FRuntimeRoles
    ld de, $1208
    scf
    ret
.map183
    ld hl, JohtoRadioTower5FRuntimeRoles
    ld de, $1208
    scf
    ret
JohtoRadioTarget392A:
    call JohtoRadioGrid392A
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
JohtoRadioEdge392A::
    call JohtoRadioTarget392A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoRadioRole392A:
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
JohtoRadioLand392A::
    call JohtoRadioTarget392A
    jr nc, .blocked
    call JohtoRadioRole392A
    and a
    jr z, .allowed
    cp 26 ; STAIRCASE
    jr z, .allowed
    cp 14 ; DOWN carpet
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoRadioMode392A::
    ld e, 1
    ld a, [wCurLocalMapID]
    cp JOHTO_RADIO_TOWER_1F_LOCAL_ID
    jp z, .mode179
    cp JOHTO_RADIO_TOWER_2F_LOCAL_ID
    jp z, .mode180
    cp JOHTO_RADIO_TOWER_3F_LOCAL_ID
    jp z, .mode181
    cp JOHTO_RADIO_TOWER_4F_LOCAL_ID
    jp z, .mode182
    cp JOHTO_RADIO_TOWER_5F_LOCAL_ID
    jp z, .mode183
    ret
.mode179
    ld a, [wXCoord]
    cp 15
    jr nz, .next179_2
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next179_2
    ret
.mode180
    ld a, [wXCoord]
    cp 0
    jr nz, .next180_0
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next180_0
    ld a, [wXCoord]
    cp 15
    jr nz, .next180_1
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next180_1
    ret
.mode181
    ld a, [wXCoord]
    cp 0
    jr nz, .next181_0
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next181_0
    ld a, [wXCoord]
    cp 7
    jr nz, .next181_1
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next181_1
    ld a, [wXCoord]
    cp 17
    jr nz, .next181_2
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next181_2
    ret
.mode182
    ld a, [wXCoord]
    cp 0
    jr nz, .next182_0
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next182_0
    ld a, [wXCoord]
    cp 9
    jr nz, .next182_1
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next182_1
    ld a, [wXCoord]
    cp 12
    jr nz, .next182_2
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next182_2
    ld a, [wXCoord]
    cp 17
    jr nz, .next182_3
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next182_3
    ret
.mode183
    ld a, [wXCoord]
    cp 0
    jr nz, .next183_0
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next183_0
    ld a, [wXCoord]
    cp 12
    jr nz, .next183_1
    ld a, [wYCoord]
    cp 0
    jp z, .warp
.next183_1
    ret
.warp
    ld e, 2
    ret
JohtoRadioCarpet392A::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_RADIO_TOWER_1F_LOCAL_ID
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 7
    ret nz
    ld a, [wXCoord]
    cp 2
    jr z, .yes
    cp 3
    ret nz
.yes
    ld e, 1
    ret
JohtoRadioGFX392A:: INCBIN "data/johto_radio_stage/radio_tower.gold_96tiles.2bpp"
ASSERT @ - JohtoRadioGFX392A == $600
JohtoRadioMeta392A:: INCBIN "data/johto_radio_stage/radio_tower.gold_metatiles.bin"
ASSERT @ - JohtoRadioMeta392A == $400
