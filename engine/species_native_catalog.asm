; REF-416B: native-layout metadata for staged low/high-page identities.
; No legacy low-byte identity or native gameplay registration is returned.
; DE=complete identity. HL=bank-local pointer, E=bank, CY=invalid.
StagedSpeciesNativeHeaderLocation414K::
    xor a
    jr ResolveStagedNativeCatalog414K
StagedSpeciesNativeDexLocation414K::
    ld a,1
    jr ResolveStagedNativeCatalog414K
StagedSpeciesPaletteLocation414K::
    ld a,2
    jr ResolveStagedNativeCatalog414K
StagedSpeciesNativeMovesLocation414K::
    ld a,3
ResolveStagedNativeCatalog414K::
    cp 4
    jr nc,.bad
    ld c,a
    ld a,d
    and a
    jr z,.low
    cp 1
    jr nz,.bad
    ld a,e
    sub LOW(STAGED_SNUBBULL_414J)
    cp STAGED_SPECIES_COUNT_414J
    jr nc,.bad
    ld hl,StagedSnubbullNativeRow414K
    jr .offset
.low
    ld a,e
    sub SPECIES_IDENTITY_LEGACY_COUNT + 1
    cp SPECIES_IDENTITY_NATIVE_LOW_COUNT
    jr nc,.bad
    ld hl,StagedLowNativeRows416B
.offset
    ; Up to 41 low-page rows: 8-byte offsets need nine bits.
    add a,a
    add a,a
    add a,a
    ld e,a
    ld d,0
    rl d
    add hl,de
    ld b,0
    add hl,bc
    add hl,bc
    ld a,[hli]
    ld h,[hl]
    ld l,a
    ; A missing/unlinked row must not read ROM0 as a native record.
    ld a,h
    cp $40
    jr c,.bad
    cp $80
    jr nc,.bad
    ld de,BANK(StagedSnubbullNativeRow414K)
    and a
    ret
.bad
    ld hl,0
    ld de,0
    scf
    ret

StagedSnubbullNativeRow414K::
    dw StagedSnubbullNativeHeader414K,StagedSnubbullNativeDex414K
    dw StagedSnubbullPalette414K,StagedSnubbullNativeMoves414K
StagedGranbullNativeRow414K::
    dw StagedGranbullNativeHeader414K,StagedGranbullNativeDex414K
    dw StagedGranbullPalette414K,StagedGranbullNativeMoves414K
StagedNativeRowsEnd415N::
ASSERT STAGED_GRANBULL_414J == STAGED_SNUBBULL_414J + 1
ASSERT STAGED_SPECIES_COUNT_414J <= 32 ; high-page planned population fits
ASSERT SPECIES_IDENTITY_NATIVE_LOW_COUNT <= 41
ASSERT StagedGranbullNativeRow414K - StagedSnubbullNativeRow414K == 8
ASSERT StagedNativeRowsEnd415N - StagedSnubbullNativeRow414K == STAGED_SPECIES_COUNT_414J * 8

StagedLowNativeRows416B::
    dw StagedChikoritaNativeHeader416B,StagedChikoritaNativeDex416B
    dw StagedChikoritaPalette416B,StagedChikoritaNativeMoves416B
StagedLowNativeRowsEnd416B::
ASSERT StagedLowNativeRowsEnd416B - StagedLowNativeRows416B == SPECIES_IDENTITY_NATIVE_LOW_COUNT * 8
ASSERT BANK(StagedLowNativeRows416B) == BANK(StagedSnubbullNativeRow414K)

; Native picture locator: DE=full identity; E=bank, D=dimensions, HL=pic.
; Return carries invalid. It never reads or writes wcf91 or wMonHeader.
StagedSpeciesFrontLocation414K::
    call ResolveNativePictureHeader416B
    ret c
    ld bc,wMonHSpriteDim - wMonHeader
    add hl,bc
    ld d,[hl]
    inc hl
    ld a,[hli]
    ld h,[hl]
    ld l,a
    and a
    ret
StagedSpeciesBackLocation414K::
    call ResolveNativePictureHeader416B
    ret c
    ld bc,wMonHBackSprite - wMonHeader
    add hl,bc
    ld d,$66 ; native back pictures are exactly 6x6 tiles
    ld a,[hli]
    ld h,[hl]
    ld l,a
    and a
    ret

; The native header itself remains in the catalog bank; its picture bank
; is independent. Read the stored bank, not the descriptor bank.
ResolveNativePictureHeader416B::
    call StagedSpeciesNativeHeaderLocation414K
    ret c
    push hl
    ld bc,wMonHPicBank - wMonHeader
    add hl,bc
    ld e,[hl]
    pop hl
    and a
    ret

