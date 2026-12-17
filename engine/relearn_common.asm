; REF-415Q: ordinary move candidate policy shared by packed legacy,
; regional two-byte and native three-byte learnset readers.
; Far-call ABI: D=ordinary move ID, E=0 preserve legacy duplicate rows,
; E=1 suppress duplicate native rows. A/BC/HL cannot carry far-call inputs.
; Selected party slot already validated by PrepareIdentityRelearnList415L.
; wExtendedMoveFlagsScratch is the selected mon's sidecar snapshot.
; Clobbers registers/flags; callers preserve their own ROM cursor/level state.
; No banked table reads, no new scratch, no writes outside the NPC list.
AppendOrdinaryRelearnCandidate415Q::
    ld a,d
    and a
    ret z
    cp EXT_MOVE_SLOT_ESCAPE
    ret nc
    ld a,[wRelearnableMoves]
    cp MOVE_RELEARNER_MAX_MOVES
    ret nc
    push de
    ld a,[wWhichPokemon]
    ld hl,wPartyMon1Moves
    ld bc,wPartyMon2 - wPartyMon1
    call AddNTimes
    pop bc ; B=candidate, C=dedup policy
    ld a,[wExtendedMoveFlagsScratch]
    ld d,a
    ld e,NUM_MOVES
.known
    ld a,[hli]
    cp b
    jr nz,.nextKnown
    bit 0,d
    ret z ; an equal EXT ordinal is not the same move
.nextKnown
    srl d
    dec e
    jr nz,.known
    ld a,[wRelearnableMoves]
    ld e,a
    ld hl,wRelearnableMoves + 1
    ld a,c
    and a
    jr z,.index
.dedup
    ld a,e
    and a
    jr z,.append
    ld a,[hli]
    cp b
    ret z
    dec e
    jr .dedup
.index
    ld d,0
    add hl,de
.append
    ld [hl],b
    ld hl,wRelearnableMoves
    inc [hl]
    ret

; CY=handled for both regional and native callers. The packed legacy
; caller instead appends its separate true-EXT rows before terminating.
FinishOrdinaryRelearnList415Q::
    ld a,[wRelearnableMoves]
    ld e,a
    ld d,0
    ld hl,wRelearnableMoves + 1
    add hl,de
    ld [hl],$ff
    scf
    ret
ASSERT BANK(AppendOrdinaryRelearnCandidate415Q) == BANK(RegionalFormPrepareRelearnableMoveList)
