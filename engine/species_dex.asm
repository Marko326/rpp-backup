; REF-414H: checked full-identity Dex operations, live low-page adapters,
; and a separately banked extension workspace. No high-page registration.
; Legacy bits retain their existing saved addresses and region-form semantics.
SpeciesDexStart414H::

; HL=complete identity, DE=63-byte candidate bitset base, B=FLAG_*.
; Same-bank only; A=resulting masked bit (zero or mask), CY=invalid.
; Candidate API is NOT a registration check; caller owns the buffer.
CandidateSpeciesDexAction414H::
    ld a,b
    cp FLAG_TEST + 1
    jr nc,.bad
    call SpeciesDexBitLocation414C
    jr c,.bad
    add hl,de
    jp ApplySpeciesDexMask414H
.bad
    xor a
    scf
    ret

; HL=complete identity, DE=exact native Seen/Owned base, B=FLAG_*.
; Check registration before calculating an address. Never truncate high IDs.
RegisteredSpeciesDexAction414H::
    ld a,h
    and a
    jr nz,.bad
    ld a,l
    and a
    jr z,.bad
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.bad
    ld a,d
    cp HIGH(wPokedexOwned)
    jr nz,.seen
    ld a,e
    cp LOW(wPokedexOwned)
    jr z,.ready
.seen
    ld a,d
    cp HIGH(wPokedexSeen)
    jr nz,.bad
    ld a,e
    cp LOW(wPokedexSeen)
    jr nz,.bad
.ready
    jp CandidateSpeciesDexAction414H
.bad
    xor a
    scf
    ret

; HL=byte, C=one-bit mask, B=validated operation. A=masked resulting bit.
ApplySpeciesDexMask414H::
    ld a,b
    and a
    jr z,.reset
    cp FLAG_TEST
    jr z,.read
    ld a,[hl]
    or c
    ld [hl],a
    jr .read
.reset
    ld a,c
    xor $ff
    and [hl]
    ld [hl],a
.read
    ld a,[hl]
    and c
    ret

; REF-415V: HL=already registered identity, B=0 Owned / 1 Seen.
; Only checked list/selection callers may enter. Reuse the original bit
; operations and the banked extension's IE/SVBK restoration. A=masked bit,
; Z=unset, CY=invalid. HL/BC/DE scratch. Never write a Dex bit.
TestRegisteredDexField415V::
    ld a,h
    and a
    jr nz,.extra
    ld a,l
    cp SPECIES_DEX_LEGACY_BYTES_414H * 8 + 1
    jr nc,.extra
    ld a,b
    and a
    ld de,wPokedexOwned
    jr z,.legacy
    ld de,wPokedexSeen
.legacy
    ld b,FLAG_TEST
    jp RegisteredSpeciesDexAction414H
.extra
    ld c,FLAG_TEST
    jp CandidateExtraSpeciesDexAction414H

; Existing callers communicate the original one-byte identity via wd11e.
; Bankswitch clobbers A/BC: E and Z/CY are the returned result; DE/HL are
; otherwise volatile. Identity ordering is still enforced by 414C.
LegacyDexSeenSet414H::
    ld de,wPokedexSeen
    ld b,FLAG_SET
    jr LegacyDexAction414H
LegacyDexOwnedSet414H::
    ld de,wPokedexOwned
    ld b,FLAG_SET
    jr LegacyDexAction414H
LegacyDexOwnedReset414H::
    ld de,wPokedexOwned
    ld b,FLAG_RESET
    jr LegacyDexAction414H
LegacyDexOwnedTest414H::
    ld de,wPokedexOwned
    ld b,FLAG_TEST
    jr LegacyDexAction414H
LegacyDexSeenTest414H::
    ld de,wPokedexSeen
    ld b,FLAG_TEST
LegacyDexAction414H::
    ld a,[wd11e]
    ld l,a
    ld h,0
    call RegisteredSpeciesDexAction414H
    ld e,a
    ret

LegacyDexAcquire414H::
    call LegacyDexOwnedTest414H
    ret c
    ld a,e
    ld [wUnusedD153],a ; preserve existing AddPartyMon observation
LegacyDexOwnedSeenSet414H::
    call LegacyDexOwnedSet414H
    ret c
    jp LegacyDexSeenSet414H

; Far-call bridge for metadata: DE=complete identity. Return HL=raw ROM
; location, E=ROM bank, D=name index (otherwise 0), CY invalid. Unlike A/C,
; DE and HL survive Bankswitch. Does not map the returned bank or materialize
; compact base/cry data. Existing 208 only; high identities fail closed.
SpeciesBaseLocation414H::
    xor a
    jr SpeciesMetadataLocationBridge414H
