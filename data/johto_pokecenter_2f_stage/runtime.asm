; REF-413B: original Gold second floor and three rooms. No link service/events.
JohtoCenterLinkGFX413:: INCBIN "data/johto_pokecenter_2f_stage/gate.gold.2bpp"
ASSERT @ - JohtoCenterLinkGFX413 == $600
JohtoCenterLinkMeta413:: INCBIN "data/johto_pokecenter_2f_stage/gate.gold.metatiles.bin"
ASSERT @ - JohtoCenterLinkMeta413 == $400
JohtoPokecenter2FRuntimeBlocks:: INCBIN "data/johto_pokecenter_2f_stage/Pokecenter2F.gold.blk"
ASSERT @ - JohtoPokecenter2FRuntimeBlocks == 32
JohtoPokecenter2FRoles413:: INCBIN "data/johto_pokecenter_2f_stage/Pokecenter2F.gold.roles.bin"
ASSERT @ - JohtoPokecenter2FRoles413 == 128
JohtoPokecenter2FRuntimeHeader::
    db JOHTO_INDIGO_PLATEAU
    db 4, 8
    dw JohtoPokecenter2FRuntimeBlocks
    dw JohtoCenterText413
    dw JohtoCenterScript413
    db 0
    dw JohtoPokecenter2FRuntimeObjects
ASSERT @ - JohtoPokecenter2FRuntimeHeader == 12
JohtoPokecenter2FRuntimeObjects::
    db $00
    db 4
    db 7, 0, 2, JOHTO_REGISTERED_WARP_SELECTOR ; dynamic source center
    db 0, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR ; TEST door
    db 0, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR ; TEST door
    db 2, 13, 0, JOHTO_REGISTERED_WARP_SELECTOR ; TEST door
    db 0, 0 ; no signs or NPCs yet
JohtoTradeCenterRuntimeBlocks:: INCBIN "data/johto_pokecenter_2f_stage/TradeCenter.gold.blk"
ASSERT @ - JohtoTradeCenterRuntimeBlocks == 20
JohtoTradeCenterRoles413:: INCBIN "data/johto_pokecenter_2f_stage/TradeCenter.gold.roles.bin"
ASSERT @ - JohtoTradeCenterRoles413 == 80
JohtoTradeCenterRuntimeHeader::
    db JOHTO_CENTER_LINK_ROOM
    db 4, 5
    dw JohtoTradeCenterRuntimeBlocks
    dw JohtoCenterText413
    dw JohtoCenterScript413
    db 0
    dw JohtoTradeCenterRuntimeObjects
ASSERT @ - JohtoTradeCenterRuntimeHeader == 12
JohtoTradeCenterRuntimeObjects::
    db $00
    db 2
    db 7, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0 ; no signs or NPCs yet
JohtoColosseumRuntimeBlocks:: INCBIN "data/johto_pokecenter_2f_stage/Colosseum.gold.blk"
ASSERT @ - JohtoColosseumRuntimeBlocks == 20
JohtoColosseumRoles413:: INCBIN "data/johto_pokecenter_2f_stage/Colosseum.gold.roles.bin"
ASSERT @ - JohtoColosseumRoles413 == 80
JohtoColosseumRuntimeHeader::
    db JOHTO_CENTER_LINK_ROOM
    db 4, 5
    dw JohtoColosseumRuntimeBlocks
    dw JohtoCenterText413
    dw JohtoCenterScript413
    db 0
    dw JohtoColosseumRuntimeObjects
ASSERT @ - JohtoColosseumRuntimeHeader == 12
JohtoColosseumRuntimeObjects::
    db $00
    db 2
    db 7, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 5, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0 ; no signs or NPCs yet
JohtoTimeCapsuleRuntimeBlocks:: INCBIN "data/johto_pokecenter_2f_stage/TimeCapsule.gold.blk"
ASSERT @ - JohtoTimeCapsuleRuntimeBlocks == 20
JohtoTimeCapsuleRoles413:: INCBIN "data/johto_pokecenter_2f_stage/TimeCapsule.gold.roles.bin"
ASSERT @ - JohtoTimeCapsuleRoles413 == 80
JohtoTimeCapsuleRuntimeHeader::
    db JOHTO_CENTER_LINK_ROOM
    db 4, 5
    dw JohtoTimeCapsuleRuntimeBlocks
    dw JohtoCenterText413
    dw JohtoCenterScript413
    db 0
    dw JohtoTimeCapsuleRuntimeObjects
ASSERT @ - JohtoTimeCapsuleRuntimeHeader == 12
JohtoTimeCapsuleRuntimeObjects::
    db $00
    db 2
    db 7, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0 ; no signs or NPCs yet
JohtoCenterText413:
JohtoCenterScript413:
    call EnableAutoTextBoxDrawing
    ret

