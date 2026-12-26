; REF-415D: separate live PC sidecar from last committed save; actual five-bit
; transfer writers. Same bank $70. Existing global registration gate stays
; closed for high IDs until the complete capture/battle/save lifecycle is ready.
SpeciesLiveWriteStart415D::

; Bank 1 selected. Live record initialized from saved data or new game.
; Detect any raw high bit even with damaged magic; never normalize it away.
IsHighLiveCurrentBox415D::
    ld hl,sLiveCurrentBoxMoveFlags415D
    call IsHighBoxSidecar415B
    ret c
    ld b,MONS_PER_BOX
.scan
    ld a,[hli]
    and MON_SIDECAR_LIVE_REJECT_MASK
    jr nz,.high
    dec b
    jr nz,.scan
    and a
    ret
.high
    scf
    ret

; Save/Continue copies between disjoint 23-byte records. No old-format
; address shifts. Load guard already checked mandatory high saved data.
RestoreLiveCurrentBoxFlags415D::
    ld hl,sExtendedCurrentBoxMoveFlags
    ld de,sLiveCurrentBoxMoveFlags415D
    ld bc,MONS_PER_BOX + 3
    call CopyData
    call IsHighCurrentBox415B
    jr c,.high
    ; Invalid optional old mask has the same zero fallback as before.
    ld hl,sLiveCurrentBoxMoveFlags415D
    call ValidateExtendedStoredBox
    ret nc
    ld hl,sLiveCurrentBoxMoveFlags415D
    ld bc,MONS_PER_BOX
    xor a
    call FillMemory
    jp FinalizeLiveBoxFlags415D
.high
    ld hl,sLiveCurrentBoxMoveFlags415D
    jp ValidateHighBoxSidecar415B

; Before native save copy, retain a mandatory pending marker if either
; old committed data OR live data is high. Last-high removal may demote
; only after the native save and new low sidecar have actually been written.
BeginLiveCurrentBoxSnapshot415D::
    call IsHighCurrentBox415B
    jr c,.high
    call IsHighLiveCurrentBox415D
    jr c,.high
    xor a
    ld [sSpeciesCurrentBoxHeader414F],a
    ret
.high
    ld hl,sSpeciesCurrentBoxHeader414F
    jp BeginHighSpeciesSnapshot414M

; After native copy and checksum, publish sidecar and seal the matching
; snapshot. Low demotion is deliberately decided by the NEW live flags,
; not the old pending high header. No session writes to saved fields except here.
PublishLiveCurrentBoxSnapshot415D::
    call IsHighLiveCurrentBox415D
    push af
    ld hl,sLiveCurrentBoxMoveFlags415D
    ld de,sExtendedCurrentBoxMoveFlags
    ld bc,MONS_PER_BOX + 3
    call CopyData
    pop af
    jp c,SealCurrentBoxSnapshot415B
    call SealCurrentBoxSnapshot414F
    and a ; optional low snapshot may be absent, as before
    ret

; Existing low initializer is retained. Valid high sidecar is writable,
; malformed high sidecar must not be cleared. Called after native copy,
; so check sidecar format only, not the old count/list at this boundary.
PrepareLiveBoxMutation415D::
    call EnsureExtendedCurrentBoxFlags
    ret nc
    ld hl,sLiveCurrentBoxMoveFlags415D
    jp ValidateHighBoxSidecar415B

; Clear inactive flags after a successful append/removal. Both high and
; low representations use exactly one active slot per native roster entry.
FinalizeMutatedLiveBox415D::
    ld a,[wNumInBox]
    cp MONS_PER_BOX + 1
    jr nc,.bad
    ld e,a
    ld d,0
    ld hl,sLiveCurrentBoxMoveFlags415D
    add hl,de
    ld a,MONS_PER_BOX
    sub e
    ld b,a
.clearTail
    ld a,b
    and a
    jr z,FinalizeLiveBoxFlags415D
    xor a
    ld [hli],a
    dec b
    jr .clearTail
.bad
    scf
    ret

; Publish live signature last; no saved header changes here. Keep all five
; bits, not just the move nibble. Empty/last-high removal becomes low format.
FinalizeLiveBoxFlags415D::
    ld hl,sLiveCurrentBoxMoveFlags415D
    ld b,MONS_PER_BOX
    ld c,EXT_BOX_SEED
    ld d,0
.scan
    ld a,[hli]
    and MON_SIDECAR_RESERVED_MASK
    jr nz,.bad
    dec hl
    ld a,[hli]
    bit MON_SIDECAR_SPECIES_BIT,a
    jr z,.sum
    inc d
.sum
    xor c
    ld c,a
    dec b
    jr nz,.scan
    xor a
    ld [sLiveCurrentBoxMagic0415D],a
    ld [sLiveCurrentBoxMagic1415D],a
    ld a,c
    ld [sLiveCurrentBoxChecksum415D],a
    ld a,d
    and a
    jr nz,.high
    ld a,EXT_BOX_MAGIC_1
    ld [sLiveCurrentBoxMagic1415D],a
    ld a,EXT_BOX_MAGIC_0
    jr .publish
.high
    ld a,HIGH_BOX_MAGIC1_415B
    ld [sLiveCurrentBoxMagic1415D],a
    ld a,HIGH_BOX_MAGIC0_415B
.publish
    ld [sLiveCurrentBoxMagic0415D],a
    and a
    ret
.bad
    scf
    ret

; All active party pairs use the actual registration gate, not merely the
; storage catalog. While high registration is closed this is still low-only.
CheckRegisteredPartyRoster415D::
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
    ld a,l
    call ResolveRegisteredSpeciesIdentity414A
    jr c,.bad
    pop af
    jr .loop
.bad
    pop af
    scf
    ret

CheckRegisteredPartyAppend415D::
    ld a,[wPartyCount]
    cp PARTY_LENGTH
    jr nc,.bad
    jp CheckRegisteredPartyRoster415D
.bad
    scf
    ret

; Current high box is already selected in SRAM. Validate all active pairs,
; tail, format and registration before the stock native copy. Deposit has
; no selected box source; withdraw/release compare the selected low byte.
CheckHighLiveBoxTransfer415D::
    call PreflightLiveCurrentBox415B
    ret c
    ld a,[wMoveMonType]
    and a
    ret nz
    ld a,[wWhichPokemon]
    call ReadPreparedLiveBoxSpecies415T
    ret c
    jp CheckTransferSelectedByte414N

SpeciesLiveWriteEnd415D::
ASSERT SpeciesLiveWriteEnd415D - SpeciesLiveWriteStart415D <= $200