SpeciesNameLocation414H::
    ld a,1
    jr SpeciesMetadataLocationBridge414H
SpeciesEntryLocation414H::
    ld a,2
    jr SpeciesMetadataLocationBridge414H
SpeciesEvoLocation414H::
    ld a,3
    jr SpeciesMetadataLocationBridge414H
SpeciesCryLocation414H::
    ld a,4
SpeciesMetadataLocationBridge414H::
    ld h,d
    ld l,e
    call ResolveLegacySpeciesMetadata414C
    ld e,a
    ld d,c
    ret

; HL=already validated acquired/evolved identity. Publish both extension bits
; in the same order as the old capture and evolution paths. Callers own
; registration, successful roster publication and previous-Owned testing.
MarkCandidateOwnedSeen415T::
    push hl
    ld b,0
    ld c,FLAG_SET
    call CandidateExtraSpeciesDexAction414H
    pop hl
    ld b,1
    ld c,FLAG_SET
    jp CandidateExtraSpeciesDexAction414H

; Separate extension buffer in CGB WRAM bank 3: 37 extra bytes per bitset,
; covering dense ordinals 209..498 (the last six bits are padding). This
; candidate buffer is NOT part of the current saved format or menu counts.
; HL=complete candidate identity, B=field (0 Owned,1 Seen), C=FLAG_*.
; A=masked resulting bit, CY invalid. No stack access, CALL or RET while
; SVBK != original. Mask IE temporarily, not IME, to preserve caller state.
; Do not call from interrupts; project uses CGB-only ROM (-C).
CandidateExtraSpeciesDexAction414H::
    ld a,b
    cp 2
    jr nc,.bad
    ld a,c
    cp FLAG_TEST + 1
    jr nc,.bad
    push bc
    call SpeciesDexBitLocation414C
    jr c,.badPop
    ld a,h
    and a
    jr nz,.badPop
    ld a,l
    cp SPECIES_DEX_LEGACY_BYTES_414H
    jr c,.badPop
    sub SPECIES_DEX_LEGACY_BYTES_414H
    ld l,a
    ld e,c ; mask
    pop bc ; B=field, C=operation
    push bc
    ld a,b
    and a
    ld bc,wSpeciesDexExtraOwned414H
    jr z,.fieldReady
    ld bc,wSpeciesDexExtraSeen414H
.fieldReady
    add hl,bc
    pop bc
    ld b,c ; operation
    ld c,e ; mask
    ld a,[rIE]
    ld d,a
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld e,a
    ld a,3
    ld [rSVBK],a
    ld a,b
    and a
    jr z,.reset
    cp FLAG_TEST
    jr z,.read
    ld a,[hl]
    or c
    ld [hl],a
    jr .read
.reset
    ld a,c
    xor $ff
    and [hl]
    ld [hl],a
.read
    ld a,[hl]
    and c
    ld b,a
    ld a,e
    ld [rSVBK],a
    ld a,d
    ld [rIE],a
    ld a,b
    and a
    ret
.badPop
    pop bc
.bad
    xor a
    scf
    ret

; New game / successful legacy LoadSAV0: discard the volatile extension.
; No high-format record is read or committed by this build.
ClearSpeciesDexExtension414H::
    ld hl,wSpeciesDexExtraOwned414H
    ld b,SPECIES_DEX_EXTRA_BYTES_414H * 2
    ld a,[rIE]
    ld d,a
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld e,a
    ld a,3
    ld [rSVBK],a
    xor a
.clear
    ld [hli],a
    dec b
    jr nz,.clear
    ld a,e
    ld [rSVBK],a
    ld a,d
    ld [rIE],a
    ret

ResetSpeciesAndCurrentBox414H::
    call ClearSpeciesDexExtension414H
    jp ResetExtendedCurrentBoxFlags
LoadDayCareAndResetDex414H::
    call ClearSpeciesDexExtension414H
    jp LoadDayCareSnapshot414G

SpeciesDexEnd414H::
ASSERT wPokedexSeenEnd - wPokedexSeen == SPECIES_DEX_LEGACY_BYTES_414H
ASSERT wPokedexOwnedEnd - wPokedexOwned == SPECIES_DEX_LEGACY_BYTES_414H
ASSERT BANK(wSpeciesDexExtraOwned414H) == 3
ASSERT wSpeciesDexExtraSeen414H - wSpeciesDexExtraOwned414H == SPECIES_DEX_EXTRA_BYTES_414H
ASSERT SpeciesDexEnd414H - SpeciesDexStart414H <= $300
