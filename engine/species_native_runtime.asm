; REF-414L: native runtime adapters for staged low/high-page identities.
; These APIs are deliberately explicit and do not replace legacy 8-bit
; GetMonHeader / wcf91 consumers. Caller must retain the full identity DE.
; Same-bank CALL only; bank $70. No high-page gameplay registration.

; DE = complete identity (staged 209/$101/$102 currently).
; Materialize the native 28-byte header into wMonHeader.
; Return HL = wMonHeader, DE preserved, CY invalid.
; wMonHIndex is intentionally zero (invalid legacy index); callers MUST use
; the retained full identity and must not route this header through a legacy
; low-byte species consumer.
MaterializeStagedSpeciesHeader414L::
    push de
    call ResolveValidNativeHeader415U
    jr c,.bad
    ld a,e
    ld de,wMonHeader
    ld bc,wMonHPicBank + 1 - wMonHeader
    call FarCopyData
    pop de
    ld hl,wMonHeader
    and a
    ret
.bad
    pop de
    ld hl,0
    scf
    ret

; Single read-only validation of native catalog rows. The legacy index
; sentinel MUST be zero. On success HL=header, E=bank; CY on failure.
ResolveValidNativeHeader415U::
    call StagedSpeciesNativeHeaderLocation414K
    ret c
    ld a,[hl]
    and a
    ret z
    scf
    ret

; Callers that only validate a candidate must retain its full identity.
ValidateNativeHeader415U::
    push de
    call ResolveValidNativeHeader415U
    pop de
    ret

; HL = full identity from an already authorized roster reader.
; A=0 legacy, A=1 native; CY invalid. Preserve BC/DE/HL on success.
; This is data classification, NOT a registration or storage gate.
ClassifySelectedSpecies416F::
    ld a,h
    and a
    jr nz,.native
    ld a,l
    and a
    jr z,.bad
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.native
    xor a
    ret
.native
    push bc
    push de
    push hl
    ld d,h
    ld e,l
    call ValidateNativeHeader415U
    pop hl
    pop de
    pop bc
    jr c,.bad
    ld a,1
    and a
    ret
.bad
    ld hl,0
    scf
    ret

; DE = complete identity, A = 0 normal / 1 shiny.
; Preview and first-capture Dex use the existing battle full-color copier.
; Preserve full identity DE; invalid input must not touch palette RAM.
LoadStagedSpeciesPalette414L::
    push de
    call ResolveStagedSpeciesPalette415R
    jr c,.done
    ld e,0
    call CopyBattlePalette414Q
.done
    pop de
    ret

; Shared native palette locator. A=0/1, DE=full identity.
; HL=bank-local eight-byte record, CY invalid. DE/BC scratch.
; Regional descriptors store only the middle two colors and deliberately
; retain their own resolver/copy policy (not interchangeable records).
ResolveStagedSpeciesPalette415R::
    cp 2
    jr nc,.bad
    push af
    call StagedSpeciesPaletteLocation414K
    jr c,.badPop
    pop af
    and a
    ret z
    ld bc,8
    add hl,bc
    and a
    ret
.badPop
    pop af
.bad
    scf
    ret

; DE = preview page 0..11:
;   bit 1 selects Snubbull/Granbull; bit 0 selects front/back;
;   bit 2 selects normal/shiny palette on pages 0..7.
;   Pages 8..11 select Chikorita, bit 0 facing and bit 1 shiny.
;   Return DE = full identity,
;   A = shiny selector. Invalid page is rejected.
ResolveStagedPreviewPage414L::
    ld a,d
    and a
    jr nz,.bad
    ld a,e
    cp 12
    jr nc,.bad
    cp 8
    jr nc,.low
    push de
    and 2
    srl a
    inc a
    ld e,a
    ld d,1
    pop bc
    ld a,c
    and 4
    srl a
    srl a
    and a
    ret
.low
    and 2
    srl a
    ld de,SPECIES_IDENTITY_LEGACY_COUNT + 1
    and a
    ret
.bad
    ld de,0
    scf
    ret

SpeciesNativeRuntimeEnd414L::
ASSERT SpeciesNativeRuntimeEnd414L - MaterializeStagedSpeciesHeader414L <= $100

ASSERT BANK(LoadStagedSpeciesPalette414L) == BANK(CopyBattlePalette414Q)
