; REF-385C: all four Gold cave maps, native geometry, no NPC/story events.
JohtoSilverCaveRoom1385BBlocks:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom1.gold.blk"
ASSERT @ - JohtoSilverCaveRoom1385BBlocks == 180
JohtoSilverCaveRoom1385BHeader::
    db JOHTO_DARK_CAVE
    db 18, 10
    dw JohtoSilverCaveRoom1385BBlocks
    dw JohtoSilverCave385CText
    dw JohtoSilverCave385CScript
    db 0
    dw JohtoSilverCaveRoom1385BObjects
ASSERT @ - JohtoSilverCaveRoom1385BHeader == 12
JohtoSilverCaveRoom1385BObjects::
    db $09
    db 2
    db 33, 9, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 1, 15, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSilverCaveRoom1385BRoles:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom1.gold_roles.bin"
JohtoSilverCaveRoom1385BLand:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom1.385b_land.bin"
JohtoSilverCaveRoom1385BWater:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom1.385b_surf.bin"
JohtoSilverCaveRoom2385BBlocks:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom2.gold.blk"
ASSERT @ - JohtoSilverCaveRoom2385BBlocks == 270
JohtoSilverCaveRoom2385BHeader::
    db JOHTO_SILVER_CAVE_NITE
    db 18, 15
    dw JohtoSilverCaveRoom2385BBlocks
    dw JohtoSilverCave385CText
    dw JohtoSilverCave385CScript
    db 0
    dw JohtoSilverCaveRoom2385BObjects
ASSERT @ - JohtoSilverCaveRoom2385BHeader == 12
JohtoSilverCaveRoom2385BObjects::
    db $09
    db 4
    db 31, 17, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 5, 11, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 21, 13, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 23, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSilverCaveRoom2385BRoles:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom2.gold_roles.bin"
JohtoSilverCaveRoom2385BLand:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom2.385b_land.bin"
JohtoSilverCaveRoom2385BWater:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom2.385b_surf.bin"
JohtoSilverCaveRoom3385BBlocks:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom3.gold.blk"
ASSERT @ - JohtoSilverCaveRoom3385BBlocks == 180
JohtoSilverCaveRoom3385BHeader::
    db JOHTO_SILVER_CAVE_DAY
    db 18, 10
    dw JohtoSilverCaveRoom3385BBlocks
    dw JohtoSilverCave385CText
    dw JohtoSilverCave385CScript
    db 0
    dw JohtoSilverCaveRoom3385BObjects
ASSERT @ - JohtoSilverCaveRoom3385BHeader == 12
JohtoSilverCaveRoom3385BObjects::
    db $09
    db 1
    db 33, 9, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSilverCaveRoom3385BRoles:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom3.gold_roles.bin"
JohtoSilverCaveRoom3385BLand:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom3.385b_land.bin"
JohtoSilverCaveRoom3385BWater:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom3.385b_surf.bin"
JohtoSilverCaveItemRooms385BBlocks:: INCBIN "data/johto_silver_cave_stage/SilverCaveItemRooms.gold.blk"
ASSERT @ - JohtoSilverCaveItemRooms385BBlocks == 90
JohtoSilverCaveItemRooms385BHeader::
    db JOHTO_SILVER_CAVE_NITE
    db 9, 10
    dw JohtoSilverCaveItemRooms385BBlocks
    dw JohtoSilverCave385CText
    dw JohtoSilverCave385CScript
    db 0
    dw JohtoSilverCaveItemRooms385BObjects
ASSERT @ - JohtoSilverCaveItemRooms385BHeader == 12
JohtoSilverCaveItemRooms385BObjects::
    db $09
    db 2
    db 3, 13, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 7, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoSilverCaveItemRooms385BRoles:: INCBIN "data/johto_silver_cave_stage/SilverCaveItemRooms.gold_roles.bin"
JohtoSilverCaveItemRooms385BLand:: INCBIN "data/johto_silver_cave_stage/SilverCaveItemRooms.385b_land.bin"
JohtoSilverCaveItemRooms385BWater:: INCBIN "data/johto_silver_cave_stage/SilverCaveItemRooms.385b_surf.bin"
JohtoSilverCave385CText:
JohtoSilverCave385CScript:
    call EnableAutoTextBoxDrawing
    ret
