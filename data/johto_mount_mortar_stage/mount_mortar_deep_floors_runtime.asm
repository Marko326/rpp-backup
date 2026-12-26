; REF-374O Gold Mount Mortar deep-floor geometry (no NPC/item/event data).
; 2F Gold ID93 / append slot72; B1F Gold ID94 / append slot73.
; These two maps share a BANK-local 40x36 Gold collision role reader.
JohtoMtMortar2FRuntimeBlocks374O::
    INCBIN "data/johto_mount_mortar_stage/MountMortar2FInside.gold.blk"
ASSERT @ - JohtoMtMortar2FRuntimeBlocks374O == 20 * 18
JohtoMtMortar2FGoldRoles374O::
    INCBIN "data/johto_mount_mortar_stage/MountMortar2FInside.gold_roles.bin"
ASSERT @ - JohtoMtMortar2FGoldRoles374O == 40 * 36
JohtoMtMortarB1FRuntimeBlocks374O::
    INCBIN "data/johto_mount_mortar_stage/MountMortarB1F.gold.blk"
ASSERT @ - JohtoMtMortarB1FRuntimeBlocks374O == 20 * 18
JohtoMtMortarB1FGoldRoles374O::
    INCBIN "data/johto_mount_mortar_stage/MountMortarB1F.gold_roles.bin"
ASSERT @ - JohtoMtMortarB1FGoldRoles374O == 40 * 36

JohtoMtMortar2FRuntimeHeader374O::
    db JOHTO_DARK_CAVE
    db 18, 20
    dw JohtoMtMortar2FRuntimeBlocks374O
    dw JohtoMtMortar2FTextPointers374O
    dw JohtoMtMortarDeepScript374O
    db 0
    dw JohtoMtMortar2FObjects374O
JohtoMtMortar2FHeaderEnd374O::
ASSERT JohtoMtMortar2FHeaderEnd374O - JohtoMtMortar2FRuntimeHeader374O == 12
ASSERT BANK(JohtoMtMortar2FRuntimeHeader374O) == BANK(JohtoMtMortar2FRuntimeBlocks374O)
JohtoMtMortarB1FRuntimeHeader374O::
    db JOHTO_DARK_CAVE
    db 18, 20
    dw JohtoMtMortarB1FRuntimeBlocks374O
    dw JohtoMtMortarB1FTextPointers374O
    dw JohtoMtMortarDeepScript374O
    db 0
    dw JohtoMtMortarB1FObjects374O
JohtoMtMortarB1FHeaderEnd374O::
ASSERT JohtoMtMortarB1FHeaderEnd374O - JohtoMtMortarB1FRuntimeHeader374O == 12
ASSERT BANK(JohtoMtMortarB1FRuntimeHeader374O) == BANK(JohtoMtMortarB1FRuntimeBlocks374O)
JohtoMtMortarDeepScript374O::
    call EnableAutoTextBoxDrawing
    ret
JohtoMtMortar2FTextPointers374O:
JohtoMtMortarB1FTextPointers374O:

; Gold original 1-based target numbers translated to 0-based runtime.
JohtoMtMortar2FObjects374O::
    db $09
    db 2
    db 33, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR ; 2F #1 -> outside #4
    db 5, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; 2F #2 -> inside #6
    db 0 ; no items / signs
    db 0 ; no NPCs / events
JohtoMtMortarB1FObjects374O::
    db $09
    db 2
    db 3, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR ; B1F #1 -> inside #5
    db 29, 19, 6, JOHTO_REGISTERED_WARP_SELECTOR ; B1F #2 -> outside #7
    db 0 ; no item/sign scripts
    db 1 ; Gold MountMortarB1F (9,10) Strength boulder; no other NPCs
    object SPRITE_BOULDER, 9, 10, STAY, BOULDER_MOVEMENT_BYTE_2, $1

; In: B=Y, C=X; out: A=Gold tilecoll role; out-of-bounds always WALL.
; RPP callab preserves BC/HL at far-call boundary, and we preserve DE.
JohtoMtMortarDeepRoleAt374O::
    ld a, b
    cp 36
    jr nc, .wall
    ld a, c
    cp 40
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    add hl, hl
    add hl, hl ; 8Y
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl ; 32Y
    add hl, de ; 40Y
    ld d, 0
    ld e, c
    add hl, de
    ld a, [wCurLocalMapID]
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jr z, .basement
    ld de, JohtoMtMortar2FGoldRoles374O
    jr .lookup
