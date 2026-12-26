; DEV-314: shared, data-driven vertical gate threshold runtime.
; Each compatible vertical gate adds map-local rows to these tables; it does
; not add another copy of the before/after/arrival/bounds branch code.
; ID65/66 are shared gatehouses; ID67 carries the outdoor Route43 portal pairs.
; DEV-319 registered ID66; DEV-320 restores its Gold two-lane north carpet movement.
; The south ID65 return carpet remains on the normal collision path.

; Before-step rows: map ID, direction, standing X, standing Y.
; Route43 has two different outdoor carpet pairs with different contracts:
; - north ID66 pair (17/18,31): allow entry from y30 and lateral lane changes;
; - south ID65 pair (9/10,51): NEVER bypass DOWN, because y52 must collide
;   so CheckWarpsCollision can dispatch the registered return Warp.
JohtoVerticalGateBeforeStepProfiles314::
    db JOHTO_MAHOGANY_TOWN_LOCAL_ID, PLAYER_DIR_UP, 9, 2
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 6
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 6
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 1
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 1
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 6
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 6
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 1
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 1
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_UP, 17, 36 ; Gold #3 DOOR only
    ; Gold Route45 cave door at (2,5), from (2,6) facing UP.
    db JOHTO_ROUTE_45_LOCAL_ID, PLAYER_DIR_UP, 2, 6
    db JOHTO_ROUTE_44_LOCAL_ID, PLAYER_DIR_UP, 56, 8 ; IcePath1F Gold #1
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, PLAYER_DIR_UP, 36, 10 ; IcePath1F Gold #2
    ; Gold Route46 cave door at (14,5): enter from (14,6) while facing UP.
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_UP, 14, 6
    ; DEV-328: Route46 Gold two downward carpet lanes at (7/8,33).
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_DOWN, 7, 32
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_DOWN, 8, 32
    ; DEV-329: the two Gold carpets are one two-cell threshold; allow lateral
    ; movement between them without turning the lane change into a Warp.
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_RIGHT, 7, 33
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_LEFT, 8, 33
    ; Gold Route29 north DOOR: step ON only from below while facing UP.
    db JOHTO_ROUTE_29_LOCAL_ID, PLAYER_DIR_UP, 27, 2
    ; Route29/46 Gate shares the exact NorthSouthGate thresholds.
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 6
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 6
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 1
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 1
    ; Gold ID66 north WARP_CARPET_DOWN pair: re-enter from north and switch
    ; between the two registered carpet lanes, but never step beyond rails.
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_DOWN, 17, 30
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_DOWN, 18, 30
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_RIGHT, 17, 31
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_LEFT, 18, 31
    db JOHTO_ROUTE_40_LOCAL_ID, PLAYER_DIR_UP, 9, 6
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 6
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 6
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 1
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 1
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_DOWN, 8, 20
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_DOWN, 9, 20
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_UP, 8, 10
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_UP, 9, 10
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_DOWN, 7, 8
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_DOWN, 8, 8
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_RIGHT, 4, 7
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_LEFT, 5, 7
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_RIGHT, 8, 21
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_LEFT, 9, 21
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_RIGHT, 7, 9
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_LEFT, 8, 9
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_UP, 7, 1
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_DOWN, 1, 2
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_DOWN, 2, 2
    ; REF-411D: enter either bottom door from either horizontal neighbor.
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_RIGHT, 0, 3
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_RIGHT, 1, 3
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_LEFT, 2, 3
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_LEFT, 3, 3
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 11, 2
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 5, 1
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 7, 1
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 9, 1
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 13, 1
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 15, 1
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_DOWN, 3, 6
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_DOWN, 4, 6
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_RIGHT, 3, 7
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_LEFT, 4, 7
    db $ff
JohtoVerticalGateBeforeStepProfilesEnd314::
ASSERT JohtoVerticalGateBeforeStepProfilesEnd314 - JohtoVerticalGateBeforeStepProfiles314 == 245

