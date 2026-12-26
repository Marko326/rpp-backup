; REF-415A: narrow actual Summary-number / experience-curve consumers.
; Do not change Dex sorting, page navigation, picture transitions or input.
; All ordinary contexts keep original identity and regional-form handling.
SpeciesPartySummaryStart415A::

; DE=number's existing tile destination. wd11e is the old native index.
; Display only: official National/project number, never write it to a native
; species field. High party/box/daycare contexts require matching full identity.
PrintSummaryNationalNumber415A::
    push de
    call ReadLoadedSpeciesPage415C
    jr c,.bad
    and a
    jr z,.legacy
    call LocateSpeciesNationalNumber414S
    jr nc,.ready
.bad
    ld hl,.zeroNumber
.ready
    ld d,h
    ld e,l
    pop hl
    lb bc,LEADING_ZEROES | 2,3
    jp PrintNumber
.legacy
    pop de
    jp PrintNationalLegacyDexNumber414S
.zeroNumber
    db 0,0

; Summary EXP: use the same selected identity as the native load. The
; regional-found carry of the ordinary loader is still normalized to NC.
LoadSummaryExperienceHeader415A::
    call ReadLoadedSpeciesPage415C
    ret c
    and a
    jr z,.legacy
    jp MaterializeStagedSpeciesHeader414L
.legacy
    callba RegionalFormLoadLoadedMonHeader
    and a
    ret

; The EXP bar is owned by the ORIGINAL player monster, never Transform's
; copied species. Unlike wWhichPokemon, wPlayerMonNumber is the live slot.
; High path validates the native record and loads the original growth curve.
; Old active and transformed-low routes preserve the old regional logic.
LoadBattleExperienceHeader415A::
    ld a,[wBattleSpeciesPages414O]
    bit 2,a
    jr nz,.high
    ld a,[wPlayerBattleStatus3]
    bit Transformed,a
    jr z,.active
    ; Legacy transformed path, same original party struct and marker.
    ld hl,wPartyMon1
    ld a,[wPlayerMonNumber]
    ld bc,wPartyMon2 - wPartyMon1
    call AddNTimes
    ld a,[hl]
    ld d,a
    ld [wd0b5],a
    ld bc,wPartyMon1CatchRate - wPartyMon1Species
    add hl,bc
    ld e,[hl]
    call GetMonHeader
    callba RegionalFormApplySpeciesMarkerHeader
    and a
    ret
.active
    callba RegionalFormLoadBattleMonHeader
    and a
    ret
.high
    ld a,[wPlayerMonNumber]
    call ReadPreparedPartySpecies415T
    ret c
    ld a,h
    cp 1
    jr nz,.bad
    ; The menu's Species2 scratch can differ; the actual active roster
    ; slot above already validates its list byte and native record.
    ld d,h
    ld e,l
    jpba MaterializeBattleNativeHeader416S
.bad
    scf
    ret
SpeciesPartySummaryEnd415A::
ASSERT SpeciesPartySummaryEnd415A - SpeciesPartySummaryStart415A <= $100
