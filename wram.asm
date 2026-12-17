
INCLUDE "constants.asm"
; EVC-5.46.02: WRAM/SRAM address annotations are synchronized with the current
; linker map. These comments are documentation only and do not define layout.


flag_array: MACRO
	ds ((\1) + 7) / 8
ENDM

box_struct_length EQU 25 + NUM_MOVES * 2
box_struct: MACRO
\1Species::    db
\1HP::         dw
\1BoxLevel::   db
\1Status::     db
\1Type::
\1Type1::      db
\1Type2::      db
\1CatchRate::  db
\1Moves::      ds NUM_MOVES
\1OTID::       dw
\1Exp::        ds 3
\1HPExp::      dw
\1AttackExp::  dw
\1DefenseExp:: dw
\1SpeedExp::   dw
\1SpecialExp:: dw
\1DVs::        ds 2
\1PP::         ds NUM_MOVES
ENDM

party_struct: MACRO
	box_struct \1
\1Level::      db
\1Stats::
\1MaxHP::      dw
\1Attack::     dw
\1Defense::    dw
\1Speed::      dw
\1Special::    dw
ENDM

battle_struct: MACRO
\1Species::    db
\1HP::         dw
\1BoxLevel::   db
\1Status::     db
\1Type::
\1Type1::      db
\1Type2::      db
\1CatchRate::  db
\1Moves::      ds NUM_MOVES
\1DVs::        ds 2
\1Level::      db
\1Stats::
\1MaxHP::      dw
\1Attack::     dw
\1Defense::    dw
\1Speed::      dw
\1Special::    dw
\1PP::         ds NUM_MOVES
ENDM


SECTION "WRAM Bank 0", WRAM0

wUnusedC000:: ; c000
	ds 1

wSoundID:: ; c001
	ds 1

wMuteAudioAndPauseMusic:: ; c002
; bit 7: whether sound has been muted
; all bits: whether the effective is active
; Store 1 to activate effect (any value in the range [1, 127] works).
; All audio is muted and music is paused. Sfx continues playing until it
; ends normally.
; Store 0 to resume music.
	ds 1

wDisableChannelOutputWhenSfxEnds:: ; c003
	ds 1

wStereoPanning:: ; c004
	ds 1

wSavedVolume:: ; c005
	ds 1

wChannelCommandPointers:: ; c006
	ds 16

wChannelReturnAddresses:: ; c016
	ds 16

wChannelSoundIDs:: ; c026
	ds 8

wChannelFlags1:: ; c02e
	ds 8

wChannelFlags2:: ; c036
	ds 8

wChannelDuties:: ; c03e
	ds 8

wChannelDutyCycles:: ; c046
	ds 8

wChannelVibratoDelayCounters:: ; c04e
; reloaded at the beginning of a note. counts down until the vibrato begins.
	ds 8

wChannelVibratoExtents:: ; c056
	ds 8

wChannelVibratoRates:: ; c05e
; high nybble is rate (counter reload value) and low nybble is counter.
; time between applications of vibrato.
	ds 8

wChannelFrequencyLowBytes:: ; c066
	ds 8

wChannelVibratoDelayCounterReloadValues:: ; c06e
; delay of the beginning of the vibrato from the start of the note
	ds 8

wChannelPitchBendLengthModifiers:: ; c076
	ds 8

wChannelPitchBendFrequencySteps:: ; c07e
	ds 8

wChannelPitchBendFrequencyStepsFractionalPart:: ; c086
	ds 8

wChannelPitchBendCurrentFrequencyFractionalPart:: ; c08e
	ds 8

wChannelPitchBendCurrentFrequencyHighBytes:: ; c096
	ds 8

wChannelPitchBendCurrentFrequencyLowBytes:: ; c09e
	ds 8

wChannelPitchBendTargetFrequencyHighBytes:: ; c0a6
	ds 8

wChannelPitchBendTargetFrequencyLowBytes:: ; c0ae
	ds 8

wChannelNoteDelayCounters:: ; c0b6
; Note delays are stored as 16-bit fixed-point numbers where the integer part
; is 8 bits and the fractional part is 8 bits.
	ds 8

wChannelLoopCounters:: ; c0be
	ds 8

wChannelNoteSpeeds:: ; c0c6
	ds 8

wChannelNoteDelayCountersFractionalPart:: ; c0ce
	ds 8

wChannelOctaves:: ; c0d6
	ds 8

wChannelVolumes:: ; c0de
; also includes fade for hardware channels that support it
	ds 8

wMusicWaveInstrument::
	ds 1

wSfxWaveInstrument::
	ds 1

wMusicTempo:: ; c0e8
	ds 2

wSfxTempo:: ; c0ea
	ds 2

wSfxHeaderPointer:: ; c0ec
	ds 2

wNewSoundID:: ; c0ee
	ds 1

wAudioROMBank:: ; c0ef
	ds 1

wAudioSavedROMBank:: ; c0f0
	ds 1

wFrequencyModifier:: ; c0f1
	ds 1

wTempoModifier:: ; c0f2
	ds 1

; MOVE-5.62.169: use eight bytes of the existing eleven-byte
; unused WRAM0 gap; the audio state that follows keeps its original address.
; One bit per move slot per party member; the ten-entry pilot reads these flags
; to distinguish expanded ordinals from ordinary low-byte move IDs.
wExtendedPartyMoveFlags:: ds PARTY_LENGTH
; MOVE-5.62.182: low nibble = player's four live battle slots;
; high nibble = enemy's four live battle slots. Not saved to SRAM.
wExtendedBattleMoveFlags:: ds 1
wExtendedMoveFlagsScratch:: ds 1
; MOVE-5.62.171: scoped learning, status and active battle identity.
wExtendedLearningMoveOrdinal:: ds 1 ; 0=ordinary, 1..NUM_EXTENDED_MOVES expanded
wExtendedStatusMoveFlags:: ds 1
wExtendedActiveMoveOrdinal:: ds 1

wHaltAudio:: ds 1
wSFXDontWait:: ds 1

SECTION "Sprite State Data", WRAM0[$c100]

wSpriteDataStart::

