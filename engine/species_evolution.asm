; REF-415I: same-page native level evolution; no legacy aliases or new RAM.
; Called only for a flagged party slot by Evolution_PartyMonLoop.
; CY = handled/rejected high or malformed sidecar; NC = original low path.
TryHighPartyEvolution415I::
    push bc
    push de
    call SelectedEvolutionSidecar415I
    jr z,.legacy
    ld a,[wcf91]
    push af
    ld a,[wWhichPokemon]
    push af
    call PrepareHighEvolution415I
    jr c,.skip
    push hl ; exact source identity associated with this confirmation
    push de ; exact target identity
    ; The high-page animation is not yet implemented. A cancelable text
    ; confirmation is used instead; the normal low-page animation is unchanged.
    call SaveScreenTilesToBuffer1
    ld hl,HighEvolutionQuestion415I
    call PrintText
    call Func_35f4
    ld a,[wCurrentMenuItem]
    push af
    call LoadScreenTilesFromBuffer1
    pop af
    pop de
    pop hl
    and a
    jr nz,.skip
    pop af
    ld [wWhichPokemon],a
    push af
    ; Revalidate and rebuild scratch after the UI, before any party writes.
    call CommitConfirmedHighEvolution415O
    jr c,.skip
    ld a,1
    ld [wEvolutionOccurred],a
    ld hl,HighEvolutionSuccess415I
    call PrintText
    pop af
    ld [wWhichPokemon],a
    push af
    ; The list and native struct now agree, so learn from the target only.
    call HighEvolutionPartyPointer415I
    ld bc,wPartyMon1Level - wPartyMon1
    add hl,bc
    ld a,[hl]
    ld [wCurEnemyLVL],a
    xor a
    ld [wMonDataLocation],a
    call TryLearnSelectedPartyLevelMove414Q
.skip
    pop af
    ld [wWhichPokemon],a
    pop af
    ld [wcf91],a
    pop de
    pop bc
    scf
    ret
.legacy
    pop de
    pop bc
    and a
    ret

; NZ for any non-legacy sidecar, including malformed reserved bits.
SelectedEvolutionSidecar415I::
    ld a,[wWhichPokemon]
    cp PARTY_LENGTH
    jr nc,.invalid
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld a,[hl]
    and MON_SIDECAR_LIVE_REJECT_MASK
    ret
.invalid
    or 1
    ret

; Shared by stone UI; never interpret the high species byte as a stone row.
RejectHighStoneEvolution415I::
    call SelectedEvolutionSidecar415I
    ld e,0
    and a
    ret z
    scf
    ret

; DE=target, HL=source, CY rejected. No writes to roster, dex or scratch.
PrepareHighEvolution415I::
    ld a,[rSVBK]
    and 7
    cp 2
    jp nc,.bad
    ld a,[wLinkState]
    and a
    jp nz,.bad
    ld a,[wForceEvolution]
    and a
    jp nz,.bad
    call CheckRegisteredPartyRoster415D
    ret c
    ld a,[wWhichPokemon]
    call ReadPreparedPartySpecies415T
    ret c
    ld a,h
    cp 1
    jr nz,.bad
    push hl
    push hl
    call HighEvolutionPartyPointer415I
    call CheckHighEvolutionHP415O
    jr c,.badHeader ; two source words on stack
    ld bc,wPartyMon1Level - wPartyMon1
    add hl,bc
    ld a,[hl]
    pop de
    call ResolveStagedLevelEvolution414P
    jr c,.badPop
    ld a,d
    cp 1 ; only high -> high: same sidecar, no legacy form migration
    jr nz,.badPop
    push de
    ld a,e
    ld c,MON_SIDECAR_SPECIES_MASK
    call ResolveRegisteredSpeciesIdentity414A
    pop de
    jr c,.badPop
    ; Verify the target native header and retain the full identity.
    call ValidateNativeHeader415U
    jr c,.badPop
    pop hl
    and a
    ret
.badHeader
    pop de
.badPop
    pop hl
.bad
    scf
    ret

HighEvolutionPartyPointer415I::
    ld a,[wWhichPokemon]
    ld hl,wPartyMons
    ld bc,wPartyMon2 - wPartyMon1
    jp AddNTimes

HighEvolutionNickPointer415I::
    ld a,[wWhichPokemon]
    ld hl,wPartyMonNicks
    ld bc,NAME_LENGTH
    jp AddNTimes