; After-step rows: map ID, direction, destination X, destination Y, result.
; E=2 = exact solid DOOR; E=1 = DOWN collision-only carpet exit;
; E=3 = safe lateral lane change onto a paired carpet (not an outward Warp).
JohtoVerticalGateAfterStepProfiles314::
    db JOHTO_MAHOGANY_TOWN_LOCAL_ID, PLAYER_DIR_UP, 9, 1, 2
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 7, 1
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 7, 1
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 0, 2
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 0, 2
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_DOWN, 9, 51, 1
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_DOWN, 10, 51, 1
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 7, 1
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 7, 1
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 0, 2
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 0, 2
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_UP, 17, 35, 2 ; solid DOOR
    db JOHTO_ROUTE_45_LOCAL_ID, PLAYER_DIR_UP, 2, 5, 2 ; Gold solid cave door
    db JOHTO_ROUTE_44_LOCAL_ID, PLAYER_DIR_UP, 56, 7, 2 ; IcePath1F Gold CAVE
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, PLAYER_DIR_UP, 36, 9, 2 ; IcePath1F Gold CAVE
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_UP, 14, 5, 2 ; Gold solid cave door
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_DOWN, 7, 33, 1
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_DOWN, 8, 33, 1
    ; E=3 is a lateral lane change, never an outward collision Warp.
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_RIGHT, 8, 33, 3
    db JOHTO_ROUTE_46_LOCAL_ID, PLAYER_DIR_LEFT, 7, 33, 3
    ; Gold Route29 DOOR target is a real STEP_ON door, not a carpet.
    db JOHTO_ROUTE_29_LOCAL_ID, PLAYER_DIR_UP, 27, 1, 2
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 7, 1
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 7, 1
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 0, 2
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 0, 2
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_DOWN, 17, 31, 1 ; ID66 DOWN collision exit
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_DOWN, 18, 31, 1 ; ID66 DOWN collision exit
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_RIGHT, 18, 31, 3 ; ID66 lateral lane change only
    db JOHTO_ROUTE_43_LOCAL_ID, PLAYER_DIR_LEFT, 17, 31, 3 ; ID66 lateral lane change only
    db JOHTO_ROUTE_40_LOCAL_ID, PLAYER_DIR_UP, 9, 5, 2
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 4, 7, 1
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_DOWN, 5, 7, 1
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_UP, 4, 0, 2
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_UP, 5, 0, 2
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_DOWN, 8, 21, 1
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_DOWN, 9, 21, 1
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_UP, 8, 9, 2
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_UP, 9, 9, 2
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_DOWN, 7, 9, 1
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_DOWN, 8, 9, 1
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_RIGHT, 5, 7, 3
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, PLAYER_DIR_LEFT, 4, 7, 3
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_RIGHT, 9, 21, 3
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, PLAYER_DIR_LEFT, 8, 21, 3
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_RIGHT, 8, 9, 3
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_LEFT, 7, 9, 3
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, PLAYER_DIR_UP, 7, 0, 2
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_DOWN, 1, 3, 2
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_DOWN, 2, 3, 2
    ; REF-411D: horizontal door entry stands only; never transfers maps.
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_RIGHT, 1, 3, 3
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_RIGHT, 2, 3, 3
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_LEFT, 1, 3, 3
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, PLAYER_DIR_LEFT, 2, 3, 3
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 11, 1, 2
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 5, 0, 2
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 7, 0, 2
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 9, 0, 2
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 13, 0, 2
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, PLAYER_DIR_UP, 15, 0, 2
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_DOWN, 3, 7, 1
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_DOWN, 4, 7, 1
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_RIGHT, 4, 7, 3
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, PLAYER_DIR_LEFT, 3, 7, 3
    db $ff
JohtoVerticalGateAfterStepProfilesEnd314::
ASSERT JohtoVerticalGateAfterStepProfilesEnd314 - JohtoVerticalGateAfterStepProfiles314 == 316

; Arrival rows: map ID, landing X, landing Y, automatic step direction.
; Town plus ID65/ID66 upper DOOR landings step south. All carpets stay put.
JohtoVerticalGateArrivalProfiles314::
    db JOHTO_MAHOGANY_TOWN_LOCAL_ID, 11, 7, D_DOWN
    db JOHTO_MAHOGANY_TOWN_LOCAL_ID, 9, 1, D_DOWN
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, 4, 0, D_DOWN
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, 5, 0, D_DOWN
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, 4, 0, D_DOWN
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, 5, 0, D_DOWN
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, 4, 0, D_DOWN
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, 5, 0, D_DOWN
    db JOHTO_ROUTE_45_LOCAL_ID, 2, 5, D_DOWN ; emerge from cave then step south
    db JOHTO_ROUTE_44_LOCAL_ID, 56, 7, D_DOWN ; emerge from 1F west entrance
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, 36, 9, D_DOWN ; emerge from 1F east entrance
    db JOHTO_ROUTE_46_LOCAL_ID, 14, 5, D_DOWN ; emerge from cave then step south
    db JOHTO_ROUTE_29_LOCAL_ID, 27, 1, D_DOWN
    db JOHTO_ROUTE_43_LOCAL_ID, 17, 35, D_DOWN ; arrival from ID66 south carpet onto DOOR
    db JOHTO_ROUTE_40_LOCAL_ID, 9, 5, D_DOWN
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, 4, 0, D_DOWN
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, 5, 0, D_DOWN
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, 8, 9, D_DOWN
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, 9, 9, D_DOWN
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, 7, 0, D_DOWN
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, 1, 3, D_UP
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, 2, 3, D_UP
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 11, 1, D_DOWN
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 5, 0, D_DOWN
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 7, 0, D_DOWN
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 9, 0, D_DOWN
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 13, 0, D_DOWN
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 15, 0, D_DOWN
    db $ff
JohtoVerticalGateArrivalProfilesEnd314::
ASSERT JohtoVerticalGateArrivalProfilesEnd314 - JohtoVerticalGateArrivalProfiles314 == 113

