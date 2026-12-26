; REF-415A: real party save/load routing for the mandatory high-page record.
; Bank 1 SRAM already selected; caller owns the native save transaction.
; No high-page gameplay authorization: the normal registration gate still
; rejects high identities. No new SRAM or WRAM locations.
; A separate signature in the existing move-sidecar header identifies high
; saves even if the primary high header is damaged. Downgrade is unsupported.
DEF HIGH_PARTY_FLAGS_MAGIC0_415A EQU $d5
DEF HIGH_PARTY_FLAGS_MAGIC1_415A EQU $6a

SpeciesPartyPersistenceStart415A::
; Replaces the old optional-header invalidation, before copying native party.
; Mark pending BEFORE changing the native low bytes if any active slot has
; high/reserved flags. Invalid high input must not become a legacy save.
InvalidatePartySpeciesSnapshot414E::
    ld a,[wPartyCount]
    cp PARTY_LENGTH + 1
    jr c,.count
    ld a,PARTY_LENGTH
.count
    ld b,a
    ld hl,wExtendedPartyMoveFlags
.loop
    ld a,b
    and a
    jr z,.legacy
    ld a,[hli]
    and MON_SIDECAR_LIVE_REJECT_MASK
    jr nz,.high
    dec b
    jr .loop
.legacy
    xor a
    ld [sSpeciesIdentityHeader414B],a
    ret
.high
    ld hl,sSpeciesIdentityHeader414B
    jp BeginHighSpeciesSnapshot414M

; Mandatory format detection. Either independent signature is enough to
; prohibit legacy fallback; validation requires BOTH intact signatures.
IsHighPartySave415A::
    ld hl,sSpeciesIdentityHeader414B
    call IsHighSpeciesHeader414M
    ret c
    ld a,[sExtendedPartyFlagsMagic0]
    cp HIGH_PARTY_FLAGS_MAGIC0_415A
    jr nz,.legacy
    ld a,[sExtendedPartyFlagsMagic1]
    cp HIGH_PARTY_FLAGS_MAGIC1_415A
    jr nz,.legacy
    scf
    ret
.legacy
    and a
    ret

; Actual legacy sidecar write remains byte-identical for ordinary saves.
; For high format, keep the four move bits as independent redundancy, but
; mark them with a different signature. The full fifth bit is in the record.
SavePartyMoveFlags415A::
    ld hl,sSpeciesIdentityHeader414B
    call IsHighSpeciesHeader414M
    jp nc,SaveLegacyPartyMoveFlags414E
    call SaveLegacyPartyMoveFlags414E
    ld a,HIGH_PARTY_FLAGS_MAGIC1_415A
    ld [sExtendedPartyFlagsMagic1],a
    ld a,HIGH_PARTY_FLAGS_MAGIC0_415A
    ld [sExtendedPartyFlagsMagic0],a
    ret

; Called only after structural/native/CRC record validation (or build).
; Confirm the second signature, all six saved low masks and XOR checksum,
; and equality of each active low mask to the complete record's move bits.
CheckHighPartyMoveFlags415A::
    ld a,[sExtendedPartyFlagsMagic0]
    cp HIGH_PARTY_FLAGS_MAGIC0_415A
    jr nz,.bad
    ld a,[sExtendedPartyFlagsMagic1]
    cp HIGH_PARTY_FLAGS_MAGIC1_415A
    jr nz,.bad
    ld hl,sExtendedPartyMoveFlags
    ld b,PARTY_LENGTH
    ld c,EXT_PARTY_CHECK_SEED
.check
    ld a,[hli]
    cp MON_SIDECAR_MOVE_MASK + 1
    jr nc,.bad
    xor c
    ld c,a
    dec b
    jr nz,.check
    ld a,[sExtendedPartyFlagsChecksum]
    cp c
    jr nz,.bad
    ld hl,sSpeciesPartyRecord414B + 1
    ld b,[hl]
    inc hl
    ld de,sExtendedPartyMoveFlags
.pair
    ld a,b
    and a
    ret z
    inc hl
    ld a,[hli]
    and MON_SIDECAR_MOVE_MASK
    ld c,a
    ld a,[de]
    cp c
    jr nz,.bad
    inc de
    dec b
    jr .pair
