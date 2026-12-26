; REF-415H: first-owned native capture disclosure, same stock Dex frame.
; The stock capture renderer is also used by the registered native list (415X).
; This is a one-species, two-description-page view; no TEST preview controls.
CapturedHighIdentity415H::
    ld a,[wCapturedMonSpecies]
    ld e,a
    ld d,1
    ret

; DE=full native identity. Return HL at height/weight fields following a
; nonempty category of at most ten characters. Never scan into other records.
NativeCaptureDexMetrics415H::
    call StagedSpeciesNativeDexLocation414K
    ret c
    ld a,[hl]
    cp "@"
    jr z,.bad
    ld b,11
.scan
    ld a,[hli]
    cp "@"
    jr z,.valid
    dec b
    jr nz,.scan
.bad
    scf
    ret
.valid
    and a
    ret

; A=0/1 description page; DE=full identity. Native record stores two
; bank-local little-endian pointers after height (2) and weight (2).
NativeCaptureDexPage415H::
    cp 2
    jr nc,.bad
    push af
    call NativeCaptureDexMetrics415H
    jr c,.badPop
    ld bc,4
    add hl,bc
    pop af
    and a
    jr z,.read
    inc hl
    inc hl
.read
    ld a,[hli]
    ld d,[hl]
    ld e,a
    ld a,d
    cp $40
    jr c,.bad
    cp $80
    jr nc,.bad
    and a
    ret
.badPop
    pop af
.bad
    scf
    ret

ShowHighCaptureDex415H::
    call CapturedHighIdentity415H
    jr ShowNativeDexView415X

; DE=complete native identity from the actual list. Registration + Seen are
; independently checked; a native view must not mutate battle capture state.
ShowHighRegisteredDex415X::
    ld a,d
    cp 1
    ret nz
    push de
    call RegisteredSpeciesToNationalRow415P
    pop de
    ret c
    ld h,d
    ld l,e
    call ReadNationalDexStatus415V
    ret c
    bit 0,e
    ret z
    ld d,h
    ld e,l
    set 7,d ; private view-mode bit; masked before any identity lookup
ShowNativeDexView415X::
    call WriteNativeDexView415Y
    ; Resolve both pages before changing the screen. A catalog failure must
    ; never fall back to the colliding low species' Dex record.
    call ReadNativeDexViewIdentity415X
    xor a
    call NativeCaptureDexPage415H
    ret c
    call ReadNativeDexViewIdentity415X
    ld a,1
    call NativeCaptureDexPage415H
    ret c
    ld a,[hTilesetType]
    push af
    ld a,[wSpriteFlipped]
    push af
    call GBPalWhiteOutWithDelay3
    call ClearScreen
    call ClearSprites
    call UpdateSprites
    callba LoadPokedexTilePatterns
    ld hl,wd72c
    set 1,[hl]
    ld e,0 ; external single-entry session, not internal Info navigation
    callba PokedexData_BeginSessionVolume
    xor a
    ld [hTilesetType],a
    ld [H_AUTOBGTRANSFERENABLED],a
    ; Reuse the exact stock frame palette mapping without DeterminePaletteID.
    ; D=0 is a temporary valid palette index, replaced by the native palette
    ; while still white. No low species identity is supplied or looked up.
    ld d,0
    callba SetPal_PokedexFrame415H
    callba DrawPokedexDataFrame415W

    call ReadNativeDexViewIdentity415X
    call GetStagedSpeciesName414P
    jp c,.exit
    coord hl,9,2
    call PlaceString
    call ReadNativeDexViewIdentity415X
    call StagedSpeciesNativeDexLocation414K
    jp c,.exit
    ld d,h
    ld e,l
    coord hl,9,4
    call PlaceString
    call ReadNativeDexViewIdentity415X
    call LocateSpeciesNationalNumber414S
    jp c,.exit
    ld d,h
    ld e,l
    coord hl,2,8
    ld a,"№"
    ld [hli],a
    ld a,"⠄"
    ld [hli],a
    lb bc,LEADING_ZEROES | 2,3
    call PrintNumber
    call NativeDexViewOwned415X
    jr z,.metricsDone
    call PrintHighCaptureMetrics415H
    jp c,.exit
.metricsDone

    ; Same flipped front orientation and tilemap placement as external Dex.
    ld a,1
    ld [wSpriteFlipped],a
    call ReadNativeDexViewIdentity415X
    call StagedSpeciesFrontLocation414K
    jp c,.exit
    call LoadResolvedNativePicture415S
    xor a
    ld [hStartTileID],a
    coord hl,1,1
    predef CopyUncompressedPicToTilemap
    call ReadNativeDexViewIdentity415X
    xor a ; Dex shows normal reference coloring
    call LoadStagedSpeciesPalette414L
    jp c,.exit
    call NativeDexViewOwned415X
    jr z,.descriptionDone
    xor a
    call DrawHighCaptureDescription415H
    jp c,.exit
.descriptionDone
    ld a,1
    ld [H_AUTOBGTRANSFERENABLED],a
    call Delay3
    call GBPalNormal
    call ReadNativeDexViewIdentity415X
    ld a,e
    call PlayHighBattleCry414P
    ; Reset the shared HRAM alias only after picture/number/cry work.
    xor a
    ld [hDownArrowBlinkActive],a
    call NativeDexViewOwned415X
    jp z,.waitUnowned
    ld a,"▼"
    Coorda 18,16
    call WaitHighCaptureDexRelease415H
    call NativeDexViewBrowse415X
    jr nz,.browseFirstPage
    call ManualTextScroll ; preserve capture one-shot behavior
    jr .secondPage
