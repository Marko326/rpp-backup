; REF-389A Gold lighthouse: 12 PITs, 12 arrival-only FLOOR records.
JohtoOlivineLighthouse1FRuntimeBlocks:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse1F.gold.blk"
ASSERT @ - JohtoOlivineLighthouse1FRuntimeBlocks == 90
JohtoOlivineLighthouse1FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 9, 10
    dw JohtoOlivineLighthouse1FRuntimeBlocks
    dw JohtoLighthouseText389A
    dw JohtoLighthouseScript389A
    db 0
    dw JohtoOlivineLighthouse1FRuntimeObjects
ASSERT @ - JohtoOlivineLighthouse1FRuntimeHeader == 12
JohtoOlivineLighthouse1FRuntimeObjects::
    db $00
    db 5
    db 17, 10, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 17, 11, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 11, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 13, 16, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 FLOOR
    db 13, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 FLOOR
    db 0, 0
JohtoOlivineLighthouse1FRuntimeRoles:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse1F.gold_roles.bin"
ASSERT @ - JohtoOlivineLighthouse1FRuntimeRoles == 360
JohtoOlivineLighthouse2FRuntimeBlocks:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse2F.gold.blk"
ASSERT @ - JohtoOlivineLighthouse2FRuntimeBlocks == 90
JohtoOlivineLighthouse2FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 9, 10
    dw JohtoOlivineLighthouse2FRuntimeBlocks
    dw JohtoLighthouseText389A
    dw JohtoLighthouseScript389A
    db 0
    dw JohtoOlivineLighthouse2FRuntimeObjects
ASSERT @ - JohtoOlivineLighthouse2FRuntimeHeader == 12
JohtoOlivineLighthouse2FRuntimeObjects::
    db $00
    db 6
    db 11, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 3, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 LADDER
    db 13, 16, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT
    db 13, 17, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT
    db 11, 16, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 FLOOR
    db 11, 17, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 FLOOR
    db 0, 0
JohtoOlivineLighthouse2FRuntimeRoles:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse2F.gold_roles.bin"
ASSERT @ - JohtoOlivineLighthouse2FRuntimeRoles == 360
JohtoOlivineLighthouse3FRuntimeBlocks:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse3F.gold.blk"
ASSERT @ - JohtoOlivineLighthouse3FRuntimeBlocks == 90
JohtoOlivineLighthouse3FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 9, 10
    dw JohtoOlivineLighthouse3FRuntimeBlocks
    dw JohtoLighthouseText389A
    dw JohtoLighthouseScript389A
    db 0
    dw JohtoOlivineLighthouse3FRuntimeObjects
ASSERT @ - JohtoOlivineLighthouse3FRuntimeHeader == 12
JohtoOlivineLighthouse3FRuntimeObjects::
    db $00
    db 9
    db 3, 13, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 3, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 LADDER
    db 5, 9, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 11, 16, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT
    db 11, 17, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 PIT
    db 9, 16, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 FLOOR
    db 9, 17, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 FLOOR
    db 3, 8, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #8 FLOOR
    db 3, 9, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9 FLOOR
    db 0, 0
JohtoOlivineLighthouse3FRuntimeRoles:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse3F.gold_roles.bin"
ASSERT @ - JohtoOlivineLighthouse3FRuntimeRoles == 360
JohtoOlivineLighthouse4FRuntimeBlocks:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse4F.gold.blk"
ASSERT @ - JohtoOlivineLighthouse4FRuntimeBlocks == 90
JohtoOlivineLighthouse4FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 9, 10
    dw JohtoOlivineLighthouse4FRuntimeBlocks
    dw JohtoLighthouseText389A
    dw JohtoLighthouseScript389A
    db 0
    dw JohtoOlivineLighthouse4FRuntimeObjects
ASSERT @ - JohtoOlivineLighthouse4FRuntimeHeader == 12
JohtoOlivineLighthouse4FRuntimeObjects::
    db $00
    db 10
    db 3, 13, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 5, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 LADDER
    db 7, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 5, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 LADDER
    db 9, 16, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 PIT
    db 9, 17, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 PIT
    db 3, 8, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 PIT
    db 3, 9, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #8 PIT
    db 7, 16, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9 FLOOR
    db 7, 17, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #10 FLOOR
    db 0, 0
JohtoOlivineLighthouse4FRuntimeRoles:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse4F.gold_roles.bin"
ASSERT @ - JohtoOlivineLighthouse4FRuntimeRoles == 360
JohtoOlivineLighthouse5FRuntimeBlocks:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse5F.gold.blk"
ASSERT @ - JohtoOlivineLighthouse5FRuntimeBlocks == 90
JohtoOlivineLighthouse5FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 9, 10
    dw JohtoOlivineLighthouse5FRuntimeBlocks
    dw JohtoLighthouseText389A
    dw JohtoLighthouseScript389A
    db 0
    dw JohtoOlivineLighthouse5FRuntimeObjects