; Shared resolved native picture upload. HL=compressed pointer, E=ROM
; bank, D=dimensions. Callers validate identity and set facing themselves.
; Preserve dimensions across stock decompression (DE may be clobbered).
LoadResolvedNativePicture415S::
    ld a,l
    ld [wSpriteInputPtr],a
    ld a,h
    ld [wSpriteInputPtr + 1],a
LoadPreparedNativePicture416O::
    push de
    ld a,e
    call UncompressSpriteData
    pop de
    ld a,d
    ld c,a
    ld de,vFrontPic
    jp LoadUncompressedSpriteData
ASSERT BANK(LoadResolvedNativePicture415S) == BANK(LoadInitialWildFront415F)
ASSERT BANK(LoadResolvedNativePicture415S) == BANK(RedrawCurrentEnemyBattlePic414Q)
ASSERT BANK(LoadResolvedNativePicture415S) == BANK(ShowHighCaptureDex415H)

INCLUDE "data/species_native_catalog.asm"

IF DEF(BATTLE_TEST_BUILD)
; TEST-only preview. Called instead of the ordinary SELECT handler; no
; extra bytes in the tight legacy menu bank and no production input changes.
; Carry set means caller must rebuild the entire original Pokedex list.
StagedDexSelectShortcut414K::
    ldh a,[hJoyHeld]
    and SELECT | START
    cp SELECT | START
    jr z,.preview
    and a ; ordinary SELECT is handled by the live full-width list
    ret
.preview
    ; Hold exclusive picture-tile ownership across BOTH preview subpages,
    ; including redraw, cry playback, transitions and final screen clear.
    ld a,[hTilesetType]
    push af
    ld a,1
    ld [wStagedPreviewOwnsVram414R],a
    xor a
    ld [hTilesetType],a
    callba ShowJohtoPreview416O
    jr nc,.previewDone
    call ShowStagedDexPreview414K
.previewDone
    pop af
    ld [hTilesetType],a
    xor a
    ld [wStagedPreviewOwnsVram414R],a
    scf
    ret

; E is a 0..11 page: three species, front/back, normal/shiny palettes.
; Retain page only on the stack, no new WRAM or save state.
ShowStagedDexPreview414K::
    ld a,[wSpriteFlipped]
    push af
    ld de,0 ; full page word: ResolveStagedPreviewPage414L rejects a nonzero D
.page
    push de
    call RenderStagedDexPreview414K
    call StagedDexWaitRelease414K
.read
    call DelayFrame
    call Joypad
    ldh a,[hJoyPressed]
    and A_BUTTON | B_BUTTON | SELECT | D_LEFT | D_RIGHT
    jr z,.read
    pop de
    bit 1,a
    jr nz,.exit
    bit 0,a
    jr nz,.cry
    bit 2,a
    jr nz,.create
    bit 5,a
    jr z,.right
    dec e
    ld a,e
    cp $ff
    jr nz,.page
    ld e,11
    jr .page
.right
    inc e
    ld a,e
    cp 12
    jr c,.page
    ld e,0
    jr .page
.create
    ; All preview identities can build a scratch record; no roster writes.
    push de
    call ShowStagedCreationTest414P
    pop de
    jr .page
.cry
    push de
    call StagedPreviewPageIdentity414K
    call LoadStagedSpeciesCryParams414J
    jr c,.cryDone
    ld a,[wSFXDontWait]
    push af
    xor a
    ld [wSFXDontWait],a
    callba PlayCry_
    call WaitForSoundToFinish
    pop af
    ld [wSFXDontWait],a
.cryDone
    ; Cry playback does not change the picture. Keep the page on the stack
    ; and return to input instead of blanking/reloading the screen.
    call StagedDexWaitRelease414K
    jr .read
.exit
    call StagedDexWaitRelease414K
    call GBPalWhiteOut
    call ClearScreen
    pop af
    ld [wSpriteFlipped],a
    ret

StagedDexWaitRelease414K::
    call DelayFrame
    call Joypad
    ldh a,[hJoyHeld]
    and a
    jr nz,StagedDexWaitRelease414K
    ret

StagedPreviewPageIdentity414K::
    ; Creation preview passes packed DVs in BC; preserve them.
    push bc
    call ResolveStagedPreviewPage414L
    pop bc
    ret

