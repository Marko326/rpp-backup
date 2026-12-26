; REF-414E: live save/load connection, limited to the legacy species page.
; Header is explicitly a low-page snapshot (not a final v2 format marker).
; A saved legacy sidecar remains authoritative: old ROMs can overwrite it
; without updating the snapshot, even when native low bytes are identical.
; Never authorize a high-page species, never infer an extension bit from
; stale native bytes. No changes to legacy native SRAM/WRAM offsets.
DEF PARTY_SNAPSHOT_MAGIC0 EQU $e4
DEF PARTY_SNAPSHOT_MAGIC1 EQU $41
PartySpeciesSnapshotStart414E::

; HL=readable bytes, BC=length, DE=running CRC16. Zero length is allowed.
; Return DE=CRC, HL=end. CRC-16/CCITT-FALSE, polynomial $1021.
UpdateSpeciesSnapshotCRC414E::
    ld a,b
    or c
    ret z
.byte
    ld a,[hli]
    xor d
    ld d,a
    push bc
    ld b,8
.bit
    sla e
    rl d
    jr nc,.next
    ld a,e
    xor $21
    ld e,a
    ld a,d
    xor $10
    ld d,a
.next
    dec b
    jr nz,.bit
    pop bc
    dec bc
    ld a,b
    or c
    jr nz,.byte
    ret

; Bind all native saved party bytes, including OT/nickname, and the full
; candidate record to each other. Caller keeps SRAM bank 1 selected.
ComputePartySpeciesSnapshotCRC414E::
    ld hl,sPartyData
    ld bc,wPartyDataEnd - wPartyDataStart
    ld de,$ffff
    call UpdateSpeciesSnapshotCRC414E
    ld hl,sSpeciesPartyRecord414B
    ld bc,SPECIES_RECORD_BYTES
    jp UpdateSpeciesSnapshotCRC414E

; HL=party record, DE=authoritative legacy flags (six entries).
; Validate active identities are registered low page, and exact low-nibble
; flags agree. Native record/CRC validation is done separately by caller.
CheckLowPagePartySnapshot414E::
    inc hl
    ld b,[hl]
    inc hl
.loop
    ld a,b
    and a
    ret z
    ld a,[hli]
    and a
    jr z,.bad
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.bad
    ld a,[de]
    cp [hl]
    jr nz,.bad
    and MON_SIDECAR_LIVE_REJECT_MASK
    jr nz,.bad
    inc hl
    inc de
    dec b
    jr .loop
.bad
    scf
    ret

; SRAM already enabled. Invoked after the legacy native save + checksum
; and sidecar have been written. Refuse high/reserved flags in live data,
; including flags the legacy save would mask off. Header commits last.
CommitPartySpeciesSnapshot414E::
    xor a
    ld [sSpeciesIdentityHeader414B],a
    ld hl,wExtendedPartyMoveFlags
    ld b,PARTY_LENGTH
.flags
    ld a,[hli]
    and MON_SIDECAR_LIVE_REJECT_MASK
    ret nz
    dec b
    jr nz,.flags
    ld hl,sSpeciesPartyRecord414B
    ld de,sPartyData
    ld bc,sExtendedPartyMoveFlags
    xor a
    call BuildNativeSpeciesRecord414D
    ret c
    ld de,sExtendedPartyMoveFlags
    call CheckLowPagePartySnapshot414E
    ret c
    call ComputePartySpeciesSnapshotCRC414E
    ld hl,sSpeciesIdentityHeader414B + 2
    ld [hl],e
    inc hl
    ld [hl],d
    ld a,PARTY_SNAPSHOT_MAGIC1
    ld [sSpeciesIdentityHeader414B + 1],a
    ld a,PARTY_SNAPSHOT_MAGIC0
    ld [sSpeciesIdentityHeader414B],a
    ret

; Check header, complete native record and binding CRC, and compare with
; legacy flags ALREADY loaded into live party memory. A malformed/absent
; low-page snapshot never changes an existing legacy load outcome.
ValidatePartySpeciesSnapshot414E::
    ld a,[sSpeciesIdentityHeader414B]
    cp PARTY_SNAPSHOT_MAGIC0
    jr nz,.bad
    ld a,[sSpeciesIdentityHeader414B + 1]
    cp PARTY_SNAPSHOT_MAGIC1
    jr nz,.bad
    ld hl,sSpeciesPartyRecord414B
    ld de,sPartyData
    xor a
    call MatchNativeSpeciesRecord414D
    ret c
    ld de,wExtendedPartyMoveFlags
    call CheckLowPagePartySnapshot414E
    ret c
    call ComputePartySpeciesSnapshotCRC414E
    ld hl,sSpeciesIdentityHeader414B + 2
    ld a,[hli]
    cp e
    jr nz,.bad
    ld a,[hl]
    cp d
    jr nz,.bad
    and a
    ret
.bad
    scf
    ret

; Real load hook. Keep legacy fallback in low-page mode (only). On a valid
; snapshot, restore active flags using the record; inactive legacy slots are
; intentionally left unchanged. A high-page format must NOT use this loader.
LoadPartySpeciesSnapshot414E::
    call LoadLegacyPartyMoveFlags414E
    call ValidatePartySpeciesSnapshot414E
    ret c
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
PartySpeciesSnapshotEnd414E::
ASSERT PartySpeciesSnapshotEnd414E - PartySpeciesSnapshotStart414E <= $200
ASSERT BANK(LoadLegacyPartyMoveFlags414E) == BANK(CommitPartySpeciesSnapshot414E)
ASSERT BANK(BuildNativeSpeciesRecord414D) == BANK(CommitPartySpeciesSnapshot414E)
