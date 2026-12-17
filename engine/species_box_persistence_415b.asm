; REF-415B: mandatory full five-bit box sidecars and native-bound records.
; SRAM layout unchanged. Existing low-page format remains authoritative.
; High-page gameplay registration is still closed. No legacy fallback on
; recognized high data, including a pending snapshot or a damaged header.
DEF HIGH_BOX_MAGIC0_415B EQU $a8
DEF HIGH_BOX_MAGIC1_415B EQU $52

SpeciesBoxPersistenceStart415B::
; HL = 20 flags + XOR + two magic bytes; preserve HL/BC/DE. CY if high
; signature OR legacy signature with a raw ninth bit. No write.
IsHighBoxSidecar415B::
    push hl
    push bc
    ld bc,MONS_PER_BOX + 1
    add hl,bc
    ld a,[hli]
    cp HIGH_BOX_MAGIC0_415B
    jr nz,.legacy
    ld a,[hl]
    cp HIGH_BOX_MAGIC1_415B
    jr z,.high
    jr .no
.legacy
    cp EXT_BOX_MAGIC_0
    jr nz,.no
    ld a,[hl]
    cp EXT_BOX_MAGIC_1
    jr nz,.no
    pop bc
    pop hl
    push hl
    push bc
    ld b,MONS_PER_BOX
.scan
    ld a,[hli]
    bit MON_SIDECAR_SPECIES_BIT,a
    jr nz,.high
    dec b
    jr nz,.scan
.no
    pop bc
    pop hl
    and a
    ret
.high
    pop bc
    pop hl
    scf
    ret

; HL=flag block. Full checksum, exact high signature and five-bit masks.
; Return HL unchanged; BC and D scratch. At least one high flag.
ValidateHighBoxSidecar415B::
    push hl
    ld b,MONS_PER_BOX
    ld c,EXT_BOX_SEED
    ld d,0
.loop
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
    jr nz,.loop
    ld a,d
    and a
    jr z,.bad
    ld a,[hli]
    cp c
    jr nz,.bad
    ld a,[hli]
    cp HIGH_BOX_MAGIC0_415B
    jr nz,.bad
    ld a,[hl]
    cp HIGH_BOX_MAGIC1_415B
    jr nz,.bad
    pop hl
    and a
    ret
.bad
    pop hl
    scf
    ret

; HL=record, BC=flags. Verify all twenty masks, including zero inactive
; flags. Preserve HL/DE (the latter is the native binding CRC on return).
CheckHighBoxRecordFlags415B::
    push hl
    push de
    ld d,b
    ld e,c
    inc hl
    inc hl
    inc hl
    ld b,MONS_PER_BOX
.loop
    ld a,[de]
    cp [hl]
    jr nz,.bad
    inc hl
    inc hl
    inc de
    dec b
    jr nz,.loop
    pop de
    pop hl
    and a
    ret
.bad
    pop de
    pop hl
    scf
    ret

; A=domain, HL=record, DE=native, BC=flags. Same ABI for build/match.
; A caller must mark pending BEFORE native or sidecar writes. A successful
; build returns DE=CRC; matching is read-only and also returns DE=CRC.
CheckHighBoxInput415B::
    cp SPECIES_RECORD_CURRENT_BOX
    jr c,.domainBad
    cp SPECIES_RECORD_DAYCARE
    jr nc,.domainBad
    push af
    push hl
    push de
    push bc
    ld h,b
    ld l,c
    call ValidateHighBoxSidecar415B
    jr c,.bad
    pop bc
    pop de
    pop hl
    pop af
    and a
    ret
.bad
    pop bc
    pop de
    pop hl
    pop af
.domainBad
    scf
    ret

BuildHighBoxSnapshot415B::
    call CheckHighBoxInput415B
    ret c
    push bc
    call BuildHighSpeciesSnapshot414M
    pop bc
    ret c
    jp CheckHighBoxRecordFlags415B

MatchHighBoxSnapshot415B::
    call CheckHighBoxInput415B
    ret c
    push bc
    call MatchHighSpeciesSnapshot414M
    pop bc
    ret c
    jp CheckHighBoxRecordFlags415B

IsHighCurrentBox415B::
    ld hl,sSpeciesCurrentBoxHeader414F
    call IsHighSpeciesHeader414M
    ret c
    ld hl,sExtendedCurrentBoxMoveFlags
    jp IsHighBoxSidecar415B

; Called in bank 1 before BOTH native current-box copies in SaveSAV0/1.
BeginCurrentBoxSnapshot415B::
    call IsHighCurrentBox415B
    ld hl,sSpeciesCurrentBoxHeader414F
    jp c,BeginHighSpeciesSnapshot414M
    xor a
    ld [hl],a
    ret

SealCurrentBoxSnapshot415B::
    call IsHighCurrentBox415B
    jr c,.high
    call SealCurrentBoxSnapshot414F
    and a ; optional legacy record may be absent
    ret
.high
    ld a,SPECIES_RECORD_CURRENT_BOX
    ld hl,sSpeciesCurrentBoxRecord414B
    ld de,sCurBoxData
    ld bc,sExtendedCurrentBoxMoveFlags
    call BuildHighBoxSnapshot415B
    ret c
    ld hl,sSpeciesCurrentBoxHeader414F
    jp SealHighSpeciesSnapshot414M

