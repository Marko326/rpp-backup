; REF-414I: versioned candidate Dex extension persistence and 16-bit counts.
; No additional species are registered. This format is not the final high-page
; monster save format. Legacy 52-byte Dex and all native save offsets remain.
DEF SPECIES_DEX_SNAPSHOT_MAGIC0_414I EQU $e4
DEF SPECIES_DEX_SNAPSHOT_MAGIC1_414I EQU $44
DEF SPECIES_DEX_SNAPSHOT_BYTES_414I EQU SPECIES_DEX_EXTRA_BYTES_414H * 2

SpeciesDexSaveStart414I::
; Caller: native SaveSAV0 immediately follows, audio halted, no SRAM open.
; Invalidate before any native save writes, keeping original call site size.
PrepareRegionAndInvalidateDex414I::
    callba JohtoPrepareRegionStateForSave
    ld a,SRAM_ENABLE
    ld [MBC1SRamEnable],a
    ld a,1
    ld [MBC1SRamBankingMode],a
    ld [MBC1SRamBank],a
    xor a
    ld [sSpeciesDexHeader414I],a
    ld [MBC1SRamBankingMode],a
    ld [MBC1SRamEnable],a
    ret

; SRAM bank 1 is selected. Copy between independent WRAM3 and SRAM windows.
; No stack/call/ret while bank3 is mapped, IE and SVBK restored verbatim.
CopyDexExtensionToSRAM414I::
    ld hl,wSpeciesDexExtraOwned414H
    ld de,sSpeciesDexBits414I
    ld a,[rIE]
    ld b,a
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld c,a
    ld a,3
    ld [rSVBK],a
.loop
    ld a,[hli]
    ld [de],a
    inc de
    ld a,l
    cp SPECIES_DEX_SNAPSHOT_BYTES_414I
    jr nz,.loop
    jr RestoreDexCopyBanks414I
CopyDexExtensionFromSRAM414I::
    ld hl,sSpeciesDexBits414I
    ld de,wSpeciesDexExtraOwned414H
    ld a,[rIE]
    ld b,a
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld c,a
    ld a,3
    ld [rSVBK],a
.loop
    ld a,[hli]
    ld [de],a
    inc de
    ld a,e
    cp SPECIES_DEX_SNAPSHOT_BYTES_414I
    jr nz,.loop
RestoreDexCopyBanks414I::
    ld a,c
    ld [rSVBK],a
    ld a,b
    ld [rIE],a
    ret

; CRC binds candidate bits to the native owner and the old Seen/Owned bits.
; It deliberately does not bind location, party or box data. A legacy writer
; with identical player/Dex bytes cannot be distinguished; downgrade unsupported.
ComputeDexSnapshotCRC414I::
    ld hl,sPlayerName
    ld bc,NAME_LENGTH
    ld de,$ffff
    call UpdateSpeciesSnapshotCRC414E
    ld hl,sMainData + (wPlayerID - wMainDataStart)
    ld bc,2
    call UpdateSpeciesSnapshotCRC414E
    ld hl,sMainData
    ld bc,SPECIES_DEX_LEGACY_BYTES_414H * 2
    call UpdateSpeciesSnapshotCRC414E
    ld hl,sSpeciesDexBits414I
    ld bc,SPECIES_DEX_SNAPSHOT_BYTES_414I
    jp UpdateSpeciesSnapshotCRC414E

; Two last bytes have six unused bits each (498 - 208 = 290 extra bits).
; Validate before sealing AND before restoration. No unregistered bits are
; visible to the registered Dex menu; this candidate record has no producers.
CheckDexSnapshotPadding414I::
    ld a,[sSpeciesDexBits414I + SPECIES_DEX_EXTRA_BYTES_414H - 1]
    and $fc
    jr nz,.bad
    ld a,[sSpeciesDexBits414I + SPECIES_DEX_SNAPSHOT_BYTES_414I - 1]
    and $fc
    jr nz,.bad
    and a
    ret
.bad
    scf
    ret

CommitDexSnapshot414I::
    xor a
    ld [sSpeciesDexHeader414I],a
    call CopyDexExtensionToSRAM414I
    call CheckDexSnapshotPadding414I
    ret c
    call ComputeDexSnapshotCRC414I
    ld hl,sSpeciesDexHeader414I + 2
    ld [hl],e
    inc hl
    ld [hl],d
    ld a,SPECIES_DEX_SNAPSHOT_MAGIC1_414I
    ld [sSpeciesDexHeader414I + 1],a
    ld a,SPECIES_DEX_SNAPSHOT_MAGIC0_414I
    ld [sSpeciesDexHeader414I],a
    ret

