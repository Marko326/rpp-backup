; Copied pretty much verbatim from proof-of-concept code by Yenatch.
; Expanded by Mateo to work more like Gen 2, and to fix a bug with Cut requiring the wrong badge.
; Additional comments added by Mateo to clarify existing yenatch code and new Mateo code.
TryFieldMove:: ; predef
	call GetPredefRegisters

.Main:
	callab TryJohtoWhirlpool376A
	ret z
	call TrySurf
	ret z
	call TryCut
	ret z
	call TryWaterfall
	ret z
	call TryHeadbutt
	ret

TrySurf:
; Check if you are already surfing, and don't do anything if you are.
	ld a, [wWalkBikeSurfState]
	cp 2
	jr z, .no

; Check to make sure you are facing a surfable tile.
	call IsSurfTile
	jr nc, .no

; Check to make sure you aren't on top of a cliff or something.
	ld hl,TilePairCollisionsWater
	call CheckForTilePairCollisions2
	jr c, .no

; First check whether a party Pokemon knows SURF and the player has the proper badge.
	ld d, SURF
	call HasPartyMove
	jr nz, .cannotSurf

	; Gold Dark Cave uses Fog Badge; the established Soul Badge is kept as
	; a temporary compatibility fallback until Johto gyms are playable.
	; Outside this cave, the original Kanto badge contract stays unchanged.
	callab JohtoSurfBadgeAllowed349
	jr nc, .cannotSurf

; If SURF can be used, check whether surfing is allowed on the current map.
	call Text2_EnterTheText
	callba IsSurfingAllowed ; in current Pokered, this is callba IsSurfingAllowed
	ld hl,wd728
	bit 1,[hl]
	res 1,[hl]
	jr z,.no2

; If SURF can be used, skip "The water is calm." and ask immediately.
	ld hl, WantToSurfTxt
	call PrintTextAndYesNoChoice
	jr nz, .no2

; Call the Surf routine if the player said Yes.
	callba PreferSurfingPokemonForFieldSurf
	call GetPartyMonName2
	ld a, SURFBOARD
	ld [wcf91], a
	ld [wPseudoItemID], a
	call UseItem
	call Text3_DrakesDeception

.yes
	xor a
	ret

.cannotSurf
	; If SURF cannot be used yet, only keep the calm-water message.
	call Text2_EnterTheText
	ld hl, WaterIsCalmTxt
	call PrintText
	call ManualTextScroll
	call Text3_DrakesDeception
	jr .no

.no2
	call Text3_DrakesDeception
.no
	ld a, 1
	and a
	ret

TryCut: ; yenatch's code originally checked for the SOUL_BADGE like SURF does by mistake.
	call IsCutTile
	jr nc, .no

	; First check whether a party Pokemon knows CUT and the player has the proper badge.
	ld d, CUT
	call HasPartyMove
	jr nz, .cannotCut

	ld a, [wObtainedKantoBadges]
	bit 1, a ; CASCADE_BADGE
	jr z, .cannotCut

	; If CUT can be used, skip "This tree can be Cut!" and ask immediately.
	call Text2_EnterTheText
	ld hl,WantToCutTxt
	call PrintTextAndYesNoChoice
	jr nz, .no2

	; Calls the CUT routine if they said Yes.
	call GetPartyMonName2
	farcall Cut2
	call Text3_DrakesDeception

.yes
	xor a
	ret

.cannotCut
	; If CUT cannot be used yet, keep the original tree message.
	call Text2_EnterTheText
	ld hl,CanBeCutTxt
	call PrintText
	call ManualTextScroll
	call Text3_DrakesDeception
	jr .no

.no2
	call Text3_DrakesDeception
.no
	ld a, 1
	and a
	ret

HandleBoulderInteraction::
	; This routine is called before DisplayTextID handles the sprite's normal text.
	; Return the result in wWhichTrade because the predef wrapper restores AF:
	; 0 = handled boulder, 1 = not a boulder.
	ld a, [hSpriteIndexOrTextID]
	ld b, a
	ld a, [wNumSprites]
	cp b
	jr c, .notBoulder ; sign IDs are above the sprite count

	call GetSpriteMovementByte2Pointer
	ld a, [hl]
	cp BOULDER_MOVEMENT_BYTE_2
	jr z, .isStrengthBoulder
	cp SMASHABLE_ROCK_MOVEMENT_BYTE_2
	jr nz, .notBoulder
	ld a, b
	ld [wBoulderSpriteIndex], a ; Text2 reuses hSpriteIndexOrTextID
	call RockSmashObjectInteraction373A
	xor a
	ld [wWhichTrade], a
	ret
