; REF-414A: pure identity codec, NOT a live extended-species producer.
; Candidate encoding: $001..$0f9 and $101..$1f9 (498 possible IDs).
; Both pages reserve low $00 and $fa..$ff for legacy sentinels/protocols.
; Existing IDs and regional-form markers are not reassigned. No WRAM/SRAM.
; All three routines use a direct same-bank CALL ABI. In particular callba
; overwrites HL and the bank trampoline clobbers A/flags. Future far-call
; consumers require explicit register-safe adapters, not direct callba.
SpeciesIdentityCodecStart414A::

; A = stored low species byte; C = party/box candidate sidecar.
; HL = complete candidate species; carry clear. Invalid -> HL=0, carry set.
; BC and DE preserved. A/flags clobbered. Does NOT imply data registration.
DecodeCandidateSpeciesIdentity414A::
    ld l, a
    ld a, c
    and MON_SIDECAR_RESERVED_MASK
    jr nz, .invalid
    ld a, l
    and a
    jr z, .invalid
    cp SPECIES_IDENTITY_LOW_LIMIT
    jr nc, .invalid
    ld h, 0
    bit MON_SIDECAR_SPECIES_BIT, c
    jr z, .done
    inc h
.done
    and a
    ret
.invalid
    ld hl, 0
    scf
    ret

; HL = complete candidate species; C = existing candidate sidecar.
; A = low species byte; C = sidecar with species bit replaced, move bits
; unchanged. Carry clear on success. Invalid -> A=0, carry set, C unchanged.
; HL, B and DE preserved. A/flags clobbered. No memory write.
EncodeCandidateSpeciesIdentity414A::
    ld a, c
    and MON_SIDECAR_RESERVED_MASK
    jr nz, .invalid
    ld a, h
    cp 2
    jr nc, .invalid
    ld a, l
    and a
    jr z, .invalid
    cp SPECIES_IDENTITY_LOW_LIMIT
    jr nc, .invalid
    ld a, c
    and MON_SIDECAR_MOVE_MASK
    ld c, a
    bit 0, h
    jr z, .done
    set MON_SIDECAR_SPECIES_BIT, c
.done
    ld a, l
    and a
    ret
.invalid
    xor a
    scf
    ret

; Current data gate: exactly existing registered species 1..SPECIES_IDENTITY_LEGACY_COUNT.
; Same input/output as DecodeCandidateSpeciesIdentity414A. Candidate high
; IDs and unregistered low IDs fail closed rather than alias existing data.
ResolveRegisteredSpeciesIdentity414A::
    call DecodeCandidateSpeciesIdentity414A
    ret c
    ld a, h
    and a
    jr nz, .invalid
    ld a, l
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc, .invalid
    and a
    ret
.invalid
    ld hl, 0
    scf
    ret

SpeciesIdentityCodecEnd414A::
ASSERT SpeciesIdentityCodecEnd414A - SpeciesIdentityCodecStart414A <= $100
