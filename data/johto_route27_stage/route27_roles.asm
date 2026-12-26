; REF-380B: native Crystal roles; NOT yet routed from the public movement gateway.
; 16x16 coordinate lookup: A=stable ID, B=Y, C=X. A=role on return.
; Preserves BC, DE and HL; unknown map and out-of-bounds coordinates are WALL.
DEF ROUTE27_ROLE_FLOOR EQU 0
DEF ROUTE27_ROLE_WALL EQU 1
DEF ROUTE27_ROLE_WATER EQU 2
DEF ROUTE27_ROLE_UP_WALL EQU 3
DEF ROUTE27_ROLE_LADDER EQU 4
DEF ROUTE27_ROLE_TALL_GRASS EQU 5
DEF ROUTE27_ROLE_BUOY EQU 6
DEF ROUTE27_ROLE_HEADBUTT_TREE EQU 7
DEF ROUTE27_ROLE_HOP_DOWN EQU 8
DEF ROUTE27_ROLE_HOP_DOWN_LEFT EQU 9
DEF ROUTE27_ROLE_CAVE EQU 10
DEF ROUTE27_ROLE_DOOR EQU 11
DEF ROUTE27_ROLE_WHIRLPOOL EQU 12
DEF ROUTE27_ROLE_WATERFALL EQU 13
DEF ROUTE27_ROLE_WARP_CARPET_DOWN EQU 14
DEF ROUTE27_ROLE_BOOKSHELF EQU 15
DEF ROUTE27_ROLE_TOWN_MAP EQU 16
DEF ROUTE27_ROLE_WINDOW EQU 17
DEF ROUTE27_ROLE_TV EQU 18
DEF ROUTE27_ROLE_RADIO EQU 19

JohtoRoute27FamilyRoleAt380B::
    push de
    push hl
    cp JOHTO_NEW_BARK_LOCAL_ID
    jr z, .newBark
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .route
    cp JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID
    jr z, .house
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr nz, .wall
    ld a, b
    cp 18
    jr nc, .wall
    ld de, 30
    ld hl, JohtoTohjoFallsRoles380B
    jr .index
.newBark
    ld a, b
    cp 18
    jr nc, .wall
    ld de, 20
    ld hl, JohtoRoute27NewBarkRoles380B
    jr .index
.route
    ld a, b
    cp 18
    jr nc, .wall
    ld de, 80
    ld hl, JohtoRoute27Roles380B
    jr .index
.house
    ld a, b
    cp 8
    jr nc, .wall
    ld de, 8
    ld hl, JohtoRoute27HouseRoles380B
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

; A=map, B=Y, C=X. Carry iff a real coordinate in this map.
JohtoRoute27FamilyBounds380B::
    cp JOHTO_NEW_BARK_LOCAL_ID
    jr z, .newBark
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .route
    cp JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID
    jr z, .house
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr nz, .bad
    ld a, b
    cp 18
    jr nc, .bad
    ld a, c
    cp 30
    ret
.newBark
    ld a, b
    cp 18
    jr nc, .bad
    ld a, c
    cp 20
    ret
.route
    ld a, b
    cp 18
    jr nc, .bad
    ld a, c
    cp 80
    ret
.house
    ld a, b
    cp 8
    jr nc, .bad
    ld a, c
    cp 8
    ret
.bad
    and a
    ret

; Seam-aware directional lookup. A=stable map, B=Y, C=X, D=PLAYER_DIR_*.
; E=role, preserves BC/D/HL. Only the two reciprocal original WATER lane
; groups (y6..9) are recognized. Route26 and every other edge stay solid.
; This does not authorize a transition; the future connection resolver must
; separately register the map and reciprocal source/target seam.
JohtoRoute27FamilyTargetRole380B::
    push bc
    push hl
    ld h, a
    call JohtoRoute27FamilyBounds380B
    jp nc, .wall
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .wall
    ld a, h
    cp JOHTO_NEW_BARK_LOCAL_ID
    jr nz, .right
    ld a, c
    cp 19
    jr nz, .right
    ld a, JOHTO_ROUTE_27_LOCAL_ID
    ld c, 0
    jr .seam
.right
    ld a, h
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr nz, .rightLocal
    ld a, c
    cp 79
    jr nz, .rightLocal
    ; Route26 original seam matches Route27 row by row. Only land/water/ladder.
    ld a, h
    call JohtoRoute27FamilyRoleAt380B
    cp ROUTE27_ROLE_FLOOR
    jr z, .done
    cp ROUTE27_ROLE_LADDER
    jr z, .done
    cp ROUTE27_ROLE_WATER
    jr z, .done
    jr .wall
.rightLocal
    inc c
    jr .read
.left
    ld a, h
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr nz, .leftNormal
    ld a, c
    and a
    jr nz, .leftNormal
    ld a, JOHTO_NEW_BARK_LOCAL_ID
    ld c, 19
    jr .seam
.leftNormal
    dec c
    jr .read
