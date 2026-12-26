; REF-414P: actual battle name and cry call sites use full identity when
; a native context is present. Legacy paths retain their original source
; byte and old GetMonName/PlayCry implementation. No admission changes.
SpeciesBattleDisplayStart414P::

; DE=full staged identity. Copy fixed-length, terminator-padded name into
; the same text buffer used by GetMonName. Invalid -> no writes, CY set.
GetStagedSpeciesName414P::
    ; Preserve the existing three-sample authorization boundary.
    push de
    call StagedSpeciesNameLocation414J
    pop de
    ret c
    callba CopyJohtoRuntimeName416R
    ret
CopyStagedSpeciesName414P::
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

; Actual enemy initialization uses original species2, not Transform's
; current identity. The original page follows the same source byte.
GetEnemyBattleName414P::
    ld a,[wBattleSpeciesPages414O]
    bit 5,a
    jr nz,.unknown
    bit 3,a
    jr nz,.high
    ld a,[wEnemyMonSpecies2]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.lowNative
    ld [wd11e],a
    jp GetMonName
.lowNative
    call ResolveLowBattleDisplay416I
    jr c,.unknown
    jr .native
.high
    ld a,[wEnemyMonSpecies2]
    ld e,a
    ld d,1
.native
    call GetStagedSpeciesName414P
    ret nc
.unknown
    ld hl,.unknownName
    jp CopyStagedSpeciesName414P
.unknownName: db "Unknown@"

; Cry paths select the same identity byte used by the old call sites.
; Do not reinterpret a high invalid context as a low species cry.
PlayPlayerFaintedCry414P::
    ld a,[wBattleSpeciesPages414O]
    bit 4,a
    ret nz
    bit 0,a
    jr nz,.high
    ld a,[wBattleMonSpecies]
    jr PlayLowBattleCry416I
.high
    ld a,[wBattleMonSpecies]
    jr PlayHighBattleCry414P

PlayPlayerSendOutCry414P::
    ld a,[wBattleSpeciesPages414O]
    bit 4,a
    ret nz
    bit 2,a
    jr nz,.high
    ; Native send-out uses the copied active record, not menu scratch.
    ld a,[wBattleMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,PlayLowBattleCry416I
    ld a,[wcf91]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    ret nc
    jp PlayCry
.high
    ld a,[wBattleMonSpecies]
    jr PlayHighBattleCry414P

PlayEnemyEntryCry414P::
    ld a,[wBattleSpeciesPages414O]
    bit 5,a
    ret nz
    bit 3,a
    jr nz,.high
    ld a,[wEnemyMonSpecies2]
    jr PlayLowBattleCry416I
.high
    ld a,[wEnemyMonSpecies2]
PlayHighBattleCry414P::
    ld d,1
    ld e,a
    jr PlayNativeBattleCry416I

; A=low-page battle species. Never index the old cry table for 209+.
PlayLowBattleCry416I::
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jp c,PlayCry
    call ResolveLowBattleDisplay416I
    ret c
PlayNativeBattleCry416I::
    call LoadStagedSpeciesCryParams414J
    ret c
    callba PlayCry_
    jp WaitForSoundToFinish
; A=low species >=209. Production gate first; typed lookup still checks
; the actual name/cry row. No registration or RAM publication here.
ResolveLowBattleDisplay416I::
    ld c,0
    call ResolveRegisteredSpeciesIdentity414A
    ret c
    ld d,h
    ld e,l
    ret
SpeciesBattleDisplayEnd414P::
ASSERT SpeciesBattleDisplayEnd414P - SpeciesBattleDisplayStart414P <= $100