RenderStagedDexPreview414K::
ASSERT BANK(LoadResolvedNativePicture415S) == BANK(RenderStagedDexPreview414K)
    push de
    ; Do not force white on every page refresh. Keep the old frame visible
    ; while rebuilding the tilemap with automatic BG transfers disabled.
    xor a
    ld [H_AUTOBGTRANSFERENABLED],a
    ld [wSpriteFlipped],a
    call ClearScreen
    call LoadFontTilePatterns
    ld b,SET_PAL_GENERIC
    call RunPaletteCommand
    pop de
    push de
    call ResolveStagedPreviewPage414L
    jp c,.badPic
    ; ResolveStagedPreviewPage returns the full identity and shiny selector.
    push de
    call LoadStagedSpeciesPalette414L
    pop de
    jp c,.badPic
    call MaterializeStagedSpeciesHeader414L
    jp c,.badPic
    ; Keep the page separately: bit 0 is facing.
    pop de
    push de
    call StagedPreviewPageIdentity414K
    ld h,d
    ld l,e
    pop de
    bit 0,e
    push de
    ld d,h
    ld e,l
    jr nz,.back
    call StagedSpeciesFrontLocation414K
    jr .picReady
.back
    call StagedSpeciesBackLocation414K
.picReady
    jp c,.badPic
    ; Directly consume the full-identity pic pointer; no legacy picture lookup.
    call LoadResolvedNativePicture415S
    coord hl,1,2
    xor a
    ld b,7
.column
    push bc
    push hl
    ld c,7
.row
    ld [hli],a
    dec hl
    ld de,SCREEN_WIDTH
    add hl,de
    inc a
    dec c
    jr nz,.row
    pop hl
    inc hl
    pop bc
    dec b
    jr nz,.column
    jr .labels
.badPic
    ; A rejected pointer/page should be visible, not silently blank.
    coord hl,1,4
    ld de,.badPicText
    call PlaceString
.labels
    coord hl,1,0
    ld de,.title
    call PlaceString
    pop de
    push de
    call StagedPreviewPageIdentity414K
    call StagedSpeciesNameLocation414J
    jr c,.skipName
    ld d,h
    ld e,l
    coord hl,9,2
    call PlaceString
.skipName
    coord hl,9,4
    ld de,.idText
    call PlaceString
    pop de
    push de
    call StagedPreviewPageIdentity414K
    coord hl,13,4
    call PrintStagedPreviewWord414K
    coord hl,9,6
    ld de,.dexText
    call PlaceString
    pop de
    push de
    call StagedPreviewPageIdentity414K
    call SpeciesToNationalDex414S
    ld d,h
    ld e,l
    coord hl,13,6
    call PrintStagedPreviewWord414K
    pop de
    push de
    call ResolveStagedPreviewPage414L
    and a
    pop de
    push de
    jr nz,.shinyFacing
    ld a,e
    and 1
    ld de,.frontText
    jr z,.printFacing
    ld de,.backText
    jr .printFacing
.shinyFacing
    ld a,e
    and 1
    ld de,.shinyFrontText
    jr z,.printFacing
    ld de,.shinyBackText
.printFacing
    coord hl,8,8
    call PlaceString
    pop de
    push de
    call StagedPreviewPageIdentity414K
    pop bc
    push bc
    ld a,c
    and 1
    call NativeCaptureDexPage415H
    jr c,.skipDex
    coord hl,1,10
    call PlaceString
.skipDex
    pop de
    push de
    coord hl,1,16
    ld de,.help1
    call PlaceString
    pop de
    ld de,.help2
    coord hl,1,17
    call PlaceString
    ld a,1
    ld [H_AUTOBGTRANSFERENABLED],a
    call Delay3
    jp GBPalNormal
.title: db "Species preview@"
.idText: db "ID@"
.dexText: db "Dex@"
.frontText: db "Normal Front@"
.backText: db "Normal Back@"
.shinyFrontText: db "Shiny Front@"
.shinyBackText: db "Shiny Back@"
.help1: db "Left/Right: Page@"
.help2: db "A:Cry SEL:Mon B:End@"
.badPicText: db "Pic err@"

; DE=16-bit number, HL=tilemap destination. Use the existing PrintNumber
; big-endian stack-word ABI (414I), without allocating WRAM.
PrintStagedPreviewWord414K::
    ld b,h
    ld c,l
    ld a,d
    ld d,e
    ld e,a
    push de
    ld hl,sp + 0
    ld d,h
    ld e,l
    ld h,b
    ld l,c
    lb bc,2,3
    call PrintNumber
    pop de
    ret
ENDC
