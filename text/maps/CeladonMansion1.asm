_CeladonMansion1Text1::
	text "Hello, dearie."
	line "Make yourself at"
	cont "home."
	done

_CeladonMansion1Text5::
	text "Celadon Mansion"
	line "Manager's Suite"
	done

IF DEF(BATTLE_TEST_BUILD)
_MoveTestPrepReadyText::
	text "TEST READY!"
	line "COINS: 9999"
	cont "HM05: FLASH"
	para "Redeem TM50 at"
	line "the GAME CORNER."
	done

_MoveTestPrepBagFullText::
	text "Please make room"
	line "in your BAG first."
	done
ENDC