; HL=party record. Preserve HL; CY if max HP is zero or HP exceeds max.
CheckHighEvolutionHP415O::
    push hl
    ld bc,wPartyMon1MaxHP - wPartyMon1
    add hl,bc
    ld a,[hli]
    ld b,a
    ld c,[hl]
    or c
    pop hl
    jr z,.bad
    push hl
    inc hl ; wPartyMon1HP - wPartyMon1 == 1
    ld a,b
    cp [hl]
    jr nz,.done
    inc hl
    ld a,c
    cp [hl]
.done
    pop hl
    ret
.bad
    scf
    ret

; Revalidate the exact confirmed pair, not just any newly eligible evolution.
; HL=confirmed source, DE=confirmed target. No writes on mismatch.
CommitConfirmedHighEvolution415O::
    push hl
    push de
    call PrepareHighEvolution415I
    pop bc
    jr c,.badPop
    ld a,d
    cp b
    jr nz,.badPop
    ld a,e
    cp c
    jr nz,.badPop
    pop bc
    ld a,h
    cp b
    jr nz,.bad
    ld a,l
    cp c
    jr nz,.bad
    jr CommitPreparedHighEvolution415O
.badPop
    pop bc
.bad
    scf
    ret

; No user interaction until after all checks and publication.
CommitHighEvolution415I::
    call PrepareHighEvolution415I
    ret c
CommitPreparedHighEvolution415O::
    push de ; target
    ld d,h
    ld e,l
    call StagedSpeciesNameLocation414J
    jp c,.badTarget
    push hl
    call HighEvolutionNickPointer415I
    pop de
    ld b,NAME_LENGTH
.compare
    ld a,[de]
    cp [hl]
    jr nz,.custom
    cp "@"
    jr z,.default
    inc hl
    inc de
    dec b
    jr nz,.compare
.custom
    xor a
    jr .nameFlag
.default
    ld a,1
.nameFlag
    pop de
    push af
    push de
    call HighEvolutionPartyPointer415I
    ld de,wLoadedMon
    ld bc,wPartyMon2 - wPartyMon1
    call CopyData
    pop de
    push de
    call MaterializeStagedSpeciesHeader414L
    jp c,.badBoth
    ; Preserve all native fields except identity, type/catch rate and stats.
    call CopyLoadedHeaderTypes415U
    ld a,[wLoadedMonLevel]
    ld [wCurEnemyLVL],a
    xor a
    ld [wMonDataLocation],a
    ; Read old maximum and HP before CalcStats overwrites the max.
    ld hl,wLoadedMonMaxHP
    ld a,[hli]
    ld b,a
    ld c,[hl]
    or c
    jp z,.badBoth ; invalid zero max HP
    ld hl,wLoadedMonHP + 1
    ld a,c
    sub [hl]
    ld c,a
    dec hl
    ld a,b
    sbc [hl]
    ld b,a
    jp c,.badBoth ; corrupt current HP > maximum
    ld a,[hli]
    or [hl]
    push af ; fainted stays fainted
    push bc ; old damage
    ld b,1
    call CalcLoadedMonStats415U
    pop bc
    pop af
    jr z,.hpReady
    ld hl,wLoadedMonMaxHP + 1
    ld a,[hl]
    dec hl
    sub c
    ld c,a
    ld a,[hl]
    sbc b
    jr c,.oneHP
    ld b,a
    or c
    jr nz,.setHP
.oneHP
    ld bc,1
.setHP
    ld hl,wLoadedMonHP
    ld [hl],b
    inc hl
    ld [hl],c
.hpReady
    pop de
    push de
    call GetStagedSpeciesName414P
    jr c,.badBoth
    pop de
    ld a,e
    ld [wLoadedMonSpecies],a
    pop af ; rename only if exact old default name matched
    and a
    jr z,.publish
    call HighEvolutionNickPointer415I
    ld d,h
    ld e,l
    ld hl,wcd6d
    ld bc,NAME_LENGTH
    call CopyData
.publish
    call HighEvolutionPartyPointer415I
    ld d,h
    ld e,l
    ld hl,wLoadedMon
    ld bc,wPartyMon2 - wPartyMon1
    call CopyData
    ld a,[wWhichPokemon]
    ld e,a
    ld d,0
    ld hl,wPartySpecies
    add hl,de
    ld a,[wLoadedMonSpecies]
    ld [hl],a
    ld l,a
    ld h,1
    call MarkCandidateOwnedSeen415T
    and a
    ret
.badBoth
    pop de
    pop af
    scf
    ret
.badTarget
    pop de
    scf
    ret

HighEvolutionQuestion415I:
    text "Evolve this mon?"
    done
HighEvolutionSuccess415I:
    text "Evolution"
    line "complete!"
    prompt
