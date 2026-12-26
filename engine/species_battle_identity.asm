; REF-414O: current/original battle identity context and native header routing.
; No gameplay authorization: high-page admission, moves, palettes, names,
; capture, AI, and persistence still need their own full-identity consumers.
; All live wrappers preserve legacy DE/flags contracts. The old eight-bit
; species fields remain unchanged. Invalid high data never calls a low header.
SpeciesBattleIdentityStart414O::

ResetBattleSpeciesAndInitMusic414O::
    ld a,[wBattleSpeciesPages414O]
    and $40 ; retain only the one-shot random-wild producer marker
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
    jp ReadPreparedPartySpecies415T

; Hook on every player switch/initial send-out, after native struct copy.
; Preserve the old scratch result for SetBattleSideExtendedMoveMask.
LatchPlayerBattleSpeciesAndMoves414O::
    ; The copied active record, not a previous menu selection, owns Species2.
    ld a,[wBattleMonSpecies]
    ld [wBattleMonSpecies2],a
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
    and $95 ; clear pending as well as current/original/invalid enemy bits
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
    ld a,[wBattleMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,LoadLowNativeBattleHeader416H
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
    ld a,[wEnemyMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,LoadLowNativeBattleHeader416H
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
    ld a,[wEnemyMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,LoadLowNativeBattleHeader416H
    jpba RegionalFormLoadStoredEnemyHeader
.high
    ld a,[wEnemyMonSpecies]
    ; fall through
LoadHighBattleHeader414O::
    push de
    ld d,1
    jr LoadBattleNativeHeader416S
; Low native identities still require registration. The shared $77
; adapter rebuilds the full-ID gate inputs through the $70 bridge.
LoadLowNativeBattleHeader416H::
    push de
    ld d,0
LoadBattleNativeHeader416S::
    ld e,a
    callba MaterializeBattleNativeHeader416S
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
    dec a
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
    ld a,[wEnemyMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.noForm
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
    ld a,[wBattleMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.noForm
    jpba RegionalFormGetBattleSlotFormIdentity
.noForm
    ld de,0
    and a
    ret

; Party stat/EXP consumers use the stored full identity, not the active
; transformed page. The prepared reader retains the storage gate.
; Preserve DE for the legacy wrapper and native materializer alike.
LoadSelectedPartySpeciesHeader414O::
    push de
    call PrepareSelectedPartyBattleHeader416T
    pop de
    ret c
    ret nz
    jpba RegionalFormLoadPartyMonHeader

; Only GainExperience uses this entry. Native identities use the actual
; growth curve without reloading a legacy header by their low byte.
CalcSelectedPartyLevel414O::
    push de
    call PrepareSelectedPartyBattleHeader416T
    pop de
    ret c
    jr z,.legacy
    jpba CalcLevelFromExperienceWithHeader414O
.legacy
    jpba CalcLevelFromExperience

; Shared selected-slot route. NC/Z = legacy, NC/NZ = native header ready,
; CY = invalid. Storage gate precedes the independent header gate; never
; trust the active battle page or fall back to a truncated identity.
PrepareSelectedPartyBattleHeader416T::
    call ReadSelectedPartyIdentity414O
    ret c
    ld a,h
    and a
    jr nz,.native
    ld a,l
    ; The prepared reader already rejects identity zero.
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.native
    xor a
    ret
.native
    ld d,h
    ld e,l
    callba MaterializeBattleNativeHeader416S
    ret c
    ; Normalize NZ and clear carry after bank restoration.
    or 1
    ret

; Far-call gate bridge: DE is the full identity. Reconstruct the codec
; inputs *after* bank switching; never send A/C through the trampoline.
; The underlying production registration policy remains unchanged.
CheckRegisteredBattleHeader416S::
    ld a,d
    cp 2
    jr nc,.bad
    swap a ; exactly 0 or $10, no mode/move bits
    ld c,a
    ld a,e
    jp ResolveRegisteredSpeciesIdentity414A
.bad
    scf
    ret

ASSERT MON_SIDECAR_SPECIES_MASK == $10
SpeciesBattleIdentityEnd414O::
ASSERT SpeciesBattleIdentityEnd414O - SpeciesBattleIdentityStart414O <= $200
