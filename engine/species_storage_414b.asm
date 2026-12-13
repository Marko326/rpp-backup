; REF-414B: live party removal pairing + staged v2 record validation.
; All record helpers are direct same-bank CALL only. No SRAM switches/writes.
; A syntactically valid candidate is NOT a registered playable species.
SpeciesStorageStart414B::

; Home RemovePokemon already enters via a bank trampoline. Keep its ROM0
; footprint and original _RemovePokemon body. All party consumers shift once;
; Box consumers now also shift at the common native boundary (414G).
RemovePokemonWithPartySidecar414B::
    callba _RemovePokemon
    push af
    push de
    push hl
    ld a, [wRemoveMonFromBox]
    and a
    jr nz, .box
    ld a, [wWhichPokemon]
    cp PARTY_LENGTH
    jr nc, .done
    callba ExtendedPCRemovePartyFlag
    jr .done
.box
    ld a,[wWhichPokemon]
    cp MONS_PER_BOX
    jr nc,.done
    call ExtendedPCRemoveBoxFlag
.done
    pop hl
    pop de
    pop af
    ret

; HL points at a readable 44-byte record. Compute CRC-16/CCITT-FALSE
; over bytes 0..41, initial $ffff, polynomial $1021. Return DE=CRC,
; HL points at checksum (little-endian). A, BC, flags clobbered.
ComputeSpeciesRecordCRC414B::
    ld de, $ffff
    ld b, SPECIES_RECORD_PAYLOAD
.byte
    ld a, [hli]
    xor d
    ld d, a
    ld c, 8
.bit
    sla e
    rl d
    jr nc, .next
    ld a, e
    xor $21
    ld e, a
    ld a, d
    xor $10
    ld d, a
.next
    dec c
    jr nz, .bit
    dec b
    jr nz, .byte
    ret

; A=expected domain 0..14, HL=record. Carry set invalid, clear valid.
; HL preserved; other registers clobbered. All inactive pairs must be zero.
; Caller must supply readable memory and keep its SRAM bank selected.
ValidateCandidateSpeciesRecord414B::
    cp SPECIES_RECORD_DAYCARE + 1
    jr nc, .bad
    cp [hl]
    jr nz, .bad
    ld b, SPECIES_RECORD_SLOTS
    and a
    jr nz, .notParty
    ld b, PARTY_LENGTH
.notParty
    cp SPECIES_RECORD_DAYCARE
    jr nz, .capacityReady
    ld b, 1 ; only the currently active Day Care Lady record
.capacityReady
    push hl
    inc hl
    ld a, b
    cp [hl]
    jr c, .badPop
    ld b, [hl] ; active count
    inc hl
    ld d, SPECIES_RECORD_SLOTS
.pair
    ld a, b
    and a
    jr z, .padding
    ld a, [hli]
    ld c, [hl]
    inc hl
    push hl
    call DecodeCandidateSpeciesIdentity414A
    pop hl
    jr c, .badPop
    dec b
    jr .nextPair
.padding
    ld a, [hli]
    or [hl]
    inc hl
    jr nz, .badPop
.nextPair
    dec d
    jr nz, .pair
    pop hl
    push hl
    call ComputeSpeciesRecordCRC414B
    ld a, [hli]
    cp e
    jr nz, .badPop
    ld a, [hl]
    cp d
    jr nz, .badPop
    pop hl
    and a
    ret
.badPop
    pop hl
.bad
    scf
    ret

; A=expected party/current/stored-box domain (0..13), HL=record,
; DE=native count byte followed by species list and $ff terminator.
; Verify the full candidate record AND the native roster, not merely CRC.
; Does NOT verify individual native structs; later writer/load adapter must
; check those too. Daycare requires its own single-struct adapter.
; Carry set invalid; HL preserved, other registers clobbered.
MatchCandidateSpeciesRecordRoster414B::
    cp SPECIES_RECORD_DAYCARE
    jr nc, .bad
    push de
    call ValidateCandidateSpeciesRecord414B
    pop de
    ret c
    push hl
    inc hl
    ld a, [de]
    cp [hl]
    jr nz, .badPop
    ld b, a
    inc de
    inc hl
.loop
    ld a, b
    and a
    jr z, .terminator
    ld a, [de]
    cp [hl]
    jr nz, .badPop
    inc de
    inc hl
    inc hl
    dec b
    jr .loop
.terminator
    ld a, [de]
    cp $ff
    jr nz, .badPop
    pop hl
    and a
    ret
.badPop
    pop hl
.bad
    scf
    ret

; A=expected domain, C=slot, HL=record. Validates record first.
; Returns HL=complete candidate species, C=sidecar, carry clear.
; Failure returns HL=0 and carry set, never a low-byte alias.
; A, BC, DE clobbered. Still not a gameplay registration check.
ReadCandidateSpeciesRecordSlot414B::
    push bc
    call ValidateCandidateSpeciesRecord414B
    pop bc
    jr c, .bad
    inc hl
    ld a, c
    cp [hl]
    jr nc, .bad
    inc hl
    ld b, 0
    add hl, bc
    add hl, bc
    ld a, [hli]
    ld c, [hl]
    jp DecodeCandidateSpeciesIdentity414A
.bad
    ld hl, 0
    scf
    ret

SpeciesStorageEnd414B::
ASSERT SpeciesStorageEnd414B - SpeciesStorageStart414B <= $200