.up
    dec b
    jr .read
.down
    inc b
.read
    ld a, h
    call JohtoRoute27FamilyRoleAt380B
    jr .done
.seam
    ld h, a
    ld a, b
    cp 6
    jr c, .wall
    cp 10
    jr nc, .wall
    ld a, h
    call JohtoRoute27FamilyRoleAt380B
    cp ROUTE27_ROLE_WATER
    jr z, .done
.wall
    ld a, ROUTE27_ROLE_WALL
.done
    ld e, a
    pop hl
    pop bc
    ret

; Current-state wrapper. E=role, BC/D/HL preserved; rejects stale Kanto ID.
; Resolve a cleared Whirlpool only from the one exact live block. An unexpected
; replacement is a WALL, not a way to bypass immutable collision data.
JohtoRoute27FamilyRoleAhead380B::
    push bc
    push de
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .wall
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .wall
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    ld d, a
    ld a, [wCurLocalMapID]
    call JohtoRoute27FamilyTargetRole380B
    call JohtoRoute27FamilyNormalizeRole380B
    jr .done
.wall
    ld e, ROUTE27_ROLE_WALL
.done
    ld a, e
    pop de
    pop bc
    ld e, a
    ret

; Same map/region guard as ahead. E=role, preserves BC/D/HL.
JohtoRoute27FamilyCurrentRole380B::
    push bc
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .wall
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .wall
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wCurLocalMapID]
    call JohtoRoute27FamilyRoleAt380B
    ld e, a
    call JohtoRoute27FamilyNormalizeRole380B
    pop bc
    ret
.wall
    ld e, ROUTE27_ROLE_WALL
    pop bc
    ret

JohtoRoute27FamilyNormalizeRole380B::
    ld a, e
    cp ROUTE27_ROLE_WHIRLPOOL
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr nz, .wall
    ld a, [wOverworldMap + (14 / 2 + 3) * (40 + 6) + 66 / 2 + 3]
    cp $07
    ret z
    cp $36
    jr nz, .wall
    ld e, ROUTE27_ROLE_WATER
    ret
.wall
    ld e, ROUTE27_ROLE_WALL
    ret

; E=0 standable land / 1 blocked / 2 water. This is a map-local decision,
; not a public movement hook; the caller must still own finite-map edges,
; ledge jump lifecycle, Warp lifecycle, and the waterfall/current state machine.
; The four reciprocal cross-map water rows are explicitly recognized above.
JohtoRoute27FamilySurfDecision380B::
    call JohtoRoute27FamilyCurrentRole380B
    ld a, e
    cp ROUTE27_ROLE_WALL
    jr z, .blocked
    cp ROUTE27_ROLE_UP_WALL
    jr nz, .target
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .blocked
.target
    call JohtoRoute27FamilyRoleAhead380B
    ld a, e
    cp ROUTE27_ROLE_WATER
    jr z, .water
    cp ROUTE27_ROLE_WHIRLPOOL
    jr z, .water
    cp ROUTE27_ROLE_WATERFALL
    jr z, .waterfall
    cp ROUTE27_ROLE_FLOOR
    jr z, .floor
    cp ROUTE27_ROLE_TALL_GRASS
    jr z, .floor
    cp ROUTE27_ROLE_LADDER ; original Route27 bridge/ladder is ordinary land
    jr z, .floor
    cp ROUTE27_ROLE_WARP_CARPET_DOWN
    jr z, .floor
    cp ROUTE27_ROLE_HOP_DOWN
    jr z, .floor ; standable takeoff; separate ledge handler owns the jump
    cp ROUTE27_ROLE_HOP_DOWN_LEFT
    jr z, .floor
    cp ROUTE27_ROLE_UP_WALL
    jr nz, .blocked
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .blocked
.floor
    ld e, 0
    ret
.waterfall
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .waterfallSource
    cp PLAYER_DIR_DOWN
    jr nz, .blocked
.waterfallSource
    call JohtoRoute27FamilyCurrentRole380B
    ld a, e
    cp ROUTE27_ROLE_WATER
    jr z, .water
    cp ROUTE27_ROLE_WATERFALL
    jr nz, .blocked
.water
    ld e, 2
    ret
.blocked
    ld e, 1
    ret

; E=0 allow land step, E=1 block. Surf's natural downstream current is
; handled by the existing state machine when the public dispatch is wired.
JohtoRoute27FamilyLandDecision380B::
    call JohtoRoute27FamilySurfDecision380B
    ld a, e
    and a
    ret z
    cp 2
    jr nz, .door
    ld a, [wWalkBikeSurfState]
    cp 2
    jr z, .allow
    ld e, 1
    ret
.door
    call JohtoRoute27FamilyDoorBefore380B
    ld a, e
    and a
    jr nz, .allow
    ld e, 1
    ret
.allow
    ld e, 0
    ret