ValidateHighCurrentBox415B::
    ld a,SPECIES_RECORD_CURRENT_BOX
    ld hl,sSpeciesCurrentBoxRecord414B
    ld de,sCurBoxData
    ld bc,sExtendedCurrentBoxMoveFlags
    call MatchHighBoxSnapshot415B
    ret c
    ld hl,sSpeciesCurrentBoxHeader414F
    jp CheckHighSpeciesHeader414M

; Only called after full native/record/sidecar validation. HL=record.
AuthorizeHighBoxPairs415B::
    inc hl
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

AuthorizeHighCurrentBox415B::
    call ValidateHighCurrentBox415B
    ret c
    ld hl,sSpeciesCurrentBoxRecord414B
    jp AuthorizeHighBoxPairs415B

; Validate an active high box BEFORE writing native SRAM. The live flags
; belong to the session-only SRAM record (not the saved native CRC).
; Check every active pair via native slot reader and every inactive mask.
; Current gate rejects high IDs. No writes, bank 1 already selected.
PreflightLiveCurrentBox415B::
    call IsHighLiveCurrentBox415D
    ret nc
    ld hl,sLiveCurrentBoxMoveFlags415D
    call ValidateHighBoxSidecar415B
    ret c
    ld a,[wNumInBox]
    and a
    jr z,.bad
    cp MONS_PER_BOX + 1
    jr nc,.bad
    ld b,a
    ld c,0
.active
    push bc
    ld a,c
    call ReadPreparedLiveBoxSpecies415T
    jr c,.badPop
    ld a,l
    call ResolveRegisteredSpeciesIdentity414A
    jr c,.badPop
    pop bc
    inc c
    dec b
    jr nz,.active
    ld b,0
    ld hl,sLiveCurrentBoxMoveFlags415D
    add hl,bc
    ld a,MONS_PER_BOX
    sub c
    ld b,a
.tail
    ld a,b
    and a
    ret z
    ld a,[hli]
    and a
    jr nz,.bad
    dec b
    jr .tail
.badPop
    pop bc
.bad
    scf
    ret

; Preserve the existing ordinary low path. If a live active party slot has
; high or reserved bits, validate every native/sidecar pair and require
; registration before any native save write. Direct trade SaveSAV2 also
; uses this check. No optional legacy signature can authorize a high ID.
PreflightLiveHighParty415B::
    ld a,[wPartyCount]
    cp PARTY_LENGTH + 1
    jr nc,.bad
    ld b,a
    ld hl,wExtendedPartyMoveFlags
.scan
    ld a,b
    and a
    ret z
    ld a,[hli]
    and MON_SIDECAR_LIVE_REJECT_MASK
    jr nz,.full
    dec b
    jr .scan
.full
    ld a,[wPartyCount]
    ld b,a
    ld c,0
.active
    push bc
    ld a,c
    call ReadPreparedPartySpecies415T
    jr c,.badPop
    ld a,l
    call ResolveRegisteredSpeciesIdentity414A
    jr c,.badPop
    pop bc
    inc c
    dec b
    jr nz,.active
    and a
    ret
.badPop
    pop bc
.bad
    scf
    ret

; Current + party preflight before SaveSAVtoSRAM writes anything.
; No change to ordinary legacy paths, no SRAM/WRAM layout changes.
PreflightSave415B::
    call CheckSaveDayCare415J
    ret c
    call PreflightLiveHighParty415B
    ret c
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call PreflightLiveCurrentBox415B
    push af
    call ExtendedPCDisableSRAM
    pop bc
    pop af
    ld [wHaltAudio],a
    push bc
    pop af
    ret

; Relocated whole SaveSAV1, old bank $1C has no slack. Same legacy native
; checksum, and mandatory high failure is preserved through SRAM close.
SaveCurrentBoxNative415B::
    ld a,SRAM_ENABLE
    ld [MBC1SRamEnable],a
    ld a,1
    ld [MBC1SRamBankingMode],a
    ld [MBC1SRamBank],a
    call PreflightLiveCurrentBox415B
    jr c,.close
    call BeginLiveCurrentBoxSnapshot415D
    ld hl,wBoxDataStart
    ld de,sCurBoxData
    ld bc,wBoxDataEnd - wBoxDataStart
    call CopyData
    ld hl,sPlayerName
    ld bc,sMainDataCheckSum - sPlayerName
    call SAVCheckSumForLoad414M
    ld [sMainDataCheckSum],a
    call PublishLiveCurrentBoxSnapshot415D
.close
    push af
    xor a
    ld [MBC1SRamBankingMode],a
    ld [MBC1SRamEnable],a
    pop af
    ret

; A=absolute box index (0..11), selected bank 2 or 3. Read-only detection
; via both header and sidecar, with exact per-bank pointer arithmetic.
IsHighStoredBoxAt415B::
    push af
    call StoredBoxSnapshotHeaderForIndex415B
    call IsHighSpeciesHeader414M
    jr c,.high
    pop af
    call StoredBoxSnapshotPointersForIndex415B
    ret c
    ld h,b
    ld l,c
    jp IsHighBoxSidecar415B
