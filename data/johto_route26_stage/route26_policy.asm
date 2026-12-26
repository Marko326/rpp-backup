; REF-381C local policy, now invoked by 381E registered public adapters.
; Same-bank ABI: A=private profile (0 route, 1/2 houses, 3 gate),
; B=Y C=X D=direction. E=0 land, 1 blocked, 2 water. BC/D/HL preserved.
; Surf state, ledge animation and registered Warp authorization belong to caller.
JohtoRoute26CandidateStep381C::
    push bc
    push hl
    ld h, a
    cp 3
    jr nz, .source
    call JohtoRoute26GateExternalExit381B
    jp c, .blocked
.source
    ld a, h
    call JohtoRoute26FamilyRoleAt381B
    cp ROUTE27_ROLE_UP_WALL
    jr nz, .sourceCheck
    ld a, d
    cp PLAYER_DIR_UP
    jp z, .blocked
    jr .direction
.sourceCheck
    call JohtoRoute26CandidateStandable381C
    jr c, .direction
    cp ROUTE27_ROLE_WATER
    jp nz, .blocked
.direction
    ld a, d
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jp nz, .blocked
    inc c
    jr .target
.up
    dec b
    jr .target
.down
    inc b
    jr .target
.left
    ; candidate west seam: only original matching rows; never wrap Y.
    ld a, h
    and a
    jr nz, .leftLocal
    ld a, c
    and a
    jr nz, .leftLocal
    call JohtoRoute26WestSeam381C
    jr .done
.leftLocal
    dec c
.target
    ld a, h
    cp 3
    jr nz, .read
    call JohtoRoute26GateExternalExit381B
    jr c, .blocked
.read
    ld a, h
    call JohtoRoute26FamilyRoleAt381B
    cp ROUTE27_ROLE_WATER
    jr z, .water
    cp ROUTE27_ROLE_UP_WALL
    jr nz, .targetCheck
    ld a, d
    cp PLAYER_DIR_DOWN
    jr z, .blocked
    jr .land
.targetCheck
    cp ROUTE27_ROLE_DOOR
    jr nz, .ordinary
    ; Only the three audited Route26 doors have a floor approach from south.
    ld a, h
    and a
    jr z, .doorUp383C
    cp 3
    jr nz, .blocked
    ld a, b
    and a
    jr nz, .blocked
    ld a, c
    cp 9
    jr z, .doorUp383C
    cp 10
    jr nz, .blocked
.doorUp383C
    ld a, d
    cp PLAYER_DIR_UP
    jr nz, .blocked
    jr .land
.ordinary
    call JohtoRoute26CandidateStandable381C
    jr nc, .blocked
.land
    ld e, 0
    jr .done
.water
    ld e, 2
    jr .done
.blocked
    ld e, 1
.done
    pop hl
    pop bc
    ret

; Carry iff raw role is standable; A unchanged.
JohtoRoute26CandidateStandable381C::
    cp ROUTE27_ROLE_FLOOR
    jr z, .yes
    cp ROUTE27_ROLE_UP_WALL
    jr z, .yes
    cp ROUTE27_ROLE_LADDER
    jr z, .yes
    cp ROUTE27_ROLE_TALL_GRASS
    jr z, .yes
    cp ROUTE27_ROLE_HOP_DOWN
    jr z, .yes
    cp ROUTE27_ROLE_HOP_DOWN_LEFT
    jr z, .yes
    cp ROUTE27_ROLE_WARP_CARPET_DOWN
    jr z, .yes
    cp ROUTE27_ROLE_DOOR
    jr z, .yes
    and a
    ret
.yes
    scf
    ret

; Candidate seam lookup: both original edge grids agree cell-for-cell.
; East entry B=Route27 Y, west entry B=Route26 Y. E=decision; preserve BC/D/HL.
; Caller must separately authorize live connection and Surf state.
JohtoRoute26WestSeam381C::
    ld a, b
    cp 90
    jr c, JohtoRoute27EastSeamBlocked381C
    cp 108
    jr nc, JohtoRoute27EastSeamBlocked381C
    push bc
    ld a, b
    sub 90
    ld b, a
    call JohtoRoute27EastSeam381C
    pop bc
    ret
JohtoRoute27EastSeam381C::
    ld a, b
    cp 18
    jr nc, JohtoRoute27EastSeamBlocked381C
    push hl
    push de
    ld hl, JohtoRoute26SeamRoles381C
    ld e, b
    ld d, 0
    add hl, de
    ld a, [hl]
    pop de
    pop hl
    cp ROUTE27_ROLE_WATER
    jr z, .water
    cp ROUTE27_ROLE_FLOOR
    jr z, .land
    cp ROUTE27_ROLE_LADDER
    jr nz, JohtoRoute27EastSeamBlocked381C
.land
    ld e, 0
    ret
.water
    ld e, 2
    ret
JohtoRoute27EastSeamBlocked381C::
    ld e, 1
    ret
JohtoRoute26SeamRoles381C::
    db 1, 1, 1, 1, 0, 7, 1, 1, 2, 2, 4, 4, 2, 2, 6, 2, 2, 2

; Matched Warp object policy: E=2 STEP_ON, 1 DOWN collision exit, 0 deny.
; Source private profile A, current B/C coordinate, D direction.
; No selector dispatch here; unknown and unimplemented gate exits denied.
JohtoRoute26CandidateWarpMode381C::
    ld e, 0
    cp 0
    jr z, .route
    cp 1
    jr z, .house
    cp 2
    jr z, .house
    cp 3
    ret nz
    ld a, b
    and a
    jr z, .gateNorth383C
    cp 7
    jr z, .west385B
    cp 17
    ret nz
    ld a, c
    cp 9
    jr z, .down
    cp 10
    jr .downCheck
    ; West carpets use DOWN, same as the south exit.
.west385B
    ld a, c
    cp 1
    jr z, .down
    cp 2
    jr .downCheck
.gateNorth383C
    ld a, c
    cp 9
    jr z, .gateNorthDir383C
    cp 10
    ret nz
.gateNorthDir383C
    ld a, d
    cp PLAYER_DIR_UP
    ret nz
    ld e, 2
    ret
.house
    ld a, b
    cp 7
    ret nz
    ld a, c
    cp 2
    jr z, .down
    cp 3
.downCheck
    ret nz
.down
    ld a, d
    cp PLAYER_DIR_DOWN
    ret nz
    ld e, 1
    ret
.route
    ld a, d
    cp PLAYER_DIR_UP
    ret nz
    ld a, c
    cp 7
    jr z, .gateDoor
    cp 15
    jr z, .healDoor
    cp 5
    ret nz
    ld a, b
    cp 71
    jr .doorCheck
.gateDoor
    ld a, b
    cp 5
    jr .doorCheck
.healDoor
    ld a, b
    cp 57
.doorCheck
    ret nz
    ld e, 2
    ret