; Parent -> exact original outdoor return anchor. Each is unique, save-backed
; wLastMap/Region/LocalMapID are already preserved by all indoor warps.
; Do not use last heal or the transient wWarpedFromWhichMap ($FC for all Johto).
JohtoCenterParentTable413::
    db JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
    db JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
    db JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID, JOHTO_MAHOGANY_TOWN_LOCAL_ID
    db JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
    db JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID, JOHTO_ROUTE_32_LOCAL_ID
    db JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID, JOHTO_CHERRYGROVE_LOCAL_ID
    db JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
    db JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID, JOHTO_AZALEA_TOWN_LOCAL_ID
    db JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
    db JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
    db JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    db JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID, JOHTO_ROUTE_23_LOCAL_ID
JohtoCenterParentTableEnd413::
ASSERT JohtoCenterParentTableEnd413 - JohtoCenterParentTable413 == 24

; A=parent, E=anchor/$ff. D may be clobbered; only E is far-call result.
JohtoCenterFindAnchor413:
    ld hl, JohtoCenterParentTable413
    ld b, 12
.loop
    cp [hl]
    inc hl
    jr z, .found
    inc hl
    dec b
    jr nz, .loop
    ld e, $ff
    ret
.found
    ld e, [hl]
    ret

; Actual resolver source in D. Ignore the three room->hall exits.
JohtoCenterRemember413::
    ld a, d
    call JohtoCenterFindAnchor413
    ld a, e
    cp $ff
    ret z
    ld [wLastLocalMapID], a
    ld a, MAP_REGION_JOHTO
    ld [wLastRegion], a
    ld a, JOHTO_RUNTIME_MAP_HANDLE
    ld [wLastMap], a
    ret

; Resolve saved exterior anchor back to its unique center. E=$ff on bad data.
JohtoCenterOrigin413:
    ld e, $ff
    ld a, [wLastMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wLastRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wLastLocalMapID]
    ld hl, JohtoCenterParentTable413 + 1
    ld b, 12
.loop
    cp [hl]
    jr z, .found
    inc hl
    inc hl
    dec b
    jr nz, .loop
    ret
.found
    dec hl
    ld e, [hl]
    ret

; Source 240 ordinal 0 only: common return without a fake registered row.
JohtoCenterReturn413::
    call JohtoCenterOrigin413
    ld a, e
    cp $ff
    jp z, SoftReset ; invalid/corrupt saved anchor, never select another city
    ld [wCurLocalMapID], a
    ld a, MAP_REGION_JOHTO
    ld [wCurRegion], a
    ld a, 2 ; all parent stair records are ordinal #3
    ld [wDestinationWarpID], a
    ld e, JOHTO_RUNTIME_MAP_HANDLE
    ret

; For map sign, Town Map and landmark only. Preserve E for all other IDs.
JohtoCenterLocation413::
    ld a, e
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    ret c
    cp JOHTO_TIME_CAPSULE_LOCAL_ID + 1
    ret nc
    call JohtoCenterOrigin413
    ld a, e
    cp $ff
    ret nz
    ld e, JOHTO_POKECENTER_2F_LOCAL_ID ; invalid stays in family, no fake city
    ret

; E=parent stair Y or $ff. Exact allowlist, no Kanto alias.
JohtoCenterStairY413:
    ld a, [wCurLocalMapID]
    call JohtoCenterFindAnchor413
    ld a, e
    cp $ff
    ret z
    ld e, 7
    ld a, [wCurLocalMapID]
    cp JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID
    ret nz
    ld e, 13
    ret

; REF-413C: exact 1F ladder entry AND exit edges. The old Silver/Indigo
; closed-stair masks otherwise trap stationary arrivals. Both adjacent
; cells are original FLOOR; only these four directed edges bypass masks.
JohtoCenterStairApproach413::
    call JohtoCenterStairY413
    ld a, e
    cp $ff
    jr z, .no
    ld d, e
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_UP
    jr z, .leave
    cp PLAYER_DIR_RIGHT
    ret nz
.leave
    ld a, [wXCoord]
    and a
    ret nz
    ld a, [wYCoord]
    cp d
    jr z, .yes
    ret
.left
    ld a, [wXCoord]
    cp 1
    ret nz
    ld a, [wYCoord]
    cp d
    jr z, .yes
    ret
.down
    ld a, [wXCoord]
    and a
    ret nz
    ld a, [wYCoord]
    inc a
    cp d
    ret nz
.yes
    ld e, 1
    ret
.no
    ld e, 0
    ret

; Called only on matched warp coordinate. E=2 for exact parent ladder.
JohtoCenterParentMode413::
    call JohtoCenterStairY413
    ld a, e
    cp $ff
    jr z, .no
    ld d, e
    ld e, 0
    ld a, [wXCoord]
    and a
    ret nz
    ld a, [wYCoord]
    cp d
    ret nz
    ld e, 2
    ret
