; REF-415P: full-width registered National Dex list foundation.
; Same bank as the codec and the canonical National mapping. No new RAM,
; no live menu migration. Unregistered planned rows never become visible.
; All public results are HL, carry set on invalid input. BC/DE scratch.

; DE=one-based compact registered row; HL=full internal species identity.
RegisteredNationalDexRowToSpecies415P::
    ld b,d
    ld c,e
    ld a,b
    or c
    jr z,InvalidRegisteredNationalRow415P
    ld hl,NationalDexToIdentityTable414S
.loop
    call NextRegisteredNationalSpecies415P
    jr c,InvalidRegisteredNationalRow415P
    dec bc
    ld a,b
    or c
    jr nz,.loop
    ld h,d
    ld l,e
    ret

; HL=registered row count (including zero); carry clear.
RegisteredNationalDexCount415P::
    ld bc,0
    jr ScanRegisteredNationalRows415P

; DE=full internal identity; HL=one-based compact registered row.
RegisteredSpeciesToNationalRow415P::
    ld b,d
    ld c,e
    ld a,b
    or c
    jr z,InvalidRegisteredNationalRow415P
ScanRegisteredNationalRows415P::
    ld hl,NationalDexToIdentityTable414S
    ld de,0
    push de ; registered row count
.loop
    call NextRegisteredNationalSpecies415P
    jr c,.end
    ld a,d
    cp b
    jr nz,.count
    ld a,e
    cp c
.count
    pop de
    inc de ; preserve comparison flags
    push de
    jr nz,.loop
    pop hl
    and a
    ret
.end
    pop hl
    ld a,b
    or c
    ret z ; count mode: BC=0
InvalidRegisteredNationalRow415P::
    ld hl,0
    scf
    ret

; HL=max visible row, DE=scroll, B=viewport row (0..6).
; Full-width selection, without writing legacy 8-bit UI globals.
RegisteredNationalDexSelected415P::
    ; The caller's visible maximum must itself be a registered row.
    push hl
    push de
    push bc
    ld d,h
    ld e,l
    call RegisteredNationalDexRowToSpecies415P
    pop bc
    pop de
    pop hl
    jr c,InvalidRegisteredNationalRow415P
    call ValidateSpeciesDexWindow414J
    ret c
    ld d,h
    ld e,l
    jp RegisteredNationalDexRowToSpecies415P

; Private iterator. HL points at a word in the canonical table (or its end).
; Returns HL=next table pointer and DE=registered identity; preserves BC.
; End is exclusive. No interpretation of Seen/Owned bits as registration.
NextRegisteredNationalSpecies415P::
.loop
    ld a,h
    cp HIGH(IdentityToNationalDexTable414S)
    jr nz,.read
    ld a,l
    cp LOW(IdentityToNationalDexTable414S)
    jr z,.end
.read
    ld a,[hli]
    ld e,a
    ld a,[hli]
    ld d,a
    cp 2
    jr nc,.loop
    push bc
    push hl
    ld c,0
    and a
    jr z,.check
    ld c,MON_SIDECAR_SPECIES_MASK
.check
    ld a,e
    call ResolveRegisteredSpeciesIdentity414A
    pop hl
    pop bc
    jr c,.loop
    ret
.end
    ld de,0
    scf
    ret

; REF-415V: checked read-only list status. DE=one-based registered row;
; result HL=complete identity, DE=flags (bit 0 Seen, bit 1 Owned).
; On failure both outputs zero, CY set; no alias or partial flags.
RegisteredNationalDexRowStatus415V::
    call RegisteredNationalDexRowToSpecies415P
    jr c,InvalidNationalDexStatus415V
    jr ReadNationalDexStatus415V

; Same inputs as RegisteredNationalDexSelected415P, same status result.
RegisteredNationalDexSelectedStatus415V::
    call RegisteredNationalDexSelected415P
    jr c,InvalidNationalDexStatus415V
ReadNationalDexStatus415V::
    push hl
    ld b,1
    call TestRegisteredDexField415V
    pop hl
    jr c,InvalidNationalDexStatus415V
    ld de,0
    jr z,.seenReady
    inc e
.seenReady
    push de
    push hl
    ld b,0
    call TestRegisteredDexField415V
    pop hl
    pop de
    jr c,InvalidNationalDexStatus415V
    jr z,.done
    set 1,e
.done
    and a
    ret
InvalidNationalDexStatus415V::
    ld hl,0
    ld de,0
    scf
    ret

; Highest Seen compact registered row (HL=0 if none), not the highest
; internal identity or National number. Iterate once, not one full table
; scan per row. Owned is not substituted for Seen. No cursor mutation.
HighestRegisteredNationalSeen415V::
    ld hl,NationalDexToIdentityTable414S
    ld bc,0
    ld de,0
    push de ; greatest Seen row so far
