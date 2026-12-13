; REF-414N: live transfer preflight. All native gameplay consumers are still
; low-page. Reject high identities before the native copy, never truncate.
; No new WRAM/SRAM. Same-bank helpers in $70; carry is far-call safe.
SpeciesLiveTransferStart414N::

; Home MoveMon uses this wrapper instead of calling _MoveMon directly.
; Both failure and success preserve the original carry convention.
MoveMonChecked414N::
    call PreflightNativeMoveMon414N
    ret c
    jpba _MoveMon

; A selected live Party slot, with native count/list/struct and full sidecar.
; HL=identity, C=sidecar. No writes; high page not yet playable.
ReadTransferParty414N::
    ld a,[wPartyCount]
    cp 2 ; never remove the last player mon
    jr c,.bad
    ld hl,wPartyCount
    ld b,PARTY_LENGTH
    call CheckTransferRosterList414N
    ret c
    ld a,[wWhichPokemon]
    ld b,0
    ld de,wPartyCount
    ld hl,wExtendedPartyMoveFlags
    call ReadPreparedRosterSpecies414N
    ret c
    jp RequireLegacyTransferSpecies414N
.bad
    scf
    ret

; Reject high page even when the storage catalog recognizes it.
RequireLegacyTransferSpecies414N::
    ld a,h
    and a
    ret z
    scf
    ret

; Check selected native ID against the byte the old copy writes to its list.
CheckTransferSelectedByte414N::
    ld a,[wcf91]
    cp l
    jr nz,.bad
    and a
    ret
.bad
    scf
    ret

; HL=native roster count, B=capacity. Validate all active list bytes and
; the exact terminator. Native removal searches for the first $ff, so an
; earlier sentinel must fail even if the selected struct itself is valid.
CheckTransferRosterList414N::
    ld a,[hli]
    cp b
    jr z,.count
    jr nc,.bad
.count
    ld b,a
.loop
    ld a,b
    and a
    jr z,.end
    ld a,[hli]
    and a
    jr z,.bad
    cp NUM_POKEMON + 1
    jr nc,.bad
    dec b
    jr .loop
.end
    ld a,[hl]
    cp $ff
    jr nz,.bad
    and a
    ret
.bad
    scf
    ret

; HL=native destination count, B=capacity. Reject full or malformed list.
CheckTransferAppend414N::
    ld a,[hl]
    cp b
    jr nc,.bad
    jp CheckTransferRosterList414N
.bad
    scf
    ret

CheckLiveDayCareForLegacy414N::
    ld de,wDayCareInUse
    call ReadPreparedDayCareSpecies414N
    ret c
    jp RequireLegacyTransferSpecies414N

PreflightNativeMoveMon414N::
    ld a,[wMoveMonType]
    and a
    jr z,.boxWithdraw
    cp PARTY_TO_BOX
    jr z,.boxDeposit
    cp DAYCARE_TO_PARTY
    jr z,.dayWithdraw
    cp PARTY_TO_DAYCARE
    jr nz,.bad
    ; Lady deposit: do not mark occupied before the native copy succeeds.
    ld a,[wDayCareInUse]
    and $09
    jr nz,.bad
    jp ReadTransferParty414N
.dayWithdraw
    call CheckLiveDayCareForLegacy414N
    ret c
    jr .partyAppend
.boxWithdraw
    call CheckCurrentBoxTransfer414N
    ret c
.partyAppend
    ld hl,wPartyCount
    ld b,PARTY_LENGTH
    jp CheckTransferAppend414N
.boxDeposit
    call ReadTransferParty414N
    ret c
    call CheckTransferSelectedByte414N
    ret c
    ld hl,wNumInBox
    ld b,MONS_PER_BOX
    call CheckTransferAppend414N
    ret c
    jp CheckCurrentBoxTransfer414N
.bad
    scf
    ret

; Read-only check of current-box SRAM before any old Ensure/Finalize call.
; A recognizable high-format marker (pending or committed) is forbidden.
; A recognized legacy signature carrying a raw species bit also fails closed,
; even with a bad checksum. Absent/invalid *low-page* legacy masks continue
; to mean zero, as in the original Ensure routine. No SRAM data is written.
; Called only with SRAM closed. Restore original audio flag and close SRAM.
CheckCurrentBoxTransfer414N::
    ld hl,wNumInBox
    ld b,MONS_PER_BOX
    call CheckTransferRosterList414N
    ret c
    ld a,[wHaltAudio]
    push af
    call ExtendedPCEnableBank1
    call CheckCurrentBoxTransferSelected414N
    push af
    call ExtendedPCDisableSRAM
    pop bc
    pop af
    ld [wHaltAudio],a
    push bc
    pop af
    ret

CheckCurrentBoxTransferSelected414N::
    ld hl,sSpeciesCurrentBoxHeader414F
    call IsHighSpeciesHeader414M
    ret c
    ld a,[sExtendedCurrentBoxMagic0]
    cp EXT_BOX_MAGIC_0
    jr nz,.legacyMissing
    ld a,[sExtendedCurrentBoxMagic1]
    cp EXT_BOX_MAGIC_1
    jr nz,.legacyMissing
    ld hl,sExtendedCurrentBoxMoveFlags
    ld b,MONS_PER_BOX
.highLoop
    ld a,[hli]
    bit MON_SIDECAR_SPECIES_BIT,a
    jr nz,.bad
    dec b
    jr nz,.highLoop
    ld hl,sExtendedCurrentBoxMoveFlags
    call ValidateExtendedStoredBox
    jr c,.legacyMissing
    ld a,[wMoveMonType]
    and a
    ret nz ; deposit, record safe for old finalizer
    ld a,[wWhichPokemon]
    ld b,1
    ld de,wNumInBox
    ld hl,sExtendedCurrentBoxMoveFlags
    call ReadPreparedRosterSpecies414N
    jr .checkSource
.legacyMissing
    ld a,[wMoveMonType]
    and a
    ret nz ; deposit will initialize the old low-page record as before
    ld a,[wWhichPokemon]
    ld b,1
    ld de,wNumInBox
    ld hl,sExtendedCurrentBoxMoveFlags
    call LocatePreparedRosterSlot414N
    ret c
    ld c,0 ; legacy invalid/missing mask has zero effective move bits
    call ResolveStorageSpeciesIdentity414M
.checkSource
    ret c
    call RequireLegacyTransferSpecies414N
    ret c
    jp CheckTransferSelectedByte414N
.bad
    scf
    ret

; The Lady withdrawal caller already verified sufficient money. Preserve
; hMoney across native MoveMon, charge only after a successful copy.
; Return carry on failure without charging or clearing growth scratch.
MoveDayCareToPartyAndCharge414N::
    ld a,[hMoney]
    ld b,a
    ld a,[hMoney + 1]
    ld c,a
    push bc
    ld a,[hMoney + 2]
    push af
    ld a,DAYCARE_TO_PARTY
    ld [wMoveMonType],a
    call MoveMon
    jr c,.failed
    pop af
    ld [hMoney + 2],a
    pop bc
    ld a,b
    ld [hMoney],a
    ld a,c
    ld [hMoney + 1],a
    xor a
    ld [wDayCareNumLevelsGrown],a
    ld hl,hMoney + 2 ; SubBCD consumes both BCD numbers from least significant byte
    ld de,wPlayerMoney + 2
    ld c,3
    predef SubBCDPredef
    and a
    ret
.failed
    pop af
    pop bc
    scf
    ret

SpeciesLiveTransferEnd414N::
ASSERT SpeciesLiveTransferEnd414N - SpeciesLiveTransferStart414N <= $200
