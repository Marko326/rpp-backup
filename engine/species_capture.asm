; REF-415E: actual ball success dispatch and full-identity native acquisition.
; Registration remains closed. No wild high producer or new test UI here.
; All new direct calls are in bank $70 or HOME. Old ball messages remain in $03.
SpeciesCaptureStart415E::

; CY=stock failure message (HL points into original item bank), NC=success.
ResolveBallOutcome415E::
    ld a,[wPokeBallAnimData]
    ld c,a
    ld hl,.messages
    ld b,5
.loop
    ld a,[hli]
    cp c
    jr z,.found
    inc hl
    inc hl
    dec b
    jr nz,.loop
    and a
    ret
.found
    ld a,[hli]
    ld h,[hl]
    ld l,a
    scf
    ret
.messages
    db $10
    dw ItemUseBallText00
    db $20
    dw ItemUseBallText01
    db $61
    dw ItemUseBallText02
    db $62
    dw ItemUseBallText03
    db $63
    dw ItemUseBallText04

; Original enemy identity only. Low original (including transformed low)
; follows the unchanged capture route. A high must be a valid untransformed
; registered wild enemy, with no link/Safari context and nonzero HP.
PreflightHighBall415E::
    ld a,[wBattleSpeciesPages414O]
    bit 3,a
    jp z,.low
    and $2a
    cp $0a
    jp nz,.bad
    ld a,[rSVBK]
    and 7
    cp 2
    jp nc,.bad
    ld a,[wIsInBattle]
    cp 1
    jp nz,.bad
    ld a,[wLinkState]
    and a
    jp nz,.bad
    ld a,[wBattleType]
    cp BATTLE_TYPE_SAFARI
    jp z,.bad
    ld a,[wEnemyBattleStatus3]
    bit Transformed,a
    jp nz,.bad
    ld a,[wEnemyMonSpecies2]
    ld c,a
    ld a,[wEnemyMonSpecies]
    cp c
    jp nz,.bad
    ld c,MON_SIDECAR_SPECIES_MASK
    call ResolveRegisteredSpeciesIdentity414A
    ret c
    ld a,h
    cp 1
    jp nz,.bad
    ld d,h
    ld e,l
    call ValidateNativeHeader415U
    ret c
    ld a,[wEnemyMonLevel]
    and a
    jp z,.bad
    cp 101
    jp nc,.bad
    ld hl,wEnemyMonHP
    ld a,[hli]
    or [hl]
    jp z,.bad
    call CheckRegisteredPartyRoster415D
    ret c
    ld a,[wPartyCount]
    cp PARTY_LENGTH
    jp c,.low
    ; Full party: verify entire destination roster and live sidecar, read only.
    ld hl,wNumInBox
    ld b,MONS_PER_BOX
    call CheckTransferAppend414N
    ret c
    call CheckLegacyBoxStructs415C
    ret c
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call PreflightLiveCurrentBox415B
    push af
    call ExtendedPCDisableSRAM
    pop bc
    pop af
    ld [wHaltAudio],a
    push bc
    pop af
    ret
.low
    and a
    ret
.bad
    scf
    ret

; Actual successful-ball branch. NC=legacy unchanged; CY/NZ=high acquired;
; CY/Z=high refused (no legacy fallback, no ball removal). Do not register
; Owned/Seen or the battle-success byte until the native destination is live.
CommitHighCapture415E::
    ld a,[wBattleSpeciesPages414O]
    bit 3,a
    jp z,.legacy
    call PreflightHighBall415E
    jp c,.bad
    ld a,[wEnemyMonSpecies2]
    ld e,a
    ld d,1
    ld a,[wEnemyMonDVs]
    ld b,a
    ld a,[wEnemyMonDVs + 1]
    ld c,a
    ld a,[wEnemyMonLevel]
    call BuildStagedMon414P
    jp c,.bad
    call GetStagedSpeciesName414P
    jp c,.bad
    ; Match the stock capture's original DVs, level, current HP and status.
    ; The normal capture regenerates the level learnset/PP; do the same here.
    ld hl,wEnemyMonHP
    ld a,[wLoadedMonMaxHP]
    cp [hl]
    jp c,.bad
    jp nz,.copyHP
    inc hl
    ld a,[wLoadedMonMaxHP + 1]
    cp [hl]
    jp c,.bad