JohtoSilverCave385CTable:
    db 20, 36
    dw JohtoSilverCaveRoom1385BRoles, JohtoSilverCaveRoom1385BLand, JohtoSilverCaveRoom1385BWater
    db 30, 36
    dw JohtoSilverCaveRoom2385BRoles, JohtoSilverCaveRoom2385BLand, JohtoSilverCaveRoom2385BWater
    db 20, 36
    dw JohtoSilverCaveRoom3385BRoles, JohtoSilverCaveRoom3385BLand, JohtoSilverCaveRoom3385BWater
    db 20, 18
    dw JohtoSilverCaveItemRooms385BRoles, JohtoSilverCaveItemRooms385BLand, JohtoSilverCaveItemRooms385BWater
; State -> map descriptor. Inputs read from RAM; A/flags are volatile across farcalls.
JohtoSilverCave385CDescriptor:
    ld a, [wCurLocalMapID]
    sub JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    cp 4
    jr nc, .bad
    add a, a
    add a, a
    add a, a
    ld e, a
    ld d, 0
    ld hl, JohtoSilverCave385CTable
    add hl, de
    scf
    ret
.bad
    and a
    ret
; Return HL descriptor, BC index. Carry iff current in bounds.
JohtoSilverCave385CIndex:
    call JohtoSilverCave385CDescriptor
    ret nc
    ld a, [hli]
    ld e, a
    ld d, 0
    ld a, [wYCoord]
    cp [hl]
    jr nc, .bad
    inc hl
    ld b, a
    ld a, [wXCoord]
    cp e
    jr nc, .bad
    ld c, a
    push hl
    ld h, 0
    ld l, c
    ld a, b
    and a
    jr z, .done
.row
    add hl, de
    dec a
    jr nz, .row
.done
    ld b, h
    ld c, l
    pop hl
    scf
    ret
.bad
    and a
    ret
; Return A = current role, 1 for invalid. Uses descriptor pointer.
JohtoSilverCave385CRole:
    call JohtoSilverCave385CIndex
    jr nc, .bad
    ld a, [hli]
    ld h, [hl]
    ld l, a
    add hl, bc
    ld a, [hl]
    ret
.bad
    ld a, 1
    ret
; E=0 land, E=1 blocked, E=2 water. Validate direction before testing masks.
JohtoSilverCave385CStep::
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .dir
    cp PLAYER_DIR_DOWN
    jr z, .dir
    cp PLAYER_DIR_LEFT
    jr z, .dir
    cp PLAYER_DIR_RIGHT
    jr nz, .blocked
.dir
    push af
    call JohtoSilverCave385CIndex
    jr nc, .invalid
    inc hl
    inc hl
    ld a, [hli]
    ld e, a
    ld a, [hli]
    ld d, a
    push hl
    ld h, d
    ld l, e
    add hl, bc
    ld e, [hl]
    pop hl
    ld a, [hli]
    ld h, [hl]
    ld l, a
    add hl, bc
    pop af
    ld d, a
    and [hl]
    jr nz, .water
    ld a, d
    and e
    jr z, .other
    ld e, 0
    ret
.water
    ld e, 2
    ret
.other
    ; D still holds the validated direction. Check dynamic terrain separately.
    jp JohtoSilverCave385CExtraStep
.invalid
    pop af
.blocked
    ld e, 1
    ret
JohtoSilverCave385CLand::
    call JohtoSilverCave385CStep
    ld a, e
    cp 2
    ret nz
    ld e, 1
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    ld e, 0
    ret
JohtoSilverCave385CWaterAhead::
    push de
    call JohtoSilverCave385CIndex
    jr nc, .no
    inc hl
    inc hl
    inc hl
    inc hl
    ld a, [hli]
    ld h, [hl]
    ld l, a
    add hl, bc
    ld a, [wPlayerDirection]
    and [hl]
    jr z, .no
    pop de
    scf
    ret
.no
    pop de
    and a
    ret
