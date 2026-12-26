; REF-415H: after native capture publication, never fall back to legacy name/box slot zero.
; Entry flags: Z rejected, NZ captured. D=previous Owned mask, E=destination (0 party,1 box).
FinishHighCapture415H::
    jr nz,.success
    jpba ItemUseNotTime
.success
    ; Save the actual bag item index before any UI; naming and text use shared scratch.
    ld a,[wWhichPokemon]
    push af
    ld a,[wcf91]
    push af
    push de
    ld hl,HighCaptureCaughtText415H
    call PrintText
    pop de
    push de
    ld a,d
    and a
    jr nz,.nickname
    ld hl,HighCaptureNewDexText415H
    call PrintText
    call ShowHighCaptureDex415H
.nickname
    ; UI is entered only after record publication. Declining/empty input keeps the default.
    call ClearSprites
    call SaveScreenTilesToBuffer1
    ld hl,HighCaptureNicknameText415H
    call PrintText
    call Func_35f4
    ld a,[wCurrentMenuItem]
    and a
    jr nz,.restore
    ld a,[wUpdateSpritesEnabled]
    push af
    xor a
    ld [wUpdateSpritesEnabled],a
    ld a,[wNamingScreenType]
    push af
    ld a,NAME_HIGH_CAPTURE_SCREEN
    ld [wNamingScreenType],a
    ; The input routine copies NAME_LENGTH bytes to this buffer, not to a roster.
    ld de,wEnemyMonNick
    callba DisplayHighCaptureNaming415H
    pop af
    ld [wNamingScreenType],a
    pop af
    ld [wUpdateSpritesEnabled],a
    ld a,[wEnemyMonNick]
    cp "@"
    jr nz,.restore
    call RestoreHighCaptureDefaultName415H
.restore
    call LoadScreenTilesFromBuffer1
    pop de
    push de
    call WriteCapturedNickname415H
    jr nc,.transferred
    ; A failed post-publication check leaves the default roster nickname intact.
    call RestoreHighCaptureDefaultName415H
.transferred
    pop de
    ld a,e
    and a
    jr z,.finish
    ld hl,HighCaptureSomeonePCText415H
    CheckEvent EVENT_MET_BILL
    jr z,.printTransfer
    ld hl,HighCaptureBillPCText415H
.printTransfer
    call PrintText
.finish
    call ClearSprites
    pop af
    ld [wcf91],a
    pop af
    ld [wWhichPokemon],a
    ; Reuse the exact old bag-removal tail, once, in its original bank.
    jpba BallAnyway.done

RestoreHighCaptureDefaultName415H::
    ld a,[wCapturedMonSpecies]
    ld e,a
    ld d,1
    call GetStagedSpeciesName414P
    ret c
    ld hl,wcd6d
    ld de,wEnemyMonNick
    ld bc,NAME_LENGTH
    jp CopyData

; E=explicit append destination. Validate full last-slot identity before writing.
; No UI while SRAM is open; no saved box bytes or sidecar updates for nicknames.
WriteCapturedNickname415H::
    ld a,[rSVBK]
    and 7
    cp 2
    jp nc,.bad
    ld a,[wEnemyMonNick]
    cp "@"
    jp z,.bad
    ; Require a terminator inside the native fixed-length field.
    ld hl,wEnemyMonNick
    ld b,NAME_LENGTH
.nameScan
    ld a,[hli]
    cp "@"
    jr z,.nameValid
    dec b
    jr nz,.nameScan
    jp .bad
.nameValid
    ld a,e
    and a
    jr z,.party
    cp 1
    jp nz,.bad
    call CheckLegacyBoxStructs415C
    ret c
    ld a,[wNumInBox]
    and a
    jp z,.bad
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call PreflightLiveCurrentBox415B
    jr c,.close
    ld a,[wNumInBox]
    dec a
    call ReadPreparedLiveBoxSpecies415T
    jr c,.close
    call MatchCapturedIdentity415H
.close
    push af
    call ExtendedPCDisableSRAM
    pop bc
    pop af
    ld [wHaltAudio],a
    push bc
    pop af
    ret c
    ld a,[wNumInBox]
    ld hl,wBoxMonNicks
    jr .write
.party
    call CheckRegisteredPartyRoster415D
    ret c
    ld a,[wPartyCount]
    and a
    jp z,.bad
    dec a
    call ReadPreparedPartySpecies415T
    ret c
    call MatchCapturedIdentity415H
    ret c
    ld a,[wPartyCount]
    ld hl,wPartyMonNicks
.write
    dec a
    ld bc,NAME_LENGTH
    call AddNTimes
    ld d,h
    ld e,l
    ld hl,wEnemyMonNick
    ld b,NAME_LENGTH
.copyName
    ld a,[hli]
    ld [de],a
    inc de
    dec b
    jr z,.written
    cp "@"
    jr nz,.copyName
.padName
    ld [de],a
    inc de
    dec b
    jr nz,.padName
.written
    and a
    ret
.bad
    scf
    ret

MatchCapturedIdentity415H::
    ld a,h
    cp 1
    jr nz,.bad
    ld a,[wCapturedMonSpecies]
    cp l
    jr nz,.bad
    and a
    ret
.bad
    scf
    ret

HighCaptureCaughtText415H:
    TX_FAR _ItemUseBallText05
    TX_SFX_CAUGHT_MON
    TX_BLINK
    db "@"
HighCaptureNewDexText415H:
    TX_FAR _ItemUseBallText06
    TX_SFX_DEX_PAGE_ADDED
    TX_BLINK
    db "@"
HighCaptureNicknameText415H:
    text "Do you want to"
    line "give a nickname"
    cont "to @"
    TX_RAM wEnemyMonNick
    text "?"
    done
HighCaptureBillPCText415H:
    TX_RAM wEnemyMonNick
    text " was"
    line "transferred to"
    cont "Bill's PC!"
    prompt
HighCaptureSomeonePCText415H:
    TX_RAM wEnemyMonNick
    text " was"
    line "transferred to"
    cont "someone's PC!"
    prompt

PrintNamingText415H::
	coord hl, 0, 1
	ld a, [wNamingScreenType]
	ld de, YourTextString
	and a
	jr z, .notNickname
	ld de, RivalsTextString
	dec a
	jr z, .notNickname
	ld a, [wNamingScreenType]
	cp NAME_HIGH_CAPTURE_SCREEN
	jr z, .highNickname
	ld a, [wcf91]
	ld [wMonPartySpriteSpecies], a
	push af
	callba WriteMonPartySpriteOAMBySpecies
	pop af
	ld [wd11e], a
	call GetMonName
	jr .nicknameName
.highNickname
	call ClearSprites
	ld de,wEnemyMonNick
.nicknameName
	coord hl, 4, 1
	call PlaceString
	ld hl, $1
	add hl, bc
	ld [hl], $7f
	coord hl, 1, 3
	ld de, NicknameTextString
	jr .placeString
.notNickname
	call PlaceString
	ld l, c
	ld h, b
	ld de, NameTextString
.placeString
	jp PlaceString

YourTextString:
	db "Your @"

RivalsTextString:
	db "Rival's @"

NameTextString:
	db "name?@"

NicknameTextString:
	db "Nickname?@"
