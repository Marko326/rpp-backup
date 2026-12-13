; MOVE-5.62.171: per-slot extended identity decoder.
; A low byte alone is never a complete extended identity; use the
; slot's own saved mask bit before choosing either ROM move table.
;
; Inputs: A = unchanged low byte of a move slot, B = slot index (0..3),
;         C = sidecar bits (bit 0..3 correspond to slots 0..3).
; Output: HL = full move ID, carry clear on valid identity.
;         Carry set on invalid slot, a legacy $ff sentinel, or an undefined
;         extended ID. A and B are clobbered; C and DE are preserved.
; For an ordinary empty slot (low byte $00, flag clear), HL is $0000.
; For any extended ordinal 1..N (low byte equals the one-based ordinal,
; flag set), HL is $0100 + ordinal - 1.
;
; The old 168 $ff experiment deliberately returns invalid here: a future
; explicit migration must convert it, not silently mistake it for another ID.
DecodeExperimentalMoveSlotID::
	ld l, a
	ld a, b
	cp NUM_MOVES
	jr nc, .invalid
	ld h, 0
	ld a, b
	and a
	ld a, c
	jr z, .bitReady
.shift
	srl a
	dec b
	jr nz, .shift
.bitReady
	and 1
	jr z, .legacy
	ld a, l
	and a ; no extended move may store $00 (the empty-slot sentinel)
	jr z, .invalid
	dec a ; one-based storage becomes zero-based index
	cp NUM_EXTENDED_MOVES
	jr nc, .invalid
	ld l, a
	ld h, HIGH(EXT_MOVE_POWER_WHIP)
	and a
	ret
.legacy
	ld a, l
	cp EXT_MOVE_SLOT_ESCAPE
	jr z, .invalid
	and a
	ret
.invalid
	scf
	ret

; MOVE-5.62.182B: resolve an actor's selected battle slot to a
; one-based extended ordinal (or zero) on *every current-move load*.
; The bit alone is never enough: the selected byte must still match the
; byte stored in this very slot. This rejects forced Struggle, derived
; moves and stale indices, and prevents the previous actor's ordinal from
; contaminating the next actor. Test battles are always ordinary here.
; CALLBA result is wExtendedActiveMoveOrdinal; BC/DE/HL preserved.
ResolveActingBattleMoveOrdinal::
	push bc
	push de
	push hl
	ldh a, [H_WHOSETURN]
	and a
	jr nz, .enemy
	ld a, [wFlags_D733]
	bit BIT_TEST_BATTLE, a
	jr nz, .zero
	ld a, [wPlayerMoveListIndex]
	ld b, a
	ld hl, wBattleMonMoves
	ld a, [wPlayerSelectedMove]
	ld d, a
	ld a, [wExtendedBattleMoveFlags]
	and $0f
	jr .slot
.enemy
	ld a, [wEnemyMoveListIndex]
	ld b, a
	ld hl, wEnemyMonMoves
	ld a, [wEnemySelectedMove]
	ld d, a
	ld a, [wExtendedBattleMoveFlags]
	swap a
	and $0f
.slot
	ld c, a
	ld a, b
	cp NUM_MOVES
	jr nc, .zero
	push de
	ld e, b
	ld d, 0
	add hl, de
	ld a, [hl]
	pop de
	cp d
	jr nz, .zero
	ld a, d
	call DecodeExperimentalMoveSlotID
	jr c, .zero
	ld a, h
	cp HIGH(EXT_MOVE_POWER_WHIP)
	jr nz, .zero
	ld a, l
	inc a
	jr .done
.zero
	xor a
.done
	ld [wExtendedActiveMoveOrdinal], a
	pop hl
	pop de
	pop bc
	ret

; MOVE-5.62.182: shared battle-side identity-mask accessors.
; Battle-local $C0F9 has player bits 0..3 and enemy bits 4..7.
; Read: D = 0 player / 1 enemy, returns 0..15 in A and scratch.
; Invalid D writes $ff to scratch. CALLBA callers read scratch, not A.
; Write: D = 0 player / 1 enemy; E = new 4-bit mask.
; Invalid D leaves both sides unchanged. No persistent Party changes.
; Both preserve BC/DE/HL; A/flags are clobbered.
GetBattleSideExtendedMoveMask::
	ld a, d
	and a
	jr z, .player
	cp 1
	jr nz, .invalid
	ld a, [wExtendedBattleMoveFlags]
	swap a
	and $0f
	jr .done
.player
	ld a, [wExtendedBattleMoveFlags]
	and $0f
	jr .done
.invalid
	ld a, $ff
.done
	ld [wExtendedMoveFlagsScratch], a
	ret

