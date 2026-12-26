; REF-414C: explicit 9-bit identity -> candidate dense index / dex bit,
; plus guarded legacy metadata location. No live caller or new registration.
; Direct CALL in bank $70 only. No RAM writes or bank switching.
SpeciesMetadataStart414C::

; HL=complete candidate identity. HL=1..498 (dense ordinal); invalid HL=0,CY.
; Skip the seven unusable low-byte values at the page boundary.
; BC, DE preserved.
SpeciesToDenseOrdinal414C::
    ld a,h
    cp 2
    jr nc,.invalid
    ld a,l
    and a
    jr z,.invalid
    cp SPECIES_IDENTITY_LOW_LIMIT
    jr nc,.invalid
    bit 0,h
    jr z,.done
    push de
    ld de,$fff9 ; subtract 7, $101 -> 250
    add hl,de
    pop de
.done
    and a
    ret
.invalid
    ld hl,0
    scf
    ret

; HL=1..498. Inverse of the candidate ordinal; not a registration gate.
; BC, DE preserved.
DenseOrdinalToSpecies414C::
    ld a,h
    and a
    jr z,.lowPage
    cp 1
    jr nz,.invalid
    ld a,l
    cp 243 ; $1f2 = 498, inclusive
    jr nc,.invalid
    jr .highPage
.lowPage
    ld a,l
    and a
    jr z,.invalid
    cp SPECIES_IDENTITY_LOW_LIMIT
    jr c,.done
.highPage
    push de
    ld de,7
    add hl,de
    pop de
.done
    and a
    ret
.invalid
    ld hl,0
    scf
    ret

; HL=complete candidate identity. Return HL=zero-based byte offset,
; C=bit mask in a proposed dense dex bitset (63B at max capacity).
; Invalid: HL=0,C=0,CY. B, DE preserved. No actual dex read/write.
SpeciesDexBitLocation414C::
    call SpeciesToDenseOrdinal414C
    jr c,.invalid
    dec hl
    ld a,l
    and 7
    ld c,1
.maskLoop
    and a
    jr z,.offset
    sla c
    dec a
    jr .maskLoop
.offset
    srl h
    rr l
    srl h
    rr l
    srl h
    rr l
    and a
    ret
.invalid
    ld c,0
    scf
    ret

; Metadata locator: HL=full identity, A=selector below. Return A=ROM bank,
; HL=address in that bank, C=name index in block (otherwise 0), CY clear.
; Raw stock header / name-block pointer / dex pointer / evo pointer / cry
; header. Pointer entries must be dereferenced in the returned bank. Compact
; header and cry sparse overrides still need their existing decoders; this
; does not materialize data. No low-byte truncation of high identities.
; BC/DE clobbered; invalid A=0,HL=0,C=0,CY. Currently only the 208 registered
; legacy IDs are supported. New data must get a distinct lookup branch.
ResolveLegacySpeciesMetadata414C::
    ld b,a
    ld a,h
    and a
    jr nz,.invalid
    ld a,l
    and a
    jr z,.invalid
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.invalid
    ld e,l
    ld d,0
    dec de
    ld c,0
    ld a,b
    and a
    jr z,.base
    cp 1
    jr z,.name
    cp 2
    jr z,.dex
    cp 3
    jr z,.evo
    cp 4
    jr z,.cry
.invalid
    ld hl,0
    xor a
    ld c,a
    scf
    ret
.base
    ; Legacy dex order is identity (enforced below); raw 24B stock row.
    ld h,d
    ld l,e
    add hl,hl
    add hl,de
    add hl,hl
    add hl,hl
    add hl,hl
    ld de,BaseStats
    add hl,de
    ld a,BANK(BaseStats)
    and a
    ret
.name
    ld a,e
    and $f
    ld c,a
    ld a,e
    and $f0
    swap a
    ld e,a
    ld hl,MonsterNameBlockPointers
    add hl,de
    add hl,de
    ld a,BANK(MonsterNameBlockPointers)
    and a
    ret
.dex
    ld hl,PokedexEntryPointers
    add hl,de
    add hl,de
    ld a,BANK(PokedexEntryPointers)
    and a
    ret
.evo
    ld hl,EvosMovesPointerTable
    add hl,de
    add hl,de
    ld a,BANK(EvosMovesPointerTable)
    and a
    ret
.cry
    ld hl,CryHeaders
    add hl,de
    add hl,de
    add hl,de
    add hl,de
    ld a,BANK(CryHeaders)
    and a
    ret

SpeciesMetadataEnd414C::
ASSERT SpeciesMetadataEnd414C - SpeciesMetadataStart414C <= $200
ASSERT COMPACT_MON_HEADER_SIZE == 24
ASSERT PokedexOrderOverrideCount == 0
ASSERT SPECIES_IDENTITY_LOW_LIMIT == 250
ASSERT SPECIES_IDENTITY_LEGACY_COUNT == 208
