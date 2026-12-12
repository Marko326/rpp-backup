; REF-390A Gold Alph interiors; puzzle callbacks fixed to unsolved state.
JohtoRuinsOfAlphResearchCenterRuntimeBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphResearchCenter.gold.blk"
ASSERT @ - JohtoRuinsOfAlphResearchCenterRuntimeBlocks == 16
JohtoRuinsOfAlphResearchCenterRuntimeHeader::
    db JOHTO_ALPH_FACILITY
    db 4, 4
    dw JohtoRuinsOfAlphResearchCenterRuntimeBlocks
    dw JohtoAlphText390A
    dw JohtoAlphScript390A
    db 0
    dw JohtoRuinsOfAlphResearchCenterRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphResearchCenterRuntimeHeader == 12
JohtoRuinsOfAlphResearchCenterRuntimeObjects::
    db $00
    db 2
    db 7, 2, 10, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 7, 3, 10, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 0, 0
JohtoRuinsOfAlphResearchCenterRuntimeRoles:: INCBIN "data/johto_alph_stage/RuinsOfAlphResearchCenter.gold_roles.bin"
ASSERT @ - JohtoRuinsOfAlphResearchCenterRuntimeRoles == 64
JohtoRuinsOfAlphKabutoChamberOriginalBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphKabutoChamber.gold.blk"
JohtoRuinsOfAlphKabutoChamberRuntimeBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphKabutoChamber.runtime.blk"
ASSERT @ - JohtoRuinsOfAlphKabutoChamberRuntimeBlocks == 20
JohtoRuinsOfAlphKabutoChamberRuntimeHeader::
    db JOHTO_ALPH_RUINS
    db 5, 4
    dw JohtoRuinsOfAlphKabutoChamberRuntimeBlocks
    dw JohtoAlphText390A
    dw JohtoAlphScript390A
    db 0
    dw JohtoRuinsOfAlphKabutoChamberRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphKabutoChamberRuntimeHeader == 12
JohtoRuinsOfAlphKabutoChamberRuntimeObjects::
    db $00
    db 4
    db 9, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 0
JohtoRuinsOfAlphKabutoChamberRuntimeRoles:: INCBIN "data/johto_alph_stage/RuinsOfAlphKabutoChamber.runtime_roles.bin"
ASSERT @ - JohtoRuinsOfAlphKabutoChamberRuntimeRoles == 80
JohtoRuinsOfAlphOmanyteChamberOriginalBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphOmanyteChamber.gold.blk"
JohtoRuinsOfAlphOmanyteChamberRuntimeBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphOmanyteChamber.runtime.blk"
ASSERT @ - JohtoRuinsOfAlphOmanyteChamberRuntimeBlocks == 20
JohtoRuinsOfAlphOmanyteChamberRuntimeHeader::
    db JOHTO_ALPH_RUINS
    db 5, 4
    dw JohtoRuinsOfAlphOmanyteChamberRuntimeBlocks
    dw JohtoAlphText390A
    dw JohtoAlphScript390A
    db 0
    dw JohtoRuinsOfAlphOmanyteChamberRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphOmanyteChamberRuntimeHeader == 12
JohtoRuinsOfAlphOmanyteChamberRuntimeObjects::
    db $00
    db 4
    db 9, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 0
JohtoRuinsOfAlphOmanyteChamberRuntimeRoles:: INCBIN "data/johto_alph_stage/RuinsOfAlphOmanyteChamber.runtime_roles.bin"
ASSERT @ - JohtoRuinsOfAlphOmanyteChamberRuntimeRoles == 80
JohtoRuinsOfAlphAerodactylChamberOriginalBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphAerodactylChamber.gold.blk"
JohtoRuinsOfAlphAerodactylChamberRuntimeBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphAerodactylChamber.runtime.blk"
ASSERT @ - JohtoRuinsOfAlphAerodactylChamberRuntimeBlocks == 20
JohtoRuinsOfAlphAerodactylChamberRuntimeHeader::
    db JOHTO_ALPH_RUINS
    db 5, 4
    dw JohtoRuinsOfAlphAerodactylChamberRuntimeBlocks
    dw JohtoAlphText390A
    dw JohtoAlphScript390A
    db 0
    dw JohtoRuinsOfAlphAerodactylChamberRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphAerodactylChamberRuntimeHeader == 12
JohtoRuinsOfAlphAerodactylChamberRuntimeObjects::
    db $00
    db 4
    db 9, 3, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 0