SetBattleSideExtendedMoveMask::
	ld a, d
	and a
	jr z, .player
	cp 1
	ret nz
	push bc
	ld a, e
	and $0f
	swap a
	ld b, a
	ld a, [wExtendedBattleMoveFlags]
	and $0f
	or b
	jr .store
.player
	push bc
	ld a, e
	and $0f
	ld b, a
	ld a, [wExtendedBattleMoveFlags]
	and $f0
	or b
.store
	ld [wExtendedBattleMoveFlags], a
	pop bc
	ret

; MOVE-5.62.184: Transform copies the opponent's four move bytes.
; Copy the opponent's four identity bits to the transforming battler as
; part of the same successful operation, leaving the target and Party
; masks untouched. $C0F9: player slots = bits 0..3, enemy = bits 4..7.
; H_WHOSETURN = 0 player user / nonzero enemy user.
; Call via CALLBA. A/BC/flags clobbered; DE/HL preserved.
CopyTransformBattleMoveMask::
	ld a, [wExtendedBattleMoveFlags]
	ld c, a
	ldh a, [H_WHOSETURN]
	and a
	jr nz, .enemyUser
	; Player transformed: high nibble (enemy) becomes low nibble.
	ld a, c
	swap a
	and $0f
	ld b, a
	ld a, c
	and $f0
	or b
	jr .done
.enemyUser
	; Enemy transformed: low nibble (player) becomes high nibble.
	ld a, c
	swap a
	and $f0
	ld b, a
	ld a, c
	and $0f
	or b
.done
	ld [wExtendedBattleMoveFlags], a
	xor a
	ld [wExtendedActiveMoveOrdinal], a
	ret

; MOVE-5.62.169: translate a live player's battle slot to an ordinal.
; Input wExtendedMoveFlagsScratch = zero-based move slot;
; writes wExtendedActiveMoveOrdinal = 0 for legacy / 1..N expanded.
; The far-call trampoline clobbers A, so it MUST NOT be the return ABI.
; A bad/empty/undefined encoded slot writes 0.
GetPlayerBattleExtendedOrdinal::
	push bc
	push de
	push hl
	ld a, [wExtendedMoveFlagsScratch]
	ld b, a
	cp NUM_MOVES
	jr nc, .zero
	ld c, a
	ld hl, wBattleMonMoves
	ld e, a
	ld d, 0
	add hl, de
	ld d, [hl] ; stored low byte
	ld a, [wExtendedBattleMoveFlags]
	ld e, c
	ld c, a
.shift
	ld a, e
	and a
	ld a, c
	jr z, .bit
	srl a
	ld c, a
	dec e
	jr .shift
.bit
	and 1
	jr z, .zero
	ld a, d
	and a
	jr z, .zero
	cp NUM_EXTENDED_MOVES + 1
	jr nc, .zero
	jr .done
.zero
	xor a
.done
	ld [wExtendedActiveMoveOrdinal], a
	pop hl
	pop de
	pop bc
	ret

; Set or clear one extended identity bit after a successful LearnMove.
; Inputs wExtendedMoveFlagsScratch = slot index 0..3;
; wExtendedLearningMoveOrdinal = new ordinal (0 for legacy).
; wWhichPokemon identifies the Party member. BC/DE/HL preserved.
SetPartyExtendedMoveSlot::
	push bc
	push de
	push hl
	ld a, [wExtendedMoveFlagsScratch]
	ld c, a
	cp NUM_MOVES
	jr nc, .done
	ld a, [wWhichPokemon]
	cp PARTY_LENGTH
	jr nc, .done
	ld e, a
	ld d, 0
	ld hl, wExtendedPartyMoveFlags
	add hl, de
	push hl
	ld e, c
	ld hl, .bits
	add hl, de
	ld c, [hl]
	pop hl
	ld a, [wExtendedLearningMoveOrdinal]
	and a
	jr z, .clear
	ld a, [hl]
	or c
	ld [hl], a
	jr .battle
.clear
	ld a, c
	cpl
	and [hl]
	ld [hl], a
.battle
	; Learning can occur in battle through EXP gains: keep the active
	; battle record in sync only for the currently selected party member.
	ld a, [wIsInBattle]
	and a
	jr z, .done
	ld a, [wPlayerMonNumber]
	ld e, a
	ld a, [wWhichPokemon]
	cp e
	jr nz, .done
	; MOVE-5.62.180: a transformed battler has a temporary copied
	; move list, not the party member's real slots. Do not restore the
	; party sidecar during a battle-time level-up.
	ld a, [wPlayerBattleStatus3]
	bit Transformed, a
	jr nz, .done
	; MOVE-5.62.182: refresh only the player's nibble.
	ld e, [hl]
	ld d, 0
	call SetBattleSideExtendedMoveMask
