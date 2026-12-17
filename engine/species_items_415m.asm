; REF-415M: strict registered party header for item/teaching consumers.
; Unlike the legacy regional header ABI, CY here always means failure.
; Selected slot wWhichPokemon, DE preserved, BC/HL/A scratch.
LoadRegisteredPartyHeader415M::
    push de
    call ReadRegisteredSelectedParty415L
    jr c,.done
    push af ; classifier, not the high bit
    ld a,l
    ld [wd0b5],a
    pop af
    and a
    jr z,.legacy
    ld d,h
    ld e,l
    call MaterializeStagedSpeciesHeader414L
.done
    pop de
    ret
.legacy
    callba RegionalFormLoadPartyMonHeader
    and a ; legacy carry describes form, not validity
    jr .done

; D=chosen party slot, E=item scratch; preserve DE and original Bag slot.
; No persistent writes. On success publish level and species scratch for
; existing vitamin/candy stat and experience calculation. On failure do
; not let caller consume item or recalculate with a stale header.
PrepareVitaminTarget415M::
    push de
    ld a,[wWhichPokemon]
    push af
    ld a,d
    ld [wWhichPokemon],a
    call LoadRegisteredPartyHeader415M
    jr c,.restore
    ld a,[wWhichPokemon]
    ld hl,wPartyMon1Level
    ld bc,wPartyMon2 - wPartyMon1
    call AddNTimes
    ld a,[hl]
    and a
    jr z,.badLevel
    cp MAX_LEVEL + 1
    jr nc,.badLevel
    ld [wCurEnemyLVL],a
    ld a,[wd0b5]
    ld [wd11e],a
    and a
.restore
    pop bc ; saved A=Bag slot; keep result flags instead of POP AF
    ld a,b
    ld [wWhichPokemon],a
    pop de
    ret
.badLevel
    scf
    jr .restore

; Reject malformed teaching selectors before any header access. The tutor
; search itself is also bounded at the real 32-entry table in bank $04.
LoadRegisteredTMHeader415M::
    ld a,[wSelectedMachineIndex]
    dec a
    cp 55
    jr nc,InvalidTeachingTarget415M
    jr LoadRegisteredPartyHeader415M

LoadRegisteredTutorHeader415M::
    ld a,[wMoveNum]
    and a
    jr z,InvalidTeachingTarget415M
    jr LoadRegisteredPartyHeader415M
InvalidTeachingTarget415M::
    scf
    ret
