; REF-414L: native runtime adapters for staged high-page identities.
; These APIs are deliberately explicit and do not replace legacy 8-bit
; GetMonHeader / wcf91 consumers. Caller must retain the full identity DE.
; Same-bank CALL only; bank $70. No high-page gameplay registration.

; DE = complete identity ($101/$102 currently).
; Materialize the native 28-byte header into wMonHeader.
; Return HL = wMonHeader, DE preserved, CY invalid.
; wMonHIndex is intentionally zero (invalid legacy index); callers MUST use
; the retained full identity and must not route this header through a legacy
; low-byte species consumer.
MaterializeStagedSpeciesHeader414L::
    push de
    call StagedSpeciesNativeHeaderLocation414K
    jr c,.bad
    ; The catalog's native header is a full 28-byte runtime-compatible row.
    ; Verify its legacy index byte is the deliberate invalid sentinel before
    ; copying; never let a malformed high-page row alias a low species.
    ld a,[hl]
    and a
    jr nz,.bad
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

; DE = complete identity, A = 0 normal / 1 shiny.
; Copy the selected four-color RGB555 palette into BG palette slot 0.
; The first and last colors are copied too (unlike regional-form overrides),
; so this routine is independent of whichever generic palette ran before it.
; Preserve DE. Invalid identity or selector returns CY without touching WRAM.
LoadStagedSpeciesPalette414L::
    cp 2
    jr nc,.bad
    push de
    push af
    call StagedSpeciesPaletteLocation414K
    jr c,.badPop
    pop af
    and a
    jr z,.copy
    ld bc,8
    add hl,bc
.copy
    ; Palette source remains in ROM bank $70. W2 palette data is in WRAM bank 2.
    ; Save interrupt mask on the original stack, then mask interrupts.
    ; No calls, pushes or pops while bank 2 is selected: the stack may
    ; reside in banked WRAM. Restore SVBK before restoring IE.
    ld a,[rIE]
    push af
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld b,a
    ld a,2
    ld [rSVBK],a
    ld de,W2_BgPaletteData ; BG palette 0, all four RGB555 colors
    ld c,8
.copyByte
    ld a,[hli]
    ld [de],a
    inc de
    dec c
    jr nz,.copyByte
    ld a,1
    ld [W2_BgPaletteDataModified],a
    ld a,b
    ld [rSVBK],a
    pop af
    ld [rIE],a
    pop de
    and a
    ret
.badPop
    pop af
    pop de
.bad
    scf
    ret

; DE = preview page 0..7:
;   bit 1 selects Snubbull/Granbull; bit 0 selects front/back;
;   bit 2 selects normal/shiny palette. Return DE = full identity,
;   A = shiny selector. Invalid page is rejected.
ResolveStagedPreviewPage414L::
    ld a,d
    and a
    jr nz,.bad
    ld a,e
    cp 8
    jr nc,.bad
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
.bad
    ld de,0
    scf
    ret

SpeciesNativeRuntimeEnd414L::
ASSERT SpeciesNativeRuntimeEnd414L - MaterializeStagedSpeciesHeader414L <= $100
