; REF-414M: explicit high-page storage format, not gameplay registration.
; Same-bank CALL ABI; caller selects SRAM (or supplies disjoint RAM buffers).
; Native data and old move-only sidecars are never modified by these codecs.
; A high-page snapshot is mandatory, not an optional legacy fallback.
DEF HIGH_SNAPSHOT_MAGIC0_414M EQU $e5
DEF HIGH_SNAPSHOT_PENDING_414M EQU $e6
DEF HIGH_SNAPSHOT_MAGIC1_414M EQU $4d

SpeciesHighSnapshotStart414M::
; A=low byte, C=sidecar. Only real native catalog samples and existing
; low-page species qualify for STORAGE. Not the live registration gate.
; HL=full ID, BC/DE preserved. CY invalid, HL=0.
ResolveStorageSpeciesIdentity414M::
    call DecodeCandidateSpeciesIdentity414A
    ret c
    ld a,h
    and a
    jr nz,.high
    ld a,l
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.bad
    and a
    ret
.high
    ld a,l
    cp LOW(STAGED_SNUBBULL_414J)
    jr z,.good
    cp LOW(STAGED_GRANBULL_414J)
    jr nz,.bad
.good
    and a
    ret
.bad
    ld hl,0
    scf
    ret

; HL=structurally validated record. Require at least one high identity;
; every active pair must have real data. HL preserved, BC/D clobbered.
CheckHighSpeciesRecord414M::
    push hl
    inc hl
    ld b,[hl]
    inc hl
    ld d,0
.loop
    ld a,b
    and a
    jr z,.end
    ld a,[hli]
    ld c,[hl]
    inc hl
    push hl
    call ResolveStorageSpeciesIdentity414M
    pop hl
    jr c,.bad
    bit MON_SIDECAR_SPECIES_BIT,c
    jr z,.next
    inc d
.next
    dec b
    jr .loop
.end
    ld a,d
    and a
    jr z,.bad
    pop hl
    ret
.bad
    pop hl
    scf
    ret

; DE=packed Lady state, names, native struct. Only occupied high-page Lady
; may use this format. Return A=1, C=full sidecar, DE=struct, HL preserved.
ReadHighDayCareNative414M::
    ld a,[de]
    and $09
    cp $09
    jr nz,.bad
    ld a,[de]
    call DecodePackedDayCareSidecar414G
    ld c,a
    push hl
    ld hl,wDayCareMon - wDayCareInUse
    add hl,de
    ld d,h
    ld e,l
    pop hl
    ld a,1
    and a
    ret
.bad
    scf
    ret

; A=domain 0..14, HL=44B record, DE=whole native block, BC=full sidecars
; (Lady uses packed native state instead). Caller must first mark the
; separate header pending. Returns HL=record, DE=binding CRC, CY invalid.
BuildHighSpeciesSnapshot414M::
    cp SPECIES_RECORD_DAYCARE + 1
    jr nc,.bad
    push af
    push de
    cp SPECIES_RECORD_DAYCARE
    jr z,.daycare
    call BuildNativeSpeciesRecord414D
    jr .built
.daycare
    call ReadHighDayCareNative414M
    jr c,.built
    call BuildNativeDayCareRecord414D
.built
    pop de
    jr c,.badPop
    push de
    call CheckHighSpeciesRecord414M
    pop de
    jr c,.invalidate
    pop af
    jp ComputeHighSpeciesBinding414M
.invalidate
    ld [hl],$ff
.badPop
    pop af
.bad
    scf
    ret

; A=expected domain, HL=record, DE=native, BC=separate 4B header.
; Full read-only validation. HL preserved; CY set for *any* mismatch.
; A failed high-format read must never fall back to a legacy low byte.
ValidateHighSpeciesSnapshot414M::
    push bc
    call MatchHighSpeciesSnapshot414M
    pop bc
    ret c
    push hl
    ld h,b
    ld l,c
    call CheckHighSpeciesHeader414M
    pop hl
    ret

; Same inputs except BC unused. Verify native count/list/structs, all
; registered storage identities and the packed Lady flag (if applicable).
; Return DE=binding CRC, HL preserved, CY invalid. Does not check header.
MatchHighSpeciesSnapshot414M::
    cp SPECIES_RECORD_DAYCARE + 1
    jr nc,.bad
    push af
    push de
    cp SPECIES_RECORD_DAYCARE
    jr z,.daycare
    call MatchNativeSpeciesRecord414D
    jr .matched