; E=1 iff current tile is exactly one of the three original exterior
; approach cells, facing UP; source is known land. E=0 otherwise.
JohtoRoute27FamilyDoorBefore380B::
    ld e, 0
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wXCoord]
    cp 33
    jr z, .house
    cp 26
    jr z, .falls
    cp 36
    ret nz
.falls
    ld a, [wYCoord]
    cp 6
    jr .check
.house
    ld a, [wYCoord]
    cp 8
.check
    ret nz
    ld e, 1
    ret

; E=2 means recognized STEP_ON, E=0 otherwise. Exact arrival positions
; shared with the outward step; no generic ladder/scenery warp.
JohtoRoute27FamilyDoorAfter380B::
    ld e, 0
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    call JohtoRoute27FamilyExteriorCell380B
    ret nc
    ld e, 2
    ret

; Carry iff one of the three exterior cells, no identity or facing check.
JohtoRoute27FamilyExteriorCell380B::
    ld a, [wXCoord]
    cp 33
    jr z, .house
    cp 26
    jr z, .falls
    cp 36
    jr nz, .no
.falls
    ld a, [wYCoord]
    cp 5
    jr .check
.house
    ld a, [wYCoord]
    cp 7
.check
    jr nz, .no
    scf
    ret
.no
    and a
    ret

; E=1 only if standing on a registered DOWN carpet and facing DOWN.
JohtoRoute27FamilyCarpetExit380B::
    ld e, 0
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID
    jr z, .house
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    ret nz
    ld a, [wYCoord]
    cp 15
    ret nz
    ld a, [wXCoord]
    cp 13
    jr z, .yes
    cp 25
    jr .check
.house
    ld a, [wYCoord]
    cp 7
    ret nz
    ld a, [wXCoord]
    cp 2
    jr z, .yes
    cp 3
.check
    ret nz
.yes
    ld e, 1
    ret

; E=D_DOWN for exterior arrival only; carpets remain stationary.
JohtoRoute27FamilyArrivalStep380B::
    ld e, 0
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    ret nz
    call JohtoRoute27FamilyExteriorCell380B
    ret nc
    ld e, D_DOWN
    ret

; Carry iff the exact ordinary water target is eligible for Surf initiation.
; Do not treat a live whirlpool or waterfall as ordinary starting water.
JohtoRoute27FamilyWaterAhead380B::
    push de
    call JohtoRoute27FamilyRoleAhead380B
    ld a, e
    pop de
    cp ROUTE27_ROLE_WATER
    jr nz, .no
    scf
    ret
.no
    and a
    ret

; Carry iff an already surfing Tohjo Falls player is at the bottom of a
; waterfall, facing UP. Existing Waterfall HM action will consume this probe.
JohtoTohjoFallsWaterfallTarget380B::
    push de
    ld a, [wCurLocalMapID]
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr nz, .no
    ld a, [wWalkBikeSurfState]
    cp 2
    jr nz, .no
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .no
    call JohtoRoute27FamilyCurrentRole380B
    ld a, e
    cp ROUTE27_ROLE_WATER
    jr nz, .no
    call JohtoRoute27FamilyRoleAhead380B
    ld a, e
    cp ROUTE27_ROLE_WATERFALL
    jr nz, .no
    pop de
    scf
    ret
.no
    pop de
    and a
    ret

JohtoRoute27NewBarkRoles380B::
    INCBIN "data/johto_route27_stage/NewBarkTown.crystal_roles.bin"
ASSERT @ - JohtoRoute27NewBarkRoles380B == 20 * 18
JohtoRoute27Roles380B::
    INCBIN "data/johto_route27_stage/Route27.crystal_roles.bin"
ASSERT @ - JohtoRoute27Roles380B == 80 * 18
JohtoRoute27HouseRoles380B::
    INCBIN "data/johto_route27_stage/Route27SandstormHouse.crystal_roles.bin"
ASSERT @ - JohtoRoute27HouseRoles380B == 8 * 8
JohtoTohjoFallsRoles380B::
    INCBIN "data/johto_route27_stage/TohjoFalls.crystal_roles.bin"
ASSERT @ - JohtoTohjoFallsRoles380B == 30 * 18

; Gold/Crystal directed HOP takeoffs; future HandleLedges registration uses
; the exact original role coordinates and two-cell verified landings.
JohtoRoute27GoldHops380B::
    db 70,4,PLAYER_DIR_DOWN
    db 71,4,PLAYER_DIR_DOWN
    db 72,4,PLAYER_DIR_DOWN
    db 73,4,PLAYER_DIR_DOWN
    db 74,4,PLAYER_DIR_DOWN
    db 75,4,PLAYER_DIR_DOWN
    db 31,8,PLAYER_DIR_DOWN
    db 31,8,PLAYER_DIR_LEFT
    db 32,8,PLAYER_DIR_DOWN
    db 33,8,PLAYER_DIR_DOWN
    db 34,8,PLAYER_DIR_DOWN
    db 35,8,PLAYER_DIR_DOWN
    db $ff
