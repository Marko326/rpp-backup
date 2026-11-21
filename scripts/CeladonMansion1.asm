CeladonMansion1TextPointers:
	dw CeladonMansion1Text1
	dw CeladonMansion1Text2
	dw CeladonMansion1Text3
	dw CeladonMansion1Text4
	dw CeladonMansion1Text5
IF DEF(BATTLE_TEST_BUILD)
	dw CeladonMansion1TestNpcText
	dw CeladonMansion1MoveTestPrepText
ENDC

CeladonMansion1Text1: ; original old lady (always preserved)
	TX_FAR _CeladonMansion1Text1
	db "@"

CeladonMansion1Text2: ; Tutor 1
	TX_ASM
	ld a, 9 ; Thunder Punch
	jp CeladonMansionTutors

CeladonMansion1Text3: ; Tutor 2
	TX_ASM
	ld a, 10 ; Fire Punch
	jp CeladonMansionTutors

CeladonMansion1Text4: ; Tutor 3
	TX_ASM
	ld a, 11 ; Ice Punch
	jp CeladonMansionTutors

CeladonMansion1Text5: ; Sign on wall
	TX_FAR _CeladonMansion1Text5
	db "@"

IF DEF(BATTLE_TEST_BUILD)
CeladonMansion1TestNpcText: ; extra Pokey, TEST ROM only
    TX_ASM
    ; No Yes/No or TX_RAM: show the selection menu immediately.
    ; Its fixed bottom footer reads GameVersionText directly from ROM0.
    callab TestSuite_StartFromNpc
    call DisableWaitingAfterTextDisplay
    jp TextScriptEnd

; REF-372: TEST ROM only. The original prize vendor and Route 2 Aide
; remain the actual things under test. This helper supplies a Coin Case,
; enough coins for TM50, and HM05 for a postgame/disposable-save run.
; Do not give TM50 here: that would bypass the 7700-coin vendor check.
CeladonMansion1MoveTestPrepText:
	TX_ASM
	ld b, COIN_CASE
	call IsItemInBag
	jr nz, .hasCoinCase
	lb bc, COIN_CASE, 1
	call GiveItem
	jr nc, .noRoom
	SetEvent EVENT_GOT_COIN_CASE
.hasCoinCase
	; Coin counter uses two packed BCD bytes, capped at 9999.
	ld a, $99
	ld [wPlayerCoins], a
	ld [wPlayerCoins + 1], a
	ld b, HM_05
	call IsItemInBag
	jr nz, .ready
	lb bc, HM_05, 1
	call GiveItem
	jr nc, .noRoom
.ready
	ld hl, MoveTestPrepReadyText
	jp PrintTextAndTextScriptEnd
.noRoom
	ld hl, MoveTestPrepBagFullText
	jp PrintTextAndTextScriptEnd

MoveTestPrepReadyText:
	TX_FAR _MoveTestPrepReadyText
	db "@"

MoveTestPrepBagFullText:
	TX_FAR _MoveTestPrepBagFullText
	db "@"

ENDC
CeladonMansionTutors: ; Common to all three tutors
	ld [wWhichTrade], a
	callba MoveTutorScript
	jp TextScriptEnd