.basement
    ld de, JohtoMtMortarB1FGoldRoles374O
.lookup
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret

JohtoMtMortarDeepRoleAhead374O::
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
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
    jr .read
.up
    dec b
    jr .read
.down
    inc b
    jr .read
.left
    dec c
.read
    call JohtoMtMortarDeepRoleAt374O
    jr .done
.bad
    ld a, 1
.done
    pop hl
    pop bc
    ret

; E=0 allowed, E=1 blocked. Surf must not cross walls, ladders, or ledges.
; Jump initiation / exact second simulated step are enforced by HandleLedges.
JohtoMtMortarDeepLandDecision374O::
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .ahead
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarDeepRoleAt374O
    pop hl
    pop bc
    cp 3 ; Gold UP_WALL: do not leave its source toward north
    ret z
.ahead
    call JohtoMtMortarDeepRoleAhead374O
    and a ; FLOOR
    jp z, .allow
    cp 6 ; 2F downward exit carpet
    jp z, .allow
    cp 2 ; WATER: only while Surf is active
    jr nz, .notWater
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    jp .allow
.notWater
    cp 3 ; UP_WALL: cannot enter toward south
    jr nz, .hops
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret z
    jp .allow
.hops
    cp 4
    jp z, .allow ; HOP_DOWN (direction validated by shared Gold ledge handler)
    cp 5
    jp z, .allow ; HOP_LEFT
    cp 10
    jp z, .allow ; HOP_RIGHT
    cp 11
    jp z, .allow ; HOP_DOWN_LEFT
    cp 12
    jp z, .allow ; HOP_DOWN_RIGHT
    cp 8 ; all Gold deep-floor ladders are registered, nothing else
    ret nz
    call JohtoMtMortarDeepLadderAhead374O
    ret
.allow
    ld e, 0
    ret

; Only the three exact original Gold ladder coordinates can be entered.
; This prevents a generic cave-looking tile from becoming a warp.
JohtoMtMortarDeepLadderAhead374O::
    push bc
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .blocked
    inc c
    jr .test
.up
    dec b
    jr .test
.down
    inc b
    jr .test
.left
    dec c
.test
    ld a, [wCurLocalMapID]
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jr z, .basement
    ld a, c
    cp 3
    jr nz, .blocked
    ld a, b
    cp 5
    jr nz, .blocked
    jr .allowed
.basement
    ld a, c
    cp 3
    jr nz, .second
    ld a, b
    cp 3
    jr z, .allowed
.second
    ld a, c
    cp 19
    jr nz, .blocked
    ld a, b
    cp 29
    jr nz, .blocked
.allowed
    ld e, 0
.blocked
    pop bc
    ret

; E=2 WATER, E=0 legal shore, E=1 blocked.
JohtoMtMortarDeepSurfDecision374O::
    ld e, 1
    call JohtoMtMortarDeepRoleAhead374O
    cp 2
    jr nz, .shore
    ld e, 2
    ret
.shore
    and a
    jr z, .floor
    cp 6 ; Gold 2F exit carpet
    jr z, .floor
    cp 3
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret z
.floor
    ld e, 0
    ret

JohtoMtMortarDeepWaterAhead374O::
    call JohtoMtMortarDeepRoleAhead374O
    cp 2
    jr z, .yes
    and a
    ret
.yes
    scf
    ret

JohtoMtMortarDeepBikeFloor374O::
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoMtMortarDeepRoleAt374O
    pop hl
    pop bc
    and a
    jr z, .yes
    cp 6
    jr nz, .no
.yes
    scf
    ret
.no
    and a
    ret

; 2F Gold #1 carpet cannot be auto-activated on arrival; only DOWN exit.
JohtoMtMortarDeepCarpetStand374O::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    ret nz
    ld a, [wYCoord]
    cp 33
    ret nz
    ld a, [wXCoord]
    cp 17
    ret nz
    ld e, 1
    ret
JohtoMtMortarDeepDownCarpet374O::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    jp JohtoMtMortarDeepCarpetStand374O


; REF-374V: return the Gold B1F push destination predicate in E across
; the banked caller (A is not preserved by RPP's callab wrapper).
JohtoMtMortarB1FPushFloor374V::
    ; In D=Gold destination Y, E=Gold destination X: callab overwrites BC.
    ld b, d
    ld c, e
    ld e, 1
    ld a, [wCurLocalMapID]
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    ret nz
    call JohtoMtMortarDeepRoleAt374O
    and a
    ret nz
    ld e, 0
    ret