.copyHP
    ld hl,wEnemyMonHP
    ld de,wLoadedMonHP
    ld bc,2
    call CopyData
    ld a,[wEnemyMonStatus]
    ld [wLoadedMonStatus],a
    ld a,[wPartyCount]
    cp PARTY_LENGTH
    jp z,.box
    call PublishPreparedStagedParty415E
    ld e,0 ; explicit party destination (party may now be full)
    jp .acquired
.box
    call PublishPreparedStagedBox415E
    jp c,.bad
    ld e,1 ; explicit appended box destination
.acquired
    push de
    ; Text uses wEnemyMonNick, never the legacy one-byte name resolver.
    ld hl,wcd6d
    ld de,wEnemyMonNick
    ld bc,NAME_LENGTH
    call CopyData
    ld a,[wLoadedMonSpecies]
    ld l,a
    ld h,1
    push hl
    ld b,0
    ld c,FLAG_TEST
    call CandidateExtraSpeciesDexAction414H
    pop hl
    push af ; previous Owned, before setting it
    call MarkCandidateOwnedSeen415T
    ld a,[wLoadedMonSpecies]
    ld [wCapturedMonSpecies],a ; old battle-end consumer only tests nonzero
    pop bc ; B = previous Owned mask (0 on first capture)
    pop de ; E = destination; DE survives Bankswitch, unlike A/BC
    ld d,b
    ld a,1
    and a
    scf
    ret
.legacy
    and a
    ret
.bad
    xor a
    scf
    ret

; Full party acquisition: append native box record with default species
; nickname. Preflight + build completed; publish count after record/sidecar.
; Saved SRAM remains untouched. The live sidecar can be initialized only
; after the successful capture's checks; validated high data is never reset.
PublishPreparedStagedBox415E::
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call PrepareLiveBoxMutation415D
    jp c,.close
    ld a,[wNumInBox]
    ld hl,wBoxMons
    ld bc,wBoxMon2 - wBoxMon1
    call AddNTimes
    ld d,h
    ld e,l
    ld hl,wLoadedMon
    ld bc,wBoxMon2 - wBoxMon1
    call CopyData
    ld a,[wNumInBox]
    ld hl,wBoxMonOT
    ld bc,NAME_LENGTH
    call AddNTimes
    ld d,h
    ld e,l
    ld hl,wPlayerName
    ld bc,NAME_LENGTH
    call CopyData
    ld a,[wNumInBox]
    ld hl,wBoxMonNicks
    ld bc,NAME_LENGTH
    call AddNTimes
    ld d,h
    ld e,l
    ld hl,wcd6d
    ld bc,NAME_LENGTH
    call CopyData
    ld a,[wNumInBox]
    ld e,a
    ld d,0
    ld hl,sLiveCurrentBoxMoveFlags415D
    add hl,de
    ld [hl],MON_SIDECAR_SPECIES_MASK
    ld hl,wBoxSpecies
    add hl,de
    ld a,[wLoadedMonSpecies]
    ld [hli],a
    ld [hl],$ff
    ; All active old flags validated by preflight; clear unused flags now.
    ld hl,wNumInBox
    inc [hl]
    call FinalizeMutatedLiveBox415D
.close
    push af
    call ExtendedPCDisableSRAM
    pop bc
    pop af
    ld [wHaltAudio],a
    push bc
    pop af
    ret
SpeciesCaptureEnd415E::
ASSERT SpeciesCaptureEnd415E - SpeciesCaptureStart415E <= $300