.isStrengthBoulder

	; From here on, own the complete text lifecycle just like CUT and SURF.
	call Text2_EnterTheText

	; If Strength is already active, show which Pokemon can move boulders.
	ld hl, wd728
	bit 0, [hl]
	jr z, .checkRequirements
	ld d, STRENGTH
	call HasPartyMove
	jr nz, .cannotUse
	call GetPartyMonName2
	ld hl, CanMoveBouldersOnlyTxt
	call PrintText
	jr .closeHandled

.checkRequirements
	; Match CUT and SURF: check the move first, then the required badge.
	ld d, STRENGTH
	call HasPartyMove
	jr nz, .cannotUse

	callab JohtoStrengthBadgeAllowed374V
	jr nc, .cannotUse

	; The player can use Strength, so skip the warning and ask immediately.
	ld hl, WantToUseStrengthTxt
	call PrintTextAndYesNoChoice
	jr nz, .closeHandled

	; Enable boulder pushing and show only "<Pokemon> can move boulders."
	call GetPartyMonName2
	ld hl, wd728
	set 0, [hl]
	ld hl, CanMoveBouldersOnlyTxt
	call PrintText

.closeHandled
	; Close the box here. DisplayTextID is skipped for handled boulders,
	; so there is no outer text wait and no blank follow-up box.
	call Text3_DrakesDeception
	xor a
	ld [wWhichTrade], a
	ret

.cannotUse
	; Without the move or Rainbow Badge, keep the original boulder warning.
	ld hl, BoulderNeedsStrengthTxt
	call PrintText
	call ManualTextScroll
	call Text3_DrakesDeception
	xor a
	ld [wWhichTrade], a
	ret

.notBoulder
	ld a, 1
	ld [wWhichTrade], a
	ret

; REF-373A: Gold-style smashable rock sprite, sharing existing A-button
; interaction/text, party-move detection and object-state arrays.
; Map reload legitimately respawns the rock, as in Gold. No save flags.
RockSmashObjectInteraction373A:
	call Text2_EnterTheText
	ld d, ROCK_SMASH
	call HasPartyMove
	jr nz, .needMove
	ld hl, WantToSmashRockText373A
	call PrintTextAndYesNoChoice
	jr nz, .close
	; Gold closes the choice box before shaking the overworld.
	call Text3_DrakesDeception
	; REF-373O: dynamically prepare the two off-screen BG rows for this
	; camera position, using the stock VBlank row redraw. The text/window
	; lifecycle above is finished; never change BG tiles during Yes/No.
	call RockSmashPrepareVerticalMargins373O
	ld a, GSSFX_BURNED_TOWER_STRENGTH
	call PlaySound ; start alongside the quake, not after a full sound wait
	; Gold earthquake 84: match the recorded visible shake duration
	; (38 frames) with two display frames per shake step. Gold's script
	; step_sleep overlaps the shake, not an extra 20-frame pause.
	callba JohtoRockSmashGoldQuake373F
	; REF-373I video parity: Gold shows four more neutral frames between
	; the final shake and the first rock flicker than REF-373H did.
	ld c, 4
	call DelayFrames
	; Gold rock_smash 10: flicker the *rock object* for ten movement
	; ticks (two display frames per tick) before removing it.
	; The shared Strength boulder is not involved.
	call RockSmashBlink373G
	; Keep the source sprite's picture ID intact. Only invalidate its
	; rendered frame and map coordinates, as proven by Ice Path PIT rocks.
	ld a, [wBoulderSpriteIndex]
	swap a
	ld e, a
	ld d, 0
	ld hl, wSpriteStateData1 + 2
	add hl, de
	ld [hl], $ff
	ld hl, wSpriteStateData2 + 4
	add hl, de
	ld [hl], $ff
	inc hl
	ld [hl], $ff
	call UpdateSprites
	ret ; the yes/no text was already closed before the effect