.loop
    call NextRegisteredNationalSpecies415P
    jr c,.done
    inc bc
    push hl ; next table word
    push bc ; current compact row
    ld h,d
    ld l,e
    ld b,1
    call TestRegisteredDexField415V
    pop bc
    pop hl
    jr c,.bad
    jr z,.loop
    pop de
    push bc
    jr .loop
.done
    pop hl
    and a
    ret
.bad
    pop hl
    jp InvalidRegisteredNationalRow415P

; REF-415W: adjacent Seen identity for future full-width Info navigation.
; DE=current full registered identity (Seen is not required for the anchor).
; HL=adjacent Seen identity, CY clear; no neighbour or invalid anchor ->
; HL=0/CY. No wrapping, no legacy UI writes. Each search is one forward
; traversal of the canonical registered table. Both share the old bit test.
RegisteredNationalDexPreviousSeen415W::
    ld b,d
    ld c,e
    ld hl,0
    push hl ; previous Seen identity, initially none
    ld hl,NationalDexToIdentityTable414S
.loop
    call NextRegisteredNationalSpecies415P
    jr c,.bad
    ld a,d
    cp b
    jr nz,.candidate
    ld a,e
    cp c
    jr z,.found
.candidate
    call TestNationalIteratorSeen415W
    jr c,.bad
    jr z,.loop
    pop af ; discard previous identity (flags no longer needed)
    push de
    jr .loop
.found
    pop hl
    ld a,h
    or l
    jp z,InvalidRegisteredNationalRow415P
    ret
.bad
    pop hl
    jp InvalidRegisteredNationalRow415P

RegisteredNationalDexNextSeen415W::
    ld b,d
    ld c,e
    ld hl,NationalDexToIdentityTable414S
.anchor
    call NextRegisteredNationalSpecies415P
    jp c,InvalidRegisteredNationalRow415P
    ld a,d
    cp b
    jr nz,.anchor
    ld a,e
    cp c
    jr nz,.anchor
.next
    call NextRegisteredNationalSpecies415P
    jp c,InvalidRegisteredNationalRow415P
    call TestNationalIteratorSeen415W
    jp c,InvalidRegisteredNationalRow415P
    jr z,.next
    ld h,d
    ld l,e
    ret

; Preserve iterator pointer, anchor and candidate. Keep the original
; Seen test flags, including an invalid-field CY, across the restores.
TestNationalIteratorSeen415W::
    push hl
    push bc
    push de
    ld h,d
    ld l,e
    ld b,1
    call TestRegisteredDexField415V
    pop de
    pop bc
    pop hl
    ret

; REF-415Y: common full-identity step, safe DE-only far-call input.
; D bit 7 encodes UP; the remaining word is the real anchor identity.
StepNationalDexInfo415Y::
    bit 7,d
    res 7,d
    jp nz,RegisteredNationalDexPreviousSeen415W
    jp RegisteredNationalDexNextSeen415W

; DE=next complete identity, already validated by the shared navigator.
QueueNationalDexTransition415Y::
    set 6,d
WriteNativeDexView415Y::
    ld hl,wNativeDexView415X
    jp WriteNationalDexWord415X

; REF-415Z: the live list is drawn in registered-row order. Reuse the
; existing view word as a short-lived table cursor while the list is open;
; ShowNationalDexInfo415Y replaces it with the complete viewed identity
; before any detail renderer reads it. No additional WRAM is allocated.
; DE=zero-based registered-row offset. Store the table pointer for the first
; visible row; carry is set only when the requested offset exceeds the list.
InitNationalDexListCursor415Z::
    ld b,d
    ld c,e
    ld hl,NationalDexToIdentityTable414S
.loop
    ld a,b
    or c
    jr z,.store
    call NextRegisteredNationalSpecies415P
    jr c,.storeInvalid
    dec bc
    jr .loop
.store
    ld d,h
    ld e,l
    jp WriteNativeDexView415Y
.storeInvalid
    ld d,h
    ld e,l
    call WriteNativeDexView415Y
    scf
    ret

; Return HL=next registered identity, DE=Seen/Owned flags; carry if exhausted.
; The cursor advances once per row and is stored in the existing bank-3 view
; word. Status is read only after a valid full identity has been resolved.
NextNationalDexListCursor415Z::
    ld de,wNativeDexView415X
    call ReadNationalDexWord415X
    call NextRegisteredNationalSpecies415P
    jp c,InvalidRegisteredNationalRow415P
    push de ; complete identity
    ld d,h
    ld e,l ; next canonical-table pointer
    call WriteNativeDexView415Y
    pop hl ; complete identity
    jp ReadNationalDexStatus415V
