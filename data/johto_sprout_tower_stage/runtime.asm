; REF-387A: Gold tower geometry; all ladders registered, no NPC/events.
JohtoSproutTower1FRuntimeBlocks:: INCBIN "data/johto_sprout_tower_stage/SproutTower1F.gold.blk"
ASSERT @ - JohtoSproutTower1FRuntimeBlocks == 80
JohtoSproutTower1FRuntimeHeader::
    db JOHTO_TOWER
    db 8, 10
    dw JohtoSproutTower1FRuntimeBlocks
    dw JohtoSproutText387A
    dw JohtoSproutScript387A
    db 0
    dw JohtoSproutTower1FRuntimeObjects
ASSERT @ - JohtoSproutTower1FRuntimeHeader == 12
JohtoSproutTower1FRuntimeObjects::
    db $00
    db 5
    db 15, 9, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 10, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 4, 6, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 6, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 17, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSproutTower1FRuntimeRoles:: INCBIN "data/johto_sprout_tower_stage/SproutTower1F.gold_roles.bin"
ASSERT @ - JohtoSproutTower1FRuntimeRoles == 320
JohtoSproutTower2FRuntimeBlocks:: INCBIN "data/johto_sprout_tower_stage/SproutTower2F.gold.blk"
ASSERT @ - JohtoSproutTower2FRuntimeBlocks == 80
JohtoSproutTower2FRuntimeHeader::
    db JOHTO_TOWER
    db 8, 10
    dw JohtoSproutTower2FRuntimeBlocks
    dw JohtoSproutText387A
    dw JohtoSproutScript387A
    db 0
    dw JohtoSproutTower2FRuntimeObjects
ASSERT @ - JohtoSproutTower2FRuntimeHeader == 12
JohtoSproutTower2FRuntimeObjects::
    db $00
    db 4
    db 4, 6, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 6, 2, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 17, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 14, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSproutTower2FRuntimeRoles:: INCBIN "data/johto_sprout_tower_stage/SproutTower2F.gold_roles.bin"
ASSERT @ - JohtoSproutTower2FRuntimeRoles == 320
JohtoSproutTower3FRuntimeBlocks:: INCBIN "data/johto_sprout_tower_stage/SproutTower3F.gold.blk"
ASSERT @ - JohtoSproutTower3FRuntimeBlocks == 80
JohtoSproutTower3FRuntimeHeader::
    db JOHTO_TOWER
    db 8, 10
    dw JohtoSproutTower3FRuntimeBlocks
    dw JohtoSproutText387A
    dw JohtoSproutScript387A
    db 0
    dw JohtoSproutTower3FRuntimeObjects
ASSERT @ - JohtoSproutTower3FRuntimeHeader == 12
JohtoSproutTower3FRuntimeObjects::
    db $00
    db 1
    db 14, 10, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSproutTower3FRuntimeRoles:: INCBIN "data/johto_sprout_tower_stage/SproutTower3F.gold_roles.bin"
ASSERT @ - JohtoSproutTower3FRuntimeRoles == 320
JohtoSproutText387A:
JohtoSproutScript387A:
    call EnableAutoTextBoxDrawing
    ret

; B=y, C=x. Out A=Gold collision role (1=wall on invalid).
JohtoSproutRole387A:
    ld a, b
    cp 16
    jr nc, .wall
    ld a, c
    cp 20
    jr nc, .wall
    ld a, [wCurLocalMapID]
    ld hl, JohtoSproutTower1FRuntimeRoles
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    jr z, .index
    ld hl, JohtoSproutTower2FRuntimeRoles
    cp JOHTO_SPROUT_TOWER_2F_LOCAL_ID
    jr z, .index
    ld hl, JohtoSproutTower3FRuntimeRoles
    cp JOHTO_SPROUT_TOWER_3F_LOCAL_ID
    jr nz, .wall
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
JohtoSproutTarget387A:
    ld a, [wYCoord]
    cp 16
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
    cp 16
    jr nc, .bad
    ld a, c
    cp 20
    jr nc, .bad
    scf
    ret
.bad
    and a
    ret
JohtoSproutEdge387A::
    call JohtoSproutTarget387A
    ld e, 1
    ret nc
    ld e, 0
    ret
JohtoSproutLand387A::
    call JohtoSproutTarget387A
    jr nc, .blocked
    call JohtoSproutRole387A
    and a ; FLOOR
    jr z, .allowed
    cp 4 ; LADDER: already registered coordinates
    jr z, .allowed
    cp 14 ; DOWN carpet: stand, exit on collision only
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoSproutMode387A::
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoSproutRole387A
    ld e, 1
    cp 4
    ret nz
    ld e, 2
    ret
JohtoSproutCarpet387A::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 15
    ret nz
    ld a, [wXCoord]
    cp 9
    jr z, .yes
    cp 10
    ret nz
.yes
    ld e, 1
    ret