.needMove
	ld hl, RockNeedsSmashText373A
	call PrintText
	call ManualTextScroll
.close
	jp Text3_DrakesDeception

; REF-373O / REF-374A: Overworld SCY scroll margin, derived from the LIVE
; map-view VRAM pointer, not the static map-load addresses of REF-373N.
; REF-374A also invokes it after Burned Tower / Ice Path player skyfall and
; after Ice Path boulder pre-quake pause. Never invoke it during map fade,
; an active Window/dialogue, or the B2F first-frame sprite-load sequence.
; At a stationary overworld camera hSCY is tile-aligned, and the BG map
; is a 32x32 torus. SCY -2 exposes the row above the 20x18 view; SCY +2
; exposes the row immediately below it. Duplicate the corresponding
; visible edge row in those two *hidden* places. This is an edge-repeat,
; not a palette-black mask or a redraw of the true adjacent world row.
;
; All writes happen through the existing RedrawRowOrColumn VBlank pipeline,
; which keeps CGB tile IDs and palette attributes paired. The only staging
; buffer is the standard 40-byte wRedrawRowOrColumnSrcTiles, after the
; conversation (if any) has closed and the map view occupies wTileMap.
; No VRAM writes, BG pattern edits, window/wTileMapBackup2 writes, or LCD
; register changes occur here. Next walking step redraws the real map rows.
RockSmashPrepareVerticalMargins373O::
    ; Do not touch any visible row if an unusual caller leaves the camera
    ; midway through an 8-pixel tile. Ordinary rock interactions are idle.
    ld a, [hSCY]
    and $0f
    ret nz
    ; Stock DrawMapRow draws two consecutive tile rows and assumes an
    ; even-row destination (it does not carry into the high VRAM byte).
    ; The map-view pointer always advances by two tile rows; enforce it
    ; here as well so this helper never violates that invariant.
    ld a, [wMapViewVRAMPointer]
    and $20
    ret nz

    ; Leave any previously scheduled map redraw intact. Never overwrite its
    ; shared source buffer before VBlank has consumed it.
.waitForPriorRow
    ld a, [hRedrawRowOrColumnMode]
    and a
    jr z, .topRow
    call DelayFrame
    jr .waitForPriorRow

.topRow
    ld hl, wTileMap ; restored by CloseTextDisplay
    call .duplicateEdgeRow
    ld de, -2 * BG_MAP_WIDTH ; two rows ABOVE the view (row -1 is sampled)
    call .scheduleGuardRow
    call DelayFrame ; finish both ID and CGB attribute plane in VBlank

.bottomRow
    ld hl, wTileMap + (SCREEN_HEIGHT - 1) * SCREEN_WIDTH
    call .duplicateEdgeRow
    ld de, SCREEN_HEIGHT * BG_MAP_WIDTH ; two rows BELOW the view
    call .scheduleGuardRow
    jp DelayFrame

.duplicateEdgeRow
    ld de, wRedrawRowOrColumnSrcTiles
    ld b, 2
.repeatRow
    push hl
    ld c, SCREEN_WIDTH
.copyTile
    ld a, [hli]
    ld [de], a
    inc de
    dec c
    jr nz, .copyTile
    pop hl
    dec b
    jr nz, .repeatRow
    ret

.scheduleGuardRow
    ; Input: DE = signed BG tile offset from current view top-left;
    ; source 2x20 tiles is already staged in the standard redraw buffer.
    ld hl, wMapViewVRAMPointer
    ld a, [hli]
    ld h, [hl]
    ld l, a
    add hl, de
    ld a, l
    ld [hRedrawRowOrColumnDest], a
    ld a, h
    and $03
    or HIGH(vBGMap0) ; wrap $9800-$9bff without accessing window BGMap1
    ld [hRedrawRowOrColumnDest + 1], a
    ld a, REDRAW_ROW
    ld [hRedrawRowOrColumnMode], a
    ret

WantToSmashRockText373A:
	text "Break this rock"
	line "with Rock Smash?@@"
RockNeedsSmashText373A:
	text "A cracked rock."
	line "Rock Smash may"
	cont "break it.@@"
