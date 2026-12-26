; REF-414G/415K: Day Care Lady transfer. The original main-save byte
; stores the ninth species bit (bit 3) and four move flags (4..7).
; Bits 0..2 retain their occupancy meanings. Production registration is closed.
; Never use reserved second-parent data or change Party/Box struct lengths.
DayCareSpeciesStart414G::

; Called on successful native MoveMon, before the caller removes its source.
; All four currently supported transfers synchronize at this one boundary.
; DE/HL preserved; carry clear on success.
FinishNativeMoveMon414G::
    push de
    push hl
    ld a,[wMoveMonType]
    and a
    jr z,.boxWithdraw
    cp PARTY_TO_BOX
    jr z,.boxDeposit
    cp PARTY_TO_DAYCARE
    jr z,.deposit
    cp DAYCARE_TO_PARTY
    jr z,.withdraw
    jr .done
.boxWithdraw
    call ExtendedPCWithdrawFlag
    jr .done
.boxDeposit
    call ExtendedPCDepositFlag
    jr .done
.deposit
    ld a,[wWhichPokemon]
    cp PARTY_LENGTH
    jr nc,.done
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld a,[hl]
    and $1f ; four move bits and ninth species bit
    swap a
    ld c,a
    and $f0
    bit 0,c
    jr z,.packed
    or $08
.packed
    ld c,a
    ld a,[wDayCareInUse]
    and $06 ; preserve reserved Man/egg bits
    or c
    or $01 ; mark Lady occupied only after native copy
    ld [wDayCareInUse],a
    jr .done
.withdraw
    ld a,[wPartyCount]
    and a
    jr z,.done
    cp PARTY_LENGTH + 1
    jr nc,.done
    dec a
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld a,[wDayCareInUse]
    call DecodePackedDayCareSidecar414G
    ld [hl],a
    ld a,[wDayCareInUse]
    and $06 ; retain reserved Man/egg state, discard Lady data
    ld [wDayCareInUse],a
.done
    pop hl
    pop de
    and a
    ret

; Old saves written by the existing Lady script use 0/1. The upper nibble
; is now part of the native main save; bit 3 carries the ninth species bit.
; A=packed native state -> A=candidate sidecar; BC/DE/HL preserved.
DecodePackedDayCareSidecar414G::
    push bc
    ld c,a
    and 1
    jr z,.done
    ld a,c
    swap a
    and MON_SIDECAR_MOVE_MASK
    bit 3,c
    jr z,.done
    or MON_SIDECAR_SPECIES_MASK
.done
    pop bc
    ret

ReadDayCareMoveMask414G::
    ld a,[wDayCareInUse]
    call DecodePackedDayCareSidecar414G
    and MON_SIDECAR_MOVE_MASK
    ret

; Full candidate reader for the Lady (not a registration/activation gate).
; Reject empty slot; decode high bit rather than collapsing to its low alias.
ReadLiveDayCareSpecies414G::
    ld a,[wDayCareInUse]
    bit 0,a
    jr z,.bad
    call DecodePackedDayCareSidecar414G
    ld c,a
    ld a,[wDayCareMonSpecies]
    call DecodeCandidateSpeciesIdentity414A
    ret nc
.bad
    ld hl,0
    ld c,0
    scf
    ret

; DE must be the just-withdrawn last party member's move array. Only the
; existing daycare learn context permits edits to the persistent move mask.
; Return HL=sidecar pointer, carry clear; malformed context => carry set.
GetDayCareReturnMaskPointer414G::
    ld a,[wPartyCount]
    and a
    jr z,.bad
    cp PARTY_LENGTH + 1
    jr nc,.bad
    dec a
    ld c,a
    ld hl,wPartyMon1Moves
    push de
    ld de,wPartyMon2 - wPartyMon1
    and a
    jr z,.compare
.advance
    add hl,de
    dec a
    jr nz,.advance
.compare
    pop de
    ld a,h
    cp d
    jr nz,.bad
    ld a,l
    cp e
    jr nz,.bad
    ld b,0
    ld hl,wExtendedPartyMoveFlags
    add hl,bc
    ld a,[hl]
    and MON_SIDECAR_RESERVED_MASK
    jr nz,.bad
    and a
    ret