ValidateDexSnapshot414I::
    ld a,[sSpeciesDexHeader414I]
    cp SPECIES_DEX_SNAPSHOT_MAGIC0_414I
    jr nz,.bad
    ld a,[sSpeciesDexHeader414I + 1]
    cp SPECIES_DEX_SNAPSHOT_MAGIC1_414I
    jr nz,.bad
    call CheckDexSnapshotPadding414I
    ret c
    call ComputeDexSnapshotCRC414I
    ld hl,sSpeciesDexHeader414I + 2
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

LoadDexSnapshot414I::
    call ClearSpeciesDexExtension414H
    call ValidateDexSnapshot414I
    ret c
    jp CopyDexExtensionFromSRAM414I

; Real existing SaveSAV2 / LoadSAV2 trampolines, same footprint in old bank.
CommitPartyAndDexSnapshot414I::
    call CommitPartySnapshot415A
    jr nc,.dex
    ; Legacy snapshots are optional. A mandatory high commit failure must
    ; propagate; it must never be overwritten by the independent Dex result.
    call IsHighPartySave415A
    ret c
.dex
    call CommitDexSnapshot414I
    and a ; optional Dex miss does not invalidate native save
    ret
LoadPartyAndDexSnapshot414I::
    call RestorePartySnapshot415A
    ret c
    call LoadDexSnapshot414I
    and a ; missing optional Dex record must not reject a valid native save
    ret

; HL points at B bytes, DE running count (16-bit). Zero length valid.
CountSpeciesDexBits414I::
    ld a,b
    and a
    ret z
.byte
    ld a,[hli]
    ld c,8
.bit
    srl a
    jr nc,.next
    inc de
.next
    dec c
    jr nz,.bit
    dec b
    jr nz,.byte
    ret

; Registered-only count entries, far-call ABI DE=result. No candidate bits
; counted until actual registration/consumers are ready.
CountRegisteredDexSeen414I::
    ld hl,wPokedexSeen
    jr CountRegisteredDex414I
CountRegisteredDexOwned414I::
    ld hl,wPokedexOwned
CountRegisteredDex414I::
    ld b,SPECIES_DEX_LEGACY_BYTES_414H
    ld de,0
    jp CountSpeciesDexBits414I

; Bounded highest seen lookup, E=0 if none, otherwise legacy dense ordinal.
; No reads below the native Seen bitset, even for completely empty saves.
HighestRegisteredDexSeen414I::
    ld hl,wPokedexSeenEnd - 1
    ld b,SPECIES_DEX_LEGACY_BYTES_414H
    ld e,SPECIES_IDENTITY_LEGACY_COUNT
.byte
    ld a,[hl]
    dec hl
    ld c,8
.bit
    sla a
    ret c
    dec e
    dec c
    jr nz,.bit
    dec b
    jr nz,.byte
    ret
; Live menu bridges in bank $70 (no extra bytes in bank $10).
PrintRegisteredDexCounts414I::
	; Two-byte count result: stack word stored big endian for PrintNumber.
	call CountRegisteredDexSeen414I
	ld a,d
	ld d,e
	ld e,a
	push de
	ld hl,sp + 0
	ld d,h
	ld e,l
	coord hl, 16, 3
	lb bc, 2, 3
	call PrintNumber
	pop de
	call CountRegisteredDexOwned414I
	ld a,d
	ld d,e
	ld e,a
	push de
	ld hl,sp + 0
	ld d,h
	ld e,l
	coord hl, 16, 6
	lb bc, 2, 3
	call PrintNumber
	pop de
	ret

UpdateLegacyDexCursor414I::
	; Bounded scan. Empty Dex has a single dashed placeholder; no underflow.
	call HighestRegisteredDexSeen414I
StoreLegacyDexCursor414I::
	ld a,e
	and a
	jr nz,.storeMaxSeenPokemon
	inc a
.storeMaxSeenPokemon
	ld [wDexMaxSeenMon],a
	; A remembered selection may exceed the current highest seen entry.
	ld b,a
	ld a,[wListScrollOffset]
	ld c,a
	ld a,[wCurrentMenuItem]
	cp 7
	jr nc,.resetDexCursor
	add a,c
	jr c,.resetDexCursor
	inc a
	jr z,.resetDexCursor
	cp b
	ret c
	ret z
.resetDexCursor
	xor a
	ld [wListScrollOffset],a
	ld [wCurrentMenuItem],a
	ld [wLastMenuItem],a
	ret
SpeciesDexSaveEnd414I::
ASSERT SpeciesDexSaveEnd414I - SpeciesDexSaveStart414I <= $300
ASSERT LOW(wSpeciesDexExtraOwned414H) == 0
ASSERT wPokedexOwned == wMainDataStart
ASSERT wPokedexSeenEnd - wPokedexOwned == SPECIES_DEX_LEGACY_BYTES_414H * 2
