; TEST-only rendering and cry in the same bank as the directory.
; DE=page. All bank-local ROM pointers are consumed before returning.
PlayJohtoPreviewCry416Q::
    call ResolveJohtoPreviewPage416O
    call LoadJohtoRuntimeCry416R
    ret c
    ld a,[wSFXDontWait]
    push af
    xor a
    ld [wSFXDontWait],a
    callba PlayCry_
    call WaitForSoundToFinish
    pop af
    ld [wSFXDontWait],a
    ret

RenderJohtoPreview416O::
    push de
    xor a
    ld [H_AUTOBGTRANSFERENABLED],a
    ld [wSpriteFlipped],a
    call ClearScreen
    call LoadFontTilePatterns
    ld b,SET_PAL_GENERIC
    call RunPaletteCommand
    pop de
    push de
    call ResolveJohtoPreviewPage416O
    jp c,.badPic
    add a,a
    add a,a
    or d
    ld d,a
    call LoadJohtoDirectoryPalette416U
    jr c,.badPic
    pop de
    push de
    push de
    call ResolveJohtoPreviewPage416O
    ld h,d
    ld l,e
    pop de
    ld a,e
    and 1
    ld d,h
    ld e,l
    call ResolveJohtoPicture416O
    jr c,.badPic
    ld a,l
    ld [wSpriteInputPtr],a
    ld a,h
    ld [wSpriteInputPtr + 1],a
    callba LoadPreparedNativePicture416O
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
    coord hl,1,4
    ld de,.error
    call PlaceString
.labels
    coord hl,1,0
    ld de,.title
    call PlaceString
    pop de
    push de
    call ResolveJohtoPreviewPage416O
    call CopyJohtoRuntimeName416R
    jr c,.id
    coord hl,9,2
    call PlaceString
.id
    coord hl,9,4
    ld de,.idText
    call PlaceString
    pop de
    push de
    call ResolveJohtoPreviewPage416O
    coord hl,13,4
    call PrintJohtoPreviewWord416O
    coord hl,9,6
    ld de,.dexText
    call PlaceString
    pop de
    push de
    call ResolveJohtoPreviewPage416O
    call SpeciesDirectoryNational416O
    jr c,.facing
    ld a,[hli]
    ld e,a
    ld d,[hl]
    coord hl,13,6
    call PrintJohtoPreviewWord416O
.facing
    pop de
    push de
    ld a,e
    and 3
    add a,a
    ld c,a
    ld b,0
    ld hl,.faces
    add hl,bc
    ld a,[hli]
    ld d,[hl]
    ld e,a
    coord hl,8,8
    call PlaceString
    pop de
    push de
    push de
    call ResolveJohtoPreviewPage416O
    call SpeciesDirectoryNativeDex416O
    pop bc
    jr c,.help
    ; Skip bounded category and 4 metric bytes to the two page pointers.
    push bc
    ld b,11
.category
    ld a,[hli]
    cp "@"
    jr z,.categoryOK
    dec b
    jr nz,.category
    pop bc
    jr .help
.categoryOK
    pop bc
    ld a,c
    and 1
    ld bc,4
    add hl,bc
    jr z,.dexPage
    inc hl
    inc hl
.dexPage
    ld a,[hli]
    ld d,[hl]
    ld e,a
    ; Original pages may have four lines. Use the existing single-row
    ; PlaceString flag and restore it before drawing the help rows.
    ldh a,[hFlags_0xFFF6]
    push af
    or 4
    ldh [hFlags_0xFFF6],a
    coord hl,1,10
    call PlaceString
    pop af
    ldh [hFlags_0xFFF6],a
.help
    pop de
    jpba DrawJohtoPreviewHelp416U
.title: db "Johto preview@"
.idText: db "ID@"
.dexText: db "Dex@"
.faces: dw .front,.back,.shinyFront,.shinyBack
.front: db "Normal Front@"
.back: db "Normal Back@"
.shinyFront: db "Shiny Front@"
.shinyBack: db "Shiny Back@"
.error: db "Pic err@"

PrintJohtoPreviewWord416O::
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

ASSERT BANK(RenderJohtoPreview416O) == BANK(SpeciesDirectoryLookup416O)
ASSERT BANK(PlayJohtoPreviewCry416Q) == BANK(SpeciesDirectoryLookup416O)