.browseFirstPage
    call NativeDexBrowseInput415Y
    jp c,.exit
    jr z,.browseFirstPage
.secondPage
    coord hl,1,10
    lb bc,7,18
    call ClearScreenArea
    ld a,1
    call DrawHighCaptureDescription415H
    jr c,.exit
    call Delay3
    call WaitHighCaptureDexRelease415H
    call NativeDexViewBrowse415X
    jr z,.waitExit ; capture stays one-shot
.browseSecondPage
    call NativeDexBrowseInput415Y
    jp c,.exit
    jr z,.browseSecondPage
    ; A toggles the owned description pages, as in the legacy Info viewer.
    coord hl,1,10
    lb bc,7,18
    call ClearScreenArea
    xor a
    call DrawHighCaptureDescription415H
    jp c,.exit
    ld a,"▼"
    Coorda 18,16
    call Delay3
    call WaitHighCaptureDexRelease415H
    jp .browseFirstPage
.waitUnowned
    call WaitHighCaptureDexRelease415H
    call NativeDexViewBrowse415X
    jr z,.waitExit
.browseUnowned
    call NativeDexBrowseInput415Y
    jr nc,.browseUnowned ; no description page to toggle
    jr .exit
.waitExit
    call JoypadLowSensitivity
    ld a,[hJoy5]
    and A_BUTTON | B_BUTTON
    jr z,.waitExit
.exit
    pop af
    ld [wSpriteFlipped],a
    pop af
    ld [hTilesetType],a
    jpba PokedexData_EndSession

WaitHighCaptureDexRelease415H::
    call DelayFrame
    call Joypad
    ldh a,[hJoyHeld]
    and A_BUTTON | B_BUTTON
    jr nz,WaitHighCaptureDexRelease415H
    ret

DrawHighCaptureDescription415H::
    push af
    call ReadNativeDexViewIdentity415X
    pop af
    call NativeCaptureDexPage415H
    ret c
    ; Staged native pages are PlaceString data, not legacy text scripts.
    ; Keep the original two-row `next` spacing; restore shared flags promptly.
    ld a,[hFlags_0xFFF6]
    push af
    res 2,a
    ld [hFlags_0xFFF6],a
    coord hl,1,11
    call PlaceString
    pop af
    ld [hFlags_0xFFF6],a
    and a
    ret

PrintHighCaptureMetrics415H::
    call ReadNativeDexViewIdentity415X
    call NativeCaptureDexMetrics415H
    ret c
    push hl
    ld d,h
    ld e,l
    coord hl,12,6
    lb bc,1,2
    call PrintNumber
    ld a,$60
    ld [hl],a
    pop hl
    inc hl
    push hl
    ld d,h
    ld e,l
    coord hl,15,6
    lb bc,LEADING_ZEROES | 1,2
    call PrintNumber
    ld a,$61
    ld [hl],a
    pop hl
    inc hl
    ; Native weight is little endian (tenths of lb); PrintNumber needs
    ; big endian. The two-byte stack word avoids touching shared hDexWeight.
    ld a,[hli]
    ld d,a
    ld e,[hl]
    push de
    ld hl,sp + 0
    ld d,h
    ld e,l
    coord hl,11,8
    lb bc,2,5
    call PrintNumber
    pop de
    coord hl,14,8
    ld a,e
    and a
    jr nz,.decimal
    ld a,d
    cp 10
    jr nc,.decimal
    ld [hl],"0"
.decimal
    inc hl
    ld a,[hli]
    ld [hld],a
    ld [hl],"⠄"
    and a
    ret


; Browse-only input: reuse the original Info fresh-press and vertical-release
; handling. CY=exit/handoff, Z=idle, NZ/NC=A. Capture never calls this.
NativeDexBrowseInput415Y::
    callba PokedexData_ReadInternalInput
    bit 1,e
    jr nz,.exit
    ld a,e
    and A_BUTTON
    ret nz
    ld a,e
    and D_UP | D_DOWN
    ret z
    push af
    call ReadNativeDexViewIdentity415X
    pop af
    bit BIT_D_UP,a
    jr z,.directionReady
    set 7,d
.directionReady
    call StepNationalDexInfo415Y
    jr c,.idle
    ; Only existing legacy and high renderers are live; reject future low IDs.
    ld a,h
    and a
    jr nz,.native
    ld a,l
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.idle
.native
    ld d,h
    ld e,l
    call QueueNationalDexTransition415Y
.exit
    scf
    ret
.idle
    xor a
    ret

; Reuse the same interrupt-safe bank-3 word reader as the menu window.
ReadNativeDexViewIdentity415X::
    ld de,wNativeDexView415X
    call ReadNationalDexWord415X
    res 7,h ; mode is never passed into an identity resolver
    ld d,h
    ld e,l
    ret
NativeDexViewBrowse415X::
    ld de,wNativeDexView415X
    call ReadNationalDexWord415X
    bit 7,h
    ret
NativeDexViewOwned415X::
    call ReadNativeDexViewIdentity415X
    ld b,0
    jp TestRegisteredDexField415V
PlayHighDexCry415X::
    ld a,e
    jp PlayHighBattleCry414P
