; REF-381E: live map-local adapters. All public calls read state, never A/B/HL
; across callab. E is the data result; WaterAhead/Bike return carry.
; Candidate geometry is shared by ordinary walking, Surf and manual shore.
JohtoRoute26Land381E::
    call JohtoRoute26StepFromState381D
    ld a, e
    cp 2
    ret nz
    ld e, 1
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    ld e, 0
    ret

JohtoRoute26WaterAhead381E::
    push de
    call JohtoRoute26StepFromState381D
    ld a, e
    pop de
    cp 2
    jr z, .yes
    and a
    ret
.yes
    scf
    ret

; Do not suppress ledges by prechecking in-map walls. Boundary guards run
; BEFORE the existing sprite and ledge collision logic. Only West may cross.
JohtoRoute26Edge381E::
    call JohtoRoute26ProfileFromState381D
    ld a, e
    cp $ff
    jr z, .invalid
    push bc
    push de
    push hl
    ld h, a
    call JohtoRoute26LoadCoords381D
    call .bounds
    jr nc, .blocked
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_RIGHT
    jr z, .right
    cp PLAYER_DIR_LEFT
    jr nz, .blocked
    ld a, h
    and a
    jr nz, .leftLocal
    ld a, c
    and a
    jr nz, .leftLocal
    call JohtoRoute26WestSeam381C
    ld a, e
    and a
    jr z, .allow
    cp 2
    jr nz, .blocked
    ld a, [wWalkBikeSurfState]
    cp 2
    jr z, .allow
    jr .blocked
.leftLocal
    dec c
    jr .check
.right
    inc c
    jr .check
.up
    dec b
    jr .check
.down
    inc b
.check
    call .bounds
    jr nc, .blocked
.allow
    ld a, 0
    jr .done
.blocked
    ld a, 1
.done
    pop hl
    pop de
    pop bc
    ld e, a
    ret
.invalid
    ld e, 1
    ret
.bounds
    ld a, h
    and a
    jr z, .routeBounds
    cp 3
    jr z, .gateBounds
    ld a, b
    cp 8
    jr nc, .outside
    ld a, c
    cp 8
    ret
.routeBounds
    ld a, b
    cp 108
    jr nc, .outside
    ld a, c
    cp 20
    ret
.gateBounds
    ld a, b
    cp 18
    jr nc, .outside
    ld a, c
    cp 20
    ret
.outside
    and a
    ret

; Exterior door approach: only three real source-verified Warp cells.
; Verify the normal geometry as well, so this bypass does not widen land.
JohtoRoute26Approach381E::
    call JohtoRoute26ProfileFromState381D
    ld a, e
    and a
    jr z, .check383C
    cp 3
    jr nz, .no
.check383C
    call JohtoRoute26StepFromState381D
    ld a, e
    and a
    jr nz, .no
    call JohtoRoute26ProfileFromState381D
    push bc
    push de
    call JohtoRoute26LoadCoords381D
    dec b
    ld a, e
    call JohtoRoute26CandidateWarpMode381C
    ld a, e
    pop de
    pop bc
    cp 2
    jr nz, .no
    ld e, 1
    ret
.no
    ld e, 0
    ret

; Called only after an exact matched Warp. 1 means arm collision-only and
; SKIP legacy tile matching; this is essential even for a denied Warp.
; The separate collision guard below will deny the four closed external exits.
JohtoRoute26WarpDispatch381E::
    call JohtoRoute26WarpFromState381D
    ld a, e
    cp 2
    ret z
    ld e, 1
    ret

JohtoRoute26Carpet381E::
    call JohtoRoute26WarpFromState381D
    ld a, e
    cp 1
    ret z
    ld e, 0
    ret

; Return from any of the three interiors to the exterior door, then move
; DOWN once. Do not force a step on an indoor return carpet.
JohtoRoute26Arrival381E::
    call JohtoRoute26ProfileFromState381D
    ld a, e
    and a
    jr z, .check383C
    cp 3
    jr nz, .no
.check383C
    push bc
    push de
    call JohtoRoute26LoadCoords381D
    ld d, PLAYER_DIR_UP
    ld a, e
    call JohtoRoute26CandidateWarpMode381C
    ld a, e
    pop de
    pop bc
    cp 2
    jr nz, .no
    ld e, D_DOWN
    ret
.no
    ld e, 0
    ret

; GATE and ROUTE are bike-eligible, but the two INDOOR houses are not.
JohtoRoute26Bike381E::
    call JohtoRoute26ProfileFromState381D
    ld a, e
    and a
    jr z, .check
    cp 3
    jr nz, .no
.check
    push bc
    push de
    call JohtoRoute26LoadCoords381D
    ld a, e
    cp 3
    jr nz, .role
    call JohtoRoute26GateExternalExit381B
    jr c, .closed
.role
    ld a, e
    call JohtoRoute26FamilyRoleAt381B
    call JohtoRoute26CandidateStandable381C
    pop de
    pop bc
    ret
.closed
    pop de
    pop bc
.no
    and a
    ret