; In-map wall collisions must not suppress the shared ledge executor.
JohtoSilverCave385CEdge::
    call JohtoSilverCave385CDescriptor
    jr nc, .deny
    ld a, [hli]
    ld b, a
    ld c, [hl]
    ld a, [wXCoord]
    cp b
    jr nc, .deny
    ld a, [wYCoord]
    cp c
    jr nc, .deny
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .deny
    ld a, [wXCoord]
    inc a
    cp b
    jr c, .allow
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    jr nz, .deny
    jr .seam
.left
    ld a, [wXCoord]
    and a
    jr nz, .allow
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_28_LOCAL_ID
    jr nz, .deny
.seam
    call JohtoSilverCave385CStep
    ld a, e
    and a
    jr z, .allow
    jr .deny
.up
    ld a, [wYCoord]
    and a
    jr nz, .allow
    jr .deny
.down
    ld a, [wYCoord]
    inc a
    cp c
    jr c, .allow
.deny
    ld e, 1
    ret
.allow
    ld e, 0
    ret
; Actual matching Warp is separately verified by the registered router.
JohtoSilverCave385CMode::
    call JohtoSilverCave385CRole
    ld e, 1 ; collision-only by default, bypass legacy tile test
    cp 11 ; DOOR
    jr z, .door
    cp 10 ; CAVE
    ret nz
.door
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld e, 2
    ret
JohtoSilverCave385CCarpet::
    call JohtoSilverCave385CRole
    ld e, 0
    cp 14
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
JohtoSilverCave385CArrival::
    call JohtoSilverCave385CRole
    ld e, 0
    cp 11
    jr z, .step
    cp 10
    ret nz
.step
    ld e, D_DOWN
    ret
JohtoSilverCave385CBike::
    ld a, [wWalkBikeSurfState]
    cp 1
    jr z, .yes
    call JohtoSilverCave385CRole
    ; Gold CAVE + LAND_TILE: include directional floor and Warp carpets.
    and a ; FLOOR
    jr z, .yes
    cp 3 ; UP_WALL
    jr z, .yes
    cp 8 ; HOP_DOWN
    jr z, .yes
    cp 10 ; CAVE
    jr z, .yes
    cp 14 ; WARP_CARPET_DOWN
    jr z, .yes
    cp 24 ; HOP_DOWN_RIGHT
    jr z, .yes
.no
    and a
    ret
.yes
    scf
    ret
JohtoSilverRoom2Falls385C:: INCBIN "data/johto_silver_cave_stage/SilverCaveRoom2.385b_waterfall.bin"
; REF-385F: native Room2 WATER/WATERFALL vertical edges require Surf,
; not the HM state. Ordinary UP entry must be possible so the shared
; CURRENT_DOWN injector can push the player back. Armed/MOVING ascent
; overrides that injector, not collision. Match Mortar/Whirl/Tohjo.
JohtoSilverCave385CExtraStep::
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr nz, .no
    ld a, [wWalkBikeSurfState]
    cp 2
    jr nz, .no
    call JohtoSilverCave385CIndex
    jr nc, .no
    ld hl, JohtoSilverRoom2Falls385C
    add hl, bc
    ld a, [wPlayerDirection]
    and [hl]
    jr z, .no
    ; The generated mask contains only vertical WATER <-> WATERFALL
    ; edges (including WATERFALL <-> WATERFALL). No lateral entry,
    ; dry-land entry or map-edge escape is granted by this path.
    ld e, 2
    ret
.no
    ld e, 1
    ret
; E=1 iff surfing and facing UP into a genuine waterfall (not ordinary water).
JohtoSilverWaterfallTarget385C::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    call JohtoSilverCave385CIndex
    jr nc, .no
    ld hl, JohtoSilverRoom2Falls385C
    add hl, bc
    bit PLAYER_DIR_BIT_UP, [hl]
    jr z, .no
    ld hl, JohtoSilverCaveRoom2385BRoles
    add hl, bc
    ld bc, -30
    add hl, bc
    ld a, [hl]
    cp 13
    jr nz, .no
    ld e, 1
    ret
.no
    ld e, 0
    ret
JohtoSilverWaterfallCurrent385C::
    push de
    call JohtoSilverCave385CRole
    cp 13
    pop de
    ret
