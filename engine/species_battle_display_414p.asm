; REF-414P: actual battle name and cry call sites use full identity when
; a high-page context is present. Low paths retain their original source
; byte and old GetMonName/PlayCry implementation. No admission changes.
SpeciesBattleDisplayStart414P::

; DE=full staged identity. Copy fixed-length, terminator-padded name into
; the same text buffer used by GetMonName. Invalid -> no writes, CY set.
GetStagedSpeciesName414P::
    call StagedSpeciesNameLocation414J
    ret c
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
    bit 3,a
    jr nz,.high
    ld a,[wEnemyMonSpecies2]
    ld [wd11e],a
    jp GetMonName
.high
    bit 5,a
    jr nz,.unknown
    ld a,[wEnemyMonSpecies2]
    ld e,a
    ld d,1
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
    bit 0,a
    jr nz,.high
    ld a,[wBattleMonSpecies]
    jp PlayCry
.high
    bit 4,a
    ret nz
    ld a,[wBattleMonSpecies]
    jr PlayHighBattleCry414P

PlayPlayerSendOutCry414P::
    ld a,[wBattleSpeciesPages414O]
    bit 2,a
    jr nz,.high
    ld a,[wcf91]
    jp PlayCry
.high
    bit 4,a
    ret nz
    ld a,[wBattleMonSpecies]
    jr PlayHighBattleCry414P

PlayEnemyEntryCry414P::
    ld a,[wBattleSpeciesPages414O]
    bit 3,a
    jr nz,.high
    ld a,[wEnemyMonSpecies2]
    jp PlayCry
.high
    bit 5,a
    ret nz
    ld a,[wEnemyMonSpecies2]
PlayHighBattleCry414P::
    ld d,1
    ld e,a
    call LoadStagedSpeciesCryParams414J
    ret c
    callba PlayCry_
    jp WaitForSoundToFinish
SpeciesBattleDisplayEnd414P::
ASSERT SpeciesBattleDisplayEnd414P - SpeciesBattleDisplayStart414P <= $100
