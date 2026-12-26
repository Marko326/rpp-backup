; REF-416O: shared far directory for all 65 staged Johto identities.
; This code and all metadata records are in BANK $76. Each row is exactly
; 20 bytes: identity word plus nine bank-local pointers.
StagedSpeciesDirectorySectionStart416O::

SpeciesDirectoryBase416O::
    xor a
    jr SpeciesDirectoryLookup416O
SpeciesDirectoryName416O::
    ld a,1
    jr SpeciesDirectoryLookup416O
SpeciesDirectoryNational416O::
    ld a,2
    jr SpeciesDirectoryLookup416O
SpeciesDirectoryEvolution416O::
    ld a,3
    jr SpeciesDirectoryLookup416O
SpeciesDirectoryCry416O::
    ld a,4
    jr SpeciesDirectoryLookup416O
SpeciesDirectoryNativeDex416O::
    ld a,6
    jr SpeciesDirectoryLookup416O
SpeciesDirectoryPalette416O::
    ld a,7
    jr SpeciesDirectoryLookup416O
SpeciesDirectoryNativeMoves416O::
    ld a,8

; A=pointer selector 0..8, DE=full 16-bit species identity.
; Return HL=pointer, E=$76, CY invalid. Do not return a legacy low-byte ID.
SpeciesDirectoryLookup416O::
    push af
    cp 9
    jr nc,.badPop
    call SpeciesDirectoryRow416O
    jr c,.badPop
    pop af
    add a,a
    ld c,a
    ld b,0
    inc hl ; skip identity word
    inc hl
    add hl,bc
    ld a,[hli]
    ld h,[hl]
    ld l,a
    ld a,h
    cp $40
    jr c,.bad
    cp $80
    jr nc,.bad
    ld e,BANK(StagedSpeciesDirectory416O)
    and a
    ret
.badPop
    pop af
.bad
    ld hl,0
    ld de,0
    scf
    ret

; DE=identity. Low-page identities are $00D1..$00F9 (209..249), followed
; by high-page identities $0101..$0118 (257..280), in National Dex order.
; Return HL=20-byte row; CY for every unplanned/corrupt identity.
SpeciesDirectoryRow416O::
    push de ; retain the exact 16-bit identity for the row integrity check
    ld a,d
    and a
    jr nz,.high
.low
    ld a,e
    sub SPECIES_IDENTITY_LEGACY_COUNT + 1
    cp JOHTO_LOW_COUNT_416O
    jr nc,.badPop
    jr .index
.high
    dec a ; D was nonzero; only page 1 is legal
    jr nz,.badPop
    ld a,e
    and a
    jr z,.badPop
    cp JOHTO_HIGH_COUNT_416O + 1
    jr nc,.badPop
    add a,JOHTO_LOW_COUNT_416O - 1
.index
    ; index * 20 = ((index * 5) * 4)
    ld l,a
    ld h,0
    ld e,a
    ld d,0
    add hl,de ; 2x
    add hl,hl ; 4x
    add hl,de ; 5x
    add hl,hl ; 10x
    add hl,hl ; 20x
    ld de,StagedSpeciesDirectory416O
    add hl,de
    pop de
    ld a,[hli]
    cp e
    jr nz,.bad
    ld a,[hl]
    cp d
    jr nz,.bad
    dec hl
    and a
    ret
.badPop
    pop de
.bad
    ld hl,0
    scf
    ret

ASSERT JOHTO_TOTAL_COUNT_416O == JOHTO_LOW_COUNT_416O + JOHTO_HIGH_COUNT_416O
ASSERT BANK(SpeciesDirectoryLookup416O) == $76

; Validate the entire native header before any read/copy of its fields.
; The directory already checks the pointer's start; the 28-byte extent
; must also remain within this ROMX bank. The index sentinel is zero.
SpeciesDirectoryNativeHeader416O::
    ld a,5
    call SpeciesDirectoryLookup416O
    ret c
    ld a,h
    cp $7f
    jr nz,.sentinel
    ld a,l
    cp $e5 ; $7fe4 is the last possible start of a 28-byte record
    jr nc,.bad
.sentinel
    ld a,[hl]
    and a
    ret z
.bad
    scf
    ret
ASSERT wMonHPicBank + 1 - wMonHeader == 28

; Public candidate adapter. DE=full identity, HL=wMonHeader on success,
; DE preserved, carry on invalid. No registration or storage authorization.
; Call from another ROM bank with callba; no input in A/BC/HL.
MaterializeJohtoHeader416O::
    push de
    call SpeciesDirectoryNativeHeader416O
    jr c,.bad
    ld de,wMonHeader
    ld bc,wMonHPicBank + 1 - wMonHeader
    call CopyData
    pop de
    ld hl,wMonHeader
    and a
    ret