wSpriteStateData1:: ; c100
; data for all sprites on the current map
; holds info for 16 sprites with $10 bytes each
; player sprite is always sprite 0
; C1x0: picture ID (fixed, loaded at map init)
; C1x1: movement status (0: uninitialized, 1: ready, 2: delayed, 3: moving)
; C1x2: sprite image index (changed on update, $ff if off screen, includes facing direction, progress in walking animation and a sprite-specific offset)
; C1x3: Y screen position delta (-1,0 or 1; added to c1x4 on each walking animation update)
; C1x4: Y screen position (in pixels, always 4 pixels above grid which makes sprites appear to be in the center of a tile)
; C1x5: X screen position delta (-1,0 or 1; added to c1x6 on each walking animation update)
; C1x6: X screen position (in pixels, snaps to grid if not currently walking)
; C1x7: intra-animation-frame counter (counting upwards to 4 until c1x8 is incremented)
; C1x8: animation frame counter (increased every 4 updates, hold four states (totalling to 16 walking frames)
; C1x9: facing direction (0: down, 4: up, 8: left, $c: right)
; C1xA
; C1xB
; C1xC
; C1xD
; C1xE
; C1xF
spritestatedata1: MACRO
\1SpriteStateData1::
\1PictureID:: db
\1MovementStatus:: db
\1SpriteImageIdx:: db
\1YStepVector:: db
\1YPixels:: db
\1XStepVector:: db
\1XPixels:: db
\1IntraAnimFrameCounter:: db
\1AnimFrameCounter:: db
\1FacingDirection:: db
	ds 6
\1SpriteStateData1End::
endm

	spritestatedata1 Player
	spritestatedata1 Sprite01
	spritestatedata1 Sprite02
	spritestatedata1 Sprite03
	spritestatedata1 Sprite04
	spritestatedata1 Sprite05
	spritestatedata1 Sprite06
	spritestatedata1 Sprite07
	spritestatedata1 Sprite08
	spritestatedata1 Sprite09
	spritestatedata1 Sprite10
	spritestatedata1 Sprite11
	spritestatedata1 Sprite12
	spritestatedata1 Sprite13
	spritestatedata1 Sprite14
	spritestatedata1 Sprite15
	; ds $10 * $10


;SECTION "Sprite State Data 2", WRAM0[$c200]

wSpriteStateData2:: ; c200
; more data for all sprites on the current map
; holds info for 16 sprites with $10 bytes each
; player sprite is always sprite 0
; C2x0: walk animation counter (counting from $10 backwards when moving)
; C2x1:
; C2x2: Y displacement (initialized at 8, supposed to keep moving sprites from moving too far, but bugged)
; C2x3: X displacement (initialized at 8, supposed to keep moving sprites from moving too far, but bugged)
; C2x4: Y position (in 2x2 tile grid steps, topmost 2x2 tile has value 4)
; C2x5: X position (in 2x2 tile grid steps, leftmost 2x2 tile has value 4)
; C2x6: movement byte 1 (determines whether a sprite can move, $ff:not moving, $fe:random movements, others unknown)
; C2x7: (?) (set to $80 when in grass, else $0; may be used to draw grass above the sprite)
; C2x8: delay until next movement (counted downwards, status (c1x1) is set to ready if reached 0)
; C2x9
; C2xA
; C2xB
; C2xC
; C2xD
; C2xE: sprite image base offset (in video ram, player always has value 1, used to compute c1x2)
; C2xF
spritestatedata2: MACRO
\1SpriteStateData2::
\1WalkAnimationCounter:: db
	ds 1
\1YDisplacement:: db
\1XDisplacement:: db
\1MapY:: db
\1MapX:: db
\1MovementByte1:: db
\1GrassPriority:: db
\1MovementDelay:: db
	ds 5
\1SpriteImageBaseOffset:: db
	ds 1
\1SpriteStateData2End::
endm

	spritestatedata2 Player
	spritestatedata2 Sprite01
	spritestatedata2 Sprite02
	spritestatedata2 Sprite03
	spritestatedata2 Sprite04
	spritestatedata2 Sprite05
	spritestatedata2 Sprite06
	spritestatedata2 Sprite07
	spritestatedata2 Sprite08
	spritestatedata2 Sprite09
	spritestatedata2 Sprite10
	spritestatedata2 Sprite11
	spritestatedata2 Sprite12
	spritestatedata2 Sprite13
	spritestatedata2 Sprite14
	spritestatedata2 Sprite15
	; ds $10 * $10

wSpriteDataEnd::


SECTION "OAM Buffer", WRAM0[$c300]

wOAMBuffer:: ; c300
; buffer for OAM data. Copied to OAM by DMA
	ds 4 * 40

wTileMap:: ; c3a0
; buffer for tiles that are visible on screen (20 columns by 18 rows)
	ds 20 * 18

wSerialPartyMonsPatchList:: ; c508
; list of indexes to patch with SERIAL_NO_DATA_BYTE after transfer

wTileMapBackup:: ; c508
; buffer for temporarily saving and restoring current screen's tiles
; (e.g. if menus are drawn on top)
;	ds 20 * 18

	ds 200

wSerialEnemyMonsPatchList:: ; c5d0
; list of indexes to patch with SERIAL_NO_DATA_BYTE after transfer
	ds 200

	ds 80

wTempLevel::
wTempDVs::
wAIBuffer1::
wTempMoveID::
wTempPic::
wOverworldMap:: ; c6e8
	; ANM-5.61.94: Icy Wind reuses three page-aligned slices of this existing scratch area while
	; its raster is active. Splitting the ds keeps every following WRAM address unchanged.
	ds $18
wIcyWindWaveBufferA:: ; c700, visible raster table A (144 bytes)
	ds SCREEN_HEIGHT_PIXELS
	ds $70 ; pad to the next page so the ISR only needs a high-byte selector
wIcyWindWaveBufferB:: ; c800, visible raster table B (144 bytes)
	ds SCREEN_HEIGHT_PIXELS
	ds $70 ; pad to the next page
wIcyWindWaveRaw:: ; c900, unclamped Gold ring used to build the next table
	ds SCREEN_HEIGHT_PIXELS
wIcyWindRasterHue:: ; c990, next frame's staged BGP/OBP1 value
	ds 1
	ds 1300 - $2a9

wRedrawRowOrColumnSrcTiles:: ; cbfc
; the tiles of the row or column to be redrawn by RedrawRowOrColumn
	ds SCREEN_WIDTH * 2

; coordinates of the position of the cursor for the top menu item (id 0)
wTopMenuItemY:: ; cc24
	ds 1
wTopMenuItemX:: ; cc25
	ds 1

wCurrentMenuItem:: ; cc26
; the id of the currently selected menu item
; the top item has id 0, the one below that has id 1, etc.
; note that the "top item" means the top item currently visible on the screen
; add this value to [wListScrollOffset] to get the item's position within the list
	ds 1

wTileBehindCursor:: ; cc27
; the tile that was behind the menu cursor's current location
	ds 1

wMaxMenuItem:: ; cc28
; id of the bottom menu item
	ds 1

wMenuWatchedKeys:: ; cc29
; bit mask of keys that the menu will respond to
	ds 1

wLastMenuItem:: ; cc2a
; id of previously selected menu item
	ds 1

wPartyAndBillsPCSavedMenuItem:: ; cc2b
; It is mainly used by the party menu to remember the cursor position while the
; menu isn't active.
; It is also used to remember the cursor position of mon lists (for the
; withdraw/deposit/release actions) in Bill's PC so that it doesn't get lost
; when you choose a mon from the list and a sub-menu is shown. It's reset when
; you return to the main Bill's PC menu.
	ds 1

wBagSavedMenuItem:: ; cc2c
; It is used by the bag list to remember the cursor position while the menu
; isn't active.
	ds 1

wBattleAndStartSavedMenuItem:: ; cc2d
; The battle menu uses it so that the cursor position doesn't get lost when
; a sub-menu is shown. It's reset at the start of each battle. START has its
; own session-only cursor below, so battle resets cannot disturb the START menu.
	ds 1

wPlayerMoveListIndex:: ; cc2e
	ds 1

wPlayerMonNumber:: ; cc2f
; index in party of currently battling mon
	ds 1

wMenuCursorLocation:: ; cc30
; the address of the menu cursor's current location within wTileMap
	ds 2

wStartMenuSavedMenuItem:: ; cc32
; MENU-5.62.11: low 7 bits are the session-only START cursor; bit 7 marks that
; this START session used the legacy Bank-0 text path and needs full map/sprite restore.
; It stays outside wMainData, never enters .sav, and MainMenu clears it per session.
	ds 1

wPokedexSavedSelection:: ; cc33
; REF-415X: session-only validity latch for wNationalDexSaved415X (bank 3).
; MainMenu resets it to zero. It is outside wMainData and never enters .sav.
	ds 1

wMenuJoypadPollCount:: ; cc34
; how many times should HandleMenuInput poll the joypad state before it returns?
	ds 1

wMenuItemToSwap:: ; cc35
; id of menu item selected for swapping (counts from 1) (0 means that no menu item has been selected for swapping)
	ds 1

wListScrollOffset:: ; cc36
; offset of the current top menu item from the beginning of the list
; keeps track of what section of the list is on screen
	ds 1

wMenuWatchMovingOutOfBounds:: ; cc37
; If non-zero, then when wrapping is disabled and the player tries to go past
; the top or bottom of the menu, return from HandleMenuInput. This is useful for
; menus that have too many items to display at once on the screen because it
; allows the caller to scroll the entire menu up or down when this happens.
	ds 1

wTradeCenterPointerTableIndex:: ; cc38
	ds 1

wRepeatFishingRod:: ; cc39
; OLD_ROD/GOOD_ROD/SUPER_ROD only while a no-bite retry prompt is pending.
; Runtime-only; never saved.
	ds 1

wTextDest:: ; cc3a
; destination pointer for text output
; this variable is written to, but is never read from
	ds 2

wDoNotWaitForButtonPressAfterDisplayingText:: ; cc3c
; if non-zero, skip waiting for a button press after displaying text in DisplayTextID
	ds 1

wSerialSyncAndExchangeNybbleReceiveData:: ; cc3d
; the final received nybble is stored here by Serial_SyncAndExchangeNybble

wSerialExchangeNybbleTempReceiveData:: ; cc3d
; temporary nybble used by Serial_ExchangeNybble

wLinkMenuSelectionReceiveBuffer:: ; cc3d
; two byte buffer
; the received menu selection is stored twice
	ds 1

wSerialExchangeNybbleReceiveData:: ; cc3e
; the final received nybble is stored here by Serial_ExchangeNybble
	ds 1

; cc3f-cc40 are touched by TradeCenter_SelectMon's four-byte serial scratch clear.
	ds 2

wMoveDexSavedSelection:: ; cc41
; Session-only MoveDex selection as a 1-based move ID. 0 means no saved
; selection yet. It is outside wMainData, so it never enters .sav.
	ds 1

wSerialExchangeNybbleSendData:: ; cc42
; this nybble is sent when using Serial_SyncAndExchangeNybble or Serial_ExchangeNybble

wLinkMenuSelectionSendBuffer:: ; cc42
; two byte buffer
; the menu selection byte is stored twice before sending

	ds 5

wLinkTimeoutCounter:: ; cc47
; 1 byte

wUnknownSerialCounter:: ; cc47
; 2 bytes

wEnteringCableClub:: ; cc47
	ds 1

	ds 1

wWhichTradeMonSelectionMenu:: ; cc49
; $00 = player mons
; $01 = enemy mons

wMonDataLocation:: ; cc49
; 0 = player's party
; 1 = enemy party
; 2 = current box
; 3 = daycare
; 4 = in-battle mon
;
; AddPartyMon uses it slightly differently.
; If the lower nybble is 0, the mon is added to the player's party, else the enemy's.
; If the entire value is 0, then the player is allowed to name the mon.
	ds 1

wMenuWrappingEnabled:: ; cc4a
; set to 1 if you can go from the bottom to the top or top to bottom of a menu
; set to 0 if you can't go past the top or bottom of the menu
	ds 1

wCheckFor180DegreeTurn:: ; cc4b
; whether to check for 180-degree turn (0 = don't, 1 = do)
	ds 1

wStartPartySavedMenuItem:: ; cc4c
; Session-only START -> POKEMON cursor. The generic party-menu cursor at cc2b is
; cleared/repurposed by battles and Bill's PC, so START keeps its own copy here.
; This byte is outside wMainData and therefore never enters .sav.
	ds 1

wMissableObjectIndex:: ; cc4d
	ds 1

wPredefID:: ; cc4e
	ds 1
wPredefRegisters:: ; cc4f
	ds 6

wTrainerHeaderFlagBit:: ; probably removable once I switch to Gen 2 style event flags
	ds 1

; Link opponent identity exchanged before entering the Cable Club map.
; 0 = Red/male, 1 = Green/female.
wLinkEnemyTrainerGender::
	ds 1

wNPCMovementScriptPointerTableNum:: ; cc57
; which NPC movement script pointer is being used
; 0 if an NPC movement script is not running
	ds 1

wNPCMovementScriptBank:: ; cc58
; ROM bank of current NPC movement script
	ds 1

; Keep battle-state flags in previously unused WRAM. This prevents them from
; entering the serial player-data block and also preserves Red++ save offsets.
wIsTrainerBattle::
	ds 1
wWasTrainerBattle::
	ds 1

wUnusedCC5B:: ; cc5b

wVermilionDockTileMapBuffer:: ; cc5b
; 180 bytes

wOaksAideRewardItemName:: ; cc5b

wDexRatingNumMonsSeen:: ; cc5b

wFilteredBagItems:: ; cc5b
; List of bag items that has been filtered to a certain type of items,
; such as drinks or fossils.

; Categorized Bag view. V3 reuses this same union through numeric offsets in
; constants/item_constants.asm; other existing users keep the canonical symbol.
wBagPocketList EQU wFilteredBagItems ; legacy V2 alias

wElevatorWarpMaps:: ; cc5b

wMonPartySpritesSavedOAM:: ; cc5b
; Saved copy of OAM for the first frame of the animation to make it easy to
; flip back from the second frame.
; $60 bytes

wTrainerCardBlkPacket:: ; cc5b
; $40 bytes

wSlotMachineSevenAndBarModeChance:: ; cc5b
; If a random number greater than this value is generated, then the player is
; allowed to have three 7 symbols or bar symbols line up.
; So, this value is actually the chance of NOT entering that mode.
; If the slot is lucky, it equals 250, giving a 5/256 (~2%) chance.
; Otherwise, it equals 253, giving a 2/256 (~0.8%) chance.

wHallOfFame:: ; cc5b
wBoostExpByExpAll:: ; cc5b
wAnimationType:: ; cc5b
; values between 0-6. Shake screen horizontally, shake screen vertically, blink Pokemon...

wNPCMovementDirections:: ; cc5b
	ds 1

wDexRatingNumMonsOwned:: ; cc5c
	ds 1

wDexRatingText:: ; cc5d
	ds 1

wSlotMachineSavedROMBank:: ; cc5e
; ROM back to return to when the player is done with the slot machine
	ds 1

	ds 26

wAnimPalette:: ; cc79
	ds 1

; Reserve $CC95 from the old anonymous $CC7A-$CC96 scratch range.
; Runtime-only cave-family visit state; not SRAM / not a save layout change.
	ds 27
wFlashCaveVisitState:: ; cc95, bits 0-5 cave family, bit6 sign ready, bit7 pending
	ds 1
ASSERT wFlashCaveVisitState == $cc95
; Runtime map-sign region tag; NOT stored in the main save or box save.
wMapNameSignLastRegion:: ; cc96, 0 = Kanto/legacy, 1 = Johto
	ds 1
ASSERT wMapNameSignLastRegion == $cc96

wNPCMovementDirections2:: ; cc97

wSwitchPartyMonTempBuffer:: ; cc97
; temporary buffer when swapping party mon data
wEnemyWentFirst::
; 1 = enemy mon attacked before player mon in battle
; 0 = player mon attacked before enemy mon in battle
wShinyMonFlag::
; Bit 0 is set if the mon should be Shiny.
; Bit 1 is set for enemy mon animation, reset for player mon animation
wRelearnableMoves::
; MOVE-5.62.171: Relearner list uses count + at most 32 IDs + $ff.
; This NPC-only list continues into otherwise inactive overworld-movement
; scratch after the old ten bytes. No WRAM addresses or save offsets move.
; The overworld movement decoder must not run while this NPC list is live.
wDeletableMoves::
; List of move ids that can be deleted (Move Deleter)
; First byte is the number of moves in this list.
; List is terminated with $ff
	ds 1
wGenderTemp::
; temporary buffer used when checking/displaying a Pokemon's gender
	ds 9

wNumStepsToTake:: ; cca1
; used in Pallet Town scripted movement
	ds 49
; The scratch union beginning at wRelearnableMoves ends before $CCD2.
ASSERT wRelearnableMoves + MOVE_RELEARNER_MAX_MOVES + 2 <= wNumStepsToTake + 49

wRLEByteCount:: ; ccd2
	ds 1

wAddedToParty:: ; ccd3
; 0 = not added
; 1 = added

wSimulatedJoypadStatesEnd:: ; ccd3
; this is the end of the joypad states
; the list starts above this address and extends downwards in memory until here
; overloaded with below labels

wParentMenuItem:: ; ccd3

wCanEvolveFlags:: ; ccd3
; 1 flag for each party member indicating whether it can evolve
; The purpose of these flags is to track which mons levelled up during the
; current battle at the end of the battle when evolution occurs.
; Other methods of evolution simply set it by calling TryEvolvingMon.
	ds 1

wForceEvolution:: ; ccd4
	ds 1

; if [ccd5] != 1, the second AI layer is not applied
wAILayer2Encouragement:: ; ccd5
	ds 1
	ds 1

; current HP of player and enemy substitutes
wPlayerSubstituteHP:: ; ccd7
	ds 1
wEnemySubstituteHP:: ; ccd8
	ds 1

wTestBattlePlayerSelectedMove:: ; ccd9
; The player's selected move during a test battle.
; InitBattleVariables sets it to the move Pound.
	ds 1

	ds 1

wMoveMenuType:: ; ccdb
; 0=regular, 1=mimic, 2=above message box (relearn, heal pp..)
	ds 1

wPlayerSelectedMove:: ; ccdc
	ds 1
wEnemySelectedMove:: ; ccdd
	ds 1

wLinkBattleRandomNumberListIndex:: ; ccde
	ds 1

wAICount:: ; ccdf
; number of times remaining that AI action can occur
	ds 1

wSuckerPunchAIState:: ; cce0, SP-5.62.34
; 0 = normal AI timing; 1 = AI checked/no action; 2 = AI item/switch already used
	ds 1

; REF-414R: former padding, TEST-only full-screen preview VRAM ownership.
wStagedPreviewOwnsVram414R:: ds 1

wEnemyMoveListIndex:: ; cce2
	ds 1

wLastSwitchInEnemyMonHP:: ; cce3
; The enemy mon's HP when it was switched in or when the current player mon
; was switched in, which was more recent.
; It's used to determine the message to print when switching out the player mon.
	ds 2

wTotalPayDayMoney:: ; cce5
; total amount of money made using Pay Day during the current battle
	ds 3

wSafariEscapeFactor:: ; cce8
	ds 1
wSafariBaitFactor:: ; cce9
	ds 1;

wWildEncounterFormMarker:: ; ccea
; WLD-5.62.23: original wild-instance marker for the current battle. InitBattleVariables
; already clears this battle-runtime byte before each encounter; it then survives
; Transform and later LoadEnemyMonData refreshes until the battle ends.
	ds 1

wTransformedEnemyMonOriginalDVs:: ; cceb
	ds 2

wMonIsDisobedient:: ds 1 ; cced

wPlayerDisabledMoveNumber:: ds 1 ; ccee
wEnemyDisabledMoveNumber:: ds 1 ; ccef

wInHandlePlayerMonFainted:: ; ccf0
; When running in the scope of HandlePlayerMonFainted, it equals 1.
; When running in the scope of HandleEnemyMonFainted, it equals 0.
	ds 1

wPlayerUsedMove:: ds 1 ; ccf1
wEnemyUsedMove:: ds 1 ; ccf2

wEnemyMonMinimized:: ds 1 ; ccf3

; MOVE-5.62.147: bit 7 marks a hit on the pre-damage target Substitute;
; all existing success checks treat this byte as nonzero/zero.
wMoveDidntMiss:: ds 1 ; ccf4

wPartyFoughtCurrentEnemyFlags:: ; ccf5
; flags that indicate which party members have fought the current enemy mon
	flag_array 6

wLowHealthAlarmDisabled:: ; ccf6
; Whether the low health alarm has been disabled due to the player winning the
; battle.
	ds 1

wPlayerMonMinimized:: ; ccf7
	ds 1

; Per-Pocket Battle Bag cursor memory. These bytes come from the explicitly unused
; battle-runtime gap and are not saved. Each entry stores one absolute filtered
; index for ITEM / BALL / BERRY / KEY during the current battle session.
wBattleBagSavedPositions:: ds 4
	; MOVE-5.62.187: two unsaved Mirror Move memory identity bits share one
	; byte of the existing battle-runtime gap. 0 = player, 1 = enemy.
	; This does not move any WRAM address or use saved Party/box storage.
wMirrorMoveLastSelectedExtendedFlags:: ds 1
; DYN-5.62.200: actual HP damage received in the current battle round.
; The former eight-byte unused battle-runtime gap ($CCFD-$CD04) is shared
; neither with save data nor Battle Bag's separate $CD07-$CD0E scratch.
; Big-endian damage, then 1 only for an eligible physical attack.
; Counter reads the RECEIVER's record, never the other side's move menu.
wCounterDamageToPlayer:: ds 2
wCounterDamageToPlayerValid:: ds 1
wCounterDamageToEnemy:: ds 2
wCounterDamageToEnemyValid:: ds 1
	ds 2 ; preserve the existing offset of wLuckySlotHiddenObjectIndex

wLuckySlotHiddenObjectIndex:: ; cd05

wEnemyNumHits:: ; cd05
; number of hits by enemy in attacks like Double Slap, etc.

wEnemyBideAccumulatedDamage:: ; cd05
; the amount of damage accumulated by the enemy while biding (2 bytes)
	ds 2

; Eight bytes unused by the normal battle runtime. Battle Bag owns them only while
; its filtered view is open. This is unsaved WRAM, so no .sav value can become
; Battle Bag state. START never uses these aliases because its Slot Map owns the
; overlapping $cc5b-$cd2f union instead.
wBattleBagPocket:: ds 1
wBattleBagCachedPocket:: ds 1
wBattleBagCachedScroll:: ds 1
wBattleBagDescriptionCache:: ds 1
; Player PC description drawing uses this exported byte outside battle.
; Its START Bag cache at $CCD3 aliases wParentMenuItem, so cannot be used.
; No new WRAM/SRAM: PC and Battle Bag cannot be active together.
wBattleBagVisibleSlots:: ds 4

wInGameTradeGiveMonSpecies:: ; cd0f

wPlayerMonUnmodifiedLevel:: ; cd0f
	ds 1

wInGameTradeTextPointerTablePointer:: ; cd10

wPlayerMonUnmodifiedMaxHP:: ; cd10
	ds 2

wInGameTradeTextPointerTableIndex:: ; cd12

wPlayerMonUnmodifiedAttack:: ; cd12
	ds 1
wInGameTradeGiveMonName:: ; cd13
	ds 1
wPlayerMonUnmodifiedDefense:: ; cd14
	ds 2
wPlayerMonUnmodifiedSpeed:: ; cd16
	ds 2
wPlayerMonUnmodifiedSpecial:: ; cd18
	ds 2

; stat modifiers for the player's current pokemon
; value can range from 1 - 13 ($1 to $D)
; 7 is normal

wPlayerMonStatMods::
wPlayerMonAttackMod:: ; cd1a
	ds 1
wPlayerMonDefenseMod:: ; cd1b
	ds 1
wPlayerMonSpeedMod:: ; cd1c
	ds 1
wPlayerMonSpecialMod:: ; cd1d
	ds 1

wInGameTradeReceiveMonName:: ; cd1e

wPlayerMonAccuracyMod:: ; cd1e
	ds 1
wPlayerMonEvasionMod:: ; cd1f
	ds 1

; unused
	ds 3

wEnemyMonUnmodifiedLevel:: ; cd23
	ds 1
wEnemyMonUnmodifiedMaxHP:: ; cd24
	ds 2
wEnemyMonUnmodifiedAttack:: ; cd26
	ds 2
wEnemyMonUnmodifiedDefense:: ; cd28
	ds 1

wInGameTradeMonNick:: ; cd29
	ds 1

wEnemyMonUnmodifiedSpeed:: ; cd2a
	ds 2
wEnemyMonUnmodifiedSpecial:: ; cd2c
	ds 1

wEngagedTrainerClass:: ; cd2d
	ds 1
wEngagedTrainerSet:: ; cd2e
;	ds 1

; stat modifiers for the enemy's current pokemon
; value can range from 1 - 13 ($1 to $D)
; 7 is normal

wEnemyMonStatMods::
wEnemyMonAttackMod:: ; cd2e
	ds 1
wEnemyMonDefenseMod:: ; cd2f
	ds 1
wEnemyMonSpeedMod:: ; cd30
	ds 1
wEnemyMonSpecialMod:: ; cd31
	ds 1
wEnemyMonAccuracyMod:: ; cd32
	ds 1
wEnemyMonEvasionMod:: ; cd33
	ds 1

wInGameTradeReceiveMonSpecies::
	ds 1

; FORM-5.62.13/FORM-5.62.20: trade-animation regional-form scratch.
wTradedPlayerMonFormMarker:: ; cd35
	ds 1
wInGameTradeReceiveMonForm:: ; cd36; runtime form until trade animation preparation
wTradedEnemyMonFormMarker:: ; same byte becomes the validated persistent marker
wHoFMonFormMarker:: ; shared display scratch; trade and Hall of Fame do not overlap
	ds 1

wNPCMovementDirections2Index:: ; cd37

wUnusedCD37:: ; cd37

; CD37 remains shared event/BAG scratch; Pokédex facing is no longer stored here.
wFilteredBagItemsCount:: ; cd37
; number of items in wFilteredBagItems list
	ds 1

wSimulatedJoypadStatesIndex:: ; cd38
; the next simulated joypad state is at wSimulatedJoypadStatesEnd plus this value minus 1
; 0 if the joypad state is not being simulated
	ds 1

wWastedByteCD39:: ; cd39
wBagPocketActive::
; This byte was previously only written with zero by the surfing helper, so it
; can safely act as the transient "categorized player Bag list is open" flag.
	ds 1

wWastedByteCD3A:: ; cd3a; mutually exclusive transient scratch aliases
wPokedexViewForm::
wWaterfallClimbing:: ; $A1 armed / $A2 stepping; never active while the Pokedex is open
; Pokédex Info-only view form. Outside the Pokédex this byte remains the existing
; overworld scratch byte; full-screen Pokédex use and overworld movement do not overlap.
	ds 1

wOverrideSimulatedJoypadStatesMask:: ; cd3b
; mask indicating which real button presses can override simulated ones
; XXX is it ever not 0?
	ds 1

; Shared fixed-WRAM battle-animation VBlank/raster state. Storage is unchanged:
; ANM-5.62.07: 0 = off, 1 = WX latch, 2/3 = Icy Wind active/stop, 4/5 = Iron Tail SCX active/stop.
wBattleAnimRasterMode:: ; cd3c
wBattleAnimWXEnabled::
	ds 1

wBattleAnimRasterTableHigh:: ; cd3d; Icy Wind uses $c7/$c8; Iron Tail stores staged absolute SCX; WX mode uses a pixel value
wBattleAnimWX::
wFallingObjectsMovementData:: ; cd3d
; up to 20 bytes (one byte for each falling object)

wSavedY:: ; cd3d

wTempSCX:: ; cd3d

wBattleTransitionCircleScreenQuadrantY:: ; cd3d
; 0 = upper half (Y < 9)
; 1 = lower half (Y >= 9)

wBattleTransitionCopyTilesOffset:: ; cd3d
; 2 bytes
; after 1 row/column has been copied, the offset to the next one to copy from

wInwardSpiralUpdateScreenCounter:: ; cd3d
; counts down from 7 so that every time 7 more tiles of the spiral have been
; placed, the tile map buffer is copied to VRAM so that progress is visible

wHoFTeamIndex:: ; cd3d

wSSAnneSmokeDriftAmount:: ; cd3d
; multiplied by 16 to get the number of times to go right by 2 pixels

wRivalStarterTemp:: ; cd3d

wBoxMonCounts:: ; cd3d
; 12 bytes
; array of the number of mons in each box

wDexMaxSeenMon:: ; cd3d

; MoveDex 打开期间复用同一个临时字节保存“最高已见技能编号”。
; Pokédex 与 MoveDex 不会同时运行，因此不新增 WRAM 占用。
wMoveDexMaxSeenMove:: ; cd3d

wPPRestoreItem:: ; cd3d

wWereAnyMonsAsleep:: ; cd3d

wCanPlaySlots:: ; cd3d

wNumShakes:: ; cd3d

wDayCareStartLevel:: ; cd3d
; the level of the mon at the time it entered day care

wWhichBadge:: ; cd3d

wPriceTemp:: ; cd3d
; 3-byte BCD number

wTitleMonSpecies:: ; cd3d

wPlayerCharacterOAMTile:: ; cd3d

wMoveDownSmallStarsOAMCount:: ; cd3d
; the number of small stars OAM entries to move down

wChargeMoveNum:: ; cd3d

wCoordIndex:: ; cd3d

wOptionsTextSpeedCursorX:: ; cd3d

wBoxNumString:: ; cd3d

wTrainerInfoTextBoxWidthPlus1:: ; cd3d

wSwappedMenuItem:: ; cd3d

wHoFMonSpecies:: ; cd3d

wFieldMoves:: ; cd3d
; 4 bytes
; the current mon's field moves

wBadgeNumberTile:: ; cd3d
; tile ID of the badge number being drawn

wRodResponse:: ; cd3d
; 0 = no bite
; 1 = bite
; 2 = no fish on map

wWhichTownMapLocation:: ; cd3d

wStoppingWhichSlotMachineWheel:: ; cd3d
; which wheel the player is trying to stop
; 0 = none, 1 = wheel 1, 2 = wheel 2, 3 or greater = wheel 3

wTradedPlayerMonSpecies:: ; cd3d

wTradingWhichPlayerMon:: ; cd3d

wChangeBoxSavedMapTextPointer:: ; cd3d

wFlyAnimUsingCoordList:: ; cd3d

wPlayerSpinInPlaceAnimFrameDelay:: ; cd3d

wPlayerSpinWhileMovingUpOrDownAnimDeltaY:: ; cd3d

wHiddenObjectFunctionArgument:: ; cd3d

wWhichTrade:: ; cd3d
; which entry from TradeMons to select

wWhichSlidingPuzzle::
; which sliding tile puzzle to load

wTrainerSpriteOffset:: ; cd3d

wUnusedCD3D:: ; cd3d
	ds 1

wHUDPokeballGfxOffsetX:: ; cd3e
; difference in X between the next ball and the current one

wBattleTransitionCircleScreenQuadrantX:: ; cd3e
; 0 = left half (X < 10)
; 1 = right half (X >= 10)

wSSAnneSmokeX:: ; cd3e

wRivalStarterBallSpriteIndex:: ; cd3e

wDayCareNumLevelsGrown:: ; cd3e

wOptionsBattleAnimCursorX:: ; cd3e

wTrainerInfoTextBoxWidth:: ; cd3e

wHoFPartyMonIndex:: ; cd3e

wNumCreditsMonsDisplayed:: ; cd3e
; the number of credits mons that have been displayed so far

wBadgeNameTile:: ; cd3e
; first tile ID of the name being drawn

wFlyLocationsList:: ; cd3e
; Legacy Fly-list scratch address. FLY011 uses wBuffer + 1 instead because the
; expanded special list is larger than the original 11-city list.

wSlotMachineWheel1Offset:: ; cd3e

wTradedEnemyMonSpecies:: ; cd3e

wTradingWhichEnemyMon:: ; cd3e

wFlyAnimCounter:: ; cd3e

wPlayerSpinInPlaceAnimFrameDelayDelta:: ; cd3e

wPlayerSpinWhileMovingUpOrDownAnimMaxY:: ; cd3e

wHiddenObjectFunctionRomBank:: ; cd3e

wTrainerEngageDistance:: ; cd3e
	ds 1

wHUDGraphicsTiles:: ; cd3f
; 3 bytes

wDayCareTotalCost:: ; cd3f
; 2-byte BCD number

wJigglypuffFacingDirections:: ; cd3f

wOptionsMusicCursorX:: ; cd3f

wTrainerInfoTextBoxNextRowOffset:: ; cd3f

wHoFMonLevel:: ; cd3f

wBadgeOrFaceTiles:: ; cd3f
; 8 bytes
; a list of the first tile IDs of each badge or face (depending on whether the
; badge is owned) to be drawn on the trainer screen

wSlotMachineWheel2Offset:: ; cd3f

wNameOfPlayerMonToBeTraded:: ; cd3f

wFlyAnimBirdSpriteImageIndex:: ; cd3f

wPlayerSpinInPlaceAnimFrameDelayEndValue:: ; cd3f

wPlayerSpinWhileMovingUpOrDownAnimFrameDelay:: ; cd3f

wHiddenObjectIndex:: ; cd3f

wTrainerFacingDirection:: ; cd3f
	ds 1

wHoFMonOrPlayer:: ; cd40
; show mon or show player?
; 0 = mon
; 1 = player

wSlotMachineWheel3Offset:: ; cd40

wPlayerSpinInPlaceAnimSoundID:: ; cd40

wHiddenObjectY:: ; cd40

wTrainerScreenY:: ; cd40

wOptionsMenuPage:: ; cd40
	ds 1

wDayCarePerLevelCost:: ; cd41
; 2-byte BCD number (always set to $0100)

wHoFTeamIndex2:: ; cd41

wHiddenItemOrCoinsIndex:: ; cd41

wTradedPlayerMonOT:: ; cd41

wHiddenObjectX:: ; cd41

wSlotMachineWinningSymbol:: ; cd41
; the OAM tile number of the upper left corner of the winning symbol minus 2

wNumFieldMoves:: ; cd41

wSlotMachineWheel1BottomTile:: ; cd41

wTrainerScreenX:: ; cd41
	ds 1
; a lot of the uses for these values use more than the said address

wHoFTeamNo:: ; cd42

wSlotMachineWheel1MiddleTile:: ; cd42

wFieldMovesLeftmostXCoord:: ; cd42
	ds 1

wLastFieldMoveID:: ; cd43
; unused

wSlotMachineWheel1TopTile:: ; cd43
	ds 1

wSlotMachineWheel2BottomTile:: ; cd44
	ds 1

wSlotMachineWheel2MiddleTile:: ; cd45
	ds 1

wTempCoins1:: ; cd46
; 2 bytes
; temporary variable used to add payout amount to the player's coins

wSlotMachineWheel2TopTile:: ; cd46
	ds 1

wBattleTransitionSpiralDirection:: ; cd47
; 0 = outward, 1 = inward

wSlotMachineWheel3BottomTile:: ; cd47
	ds 1

wSlotMachineWheel3MiddleTile:: ; cd48

wFacingDirectionList:: ; cd48
; 4 bytes (also, the byte before the start of the list (cd47) is used a temp
;          variable when the list is rotated)
; used when spinning the player's sprite
	ds 1

wSlotMachineWheel3TopTile:: ; cd49

wTempObtainedBadgesBooleans::
; 8 bytes
; temporary list created when displaying the badges on the trainer screen
; one byte for each badge; 0 = not obtained, 1 = obtained
	ds 1

wTempCoins2:: ; cd4a
; 2 bytes
; temporary variable used to subtract the bet amount from the player's coins

wFlyLocationsAxis:: ; cd4a
; Fly menu scratch state: 0 = city axis (Up/Down), 1 = special axis (Left/Right).

wPayoutCoins:: ; cd4a
; 2 bytes
	ds 2

wTradedPlayerMonOTID:: ; cd4c

wSlotMachineFlags:: ; cd4c
; These flags are set randomly and control when the wheels stop.
; bit 6: allow the player to win in general
; bit 7: allow the player to win with 7 or bar (plus the effect of bit 6)
	ds 1

wSlotMachineWheel1SlipCounter:: ; cd4d
; wheel 1 can "slip" while this is non-zero

wCutTile:: ; cd4d
; $3d = tree tile
; $52 = grass tile
	ds 1

wSlotMachineWheel2SlipCounter:: ; cd4e
; wheel 2 can "slip" while this is non-zero

wTradedEnemyMonOT:: ; cd4e
	ds 1

wSavedPlayerScreenY:: ; cd4f

wSlotMachineRerollCounter:: ; cd4f
; The remaining number of times wheel 3 will roll down a symbol until a match is
; found, when winning is enabled. It's initialized to 4 each bet.

wEmotionBubbleSpriteIndex:: ; cd4f
; the index of the sprite the emotion bubble is to be displayed above
	ds 1

wWhichEmotionBubble:: ; cd50

wSlotMachineBet:: ; cd50
; how many coins the player bet on the slot machine (1 to 3)

wSavedPlayerFacingDirection:: ; cd50

wWhichAnimationOffsets:: ; cd50
; Scratch shared with the original cut / legacy Strength animation.
	ds 1 ; CD50 remains available to emote / facing data.
; REF-369R: second overworld-only puff, CD51-CD54. Cut and old Kanto
; animations never overlap Johto Strength smoke; START/map entry clear it.
wJohtoGoldDustSlot2Y369R:: ; cd51
	ds 1
wJohtoGoldDustSlot2X369R:: ; cd52
	ds 1
wJohtoGoldDustSlot2Frames369R:: ; cd53
	ds 1
wJohtoGoldDustSlot2Source369R:: ; cd54
	ds 1
; REF-376D: Route41-only queued party slot, outside save data. This byte
; aliases the legacy trade OT scratch only during trade, not sea movement.
; ClearVariablesOnEnterMap already clears this entire scratch range.
wJohtoWhirlpoolPending:: ; cd55, selected party slot + 1
	ds 1
ASSERT wJohtoWhirlpoolPending == $cd55
; REF-369L: transient, not saved, cleared by ClearVariablesOnEnterMap.
; Gold temporary boulder dust uses its own lifetime and remains after a stone falls.
wJohtoGoldDustDirection:: ; cd56
	ds 1
wJohtoGoldDustSpriteIndex:: ; cd57
	ds 1
wJohtoGoldDustFrames:: ; cd58
	ds 1

; REF-369Q: map-only Strength dust source & direction (high nibble =
; 1-based boulder index, low 2 bits = push facing / 4). The original CD59
; trade buffer is used only inside an NPC/Link trade, which does not overlap
; an active overworld push; never store this transient alias in SRAM.
wJohtoGoldDustSourceAndFacing369Q:: ; cd59, transient alias
wTradedEnemyMonOTID:: ; cd59
	ds 2

wStandingOnWarpPadOrHole:: ; cd5b
; 0 = neither
; 1 = warp pad
; 2 = hole

wOAMBaseTile:: ; cd5b

; GYM-5.34.00: legacy trash-can scratch alias retained to preserve WRAM layout.
wGymTrashCanIndex:: ; cd5b
	ds 1

wSymmetricSpriteOAMAttributes:: ; cd5c
	ds 1

wMonPartySpriteSpecies:: ; cd5d
	ds 1

wLeftGBMonSpecies:: ; cd5e
; in the trade animation, the mon that leaves the left gameboy
	ds 1

wRightGBMonSpecies:: ; cd5f
; in the trade animation, the mon that leaves the right gameboy
	ds 1

wFlags_0xcd60:: ; cd60
; bit 0: is player engaged by trainer (to avoid being engaged by multiple trainers simultaneously)
; bit 1: boulder dust animation (from using Strength) pending
; bit 2: REF-355 temporary Mart Sell item-description gate (cleared on list return)
; bit 3: using generic PC
; bit 5: don't play sound when A or B is pressed in menu
; bit 6: tried pushing against boulder once (you need to push twice before it will move)
	ds 1

; Reserved runtime scratch space ($CD61-$CD69).
; Future temporary flags/state bytes should be allocated from this block first
; instead of adding new WRAM elsewhere. Replace part of this `ds 9` with named
; bytes (or packed flag bytes) and reduce the remaining `ds` by the same amount.
; Keep the total footprint exactly 9 bytes so wActionResultOrTookBattleTurn and
; every address after $CD69 stay unchanged. This area is not save data.
wHPBarDamageSpeed:: ; cd61, BATTLE-5.19.6; tiers revised BATTLE-5.19.7
; low bits: 0 = inactive/default; 1 = 25-<50%, 2 = 50-<75%, 3 = >=75% damage
; bit 7: FORM-5.62.20 transient explicit-form producer-valid flag. Producers
; clear it synchronously before returning, outside HP damage animation.
	ds 1
wHPBarDamagePhase:: ; cd62, BATTLE-5.19.6; policy revised BATTLE-5.19.7
wRegionalFormNewMonMarker:: ; FORM-5.62.20 synchronous producer scratch
; In battle this byte is the HP-animation phase counter. Explicit-form producers
; use it only while bit 7 above is set, then clear the staging before returning.
	ds 1
wPlayerLastSelectedMove:: ; cd63, MIRROR-5.19.19
; Last move the player reached the executable-move stage with. Persists across switches.
	ds 1
wEnemyLastSelectedMove:: ; cd64, MIRROR-5.19.19
; Last move the enemy reached the executable-move stage with. Persists across switches.
	ds 1
wMapNameSignLastMap:: ; cd65, MAPSIGN-5.19.36
; Last raw map ID observed by the map-name sign core.
	ds 1
wMapNameSignNamePtr:: ; cd66, MAPSIGN-5.19.36
; Current Town Map name pointer used as the logical landmark identity.
	ds 2
wMapNameSignTimer:: ; cd68, MAPSIGN-5.19.36
; Remaining display frames for the bottom Window map-name sign.
	ds 1
wMapNameSignFloor:: ; cd69, MAPFLOOR-5.19.42 / MAPFLOOR-5.19.46 / MAPFLOOR-5.19.50
; Optional map-sign variant identity. 0 = no suffix; normal values hold the floor
; number, bit 7 marks a basement floor (BnF), and bit 6 selects a private non-floor
; display identity such as Rocket Game Corner or a Safari Zone area.
	ds 1

wActionResultOrTookBattleTurn:: ; cd6a
; This has overlapping related uses.
; When the player tries to use an item or use certain field moves, 0 is stored
; when the attempt fails and 1 is stored when the attempt succeeds.
; In addition, some items store 2 for certain types of failures, but this
; cannot happen in battle.
; In battle, a non-zero value indicates the player has taken their turn using
; something other than a move (e.g. using an item or switching pokemon).
; So, when an item is successfully used in battle, this value becomes non-zero
; and the player is not allowed to make a move and the two uses are compatible.
	ds 1

wJoyIgnore:: ; cd6b
; Set buttons are ignored.
	ds 1

wDownscaledMonSize:: ; cd6c
; size of downscaled mon pic used in pokeball entering/exiting animation
; $00 = 5×5
; $01 = 3×3

wNumMovesMinusOne:: ; cd6c
; FormatMovesString stores the number of moves minus one here
	ds 1

wcd6d:: ds 4 ; buffer for various data

wStatusScreenCurrentPP:: ; cd71
; temp variable used to print a move's current PP on the status screen
	ds 1

	ds 6

wNormalMaxPPList:: ; cd78
; list of normal max PP (without PP up) values
	ds 9

wSerialOtherGameboyRandomNumberListBlock:: ; cd81
; buffer for transferring the random number list generated by the other gameboy

wTileMapBackup2:: ; cd81
; second buffer for temporarily saving and restoring current screen's tiles (e.g. if menus are drawn on top)
	ds 20 * 18

wNamingScreenNameLength:: ; cee9

wEvoOldSpecies:: ; cee9

wBuffer:: ; cee9
; Temporary storage area of 30 bytes.

wTownMapCoords:: ; cee9
; lower nybble is x, upper nybble is y

wLearningMovesFromDayCare:: ; cee9
; whether WriteMonMoves is being used to make a mon learn moves from day care
; non-zero if so

wChangeMonPicEnemyTurnSpecies:: ; cee9

wHPBarMaxHP:: ; cee9
	ds 1

wNamingScreenSubmitName:: ; ceea
; non-zero when the player has chosen to submit the name

wChangeMonPicPlayerTurnSpecies:: ; ceea

wEvoNewSpecies:: ; ceea
	ds 1

wAlphabetCase:: ; ceeb
; 0 = upper case
; 1 = lower case

wEvoMonTileOffset:: ; ceeb

wHPBarOldHP:: ; ceeb
	ds 1

wEvoCancelled:: ; ceec
	ds 1

wNamingScreenLetter:: ; ceed

wHPBarNewHP:: ; ceed
	ds 2
wHPBarDelta:: ; ceef
	ds 1

wHPBarTempHP:: ; cef0
	ds 2

	ds 11

wHPBarHPDifference:: ; cefd
	ds 1
	ds 7 ; legacy general-purpose wBuffer scratch, NOT persistent flags

wAIItem:: ; cf05
; the item that the AI used
	ds 1

wUsedItemOnWhichPokemon:: ; cf06
	ds 1

wAnimSoundID:: ; cf07
; sound ID during battle animations
	ds 1

wBankswitchHomeSavedROMBank:: ; cf08
; used as a storage value for the bank to return to after a BankswitchHome (bankswitch in homebank)
	ds 1

wBankswitchHomeTemp:: ; cf09
; used as a temp storage value for the bank to switch to
	ds 1

wBoughtOrSoldItemInMart:: ; cf0a
; 0 = nothing bought or sold in pokemart
; 1 = bought or sold something in pokemart
; this value is not used for anything
	ds 1

wBattleResult:: ; cf0b
; $00 - win
; $01 - lose
; $02 - draw
	ds 1

wAutoTextBoxDrawingControl:: ; cf0c
; bit 0: if set, DisplayTextID automatically draws a text box
	ds 1

wcf0d:: ds 1 ; used with some overworld scripts (not exactly sure what it's used for)

wTilePlayerStandingOn:: ; cf0e
; used in CheckForTilePairCollisions2 to store the tile the player is on
	ds 1

wNPCNumScriptedSteps:: ds 1 ; cf0f

wNPCMovementScriptFunctionNum:: ; cf10
; which script function within the pointer table indicated by
; wNPCMovementScriptPointerTableNum
	ds 1

wTextPredefFlag:: ; cf11
; bit 0: set when printing a text predef so that DisplayTextID doesn't switch
;        to the current map's bank
	ds 1

; WDP-5.49.00: no longer used by destination warps; keep this byte reserved so
; the existing WRAM layout and save/debug addresses do not move.
wPredefParentBank:: ; cf12
	ds 1

wSpriteIndex:: ds 1

wCurSpriteMovement2:: ; cf14
; movement byte 2 of current sprite
	ds 1

; Tower escort: reuse two reserved overworld bytes, not saved.
; High nibble: expected stage 1..4; low nibble: Crystal level group 0..4 (ascending).
wTowerGuideState:: ds 1
wTowerGuideStep:: ds 1 ; phase within the current map (0 = pending arrival/start)
ASSERT wTowerGuideState == $cf15

wNPCMovementScriptSpriteOffset:: ; cf17
; sprite offset of sprite being controlled by NPC movement script
	ds 1

wScriptedNPCWalkCounter:: ; cf18
	ds 1

; Reserved byte adjacent to NPC script state; watchdog, not saved.
wTowerGuideWait:: ds 1
ASSERT wTowerGuideWait == $cf19

wGBC:: ; cf1a
	ds 1

wOnSGB:: ; cf1b
; if running on SGB, it's 1, else it's 0
	ds 1

wDefaultPaletteCommand:: ; cf1c
	ds 1

wPlayerHPBarColor:: ; cf1d

wWholeScreenPaletteMonSpecies:: ; cf1d
; species of the mon whose palette is used for the whole screen
	ds 1

wEnemyHPBarColor:: ; cf1e
	ds 1

; 0: green
; 1: yellow
; 2: red
wPartyMenuHPBarColors:: ; cf1f
	ds 6

wStatusScreenHPBarColor:: ; cf25
	ds 1

	ds 7

wCopyingSGBTileData:: ; cf2d

wWhichPartyMenuHPBar:: ; cf2d

wPalPacket:: ; cf2d
	ds 1

wPartyMenuBlkPacket:: ; cf2e
; $30 bytes
	ds 29

wExpAmountGained:: ; cf4b
; 2-byte big-endian number
; the total amount of exp a mon gained

wcf4b:: ds 2 ; storage buffer for various strings

wGainBoostedExp:: ; cf4d
	ds 1

	ds 17

wGymCityName:: ; cf5f
	ds 17

wGymLeaderName:: ; cf70
	ds NAME_LENGTH

wItemList:: ; cf7b
	ds 1
; MOVE-5.62.171: the expanded NPC ordinal scratch now aliases a 32-byte
; MoveDex-only font buffer, rather than the eight-item temporary array here.
; Retain the old memory gap so wListPointer never shifts.
	ds 8
	ds 7 ; keep wListPointer at its original $CF8B address

wListPointer:: ; cf8b
	ds 2

wUnusedCF8D:: ; cf8d
; 2 bytes
; used to store pointers, but never read
	ds 2

wItemPrices:: ; cf8f
	ds 2

wcf91:: ds 1 ; used with a lot of things (too much to list here)

wWhichPokemon:: ; cf92
; which pokemon you selected
	ds 1

wPrintItemPrices:: ; cf93
; if non-zero, then print item prices when displaying lists
	ds 1

wHPBarType:: ; cf94
; type of HP bar
; $00 = enemy HUD in battle
; $01 = player HUD in battle / status screen
; $02 = party menu

wListMenuID:: ; cf94
; ID used by DisplayListMenuID
	ds 1

wRemoveMonFromBox:: ; cf95
; if non-zero, RemovePokemon will remove the mon from the current box,
; else it will remove the mon from the party

wMoveMonType:: ; cf95
; 0 = move from box to party
; 1 = move from party to box
; 2 = move from daycare to party
; 3 = move from party to daycare
	ds 1

wItemQuantity:: ; cf96
	ds 1

wMaxItemQuantity:: ; cf97
	ds 1

; LoadMonData copies mon data here
wLoadedMon:: party_struct wLoadedMon ; cf98

wFontLoaded:: ; cfc4
; bit 0: The space in VRAM that is used to store walk animation tile patterns
;        for the player and NPCs is in use for font tile patterns.
;        This means that NPC movement must be disabled.
; The other bits are unused.
	ds 1

wWalkCounter:: ; cfc5
; walk animation counter
	ds 1

wTileInFrontOfPlayer:: ; cfc6
; background tile number in front of the player (either 1 or 2 steps ahead)
	ds 1

wAudioFadeOutControl:: ; cfc7
; The desired fade counter reload value is stored here prior to calling
; PlaySound in order to cause the current music to fade out before the new
; music begins playing. Storing 0 causes no fade out to occur and the new music
; to begin immediately.
; This variable has another use related to fade-out, as well. PlaySound stores
; the sound ID of the music that should be played after the fade-out is finished
; in this variable. FadeOutAudio checks if it's non-zero every V-Blank and
; fades out the current audio if it is. Once it has finished fading out the
; audio, it zeroes this variable and starts playing the sound ID stored in it.
	ds 1

wAudioFadeOutCounterReloadValue:: ; cfc8
	ds 1

wAudioFadeOutCounter:: ; cfc9
	ds 1

wLastMusicSoundID:: ; cfca
; This is used to determine whether the default music is already playing when
; attempting to play the default music (in order to avoid restarting the same
; music) and whether the music has already been stopped when attempting to
; fade out the current music (so that the new music can be begin immediately
; instead of waiting).
; It sometimes contains the sound ID of the last music played, but it may also
; contain $ff (if the music has been stopped) or 0 (because some routines zero
; it in order to prevent assumptions from being made about the current state of
; the music).
	ds 1

wUpdateSpritesEnabled:: ; cfcb
; $00 = causes sprites to be hidden and the value to change to $ff
; $01 = enabled
; $ff = disabled
; other values aren't used
	ds 1

wEnemyMoveNum:: ; cfcc
	ds 1
wEnemyMoveEffect:: ; cfcd
	ds 1
wEnemyMovePower:: ; cfce
	ds 1
wEnemyMoveType:: ; cfcf
	ds 1
wEnemyMoveAccuracy:: ; cfd0
	ds 1
wEnemyMoveMaxPP:: ; cfd1
	ds 1
wPlayerMoveNum:: ; cfd2
	ds 1
wPlayerMoveEffect:: ; cfd3
	ds 1
wPlayerMovePower:: ; cfd4
	ds 1
wPlayerMoveType:: ; cfd5
	ds 1
wPlayerMoveAccuracy:: ; cfd6
	ds 1
wPlayerMoveMaxPP:: ; cfd7
	ds 1


wEnemyMonSpecies2:: ; cfd8
	ds 1
wBattleMonSpecies2:: ; cfd9
	ds 1

wEnemyMonNick:: ds NAME_LENGTH ; cfda

wEnemyMon:: ; cfe5
; The wEnemyMon struct reaches past 0xcfff,
; the end of wram bank 0 on cgb.
; This has no significance on dmg, where wram
; isn't banked (c000-dfff is contiguous).
; However, recent versions of rgbds have replaced
; dmg-style wram with cgb wram banks.

; Until this is fixed, this struct will have
; to be declared manually.

wEnemyMonSpecies::   db
wEnemyMonHP::        dw
wEnemyMonPartyPos::
wEnemyMonBoxLevel::  db
wEnemyMonStatus::    db
wEnemyMonType::
wEnemyMonType1::     db
wEnemyMonType2::     db
wEnemyMonCatchRate_NotReferenced:: db
wEnemyMonMoves::     ds NUM_MOVES
wEnemyMonDVs::       ds 2
wEnemyMonLevel::     db
wEnemyMonMaxHP::     dw
wEnemyMonAttack::    dw
wEnemyMonDefense::   dw
wEnemyMonSpeed::     dw
wEnemyMonSpecial::   dw
wEnemyMonPP::        ds 2 ; NUM_MOVES - 2
SECTION "WRAM Bank 1", WRAMX, BANK[1]
                     ds 2 ; NUM_MOVES - 2

wEnemyMonBaseStats:: ds 5
wEnemyMonCatchRate:: ds 1
wEnemyMonBaseExp:: ds 1

wBattleMonNick:: ds NAME_LENGTH ; d009
wBattleMon:: battle_struct wBattleMon ; d014


wTrainerClass:: ; d031
	ds 1

wSelectedMachineIndex::
; OPT-5.28.00: this names the existing anonymous byte after wTrainerClass.
; 1..55 = TM01..TM50/HM01..HM05 while ItemUseTMHM is active.
; No following WRAM symbol moves and no WRAM is added.
	ds 1
	
wTrainerPicID::
; Defaults to trainer class, can be changed with trainer type $FE
	ds 1
	
wTrainerAINumber::
; Defaults to trainer class, can be changed with trainer type $FE
	ds 1
	
wTrainerPicBank:: ds 1

wTrainerPicPointer:: ; d036
	ds 2
	ds 1

wTempMoveNameBuffer:: ; d039

wLearnMoveMonName:: ; d039
; The name of the mon that is learning a move.
	ds 16

wTrainerBaseMoney:: ; d049
; 2-byte BCD number
; money received after battle = base money × level of highest-level enemy mon
	ds 2

wMissableObjectCounter:: ; d04b
	ds 1

	ds 1

wTrainerName:: ; d04d
; 13 bytes for the letters of the opposing trainer
; the name is terminated with $50 with possible
; unused trailing letters
	ds 13

wIsInBattle:: ; d05a
; lost battle, this is -1
; no battle, this is 0
; wild battle, this is 1
; trainer battle, this is 2
	ds 1

wPartyGainExpFlags:: ; d05b
; flags that indicate which party members should be be given exp when GainExperience is called
	flag_array 6

wCurOpponent:: ; d05c
; in a wild battle, this is the species of pokemon
; in a trainer battle, this is the trainer class + 200
	ds 1

wBattleType:: ; d05d
; in normal battle, this is 0
; value 1 is legacy/reserved (former Old Man tutorial)
; in safari battle, this is 2
	ds 1

wDamageMultipliers:: ; d05e
; bits 0-6: Effectiveness
   ;  $0 = immune
   ;  $5 = not very effective
   ;  $a = neutral
   ; $14 = super-effective
; bit 7: STAB
	ds 1

; probably removable with the new trainer move system, double check
wLoneAttackNo:: ; d05f
; which entry in LoneAttacks to use
wGymLeaderNo:: ; d05f
; it's actually the same thing as ^
	ds 1
wTrainerNo:: ; d060
; which instance of [youngster, lass, etc] is this?
	ds 1

wCriticalHitOrOHKO:: ; d061
; $00 = normal attack
; $01 = critical hit
; $02 = successful OHKO
; $ff = failed OHKO
	ds 1

wMoveMissed:: ; d062
	ds 1

wPlayerStatsToDouble:: ; removable?
; always 0
	ds 1

wPlayerStatsToHalve:: ; removable?
; always 0
	ds 1

wPlayerBattleStatus1:: ; d065
; bit 0 - bide
; bit 1 - thrash / petal dance
; bit 2 - attacking multiple times (e.g. double kick)
; bit 3 - flinch
; bit 4 - charging up for attack
; bit 5 - using multi-turn move (e.g. wrap)
; bit 6 - invulnerable to normal attack (using fly/dig)
; bit 7 - confusion
	ds 1

wPlayerBattleStatus2:: ; d066
; bit 0 - X Accuracy effect
; bit 1 - protected by "mist"
; bit 2 - focus energy effect
; bit 4 - has a substitute
; bit 5 - need to recharge
; bit 6 - rage
; bit 7 - leech seeded
	ds 1

wPlayerBattleStatus3:: ; d067
; bit 0 - toxic
; bit 1 - light screen
; bit 2 - reflect
; bit 3 - transformed
	ds 1

wEnemyStatsToDouble:: ; removable?
; always 0
	ds 1

wEnemyStatsToHalve:: ; removable?
; always 0
	ds 1

wEnemyBattleStatus1:: ; d06a
	ds 1
wEnemyBattleStatus2:: ; d06b
	ds 1
wEnemyBattleStatus3:: ; d06c
	ds 1

wPlayerNumAttacksLeft::
; when the player is attacking multiple times, the number of attacks left
	ds 1

wPlayerConfusedCounter:: ; d06e
	ds 1

wPlayerToxicCounter:: ; d06f
	ds 1

wPlayerDisabledMove:: ; d070
; high nibble: which move is disabled (1-4)
; low nibble: disable turns left
	ds 1
; unused?
	ds 1

wEnemyNumAttacksLeft:: ; d072
; when the enemy is attacking multiple times, the number of attacks left
	ds 1

wEnemyConfusedCounter:: ; d073
	ds 1

wEnemyToxicCounter:: ; d074
	ds 1

wEnemyDisabledMove:: ; d075
; high nibble: which move is disabled (1-4)
; low nibble: disable turns left
	ds 1
; unused?
	ds 1

wPlayerNumHits:: ; d077
; number of hits by player in attacks like Double Slap, etc.

wPlayerBideAccumulatedDamage:: ; d077
; the amount of damage accumulated by the player while biding (2 bytes)

wUnknownSerialCounter2:: ; d077
; 2 bytes

	ds 4

wEscapedFromBattle::
; non-zero when an item or move that allows escape from battle was used
	ds 1

wAmountMoneyWon:: ; d07c
; 3-byte BCD number

wObjectToHide:: ; d07c
	ds 1

wObjectToShow:: ; d07d
	ds 1

	ds 1

wDefaultMap:: ; d07f
; the map you will start at when the debug bit is set

wMenuItemOffset:: ; d07f

wAnimationID:: ; d07f
; ID number of the current battle animation
	ds 1

wNamingScreenType:: ; d080

wPartyMenuTypeOrMessageID:: ; d080

wTempTilesetNumTiles:: ; d080
; temporary storage for the number of tiles in a tileset
	ds 1

wSavedListScrollOffset:: ; d081
; used by the pokemart code to save the existing value of wListScrollOffset
; so that it can be restored when the player is done with the pokemart NPC
	ds 1

; ANM-5.61.13: battle-only state for verified seamless/overlap stage bridges.
; These labels reuse the two existing anonymous bytes, so WRAM layout is unchanged.
wBattleAnimSeamlessStage::
	ds 1
wBattleAnimStageCarryTimer::
	ds 1

; base coordinates of frame block
wBaseCoordX:: ; d084
	ds 1
wBaseCoordY:: ; d085
	ds 1

; low health alarm counter/enable
; high bit = enable, others = timer to cycle frequencies
wLowHealthAlarm:: ds 1 ; d086

wFBTileCounter:: ; d087
; counts how many tiles of the current frame block have been drawn
	ds 1

wMovingBGTilesCounter2:: ; d088
	ds 1

wSubAnimFrameDelay:: ; d089
; duration of each frame of the current subanimation in terms of screen refreshes
	ds 1
wSubAnimCounter:: ; d08a
; counts the number of subentries left in the current subanimation
	ds 1

wSaveFileStatus:: ; d08b
; 1 = no save file or save file is corrupted
; 2 = save file exists and no corruption has been detected
	ds 1

wNumFBTiles:: ; d08c
; number of tiles in current battle animation frame block
	ds 1

wFlashScreenLongCounter:: ; d08d

wSpiralBallsBaseY:: ; d08d

wFallingObjectMovementByte:: ; d08d
; bits 0-6: index into FallingObjects_DeltaXs array (0 - 8)
; bit 7: direction; 0 = right, 1 = left

wNumShootingBalls:: ; d08d

wTradedMonMovingRight:: ; d08d
; $01 if mon is moving from left gameboy to right gameboy; $00 if vice versa

wOptionsInitialized:: ; d08d

wNewSlotMachineBallTile:: ; d08d

wCoordAdjustmentAmount:: ; d08d
; how much to add to the X/Y coord

wUnusedD08A:: ; d08d
	ds 1

wSpiralBallsBaseX:: ; d08e

wNumFallingObjects:: ; d08e

wSlideMonDelay:: ; d08e

wAnimCounter:: ; d08e
; generic counter variable for various animations

wSubAnimTransform:: ; d08e
; controls what transformations are applied to the subanimation
; 01: flip horizontally and vertically
; 02: flip horizontally and translate downwards 40 pixels
; 03: translate base coordinates of frame blocks, but don't change their internal coordinates or flip their tiles
; 04: reverse the subanimation
	ds 1

wEndBattleWinTextPointer:: ; d08f
	ds 2

wEndBattleLoseTextPointer:: ; d091
	ds 2

	ds 2

wEndBattleTextRomBank:: ; d095
	ds 1

	ds 1

wSubAnimAddrPtr:: ; d097
; the address _of the address_ of the current subanimation entry
	ds 2

wSlotMachineAllowMatchesCounter:: ; d099
; If non-zero, the allow matches flag is always set.
; There is a 1/256 (~0.4%) chance that this value will be set to 60, which is
; the only way it can increase. Winning certain payout amounts will decrement it
; or zero it.

wSubAnimSubEntryAddr:: ; d099
; the address of the current subentry of the current subanimation
	ds 2

; Dedicated recipes can explicitly request one of the old per-frame visual
; effects without pretending to be the legacy move that originally owned it.
wExtendedAnimFrameEffect:: ; d09b
	ds 1

; Dedicated expanded-animation palette policy. Zero preserves the legacy
; per-tile palette map; the EXT_PALETTE_MODE_MOVE_TYPE variants make the next
; loaded subanimation use the dedicated dynamic palette for the current move type.
wExtendedAnimPaletteMode:: ; d09c
	ds 1

wOutwardSpiralTileMapPointer:: ; d09d
	ds 1

wPartyMenuAnimMonEnabled:: ; d09e

wTownMapSpriteBlinkingEnabled:: ; d09e
; non-zero when enabled. causes nest locations to blink on and off.
; the town selection cursor will blink regardless of what this value is

; Battle-only animation script mode. MoveAnimation clears the same byte on exit.
; 0 = normal legacy pointer table, 1 = recipe staged in wBuffer,
; 2 = direct bank-$1E ROM pointer stored in wBuffer[0:2] (ANM-5.61.33).
wMoveAnimScriptLoaded:: ; d09e
wUnusedD09B:: ; d09e
	ds 1

wFBDestAddr:: ; d09f
; current destination address in OAM for frame blocks (big endian)
	ds 2

wFBMode:: ; d0a1
; controls how the frame blocks are put together to form frames
; specifically, after finishing drawing the frame block, the frame block's mode determines what happens
; 00: clean OAM buffer and delay
; 02: move onto the next frame block with no delay and no cleaning OAM buffer
; 03: delay, but don't clean OAM buffer
; 04: delay, without cleaning OAM buffer, and do not advance [wFBDestAddr], so that the next frame block will overwrite this one
	ds 1

wLinkCableAnimBulgeToggle:: ; d0a2
; 0 = small
; 1 = big

wIntroNidorinoBaseTile:: ; d0a2

wOutwardSpiralCurrentDirection:: ; d0a2

wDropletTile:: ; d0a2

wNewTileBlockID:: ; d0a2

wWhichBattleAnimTileset:: ; d0a2

wSquishMonCurrentDirection:: ; d0a2
; 0 = left
; 1 = right

wSlideMonUpBottomRowLeftTile:: ; d0a2
; the tile ID of the leftmost tile in the bottom row in AnimationSlideMonUp_
	ds 1

wDisableVBlankWYUpdate:: ds 1 ; if non-zero, don't update WY during V-blank

wSpriteCurPosX:: ; d0a4
	ds 1
wSpriteCurPosY:: ; d0a5
	ds 1
wSpriteWidth:: ; d0a6
	ds 1
wSpriteHeight:: ; d0a7
	ds 1
wSpriteInputCurByte:: ; d0a8
; current input byte
	ds 1
wSpriteInputBitCounter:: ; d0a9
; bit offset of last read input bit
	ds 1

wSpriteOutputBitOffset:: ; d0aa; determines where in the output byte the two bits are placed. Each byte contains four columns (2bpp data)
; 3 -> XX000000   1st column
; 2 -> 00XX0000   2nd column
; 1 -> 0000XX00   3rd column
; 0 -> 000000XX   4th column
	ds 1

wSpriteLoadFlags:: ; d0ab
; bit 0 determines used buffer (0 -> $a188, 1 -> $a310)
; bit 1 loading last sprite chunk? (there are at most 2 chunks per load operation)
	ds 1
wSpriteUnpackMode:: ; d0ac
	ds 1
wSpriteFlipped:: ; d0ad
	ds 1

wSpriteInputPtr:: ; d0ae
; pointer to next input byte
	ds 2
wSpriteOutputPtr:: ; d0b0
; pointer to current output byte
	ds 2
wSpriteOutputPtrCached:: ; d0b2
; used to revert pointer for different bit offsets
	ds 2
wSpriteDecodeTable0Ptr:: ; d0b4
; pointer to differential decoding table (assuming initial value 0)
	ds 2
wSpriteDecodeTable1Ptr:: ; d0b6
; pointer to differential decoding table (assuming initial value 1)
	ds 2

wd0b5:: ds 1 ; used as a temp storage area for Pokemon Species, and other Pokemon/Battle related things

wNameListType:: ; d0b9
	ds 1

wPredefBank:: ; d0ba
	ds 1

wMonHeader:: ; d0bb

wMonHIndex:: ; d0bb
; FORM-5.27.00: compact stock ROM BaseStats omit the redundant Pokédex id.
; GetMonHeader still materializes the internal species id here, preserving the
; historical 28-byte wMonHeader runtime layout.
	ds 1

wMonHBaseStats:: ; d0bc
wMonHBaseHP:: ; d0bc
	ds 1
wMonHBaseAttack:: ; d0bd
	ds 1
wMonHBaseDefense:: ; d0be
	ds 1
wMonHBaseSpeed:: ; d0bf
	ds 1
wMonHBaseSpecial:: ; d0c0
	ds 1

wMonHTypes:: ; d0c1
wMonHType1:: ; d0c1
	ds 1
wMonHType2:: ; d0c2
	ds 1

wMonHCatchRate:: ; d0c3
	ds 1
wMonHBaseEXP:: ; d0c4
	ds 1
wMonHSpriteDim:: ; d0c5
	ds 1
wMonHFrontSprite:: ; d0c6
	ds 2
wMonHBackSprite:: ; d0c8
	ds 2

wMonHMoves:: ; d0ca
	ds NUM_MOVES

wMonHGrowthRate:: ; d0ce
	ds 1

wMonHLearnset:: ; d0cf
; bit field
	flag_array 50 + 5

wMonHPicBank:: ; d0d6
	ds 1

wSavedTilesetType:: ; d0d7
; saved at the start of a battle and then written back at the end of the battle
	ds 1

; REF-414O: use one existing padding byte. Not saved; reset at battle init.
; bits 0/1: active player/enemy page; 2/3: original pages; 4/5: invalid context.
; bit 6: one-shot pending random-wild high page, consumed before enemy stats.
wBattleSpeciesPages414O:: ds 1
	ds 1


wDamage:: ; d0da
	ds 2

; unused?
	ds 2

wRepelRemainingSteps:: ; d0de
	ds 1

wMoves:: ; d0df
; list of moves for FormatMovesString
	ds 4

wMoveNum:: ; d0e3
	ds 1

wMovesString:: ; d0e4
	ds 56

wUnusedD119:: ; d11c
wEnemyMonForm::
; FORM-5.21.00: transient descriptor form ID of the current enemy Pokémon. Persistent party/box
; form data lives in the legacy CatchRate byte, so this does not expand WRAM.
	ds 1

wWalkBikeSurfStateCopy:: ; d11d
; wWalkBikeSurfState is sometimes copied here, but it doesn't seem to be used for anything
	ds 1

wInitListType:: ; d11e
; the type of list for InitList to init
	ds 1

wCapturedMonSpecies:: ; d11f
; 0 if no mon was captured
	ds 1

wFirstMonsNotOutYet:: ; d120
; Non-zero when the first player mon and enemy mon haven't been sent out yet.
; It prevents the game from asking if the player wants to choose another mon
; when the enemy sends out their first mon and suppresses the "no will to fight"
; message when the game searches for the first non-fainted mon in the party,
; which will be the first mon sent out.
	ds 1

wPokeBallCaptureCalcTemp:: ; d121

; lower nybble: number of shakes
; upper nybble: number of animations to play
wPokeBallAnimData:: ; d121

wUsingPPUp:: ; d121

wMaxPP:: ; d121

; 0 for player, non-zero for enemy
wCalculateWhoseStats:: ; d121

wTypeEffectiveness:: ; d121

wMoveType:: ; d121

wNumSetBits:: ; d121

wd11e:: ds 1 ; used as a Pokemon and Item storage value. Also used as an output value for CountSetBits

wForcePlayerToChooseMon:: ; d122
; When this value is non-zero, the player isn't allowed to exit the party menu
; by pressing B and not choosing a mon.
	ds 1

wNumRunAttempts::
; number of times the player has tried to run from battle
	ds 1

wEvolutionOccurred:: ; d124
	ds 1

wVBlankSavedROMBank:: ; d125
	ds 1

	ds 1

wIsKeyItem:: ; d127
	ds 1

wTextBoxID:: ; d128
	ds 1

wCurrentMapScriptFlags:: ds 1 ; not exactly sure what this is used for, but it seems to be used as a multipurpose temp flag value

wCurEnemyLVL:: ; d12a
	ds 1

wItemListPointer:: ; d12b
; pointer to list of items terminated by $FF
	ds 2

wListCount::
; number of entries in a list
	ds 1

wLinkState:: ; d12e
	ds 1

wTwoOptionMenuID:: ; d12f
	ds 1

wChosenMenuItem:: ; d130
; the id of the menu item the player ultimately chose

wOutOfBattleBlackout:: ; d130
; non-zero when the whole party has fainted due to out-of-battle poison damage
	ds 1

wMenuExitMethod:: ; d131
; the way the user exited a menu
; for list menus and the buy/sell/quit menu:
; $01 = the user pressed A to choose a menu item
; $02 = the user pressed B to cancel
; for two-option menus:
; $01 = the user pressed A with the first menu item selected
; $02 = the user pressed B or pressed A with the second menu item selected
	ds 1

wDungeonWarpDataEntrySize:: ; d132
; the size is always 6, so they didn't need a variable in RAM for this

wWhichPewterGuy:: ; d132
; PWT-5.40.03: legacy/reserved Pewter guide scratch alias; keep WRAM layout stable.

wWhichPrizeWindow:: ; d132
; there are 3 windows, from 0 to 2

wGymGateTileBlock:: ; d132
; a horizontal or vertical gate block
	ds 1

wSavedSpriteScreenY:: ; d133
	ds 1

wSavedSpriteScreenX:: ; d134
	ds 1

wSavedSpriteMapY:: ; d135
	ds 1

wSavedSpriteMapX:: ; d136
	ds 1

	ds 5

wWhichPrize:: ; d13c
	ds 1

wIgnoreInputCounter:: ; d13d
; counts downward each frame
; when it hits 0, bit 5 (ignore input bit) of wd730 is reset
	ds 1

wStepCounter:: ; d13e
; counts down once every step
	ds 1

wNumberOfNoRandomBattleStepsLeft:: ; d13f
; after a battle, you have at least 3 steps before a random battle can occur
	ds 1

wPrize1:: ; d140
	ds 1
wPrize2:: ; d141
	ds 1
wPrize3:: ; d142
	ds 1

; unused?
	ds 1

wSerialRandomNumberListBlock:: ; d144
; the first 7 bytes are the preamble

wPrize1Price:: ; d144
	ds 2

wPrize2Price:: ; d146
	ds 2

wPrize3Price:: ; d148
	ds 2

	ds 1

wLinkBattleRandomNumberList:: ; d14b
; shared list of 9 random numbers, indexed by wLinkBattleRandomNumberListIndex
	ds 10

wSerialPlayerDataBlock:: ; d155
; the first 6 bytes are the preamble

wPseudoItemID:: ; d155
; When a real item is being used, this is 0.
; When a move is acting as an item, this is the ID of the item it's acting as.
; For example, out-of-battle Dig is executed using a fake Escape Rope item. In
; that case, this would be ESCAPE_ROPE.
	ds 1

wUnusedD153:: ; d156
wRegionalFormPrintTypeArgument::
wRegionalFormEvolutionTargetForm::
; FORM-5.21.03: shared scratch; no WRAM/save-layout growth.
	ds 1

; FORM-5.21.05: two bytes were already reserved here. Regional evolution uses
; them as a bank-$34 ROM stream pointer instead of copying an arbitrarily long
; evolution table into wEnemyMon. EVO-5.62.27 also reuses the same non-overlapping
; scratch for stock evolution-stone table streaming. High byte 0 means inactive.
wEvolutionStoneReadPointer::
wRegionalFormEvolutionReadPointer::
	ds 2

wPartyConsumableItemID::
wEvoStoneItemID:: ; d159
	; ITEM-5.62.28: non-overlapping Party-item flows share this one-byte item ID.
	ds 1

wSavedNPCMovementDirections2Index:: ; d15a
	ds 1

; Keep wPlayerName exactly six bytes after wSerialPlayerDataBlock.
; The Gen I link protocol treats those six bytes as its preamble.
wPlayerName:: ; d15b
	ds NAME_LENGTH


wPartyDataStart::

wPartyCount::   ds 1 ; d166
wPartySpecies:: ds PARTY_LENGTH ; d167
wPartyEnd::     ds 1 ; d16d

wPartyMons::
wPartyMon1:: party_struct wPartyMon1 ; d16e
wPartyMon2:: party_struct wPartyMon2 ; d19a
wPartyMon3:: party_struct wPartyMon3 ; d1c6
wPartyMon4:: party_struct wPartyMon4 ; d1f2
wPartyMon5:: party_struct wPartyMon5 ; d21e
wPartyMon6:: party_struct wPartyMon6 ; d24a

wPartyMonOT::    ds NAME_LENGTH * PARTY_LENGTH ; d276
wPartyMonNicks:: ds NAME_LENGTH * PARTY_LENGTH ; d2b8

wPartyDataEnd::

wMainDataStart::

wPokedexOwned:: ; d2fa
	flag_array NUM_POKEMON
wPokedexOwnedEnd::

wPokedexSeen:: ; d314
	flag_array NUM_POKEMON
wPokedexSeenEnd::


wNumBagItems:: ; d32e
	ds 1
wBagItems:: ; d32f
; item, quantity
	ds BAG_ITEM_CAPACITY * 2
	ds 1 ; end

wPlayerMoney:: ; d3f8
	ds 3 ; BCD

wRivalName:: ; d3fb
	ds NAME_LENGTH

wOptions:: ; d406
; bit 7 = battle animation
; 0: On
; 1: Off
; bit 6 = battle style
; 0: Shift
; 1: Set
; bit 5 = background music
; 0: On
; 1: Off
; bit 4 = world appearance
; 0: Normal
; 1: Snowy
; bits 0-3 = text speed (number of frames to delay after printing a letter)
; 1: Fast
; 3: Medium
; 5: Slow
	ds 1

wObtainedKantoBadges:: ; d407
	flag_array 8

wObtainedJohtoBadges::
	ds 1

wLetterPrintingDelayFlags:: ; d409
; bit 0: If 0, limit the delay to 1 frame. Note that this has no effect if
;        the delay has been disabled entirely through bit 1 of this variable
;        or bit 6 of wd730.
; bit 1: If 0, no delay.
	ds 1

wPlayerID:: ; d40a
	ds 2

wMapMusicSoundID:: ; d40c
	ds 1

wMapMusicROMBank:: ; d40d
	ds 1

wMapPalOffset:: ; d40e
; offset subtracted from FadePal4 to get the background and object palettes for the current map
; normally, it is 0. it is 6 when Flash is needed, causing FadePal2 to be used instead of FadePal4
	ds 1

wCurMap:: ; d40f
	ds 1

wCurrentTileBlockMapViewPointer:: ; d410
; pointer to the upper left corner of the current view in the tile block map
	ds 2

wYCoord:: ; d412
; player’s position on the current map
	ds 1

wXCoord:: ; d413
	ds 1

wYBlockCoord:: ; d414
; player's y position (by block)
	ds 1

wXBlockCoord:: ; d415
	ds 1

wLastMap:: ; d416
	ds 1

wBGMVolume:: ; d417
; Saved BGM volume. $a0-$aa encode UI levels 0-10.
; Any other value is treated as level 10 for old-save compatibility.
	ds 1

wCurMapTileset:: ; d418
	ds 1

wCurMapHeight:: ; d419
; blocks
	ds 1

wCurMapWidth:: ; d41a
; blocks
	ds 1

wMapDataPtr:: ; d41b
	ds 2

wMapTextPtr:: ; d41d
	ds 2

wMapScriptPtr:: ; d41f
	ds 2

wMapConnections:: ; d421
; connection byte
	ds 1

wMapConn1Ptr:: ; d422
	ds 1

wNorthConnectionStripSrc:: ; d423
	ds 2

wNorthConnectionStripDest:: ; d425
	ds 2

wNorthConnectionStripWidth:: ; d427
	ds 1

wNorthConnectedMapWidth:: ; d428
	ds 1

wNorthConnectedMapYAlignment:: ; d429
	ds 1

wNorthConnectedMapXAlignment:: ; d42a
	ds 1

wNorthConnectedMapViewPointer:: ; d42b
	ds 2

wMapConn2Ptr:: ; d42d
	ds 1

wSouthConnectionStripSrc:: ; d42e
	ds 2

wSouthConnectionStripDest:: ; d430:
	ds 2

wSouthConnectionStripWidth:: ; d432
	ds 1

wSouthConnectedMapWidth:: ; d433
	ds 1

wSouthConnectedMapYAlignment:: ; d434
	ds 1

wSouthConnectedMapXAlignment:: ; d435
	ds 1

wSouthConnectedMapViewPointer:: ; d436
	ds 2

wMapConn3Ptr:: ; d438
	ds 1

wWestConnectionStripSrc:: ; d439
	ds 2

wWestConnectionStripDest:: ; d43b
	ds 2

wWestConnectionStripHeight:: ; d43d
	ds 1

wWestConnectedMapWidth:: ; d43e
	ds 1

wWestConnectedMapYAlignment:: ; d43f
	ds 1

wWestConnectedMapXAlignment:: ; d440
	ds 1

wWestConnectedMapViewPointer:: ; d441
	ds 2

wMapConn4Ptr:: ; d443
	ds 1

wEastConnectionStripSrc:: ; d444
	ds 2

wEastConnectionStripDest:: ; d446
	ds 2

wEastConnectionStripHeight:: ; d448
	ds 1

wEastConnectedMapWidth:: ; d449
	ds 1

wEastConnectedMapYAlignment:: ; d44a
	ds 1

wEastConnectedMapXAlignment:: ; d44b
	ds 1

wEastConnectedMapViewPointer:: ; d44c
	ds 2

wSpriteSet:: ; d44e
; sprite set for the current map (11 sprite picture ID's)
	ds 11

wSpriteSetID:: ; d459
; sprite set ID for the current map
	ds 1

wObjectDataPointerTemp:: ; d45a
	ds 2

	ds 2

wMapBackgroundTile:: ; d45e
; the tile shown outside the boundaries of the map
	ds 1

wNumberOfWarps:: ; d45f
; number of warps in current map
	ds 1

wWarpEntries:: ; d460
; current map warp entries
	ds 128

wDestinationWarpID:: ; d4e0
; if $ff, the player's coordinates are not updated when entering the map
	ds 1

; 这 128 bytes 原本明确标为 unused，并且位于 wMainData 内，会随主存档一起保存/校验。
; MoveDex Seen/Use 使用前 68 bytes；随后 32 bytes 作为详情页临时小字合成缓冲。
; 总长度仍严格保持 128 bytes，不改变后续任何 WRAM/SRAM 地址。
wMoveDexStateMagic0:: ds 1
wMoveDexStateMagic1:: ds 1
wMoveDexStateMagic2:: ds 1
wMoveDexStateVersion:: ds 1
wMoveDexSeen::
	flag_array NUM_ATTACKS - 1
wMoveDexSeenEnd::
wMoveDexUsed::
	flag_array NUM_ATTACKS - 1
wMoveDexUsedEnd::
wMoveDexStateEnd::
; MoveDex 详情页小字标签的 32-byte 临时 1bpp 合成缓冲。
; 复用原 128-byte saved-unused 区剩余空间，不改变后续 WRAM/SRAM 地址。
wMoveDexLearnSourceBuffer::
; MOVE-5.62.171: the 32-byte MoveDex font scratch is never live during a
; Move Relearner / Deleter NPC list; reuse it for per-row extended ordinals.
wExtendedNPCListMoveOrdinals::
	ds 32
ASSERT MOVE_RELEARNER_MAX_MOVES <= 32
wMoveDexSmallFontShift:: ds 1
wMoveDexSmallFontLeftShift:: ds 1
; 玩家当前行动是否已经进入 Metronome 随机派生链。
; 这是战斗瞬时标志；ExecutePlayerMove 每次入口都会清零。
wMoveDexPlayerMetronomeDerived:: ds 1
wBagPocketTitleVRAMSet:: ds 1 ; START title ping-pong: 0=$C0-$CF, 1=$D0-$DE + $E9
wBagPocketTitleSpanLeft:: ds 1 ; left tile column inside the centered 64px canvas
wBagPocketTitleSpanWidth:: ds 1 ; packed tile columns per title row
wBagPocketTitleRowBytes:: ds 1 ; SpanWidth * 8 bytes
; MUS-5.60.00: three saved bytes from the still-unused tail of this legacy
; 128-byte block. wMusicStyle packs base family + independent RBY/GSC Custom
; preferences; the two-byte signature version-gates this format for old saves.
; bit 4: Bike Song off (bit clear = original On); bit 0-3: RBY/GSC/RND and custom.
wMusicStyle:: ds 1
wMusicStyleMagic0:: ds 1
wMusicStyleMagic1:: ds 1
; DEX-5.62.115: 128-slot storage capacity, 80 IDs currently populated.
; Keep the first 18 saved bytes at their original positions and bit offsets.
; Seen: 10 bytes here + 6 at $D7A4. Owned: 8 here + 6 at $D787
; + 2 at $D7AA. All save addresses following these fields are unchanged.
wRegionalDexSeen:: ds 10   ; identity IDs 0..79
wRegionalDexOwned:: ds 8   ; identity IDs 0..63

wNumSigns:: ; d561
; number of signs in the current map (up to 16)
	ds 1

wSignCoords:: ; d562
; 2 bytes each
; Y, X
	ds 32

wSignTextIDs:: ; d582
	ds 16

wNumSprites:: ; d592
; number of sprites on the current map
	ds 1

; these two variables track the X and Y offset in blocks from the last special warp used
; they don't seem to be used for anything
wYOffsetSinceLastSpecialWarp:: ; d593
	ds 1
wXOffsetSinceLastSpecialWarp:: ; d594
	ds 1

wMapSpriteData:: ; d595
; two bytes per sprite (movement byte 2, text ID)
	ds 32

wMapSpriteExtraData:: ; d5b5
; two bytes per sprite (trainer class/item ID, trainer set ID)
	ds 32

;wMapSpriteHideShowFlags::
; two bytes per sprite (event flag, hidden if set)
;	ds 32

wCurrentMapHeight2:: ; d5d5
; map height in 2x2 meta-tiles
	ds 1

wCurrentMapWidth2:: ; d5d6
; map width in 2x2 meta-tiles
	ds 1

wMapViewVRAMPointer:: ; d5d7
; the address of the upper left corner of the visible portion of the BG tile map in VRAM
	ds 2

; In the comments for the player direction variables below, "moving" refers to
; both walking and changing facing direction without taking a step.

wPlayerMovingDirection:: ; d5d9
; if the player is moving, the current direction
; if the player is not moving, zero
; map scripts write to this in order to change the player's facing direction
	ds 1

wPlayerLastStopDirection:: ; d5da
; the direction in which the player was moving before the player last stopped
	ds 1

wPlayerDirection:: ; d5db
; if the player is moving, the current direction
; if the player is not moving, the last the direction in which the player moved
	ds 1

wTilesetBank:: ; d5dc
	ds 1

wTilesetBlocksPtr:: ; d5dd
; maps blocks (4x4 tiles) to tiles
	ds 2

wTilesetGfxPtr:: ; d5df
	ds 2

wTilesetCollisionPtr:: ; d5e1
; list of all walkable tiles
	ds 2

wTilesetTalkingOverTiles:: ; d5e3
	ds 3

wGrassTile:: ; d5e6
	ds 1

	ds 4

; Player PC item-storage save fields. These are active save-backed data and must
; remain at their original addresses for save compatibility. Do not delete, shrink,
; move, or treat this block as general free WRAM. Runtime flags should use the
; reserved $CD61-$CD69 scratch block above instead.
wNumBoxItems:: ; d5eb
	ds 1
wBoxItems:: ; d5ec
; item, quantity
	ds PC_ITEM_CAPACITY * 2
	ds 1 ; end

wCurrentBoxNum:: ; d679
; bits 0-6: box number
; bit 7: whether the player has changed boxes before
	ds 1

; unused
	ds 1

wNumHoFTeams:: ; d67b
	ds 1

; REF-368F: animation-step Ice Path heading. Keep the former $D67C slot
; and save layout unchanged. Clear on every EnterMap; never infer a heading
; from a save or an ICE warp arrival. No other live routine reads this slot.
wIcePathSlideHeading::
wUnusedD5A3:: ; d67c
	ds 1

wPlayerCoins:: ; d67d
	ds 2 ; BCD

wMissableObjectFlags:: ; d67f
; bit array of missable objects. set = removed
; TODO: will be removed once hide/show uses normal flags with the Gen 2 style system
; HOOH-5.19.56: include HS_HO_OH (E8). The extra byte reuses the former wd5cd
; OAM scratch byte, so wMissableObjectList and all following save-data addresses stay fixed.
	flag_array HS_HO_OH + 1
wMissableObjectFlagsEnd::

wMissableObjectList:: ; d69d
; each entry consists of 2 bytes
; * the sprite ID (depending on the current map)
; * the missable object index (global, used for wMissableObjectFlags)
; terminated with $FF
; TODO: Remove this, make Hide/Show work off normal event flags
	ds 17 * 2

wGameProgressFlags:: ; d6bf
; TODO: Remove some of these from maps that don't need a unique one
; Use something like wGenericMapScript for those to save wram
; Reset that one on every map change
; $c8 bytes
	ds 0

wOaksLabCurScript:: ; d6bf
	ds 1
wPalletTownCurScript:: ; d6c0
	ds 1
wFarawayIslandInsideCurScript:: ; d6c1
	ds 1
wBluesHouseCurScript:: ; d6c2
	ds 1
wViridianCityCurScript:: ; d6c3
	ds 1
wSouthernIslandInsideCurScript::
	ds 1
wNavelRockLugiaRoomCurScript::
	ds 1
wPewterCityCurScript:: ; d6c6
	ds 1
wRoute3CurScript:: ; d6c7
	ds 1
wRoute4CurScript:: ; d6c8
	ds 1
wViridianGymCurScript:: ; d6c9
	ds 1
wPewterGymCurScript:: ; d6ca
	ds 1
wCeruleanGymCurScript:: ; d6cb
	ds 1
wVermilionGymCurScript:: ; d6cc
	ds 1
wCeladonGymCurScript:: ; d6cd
	ds 1
wRoute6CurScript:: ; d6ce
	ds 1
wRoute8CurScript:: ; d6cf
	ds 1
wRoute24CurScript:: ; d6d0
	ds 1
wRoute25CurScript:: ; d6d1
	ds 1
wRoute9CurScript:: ; d6d2
	ds 1
wRoute10CurScript:: ; d6d3
	ds 1
wMtMoon1CurScript:: ; d6d4
	ds 1
wMtMoon3CurScript:: ; d6d5
	ds 1
wSSAnne8CurScript:: ; d6d6
	ds 1
wSSAnne9CurScript:: ; d6d7
	ds 1
wRoute22CurScript:: ; d6d8
	ds 1
wRedsHouse2CurScript:: ; d6d9
	ds 1
wViridianMarketCurScript:: ; d6da
	ds 1
wRoute22GateCurScript:: ; d6db
	ds 1
wCeruleanCityCurScript:: ; d6dc
	ds 1
wSSAnne5CurScript:: ; d6dd
	ds 1
wViridianForestCurScript:: ; d6de
	ds 1
wMuseum1fCurScript:: ; d6df
	ds 1
wRoute13CurScript:: ; d6e0
	ds 1
wRoute14CurScript:: ; d6e1
	ds 1
wRoute17CurScript:: ; d6e2
	ds 1
wRoute19CurScript:: ; d6e3
	ds 1
wRoute21CurScript:: ; d6e4
	ds 1
wSafariZoneEntranceCurScript:: ; d6e5
	ds 1
wRockTunnel2CurScript:: ; d6e6
	ds 1
wRockTunnel1CurScript:: ; d6e7
	ds 1
wRoute11CurScript:: ; d6e8
	ds 1
wRoute12CurScript:: ; d6e9
	ds 1
wRoute15CurScript:: ; d6ea
	ds 1
wRoute16CurScript:: ; d6eb
	ds 1
wRoute18CurScript:: ; d6ec
	ds 1
wRoute20CurScript:: ; d6ed
	ds 1
wSSAnne10CurScript:: ; d6ee
	ds 1
wVermilionCityCurScript:: ; d6ef
	ds 1
wPokemonTower2CurScript:: ; d6f0
	ds 1
wPokemonTower3CurScript:: ; d6f1
	ds 1
wPokemonTower4CurScript:: ; d6f2
	ds 1
wPokemonTower5CurScript:: ; d6f3
	ds 1
wPokemonTower6CurScript:: ; d6f4
	ds 1
wPokemonTower7CurScript:: ; d6f5
	ds 1
wRocketHideout1CurScript:: ; d6f6
	ds 1
wRocketHideout2CurScript:: ; d6f7
	ds 1
wRocketHideout3CurScript:: ; d6f8
	ds 1
wRocketHideout4CurScript:: ; d6f9
	ds 1
wRoute6GateCurScript:: ; d6fa
	ds 1
wRoute8GateCurScript:: ; d6fb
	ds 1
wCinnabarIslandCurScript:: ; d6fc
	ds 1
wMansion1CurScript:: ; d6fd
	ds 1
wMansion2CurScript:: ; d6fe
	ds 1
wMansion3CurScript:: ; d6ff
	ds 1
wMansion4CurScript:: ; d700
	ds 1
wVictoryRoad2CurScript:: ; d701
	ds 1
wVictoryRoad3CurScript:: ; d702
	ds 1
wFightingDojoCurScript:: ; d703
	ds 1
wSilphCo2CurScript:: ; d704
	ds 1
wSilphCo3CurScript:: ; d705
	ds 1
wSilphCo4CurScript:: ; d706
	ds 1
wSilphCo5CurScript:: ; d707
	ds 1
wSilphCo6CurScript:: ; d708
	ds 1
wSilphCo7CurScript:: ; d709
	ds 1
wSilphCo8CurScript:: ; d70a
	ds 1
wSilphCo9CurScript:: ; d70b
	ds 1
wHallOfFameRoomCurScript:: ; d70c
	ds 1
wGaryCurScript:: ; d70d
	ds 1
wLoreleiCurScript:: ; d70e
	ds 1
wBrunoCurScript:: ; d70f
	ds 1
wAgathaCurScript:: ; d710
	ds 1
wUnknownDungeon3CurScript:: ; d711
	ds 1
wVictoryRoad1CurScript:: ; d712
	ds 1
wLanceCurScript:: ; d713
	ds 1
wSilphCo10CurScript:: ; d714
	ds 1
wSilphCo11CurScript:: ; d715
	ds 1
wFuchsiaGymCurScript:: ; d716
	ds 1
wSaffronGymCurScript:: ; d717
	ds 1
wCinnabarGymCurScript:: ; d718
	ds 1
wCeladonGameCornerCurScript:: ; d719
	ds 1
wRoute16GateCurScript:: ; d71a
	ds 1
wBillsHouseCurScript:: ; d71b
	ds 1
wRoute5GateCurScript:: ; d71c
	ds 1
wPowerPlantCurScript:: ; d71d
	ds 1
wRoute7GateCurScript:: ; d71e
	ds 1
wSSAnne2CurScript:: ; d71f
	ds 1
wSeafoamIslands4CurScript:: ; d720
	ds 1
wRoute23CurScript:: ; d721
	ds 1
wSeafoamIslands5CurScript:: ; d722
	ds 1
wRoute18GateCurScript:: ; d723
	ds 1
wGameProgressFlagsEnd::

wChainHeadbuttStreak::
wChainFishingStreak::
	ds 1

wSlidingTilePuzzleCells::
	ds 25
wSlidingTilePuzzleCellsEnd::
wSlidingTilePuzzleX::
	ds 1
wSlidingTilePuzzleY::
	ds 1
wSlidingTilePuzzleHeader::
wSlidingTilePuzzleTileSize::
	ds 1
wSlidingTilePuzzleWidth::
	ds 1
wSlidingTilePuzzleHeight::
	ds 1
wSlidingTilePuzzleTileMapPointer::
	ds 2
wSlidingTilePuzzleInitialPositions::
	ds 2
wSlidingTilePuzzleHeaderEnd::

; Ten bytes originally reserved but unused in the game-progress block.
; Re-label them without changing any following WRAM/save offsets.
wBagPocketCurrent::
	ds 1
wBagPocketSavedPositions:: ; one absolute list index per Pocket
	ds NUM_BAG_POCKETS
wBagPocketWorkByte1::
	ds 1
wBagPocketWorkByte2::
	ds 1
wBagPocketStateMagic1::
	ds 1
wBagPocketStateMagic2::
	ds 1




; Battle Tower's Trainer Class points here for team data
; Only has room for 1 trainer entry, but it is randomized
; Structure will be loaded by Battle Tower scripts
; Trainer name is loaded in wCurTrainerName manually
; IterateTrainer routine will skip reading a name if it is the battle tower trainer
wBattleTowerTrainer::
wBattleTowerTrainerType::
; always $FD - "Special Pic" Trainer type
	ds 1
wBattleTowerTrainerPic::
; db Random trainer pic ID
	ds 1
wBattleTowerTrainerLevel::
; level for all Pokemon on the team
	ds 1
wBattleTowerTrainerParty::
; Entry will not always be 6 Pokemon depending on the round
;
; db Random Pokemon ID #1
; db Random Pokemon ID #2
; db Random Pokemon ID #3
; db Random Pokemon ID #4
; db Random Pokemon ID #5
; db Random Pokemon ID #6
; db 0 - End of entry
	ds 7

wBattleTowerCup::
; Holds which Cup the player has chosen
; 0 = Little Cup
; 1 = Pika Cup
; 2 = Poke Cup
; 3 = Master Cup
	ds 1

wBattleTowerCurLevelsCleared::
; Stores how many trainers the player has beaten so far
	ds 1
	
wBattleTowerBP::
; Stores how many BP or Battle Points the player has earned
	ds 2


; variable sprites can be changed with scripts
; useful in the same way it was in Gen 2
; sprites don't update until the map is reloaded
; see "data/default_var_sprites.asm"
wVarSprites::
wVarSprite1::
	ds 1
wVarSprite2::
	ds 1
wVarSprite3::
	ds 1
wVarSprite4::
	ds 1
wVarSprite5::
	ds 1
wVarSprite6::
	ds 1

wCurTrainerName::
; used to store individual trainer names
; TODO: Same as wLinkEnemyTrainerName
	ds 13

wPlayerGender::
; $00 = male
; $01 = female
	ds 1

wExtraFlags::
; TODO: Move these in with Event Flags and an EngineFlags array
; bit 0 = Set means next Wildmon or Giftmon will be Shiny (Reset afterwards)
; bit 1 = Set means there is a baby at the Daycare
; bit 3 = Set means you've received Eon Ticket in Celadon Mansion
; bit 4 = Set means you've received Mystic Ticket in Cinnabar Lab
	ds 1

wObtainedHiddenItemsFlags::
	ds 14

wObtainedHiddenCoinsFlags::
	ds 2

wWalkBikeSurfState:: ; d784
; $00 = walking
; $01 = biking
; $02 = surfing
	ds 1

; FIS-5.62.84: persistent last rod deliberately used from the Bag.
; These two bytes reuse the old d785-d78c reserved save space;
; the marker prevents stale bytes in pre-existing saves from acting as a rod.
wLastUsedFishingRod:: ; d785
	ds 1
wLastUsedFishingRodMagic:: ; d786
	ds 1

; DEX-5.62.115: expand existing 2-byte Owned tail into its four unused
; neighbors at $D789-$D78C. This is bank-1 saved WRAM; the identically
; numbered CGB palette fields in color/wram.asm refer to bank 2 instead.
wRegionalDexOwnedTail:: ds 6 ; identity IDs 64..111, $D787-$D78C

; Second saved byte for special Fly destinations. It consumes another byte from
; the same pre-existing unused save area, so wKantoTownVisitedFlag and every
; following WRAM/save address remain unchanged.
wSpecialFlyVisitedFlag2:: ; d78d
; bit 0 = Victory Road
; bit 1 = Seafoam Islands west/red-side entrance
; bit 2 = Viridian Forest
; bit 3 = Diglett's Cave Route 2 side
; bit 4 = Diglett's Cave Route 11 side
; bit 5 = Celadon Dept. Store Roof
	ds 1

; Persistent unlock bits for the special Fly destination axis.
wSpecialFlyVisitedFlag:: ; d78e
; bit 0 = Mt. Moon
; bit 1 = Mt. Moon Square
; bit 2 = Rock Tunnel
; bit 3 = Power Plant
; bit 4 = Seafoam Islands
; bit 5 = Cerulean Cave
; bit 6 = Sea Cottage
; bit 7 = Safari Zone
	ds 1

wKantoTownVisitedFlag:: ; d78f
	ds 2

;wJohtoTownVisitedFlag::
;	ds 2

wSafariSteps:: ; d791
; starts at 502
	ds 2

wFossilItem:: ; d793
; item given to cinnabar lab
	ds 1

wFossilMon:: ; d794
; mon that will result from the item
	ds 1

; DEV-334: saved Johto last-heal key (formerly unused Kurt slots).
; A single magic byte + allowlisted stable ID prevents interpreting legacy
; uninitialized saves as recovery destinations. Neither byte moves WRAM.
wJohtoLastHealMagic:: ; d795
    ds 1
wJohtoLastHealLocalID:: ; d796
    ds 1

; REF-394A: selected Goldenrod elevator stable floor ID (old unused enemy class byte).
wJohtoDeptElevatorFloor394A::
	ds 1

wPlayerJumpingYScreenCoordsIndex:: ; d798
	ds 1

wRivalStarter:: ; d799
	ds 1

wRegionStateMagic0:: ; d79a; formerly unused, saved in wMainData
	ds 1

wPlayerStarter:: ; d79b
	ds 1

wBoulderSpriteIndex:: ; d79c
; sprite index of the boulder the player is trying to push
	ds 1

wLastBlackoutMap:: ; d79d
	ds 1

wDestinationMap:: ; d79e
; destination map (for certain types of special warps, not ordinary walking)
	ds 1

wLinkBattleMode::
wUnusedD71B:: ; d79f
; LINK_MODE_* value selected in the Cable Club menu.
; This byte was only cleared during new-game initialization and was never read.
	ds 1

wTileInFrontOfBoulderAndBoulderCollisionResult:: ; d7a0
; used to store the tile in front of the boulder when trying to push a boulder
; also used to store the result of the collision check ($ff for a collision and $00 for no collision)
	ds 1

wDungeonWarpDestinationMap:: ; d7a1
; destination map for dungeon warps
	ds 1

wWhichDungeonWarp:: ; d7a2
; which dungeon warp within the source map was used
	ds 1

wUnusedD71F::
	ds 1

; DEX-5.62.115: eight previously unused save-backed bytes $D7A4-$D7AB.
; Do not absorb the preceding $D7A3 scratch byte (wUnusedD71F).
wRegionalDexSeenExtra:: ds 6 ; identity IDs 80..127, $D7A4-$D7A9
wRegionalDexOwnedLast:: ds 2 ; identity IDs 112..127, $D7AA-$D7AB

wd728:: ; d7ac
; bit 0: using Strength outside of battle
; bit 1: set by IsSurfingAllowed when surfing's allowed, but the caller resets it after checking the result
; bit 2: current Surf user is Pikachu; selects the Yellow-style Surfing Pikachu sprite
; bit 3: received Old Rod
; bit 4: received Good Rod
; bit 5: received Super Rod
; bit 6: gave one of the Saffron guards a drink
; bit 7: set by ItemUseCardKey, which is leftover code from a previous implementation of the Card Key
; TODO: Move some of these into normal event flags, and others into like an EngineFlags array
	ds 1

wSurfingLaprasFlag:: ; d7ad
; SRF-5.62.64: 1 = selected Surf mount is Lapras; 0 = otherwise.
; The existing wd728 bit 2 continues to identify Surfing Pikachu.
	ds 1

wFlySelectedSpecies:: ; d7ae
; FLY-5.62.73: species chosen for Fly, retained across the map transition.
; Reuses an existing unused WRAM byte; no change to the WRAM layout.
	ds 1

wFlyAnimationActive:: ; d7af
; FLY-5.62.73: Fly animation state flag; reset at the end of the flight.
; Names an existing unused byte, without changing WRAM size or addresses.
	ds 1

wd72c:: ; d7b0
; bit 0: if not set, the 3 minimum steps between random battles have passed
; bit 1: prevent audio fade out
	ds 1

wd72d:: 
; This variable is used for temporary flags and as the destination map when
; warping to the Trade Center or Colosseum.
; bit 0: sprite facing directions have been initialised in the Trade Center
; bit 3: do scripted warp (used to warp back to Lavender Town from the top of the pokemon tower)
; bit 4: on a dungeon warp
; bit 5: don't make NPCs face the player when spoken to
; Bits 6 and 7 are set by scripts when starting major battles in the storyline,
; but they do not appear to affect anything. Bit 6 is reset after all battles
; and bit 7 is reset after trainer battles (but it's only set before trainer
; battles anyway).
	ds 1

wd72e::
; bit 0: the player has received Lapras in the Silph Co. building
; bit 1: set in various places, but doesn't appear to have an effect
; bit 2: the player has healed pokemon at a pokemon center at least once
; bit 3: the player has a received a pokemon from Prof. Oak
; bit 4: disable battles
; bit 5: set when a battle ends and when the player blacks out in the overworld due to poison
; bit 6: using the link feature
; bit 7: set if scripted NPC movement has been initialised
; TODO: Move some of this into event flags, others into an EngineFlags array
	ds 1

wRegionStateMagic1:: ; d7b3; formerly unused, saved in wMainData
	ds 1

wd730:: ; d7b4
; bit 0: NPC sprite being moved by script
; bit 5: ignore joypad input
; bit 6: print text with no delay between each letter
; bit 7: set if joypad states are being simulated in the overworld or an NPC's movement is being scripted
	ds 1

wCurRegion:: ; d7b5; formerly unused; MAP_REGION_KANTO / JOHTO
	ds 1

wd732:: ; d7b6
; bit 0: play time being counted
; bit 1: remnant of debug mode? not set by the game code.
; if it is set
; 1. skips most of Prof. Oak's speech, and uses NINTEN as the player's name and SONY as the rival's name
; 2. does not have the player start in floor two of the player's house (instead sending them to [wLastMap])
; 3. allows wild battles to be avoided by holding down B
; bit 2: the target warp is a fly warp (bit 3 set or blacked out) or a dungeon warp (bit 4 set)
; bit 3: used warp pad, escape rope, dig, teleport, or fly, so the target warp is a "fly warp"
; bit 4: jumped into hole (Pokemon Mansion, Seafoam Islands, Victory Road) or went down waterfall (Seafoam Islands), so the target warp is a "dungeon warp"
; bit 5: currently being forced to ride bike (cycling road)
; bit 6: map destination is [wLastBlackoutMap] (usually the last used pokemon center, but could be the player's house)
	ds 1

wFlags_D733:: ; d7b7
; bit 0: running a test battle
; bit 1: prevent music from changing when entering new map
; bit 2: skip the joypad check in CheckWarpsNoCollision (used for the forced warp down the waterfall in the Seafoam Islands)
; bit 3: trainer wants to battle
; bit 4: use variable [wCurMapScript] instead of the provided index for next frame's map script (used to start battle when talking to trainers)
; bit 7: used fly out of battle
	ds 1

wBeatLorelei::
; bit 1: set when you beat Lorelei and reset in Indigo Plateau lobby
; the game uses this to tell when Elite 4 events need to be reset
	ds 1

; P4-002: persistent Fly-only selected stable ID. Former unused byte.
; The ordinary Fly transition reuses menu scratch, so never store the
; destination in wWhichTownMapLocation or wRegionalDexOwnedLast.
wJohtoFlySelectedLocalID::
	ds 1

wd736:: ; d7ba
; bit 0: check if the player is standing on a door and make him walk down a step if so
; bit 1: the player is currently stepping down from a door
; bit 2: standing on a warp
; bit 6: jumping down a ledge / fishing animation
; bit 7: player sprite spinning due to spin tiles (Rocket hideout / Viridian Gym)
	ds 1

wCompletedInGameTradeFlags::
; space for up to 32 in-game traders
; more than plenty for 2 regions
	ds 4

wWarpedFromWhichWarp:: ; d7bf
	ds 1

wWarpedFromWhichMap:: ; d7c0
	ds 1

; 0: unknown, 1: Route 20 west/red-side entrance, 2: Route 20 east entrance
wSeafoamEntranceSource:: ; d7c1
	ds 1

wCurLocalMapID:: ; d7c2; formerly unused; stable Johto ID or Kanto map ID
	ds 1

wCardKeyDoorY:: ; d7c3
	ds 1

wCardKeyDoorX:: ; d7c4
	ds 1

; Reuse two unreferenced save-backed bytes without moving any WRAM address.
wLastRegion:: ; d7c5
	ds 1
wLastLocalMapID:: ; d7c6
	ds 1

; GYM-5.34.00: legacy random-switch slots retained to preserve WRAM layout.
; The fixed-switch puzzle no longer reads or writes either byte.
; Optional test-only aliases. The two original bytes and offsets remain unchanged.
; Default production assembly never defines the test aliases.
IF DEF(BATTLE_TEST_BUILD)
wTestSuiteGuard::
ENDC
wFirstLockTrashCanIndex:: ; d7c7, old unused index
	ds 1

IF DEF(BATTLE_TEST_BUILD)
wTestSuitePhase::
ENDC
wSecondLockTrashCanIndex:: ; d7c8, old unused index
	ds 1

; MUS-PAL241: two formerly unallocated saved bytes at $D7C9/$D7CA.
; Keep all subsequent WRAM/SRAM offsets unchanged; source is the real Johto
; stable ID captured only on a registered gate-entry Warp (not legacy $FC).
; Music scene ID is a cache, 0 = unknown/legacy Kanto; not a save identity.
wJohtoGateMusicSourceLocalID:: ds 1 ; $D7C9
wLastJohtoMusicSceneID:: ds 1       ; $D7CA
; EVC-5.46.02: keep this address annotation synchronized with the linked map.
wEventFlags:: ; d7cb
	ds 139

wLinkEnemyTrainerName:: ; d856
; linked game's trainer name
; TODO: Make this the same as wCurTrainerName
wGrassRate:: ; d856
; TODO: Don't load the whole table to RAM, just figure one out and load it like Headbutt does
	ds 1

wGrassMons:: ; d857
	;ds 20

	ds 11
; Overload wGrassMons
wSerialEnemyDataBlock:: ; d862
	ds 9

wEnemyPartyCount:: ds 1     ; d86b
wEnemyPartyMons::  ds PARTY_LENGTH + 1 ; d86c

; Overload enemy party data
UNION

wWaterRate:: db ; d873
wWaterMons:: db ; d874

NEXTU

wEnemyMons:: ; d873
wEnemyMon1:: party_struct wEnemyMon1
wEnemyMon2:: party_struct wEnemyMon2
wEnemyMon3:: party_struct wEnemyMon3
wEnemyMon4:: party_struct wEnemyMon4
wEnemyMon5:: party_struct wEnemyMon5
wEnemyMon6:: party_struct wEnemyMon6

wEnemyMonOT::    ds NAME_LENGTH * PARTY_LENGTH
wEnemyMonNicks:: ds NAME_LENGTH * PARTY_LENGTH
wEnemyMonsEnd::

ENDU


wTrainerHeaderPtr:: ; d9ff
	ds 2

; SUMMARY18new live-switch staging flag. Reuse one byte from the existing
; six-byte reserved block so no later WRAM addresses move. Nonzero means
; Page 1 may prepare tile data without replacing the currently visible palette.
wStatusScreenDeferPaletteUpdate::
	ds 1

; One-shot producer hint: nonzero means the caller has just loaded the shared
; HP/status/EXP graphics and StatusScreen may reuse them once. Consume and clear
; this flag on entry so unrelated callers always fall back to the full load.
wStatusScreenCommonTilesReady::
	ds 1

; Party-owned StatusScreen caller enum:
; 0 = none, 1 = START Party, 2 = Battle Party. A single byte prevents two caller
; booleans from ever describing an impossible simultaneous state.
wStatusScreenPartyCaller::
	ds 1

; Keep the former second caller byte reserved so the 48.3 dirty-flag address also
; stays stable while the two caller booleans collapse into one enum.
	ds 1

; Summary overwrites vFrontPic. Defer restoring the enemy front picture until
; Party actually returns to battle or performs a switch.
wBattlePartySummaryEnemyPicDirty::
	ds 1

; IMP-5.62.206: the last byte in this explicitly reserved runtime block.
; Bit 0: player Ditto entry pending a double-faint enemy replacement.
; Bit 1: automatic Transform in progress (direct redraw, silent failure).
; It must survive battle drawing and wBuffer copies; not saved to Party/SRAM.
wImposterEntryFlags::
	ds 1

wOpponentAfterWrongAnswer:: ; da07
; the trainer the player must face after getting a wrong answer in the Cinnabar
; gym quiz

wUnusedDA38:: ; da07
	ds 1

wCurMapScript:: ; da08
; index of current map script, mostly used as index for function pointer array
; mostly copied from map-specific map script pointer and written back later
	ds 1

; --- BEGIN: status screen DV / Stat Exp variables ---
; 0 = normal stats
; 1 = DVs
; 2 = Stat Exp
wStatusScreenStatMode::
	ds 1


; Summary state packed into the existing reserved byte so later WRAM addresses
; stay unchanged. Bits 0-1 = current page; bit 7 = caller authorizes UP/DOWN
; Pokémon navigation for supported Party/Box data.
wStatusScreenPage::
	ds 1

; Attack / Defense / Speed / Special / HP DV. Keep this workspace intact for
; the whole Summary session; Page 2 uses wBuffer for its temporary Next EXP.
wDVCalcVar2::
	ds 5
; --- END: status screen DV / Stat Exp variables ---


wPlayTimeHours:: ; da10
	ds 1
wPlayTimeMaxed:: ; da11
	ds 1
wPlayTimeMinutes:: ; da12
	ds 1
wPlayTimeSeconds:: ; da13
	ds 1
wPlayTimeFrames:: ; da14
	ds 1

wSafariZoneGameOver:: ; da15
	ds 1

wNumSafariBalls:: ; da16
	ds 1

wBerryTreeFlags::
	ds 2
wBerryStepCounter:: ; da19
	ds 2

wDayCareInUse:: ; da1b
; bit 0 - Mon with Day Care Lady
; bit 1 - Mon with Day Care Man
; bit 2 - Egg waiting at Day Care
; REF-414G: bit 3 = reserved ninth species bit, bits 4..7 = move flags.
; Old Lady saves use 0/1. High species remains disabled until the full format is ready.
	ds 1

wDayCareMonName:: ds NAME_LENGTH ; Lady
wDayCareMonOT::   ds NAME_LENGTH ; Lady

wDayCareMon:: box_struct wDayCareMon ; Lady

wDayCareMon2Name:: ds NAME_LENGTH ; Man
wDayCareMon2OT::   ds NAME_LENGTH ; Man

wDayCareMon2:: box_struct wDayCareMon2 ; Man

wMainDataEnd::


wBoxDataStart::

wNumInBox::  ds 1 ; da8a
wBoxSpecies:: ds MONS_PER_BOX + 1

wBoxMons::
wBoxMon1:: box_struct wBoxMon1 ; daa0
wBoxMon2:: ds box_struct_length * (MONS_PER_BOX + -1) ; dac1

wBoxMonOT::    ds NAME_LENGTH * MONS_PER_BOX ; dd34
wBoxMonNicks:: ds NAME_LENGTH * MONS_PER_BOX ; de10
wBoxMonNicksEnd:: ; deec

wBoxDataEnd::

wEXPBarPixelLength::  ds 1
wEXPBarBaseEXP::      ds 3
wEXPBarCurEXP::       ds 3
wEXPBarNeededEXP::    ds 3
wEXPBarKeepFullFlag:: ds 1

; ICO-5.62.57: six loaded Party icon VRAM slots follow members across swaps.
; Stored beyond wBoxDataEnd so save/box structure sizes do not change.
wPartyIconSlotMap:: ds PARTY_LENGTH

; DEX-5.62.123: runtime-only viewer preference, outside the saved box region.
; Uses one of the three previously free WRAMX bytes before the fixed stack.
; bit 0: 0 front / 1 back. bit 7: internal Pokédex Info is currently active.
; The main menu resets both bits on new game/Continue; no SRAM layout change.
wPokedexFacingPreference:: ds 1

; Temporary Party/PC StatusScreen orientation only (0 front, bit0=back).
; Initialized on entry; not part of the Pokédex or SRAM save data.
wTemporaryViewerFacing:: ds 1

; Runtime-only denominator for Oak's regional-form research text.
; Uses the final free WRAMX byte before the fixed stack; not saved.
wRegionalDexResearchTotal:: ds 1


SECTION "Stack", WRAMX[$df00], BANK[1]
	ds $ff
wStack:: ; dfff


INCLUDE "sram.asm"


SECTION "crysaudio", SRAM, BANK[0]
Crysaudio::
MusicPlaying:: ; b858
; nonzero if playing
	ds 1

Channels::
Channel1::
Channel1MusicID:: ; b859
	ds 2
Channel1MusicBank:: ; b85b
	ds 1
Channel1Flags:: ; b85c
; 0: on/off
; 1: subroutine
; 2: 
; 3: 
; 4: noise sampling on/off
; 5: 
; 6: 
; 7: 
	ds 1
Channel1Flags2:: ; b85d
; 0: vibrato on/off
; 1: 
; 2: duty cycle on/off
; 3: 
; 4: 
; 5: 
; 6: 
; 7: 
	ds 1
Channel1Flags3:: ; b85e
; 0: vibrato up/down
; 1: 
; 2: 
; 3: 
; 4: 
; 5: 
; 6: 
; 7: 
	ds 1
Channel1MusicAddress:: ; b85f
	ds 2
Channel1LastMusicAddress:: ; b861
	ds 2
; could have been meant as a third-level address
	ds 2
Channel1NoteFlags:: ; b865
; 0: 
; 1: 
; 2: 
; 3: 
; 4: 
; 5: rest
; 6: 
; 7: 
	ds 1
Channel1Condition:: ; b866
; used for conditional jumps
	ds 1
Channel1DutyCycle:: ; b867
; uses top 2 bits only
;	0: 12.5%
;	1: 25%
;	2: 50%
;	3: 75%
	ds 1
Channel1Intensity:: ; b868
;	hi: pressure
;   lo: velocity
	ds 1
Channel1Frequency::
; 11 bits
Channel1FrequencyLo:: ; b869
	ds 1
Channel1FrequencyHi:: ; b86a
	ds 1
Channel1Pitch:: ; b86b
; 0: rest
; 1: C
; 2: C#
; 3: D
; 4: D#
; 5: E
; 6: F
; 7: F#
; 8: G
; 9: G#
; a: A
; b: A#
; c: B
	ds 1
Channel1Octave:: ; b86c
; 0: highest
; 7: lowest
	ds 1
Channel1StartingOctave:: ; b86d
; raises existing octaves by this value
; used for repeating phrases in a higher octave to save space
	ds 1
Channel1NoteDuration:: ; b86e
; number of frames remaining in the current note
	ds 1
; b86f
	ds 1
; b870
	ds 1
Channel1LoopCount:: ; b871
	ds 1
Channel1Tempo:: ; b872
	ds 2
Channel1Tracks:: ; b874
; hi: l
; lo: r
	ds 1
; b875
	ds 1

Channel1VibratoDelayCount:: ; b876
; initialized at the value in VibratoDelay
; decrements each frame
; at 0, vibrato starts
	ds 1
Channel1VibratoDelay:: ; b877
; number of frames a note plays until vibrato starts
	ds 1
Channel1VibratoExtent:: ; b878
; difference in 
	ds 1
Channel1VibratoRate:: ; b879
; counts down from a max of 15 frames
; over which the pitch is alternated
; hi: init frames
; lo: frame count
	ds 1

; b87a
	ds 1
; b87b
	ds 1
; b87c
	ds 1
; b87d
	ds 1
; b87e
	ds 1
; b87f
	ds 1
Channel1CryPitch:: ; b880
	ds 1
Channel1CryEcho:: ; b881
	ds 1
	ds 4
Channel1NoteLength:: ; b886
; # frames per 16th note
	ds 1
; b887
	ds 1
; b888
	ds 1
; b889
	ds 1
; b88a
	ds 1
; end

Channel2:: ; b88b
	ds 50
Channel3:: ; b8bd
	ds 50
Channel4:: ; b8ef
	ds 50

SFXChannels::
Channel5:: ; b921
	ds 50
Channel6:: ; b953
	ds 50
Channel7:: ; b985
	ds 50
Channel8:: ; b9b7
	ds 50

; b9e9
	ds 1
; b9ea
	ds 1
; b9eb
	ds 1
; b9ec
	ds 1
; b9ed
	ds 1
; b9ee
	ds 1
; b9ef
	ds 1

CurMusicByte:: ; b9f0
	ds 1
CurChannel:: ; b9f1
	ds 1
Volume:: ; b9f2
; corresponds to $ff24
; Channel control / ON-OFF / Volume (R/W)
;   bit 7 - Vin->SO2 ON/OFF
;   bit 6-4 - SO2 output level (volume) (# 0-7)
;   bit 3 - Vin->SO1 ON/OFF
;   bit 2-0 - SO1 output level (volume) (# 0-7)
	ds 1
SoundOutput:: ; b9f3
; corresponds to $ff25
; bit 4-7: ch1-4 so2 on/off
; bit 0-3: ch1-4 so1 on/off
	ds 1
SoundInput:: ; b9f4
; corresponds to $ff26
; bit 7: global on/off
; bit 0: ch1 on/off
; bit 1: ch2 on/off
; bit 2: ch3 on/off
; bit 3: ch4 on/off
	ds 1

MusicID::
MusicIDLo:: ; b9f5
	ds 1
MusicIDHi:: ; b9f6
	ds 1
MusicBank:: ; b9f7
	ds 1
NoiseSampleAddress::
NoiseSampleAddressLo:: ; b9f8
	ds 1
NoiseSampleAddressHi:: ; b9f9
	ds 1
; noise delay? ; b9fa
	ds 1
; b9fb
	ds 1
MusicNoiseSampleSet:: ; b9fc
	ds 1
SFXNoiseSampleSet:: ; b9fd
	ds 1
Danger:: ; b9fe
wDanger:: ; b9fe
; bit 7: on/off
; bit 4: pitch
; bit 0-3: counter
	ds 1
MusicFade:: ; b9ff
; fades volume over x frames
; bit 7: fade in/out
; bit 0-5: number of frames for each volume level
; $00 = none (default)
	ds 1
MusicFadeCount:: ; ba00
	ds 1
MusicFadeID::
MusicFadeIDLo:: ; ba01
	ds 1
MusicFadeIDHi:: ; ba02
	ds 1
CurrentBGMID::
CurrentBGMIDLo:: ; ba03
	ds 1
CurrentBGMIDHi:: ; ba04
	ds 1
MusicMuteState:: ; ba05
; 0 = BGM active, 1 << 5 = effectively muted (Music Off or BGM Volume 0)
	ds 1
MusicResumeMask:: ; ba06
; Scheme A: NR51 route bits retained after a music channel ends.
; The mask is cleared when the next song starts.
	ds 1
	ds 1 ; ba07
CryPitch:: ; ba08
	ds 1
CryEcho:: ; ba09
	ds 1
CryLength:: ; ba0a
	ds 2
LastVolume:: ; ba0c
	ds 1
	ds 1
SFXPriority:: ; ba0e
; if nonzero, turn off music when playing sfx
	ds 1
	ds 6
CryTracks:: ; ba15
; plays only in left or right track depending on what side the monster is on
; both tracks active outside of battle
	ds 1
	ds 1
CurSFX:: ; ba17
; id of sfx currently playing
	ds 1
CurMusic:: ; ba18
; id of music currently playing
	ds 1

wTranspositionInterval:: ds 1

; misc crys labels
Options:: ds 1
GBPrinter:: ds 1 ; MUS-5.54.03: legacy music-test control byte kept as WRAM padding
PlayerState:: ds 1

; GBP-5.57.01: reuse the unused portion of the legacy Music Test selector scratch for the GB Player UI.
; Keep the legacy labels at identical addresses for compatibility/debug symbols.
wGBPlayerTrackIndex::
wSongSelection:: ds 1
wGBPlayerTrackCount:: ds 1
wGBPlayerCategory::
wNumNoteLines:: ds 1
wGBPlayerDrawIndex::
wTmpCh:: ds 1
wGBPlayerDrawRow::
wChLastNotes:: ds 3
wVolTimer:: ds 1
wC1Vol:: ds 1
wC1VolSub:: ds 1
wC2Vol:: ds 1
wC2VolSub:: ds 1
wC3Vol:: ds 1
wC3VolSub:: ds 1
wC4Vol:: ds 1
wC4VolSub:: ds 1
wNoteEnded:: ds 3
wGBPlayerScrollOffset::
wSelectorTop:: ds 1
wGBPlayerCursorRow::
wSelectorCur:: ds 1
wChannelSelector:: ds 1
wChannelSelectorSwitches:: ds 8

; REF-414H: CGB-only, volatile candidate Dex extension; separate from bank 1
; native save/stack and bank 2 color buffers. Not yet serialized.
SECTION "Species Dex Extension 414H", WRAMX[$d000], BANK[3]
wSpeciesDexExtraOwned414H:: ds SPECIES_DEX_EXTRA_BYTES_414H
wSpeciesDexExtraSeen414H:: ds SPECIES_DEX_EXTRA_BYTES_414H

; REF-415X: CGB-only volatile list state, outside all save ranges.
; wPokedexSavedSelection is the existing title-reset validity latch.
wNationalDexScroll415X:: ds 2
wNationalDexMax415X:: ds 2
wNationalDexSaved415X:: ds 2
wNativeDexView415X:: ds 2