.high
    pop af
    scf
    ret

; A=absolute index, DE replaced by native pointer from table. Validate
; before CopyBoxToOrFromSRAM empties the native source; no memory writes.
AuthorizeStoredBoxAt415B::
    push af
    call StoredBoxSnapshotPointersForIndex415B
    jr c,.badPop
    call MatchHighBoxSnapshot415B
    jr c,.badPop
    pop af
    push af
    push de
    call StoredBoxSnapshotHeaderForIndex415B
    pop de
    call CheckHighSpeciesHeader414M
    jr c,.badPop
    pop af
    call StoredBoxSnapshotPointersForIndex415B
    ret c
    jp AuthorizeHighBoxPairs415B
.badPop
    pop af
    scf
    ret

; A=first box index for bank (0 or 6). Validate every recognizable high
; record before any native box can be emptied. First-time initialization
; must never erase a recognized high record, even after registration.
CheckStoredBankForSwitch415B::
    ld b,NUM_BOXES / 2
.loop
    push bc
    push af
    call IsHighStoredBoxAt415B
    jr nc,.next
    ld a,[wCurrentBoxNum]
    bit 7,a
    jr z,.bad
    pop af
    push af
    call AuthorizeStoredBoxAt415B
    jr c,.bad
.next
    pop af
    pop bc
    inc a
    dec b
    jr nz,.loop
    and a
    ret
.bad
    pop af
    pop bc
    scf
    ret

; Called BEFORE copying current native box into its outgoing stored slot.
; Caller selected destination bank and saved native pointers. Inspect the
; live bank-1 sidecar, then return to original selected bank.
BeginOutgoingStoredBox415B::
    ld a,1
    ld [MBC1SRamBank],a
    call IsHighLiveCurrentBox415D
    push af
    call GetExtendedStoredBoxLocation
    ld a,b
    ld [MBC1SRamBank],a
    pop af
    jp nc,InvalidateStoredBoxSnapshot414F
    call StoredBoxSnapshotHeaderPointer414F
    jp BeginHighSpeciesSnapshot414M

; High outgoing flags: the native copy is complete and stored header is
; pending. Copy the ENTIRE independent sidecar before sealing its record.
; B=destination bank from GetExtendedStoredBoxLocation. No new scratch.
SaveHighCurrentBoxToStored415B::
    call GetExtendedStoredBoxLocation
    ld de,sLiveCurrentBoxMoveFlags415D
    ld c,MONS_PER_BOX + 3
.copy
    ld a,1
    ld [MBC1SRamBank],a
    ld a,[de]
    inc de
    ld [wExtendedMoveFlagsScratch],a
    ld a,b
    ld [MBC1SRamBank],a
    ld a,[wExtendedMoveFlagsScratch]
    ld [hli],a
    dec c
    jr nz,.copy
    call StoredBoxSnapshotPointers414F
    jr c,.close
    call BuildHighBoxSnapshot415B
    jr c,.close
    push de
    call StoredBoxSnapshotHeaderPointer414F
    pop de
    call SealHighSpeciesSnapshot414M
.close
    jp CloseBoxPersistence415B

; High incoming flags: native source already copied to WRAM and marked
; empty. Match against WRAM before touching bank 1. Keep source record until
; the complete live sidecar is installed. Saved bank-1 data is unchanged.
LoadHighStoredBoxToCurrent415B::
    call StoredBoxSnapshotPointers414F
    jr c,.close
    ld de,wBoxDataStart
    call MatchHighBoxSnapshot415B
    jr c,.close
    push de
    call StoredBoxSnapshotHeaderPointer414F
    pop de
    call CheckHighSpeciesHeader414M
    jr c,.close
    call StoredBoxSnapshotPointers414F
    jr c,.close
    call AuthorizeHighBoxPairs415B
    jr c,.close
    call GetExtendedStoredBoxLocation
    ld d,h
    ld e,l
    ld a,1
    ld [MBC1SRamBank],a
    ld hl,sLiveCurrentBoxMoveFlags415D
    ld c,MONS_PER_BOX + 3
.copy
    ld a,b
    ld [MBC1SRamBank],a
    ld a,[de]
    inc de
    ld [wExtendedMoveFlagsScratch],a
    ld a,1
    ld [MBC1SRamBank],a
    ld a,[wExtendedMoveFlagsScratch]
    ld [hli],a
    dec c
    jr nz,.copy
    ld a,b
    ld [MBC1SRamBank],a
    call GetExtendedStoredBoxLocation
    ld bc,MONS_PER_BOX + 3
    xor a
    call FillMemory
    call InvalidateStoredBoxSnapshot414F
    and a
.close
    jp CloseBoxPersistence415B

CloseBoxPersistence415B::
    push af
    call ExtendedPCDisableSRAM
    pop af
    ret

SpeciesBoxPersistenceEnd415B::
ASSERT SpeciesBoxPersistenceEnd415B - SpeciesBoxPersistenceStart415B <= $600