; The rock's $C1x2 value is its rendered frame, not its picture ID.
; Flicker for Gold's rock_smash 10 movement ticks, TWO display frames
; each (the Gold overworld loop waits 2 frames between object updates).
; Restore the original frame on visible ticks (never assume 0).
; Final tick is hidden; the caller then puts the object off-map.
RockSmashBlink373G:
	ld a, [wBoulderSpriteIndex]
	swap a
	ld e, a
	ld d, 0
	ld hl, wSpriteStateData1 + 2
	add hl, de
	ld d, [hl] ; original render frame
	ld b, 10
.loop
	push bc
	push de
	push hl
	ld a, b
	and 1
	jr z, .visible
	ld a, $ff
	jr .write
.visible
	ld a, d
.write
	ld [hl], a
	ld c, 2 ; each Gold rock_smash movement tick lasts 2 display frames
	call DelayFrames
	pop hl
	pop de
	pop bc
	dec b
	jr nz, .loop
	ret


; Gold Mount Mortar Waterfall: only the original WATERFALL role on 1F Outside
; can start the climb. Both A-button and Party menu require a known move,
; not a badge; Party remains Johto-only. This is the project rule.
TryWaterfall::
	callab JohtoMortarWaterfallTarget375B
	ld a, e
	and a
	jr z, .no
	ld d, WATERFALL
	call HasPartyMove
	jr nz, .cannotWaterfall
	call Text2_EnterTheText
	ld hl, WantToUseWaterfallTxt
	call PrintTextAndYesNoChoice
	jr nz, .no2
	call GetPartyMonName2
	ld hl, UsedWaterfallTxt
	call PrintText
	call ManualTextScroll ; a fresh A/B press acknowledges the used-move text
	call Text3_DrakesDeception
	ld a, GSSFX_BUBBLE_BEAM
	call PlaySound
	callab JohtoMortarWaterfallStart375B
	xor a
	ret
.cannotWaterfall
	call Text2_EnterTheText
	ld hl, HugeWaterfallTxt
	call PrintText
	call ManualTextScroll
	call Text3_DrakesDeception
	jr .no
.no2
	call Text3_DrakesDeception
.no
	ld a, 1
	and a
	ret

; REF-375F: START/Party already owns the text session. Re-running the A-key
; Text2_EnterTheText / DisplayTextIDInit path over an open Party menu touches
; map-facing sprites and the font/window owner a second time. Unlike A-key
; waterfall, this entry must print inside the existing START text context.
; The selected Pokemon is already known to have Waterfall; no badge gate.
JohtoMortarWaterfallMenu375B::
	callab JohtoMortarWaterfallTarget375B
	ld a, e
	and a
	jr z, .notHere
	call GetPartyMonName2
	ld hl, UsedWaterfallTxt
	call PrintText
	call ManualTextScroll
	; Only report permission. Do NOT arm the movement while Party graphics
	; and the START text window still own the display.
	scf
	ret
.notHere
	ld hl, WaterfallCannotUseHereTxt
	call PrintText
	call ManualTextScroll
	; Stay in Party like Surf/Fly failures. No overworld text close here.
	and a
	ret

; REF-375G: ROMX is an ordinary returning Field Move helper, like Surf.
; 375F incorrectly used CALL CloseTextDisplay here. That routine POPs the
; saved text-session ROM bank and tail-jumps to UpdateSprites; CALL corrupts
; the return stack / bank identity and prevents this helper from returning.
; Leave graphics restoration and tail-close to START's original .goBackToMap.
; Arming before the exit is safe: Overworld input is not polled until START
; finishes, as with other successful Party Field Moves.
; Carry=0: invalid tile, stay in Party. Carry=1: arm climb, close via START.
JohtoMortarWaterfallPartyAction375F::
	callab JohtoMortarWaterfallMenu375B
	ret nc
	ld a, GSSFX_BUBBLE_BEAM
	call PlaySound
	callab JohtoMortarWaterfallStart375B
	scf
	ret

WantToUseWaterfallTxt:
	text "Want to use"
	line "Waterfall?@@"
UsedWaterfallTxt:
	TX_RAM wcd6d
	text " used"
	line "Waterfall!@@"
HugeWaterfallTxt:
	text "Wow, it's a huge"
	line "waterfall.@@"
