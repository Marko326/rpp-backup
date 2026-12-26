; Internal continuation: optional low-page box snapshots. Old native data
; and move flags remain authoritative. No high-page registration or fallback.
; All entry points here are in $70. Caller has enabled/selected SRAM.
DEF BOX_SNAPSHOT_MAGIC0 EQU $e4
DEF BOX_SNAPSHOT_MAGIC1 EQU $42

; HL=record, DE=native box (SRAM or WRAM). CRC binds the entire native box.
ComputeBoxSnapshotCRC414F::
    push hl
    ld h,d
    ld l,e
    ld bc,wBoxDataEnd - wBoxDataStart
    ld de,$ffff
    call UpdateSpeciesSnapshotCRC414E
    pop hl
    ld bc,SPECIES_RECORD_BYTES
    jp UpdateSpeciesSnapshotCRC414E

; HL=record (validated shape), DE=legacy move flags. Active flags must
; agree and be low-page; inactive flags must be zero to use this snapshot
; as a full twenty-slot source. Never clear an existing legacy flag here.
CheckLowPageBoxSnapshot414F::
    push hl
    push de
    call CheckLowPagePartySnapshot414E
    pop de
    pop hl
    ret c
    inc hl
    ld a,[hl]
    ld c,a
    ld b,MONS_PER_BOX
.loop
    ld a,c
    and a
    jr z,.inactive
    dec c
    jr .next
.inactive
    ld a,[de]
    and a
    jr nz,.bad
.next
    inc de
    dec b
    jr nz,.loop
    and a
    ret
.bad
    scf
    ret

; A=box domain, HL=record, DE=native roster, BC=legacy sidecar.
; Return DE=binding CRC, CY clear; CY set on invalid input. No header write.
BuildLowPageBoxSnapshot414F::
    push hl
    push de
    push bc
    call BuildNativeSpeciesRecord414D
    pop bc
    pop de
    pop hl
    ret c
    jr CheckBoxSnapshotAndCRC414F

; Same arguments as build, but read-only.
CheckLowPageBoxRecord414F::
    push hl
    push de
    push bc
    call MatchNativeSpeciesRecord414D
    pop bc
    pop de
    pop hl
    ret c
CheckBoxSnapshotAndCRC414F::
    push hl
    push de
    ld d,b
    ld e,c
    call CheckLowPageBoxSnapshot414F
    pop de
    pop hl
    ret c
    jp ComputeBoxSnapshotCRC414F

; HL=header, DE=CRC. Commit magic LAST; first byte was invalidated earlier.
SealBoxSnapshotHeader414F::
    inc hl
    ld [hl],BOX_SNAPSHOT_MAGIC1
    inc hl
    ld [hl],e
    inc hl
    ld [hl],d
    dec hl
    dec hl
    dec hl
    ld [hl],BOX_SNAPSHOT_MAGIC0
    ret

; HL=header, DE=CRC. No write, CY if invalid.
CheckBoxSnapshotHeader414F::
    ld a,[hli]
    cp BOX_SNAPSHOT_MAGIC0
    jr nz,.bad
    ld a,[hli]
    cp BOX_SNAPSHOT_MAGIC1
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

; SRAM1 already selected, native current box just saved. Old sidecar must
; pass its own signature/checksum before the optional snapshot is sealed.
SealCurrentBoxSnapshot414F::
    xor a
    ld [sSpeciesCurrentBoxHeader414F],a
    ld hl,sExtendedCurrentBoxMoveFlags
    call ValidateExtendedStoredBox
    ret c
    ld a,SPECIES_RECORD_CURRENT_BOX
    ld hl,sSpeciesCurrentBoxRecord414B
    ld de,sCurBoxData
    ld bc,sExtendedCurrentBoxMoveFlags
    call BuildLowPageBoxSnapshot414F
    ret c
    ld hl,sSpeciesCurrentBoxHeader414F
    jp SealBoxSnapshotHeader414F

