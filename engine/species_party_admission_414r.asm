; REF-414R: full native roster append and battle original-identity Seen route.
; The append is a real WRAM producer, NOT an enabled menu/encounter producer.
; No save, trade, PC or high-page gameplay registration authorization yet.
SpeciesPartyAdmissionStart414R::

; A=level, DE=full staged identity, BC=packed DVs. Same bank $70 ABI.
; CY=failure (no roster writes); NC=success (new real party slot appended).
; Caller must own the player party, must not be in a battle/link transaction,
; and must have completed all high-page consumer/persistence authorization.
; No caller is enabled in this version. The existing AddPartyMon stays low-only.
TryAppendStagedPartyMon414R::
    push af
    ; Publication still writes a high-page sidecar. A valid low-page native
    ; scratch record is not permission to publish it into the live roster.
    ld a,d
    cp 1
    jr nz,.badPage
    push de
    push bc
    call CheckStagedPartyAppend414R
    jr c,.badStack
    pop bc
    pop de
    pop af
    call BuildStagedMon414P
    ret c
    call GetStagedSpeciesName414P
    ret c
    jp PublishPreparedStagedParty415E
.badStack
    pop bc
    pop de
.badPage
    pop af
    scf
    ret

PublishPreparedStagedParty415E::
    ; From this point on all fallible checks are complete. Copy native record,
    ; OT and name, then list/sidecar, publish the count as the last write.
    ld a,[wPartyCount]
    ld hl,wPartyMons
    ld bc,wPartyMon2 - wPartyMon1
    call AddNTimes
    ld d,h
    ld e,l
    ld hl,wLoadedMon
    ld bc,wPartyMon2 - wPartyMon1
    call CopyData
    ld a,[wPartyCount]
    ld hl,wPartyMonOT
    ld bc,NAME_LENGTH
    call AddNTimes
    ld d,h
    ld e,l
    ld hl,wPlayerName
    ld bc,NAME_LENGTH
    call CopyData
    ld a,[wPartyCount]
    ld hl,wPartyMonNicks
    ld bc,NAME_LENGTH
    call AddNTimes
    ld d,h
    ld e,l
    ld hl,wcd6d
    ld bc,NAME_LENGTH
    call CopyData
    ld a,[wPartyCount]
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld [hl],MON_SIDECAR_SPECIES_MASK
    ld hl,wPartySpecies
    add hl,de
    ld a,[wLoadedMonSpecies]
    ld [hli],a
    ld [hl],$ff
    ld hl,wPartyCount
    inc [hl]
    and a
    ret

; Check full active roster (including mixed-page identities), count and exact
; terminator. Empty roster allowed; full/invalid roster never written.
CheckStagedPartyAppend414R::
    ; Bank 0/1 both map WRAM bank 1. No roster access while another bank
    ; is selected, and no new mon during a battle or communication session.
    ld a,[rSVBK]
    and 7
    cp 2
    jr nc,.bad
    ld a,[wIsInBattle]
    and a
    jr nz,.bad
    ld a,[wLinkState]
    and a
    jr nz,.bad
    ld a,[wPartyCount]
    cp PARTY_LENGTH
    jr nc,.bad
    ld e,a
    ld d,0
    ld hl,wPartySpecies
    add hl,de
    ld a,[hl]
    cp $ff
    jr nz,.bad
    ld a,[wPartyCount]
.loop
    and a
    ret z
    dec a
    push af
    call ReadPreparedPartySpecies415T
    jr c,.badSlot
    pop af
    jr .loop
.badSlot
    pop af
.bad
    scf
    ret

; Actual wild/trainer battle data loader's Seen hook. The original enemy page
; is independent of Transform. High bits go only to the extension workspace;
; no low-page Seen or regional-form alias and no high-page admission here.
MarkOriginalEnemySeen414R::
    ld a,[wBattleSpeciesPages414O]
    bit 3,a
    jr nz,.high
    ld a,[wEnemyMonSpecies2]
    ld [wd11e],a
    call LegacyDexSeenSet414H
    jpba RegionalDexMarkBattleEnemySeen
.high
    bit 5,a
    ret nz
    ; The legacy loader can also be called outside a battle.
    ld a,[wIsInBattle]
    dec a
    cp 2
    ret nc
    ld a,[wEnemyMonSpecies2]
    ld c,MON_SIDECAR_SPECIES_MASK
    call ResolveStorageSpeciesIdentity414M
    ret c
    ld b,1 ; Seen
    ld c,FLAG_SET
    jp CandidateExtraSpeciesDexAction414H
SpeciesPartyAdmissionEnd414R::
ASSERT SpeciesPartyAdmissionEnd414R - SpeciesPartyAdmissionStart414R <= $200
