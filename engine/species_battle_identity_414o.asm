; REF-414O: current/original battle identity context and native header routing.
; No gameplay authorization: high-page admission, moves, palettes, names,
; capture, AI, and persistence still need their own full-identity consumers.
; All live wrappers preserve legacy DE/flags contracts. The old eight-bit
; species fields remain unchanged. Invalid high data never calls a low header.
SpeciesBattleIdentityStart414O::

ResetBattleSpeciesAndInitMusic414O::
    xor a
    ld [wBattleSpeciesPages414O],a
    jpba InitMirrorMoveMemoryAndPlayBattleMusic

; Read only the selected sidecar's high bit. A invalid/out-of-range -> zero.
; Do not reinterpret the ordinary four move bits as species identity.
SelectedPartyHighBit414O::
    ld a,[wWhichPokemon]
    cp PARTY_LENGTH
    jr nc,.low
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld a,[hl]
    and MON_SIDECAR_SPECIES_MASK
    ret
.low
    xor a
    ret

; Return HL complete identity, C sidecar, CY invalid. Same slot used by
; the existing party copy. Do not use wcf91, wd0b5 or a truncated species.
ReadSelectedPartyIdentity414O::
    ld a,[wWhichPokemon]
    ld b,0
    ld de,wPartyCount
    ld hl,wExtendedPartyMoveFlags
    jp ReadPreparedRosterSpecies414N

; Hook on every player switch/initial send-out, after native struct copy.
; Preserve the old scratch result for SetBattleSideExtendedMoveMask.
LatchPlayerBattleSpeciesAndMoves414O::
    push de
    ld a,[wBattleSpeciesPages414O]
    and $ea ; clear player current/original/invalid; preserve enemy bits
    ld [wBattleSpeciesPages414O],a
    call SelectedPartyHighBit414O
    jr z,.moves
    call ReadSelectedPartyIdentity414O
    jr c,.bad
    ld a,[wBattleMonSpecies]
    cp l
    jr nz,.bad
    ld a,h
    cp 1
    jr nz,.bad
    ld a,[wBattleSpeciesPages414O]
    or $05
    jr .store
.bad
    ld a,[wBattleSpeciesPages414O]
    or $15 ; retain high page; mark invalid rather than alias low species
.store
    ld [wBattleSpeciesPages414O],a
.moves
    pop de
    jpba GetCurrentPartyExtendedMoveMask

; Wild/trainer and link enemy producers are still low-only. Reset their
; page on every new enemy instance, not on a refresh after Transform.
ClearEnemyBattleSpeciesPage414O::
    ld a,[wBattleSpeciesPages414O]
    and $d5
    ld [wBattleSpeciesPages414O],a
    ret

LoadLegacyWildEnemyHeader414O::
    call ClearEnemyBattleSpeciesPage414O
    jpba RegionalFormLoadWildEnemyHeader

LoadLegacyLinkEnemyHeader414O::
    call ClearEnemyBattleSpeciesPage414O
    jpba RegionalFormLoadStoredEnemyHeader

; These three wrappers are called by actual battle header consumers.
; Return original regional carry on legacy path; native high header has no
; regional descriptor and returns CY clear on success. DE preserved.
LoadPlayerBattleHeader414O::
    ld a,[wBattleSpeciesPages414O]
    bit 4,a
    jr nz,InvalidBattleHeader414O
    bit 0,a
    jr nz,.high
    jpba RegionalFormLoadBattleMonHeader
.high
    ld a,[wBattleMonSpecies]
    jr LoadHighBattleHeader414O

LoadCurrentEnemyBattleHeader414O::
    ld a,[wBattleSpeciesPages414O]
    bit 5,a
    jr nz,InvalidBattleHeader414O
    bit 1,a
    jr nz,.high
    jpba RegionalFormLoadCurrentEnemyHeader
.high
    ld a,[wEnemyMonSpecies]
    jr LoadHighBattleHeader414O

LoadStoredEnemyBattleHeader414O::
    ld a,[wBattleSpeciesPages414O]
    bit 5,a
    jr nz,InvalidBattleHeader414O
    bit 1,a
    jr nz,.high
    jpba RegionalFormLoadStoredEnemyHeader
.high
    ld a,[wEnemyMonSpecies]
    ; fall through
LoadHighBattleHeader414O::
    push de
    ld e,a
    ld d,1
    call MaterializeStagedSpeciesHeader414L
    pop de
    ret
InvalidBattleHeader414O::
    scf
    ret

; E=target side (0 player,1 enemy), as in regional form query. On successful
; Transform, copy only target current page and invalid status to the user.
; Preserve original identities for switching/capture. High species are not
; regional forms: return DE=0/CY clear rather than query same-byte form.
CopyTransformSpeciesPageAndForm414O::
    ld a,e
    and a
    jr z,.targetPlayer
    cp 1
    jr nz,.noForm
    ld a,[wBattleSpeciesPages414O]
    ld c,a
    and $ee ; clear player current + invalid
    ld b,a
    ld a,c
    and $22 ; enemy current + invalid
    srl a
    or b
    ld [wBattleSpeciesPages414O],a
    ld a,c
    and $22
    jr nz,.noForm
    jpba RegionalFormGetBattleSlotFormIdentity
.targetPlayer
    ld a,[wBattleSpeciesPages414O]
    ld c,a
    and $dd ; clear enemy current + invalid
    ld b,a
    ld a,c
    and $11 ; player current + invalid
    sla a
    or b
    ld [wBattleSpeciesPages414O],a
    ld a,c
    and $11
    jr nz,.noForm
    jpba RegionalFormGetBattleSlotFormIdentity
.noForm
    ld de,0
    and a
    ret

; Party stat/EXP consumers use stored identity, not active transformed page.
; Keep ordinary region-form resolver unchanged. No implicit high fallback.
LoadSelectedPartySpeciesHeader414O::
    push de
    call SelectedPartyHighBit414O
    jr nz,.high
    pop de
    jpba RegionalFormLoadPartyMonHeader
.high
    call ReadSelectedPartyIdentity414O
    jr c,.bad
    ld d,h
    ld e,l
    call MaterializeStagedSpeciesHeader414L
    pop de
    ret
.bad
    pop de
    scf
    ret

; Only GainExperience uses this entry. Other callers may use a loaded box,
; daycare, enemy or temporary mon and must not infer identity from a party slot.
; The high route bypasses the loaded-mon legacy header reload, retaining the
; real growth curve. Ordinary path retains all old behavior and D return ABI.
CalcSelectedPartyLevel414O::
    push de
    call SelectedPartyHighBit414O
    jr nz,.high
    pop de
    jpba CalcLevelFromExperience
.high
    pop de
    call LoadSelectedPartySpeciesHeader414O
    ret c
    jpba CalcLevelFromExperienceWithHeader414O

SpeciesBattleIdentityEnd414O::
ASSERT SpeciesBattleIdentityEnd414O - SpeciesBattleIdentityStart414O <= $200