.daycare
    call ReadHighDayCareNative414M
    jr c,.matched
    push bc
    call MatchNativeDayCareRecord414D
    pop bc
    jr c,.matched
    push hl
    inc hl
    inc hl
    inc hl
    ld a,[hl]
    cp c
    pop hl
    jr z,.matched
    scf
.matched
    pop de
    jr c,.badPop
    push de
    call CheckHighSpeciesRecord414M
    pop de
    jr c,.badPop
    pop af
    jp ComputeHighSpeciesBinding414M
.badPop
    pop af
.bad
    scf
    ret

; A=validated domain, HL=record, DE=whole native block. Bind the ENTIRE
; native block (including names, OT, moves, HP etc.) and 44 record bytes.
; Return DE=CRC16, HL preserved, CY clear. No writes.
ComputeHighSpeciesBinding414M::
    ld bc,wPartyDataEnd - wPartyDataStart
    and a
    jr z,.length
    ld bc,wBoxDataEnd - wBoxDataStart
    cp SPECIES_RECORD_DAYCARE
    jr nz,.length
    ld bc,wDayCareMon2Name - wDayCareInUse
.length
    push hl
    ld h,d
    ld l,e
    ld de,$ffff
    call UpdateSpeciesSnapshotCRC414E
    pop hl
    push hl
    ld bc,SPECIES_RECORD_BYTES
    call UpdateSpeciesSnapshotCRC414E
    pop hl
    and a
    ret

; HL=header. Begin before altering native/record data. A pending high
; marker is deliberately distinct from a missing legacy optional record.
BeginHighSpeciesSnapshot414M::
    inc hl
    ld [hl],HIGH_SNAPSHOT_MAGIC1_414M
    dec hl
    ld [hl],HIGH_SNAPSHOT_PENDING_414M
    ret

; HL=header, DE=CRC from successful BuildHighSpeciesSnapshot414M.
; Only pending headers may be sealed. Write the commit marker LAST.
SealHighSpeciesSnapshot414M::
    ld a,[hli]
    cp HIGH_SNAPSHOT_PENDING_414M
    jr nz,.bad
    ld a,[hli]
    cp HIGH_SNAPSHOT_MAGIC1_414M
    jr nz,.bad
    ld [hl],e
    inc hl
    ld [hl],d
    dec hl
    dec hl
    dec hl
    ld [hl],HIGH_SNAPSHOT_MAGIC0_414M
    and a
    ret
.bad
    scf
    ret

; HL=header, DE=expected CRC. Pending or legacy magic is not valid.
CheckHighSpeciesHeader414M::
    ld a,[hli]
    cp HIGH_SNAPSHOT_MAGIC0_414M
    jr nz,.bad
    ld a,[hli]
    cp HIGH_SNAPSHOT_MAGIC1_414M
    jr nz,.bad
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

; HL=header. CY means committed OR interrupted high format. Legacy paths
; must reject these BEFORE any low-byte interpretation or destructive copy.
IsHighSpeciesHeader414M::
    ld a,[hli]
    cp HIGH_SNAPSHOT_MAGIC0_414M
    jr z,.check
    cp HIGH_SNAPSHOT_PENDING_414M
    jr nz,.no
.check
    ld a,[hl]
    cp HIGH_SNAPSHOT_MAGIC1_414M
    jr nz,.no
    scf
    ret
.no
    and a
    ret

; Bank 1 selected; called by actual Continue / direct LoadSAV2 before copy.
RejectHighSpeciesMainSave414M::
    call IsHighPartySave415A
    jr nc,.box
    call AuthorizeHighPartyLoad415A
    ret c
.box
    call IsHighCurrentBox415B
    jr nc,.daycare
    call AuthorizeHighCurrentBox415B
    ret c
.daycare
    jp AuthorizeSavedDayCare415K

; Check six 4-byte headers in the already selected SRAM bank. No writes.
; CY if any record is committed/pending. Shared by both stored-box banks.
RejectHighSpeciesStoredBank414M::
    ld hl,sSpeciesStoredBoxHeadersBank2_414F
    ld b,NUM_BOXES / 2
.loop
    call IsHighSpeciesHeader414M
    ret c
    inc hl
    inc hl
    inc hl
    dec b
    jr nz,.loop
    and a
    ret

; Before ChangeBox can initialize, copy or empty any stored box, check all
; 12 headers. Until the full high-page switch exists, cancel on any marker.
; Caller has no SRAM bank selected. Preserve audio state, close SRAM on
; every path. No writes to any saved box or identity record.
RejectHighSpeciesStoredBoxes414M::
    call PreflightLiveHighParty415B
    ret c
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call PreflightLiveCurrentBox415B
    jr c,.done
    ld a,[wCurrentBoxNum]
    and $7f
    cp NUM_BOXES
    jr nc,.badIndex
    ld a,2
    ld [MBC1SRamBank],a
    xor a
    call CheckStoredBankForSwitch415B
    jr c,.done
    ld a,3
    ld [MBC1SRamBank],a
    ld a,NUM_BOXES / 2
    call CheckStoredBankForSwitch415B
    jr .done