JohtoRuinsOfAlphAerodactylChamberRuntimeRoles:: INCBIN "data/johto_alph_stage/RuinsOfAlphAerodactylChamber.runtime_roles.bin"
ASSERT @ - JohtoRuinsOfAlphAerodactylChamberRuntimeRoles == 80
JohtoRuinsOfAlphHoOhChamberOriginalBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphHoOhChamber.gold.blk"
JohtoRuinsOfAlphHoOhChamberRuntimeBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphHoOhChamber.runtime.blk"
ASSERT @ - JohtoRuinsOfAlphHoOhChamberRuntimeBlocks == 20
JohtoRuinsOfAlphHoOhChamberRuntimeHeader::
    db JOHTO_ALPH_RUINS
    db 5, 4
    dw JohtoRuinsOfAlphHoOhChamberRuntimeBlocks
    dw JohtoAlphText390A
    dw JohtoAlphScript390A
    db 0
    dw JohtoRuinsOfAlphHoOhChamberRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphHoOhChamberRuntimeHeader == 12
JohtoRuinsOfAlphHoOhChamberRuntimeObjects::
    db $00
    db 4
    db 9, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 0
JohtoRuinsOfAlphHoOhChamberRuntimeRoles:: INCBIN "data/johto_alph_stage/RuinsOfAlphHoOhChamber.runtime_roles.bin"
ASSERT @ - JohtoRuinsOfAlphHoOhChamberRuntimeRoles == 80
JohtoRuinsOfAlphInnerChamberRuntimeBlocks:: INCBIN "data/johto_alph_stage/RuinsOfAlphInnerChamber.gold.blk"
ASSERT @ - JohtoRuinsOfAlphInnerChamberRuntimeBlocks == 140
JohtoRuinsOfAlphInnerChamberRuntimeHeader::
    db JOHTO_ALPH_RUINS
    db 14, 10
    dw JohtoRuinsOfAlphInnerChamberRuntimeBlocks
    dw JohtoAlphText390A
    dw JohtoAlphScript390A
    db 0
    dw JohtoRuinsOfAlphInnerChamberRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphInnerChamberRuntimeHeader == 12
JohtoRuinsOfAlphInnerChamberRuntimeObjects::
    db $00
    db 9
    db 13, 10, 9, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 LADDER
    db 15, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 FLOOR (disabled puzzle branch)
    db 15, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 FLOOR (disabled puzzle branch)
    db 3, 15, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 FLOOR (disabled puzzle branch)
    db 3, 16, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 FLOOR (disabled puzzle branch)
    db 21, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 FLOOR (disabled puzzle branch)
    db 21, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 FLOOR (disabled puzzle branch)
    db 24, 15, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #8 FLOOR (disabled puzzle branch)
    db 24, 16, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9 FLOOR (disabled puzzle branch)
    db 0, 0
JohtoRuinsOfAlphInnerChamberRuntimeRoles:: INCBIN "data/johto_alph_stage/RuinsOfAlphInnerChamber.gold_roles.bin"
ASSERT @ - JohtoRuinsOfAlphInnerChamberRuntimeRoles == 560
JohtoAlphText390A:
JohtoAlphScript390A:
    call EnableAutoTextBoxDrawing
    ret
; B=y,C=x. Map-specific width and height in D/E. HL=role base.
JohtoAlphGrid390A:
    ld a, [wCurLocalMapID]
    cp JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID
    jr z, .map108
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jr z, .map109
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID
    jr z, .map110
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID
    jr z, .map111
    cp JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID
    jr z, .map112
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID
    jr z, .map113
    and a
    ret
.map108
    ld hl, JohtoRuinsOfAlphResearchCenterRuntimeRoles
    ld de, $0808
    scf
    ret
.map109
    ld hl, JohtoRuinsOfAlphKabutoChamberRuntimeRoles
    ld de, $080a
    scf
    ret
.map110
    ld hl, JohtoRuinsOfAlphOmanyteChamberRuntimeRoles
    ld de, $080a
    scf
    ret
.map111
    ld hl, JohtoRuinsOfAlphAerodactylChamberRuntimeRoles
    ld de, $080a
    scf
    ret
.map112
    ld hl, JohtoRuinsOfAlphHoOhChamberRuntimeRoles
    ld de, $080a
    scf
    ret
.map113
    ld hl, JohtoRuinsOfAlphInnerChamberRuntimeRoles
    ld de, $141c
    scf
    ret
JohtoAlphTarget390A:
    call JohtoAlphGrid390A
    ret nc
    ld a, [wYCoord]
    cp e
    jr nc, .bad
    ld b, a
    ld a, [wXCoord]
    cp d
    jr nc, .bad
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
    ld a, b
    cp e
    jr nc, .bad
    ld a, c
    cp d
    jr nc, .bad
    scf
    ret
