; REF-415J: legacy-only external formats must not serialize a high alias.
; No persistent format or registration changes. Same bank as the roster gates.
SpeciesBoundariesStart415J::

; Nonempty, structurally valid, low-page party. HOF does not store moves.
CheckLegacyNonemptyParty415J::
    ld a,[wPartyCount]
    and a
    jr z,.bad
    jp CheckLegacyPartyRoster415C
.bad
    scf
    ret

; Link wire format includes neither the ninth bit nor extended move flags.
; Check only active slots, not irrelevant stale bytes past the terminator.
CheckLegacyLinkParty415J::
    call CheckLegacyNonemptyParty415J
    ret c
    ld a,[wPartyCount]
    ld b,a
    ld hl,wExtendedPartyMoveFlags
.loop
    ld a,[hli]
    and a
    jr nz,.bad
    dec b
    jr nz,.loop
    and a
    ret
.bad
    scf
    ret

; Z=missing Pokedex, CY=incompatible party, NZ/NC=admitted. No serial I/O.
CheckCableClubAdmission415J::
    CheckEvent EVENT_GOT_POKEDEX
    jr z,.noDex
    call CheckLegacyLinkParty415J
    jr c,.bad
    ld a,1
    and a
    ret
.noDex
    xor a
    ret
.bad
    ld hl,LegacyLinkPartyText415J
    call PrintText
    scf
    ret

; Recheck at the actual serialization boundary, including repeat trades.
; Own the original six-byte preamble initialization on success.
PrepareLegacyLinkTransfer415J::
    call CheckLegacyLinkParty415J
    jr c,.bad
    ld hl,wSerialPlayerDataBlock
    ld a,SERIAL_PREAMBLE_BYTE
    ld b,6
.loop
    ld [hli],a
    dec b
    jr nz,.loop
    and a
    ret
.bad
    callba CloseLinkConnection
    callba ReturnToCableClubRoom
    scf
    ret

; Always run the original ending setup/player segment; the guarded record
; block below alone decides if the eight-bit roster can be written.
; Return CY to the credits caller if no legacy record was made.
AnimateLegacyHallOfFame415J::
    callba AnimateHallOfFame
    jp CheckLegacyNonemptyParty415J

; Called before the party display loop and before incrementing the count.
; Preserve old records on rejection; keep the stock saturating team counter.
BeginLegacyHallOfFameRecord415J::
    call CheckLegacyNonemptyParty415J
    ret c
    ld hl,wNumHoFTeams
    ld a,[hl]
    inc a
    jr z,.done
    inc [hl]
.done
    and a
    ret

; REF-415K: require a registered occupied Lady before any save write.
CheckSaveDayCare415J::
    ld a,[wDayCareInUse]
    bit 0,a
    jr nz,.occupied
    and a
    ret
.occupied
    jp CheckRegisteredDayCare415K

; Per-step fast path: low-page check or full registered high-page check.
; Keep the historic $500000 ceiling, but make it genuinely saturating.
; Called after the existing bit-0 occupancy check. No expensive header load.
IncrementLegacyDayCareExp415J::
    ld a,[wDayCareInUse]
    bit 0,a
    ret z
    bit 3,a
    jr z,.low
    call CheckRegisteredDayCare415K
    ret c
    jr .grow
.low
    ld a,[wDayCareMonSpecies]
    and a
    ret z
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    ret nc
.grow
    ld hl,wDayCareMonExp
    ld a,[hl]
    cp $50
    ret nc
    inc hl
    inc hl
    inc [hl]
    ret nz
    dec hl
    inc [hl]
    ret nz
    dec hl
    inc [hl]
    ret
LegacyLinkPartyText415J:
    text "This party cannot"
    line "use the old link"
    cont "format.@@"

SpeciesBoundariesEnd415J::
ASSERT SpeciesBoundariesEnd415J - SpeciesBoundariesStart415J <= $100