.done
	pop hl
	pop de
	pop bc
	ret
.bits
	db 1, 2, 4, 8

; Returns the flag mask of the active Party member (zero for bad index).
; Preserves BC, DE; clobbers HL and A.
GetCurrentPartyExtendedMoveMask::
	push bc
	push de
	ld a, [wWhichPokemon]
	cp PARTY_LENGTH
	jr nc, .bad
	ld e, a
	ld d, 0
	ld hl, wExtendedPartyMoveFlags
	add hl, de
	ld a, [hl]
	and MON_SIDECAR_MOVE_MASK
	jr .done
.bad
	xor a
.done
	ld [wExtendedMoveFlagsScratch], a ; far-call-safe return
	pop de
	pop bc
	ret

; Prepare the current Summary screen flag mask after LoadMonData.
; Only Party and the active PC box have sidecar coverage; other locations
; stay ordinary until their identity lifecycles are implemented.
LoadExtendedStatusMoveMask::
	xor a
	ld [wExtendedStatusMoveFlags], a
	ld a, [wMonDataLocation]
	and a
	jr z, .party
	cp BOX_DATA
	ret nz
	jpba ReadExtendedCurrentBoxStatusMask
.party
	call GetCurrentPartyExtendedMoveMask
	ld [wExtendedStatusMoveFlags], a
	ret

; Fight menu uses one-based selected/pending positions; the same index
; conversion must apply to battle/Party mask bits and stock move/PP bytes.
SwapExtendedBattleMenuFlags::
	push bc
	push de
	push hl
	; MOVE-5.62.176: both menu indices are one-based, exactly as
	; SwapMovesInMenu.swapBytes uses them for the move and PP bytes.
	ld a, [wMenuItemToSwap]
	dec a
	cp NUM_MOVES
	jr nc, .done
	ld e, a
	ld d, 0
	ld hl, .bits
	add hl, de
	ld c, [hl]
	ld a, [wCurrentMenuItem]
	dec a
	cp NUM_MOVES
	jr nc, .done
	ld e, a
	ld hl, .bits
	add hl, de
	ld b, [hl]
	ld hl, wExtendedBattleMoveFlags
	call .swap
	ld a, [wPlayerMonNumber]
	cp PARTY_LENGTH
	jr nc, .done
	ld e, a
	; MOVE-5.62.176: .swap stores the previous flag mask in D.
	; Clear D before forming the Party WRAM address; otherwise the
	; high byte redirects the write outside wExtendedPartyMoveFlags.
	ld d, 0
	ld hl, wExtendedPartyMoveFlags
	add hl, de
	call .swap
.done
	pop hl
	pop de
	pop bc
	ret
.swap
	ld d, [hl]
	ld a, d
	and c
	jr z, .firstZero
	ld a, d
	and b
	ret nz
	jr .flip
.firstZero
	ld a, d
	and b
	ret z
.flip
	ld a, b
	or c
	xor d
	ld [hl], a
	ret
.bits
	db 1, 2, 4, 8

; MOVE-5.62.171: shift only the four extension-identity bits
; after DeleteMove compacts the move/PP bytes. Nothing else in the Party
; structure is changed. Input wWhichPokemon = party slot,
; wExtendedMoveFlagsScratch = deleted raw move slot 0..3.
ShiftExtendedPartyMoveFlagsOnDelete::
	push bc
	push de
	push hl
	ld a, [wExtendedMoveFlagsScratch]
	cp NUM_MOVES
	jr nc, .done
	ld c, a
	ld b, 0
	ld hl, .lowMasks
	add hl, bc
	ld e, [hl]
	ld hl, .upperMasks
	add hl, bc
	ld d, [hl]
	ld a, [wWhichPokemon]
	cp PARTY_LENGTH
	jr nc, .done
	ld c, a
	ld b, 0
	ld hl, wExtendedPartyMoveFlags
	add hl, bc
	ld c, [hl]
	ld a, c
	and e
	ld b, a
	ld a, c
	and d
	srl a
	or b
	ld [hl], a
.done
	pop hl
	pop de
	pop bc
	ret
.lowMasks
	; REF-414A: a move-slot deletion must not shift a future species bit.
	; Current legal sidecars have bit 4 clear, so their results are unchanged.
	db MON_SIDECAR_SPECIES_MASK, MON_SIDECAR_SPECIES_MASK | $01
	db MON_SIDECAR_SPECIES_MASK | $03, MON_SIDECAR_SPECIES_MASK | $07
.upperMasks
	db $0e, $0c, $08, $00