.bad
    and a
    ret
JohtoAlphEdge390A::
    call JohtoAlphTarget390A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoAlphRole390A:
    ld a, d
    ld d, 0
    ld e, c
    add hl, de
    ld e, a
    ld a, b
    and a
    jr z, .done
.row
    add hl, de
    dec a
    jr nz, .row
.done
    ld a, [hl]
    ret
JohtoAlphLand390A::
    call JohtoAlphTarget390A
    jr nc, .blocked
    call JohtoAlphRole390A
    and a
    jr z, .allowed
    cp 4 ; LADDER
    jr z, .allowed
    cp 14 ; DOWN carpet
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoAlphMode390A::
    ld e, 1 ; no step warp on carpet or dormant puzzle records
    ld a, [wCurLocalMapID]
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID
    jr z, .inner390A
IF DEF(BATTLE_TEST_BUILD)
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    ret c
    cp JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID + 1
    ret nc
    ld a, [wYCoord]
    and a
    ret nz
    ld a, [wXCoord]
    cp 4
    ret nz
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld e, 2 ; TEST only: north step into the open Crystal wall
ENDC
    ret
.inner390A
    ld a, [wXCoord]
    cp 10
    ret nz
    ld a, [wYCoord]
    cp 13
    ret nz
    ld e, 2
    ret
JohtoAlphCarpet390A::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID
    ret z
    cp JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID
    jr z, .research
    ld a, [wYCoord]
    cp 9
    ret nz
    ld a, [wXCoord]
    cp 3
    jr z, .yes
    cp 4
    ret nz
    jr .yes
.research
    ld a, [wYCoord]
    cp 7
    ret nz
    ld a, [wXCoord]
    cp 2
    jr z, .yes
    cp 3
    ret nz
.yes
    ld e, 1
    ret
; E=1 for pre-step approach or E=2 for actual STEP_ON, otherwise 0.
JohtoAlphApproach390A::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .hoOhNorth
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wYCoord]
    dec a
    ld b, a
    call JohtoAlphOutsideXY390A
    ret nc
    ld e, 1
    ret
.hoOhNorth
    ld a, [wXCoord]
    cp 2
    ret nz
    ld a, [wYCoord]
    cp 16
    jr z, .hoOhPass
    cp 17 ; exit simulation: step onto Gold ledge before normal downward hop
    ret nz
.hoOhPass
    ld e, 1
    ret
JohtoAlphEntered390A::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .hoOhNorth
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wYCoord]
    ld b, a
    call JohtoAlphOutsideXY390A
    ret nc
    ld e, 2
    ret
.hoOhNorth
    ld a, [wXCoord]
    cp 2
    ret nz
    ld a, [wYCoord]
    cp 17
    ret nz
    ld e, 2
    ret
JohtoAlphOutsideXY390A:
    ld a, [wXCoord]
    ld c, a
    ld a, c
    cp 2
    jr nz, .next0
    ld a, b
    cp 17
    jr z, .yes
.next0
    ld a, c
    cp 14
    jr nz, .next1
    ld a, b
    cp 7
    jr z, .yes
.next1
    ld a, c
    cp 2
    jr nz, .next2
    ld a, b
    cp 29
    jr z, .yes
.next2
    ld a, c
    cp 16
    jr nz, .next3
    ld a, b
    cp 33
    jr z, .yes
.next3
    ld a, c
    cp 10
    jr nz, .next4
    ld a, b
    cp 13
    jr z, .yes
.next4
    ld a, c
    cp 17
    jr nz, .next5
    ld a, b
    cp 11
    jr z, .yes
.next5
    and a
    ret
.yes
    scf
    ret
JohtoAlphFacilityGFX390A:: INCBIN "data/johto_alph_stage/facility.gold_96tiles.2bpp"
ASSERT @ - JohtoAlphFacilityGFX390A == $600
JohtoAlphFacilityMeta390A:: INCBIN "data/johto_alph_stage/facility.gold_metatiles.bin"
ASSERT @ - JohtoAlphFacilityMeta390A == $400
JohtoAlphRuinsGFX390A:: INCBIN "data/johto_alph_stage/ruins_of_alph.gold_96tiles.2bpp"
ASSERT @ - JohtoAlphRuinsGFX390A == $600
JohtoAlphRuinsMeta390A:: INCBIN "data/johto_alph_stage/ruins_of_alph.gold_metatiles.bin"
ASSERT @ - JohtoAlphRuinsMeta390A == $400