; Original Gold tileframe sequence, one complete tile per safe VBlank.
; Counter is the existing indoor-unused hMovingBGTilesCounter1 (reset on reload).
; Do not read VRAM: all five frames are encoded directly from frozen Gold PNGs.
JohtoTowerAnimate387A::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurMapTileset]
    cp JOHTO_TOWER
    ret nz
    ld a, [wIsInBattle]
    and a
    ret nz
    ld a, [H_AUTOBGTRANSFERENABLED]
    and a
    ret nz
    ldh a, [hMapLoadVRAMSafeFlag]
    and a
    ret nz
    ldh a, [hTilesetType]
    and a
    ret nz
    ld a, [rVBK]
    and 1
    ret nz
    ld a, [rLY]
    cp $90
    ret c
    cp $96
    ret nc
    ld a, [rSTAT]
    and 3
    cp 1
    ret nz
    ldh a, [hMovingBGTilesCounter1]
    and $7f
    ld c, a
    and $0f
    cp 10
    jr nc, .advance
    ld b, 0
    sla c
    rl b
    sla c
    rl b
    ld hl, JohtoTowerAnimationSchedule387A
    add hl, bc
    ld a, [hli]
    ld e, a
    ld a, [hli]
    ld d, a
    ld a, [hli]
    ld h, [hl]
    ld l, a
    ; Recheck after address calculation. Four full lines remain at cutoff.
    ld a, [rLY]
    cp $90
    ret c
    cp $96
    ret nc
    ld a, [rSTAT]
    and 3
    cp 1
    ret nz
    rept 16
    ld a, [hli]
    ld [de], a
    inc de
    endr
.advance
    ldh a, [hMovingBGTilesCounter1]
    inc a
    and $7f
    ldh [hMovingBGTilesCounter1], a
    ret
JohtoTowerAnimationSchedule387A:
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 0 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 0 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 0 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 0 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 0 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 0 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 0 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 0 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 0 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 0 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 1 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 1 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 1 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 1 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 1 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 1 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 1 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 1 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 1 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 1 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 2 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 2 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 2 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 2 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 2 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 2 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 2 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 2 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 2 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 2 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 3 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 3 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 3 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 3 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 3 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 3 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 3 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 3 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 3 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 3 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 4 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 4 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 4 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 4 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 4 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 4 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 4 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 4 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 4 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 4 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 3 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 3 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 3 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 3 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 3 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 3 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 3 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 3 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 3 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 3 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 2 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 2 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 2 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 2 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 2 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 2 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 2 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 2 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 2 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 2 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
    dw vTileset + $5d * 16, JohtoTowerPillar9387A + 1 * 16
    dw vTileset + $5f * 16, JohtoTowerPillar10387A + 1 * 16
    dw vTileset + $4d * 16, JohtoTowerPillar7387A + 1 * 16
    dw vTileset + $4f * 16, JohtoTowerPillar8387A + 1 * 16
    dw vTileset + $3c * 16, JohtoTowerPillar5387A + 1 * 16
    dw vTileset + $2c * 16, JohtoTowerPillar6387A + 1 * 16
    dw vTileset + $3d * 16, JohtoTowerPillar3387A + 1 * 16
    dw vTileset + $3f * 16, JohtoTowerPillar4387A + 1 * 16
    dw vTileset + $2d * 16, JohtoTowerPillar1387A + 1 * 16
    dw vTileset + $2f * 16, JohtoTowerPillar2387A + 1 * 16
    dw 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ; original six timing slots
ASSERT @ - JohtoTowerAnimationSchedule387A == 128 * 4
JohtoTowerPillar1387A:: INCBIN "data/johto_sprout_tower_stage/pillar1.gold.bin"
ASSERT @ - JohtoTowerPillar1387A == 80
JohtoTowerPillar2387A:: INCBIN "data/johto_sprout_tower_stage/pillar2.gold.bin"
ASSERT @ - JohtoTowerPillar2387A == 80
JohtoTowerPillar3387A:: INCBIN "data/johto_sprout_tower_stage/pillar3.gold.bin"
ASSERT @ - JohtoTowerPillar3387A == 80
JohtoTowerPillar4387A:: INCBIN "data/johto_sprout_tower_stage/pillar4.gold.bin"
ASSERT @ - JohtoTowerPillar4387A == 80
JohtoTowerPillar5387A:: INCBIN "data/johto_sprout_tower_stage/pillar5.gold.bin"
ASSERT @ - JohtoTowerPillar5387A == 80
JohtoTowerPillar6387A:: INCBIN "data/johto_sprout_tower_stage/pillar6.gold.bin"
ASSERT @ - JohtoTowerPillar6387A == 80
JohtoTowerPillar7387A:: INCBIN "data/johto_sprout_tower_stage/pillar7.gold.bin"
ASSERT @ - JohtoTowerPillar7387A == 80
JohtoTowerPillar8387A:: INCBIN "data/johto_sprout_tower_stage/pillar8.gold.bin"
ASSERT @ - JohtoTowerPillar8387A == 80
JohtoTowerPillar9387A:: INCBIN "data/johto_sprout_tower_stage/pillar9.gold.bin"
ASSERT @ - JohtoTowerPillar9387A == 80
JohtoTowerPillar10387A:: INCBIN "data/johto_sprout_tower_stage/pillar10.gold.bin"
ASSERT @ - JohtoTowerPillar10387A == 80
JohtoTowerGFX387A:: INCBIN "data/johto_sprout_tower_stage/tower.gold_96tiles.2bpp"
ASSERT @ - JohtoTowerGFX387A == $600
JohtoTowerMeta387A:: INCBIN "data/johto_sprout_tower_stage/tower.gold_metatiles.bin"
ASSERT @ - JohtoTowerMeta387A == $400