ASSERT @ - JohtoOlivineLighthouse5FRuntimeHeader == 12
JohtoOlivineLighthouse5FRuntimeObjects::
    db $00
    db 7
    db 15, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 5, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 LADDER
    db 7, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 LADDER
    db 7, 16, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT
    db 7, 17, 9, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 PIT
    db 5, 16, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 FLOOR
    db 5, 17, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 FLOOR
    db 0, 0
JohtoOlivineLighthouse5FRuntimeRoles:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse5F.gold_roles.bin"
ASSERT @ - JohtoOlivineLighthouse5FRuntimeRoles == 360
JohtoOlivineLighthouse6FRuntimeBlocks:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse6F.gold.blk"
ASSERT @ - JohtoOlivineLighthouse6FRuntimeBlocks == 90
JohtoOlivineLighthouse6FRuntimeHeader::
    db JOHTO_LIGHTHOUSE
    db 9, 10
    dw JohtoOlivineLighthouse6FRuntimeBlocks
    dw JohtoLighthouseText389A
    dw JohtoLighthouseScript389A
    db 0
    dw JohtoOlivineLighthouse6FRuntimeObjects
ASSERT @ - JohtoOlivineLighthouse6FRuntimeHeader == 12
JohtoOlivineLighthouse6FRuntimeObjects::
    db $00
    db 3
    db 15, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 5, 16, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 PIT
    db 5, 17, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT
    db 0, 0
JohtoOlivineLighthouse6FRuntimeRoles:: INCBIN "data/johto_lighthouse_stage/OlivineLighthouse6F.gold_roles.bin"
ASSERT @ - JohtoOlivineLighthouse6FRuntimeRoles == 360
JohtoLighthouseText389A:
JohtoLighthouseScript389A:
    call EnableAutoTextBoxDrawing
    ret
; B=y, C=x. Out A=Gold collision role (1=wall on invalid).
JohtoLighthouseRole389A:
    ld a, b
    cp 18
    jr nc, .wall
    ld a, c
    cp 20
    jr nc, .wall
    ld a, [wCurLocalMapID]
    ld hl, JohtoOlivineLighthouse1FRuntimeRoles
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    jr z, .index
    ld hl, JohtoOlivineLighthouse2FRuntimeRoles
    cp JOHTO_OLIVINE_LIGHTHOUSE_2F_LOCAL_ID
    jr z, .index
    ld hl, JohtoOlivineLighthouse3FRuntimeRoles
    cp JOHTO_OLIVINE_LIGHTHOUSE_3F_LOCAL_ID
    jr z, .index
    ld hl, JohtoOlivineLighthouse4FRuntimeRoles
    cp JOHTO_OLIVINE_LIGHTHOUSE_4F_LOCAL_ID
    jr z, .index
    ld hl, JohtoOlivineLighthouse5FRuntimeRoles
    cp JOHTO_OLIVINE_LIGHTHOUSE_5F_LOCAL_ID
    jr z, .index
    ld hl, JohtoOlivineLighthouse6FRuntimeRoles
    cp JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID
    jr z, .index
    jr .wall
.index
    ld e, c
    ld d, 0
    add hl, de
    ld e, 20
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

; Direction and both endpoints bounds checked before any role lookup.
JohtoLighthouseTarget389A:
    ld a, [wYCoord]
    cp 18
    jr nc, .bad
    ld b, a
    ld a, [wXCoord]
    cp 20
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
    cp 18
    jr nc, .bad
    ld a, c
    cp 20
    jr nc, .bad
    scf
    ret
.bad
    and a
    ret
JohtoLighthouseEdge389A::
    call JohtoLighthouseTarget389A
    ld e, 1
    ret nc
    ld e, 0
    ret
JohtoLighthouseLand389A::
    call JohtoLighthouseTarget389A
    jr nc, .blocked
    call JohtoLighthouseRole389A
    and a ; FLOOR
    jr z, .allowed
    cp 4 ; LADDER: already registered coordinates
    jr z, .allowed
    cp 27 ; PIT
    jr z, .allowed
    cp 14 ; DOWN carpet: stand, exit on collision only
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoLighthouseMode389A::
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoLighthouseRole389A
    ld e, 1
    cp 4
    jr z, .step
    cp 27 ; PIT
    ret nz
.step
    ld e, 2
    ret
JohtoLighthouseCarpet389A::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 17
    ret nz
    ld a, [wXCoord]
    cp 10
    jr z, .yes
    cp 11
    ret nz
.yes
    ld e, 1
    ret


JohtoLighthouseGFX389A:: INCBIN "data/johto_lighthouse_stage/lighthouse.gold_96tiles.2bpp"
ASSERT @ - JohtoLighthouseGFX389A == $600
JohtoLighthouseMeta389A:: INCBIN "data/johto_lighthouse_stage/lighthouse.gold_metatiles.bin"
ASSERT @ - JohtoLighthouseMeta389A == $400

; Far-call E=1 only for a registered PIT source, never a landing FLOOR.
JohtoLighthousePit389A::
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoLighthouseRole389A
    ld e, 0
    cp 27
    ret nz
    inc e
    ret
