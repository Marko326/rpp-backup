; REF-414D: native roster/struct adapters and candidate record serialization.
; Same-bank CALL ABI only, bank $70. No SRAM switching, no live save hook.
; Callers provide readable native arrays and a disjoint writable 44B staging
; buffer. These are candidate records, NOT proof of registration or freshness.
SpeciesNativeStart414D::

; A=domain 0..13, HL=record, DE=native roster (count/list/struct array).
; Validate CRC, domain, capacity, roster terminator AND each native struct.
; HL preserved; other registers clobbered. Carry on failure.
MatchNativeSpeciesRecord414D::
    push de
    call MatchCandidateSpeciesRecordRoster414B
    pop de
    ret c
    push hl
    ld a, [hl]
    and a
    jr z, .party
    ld hl, wBoxMons - wNumInBox
    ld b, wBoxMon2 - wBoxMon1
    jr .offset
.party
    ld hl, wPartyMons - wPartyCount
    ld b, wPartyMon2 - wPartyMon1
.offset
    add hl, de
    ld d, h
    ld e, l
    pop hl
    push hl
    inc hl
    ld c, [hl]
    inc hl
.loop
    ld a, c
    and a
    jr z, .good
    ld a, [de]
    cp [hl]
    jr nz, .bad
    inc hl
    inc hl
    push hl
    ld h, 0
    ld l, b
    add hl, de
    ld d, h
    ld e, l
    pop hl
    dec c
    jr .loop
.good
    pop hl
    and a
    ret
.bad
    pop hl
    scf
    ret

; A=domain 0..13, HL=disjoint 44B staging record, DE=native roster,
; BC=sidecar array (at least native count entries). Build from active slots,
; zero unused pairs, compute CRC, then check native roster AND structs.
; Bad domain/count: no write. Bad input after staging: invalidate domain.
; HL preserved, other regs clobbered. This never commits a save transaction.
BuildNativeSpeciesRecord414D::
    cp SPECIES_RECORD_DAYCARE
    jr nc, .bad
    push af
    and a
    ld a, [de]
    jr z, .partyCount
    cp MONS_PER_BOX + 1
    jr .countChecked
.partyCount
    cp PARTY_LENGTH + 1
.countChecked
    jr nc, .badCount
    pop af
    push af
    push hl
    push de
    ld [hli], a
    ld a, [de]
    ld [hli], a
    inc de
.copy
    and a
    jr z, .padding
    push af
    ld a, [de]
    ld [hli], a
    inc de
    ld a, [bc]
    ld [hli], a
    inc bc
    pop af
    dec a
    jr .copy
.padding
    pop de
    push de
    ld a, [de]
    ld b, a
    ld a, SPECIES_RECORD_SLOTS
    sub b
    ld b, a
    xor a
.padLoop
    cp b
    jr z, .seal
    ld [hli], a
    ld [hli], a
    dec b
    jr .padLoop
.seal
    pop de
    pop hl
    pop af
    push af
    push hl
    push de
    call ComputeSpeciesRecordCRC414B
    ld [hl], e
    inc hl
    ld [hl], d
    pop de
    pop hl
    pop af
    call MatchNativeSpeciesRecord414D
    ret nc
    ld [hl], $ff ; a CRC-valid but mismatched candidate must not survive
.bad
    scf
    ret
.badCount
    pop af
    jr .bad

; A=domain 0..13, C=slot, HL=record, DE=native roster. Check native
; roster/structs before reading full 9-bit candidate; failure HL=0,C=0,CY.
ReadNativeSpeciesRecordSlot414D::
    push af
    push bc
    call MatchNativeSpeciesRecord414D
    pop bc
    jr c, .badPop
    pop af
    call ReadCandidateSpeciesRecordSlot414B
    ret nc
    jr .bad
.badPop
    pop af
.bad
    ld hl, 0
    ld c, 0
    scf
    ret

; A=active count 0/1, C=sidecar for the single active Day Care Lady,
; HL=record, DE=native single box struct. Inactive data is ignored. No use
; of wDayCareMon2, and no assumption that its reserved bytes are free RAM.
BuildNativeDayCareRecord414D::
    cp 2
    jr nc, .bad
    push hl
    push af
    ld a, SPECIES_RECORD_DAYCARE
    ld [hli], a
    pop af
    ld [hli], a
    and a
    jr z, .empty
    ld a, [de]
    ld [hli], a
    ld a, c
    ld [hli], a
    jr .pad
.empty
    xor a
    ld [hli], a
    ld [hli], a
.pad
    ld b, SPECIES_RECORD_SLOTS - 1
    xor a
.loop
    ld [hli], a
    ld [hli], a
    dec b
    jr nz, .loop
    pop hl
    push hl
    call ComputeSpeciesRecordCRC414B
    ld [hl], e
    inc hl
    ld [hl], d
    pop hl
    ld a, SPECIES_RECORD_DAYCARE
    call ValidateCandidateSpeciesRecord414B
    ret nc
    ld [hl], $ff
.bad
    scf
    ret

; A=active count 0/1, HL=record, DE=single native box struct.
; Full candidate check plus native count and active struct species.
; HL preserved; carry on failure. Inactive native struct is ignored.
MatchNativeDayCareRecord414D::
    cp 2
    jr nc, .bad
    push af
    push de
    ld a, SPECIES_RECORD_DAYCARE
    call ValidateCandidateSpeciesRecord414B
    pop de
    jr c, .badPop
    pop af
    push hl
    inc hl
    cp [hl]
    jr nz, .mismatch
    and a
    jr z, .good
    inc hl
    ld a, [de]
    cp [hl]
    jr nz, .mismatch
.good
    pop hl
    and a
    ret
.mismatch
    pop hl
.bad
    scf
    ret
.badPop
    pop af
    jr .bad

; A=zero-based player party slot. Read candidate identity directly from
; live count, list, struct and sidecar. Does not accept an inactive slot,
; bad count, missing list terminator or disagreeing species bytes.
; HL=full identity and C=sidecar, CY clear; invalid HL=0,C=0,CY.
; Not a live registration gate: callers must separately check registration.
ReadLivePartySpecies414D::
    ld c, a
    ld a, [wPartyCount]
    cp PARTY_LENGTH + 1
    jr nc, .bad
    cp c
    jr z, .bad
    jr c, .bad
    ld e, a
    ld d, 0
    ld hl, wPartySpecies
    add hl, de
    ld a, [hl]
    cp $ff
    jr nz, .bad
    ld e, c
    ld hl, wPartySpecies
    add hl, de
    ld b, [hl]
    ld hl, wPartyMons
    ld de, wPartyMon2 - wPartyMon1
    ld a, c
    and a
    jr z, .struct
.advance
    add hl, de
    dec a
    jr nz, .advance
.struct
    ld a, b
    cp [hl]
    jr nz, .bad
    ld e, c
    ld d, 0
    ld hl, wExtendedPartyMoveFlags
    add hl, de
    ld c, [hl]
    call DecodeCandidateSpeciesIdentity414A
    ret nc
.bad
    ld hl, 0
    ld c, 0
    scf
    ret

SpeciesNativeEnd414D::
ASSERT SpeciesNativeEnd414D - SpeciesNativeStart414D <= $300
ASSERT wPartyMons - wPartyCount == PARTY_LENGTH + 2
ASSERT wBoxMons - wNumInBox == MONS_PER_BOX + 2
