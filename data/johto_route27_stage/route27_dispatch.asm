; REF-380C: shared-engine adapters. Bank $54, same bank as spatial policy.
; REF-380D registers all three stable IDs and the reciprocal water connection.
; These adapters still require the active registry to authorize transitions.

; Called after a real matched Warp object. Exterior STEP_ON only when
; approached UP; all other matched cells stay armed for collision exit.
JohtoRoute27FamilyWarpMode380C::
    call JohtoRoute27FamilyDoorAfter380B
    ld a, e
    and a
    ret nz
    ld e, 1
    ret

; Finite map bounds before the generic land/ledge handler. E=1 blocked.
; In-map walls are handled later, so a wall ahead cannot suppress a ledge.
; Route27 west can cross only on the four audited water rows while surfing.
; The source/target header and active-slot registration must independently
; authorize the seam; no other out-of-bounds cell is allowed.
JohtoRoute27FamilyEdge380C::
    ld e, 1
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wCurLocalMapID]
    ld h, a
    call JohtoRoute27FamilyBounds380B
    jr nc, .done
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .done
    ld a, h
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr nz, .rightNormal
    ld a, c
    cp 79
    jr nz, .rightNormal
    ld a, h
    call JohtoRoute27FamilyRoleAt380B
    cp ROUTE27_ROLE_FLOOR
    jr z, .allow
    cp ROUTE27_ROLE_LADDER
    jr z, .allow
    cp ROUTE27_ROLE_WATER
    jr nz, .done
    ld a, [wWalkBikeSurfState]
    cp 2
    jr z, .allow
    jr .done
.rightNormal
    inc c
    jr .check
.up
    dec b
    jr .check
.down
    inc b
    jr .check
.left
    ld a, h
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr nz, .leftNormal
    ld a, c
    and a
    jr nz, .leftNormal
    ld a, b
    cp 6
    jr c, .done
    cp 10
    jr nc, .done
    ld a, [wWalkBikeSurfState]
    cp 2
    jr nz, .done
    jr .allow
.leftNormal
    dec c
.check
    ld a, h
    call JohtoRoute27FamilyBounds380B
    jr nc, .done
.allow
    ld e, 0
.done
    pop hl
    pop bc
    ret

; Return Z iff current exact Tohjo role is WATERFALL. Preserve DE.
; Shared Waterfall injector/step handler owns the forced movement state.
JohtoTohjoFallsWaterfallCurrent380C::
    ld a, [wCurLocalMapID]
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr nz, .no
    push de
    call JohtoRoute27FamilyCurrentRole380B
    ld a, e
    cp ROUTE27_ROLE_WATERFALL
    pop de
    ret
.no
    ld a, 1
    and a
    ret

; REF-380E: mounting checks standable terrain, not the movement-direction
; restrictions of UP_WALL or a ledge. House remains forbidden at dispatch.
JohtoRoute27FamilyBike380C::
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .check
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr nz, .no
.check
    call JohtoRoute27FamilyCurrentRole380B
    ld a, e
    cp ROUTE27_ROLE_FLOOR
    jr z, .yes
    cp ROUTE27_ROLE_UP_WALL
    jr z, .yes
    cp ROUTE27_ROLE_TALL_GRASS
    jr z, .yes
    cp ROUTE27_ROLE_LADDER
    jr z, .yes
    cp ROUTE27_ROLE_HOP_DOWN
    jr z, .yes
    cp ROUTE27_ROLE_HOP_DOWN_LEFT
    jr z, .yes
    cp ROUTE27_ROLE_CAVE
    jr z, .yes
    cp ROUTE27_ROLE_DOOR
    jr z, .yes
    cp ROUTE27_ROLE_WARP_CARPET_DOWN
    jr z, .yes
.no
    and a
    ret
.yes
    scf
    ret

; Carry iff an already active Surf mount is valid for a static cave tileset.
; Both sprite loaders preserve BC/HL around the banked call. Never turn an
; ordinary indoor walking state into Surf. Dark Cave's prior behavior stays.
JohtoStaticCaveSurfMount380E::
    ld a, [wCurMapTileset]
    cp JOHTO_DARK_CAVE
    jr z, .state
    cp JOHTO_SILVER_CAVE_NITE
    jr z, .state
    cp JOHTO_TOHJO_FALLS
    jr nz, .no
.state
    ld a, [wWalkBikeSurfState]
    cp 2
    jr nz, .no
    scf
    ret
.no
    and a
    ret

; Carry means this map owns the shore decision; E=0 only for legal land.
; Keep old item behavior for every other map and preserve sprite/tile-pair
; collision checks performed by the caller before this adapter.
JohtoRoute27ManualShore380E::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .legacy
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .legacy
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_28_LOCAL_ID
    jr c, .notSilver385B
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1
    jr c, .silver385B
.notSilver385B
    cp JOHTO_ROUTE_26_LOCAL_ID
    jr z, .route26
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr z, .check
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr nz, .legacy
.check
    call JohtoRoute27FamilySurfDecision380B
    scf
    ret
.silver385B
    callab JohtoSilver385BStep
    scf
    ret
.route26
    callab JohtoRoute26StepFromState381D
    scf
    ret
.legacy
    and a
    ret
