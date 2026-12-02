; REF-383B runtime resources, registered by REF-383C. The original source is frozen.
; Source files remain frozen. Gold cave atlas is shared, no extra tileset/WRAM.
JohtoVictoryRoadBlocks383B::
    INCBIN "data/johto_victory_road_stage/VictoryRoad.runtime.blk"
ASSERT @ - JohtoVictoryRoadBlocks383B == 360
JohtoVictoryRoadRuntimeHeader383B::
    db JOHTO_DARK_CAVE
    db 36, 10
    dw JohtoVictoryRoadBlocks383B
    dw JohtoVictoryRoadText383B
    dw JohtoVictoryRoadScript383B
    db 0 ; no direct connections
    dw JohtoVictoryRoadObjects383B
ASSERT @ - JohtoVictoryRoadRuntimeHeader383B == 12
ASSERT BANK(JohtoVictoryRoadRuntimeHeader383B) == BANK(JohtoVictoryRoadBlocks383B)
JohtoVictoryRoadScript383B::
    call EnableAutoTextBoxDrawing
    ret
JohtoVictoryRoadText383B:
JohtoVictoryRoadObjects383B::
    db $1d
    db 10 ; #9 arrival only; #10 Route23 exterior
    db 67, 9, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1
    db 49, 1, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2
    db 35, 1, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3
    db 31, 13, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4
    db 17, 13, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5
    db 33, 17, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6
    db 19, 17, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7
    db 11, 0, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #8
    db 27, 0, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9
    db 5, 13, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #10 -> Route23 #3
    db 0 ; no signs/items
    db 0 ; no NPC/events
ASSERT @ - JohtoVictoryRoadObjects383B == 44
ASSERT BANK(JohtoVictoryRoadObjects383B) == BANK(JohtoVictoryRoadRuntimeHeader383B)
JohtoVictoryRoadRoles383B::
    INCBIN "data/johto_victory_road_stage/VictoryRoad.runtime_roles.bin"
ASSERT @ - JohtoVictoryRoadRoles383B == 1440
JohtoVictoryRoadMoveMasks383B::
    INCBIN "data/johto_victory_road_stage/VictoryRoad.runtime_move_masks.bin"
ASSERT @ - JohtoVictoryRoadMoveMasks383B == 1440

; Private same-bank ABI: B=Y, C=X, D=direction; preserve BC/D/HL.
; Index helper: HL=20*Y+X, carry if within bounds, preserve DE.
JohtoVictoryRoadIndex383B:
    ld a, b
    cp 72
    jr nc, .bad
    ld a, c
    cp 20
    jr nc, .bad
    push de
    ld l, b
    ld h, 0
    add hl, hl
    add hl, hl
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl
    add hl, de ; 20Y
    ld d, 0
    ld e, c
    add hl, de
    pop de
    scf
    ret
.bad
    and a
    ret
; A=raw runtime role (0=WALL); safe for invalid coordinates.
JohtoVictoryRoadRoleAt383B::
    push hl
    call JohtoVictoryRoadIndex383B
    jr nc, .wall
    push de
    ld de, JohtoVictoryRoadRoles383B
    add hl, de
    ld a, [hl]
    pop de
    pop hl
    ret
.wall
    xor a
    pop hl
    ret
; Carry iff D is exactly one valid facing bit, never combined input.
JohtoVictoryRoadDirection383B:
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .yes
    cp PLAYER_DIR_DOWN
    jr z, .yes
    cp PLAYER_DIR_LEFT
    jr z, .yes
    cp PLAYER_DIR_RIGHT
    jr z, .yes
    and a
    ret
.yes
    scf
    ret