.bad
    scf
    ret

; Shared legacy generated-move writer for ordinary and regional learnsets.
; DE = first move slot, wExtendedMoveFlagsScratch = legacy move ID.
; Retain stock order: skip duplicate, use first empty, otherwise shift.
; During daycare retrieval an extended ordinal with equal low byte is NOT
; a duplicate, and PP plus sidecar shift with the move. Fresh generation
; writes no PP (its original caller does so) and has no persistent mask.
; DE preserved. A/BC/HL clobbered; caller saves its learnset cursor/state.
ApplyGeneratedLegacyMove414G::
    push de
    ld hl,0
    ld a,[wLearningMovesFromDayCare]
    and a
    jr z,.scanStart
    call GetDayCareReturnMaskPointer414G
    jp c,.done
.scanStart
    push hl ; mask address or zero (fresh generation)
    ld c,0
    ld a,h
    and a
    jr z,.scanReady
    ld c,[hl]
.scanReady
    ld a,[wExtendedMoveFlagsScratch]
    ld h,a
    push de
    ld b,NUM_MOVES
.duplicateLoop
    bit 0,c
    jr nz,.next
    ld a,[de]
    cp h
    jr z,.duplicate
.next
    srl c
    inc de
    dec b
    jr nz,.duplicateLoop
    pop de
    pop hl
    ld b,0 ; slot index
.emptyLoop
    ld a,[de]
    and a
    jr z,.write
    inc de
    inc b
    ld a,b
    cp NUM_MOVES
    jr nz,.emptyLoop
    ; Full array: shift three native bytes and, for daycare, three PP bytes.
    dec de
    dec de
    dec de
    dec de
    push hl
    call ShiftGeneratedFourSlots414G
    pop hl
    ld a,h
    and a
    jr z,.last
    ld a,[hl]
    and MON_SIDECAR_MOVE_MASK
    srl a
    bit MON_SIDECAR_SPECIES_BIT,[hl]
    jr z,.shifted
    or MON_SIDECAR_SPECIES_MASK
.shifted
    ld [hl],a
    push hl
    push de
    ld h,d
    ld l,e
    ld bc,wPartyMon1PP - wPartyMon1Moves - 3
    add hl,bc
    ld d,h
    ld e,l
    call ShiftGeneratedFourSlots414G
    pop de
    pop hl
.last
    ld b,NUM_MOVES - 1
.write
    ld a,[wExtendedMoveFlagsScratch]
    ld [de],a
    ld a,h
    and a
    jr z,.done
    ; Clear the written slot's extension bit; preserve all other slots.
    ld a,1
.clearBit
    inc b
    dec b
    jr z,.bitReady
    sla a
    dec b
    jr .clearBit
.bitReady
    xor $ff
    and [hl]
    ld [hl],a
    ; Initialize PP using the original legacy Moves table and field offset.
    call WriteGeneratedDayCarePP414G
    jr .done
.duplicate
    pop de
    pop hl
.done
    pop de
    ret

; DE = start of four-byte array. Shift left, leaving DE at slot 3.
ShiftGeneratedFourSlots414G::
    ld h,d
    ld l,e
    ld b,NUM_MOVES - 1
.loop
    inc de
    ld a,[de]
    ld [hli],a
    dec b
    jr nz,.loop
    ret

WriteGeneratedDayCarePP414G::
    ld h,d
    ld l,e
    ld bc,wPartyMon1PP - wPartyMon1Moves
    add hl,bc
    push hl
    ; wBuffer aliases wLearningMovesFromDayCare. Restore the context
    ; after FarCopyData, even when the move effect byte is zero.
    ld a,[wLearningMovesFromDayCare]
    push af
    ld a,[wExtendedMoveFlagsScratch]
    dec a
    ld hl,Moves
    ld bc,MoveEnd - Moves
    call AddNTimes
    ld de,wBuffer
    ld a,BANK(Moves)
    call FarCopyData
    ld a,[wBuffer + 5]
    ld c,a
    pop af
    ld [wLearningMovesFromDayCare],a
    pop hl
    ld [hl],c
    ret

DayCareSpeciesEnd414G::
ASSERT DayCareSpeciesEnd414G - DayCareSpeciesStart414G <= $200