.badIndex
    scf
.done
    push af
    call ExtendedPCDisableSRAM
    pop bc
    pop af
    ld [wHaltAudio],a
    push bc
    pop af
    ret

; High-aware recovery into a caller-owned buffer: A=domain, HL=record,
; DE=native, BC=header. Returns HL=first pair, A=active count (CY clear).
; The caller can copy flags from HL+1, HL+3... only on success; no live
; sidecar is touched yet. Invalid -> HL=0, A=0, CY; never a low-byte alias.
ReadHighSpeciesSnapshotPairs414M::
    call ValidateHighSpeciesSnapshot414M
    jr c,.bad
    inc hl
    ld a,[hli]
    and a
    ret
.bad
    ld hl,0
    xor a
    scf
    ret

; Relocated LoadSAV1 (original bank $1c has just 12B free in 414L).
; Preserve entry ABI via jpba. Native checksum is byte-for-byte the old
; complement-of-sum loop; no change to legacy save checksum semantics.
LoadSAV1HighGuard414M::
	ld a, SRAM_ENABLE
	ld [MBC1SRamEnable], a
	ld a, $1
	ld [MBC1SRamBankingMode], a
	ld [MBC1SRamBank], a
	ld hl, sPlayerName ; hero name located in SRAM
	ld bc, sMainDataCheckSum - sPlayerName  ; but here checks the full SAV
	call SAVCheckSumForLoad414M
	ld c, a
	ld a, [sMainDataCheckSum] ; SAV's checksum
	cp c
	jr nz,.bad
	call RejectHighSpeciesMainSave414M
	jr c,.bad
	ld hl, sCurBoxData
	ld de, wBoxDataStart
	ld bc, wBoxDataEnd - wBoxDataStart
	call CopyData
	call RestoreLiveCurrentBoxFlags415D
	jr .close
.bad
	scf
.close
	ld a,0
	ld [MBC1SRamBankingMode],a
	ld [MBC1SRamEnable],a
	ret

SAVCheckSumForLoad414M::
;Check Sum (result[1 byte] is complemented)
	ld d, 0
.loop
	ld a, [hli]
	add d
	ld d, a
	dec bc
	ld a, b
	or c
	jr nz, .loop
	ld a, d
	cpl
	ret

SpeciesHighSnapshotEnd414M::
ASSERT SpeciesHighSnapshotEnd414M - SpeciesHighSnapshotStart414M <= $300

; REF-414N: explicit high-aware transfer primitives, still isolated from
; legacy consumers. Same-bank CALL only. Caller owns disjoint buffers,
; keeps RAM bank selection stable, and is responsible for native transaction
; ordering, flag shifts, SRAM checksums, and eventual source removal.
SpeciesTransferStart414N::

; A=slot, B=0 party / 1 box, DE=native count/list/struct block,
; HL=sidecar array. Validate count, terminator and selected list/struct pair.
; Success A=low byte, HL=slot sidecar address, CY clear. No writes.
; Failure HL=0, A=0, CY; BC/DE clobbered. Not a whole-roster validator.
LocatePreparedRosterSlot414N::
    push hl
    ld c,a
    ld a,b
    cp 2
    jr nc,.bad
    and a
    ld a,[de]
    jr nz,.box
    cp PARTY_LENGTH + 1
    jr nc,.bad
    ld b,wPartyMon2 - wPartyMon1
    ld hl,wPartyMons - wPartyCount
    jr .count
.box
    cp MONS_PER_BOX + 1
    jr nc,.bad
    ld b,wBoxMon2 - wBoxMon1
    ld hl,wBoxMons - wNumInBox
.count
    cp c
    jr z,.bad
    jr c,.bad
    push hl ; struct offset
    ld l,a
    ld h,0
    add hl,de
    inc hl
    ld a,[hl]
    cp $ff
    jr nz,.badOffset
    ld l,c
    ld h,0
    add hl,de
    inc hl
    ld a,[hl] ; native list low byte
    pop hl
    add hl,de
    push af
    ld d,0
    ld e,b
    ld a,c
    and a
    jr z,.struct
.advance
    add hl,de
    dec a
    jr nz,.advance
.struct
    pop af
    cp [hl]
    jr nz,.bad
    pop hl
    ld b,0
    add hl,bc
    and a
    ret