.bad
    scf
    ret

; Real save hook: low-page optional snapshot unchanged; high-page record
; MUST seal with the pending marker last. A malformed candidate remains
; pending (unreadable), never eligible for a low-page recovery.
CommitPartySnapshot415A::
    call IsHighPartySave415A
    jp nc,CommitPartySpeciesSnapshot414E
    ld a,[sSpeciesIdentityHeader414B]
    cp HIGH_SNAPSHOT_PENDING_414M
    jr nz,.bad
    ld hl,sSpeciesPartyRecord414B
    ld de,sPartyData
    ld bc,wExtendedPartyMoveFlags
    xor a
    call BuildHighSpeciesSnapshot414M
    ret c
    push de
    call CheckHighPartyMoveFlags415A
    pop de
    ret c
    ld hl,sSpeciesIdentityHeader414B
    jp SealHighSpeciesSnapshot414M
.bad
    scf
    ret

; Read-only high format validator: structural/native identity, full native
; binding CRC, committed primary marker AND independent low-mask redundancy.
ValidateHighPartySnapshot415A::
    ; Reject interrupted or damaged signatures before reading the native block.
    ld a,[sSpeciesIdentityHeader414B]
    cp HIGH_SNAPSHOT_MAGIC0_414M
    jr nz,.bad
    ld a,[sSpeciesIdentityHeader414B + 1]
    cp HIGH_SNAPSHOT_MAGIC1_414M
    jr nz,.bad
    ld a,[sExtendedPartyFlagsMagic0]
    cp HIGH_PARTY_FLAGS_MAGIC0_415A
    jr nz,.bad
    ld a,[sExtendedPartyFlagsMagic1]
    cp HIGH_PARTY_FLAGS_MAGIC1_415A
    jr nz,.bad
    ld hl,sSpeciesPartyRecord414B
    ld de,sPartyData
    ld bc,sSpeciesIdentityHeader414B
    xor a
    call ValidateHighSpeciesSnapshot414M
    ret c
    jp CheckHighPartyMoveFlags415A
.bad
    scf
    ret

; Before ANY LoadSAV0/1/2 native copy, require actual gameplay registration,
; not merely data availability. In 415A the high samples still fail here.
; Once the common gate is deliberately opened, this path can restore them.
AuthorizeHighPartyLoad415A::
    call ValidateHighPartySnapshot415A
    ret c
    ld hl,sSpeciesPartyRecord414B + 1
    ld b,[hl]
    inc hl
.loop
    ld a,b
    and a
    ret z
    ld a,[hli]
    ld c,[hl]
    inc hl
    push hl
    call ResolveRegisteredSpeciesIdentity414A
    pop hl
    ret c
    dec b
    jr .loop

; Copy validated active pairs; zero inactive flags and transient move state.
; This helper validates independently and does NOT authorize gameplay. It
; is called by RestorePartySnapshot415A only AFTER the registration gate.
RestoreValidatedHighPartyFlags415A::
    call ValidateHighPartySnapshot415A
    ret c
    xor a
    ld [wExtendedLearningMoveOrdinal],a
    ld [wExtendedStatusMoveFlags],a
    ld [wExtendedActiveMoveOrdinal],a
    ld hl,wExtendedPartyMoveFlags
    ld bc,PARTY_LENGTH
    call FillMemory
    ld hl,sSpeciesPartyRecord414B + 1
    ld b,[hl]
    inc hl
    ld de,wExtendedPartyMoveFlags
.copy
    ld a,b
    and a
    ret z
    inc hl
    ld a,[hli]
    ld [de],a
    inc de
    dec b
    jr .copy

; Carry is now a mandatory high-format failure, NOT an optional low-page
; snapshot miss. No caller may proceed after a rejected high restore.
RestorePartySnapshot415A::
    call IsHighPartySave415A
    jr nc,.legacy
    call AuthorizeHighPartyLoad415A
    ret c
    jp RestoreValidatedHighPartyFlags415A
.legacy
    call LoadPartySpeciesSnapshot414E
    and a
    ret
SpeciesPartyPersistenceEnd415A::
ASSERT SpeciesPartyPersistenceEnd415A - SpeciesPartyPersistenceStart415A <= $200
ASSERT wPartyDataStart == wPartyCount
