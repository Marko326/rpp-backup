; State adapters used by 381E: far-call callers cannot supply A/B/HL.
; E is the result. Live public wrappers enforce the registered field policy.
; The stable ID reservation alone does not authorize a map transition.
JohtoRoute26ProfileFromState381D::
    ld e, $ff
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_26_LOCAL_ID
    jr z, .route
    cp JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID
    jr z, .heal
    cp JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID
    jr z, .siblings
    cp JOHTO_VICTORY_ROAD_GATE_LOCAL_ID
    ret nz
    ld e, 3
    ret
.route
    ld e, 0
    ret
.heal
    ld e, 1
    ret
.siblings
    ld e, 2
    ret

; E=0 land, 1 blocked, 2 water. Geometric policy, NOT permission to Surf.
JohtoRoute26StepFromState381D::
    call JohtoRoute26ProfileFromState381D
    ld a, e
    cp $ff
    jr nz, .valid
    ld e, 1
    ret
.valid
    push bc
    push de
    call JohtoRoute26LoadCoords381D
    ld a, e
    call JohtoRoute26CandidateStep381C
    ld a, e
    pop de
    pop bc
    ld e, a
    ret

; E=2 step on, 1 collision exit, 0 deny. Requires actual matched Warp later.
JohtoRoute26WarpFromState381D::
    call JohtoRoute26ProfileFromState381D
    ld a, e
    cp $ff
    jr nz, .valid
    ld e, 0
    ret
.valid
    push bc
    push de
    call JohtoRoute26LoadCoords381D
    ld a, e
    call JohtoRoute26CandidateWarpMode381C
    ld a, e
    pop de
    pop bc
    ld e, a
    ret
JohtoRoute26LoadCoords381D::
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    ld d, a
    ret
