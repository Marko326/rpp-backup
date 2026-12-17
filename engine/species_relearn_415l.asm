; REF-415L: selected party identity boundary for live data consumers.
; Storage recognition is not gameplay authorization. Keep legacy form
; policy in its own bank and never fall back on an invalid high identity.
; HL=full registered species, C=sidecar, A=0 legacy / 1 native,
; CY invalid. No writes.
ReadRegisteredSelectedParty415L::
    call ReadSelectedPartyIdentity414O
    ret c
    ld a,l
    call ResolveRegisteredSpeciesIdentity414A
    ret c
    jp ClassifySelectedSpecies416F

; Same ABI as RegionalFormPrepareRelearnableMoveList: CY handled,
; NC stock fallback. Caller already clears parallel NPC move ordinals.
PrepareIdentityRelearnList415L::
    call ReadRegisteredSelectedParty415L
    jp c,.empty
    and a
    jp z,.legacy
    ld a,c
    ld [wExtendedMoveFlagsScratch],a
    ld d,h
    ld e,l
    call StagedSpeciesNativeMovesLocation414K
    jp c,.empty
    push hl
    ld a,[wWhichPokemon]
    ld hl,wPartyMon1Level
    ld bc,wPartyMon2 - wPartyMon1
    call AddNTimes
    ld a,[hl]
    ld [wBuffer],a
    pop hl
    xor a
    ld [wRelearnableMoves],a
.loop
    ld a,[hli]
    and a
    jr z,.finish
    ld b,a
    ld a,[wBuffer]
    cp b
    jr c,.finish ; sorted native level rows
    ld a,[hli]
    ld d,a
    ld a,[hli]
    and a
    jr nz,.loop ; no unsupported extended ID truncation
    push hl
    ld e,1 ; preserve native duplicate suppression
    callba AppendOrdinaryRelearnCandidate415Q
    pop hl
    jr .loop
.empty
    xor a
    ld [wRelearnableMoves],a
.finish
    jpba FinishOrdinaryRelearnList415Q

.legacy
    jpba RegionalFormPrepareRelearnableMoveList