; Read-only current-box validator. The legacy current-box sidecar is
; already in SRAM, so do not rewrite identical bytes during Continue.
ValidateCurrentBoxSnapshot414F::
    ld hl,sExtendedCurrentBoxMoveFlags
    call ValidateExtendedStoredBox
    ret c
    ld a,SPECIES_RECORD_CURRENT_BOX
    ld hl,sSpeciesCurrentBoxRecord414B
    ld de,sCurBoxData
    ld bc,sExtendedCurrentBoxMoveFlags
    call CheckLowPageBoxRecord414F
    ret c
    ld hl,sSpeciesCurrentBoxHeader414F
    jp CheckBoxSnapshotHeader414F

; Select pointers for the current stored box, whose SRAM bank was selected
; by the legacy box caller. A=domain, HL=record, DE=native, BC=legacy flags.
; The two SRAM banks have the same layout. Only six offsets per bank.
StoredBoxSnapshotPointers414F::
    ld a,[wCurrentBoxNum]
    and $7f
StoredBoxSnapshotPointersForIndex415B::
    cp NUM_BOXES
    jr nc,.bad
    add a,SPECIES_RECORD_FIRST_STORED
    push af
    sub SPECIES_RECORD_FIRST_STORED
    cp NUM_BOXES / 2
    jr c,.index
    sub NUM_BOXES / 2
.index
    ld e,a
    ld d,0
    ld hl,StoredBoxSnapshotPointerTable414F
    add hl,de
    add hl,de
    add hl,de
    add hl,de
    add hl,de
    add hl,de
    ld a,[hli]
    ld e,a
    ld a,[hli]
    ld d,a
    ld a,[hli]
    ld c,a
    ld a,[hli]
    ld b,a
    ld a,[hli]
    ld h,[hl]
    ld l,a
    pop af
    and a
    ret
.bad
    scf
    ret

StoredBoxSnapshotHeaderPointer414F::
    ld a,[wCurrentBoxNum]
    and $7f
StoredBoxSnapshotHeaderForIndex415B::
    cp NUM_BOXES / 2
    jr c,.index
    sub NUM_BOXES / 2
.index
    ld e,a
    ld d,0
    ld hl,sSpeciesStoredBoxHeadersBank2_414F
    add hl,de
    add hl,de
    add hl,de
    add hl,de
    ret

; Invoked with stored box bank selected after native and old sidecar write.
SealStoredBoxSnapshot414F::
    call StoredBoxSnapshotPointers414F
    ret c
    push af
    push hl
    push de
    push bc
    call StoredBoxSnapshotHeaderPointer414F
    xor a
    ld [hl],a
    pop bc
    pop de
    pop hl
    pop af
    call BuildLowPageBoxSnapshot414F
    ret c
    push de
    call StoredBoxSnapshotHeaderPointer414F
    pop de
    jp SealBoxSnapshotHeader414F

; Native box was copied out of SRAM into WRAM before the legacy sidecar
; loader. Validate against WRAM, NOT the now-empty SRAM source. Return
; HL=first interleaved flag if valid, CY otherwise. Consume the optional
; snapshot header on either path since the stored slot was emptied.
ReadStoredBoxSnapshot414F::
    call StoredBoxSnapshotPointers414F
    ret c
    ld de,wBoxDataStart
    push hl
    call CheckLowPageBoxRecord414F
    jr c,.badRecord
    push de
    call StoredBoxSnapshotHeaderPointer414F
    pop de
    call CheckBoxSnapshotHeader414F
    jr c,.badRecord
    call StoredBoxSnapshotHeaderPointer414F
    xor a
    ld [hl],a
    pop hl
    inc hl
    inc hl
    inc hl
    and a
    ret
.badRecord
    pop hl
    call StoredBoxSnapshotHeaderPointer414F
    xor a
    ld [hl],a
    scf
    ret

; Invalidate the stored snapshot before native data is replaced/emptied.
; Caller has selected the correct stored bank.
InvalidateStoredBoxSnapshot414F::
    ld a,[wCurrentBoxNum]
    and $7f
    cp NUM_BOXES
    ret nc
    call StoredBoxSnapshotHeaderPointer414F
    xor a
    ld [hl],a
    ret

