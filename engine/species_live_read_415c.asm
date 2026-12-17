; REF-415C: selected native data/header consumers and real PC guards.
; Same-bank $70. No change to registration, WRAM/SRAM or Dex UI.
SpeciesLiveReadStart415C::

; Read selected identity after native data has been copied to wLoadedMon.
; A=0 legacy (retain original regional path), A=1 native, DE=full ID,
; C=full sidecar on validated high-format reads. CY invalid (never alias).
; Enemy/temporary contexts remain on their old routes.
ReadLoadedSpeciesPage415C::
    ld a,[wMonDataLocation]
    and a
    jr z,.party
    cp BOX_DATA
    jr z,.box
    cp DAYCARE_DATA
    jr z,.daycare
.legacy
    xor a
    ret
.party
    ld a,[wWhichPokemon]
    cp PARTY_LENGTH
    jr nc,.bad
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld a,[hl]
    and MON_SIDECAR_LIVE_REJECT_MASK
    jr nz,.partyNative
    ld a,[wLoadedMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.legacy
.partyNative
    ld a,[wWhichPokemon]
    call ReadPreparedPartySpecies415T
    ret c
    jr ConfirmLoadedSpecies415C
.daycare
    ld a,[wDayCareInUse]
    bit 3,a
    jr nz,.daycareNative
    ld a,[wLoadedMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.legacy
.daycareNative
    ld de,wDayCareInUse
    call ReadPreparedDayCareSpecies414N
    ret c
    jr ConfirmLoadedSpecies415C
.box
    ; No mutation of the optional legacy flags or high-format record.
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call ReadLoadedBoxPageSelected415C
    push bc
    push af
    call ExtendedPCDisableSRAM
    pop af
    pop bc
    pop hl ; saved audio byte in H; returned DE/C remain intact
    push af
    ld a,h
    ld [wHaltAudio],a
    pop af
    ret
.bad
    scf
    ret

; Bank 1 already selected. A=0 ordinary legacy, A=1 validated native.
; Valid high-format box may also contain a selected low-page mon.
ReadLoadedBoxPageSelected415C::
    call IsHighLiveCurrentBox415D
    jr c,.high
    ; The old optional box sidecar is not yet a native low-page reader.
    ld a,[wLoadedMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.bad
    xor a
    ret
.bad
    scf
    ret
.high
    ld hl,sLiveCurrentBoxMoveFlags415D
    call ValidateHighBoxSidecar415B
    ret c
    ; Validate the live native block, not the previous saved CRC: the
    ; current box can be changed in WRAM between explicit saves.
    ld a,[wWhichPokemon]
    call ReadPreparedLiveBoxSpecies415T
    ret c
ConfirmLoadedSpecies415C::
    ld a,[wLoadedMonSpecies]
    cp l
    jr nz,.bad
    call ClassifySelectedSpecies416F
    ret c
    ld d,h
    ld e,l
    ret
.bad
    scf
    ret

; Called by actual LoadMonData after the existing native struct copy.
; Preserve legacy regional-form carry semantics and DE. Native success
; uses its own native header. A malformed native context cannot load a low
; alias; clear the stale header and return CY (registration remains closed).
LoadSelectedMonHeader415C::
    push de
    call ReadLoadedSpeciesPage415C
    jr c,.bad
    and a
    jr z,.legacy
    call MaterializeStagedSpeciesHeader414L
    jr c,.bad
    pop de
    and a
    ret
.legacy
    pop de
    jpba RegionalFormLoadLoadedMonHeader
.bad
    xor a
    ld hl,wMonHeader
    ld bc,wMonHPicBank + 1 - wMonHeader
    call FillMemory
    pop de
    scf
    ret

; Whole active legacy party validation before destructive transfer.
; No new high registration: even a high bit on a nonselected slot fails.
CheckLegacyPartyRoster415C::
    ld hl,wPartyCount
    ld b,PARTY_LENGTH
    call CheckTransferRosterList414N
    ret c
    ld a,[wPartyCount]
.loop
    and a
    ret z
    dec a
    push af
    call ReadPreparedPartySpecies415T
    jr c,.bad
    call RequireLegacyTransferSpecies414N
    jr c,.bad
    pop af
    jr .loop
.bad
    pop af
    scf
    ret

CheckLegacyPartyAppend415C::
    ld a,[wPartyCount]
    cp PARTY_LENGTH
    jr nc,.bad
    jp CheckLegacyPartyRoster415C
.bad
    scf
    ret

; Check every current-box list/struct pair, including nonselected slots.
; LocatePreparedRosterSlot does not dereference the sidecar pointer, so
; this is safe before SRAM is opened. The old mask checks still follow.
CheckLegacyBoxStructs415C::
    ld hl,wNumInBox
    ld b,MONS_PER_BOX
    call CheckTransferRosterList414N
    ret c
    ld a,[wNumInBox]
.loop
    and a
    ret z
    dec a
    push af
    ld b,1
    ld de,wNumInBox
    ld hl,sLiveCurrentBoxMoveFlags415D
    call LocatePreparedRosterSlot414N
    jr c,.bad
    pop af
    jr .loop
.bad
    pop af
    scf
    ret

; Release used to bypass the MoveMon preflight and could mutate native
; data even when high-format box sidecars were deliberately protected.
; Use withdrawal's read-only source check (no destination capacity check).
; Preserve the caller's move type; return CY before native removal on error.
TryReleaseCurrentBoxMon415C::
    ld a,[wMoveMonType]
    push af
    xor a
    ld [wMoveMonType],a
    call CheckCurrentBoxTransfer414N
    push af
    pop bc
    pop af
    ld [wMoveMonType],a
    push bc
    pop af
    ret c
    ld a,1
    ld [wRemoveMonFromBox],a
    call RemovePokemon
    and a
    ret
SpeciesLiveReadEnd415C::
ASSERT SpeciesLiveReadEnd415C - SpeciesLiveReadStart415C <= $200