.badOffset
    pop hl
.bad
    pop hl
    ld hl,0
    xor a
    scf
    ret

; A=live party or current box slot. Same storage-only ABI as the generic
; prepared roster reader. Box callers must already select SRAM bank 1.
; Keep authorization and other domain preflights at their original call sites.
ReadPreparedPartySpecies415T::
    ld b,0
    ld de,wPartyCount
    ld hl,wExtendedPartyMoveFlags
    jr ReadPreparedRosterSpecies414N
ReadPreparedLiveBoxSpecies415T::
    ld b,1
    ld de,wNumInBox
    ld hl,sLiveCurrentBoxMoveFlags415D
    ; fall through

; Same input as LocatePreparedRosterSlot414N. Success HL=complete storage
; identity, C=all five sidecar bits; invalid HL=0,C=0,CY. Read only.
ReadPreparedRosterSpecies414N::
    call LocatePreparedRosterSlot414N
    jr c,.bad
    ld c,[hl]
    call ResolveStorageSpeciesIdentity414M
    ret nc
.bad
    ld hl,0
    ld c,0
    scf
    ret

; A=destination slot, B=source low byte, C=source full sidecar,
; DE=prepared destination native block, HL=destination sidecar array.
; The caller must already have validated the source with a full-ID reader
; and copied its native bytes into a private prepared destination. Compare
; its low byte before writing any flag; do not read stale destination flags.
; On success write exactly one sidecar byte, return its address HL, CY clear.
; On failure write nothing, HL=0/CY. Never removes source or commits SRAM.
WritePreparedPartySpecies414N::
    push bc
    ld b,0
    jr WritePreparedRosterSpecies414N
WritePreparedBoxSpecies414N::
    push bc
    ld b,1
WritePreparedRosterSpecies414N::
    call LocatePreparedRosterSlot414N
    pop bc
    jr c,.bad
    cp b
    jr nz,.bad
    push hl
    call ResolveStorageSpeciesIdentity414M
    pop hl
    jr c,.bad
    ld [hl],c
    and a
    ret
.bad
    ld hl,0
    scf
    ret

; DE=prepared Lady native block starting at packed occupancy byte.
; Reject inactive Lady, invalid full ID, or reserved identity. No writes.
; Success HL=full storage identity, C=complete sidecar; failure HL=0,C=0,CY.
ReadPreparedDayCareSpecies414N::
    ld a,[de]
    bit 0,a
    jr z,.bad
    call DecodePackedDayCareSidecar414G
    ld c,a
    ld hl,wDayCareMon - wDayCareInUse
    add hl,de
    ld a,[hl]
    call ResolveStorageSpeciesIdentity414M
    ret nc
.bad
    ld hl,0
    ld c,0
    scf
    ret

; DE=prepared Lady native block, B=source low, C=source full sidecar.
; Requires active Lady and matching native low. Preserve reserved Man/egg
; occupancy bits 1/2; replace species bit 3 and move flags 4..7 together.
; Write only packed byte on success; invalid leaves all bytes untouched.
WritePreparedDayCareSpecies414N::
    ld a,[de]
    bit 0,a
    jr z,.bad
    ld hl,wDayCareMon - wDayCareInUse
    add hl,de
    ld a,[hl]
    cp b
    jr nz,.bad
    call ResolveStorageSpeciesIdentity414M
    jr c,.bad
    ld a,c
    and MON_SIDECAR_MOVE_MASK
    swap a
    ld b,a
    bit MON_SIDECAR_SPECIES_BIT,c
    jr z,.pack
    ld a,b
    or $08
    ld b,a
.pack
    ld a,[de]
    and $07
    or b
    ld [de],a
    and a
    ret
.bad
    ld hl,0
    scf
    ret

; A=new four-bit move mask, B=low species byte, C=existing full sidecar.
; Validate both the identity and the new mask; preserve the species bit.
; On success C=updated complete sidecar, HL=full ID. No memory writes.
; Failure C unchanged, HL=0/CY. A is scratch.
ReplacePreparedSpeciesMoveMask414N::
    cp MON_SIDECAR_MOVE_MASK + 1
    jr nc,.bad
    push af
    ld a,b
    call ResolveStorageSpeciesIdentity414M
    jr c,.badPop
    pop af
    ld b,a
    ld a,c
    and MON_SIDECAR_SPECIES_MASK
    or b
    ld c,a
    and a
    ret
.badPop
    pop af
.bad
    ld hl,0
    scf
    ret

SpeciesTransferEnd414N::
ASSERT SpeciesTransferEnd414N - SpeciesTransferStart414N <= $180
