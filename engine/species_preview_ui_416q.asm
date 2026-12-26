; REF-416Q: TEST navigation in $73, independent of the metadata bank.
; The two far calls pass only DE (page); flags and A/BC/HL are scratch.
; SELECT still returns to the existing three-species preview.
ShowJohtoPreview416O::
    ld a,[wSpriteFlipped]
    push af
    ld de,0
.page
    push de
    callba RenderJohtoPreview416O
    call WaitJohtoPreviewRelease416O
.read
    call DelayFrame
    call Joypad
    ldh a,[hJoyPressed]
    and A_BUTTON | B_BUTTON | SELECT | START | D_LEFT | D_RIGHT | D_UP | D_DOWN
    jr z,.read
    pop de
    bit 1,a
    jp nz,.exit
    bit 2,a
    jp nz,.oldPreview
    bit 3,a
    jp nz,.create
    bit 0,a
    jr nz,.cry
    bit 6,a
    jr nz,.previousSpecies
    bit 7,a
    jr nz,.nextSpecies
    bit 5,a
    jr z,.right
    ld a,d
    or e
    jr nz,.leftDec
    ld de,260
.leftDec
    dec de
    jr .page
.right
    inc de
    ld a,d
    cp 1
    jr nz,.page
    ld a,e
    cp 4
    jr c,.page
    ld de,0
    jr .page
.previousSpecies
    ld a,d
    and a
    jr nz,.subtractFour
    ld a,e
    cp 4
    jr nc,.subtractFour
    ld d,1 ; page 256..259, preserve facing and shiny bits
    jr .page
.subtractFour
    dec de
    dec de
    dec de
    dec de
    jr .page
.nextSpecies
    inc de
    inc de
    inc de
    inc de
    ld a,d
    cp 1
    jr nz,.page
    ld a,e
    cp 4
    jr c,.page
    ld d,0
    sub 4
    ld e,a
    jr .page
.cry
    push de
    callba PlayJohtoPreviewCry416Q
    call WaitJohtoPreviewRelease416O
    jp .read
.create
    push de
    callba ShowJohtoCreationTest416R
    pop de
    jp .page
.oldPreview
    ld a,1
    jr .finish
.exit
    xor a
.finish
    push af
    call WaitJohtoPreviewRelease416O
    call GBPalWhiteOut
    call ClearScreen
    pop bc
    pop af
    ld [wSpriteFlipped],a
    ld a,b
    and a
    ret z
    scf
    ret

WaitJohtoPreviewRelease416O::
    call DelayFrame
    call Joypad
    ldh a,[hJoyHeld]
    and a
    jr nz,WaitJohtoPreviewRelease416O
    ret


ASSERT BANK(ShowJohtoPreview416O) == $73
ASSERT BANK(RenderJohtoPreview416O) == $76
ASSERT BANK(PlayJohtoPreviewCry416Q) == $76
ASSERT BANK(DelayFrame) == 0
ASSERT BANK(Joypad) == 0
ASSERT BANK(GBPalWhiteOut) == 0
ASSERT BANK(ClearScreen) == 0

ASSERT BANK(ShowJohtoCreationTest416R) == $77