.bad
    pop de
    ld hl,0
    scf
    ret

; DE=preview page 0..259. Return DE=full identity, A=shiny (0/1),
; carry on invalid. Facing is bit 0 of the original page.
ResolveJohtoPreviewPage416O::
    ld a,d
    and a
    jr z,.valid
    dec a
    jr nz,.bad
    ld a,e
    cp 4
    jr nc,.bad
.valid
    ld a,e
    and 2
    srl a
    ld c,a
    srl d
    rr e
    srl d
    rr e
    ld a,e
    cp JOHTO_LOW_COUNT_416O
    jr nc,.high
    add a,SPECIES_IDENTITY_LEGACY_COUNT + 1
    ld e,a
    ld d,0
    ld a,c
    and a
    ret
.high
    sub JOHTO_LOW_COUNT_416O - 1
    ld e,a
    ld d,1
    ld a,c
    and a
    ret
.bad
    ld de,0
    scf
    ret

; Same-bank read-only picture resolver. DE=identity, A=0 front/1 back.
; Return HL=compressed data, D=dimensions, E=picture bank, carry invalid.
; Far entry: the bank trampoline clobbers A, so select front here.
ResolveJohtoFrontPicture416U::
    xor a
ResolveJohtoPicture416O::
    cp 2
    jr nc,.bad
    push af
    call SpeciesDirectoryNativeHeader416O
    jr c,.badPop
    push hl
    ld bc,wMonHPicBank - wMonHeader
    add hl,bc
    ld a,[hl]
    cp $72
    jr z,.bankOK
    cp $74
    jr z,.bankOK
    cp $75
    jr nz,.badHeader
.bankOK
    ld e,a
    pop hl
    ld bc,wMonHSpriteDim - wMonHeader
    add hl,bc
    ld d,[hl]
    inc hl
    pop af
    and a
    jr z,.read
    inc hl
    inc hl
    ld d,$66
.read
    ld a,[hli]
    ld h,[hl]
    ld l,a
    ld a,h
    cp $40
    jr c,.bad
    cp $80
    jr nc,.bad
    and a
    ret
.badHeader
    pop hl
.badPop
    pop af
.bad
    ld hl,0
    ld de,0
    scf
    ret

; Shared runtime name/cry readers. All ROM pointers are consumed in $76;
; the caller receives only RAM pointer / waveform ID and carry.
CopyJohtoRuntimeName416R::
    call SpeciesDirectoryName416O
    ret c
    ld de,wcd6d
    ld b,NAME_LENGTH
.loop
    ld a,[hli]
    ld [de],a
    inc de
    dec b
    jr z,.done
    cp "@"
    jr nz,.loop
.pad
    ld [de],a
    inc de
    dec b
    jr nz,.pad
.done
    ld de,wcd6d
    and a
    ret

LoadJohtoRuntimeCry416R::
    call SpeciesDirectoryCry416O
    ret c
    ld a,[hli]
    ld e,a
    ld a,[hli]
    ld d,a
    ld a,[hli]
    ld [CryPitch],a
    ld a,[hli]
    ld [CryEcho],a
    ld a,[hli]
    ld [CryLength],a
    ld a,[hl]
    ld [CryLength + 1],a
    and a
    ret

ASSERT BANK(CopyJohtoRuntimeName416R) == BANK(SpeciesDirectoryLookup416O)
ASSERT BANK(LoadJohtoRuntimeCry416R) == BANK(SpeciesDirectoryLookup416O)

; DE packs page bit 0, destination side bit 1 and shiny bit 2 in D.
; Both 8-byte variants must be within the directory bank. No admission
; policy here: the live $77 route checks authorization before calling.
LoadJohtoDirectoryPalette416U::
    ld a,d
    cp 8
    jr nc,.bad
    push af
    and 1
    ld d,a
    push de
    call SpeciesDirectoryNativeHeader416O
    pop de
    jr c,.badPop
    call SpeciesDirectoryPalette416O
    jr c,.badPop
    ld a,h
    cp $7f
    jr nz,.select
    ld a,l
    cp $f1
    jr nc,.badPop
.select
    pop af
    ld e,a
    bit 2,a
    jr z,.side
    ld bc,8
    add hl,bc
.side
    ld a,e
    and 2
    srl a
    ld de,W2_BgPaletteData
    jr z,.target
    ld de,W2_BgPaletteData + 8
.target
    ld a,[rIE]
    push af
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld b,a
    ld a,2
    ld [rSVBK],a
    ld c,8
.copy
    ld a,[hli]
    ld [de],a
    inc de
    dec c
    jr nz,.copy
    ld a,1
    ld [W2_BgPaletteDataModified],a
    ld a,b
    ld [rSVBK],a
    pop af
    ld [rIE],a
    and a
    ret
.badPop
    pop af
.bad
    scf
    ret