; E=0 deny, 1 ordinary step, 2 directed two-cell hop. Actual animation and
; public sprite/edge guards still belong to the eventual live caller.
JohtoVictoryRoadStep383B::
    ld e, 0
    call JohtoVictoryRoadDirection383B
    ret nc
    push hl
    call JohtoVictoryRoadIndex383B
    jr nc, .done
    push de
    ld de, JohtoVictoryRoadMoveMasks383B
    add hl, de
    ld a, [hl]
    pop de
    ld h, a
    and d
    jr nz, .walk
    ld a, h
    swap a
    and d
    jr z, .done
    ld e, 2
    jr .done
.walk
    ld e, 1
.done
    pop hl
    ret
; Called ONLY after a matched object: E=2 step-in, E=1 DOWN collision,
; E=0 deny. #9 receive-only; #10 UP step-in to Route23.
JohtoVictoryRoadWarpMode383B::
    ld e, 0
    call JohtoVictoryRoadDirection383B
    ret nc
    push hl
    ld hl, JohtoVictoryRoadWarpModes383B
.loop
    ld a, [hli]
    cp $ff
    jr z, .done
    cp b
    jr nz, .skip
    ld a, [hli]
    cp c
    jr nz, .skipMode
    ld a, [hl]
    cp 2
    jr z, .step
    cp 3
    jr nz, .down
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .step
    jr .done
.down
    ld a, d
    cp PLAYER_DIR_DOWN
    jr nz, .done
    ld e, 1
    jr .done
.step
    ld e, 2
    jr .done
.skip
    inc hl
.skipMode
    inc hl
    jr .loop
.done
    pop hl
    ret
JohtoVictoryRoadWarpModes383B:
    db 67, 9, 1
    db 49, 1, 2
    db 35, 1, 2
    db 31, 13, 2
    db 17, 13, 2
    db 33, 17, 2
    db 19, 17, 2
    db 11, 0, 2
    db 5, 13, 3 ; Gold CAVE mouth, UP step-in only
    db $ff
; Reference rows for the live registry; no routing code reads this copy.
; East Route22, west Route28 and receive-only #9 excluded.
JohtoVictoryRoadWarpRows383B::
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 2, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 3, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 4, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 5, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 6, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 7, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 4, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 5, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 9, MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID, 2, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID, 3, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID
ASSERT @ - JohtoVictoryRoadWarpRows383B == 13 * JOHTO_REGISTERED_WARP_RECORD_BYTES

; REF-383C: native current-map adapters (farcall return E, flags only for Bike).
JohtoVictoryRoadOriginal383C::
    INCBIN "data/johto_victory_road_stage/VictoryRoad.gold.blk"
ASSERT @ - JohtoVictoryRoadOriginal383C == 360
JohtoVictoryRoadCoords383C:
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    ld d, a
    ret
JohtoVictoryRoadLand383C::
    call JohtoVictoryRoadCoords383C
    call JohtoVictoryRoadStep383B
    ld a, e
    ld e, 1
    cp 1 ; HOP is handled by shared ledge executor, not normal walk.
    ret nz
    ld e, 0
    ret
JohtoVictoryRoadEdge383C::
    call JohtoVictoryRoadCoords383C
    ld e, 1
    call JohtoVictoryRoadDirection383B
    ret nc
    call JohtoVictoryRoadIndex383B
    ret nc
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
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
    call JohtoVictoryRoadIndex383B
    ret nc
    ld e, 0
    ret
JohtoVictoryRoadMode383C::
    call JohtoVictoryRoadCoords383C
    call JohtoVictoryRoadWarpMode383B
    ld a, e
    cp 2
    ret z
    ld e, 1 ; deny ordinary step-on; collision gate independently checks exit.
    ret
JohtoVictoryRoadCarpet383C::
    call JohtoVictoryRoadCoords383C
    call JohtoVictoryRoadWarpMode383B
    ld a, e
    cp 1
    ret z
    ld e, 0
    ret
JohtoVictoryRoadBike383C::
    call JohtoVictoryRoadCoords383C
    call JohtoVictoryRoadRoleAt383B
    cp 1 ; Gold FLOOR only for a new mount.
    jr z, .yes
    and a
    ret
.yes
    scf
    ret