.no
    ld e, 0
    ret

; REF-413C: Gold COLL_LADDER stays on the arrival cell, just like cave
; ladders. Only the three service DOORs step DOWN on return to the hall.
; Keep the exact same immediate ladder Warp and dynamic parent resolver.
JohtoCenterArrival413::
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    ret nz
    call JohtoCenterHallDoor413
    ld a, e
    and a
    ret z
    ld e, D_DOWN
    ret

; E=1 if current hall coordinate is exactly one of three original doors.
JohtoCenterHallDoor413:
    ld e, 0
    ld a, [wYCoord]
    and a
    jr nz, .capsule
    ld a, [wXCoord]
    cp 5
    jr z, .yes
    cp 9
    ret nz
    jr .yes
.capsule
    cp 2
    ret nz
    ld a, [wXCoord]
    cp 13
    ret nz
.yes
    ld e, 1
    ret

; Existing high-ID dispatch remains in place; tail into old native routines.
JohtoCenterOrAlphLand413::
    ld a, [wCurLocalMapID]
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    jp nc, JohtoCenterLand413
    callab JohtoAlphHiddenLand412B
    ret
JohtoCenterOrAlphMode413::
    ld a, [wCurLocalMapID]
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    jp nc, JohtoCenterMode413
    callab JohtoAlphHiddenMode412C
    ret
JohtoCenterOrAlphCarpet413::
    ld a, [wCurLocalMapID]
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    jp nc, JohtoCenterCarpet413
    callab JohtoAlphHiddenCarpet412C
    ret

; Map dimensions and grids. Roles: 0 wall, 1 floor, 2 counter, 3 PC,
; 4 door, 5 ladder, 6 down carpet. Source bounds are exact.
JohtoCenterGrid413:
    ld a, [wCurLocalMapID]
    ld hl, JohtoPokecenter2FRoles413
    ld d, 16
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    ret z
    ld d, 10
    ld hl, JohtoTradeCenterRoles413
    cp JOHTO_TRADE_CENTER_LOCAL_ID
    ret z
    ld hl, JohtoColosseumRoles413
    cp JOHTO_COLOSSEUM_LOCAL_ID
    ret z
    ld hl, JohtoTimeCapsuleRoles413
    ret

; E=0 allowed; 1 blocked. Check next coordinate, not representative tile.
JohtoCenterLand413:
    call JohtoCenterGrid413
    ld a, [wXCoord]
    cp d
    jr nc, .blocked
    ld c, a
    ld a, [wYCoord]
    cp 8
    jr nc, .blocked
    ld b, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .notUp
    dec b
    jr .target
.notUp
    cp PLAYER_DIR_DOWN
    jr nz, .notDown
    inc b
    jr .target
.notDown
    cp PLAYER_DIR_LEFT
    jr nz, .notLeft
    dec c
    jr .target
.notLeft
    cp PLAYER_DIR_RIGHT
    jr nz, .blocked
    inc c
.target
    ld a, b
    cp 8
    jr nc, .blocked
    ld a, c
    cp d
    jr nc, .blocked
    ld e, d
    ld d, 0
    ld a, b
    and a
    jr z, .column
.row
    add hl, de
    dec a
    jr nz, .row
.column
    ld b, 0
    add hl, bc
    ld a, [hl]
    cp 1
    jr z, .allowed
    cp 5
    jr z, .allowed
    cp 6
    jr z, .allowed
IF DEF(BATTLE_TEST_BUILD)
    cp 4
    jr nz, .blocked
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .allowed
ENDC
.blocked
    ld e, 1
    ret
.allowed
    ld e, 0
    ret

; E=2 ladder/TEST UP door, E=1 collision-only carpets or disabled door.
JohtoCenterMode413:
    ld e, 1
    ld a, [wCurLocalMapID]
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    ret nz
    ld a, [wXCoord]
    and a
    jr nz, .door
    ld a, [wYCoord]
    cp 7
    ret nz
    ld e, 2
    ret
.door
IF DEF(BATTLE_TEST_BUILD)
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    call JohtoCenterHallDoor413
    ld a, e
    and a
    ld e, 1
    ret z
    ld e, 2
ENDC
    ret

; Exact double DOWN carpet in each link room. Hall has no collision exits.
JohtoCenterCarpet413:
    ld e, 0
    ld a, [wCurLocalMapID]
    cp JOHTO_TRADE_CENTER_LOCAL_ID
    ret c
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 7
    ret nz
    ld a, [wXCoord]
    cp 4
    jr z, .yes
    cp 5
    ret nz
.yes
    ld e, 1
    ret
