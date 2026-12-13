; REF-414S: independent official number and current registered list ordering.
; Planned catalog mapping never authorizes a species. Native IDs, saves and
; bitsets remain unchanged. Far-call inputs DE, output HL or E (not A/BC).
SpeciesNationalDexStart414S::
; DE=complete identity. HL=National/project number or 0/CY.
SpeciesToNationalDex414S::
    call LocateSpeciesNationalNumber414S
    ret c
    ld a,[hli] ; big endian, directly usable by PrintNumber
    ld l,[hl]
    ld h,a
    and a
    ret
LocateSpeciesNationalNumber414S::
    ld h,d
    ld l,e
    call SpeciesToDenseOrdinal414C
    ret c
    ld de,IdentityToNationalDexTable414S
    jr LocateNationalWord414S
; DE=National/project number. HL=planned identity or 0/CY.
NationalDexToSpecies414S::
    ld h,d
    ld l,e
    ld de,NationalDexToIdentityTable414S
    call LocateNationalWord414S
    ret c
    ld a,[hli] ; little endian full internal identity
    ld h,[hl]
    ld l,a
    and a
    ret
LocateNationalWord414S::
    ld a,h
    and a
    jr z,.low
    cp 1
    jr nz,.bad
    ld a,l
    cp 18 ; $111 = 273 inclusive
    jr nc,.bad
    jr .lookup
.low
    ld a,l
    and a
    jr z,.bad
.lookup
    dec hl
    add hl,hl
    add hl,de
    and a
    ret
.bad
    ld hl,0
    scf
    ret

; E=one-based registered display row or legacy species. E=result, CY invalid.
; Rows are compact: gaps for unregistered species are not listed yet.
LegacyNationalRowToSpecies414S::
    ld hl,LegacyNationalRowToSpeciesTable414S
    jr LookupLegacyNationalByte414S
LegacySpeciesToNationalRow414S::
    ld hl,LegacySpeciesToNationalRowTable414S
LookupLegacyNationalByte414S::
    ld a,e
    and a
    jr z,.bad
    cp NUM_POKEMON + 1
    jr nc,.bad
    dec e
    ld d,0
    add hl,de
    ld e,[hl]
    and a
    ret
.bad
    ld e,0
    scf
    ret

; Existing viewport stores row, not identity. Every actual selection consumer
; (Info, cry, Area and TEST single-SELECT) must translate before Seen lookup.
NationalDexSelectedLegacy414S::
    call LegacyDexSelectedOrdinal414J
    ret c
    jp LegacyNationalRowToSpecies414S

; DE=destination tile pointer; wd11e=one-based list row. Translate wd11e to
; the legacy identity for the following ball/name/Seen operations. Caller
; has saved the row on the stack and restores it after rendering each row.
PrintNationalDexListRow414S::
    push de
    ld a,[wd11e]
    ld e,a
    call LegacyNationalRowToSpecies414S
    ld a,e
    ld [wd11e],a
    pop de
    ; fall through to normal number renderer
; DE=destination; wd11e=legacy identity (not a row). HL advances exactly
; as PrintNumber does. No change to wd11e; read big-endian ROM table directly.
PrintNationalLegacyDexNumber414S::
    push de
    ld a,[wd11e]
    and a
    jr z,.invalid
    cp NUM_POKEMON + 1
    jr nc,.invalid
    ld e,a
    ld d,0
    call LocateSpeciesNationalNumber414S
    jr nc,.ready
.invalid
    ld hl,.zeroNumber
.ready
    ld d,h
    ld e,l
    pop hl ; destination
    lb bc,LEADING_ZEROES | 2,3
    jp PrintNumber
.zeroNumber
    db 0,0

; Find the greatest SEEN display row. Preserve wd11e, do not alter bits.
HighestNationalLegacySeen414S::
    ld a,[wd11e]
    push af
    ld a,NUM_POKEMON
.loop
    push af
    ld e,a
    call LegacyNationalRowToSpecies414S
    ld a,e
    ld [wd11e],a
    call LegacyDexSeenTest414H
    pop bc ; B=row
    ld a,e
    and a
    jr nz,.found
    ld a,b
    dec a
    jr nz,.loop
    ld b,0
.found
    ld e,b
    pop af
    ld [wd11e],a
    ret
UpdateNationalDexCursor414S::
    call HighestNationalLegacySeen414S
    jp StoreLegacyDexCursor414I

; E=direction, wcf91=internal species. Keep the previous/next Info page
; synchronized with the sorted visible list. Never use a row as a native ID.
NationalDexStepSeen414S::
    ld a,e
    ld [wBuffer + 20],a
    ld a,[wcf91]
    ld e,a
    call LegacySpeciesToNationalRow414S
    jr c,.noChange
    ld a,e
.search
    ld b,a
    ld a,[wBuffer + 20]
    bit BIT_D_UP,a
    ld a,b
    jr z,.down
    cp 1
    jr z,.noChange
    dec a
    jr .candidate
.down
    ld a,[wDexMaxSeenMon]
    cp b
    jr c,.noChange
    jr z,.noChange
    ld a,b
    inc a
.candidate
    push af
    ld e,a
    call LegacyNationalRowToSpecies414S
    jr c,.badCandidate
    ld a,e
    ld [wd11e],a
    call LegacyDexSeenTest414H
    ld a,e
    and a
    jr nz,.foundSeen
    pop af
    jr .search
.foundSeen
    pop af
    scf
    ret
.badCandidate
    pop af
.noChange
    ld a,[wcf91]
    ld [wd11e],a
    and a
    ret

INCLUDE "data/species_national_dex_414s.asm"
SpeciesNationalDexEnd414S::
ASSERT SpeciesNationalDexEnd414S - SpeciesNationalDexStart414S <= $800
ASSERT NUM_POKEMON == 208