WaterfallCannotUseHereTxt:
	text "Can't use WATERFALL"
	line "here!@@"

TryHeadbutt:
	call IsHeadbuttTile
	jr nc, .no

	; Match CUT and SURF: if a party Pokemon knows HEADBUTT, ask
	; immediately; otherwise, only show the tree's environmental hint.
	ld d, HEADBUTT
	call HasPartyMove
	jr nz, .cannotHeadbutt

	call Text2_EnterTheText
	ld hl, WantToUseHeadbuttTxt
	call PrintTextAndYesNoChoice
	jr nz, .no2

	; Calls the HEADBUTT routine if they said Yes.
	call GetPartyMonName2
	farcall UseHeadbuttOW2
	call Text3_DrakesDeception

.yes
	xor a
	ret

.cannotHeadbutt
	; HEADBUTT has no badge requirement. If nobody knows the move,
	; keep the environmental tree hint instead of silently doing nothing.
	call Text2_EnterTheText
	ld hl, HeadbuttTreeHintTxt
	call PrintText
	call ManualTextScroll
	call Text3_DrakesDeception
	jr .no

.no2
	call Text3_DrakesDeception
.no
	ld a, 1
	and a
	ret

IsHeadbuttTile:
	ld a, [wCurMapTileset]
	and a ; OVERWORLD
	jr z, .overworld
	
	cp FOREST
	jr z, .forest
	
	cp PLATEAU
	jr z, .plateau
	
	jr .no
	
.plateau
	ld a, [wTileInFrontOfPlayer]
	cp $17
	jr z, .yes
	jr .no
	
.forest
	ld a, [wTileInFrontOfPlayer]
	cp $12
	jr z, .yes
	jr .no
	
.overworld
	ld a, [wTileInFrontOfPlayer]
	cp $50
	jr z, .yes
.no
	and a
	ret
.yes
	scf
	ret


IsSurfTile:
	callab JohtoCherrygroveWaterAhead
	ret c
	callab JohtoVioletWaterAhead
	ret c
	ld a, [wCurMapTileset]
	ld hl, WaterTilesets2
	ld de,1
	call IsInArray
	jr nc, .no

	ld a, [wCurMapTileset]
	cp SHIP_PORT
	ld a, [wTileInFrontOfPlayer]
	jr z, .ok
	cp $48 ; east shore (safari zone)
	jr z, .yes
	cp $32 ; east shore
	jr z, .yes
.ok
	cp $14 ; water
	jr z, .yes
.no
	and a
	ret
.yes
	scf
	ret

; tilesets with water
; originally contained DOJO but that tileset does not exist in Red++
; just make sure this has all tilesets you want to surf in listed
WaterTilesets2: ; Renamed from what Yenatch called it, since that had overlap errors
	db OVERWORLD
	db FOREST
	db SAFARI ; New tileset in Red++
	db GYM
	db SHIP
	db SHIP_PORT
	db CAVERN
	db FACILITY
	db PLATEAU
	db ICE_CAVERN
	db -1

IsCutTile:
	callab JohtoPilotCutTreeAhead
	ret c
	ld a, [wCurMapTileset]
	and a ; OVERWORLD
	jr z, .overworld

	cp GYM
	jr z, .gym

	jr .no

.gym
	ld a, [wTileInFrontOfPlayer]
	cp $50 ; gym cut tree
	jr z, .yes
	jr .no

.overworld ; commented out options would let you run this when talking to tall grass if restored.
	ld a, [wTileInFrontOfPlayer]
	cp $3d ; cut tree
	jr z, .yes
;	cp $52 ; grass
;	jr z, .yes
;	jr .no

.no
	and a
	ret
.yes
	scf
	ret


HasPartyMove::
; Return z (optional: in wWhichTrade) if a PartyMon has move d.
; Updates wWhichPokemon.

	push bc
	push de
	push hl

	ld a, [wPartyCount]
	and a
	jr z, .no
	ld b, a
	ld c, 0
	ld hl, wPartyMons + (wPartyMon1Moves - wPartyMon1)
.loop
	ld e, NUM_MOVES
