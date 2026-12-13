; REF-414K: native-layout metadata for the two staged high-page identities.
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
    cp 1
    jr nz,.bad
    ld hl,StagedSnubbullNativeRow414K
    ld a,e
    cp LOW(STAGED_SNUBBULL_414J)
    jr z,.found
    ld hl,StagedGranbullNativeRow414K
    cp LOW(STAGED_GRANBULL_414J)
    jr nz,.bad
.found
    ld b,0
    add hl,bc
    add hl,bc
    ld a,[hli]
    ld h,[hl]
    ld l,a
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

; Native picture locator: DE=full identity; E=bank, D=dimensions, HL=pic.
; Return carries invalid. It never reads or writes wcf91 or wMonHeader.
StagedSpeciesFrontLocation414K::
    call StagedSpeciesNativeHeaderLocation414K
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
    call StagedSpeciesNativeHeaderLocation414K
    ret c
    ld bc,wMonHBackSprite - wMonHeader
    add hl,bc
    ld d,$66 ; both native back pictures are exactly 6x6 tiles
    ld a,[hli]
    ld h,[hl]
    ld l,a
    and a
    ret

INCLUDE "data/species_native_catalog_414k.asm"

IF DEF(BATTLE_TEST_BUILD)
; TEST-only preview. Called instead of the ordinary SELECT handler; no
; extra bytes in the tight legacy menu bank and no production input changes.
; Carry set means caller must rebuild the entire original Pokedex list.
StagedDexSelectShortcut414K::
    ldh a,[hJoyHeld]
    and SELECT | START
    cp SELECT | START
    jr z,.preview
    call NationalDexSelectedLegacy414S
    ld a,e
    ld [wd11e],a
    call LegacyDexSeenTest414H
    ld a,e
    and a
    ret z
    ld a,[wd11e]
    call PlayCry
    and a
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
    call ShowStagedDexPreview414K
    pop af
    ld [hTilesetType],a
    xor a
    ld [wStagedPreviewOwnsVram414R],a
    scf
    ret

; E is a 0..7 page: two species, front/back, normal/shiny palettes.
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
    jr .wrap
.right
    inc e
.wrap
    ld a,e
    and 7
    ld e,a
    jr .page
.create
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
    ; Page bit 1 selects the species; bit 0 is facing and bit 2 is palette.
    ld a,e
    and 2
    srl a
    inc a
    ld e,a
    ld d,1
    ret

RenderStagedDexPreview414K::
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
    ; Keep the page separately: bit 0 is facing, bit 2 is shiny.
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
    ld a,l
    ld [wSpriteInputPtr],a
    ld a,h
    ld [wSpriteInputPtr + 1],a
    push de
    ld a,e
    call UncompressSpriteData
    pop de
    ld a,d
    ld c,a
    ld de,vFrontPic
    call LoadUncompressedSpriteData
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
    ld h,d
    ld l,e
    call SpeciesToDenseOrdinal414C
    ld d,h
    ld e,l
    coord hl,13,6
    call PrintStagedPreviewWord414K
    pop de
    push de
    ld a,e
    and 4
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
    call StagedSpeciesNativeDexLocation414K
    jr c,.skipDex
    ; Fixed staged category string "Fairy@" (6), height (2), weight (2).
    ld bc,10
    add hl,bc
    pop de
    push de
    bit 0,e
    jr z,.textPointer
    inc hl
    inc hl
.textPointer
    ld a,[hli]
    ld d,[hl]
    ld e,a
    coord hl,1,10
    call PlaceString
.skipDex
    pop de
    coord hl,1,16
    ld de,.help1
    call PlaceString
    coord hl,1,17
    ld de,.help2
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
