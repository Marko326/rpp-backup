; REF-416L: full-identity gender consumers. Legacy gender algorithm unchanged.
; No new registration, no WRAM fields. Gender is committed to wGenderTemp.
SpeciesBattleConsumersStart415G::
GetBattleGender415G::
    ; PrintGenderCommon supplies the active battler DV address. Match the
    ; explicit side, never infer from H_WHOSETURN (both HUDs can redraw).
    ld a,d
    cp HIGH(wEnemyMonDVs)
    jr nz,.player
    ld a,e
    cp LOW(wEnemyMonDVs)
    jr nz,.player
    ld a,[wBattleSpeciesPages414O]
    and $22
    jr z,.lowEnemy
    cp $02
    jp nz,UnknownGender415G
    ld a,[wEnemyMonSpecies]
    jr .high
.lowEnemy
    ld a,[wEnemyMonSpecies]
    jr .low
.player
    ld a,[wBattleSpeciesPages414O]
    and $11
    jr z,.lowPlayer
    cp $01
    jp nz,UnknownGender415G
    ld a,[wBattleMonSpecies]
.high
    push de
    ld e,a
    ld d,1
    jr ResolveStagedGender415G
.lowPlayer
    ld a,[wBattleMonSpecies]
.low
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.legacy
    push de
    call ResolveLowBattleDisplay416I
    jr c,UnknownStagedGender416L
    jr ResolveStagedGender415G
.legacy
    jpba GetMonGender

GetSummaryGender415G::
    push de
    call ReadLoadedSpeciesPage415C
    jr c,.bad
    and a
    jr nz,ResolveStagedGender415G
    pop de
    ld a,[wGenderTemp]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,UnknownGender415G
    jpba GetMonGender
.bad
    pop de
    jr UnknownGender415G

; DE = complete species, original DV address on stack. Read the staged
; reference base row's female percentage (offset 10) for the high family.
; Low sample Chikorita uses the existing starter threshold (32/256).
; Unknown identities never enter the legacy gender table.
ResolveStagedGender415G:
    ld a,d
    and a
    jr nz,.high
    ld a,e
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1 ; Chikorita, only low native row
    jr nz,UnknownStagedGender416L
    ld c,MALE_88_PERCENT + 1
    jr .dvs
.high
    call StagedSpeciesBaseLocation414J
    jr c,UnknownStagedGender416L
    ld bc,10
    add hl,bc
    ld a,[hl]
    cp 75
    jr nz,UnknownStagedGender416L
    ld c,FEMALE_75_PERCENT + 1
.dvs
    pop de
    ld a,[de]
    and $f0
    ld b,a
    inc de
    ld a,[de]
    and $f0
    swap a
    or b
    cp c
    ld a,FEMALE
    jr c,.store
    ld a,MALE
.store
    ld [wGenderTemp],a
    ret
UnknownStagedGender416L:
    pop de
UnknownGender415G:
    xor a
    ld [wGenderTemp],a
    ret
; Only full matching current IDs can reject Transform as already identical.
; Return Z on same or invalid (reject), NZ on different; no caller pointers
; survive the far-call except via the caller's explicit stack preservation.
CompareActiveBattleSpecies415G::
    ld a,[wBattleSpeciesPages414O]
    and $30
    jr nz,.reject
    ld a,[wBattleSpeciesPages414O]
    and 3
    ld b,a
    cp 1
    jr z,.different
    cp 2
    jr z,.different
    ld a,[wEnemyMonSpecies]
    ld d,a
    ld a,[wBattleMonSpecies]
    cp d
    ret nz
    ld a,b
    and a
    jr nz,.reject ; same high page is equal, not a regional lookup
    ld a,d
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.reject ; same low native identity has no regional form
    ld e,0
    callba RegionalFormGetBattleSlotFormIdentity
    ld a,d
    push af
    ld e,1
    callba RegionalFormGetBattleSlotFormIdentity
    ld e,d
    pop af
    cp e
    ret
.different
    ld a,1
    and a
    ret
.reject
    xor a
    ret

; Imposter checks the original species, not the active transformed page.
IsOriginalPlayerDitto415G::
    ld a,[wBattleSpeciesPages414O]
    and $14
    ret nz
    ld a,[wBattleMonSpecies2]
    cp DITTO
    ret
IsOriginalEnemyDitto415G::
    ld a,[wBattleSpeciesPages414O]
    and $28
    ret nz
    ld a,[wEnemyMonSpecies2]
    cp DITTO
    ret

; Carry only: high/invalid IDs never enter the legacy alias policy.
; Runtime caller supplies a side explicitly or via H_WHOSETURN.
IsActingBugBite415G::
    ldh a,[H_WHOSETURN]
    and a
    jr nz,IsEnemyBugBite415G
IsPlayerBugBite415G::
    call LegacyPlayerBattleSpecies415G
    jr CheckBugBite415G
IsEnemyBugBite415G::
    call LegacyEnemyBattleSpecies415G
CheckBugBite415G:
    ld hl,BugBiteSpeciesIDs415G
    ld de,1
    jp IsInArray

IsActingRockPolish415G::
    ldh a,[H_WHOSETURN]
    and a
    jr nz,IsEnemyRockPolish415G
IsPlayerRockPolish415G::
    call LegacyPlayerBattleSpecies415G
    jr CheckRockPolish415G
IsEnemyRockPolish415G::
    call LegacyEnemyBattleSpecies415G
    jr CheckRockPolish415G
; Out-of-battle callers pass a checked old species or zero in E.
IsLegacyRockPolishSpecies415G::
    ld a,e
CheckRockPolish415G:
    ld hl,RockPolishSpeciesIDs415G
    ld de,1
    jp IsInArray
LegacyPlayerBattleSpecies415G:
    ld a,[wBattleSpeciesPages414O]
    and $11
    jr nz,LegacyBattleSpeciesUnknown415G
    ld a,[wBattleMonSpecies]
    ret
LegacyEnemyBattleSpecies415G:
    ld a,[wBattleSpeciesPages414O]
    and $22
    jr nz,LegacyBattleSpeciesUnknown415G
    ld a,[wEnemyMonSpecies]
    ret
LegacyBattleSpeciesUnknown415G:
    xor a
    ret
BugBiteSpeciesIDs415G:
    db CATERPIE,METAPOD,BUTTERFREE,WEEDLE,KAKUNA,BEEDRILL,PARAS,PARASECT,$ff
RockPolishSpeciesIDs415G:
    db GEODUDE,GRAVELER,GOLEM,ONIX,STEELIX,$ff
; Move animation cries use the acting CURRENT species, including Transform.
; Caller sets modifiers and wSFXDontWait just as for legacy PlayCry.
PlayActingBattleCry415G::
    ldh a,[H_WHOSETURN]
    and a
    jr nz,.enemy
    ld a,[wBattleSpeciesPages414O]
    and $11
    jr z,.legacyPlayer
    cp 1
    ret nz
    ld a,[wBattleMonSpecies]
    jp PlayHighBattleCry414P
.legacyPlayer
    ld a,[wBattleMonSpecies]
    jp PlayLowBattleCry416I
.enemy
    ld a,[wBattleSpeciesPages414O]
    and $22
    jr z,.legacyEnemy
    cp 2
    ret nz
    ld a,[wEnemyMonSpecies]
    jp PlayHighBattleCry414P
.legacyEnemy
    ld a,[wEnemyMonSpecies]
    jp PlayLowBattleCry416I
SpeciesBattleConsumersEnd415G::
ASSERT SpeciesBattleConsumersEnd415G - SpeciesBattleConsumersStart415G <= $1c0