StoredBoxSnapshotPointerTable414F:
    dw sBox1,sStoredBox1MoveFlags,sSpeciesStoredBox1Record414B
    dw sBox2,sStoredBox2MoveFlags,sSpeciesStoredBox2Record414B
    dw sBox3,sStoredBox3MoveFlags,sSpeciesStoredBox3Record414B
    dw sBox4,sStoredBox4MoveFlags,sSpeciesStoredBox4Record414B
    dw sBox5,sStoredBox5MoveFlags,sSpeciesStoredBox5Record414B
    dw sBox6,sStoredBox6MoveFlags,sSpeciesStoredBox6Record414B
ASSERT sSpeciesStoredBoxHeadersBank2_414F == sSpeciesStoredBoxHeadersBank3_414F
ASSERT BANK(SealCurrentBoxSnapshot414F) == BANK(ValidateExtendedStoredBox)

; First-time PC bank initialization. No change to native data/legacy flags.
ClearStoredBoxSnapshots414F::
    ld hl,sSpeciesStoredBoxHeadersBank2_414F
    ld bc,4 * (NUM_BOXES / 2)
    xor a
    jp FillMemory
ASSERT sBox1 == sBox7
ASSERT sBox2 == sBox8
ASSERT sBox3 == sBox9
ASSERT sBox4 == sBox10
ASSERT sBox5 == sBox11
ASSERT sBox6 == sBox12
ASSERT sStoredBox1MoveFlags == sStoredBox7MoveFlags
ASSERT sStoredBox2MoveFlags == sStoredBox8MoveFlags
ASSERT sStoredBox3MoveFlags == sStoredBox9MoveFlags
ASSERT sStoredBox4MoveFlags == sStoredBox10MoveFlags
ASSERT sStoredBox5MoveFlags == sStoredBox11MoveFlags
ASSERT sStoredBox6MoveFlags == sStoredBox12MoveFlags
ASSERT sSpeciesStoredBox1Record414B == sSpeciesStoredBox7Record414B
ASSERT sSpeciesStoredBox2Record414B == sSpeciesStoredBox8Record414B
ASSERT sSpeciesStoredBox3Record414B == sSpeciesStoredBox9Record414B
ASSERT sSpeciesStoredBox4Record414B == sSpeciesStoredBox10Record414B
ASSERT sSpeciesStoredBox5Record414B == sSpeciesStoredBox11Record414B
ASSERT sSpeciesStoredBox6Record414B == sSpeciesStoredBox12Record414B

; Direct capture/gift inserts native mon at index zero (not the append path
; used by Bill's deposit). After successful native insertion, move every
; active old sidecar down once, and install the actual copied enemy move
; mask. Unused slots are cleared. Bit 4 remains DISABLED for live species.
; Bank 1 selected; pure slot update, no bank switches or checksum writes.
ShiftNewFrontBoxSidecar414F::
    ld a,[wNumInBox]
    and a
    ret z
    cp MONS_PER_BOX + 1
    ret nc
    ld c,a
    dec a
    ld e,a
    ld d,0
    ld hl,sLiveCurrentBoxMoveFlags415D
    add hl,de
    ld b,e
.shift
    ld a,b
    and a
    jr z,.first
    dec hl
    ld a,[hli]
    ld [hl],a
    dec hl
    dec b
    jr .shift
.first
    ld a,[wExtendedBattleMoveFlags]
    swap a
    and MON_SIDECAR_MOVE_MASK
    ld [hl],a
    ld e,c
    ld d,0
    add hl,de
    ld a,MONS_PER_BOX
    sub c
    ret z
    ld b,a
    xor a
.clearTail
    ld [hli],a
    dec b
    jr nz,.clearTail
    ret

; Preserve the relocated sender's original return registers and flags.
; Never enter with a preexisting SRAM bank selection (same native capture/
; gift caller contract as other current-box sidecar routines).
RecordNewFrontBoxSidecar414F::
    push af
    push bc
    push de
    push hl
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call PrepareLiveBoxMutation415D
    jr c,.close
    call ShiftNewFrontBoxSidecar414F
    call FinalizeExtendedCurrentBoxFlags
.close
    call ExtendedPCDisableSRAM
    pop af
    ld [wHaltAudio],a
    pop hl
    pop de
    pop bc
    pop af
    ret
