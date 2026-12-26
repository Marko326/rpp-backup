; REF-415F: exact random-wild slot producer and first enemy materialization.
; BANK $70. Bit 6 is a one-shot pending page, consumed by the initial header
; loader after InitBattleVariables. Bits 1/3 remain current/original identity.
; No new WRAM/SRAM, encounter rates, or registration authorization.
SpeciesWildEnemyStart415F::

; D=map, E=source | slot. The ordinary encounter (including Repel) has already
; selected its level and species. Only replace that exact row after validation.
StageWildSpecies415F::
    ld a,[wBattleSpeciesPages414O]
    and $bf
    ld [wBattleSpeciesPages414O],a
    push de
    call FindHighWildSlot415F
    jr c,.legacy
    call ValidateHighWildTarget415F
    jr c,.legacy
    ld a,e
    ld [wcf91],a
    ld [wEnemyMonSpecies2],a
    ld hl,wBattleSpeciesPages414O
    set 6,[hl]
    pop de
    jpba RegionalFormClearNewMonForm
.legacy
    pop de
    jpba RegionalFormStageWildEncounter

; Scripted opponents, trainer battles and link battles never inherit a pending
; random-wild identity. Replace the original two byte stores in InitOpponent.
StageLegacyOpponent415F::
    call ClearEnemyBattleSpeciesPage414O
    ld a,[wCurOpponent]
    ld [wcf91],a
    ld [wEnemyMonSpecies2],a
    ret

; Four-byte rows: map, source/slot, expected old species, target high low byte.
; Carry clear / DE=full candidate on exact match. No writes on mismatch.
FindHighWildSlot415F::
    ld hl,HighWildSlots415F
.loop
    ld a,[hli]
    cp $ff
    jr z,.bad
    cp d
    jr nz,.skipThree
    ld a,[hli]
    cp e
    jr nz,.skipTwo
    ld a,[hli]
    ld b,a
    ld a,[wEnemyMonSpecies2]
    cp b
    jr nz,.skipOne
    ld e,[hl]
    ld d,1
    and a
    ret
.skipThree
    inc hl
.skipTwo
    inc hl
.skipOne
    inc hl
    jr .loop
.bad
    scf
    ret

; Reject unsupported contexts and unregistered or missing native data before
; writing a species byte. DE is preserved on success (same-bank ABI).
ValidateHighWildTarget415F::
    ld a,[rSVBK]
    and 7
    cp 2
    jr nc,.bad
    ld a,[wLinkState]
    and a
    jr nz,.bad
    ld a,[wCurOpponent]
    and a
    jr nz,.bad
    ld a,[wCurMapTileset]
    cp SAFARI
    jr z,.bad
    ld a,[wCurMap]
    cp POKEMONTOWER_1
    jr c,.notTower
    cp LAVENDER_HOUSE_1
    jr c,.bad
.notTower
    cp SAFARI_ZONE_EAST
    jr c,.level
    cp SAFARI_ZONE_REST_HOUSE_1
    jr c,.bad
.level
    ld a,[wCurEnemyLVL]
    and a
    jr z,.bad
    cp 101
    jr nc,.bad
    ld a,d
    cp 1
    jr nz,.bad
    ld a,e
    ld c,MON_SIDECAR_SPECIES_MASK
    call ResolveRegisteredSpeciesIdentity414A
    ret c
    ld d,h
    ld e,l
    jp ValidateNativeHeader415U
.bad
    scf
    ret

; Deliberately no active encounter replacements until content placement and
; the full battle/player/storage closure are approved. Tests inject rows in
; the source model only. Existing wild and regional tables stay untouched.
HighWildSlots415F::
    db $ff
HighWildSlotsEnd415F::
ASSERT (HighWildSlotsEnd415F - HighWildSlots415F - 1) % 4 == 0

; Core's first header consumer. Normal calls (including trainer and gift)
; retain the original loader. NC=header ready, CY=invalid pending high.
LoadInitialEnemyHeader415F::
    ld a,[wIsInBattle]
    cp 1
    jr nz,.legacy
    ld a,[wBattleSpeciesPages414O]
    bit 6,a
    jr nz,.high
.legacy
    call LoadLegacyWildEnemyHeader414O
    and a
    ret
.high
    call ClearEnemyBattleSpeciesPage414O
    ld a,[wEnemyMonSpecies2]
    ld e,a
    ld d,1
    call ValidateHighWildTarget415F
    jr c,.bad
    ; Keep the sample-only encounter preflight above until the complete
    ; initial move/picture path is ready. Only share the header materializer.
    callba MaterializeBattleNativeHeader416S
    jr c,.bad
    xor a
    ld [wEnemyMonForm],a
    ld [wWildEncounterFormMarker],a
    ld hl,wBattleSpeciesPages414O
    set 1,[hl]
    set 3,[hl]
    and a
    ret
.bad
    ld a,[wBattleSpeciesPages414O]
    or $2a
    ld [wBattleSpeciesPages414O],a
    scf
    ret

; Native wild learnset, using the existing tested level builder. The stock
; enemy loader still owns DVs, stats, HP/status, PP and original Seen hook.
; CY=handled, NC=ordinary stock learnset required.
TryWriteWildEnemyMoves415F::
    ld a,[wBattleSpeciesPages414O]
    bit 3,a
    jp z,.legacy
    bit 5,a
    jr nz,.handled
    xor a
    ld hl,wLoadedMonMoves
    ld bc,NUM_MOVES
    call FillMemory
    ld a,[wCurEnemyLVL]
    ld [wLoadedMonLevel],a
    ld a,[wEnemyMonSpecies2]
    ld e,a
    ld d,1
    call BuildStagedMoves414P
    ld hl,wLoadedMonMoves
    ld de,wEnemyMonMoves
    ld bc,NUM_MOVES
    call CopyData
.handled
    scf
    ret
.legacy
    jpba RegionalFormTryWriteEnemyMonMoves

; Native high moves already came from the full identity. The old low-byte
; regional/extended override table must not reclassify them.
ApplyEnemyMoveSource415F::
    ld a,[wBattleSpeciesPages414O]
    bit 3,a
    ret nz
    jpba ApplyNativeEnemyMoveSource

; First enemy sprite only. Unlike the legacy home loader, never choose a
; picture bank using the aliased low species byte. DE is vFrontPic on entry.
LoadInitialWildFront415F::
    call ClassifyCurrentEnemyPicture416J
    ret c
    jp z,LoadMonFrontSprite
    callba ResolveBattleNativeFront416U
    ret c
    jp LoadResolvedNativePicture415S

; Corrupt pending identity: return to overworld before transition, not to the
; legacy species. Core already restored map palette and letter-delay stack.
AbortInitialWildEnemy415F::
    xor a
    ld [wIsInBattle],a
    ld [wBattleSpeciesPages414O],a
    ld [wEnemyMonSpecies],a
    ld [wEnemyMonSpecies2],a
    ld [wcf91],a
    callba RegionalFormClearNewMonForm
    call PlayDefaultMusic
    xor a
    ret
SpeciesWildEnemyEnd415F::
ASSERT SpeciesWildEnemyEnd415F - SpeciesWildEnemyStart415F <= $200