.check_move
	ld a, [hli]
	cp d
	jr z, .yes
	dec e
	jr nz, .check_move

	ld a, wPartyMon2 - wPartyMon1 - NUM_MOVES
	add l
	ld l, a
	ld a, 0
	adc h
	ld h, a

	inc c
	ld a, c
	cp b
	jr c, .loop
	jr .no

.yes
	ld a, c
	ld [wWhichPokemon], a
	xor a ; probably redundant
	ld [wWhichTrade], a
	jr .done
.no
	ld a, 1
	and a
	ld [wWhichTrade], a
.done
	pop hl
	pop de
	pop bc
	ret


CheckRepeatFishingRodOverworld::
; Retry is deliberately short-lived: only a no-bite result leaves this set.
	ld a, [wRepeatFishingRod]
	and a
	ret z
	call CheckRepeatFishingRod
	; Do not leak the YES/NO A/B press into the rest of this overworld frame.
	xor a
	ld [hJoyHeld], a
	ld [hJoyPressed], a
	ld [hJoyReleased], a
	ret

CheckRepeatFishingRod::
; FIS-5.62.90: reuse the no-bite textbox throughout consecutive retries.
; FishingAnim/PresentFishingResultR2 already printed the result.
; Do not call DisplayTextIDInit again before asking the next question.
; The remaining A/B-to-question delay has not been confirmed resolved.
	ld a, [wRepeatFishingRod]
	and a
	jr z, .clearPseudoItem
.retry
; Consume first. A retry that also gets no bite will set it again itself.
	ld a, [wRepeatFishingRod]
	and a
	jr z, .finish
	ld b, a
	xor a
	ld [wRepeatFishingRod], a
	push bc
	ld hl, UseRodAgainText
	call PrintTextAndYesNoChoice
	jr nz, .done
	pop bc
	; Rebuild the shared item-name buffer exactly like normal Bag item use.
	ld a, b
	ld [wd11e], a
	push bc
	call GetItemName
	call CopyStringToCF4B
	pop bc
	ld a, b
	ld [wcf91], a
	ld [wPseudoItemID], a
	; The retry prompt is still on screen. Bit 7 is a temporary handoff
	; to FishingInit: do not redraw the whole overworld under that window.
	; Rod item IDs themselves never have bit 7 set.
	ld a, b
	set 7, a
	ld [wRepeatFishingRod], a
	call UseItem
	; FishingInit normally replaces the handoff with the real rod ID.
	; If the item was rejected before that point, discard the marker.
	ld a, [wRepeatFishingRod]
	bit 7, a
	jr z, .closeRetryText
	xor a
	ld [wRepeatFishingRod], a
.closeRetryText
	; Keep the text window open while the next cast is still eligible.
	; FishingInit's bit-7 handoff still suppresses a full map redraw.
	jr .retry ; consecutive misses are handled without recursive calls
.done
	pop bc
.finish
	; No, a bite, no retry or rejected cast: close exactly once.
	call Text3_DrakesDeception
.clearPseudoItem
	xor a
	ld [wPseudoItemID], a
	ret

UseRodAgainText:
	text "Use the"
	line "rod again?@@"

Text2_EnterTheText: ; Gets everything setup to let you display text properly
	call EnableAutoTextBoxDrawing
	ld a, 1 ; not 0
	ld [hSpriteIndexOrTextID], a
	farcall DisplayTextIDInit
	ret

Text3_DrakesDeception: ; Closes the text out properly to prevent glitches
	ld a,[H_LOADEDROMBANK]
	push af
	jp CloseTextDisplay
	
CanBeCutTxt:
	text "This tree can be"
	line "Cut!@@"
	
WantToCutTxt:
	text "Want to use"
	line "Cut?@@"

WaterIsCalmTxt:
	text "The water is"
	line "calm!@@"

WantToSurfTxt:
	text "Want to use"
	line "Surf?@@"

BoulderNeedsStrengthTxt:
	TX_FAR _BoulderText
	db "@"

WantToUseStrengthTxt:
	text "Want to use"
	line "Strength?@@"

CanMoveBouldersOnlyTxt:
	TX_FAR _CanMoveBouldersText
	db "@"

HeadbuttTreeHintTxt:
	text "A #mon might be"
	line "hiding in tree!@@"

WantToUseHeadbuttTxt:
	text "Want to use"
	line "Headbutt?@@"