; Closed-edge rows: map ID, width in 16x16 cells, height in 16x16 cells.
; ID65 and ID66 are 10x8 cells; unregistered physical edges stay closed.
JohtoVerticalGateBoundsProfiles314::
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, 10, 8
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, 10, 8
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, 10, 8
    ; DEV-336: the 5x4 center is physically 10x8 player cells, like the gates.
    ; No step may cross y7 into the missing black/white map border.
    db JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID, 10, 8
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, 10, 8
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, 20, 28
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, 16, 10
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, 4, 4
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 22, 4
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, 8, 8
    db $ff
JohtoVerticalGateBoundsProfilesEnd314::
ASSERT JohtoVerticalGateBoundsProfilesEnd314 - JohtoVerticalGateBoundsProfiles314 == 58

; In: current map, player direction and standing coordinate before the step.
; Out: E=1 only for a configured vertical-gate threshold; otherwise E=0.
JohtoVerticalGateBeforeStep314::
    ld e, 0
    ld hl, JohtoVerticalGateBeforeStepProfiles314
.loop
    ld a, [hli]
    cp $ff
    ret z
    ld b, a
    ld a, [hli]
    ld c, a
    ld a, [hli]
    ld d, a
    ld a, [hli]
    ld e, a
    ld a, [wCurLocalMapID]
    cp b
    jr nz, .next
    ld a, [wPlayerDirection]
    cp c
    jr nz, .next
    ld a, [wXCoord]
    cp d
    jr nz, .next
    ld a, [wYCoord]
    cp e
    jr nz, .next
    ld e, 1
    ret
.next
    ld e, 0
    jr .loop

; After a successful step, return the configured STEP_ON/COLLISION result.
JohtoVerticalGateAfterStep314::
    ld e, 0
    ld hl, JohtoVerticalGateAfterStepProfiles314
.loop
    ld a, [hli]
    cp $ff
    ret z
    ld b, a
    ld a, [wCurLocalMapID]
    cp b
    jr nz, .skipMap
    ld a, [hli]
    ld c, a
    ld a, [hli]
    ld d, a
    ld a, [hli]
    ld e, a
    ld a, [hli]
    ld b, a
    ld a, [wPlayerDirection]
    cp c
    jr nz, .next
    ld a, [wXCoord]
    cp d
    jr nz, .next
    ld a, [wYCoord]
    cp e
    jr nz, .next
    ld e, b
    ret
.skipMap
    ld de, 4
    add hl, de
.next
    ld e, 0
    jr .loop

 ; Only E=1 may authorize an outward collision Warp. E=3 is reserved for
; successful sideways movement between ID66's two carpet cells and must
; never let a collision against either outer rail trigger a Warp.
JohtoVerticalGateCollisionExit314::
    call JohtoVerticalGateAfterStep314
    ld a, e
    cp 1
    ret z
    ld e, 0
    ret

; Gold door landing may step once; a carpet landing never auto-steps.
JohtoVerticalGateArrivalStep314::
    ld e, 0
    ld hl, JohtoVerticalGateArrivalProfiles314
.loop
    ld a, [hli]
    cp $ff
    ret z
    ld b, a
    ld a, [wCurLocalMapID]
    cp b
    jr nz, .skipMap
    ld a, [hli]
    ld c, a
    ld a, [hli]
    ld d, a
    ld a, [hli]
    ld b, a
    ld a, [wXCoord]
    cp c
    jr nz, .next
    ld a, [wYCoord]
    cp d
    jr nz, .next
    ld e, b
    ret
.skipMap
    ld de, 3
    add hl, de
.next
    ld e, 0
    jr .loop

; Fail closed at the physical edge of each configured finite gatehouse map.
JohtoVerticalGateClosedEdge314::
    ld e, 0
    ld hl, JohtoVerticalGateBoundsProfiles314
.loop
    ld a, [hli]
    cp $ff
    ret z
    ld b, a
    ld a, [wCurLocalMapID]
    cp b
    jr nz, .skipMap
    ld a, [hli]
    ld b, a ; width
    ld a, [hli]
    ld c, a ; height
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    ret nz
    ld a, [wXCoord]
    dec b
    cp b
    ret nz
    jr .blocked
.up
    ld a, [wYCoord]
    and a
    ret nz
    jr .blocked
.down
    ld a, [wYCoord]
    dec c
    cp c
    ret nz
    jr .blocked
.left
    ld a, [wXCoord]
    and a
    ret nz
.blocked
    ld e, 1
    ret
.skipMap
    inc hl
    inc hl
    jr .loop

ASSERT BANK(JohtoVerticalGateBeforeStep314) == BANK(JohtoVerticalGateBeforeStepProfiles314)
ASSERT BANK(JohtoVerticalGateAfterStep314) == BANK(JohtoVerticalGateAfterStepProfiles314)
ASSERT BANK(JohtoVerticalGateArrivalStep314) == BANK(JohtoVerticalGateArrivalProfiles314)
ASSERT BANK(JohtoVerticalGateClosedEdge314) == BANK(JohtoVerticalGateBoundsProfiles314)
