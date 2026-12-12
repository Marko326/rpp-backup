DisplayOptionMenu:
	xor a
	ld [wOptionsMenuPage], a ; 0 = main, 1 = music, 2 = world
	call NormalizeBGMVolumeOption
	callba NormalizeMusicStyleOption
	call .drawPage1
	xor a
	ld [wCurrentMenuItem],a
	ld [wLastMenuItem],a
	inc a
	ld [wLetterPrintingDelayFlags],a
	call SetCursorPositionsFromOptions
	; Open the options menu with the active cursor on the page selector.
	ld a,16
	ld [wTopMenuItemY],a
	ld a,1
	ld [wTopMenuItemX],a
	ld a,$01
	ld [H_AUTOBGTRANSFERENABLED],a ; enable auto background transfer
	call Delay3
.loop
	call PlaceMenuCursor
	call SetOptionsFromCursorPositions
.getJoypadStateLoop
	call JoypadLowSensitivity
	ld a,[hJoy5]
	ld b,a
	and a,A_BUTTON | B_BUTTON | START | D_RIGHT | D_LEFT | D_UP | D_DOWN ; any key besides select pressed?
	jr z,.getJoypadStateLoop
	bit 1,b ; B button pressed?
	jr nz,.exitMenu
	bit 3,b ; Start button pressed?
	jr z,.checkAButton
	; MUS-5.60.00: START on the Music Style row toggles only the Custom
	; preference for the currently selected RBY/GSC family. RND has no sub-mode.
	ld a,[wOptionsMenuPage]
	cp 1
	jr nz,.exitMenu
	ld a,[wTopMenuItemY]
	cp 13
	jr nz,.exitMenu
	callba ToggleCurrentMusicStyleCustom
	jp .loop
.checkAButton
	bit 0,b ; A button pressed?
	jr z,.checkDirectionKeys
	; The page selector is navigated with Left/Right only.
	jp .loop
.exitMenu
	ld a,SFX_PRESS_AB
	call PlaySound
	ret
.eraseOldMenuCursor
	ld [wTopMenuItemX],a
	call EraseMenuCursor
	jp .loop
.checkDirectionKeys
	ld a,[wOptionsMenuPage]
	and a
	jr z,.checkPage1DirectionKeys
	dec a
	jp z,.checkPage2DirectionKeys
	jp .checkPage3DirectionKeys

; Page 1: Text Speed, Battle Effects, Battle Style, Page.
.checkPage1DirectionKeys
	ld a,[wTopMenuItemY]
	bit 7,b ; Down pressed?
	jr nz,.downPressed
	bit 6,b ; Up pressed?
	jr nz,.upPressed
	cp a,8 ; cursor in Battle Animation section?
	jr z,.cursorInBattleAnimation
	cp a,13 ; cursor in Battle Style section?
	jr z,.cursorInBattleStyle
	cp a,16 ; cursor on Back?
	jr z,.cursorOnPage1Back
.cursorInTextSpeed
	bit 5,b ; Left pressed?
	jp nz,.pressedLeftInTextSpeed
	jp .pressedRightInTextSpeed
.downPressed
	cp a,3
	jr z,.page1SelectBattleAnimation
	cp a,8
	jr z,.page1SelectBattleStyle
	cp a,13
	jr z,.page1SelectBack
	jr .page1SelectTextSpeed
.upPressed
	cp a,3
	jr z,.page1SelectBack
	cp a,8
	jr z,.page1SelectTextSpeed
	cp a,13
	jr z,.page1SelectBattleAnimation
	jr .page1SelectBattleStyle
.page1SelectTextSpeed
	ld a,3
	ld [wTopMenuItemY],a
	ld a,[wOptionsTextSpeedCursorX]
	jr .storeOptionMenuCursorX
.page1SelectBattleAnimation
	ld a,8
	ld [wTopMenuItemY],a
	ld a,[wOptionsBattleAnimCursorX]
	jr .storeOptionMenuCursorX
.page1SelectBattleStyle
	ld a,13
	ld [wTopMenuItemY],a
	ld a,1
	jr .storeOptionMenuCursorX
.page1SelectBack
	ld a,16
	ld [wTopMenuItemY],a
	ld a,1
.storeOptionMenuCursorX
	ld [wTopMenuItemX],a
	call PlaceUnfilledArrowMenuCursor
	jp .loop
.cursorInBattleAnimation
	ld hl,wOptionsBattleAnimCursorX
	jp .toggleBinaryCursorX
.cursorInBattleStyle
	; Battle Style remains fixed to Set.
	jp .loop
.cursorOnPage1Back
	bit 4,b ; Right pressed?
	jp nz,.showPage2
	jp .loop
.pressedLeftInTextSpeed
	ld a,[wOptionsTextSpeedCursorX] ; text speed cursor X coordinate
	cp a,1
	jr z,.updateTextSpeedXCoord
	cp a,7
	jr nz,.fromSlowToMedium
	sub a,6
	jr .updateTextSpeedXCoord
.fromSlowToMedium
	sub a,7
	jr .updateTextSpeedXCoord
.pressedRightInTextSpeed
	ld a,[wOptionsTextSpeedCursorX] ; text speed cursor X coordinate
	cp a,14
	jr z,.updateTextSpeedXCoord
	cp a,7
	jr nz,.fromFastToMedium
	add a,7
	jr .updateTextSpeedXCoord
.fromFastToMedium
	add a,6
.updateTextSpeedXCoord
	ld [wOptionsTextSpeedCursorX],a ; text speed cursor X coordinate
	jp .eraseOldMenuCursor

; Page 2: Music, BGM Volume, Music Style, and Page.
; Music and BGM Volume are intentionally independent. BGM Volume 0 uses the
; same effective mute path as Music Off without changing the Music option bit.
.checkPage2DirectionKeys
	ld a,[wTopMenuItemY]
	bit 7,b ; Down pressed?
	jp nz,.page2DownPressed
	bit 6,b ; Up pressed?
	jp nz,.page2UpPressed
	cp 16 ; cursor on Page?
	jp z,.cursorOnPage2Back
	cp 13 ; cursor on Music Style?
	jp z,.cursorInMusicStyle
	cp 8 ; cursor on BGM Volume?
	jp z,.cursorInBGMVolume
.cursorInMusic
	ld hl,wOptionsMusicCursorX
.toggleBinaryCursorX
	ld a,[hl]
	xor a,$0b ; toggle between 1 and 10
	ld [hl],a
	jp .eraseOldMenuCursor

.cursorInBGMVolume
	call GetBGMVolumeOptionLevel
	bit 5,b ; Left pressed?
	jr z,.increaseBGMVolume
	and a
	jr z,.bgmVolumeUnchanged
	dec a
	jr .storeBGMVolume
.increaseBGMVolume
	cp 10
	jr z,.bgmVolumeUnchanged
	inc a
.storeBGMVolume
	add $a0
	ld [wBGMVolume],a
	call DrawBGMVolumeValue
.bgmVolumeUnchanged
	jp .loop

.cursorInMusicStyle
	call GetMusicStyleOptionValue ; A = base family only (RBY/GSC/RND)
	bit 5,b ; Left pressed?
	jr z,.nextMusicStyle
	and a
	jr nz,.previousMusicStyle
	ld a,MUSIC_STYLE_BASE_COUNT
.previousMusicStyle
	dec a
	jr .storeMusicStyleBase
.nextMusicStyle
	inc a
	cp MUSIC_STYLE_BASE_COUNT
	jr c,.storeMusicStyleBase
	xor a
.storeMusicStyleBase
	ld e,a
	; Keep the nearly-full fixed Options bank small: packed-state update, signature
	; write, and live preview all live in the movable Music Style section.
	callba SetMusicStyleBaseAndPreview
	call GetMusicStyleOptionCursorX
	jp .eraseOldMenuCursor

.page2DownPressed
	cp 3
	jr z,.page2SelectBGMVolume
	cp 8
	jr z,.page2SelectMusicStyle
	cp 13
	jr z,.page2SelectBack
	jr .page2SelectMusic
.page2UpPressed
	cp 3
	jr z,.page2SelectBack
	cp 8
	jr z,.page2SelectMusic
	cp 13
	jr z,.page2SelectBGMVolume
	jr .page2SelectMusicStyle
.page2SelectMusic
	ld a,3
	ld [wTopMenuItemY],a
	ld a,[wOptionsMusicCursorX]
	jp .storeOptionMenuCursorX
.page2SelectBGMVolume
	ld a,8
	ld [wTopMenuItemY],a
	ld a,1
	jp .storeOptionMenuCursorX
.page2SelectMusicStyle
	ld a,13
	ld [wTopMenuItemY],a
	call GetMusicStyleOptionCursorX
	jp .storeOptionMenuCursorX
.page2SelectBack
	ld a,16
	ld [wTopMenuItemY],a
	ld a,1
	jp .storeOptionMenuCursorX
.cursorOnPage2Back
	bit 5,b ; Left pressed?
	jp nz,.showPage1
	bit 4,b ; Right pressed?
	jp nz,.showPage3
	jp .loop

; Page 3: World, Bike Song, Page. Bike Song changes sound only, not bike state.
.checkPage3DirectionKeys
	ld a,[wTopMenuItemY]
	bit 7,b ; Down pressed?
	jr nz,.page3DownPressed
	bit 6,b ; Up pressed?
	jr nz,.page3UpPressed
	cp 16
	jp z,.cursorOnPage3Back ; the new middle row makes this branch too far for JR
	cp 8
	jr z,.cursorInBikeSong
.cursorInWorld
	ld hl,wOptions
	bit 5,b ; Left = Normal, Right = Snowy
	jr z,.setSnowyWorld
	res 4,[hl]
	ld a,1
	jp .eraseOldMenuCursor
.setSnowyWorld
	set 4,[hl]
	ld a,10
	jp .eraseOldMenuCursor
.cursorInBikeSong
	; One persisted bit of the existing Music Style byte; old saves default On.
	ld hl,wMusicStyle
	bit 5,b ; Left = On, Right = Off
	jr z,.bikeSongOff
	res MUSIC_STYLE_BIKE_SONG_OFF_BIT,[hl]
	jr .bikeSongChanged
.bikeSongOff
	set MUSIC_STYLE_BIKE_SONG_OFF_BIT,[hl]
.bikeSongChanged
	callba StoreMusicStyleSignature
	call PlayDefaultMusic ; live preview if already riding
	call GetBikeSongOptionCursorX
	jp .eraseOldMenuCursor
.page3DownPressed
	cp 3
	jr z,.page3SelectBikeSong
	cp 8
	jr z,.page3SelectBack
	jr .page3SelectWorld
.page3UpPressed
	cp 3
	jr z,.page3SelectBack
	cp 8
	jr z,.page3SelectWorld
	jr .page3SelectBikeSong
.page3SelectWorld
	ld a,3
	ld [wTopMenuItemY],a
	call GetWorldOptionCursorX
	jp .storeOptionMenuCursorX
.page3SelectBikeSong
	ld a,8
	ld [wTopMenuItemY],a
	call GetBikeSongOptionCursorX
	jp .storeOptionMenuCursorX
.page3SelectBack
	ld a,16
	ld [wTopMenuItemY],a
	ld a,1
	jp .storeOptionMenuCursorX
.cursorOnPage3Back
	bit 5,b ; Left pressed?
	jp nz,.showPage2
	jp .loop

.showPage2
	ld a,1
	ld [wOptionsMenuPage],a
	; Build the next page completely in wTileMap before transferring it to VRAM.
	; ClearScreen waits for three frames, so leaving auto-transfer enabled here
	; would briefly display the cleared tilemap and make the page flash.
	xor a
	ld [H_AUTOBGTRANSFERENABLED],a
	call ClearScreen
	call .drawPage2
	call .placePage2Arrows
	jp .finishPageSwitch

.showPage3
	ld a,2
	ld [wOptionsMenuPage],a
	xor a
	ld [H_AUTOBGTRANSFERENABLED],a
	call ClearScreen
	call .drawPage3
	call .placePage3Arrows
	jp .finishPageSwitch

.showPage1
	xor a
	ld [wOptionsMenuPage],a
	; Keep the old page visible until the new page is fully drawn.
	ld [H_AUTOBGTRANSFERENABLED],a
	call ClearScreen
	call .drawPage1
	call SetCursorPositionsFromOptions
.finishPageSwitch
	; Always enter a different options page with the active cursor on Page.
	ld a,16
	ld [wTopMenuItemY],a
	ld a,1
	ld [wTopMenuItemX],a
	ld a,1
	ld [H_AUTOBGTRANSFERENABLED],a
	call Delay3
	jp .loop

.drawPageFrame
	coord hl, 0, 0
	ld b,3
	ld c,18
	call TextBoxBorder
	coord hl, 0, 5
	ld b,3
	ld c,18
	call TextBoxBorder
	coord hl, 0, 10
	ld b,3
	ld c,18
	jp TextBoxBorder

.drawPage1
	call .drawPageFrame
	coord hl, 1, 1
	ld de,TextSpeedOptionText
	call PlaceString
	coord hl, 1, 6
	ld de,BattleAnimationOptionText
	call PlaceString
	coord hl, 1, 11
	ld de,BattleStyleOptionText
	call PlaceString
	; Keep the build version visible in-game without consuming the spare bottom row.
	; The Battle Style value occupies x=2-4, so x=6 leaves one blank column
	; and leaves enough room for the shared build-version string inside the frame.
	coord hl, 6, 13
	ld de,GameVersionText
	call PlaceString
	ld de,OptionMenuPage1Text
	jp .drawPageSelector

.drawPage2
	call .drawPageFrame
	coord hl, 1, 1
	ld de,MusicOptionText
	call PlaceString
	coord hl, 1, 6
	ld de,BGMVolumeOptionText
	call PlaceString
	call DrawBGMVolumeValue
	coord hl, 1, 11
	ld de,MusicStyleOptionText
	call PlaceString
	callba DrawMusicStyleCustomMarkers
	ld de,OptionMenuPage2Text
	jp .drawPageSelector

.drawPage3
	; MUS-5.60.00: World moved intact from Page 2 to the first row of Page 3.
	; Keep the normal three-row frame so the remaining two rows stay available for later options.
	call .drawPageFrame
	coord hl,1,1
	ld de,WorldOptionText
	call PlaceString
	coord hl,1,6
	ld de,BikeSongOptionText
	call PlaceString
	ld de,OptionMenuPage3Text
	jp .drawPageSelector

.drawPageSelector
	push de
	coord hl, 2, 16
	ld de,OptionMenuPageText
	call PlaceString
	pop de
	coord hl, 16, 16
	jp PlaceString

.placePage2Arrows
	coord hl,0,3
	ld a,[wOptionsMusicCursorX]
	ld e,a
	ld d,0
	add hl,de
	ld [hl],$ec
	coord hl,1,8
	ld [hl],$ec
	coord hl,0,13
	call GetMusicStyleOptionCursorX
	ld e,a
	ld d,0
	add hl,de
	ld [hl],$ec
	coord hl,1,16
	ld [hl],$ec
	ret

.placePage3Arrows
	coord hl,0,3
	call GetWorldOptionCursorX
	ld e,a
	ld d,0
	add hl,de
	ld [hl],$ec
	coord hl,0,8
	call GetBikeSongOptionCursorX
	ld e,a
	ld d,0
	add hl,de
	ld [hl],$ec
	coord hl,1,16
	ld [hl],$ec
	ret

TextSpeedOptionText:
	db   "Text Speed:"
	next " Fast  Normal Slow@"

BattleAnimationOptionText:
	db   "Battle Effects:"
	next " On       Off@"

BattleStyleOptionText:
	db   "Battle Style:"
	next " Set@"

MusicOptionText:
	db   "Music:"
	next " On       Off@"

BGMVolumeOptionText:
	db "Music Volume:@"

MusicStyleOptionText:
	db   "Music Style:"
	; x1/x8/x15 are the three cursor cells. x5/x12 are dynamic C markers.
	next " RBY    GSC    RND@"

WorldOptionText:
	db   "World:"
	next " Normal   Snowy@"

BikeSongOptionText:
	db   "Bike Song:"
	next " On       Off@"

OptionMenuPageText:
	db "Page@"

OptionMenuPage1Text:
	db "1/3@"

OptionMenuPage2Text:
	db "2/3@"

OptionMenuPage3Text:
	db "3/3@"

NormalizeBGMVolumeOption:
; $a0-$aa encode 0-10. Anything else is legacy data from the old unused d366
; byte and becomes the default level 10.
	ld a,[wBGMVolume]
	cp $a0
	jr c,.setDefault
	cp $ab
	ret c
.setDefault
	ld a,$aa
	ld [wBGMVolume],a
	ret

GetBGMVolumeOptionLevel:
	ld a,[wBGMVolume]
	cp $a0
	jr c,.defaultLevel
	cp $ab
	jr nc,.defaultLevel
	sub $a0
	ret
.defaultLevel
	ld a,10
	ret

DrawBGMVolumeValue:
; Draw a right-aligned two-character value in the second Page 2 box.
	call GetBGMVolumeOptionLevel
	coord hl, 2, 8
	cp 10
	jr z,.drawTen
	ld [hl]," "
	inc hl
	add "0"
	ld [hl],a
	ret
.drawTen
	ld a,"1"
	ld [hli],a
	ld a,"0"
	ld [hl],a
	ret

GetMusicStyleOptionValue:
; Return only the selected main family. NormalizeMusicStyleOption has already
; migrated/validated the packed byte before the page is shown.
	ld a,[wMusicStyle]
	and MUSIC_STYLE_BASE_MASK
	ret

GetMusicStyleOptionCursorX:
	call GetMusicStyleOptionValue
	and a
	jr z,.rby
	cp MUSIC_STYLE_GSC
	jr z,.gsc
	ld a,15 ; RND
	ret
.rby
	ld a,1
	ret
.gsc
	ld a,8
	ret

GetBikeSongOptionCursorX:
	ld a,[wMusicStyle]
	bit MUSIC_STYLE_BIKE_SONG_OFF_BIT,a
	ld a,1 ; On
	ret z
	ld a,10 ; Off
	ret

GetWorldOptionCursorX:
	ld a,[wOptions]
	bit 4,a
	ld a,1 ; Normal
	ret z
	ld a,10 ; Snowy
	ret

; sets the options variable according to the current placement of the menu cursors in the options menu
SetOptionsFromCursorPositions:
	ld hl,TextSpeedOptionData
	ld a,[wOptionsTextSpeedCursorX] ; text speed cursor X coordinate
	ld c,a
.loop
	ld a,[hli]
	cp c
	jr z,.textSpeedMatchFound
	inc hl
	jr .loop
.textSpeedMatchFound
	ld a,[hl]
	ld d,a
	ld a,[wOptionsBattleAnimCursorX] ; battle animation cursor X coordinate
	dec a
	jr z,.battleAnimationOn
.battleAnimationOff
	set 7,d
	jr .setBattleStyle
.battleAnimationOn
	res 7,d
.setBattleStyle
	; Battle Style is displayed as Set and remains fixed to Set.
	set 6,d
	ld a,[wOptionsMusicCursorX]
	dec a
	jr z,.musicOn
.musicOff
	set 5,d
	jr .setWorldAppearance
.musicOn
	res 5,d
.setWorldAppearance
	; World 在 Page 3 直接修改 wOptions bit 4；这里保留当前值。
	ld a,[wOptions]
	bit 4,a
	jr z,.worldNormal
	set 4,d
	jr .storeOptions
.worldNormal
	res 4,d
.storeOptions
	ld a,d
	ld [wOptions],a
	ld a,1
	ld [wLetterPrintingDelayFlags],a ; Fast=1(整句瞬出)，其余=0(逐字)
	ret

; reads the options variable and places menu cursors in the correct positions within the options menu
SetCursorPositionsFromOptions:
	ld hl,TextSpeedOptionData + 1
	ld a,[wOptions]
	and a,$0f
	ld c,a
	ld de,2
	call IsInArray
	dec hl
	ld a,[hl]
	ld [wOptionsTextSpeedCursorX],a ; text speed cursor X coordinate
	coord hl, 0, 3
	call .placeUnfilledRightArrow

	ld a,[wOptions]
	bit 7,a
	ld a,1 ; On
	jr z,.storeBattleAnimationCursorX
	ld a,10 ; Off
.storeBattleAnimationCursorX
	ld [wOptionsBattleAnimCursorX],a ; battle animation cursor X coordinate
	coord hl, 0, 8
	call .placeUnfilledRightArrow

	; Battle Style is fixed to Set and does not need a cursor variable.
	coord hl, 1, 13
	ld [hl],$ec

	ld a,[wOptions]
	bit 5,a
	ld a,1 ; On
	jr z,.storeMusicCursorX
	ld a,10 ; Off
.storeMusicCursorX
	ld [wOptionsMusicCursorX],a ; music cursor X coordinate

; cursor in front of Back
	coord hl, 1, 16
	ld [hl],$ec
	ret
.placeUnfilledRightArrow
	ld e,a
	ld d,0
	add hl,de
	ld [hl],$ec ; unfilled right arrow menu cursor
	ret

; table that indicates how the 3 text speed options affect frame delays
; Format:
; 00: X coordinate of menu cursor
; 01: delay after printing a letter (in frames)
TextSpeedOptionData:
	db 14,3 ; Slow  -> 3 帧，原 Normal
	db  7,1 ; Normal-> 1 帧，原 Fast
	db  1,0 ; Fast  -> 0 帧（配合标志=1，整句瞬出）
	db 7 ; default X coordinate (Medium)
	db $ff ; terminator

SECTION "Runtime Options World Diff Helpers", ROMX, BANK[$35]
OptionsLoadWorldTilesetDiffVBlank::
; Keep these routines in bank $35 with the Snowy patch tables read via HL.
; 只传 Normal/Snowy 真正不同的 tiles，不重传完整 $600 bytes tileset。
; 这样既避免关闭 LCD 的白闪，也缩短 World 切换时等待的 VBlank 数量。
	ld a,[wCurMapTileset]
	cp OVERWORLD
	ld hl,SnowOverworldGfxPatchTable
	jr z,.gotTable
	cp FOREST
	ld hl,SnowForestGfxPatchTable
	jr z,.gotTable
	cp SAFARI
	ld hl,SnowSafariGfxPatchTable
	jr z,.gotTable
	cp PLATEAU
	ld hl,SnowPlateauGfxPatchTable
	ret nz
.gotTable
	ld a,[wOptions]
	and 1 << 4
	ld [wBuffer + 2],a ; 0 = Normal, non-zero = Snowy
.loop
	ld a,[hli]
	cp $ff
	ret z
	ld [wBuffer],a ; tile ID
	ld a,[hli]
	ld [wBuffer + 1],a ; tile count
	ld a,[hli]
	ld e,a
	ld a,[hli]
	ld d,a ; Snowy source pointer
	push hl

	ld a,[wBuffer + 2]
	and a
	jr nz,.snowSource
	; 切回 Normal 时，用同一组差分范围从普通 tileset 取原图块。
	ld a,[wTilesetGfxPtr]
	ld e,a
	ld a,[wTilesetGfxPtr + 1]
	ld d,a
	ld a,[wBuffer]
	ld l,a
	ld h,0
	add hl,hl
	add hl,hl
	add hl,hl
	add hl,hl
	add hl,de
	ld d,h
	ld e,l
	ld a,[wTilesetBank]
	ld b,a
	jr .haveSource
.snowSource
	ld b,BANK(SnowOverworldGfxPatchTable)
.haveSource

	; destination = vTileset + tile ID * $10
	ld a,[wBuffer]
	and $0f
	swap a
	ld l,a
	ld a,[wBuffer]
	swap a
	and $0f
	add $90 ; HIGH(vTileset)
	ld h,a
	ld a,[wBuffer + 1]
	ld c,a
	call CopyVideoData
	pop hl
	jr .loop

OptionsLoadWorldTextBoxDiffVBlank::
; TextBoxGraphics 中只有 0-2、4-7 号 tiles 在 Snowy 版本不同。
; 只恢复这 7 个共享屋顶 tiles，避免为了切 World 重传整套文本框图块。
	ld a,[wOptions]
	bit 4,a
	jr z,.normalTextBox
	ld de,SnowTextBoxTiles0
	ld hl,vChars2 + $600
	lb bc,BANK(SnowTextBoxTiles0),3
	call CopyVideoData
	ld de,SnowTextBoxTiles4
	ld hl,vChars2 + $640
	lb bc,BANK(SnowTextBoxTiles4),4
	jp CopyVideoData
.normalTextBox
	ld de,TextBoxGraphics
	ld hl,vChars2 + $600
	lb bc,BANK(TextBoxGraphics),3
	call CopyVideoData
	ld de,TextBoxGraphics + $40
	ld hl,vChars2 + $640
	lb bc,BANK(TextBoxGraphics),4
	jp CopyVideoData

SECTION "Music Style Resolver", ROMX
SetMusicStyleBaseAndPreview:
; INPUT: E = RBY/GSC/RND base. Preserve both independent Custom preference bits.
	ld a,[wMusicStyle]
	and a,$fc
	or e
	ld [wMusicStyle],a
	call StoreMusicStyleSignature
	jp PlayDefaultMusic

ToggleCurrentMusicStyleCustom:
; START affects only the selected family. RBYC and GSCC are remembered
; independently; RND deliberately ignores START and never consumes either bit.
	ld a,[wMusicStyle]
	ld b,a
	and MUSIC_STYLE_BASE_MASK
	jr z,.toggleRBY
	cp MUSIC_STYLE_GSC
	ret nz
	ld a,b
	xor 1 << MUSIC_STYLE_GSC_CUSTOM_BIT
	jr .store
.toggleRBY
	ld a,b
	xor 1 << MUSIC_STYLE_RBY_CUSTOM_BIT
.store
	ld [wMusicStyle],a
	call StoreMusicStyleSignature
	call DrawMusicStyleCustomMarkers
	jp PlayDefaultMusic

DrawMusicStyleCustomMarkers:
; The static row owns RBY/GSC/RND. Only x5/x12 change between blank and C.
	coord hl,5,13
	ld a,[wMusicStyle]
	bit MUSIC_STYLE_RBY_CUSTOM_BIT,a
	ld a," "
	jr z,.drawRBY
	ld a,"C"
.drawRBY
	ld [hl],a
	coord hl,12,13
	ld a,[wMusicStyle]
	bit MUSIC_STYLE_GSC_CUSTOM_BIT,a
	ld a," "
	jr z,.drawGSC
	ld a,"C"
.drawGSC
	ld [hl],a
	ret

StoreMusicStyleSignature:
	ld a,MUSIC_STYLE_MAGIC0
	ld [wMusicStyleMagic0],a
	ld a,MUSIC_STYLE_MAGIC1
	ld [wMusicStyleMagic1],a
	ret

ReadMusicStyleState:
; MUS-5.60.00: return the packed runtime state in A. The previous three-value
; "MS" format is accepted in-place so old saves work before Options is opened:
; 0=RBY, 1=GSC, 2=old CSTM -> RBYC. Invalid/pre-feature data becomes RBY.
	ld a,[wMusicStyleMagic0]
	cp MUSIC_STYLE_MAGIC0
	jr nz,.rby
	ld a,[wMusicStyleMagic1]
	cp MUSIC_STYLE_MAGIC1
	jr z,.packed
	cp MUSIC_STYLE_LEGACY_MAGIC1
	jr nz,.rby
	ld a,[wMusicStyle]
	cp MUSIC_STYLE_LEGACY_CSTM
	jr z,.legacyCustom
	cp MUSIC_STYLE_LEGACY_CSTM
	ret c ; legacy 0=RBY / 1=GSC keep the same base values
	jr .rby
.legacyCustom
	ld a,1 << MUSIC_STYLE_RBY_CUSTOM_BIT ; old CSTM = RBY family + Custom
	ret
.packed
	ld a,[wMusicStyle]
	ld b,a
	and %11100000 ; accept Bike Song off in packed saves
	jr nz,.rby
	ld a,b
	and MUSIC_STYLE_BASE_MASK
	cp MUSIC_STYLE_BASE_COUNT
	jr nc,.rby
	ld a,b
	ret
.rby
	xor a
	ret

NormalizeMusicStyleOption:
; Rewrite any accepted legacy value into the packed independent-CSTM format.
	call ReadMusicStyleState
	ld [wMusicStyle],a
	ld a,MUSIC_STYLE_MAGIC0
	ld [wMusicStyleMagic0],a
	ld a,MUSIC_STYLE_MAGIC1
	ld [wMusicStyleMagic1],a
	ret

ResolveMusicStyle::
; DE is the requested Music ID. Only legacy IDs 1..48 are style candidates;
; GB Player direct-select IDs and stop ID 0 pass through unchanged.
;
; RBY  : original RBY only.
; RBYC : CSTM counterpart when present, otherwise RBY.
; GSC  : GSC counterpart when present, otherwise RBY.
; GSCC : CSTM first, then GSC, then RBY.
; RND  : independent of both Custom flags; choose uniformly from RBY, primary
;        counterparts, and any extra scene-compatible candidates in the RND pool.
	ld a,d
	and a
	ret nz
	ld a,e
	and a
	ret z
	cp MUSIC_LAKE_OF_RAGE + 1
	ret nc
	call ReadMusicStyleState
	ld b,a
	; PAL241: a Gold scene can share the RBY song ID of another town.
	; Apply per-scene GSC mapping only to the currently requested map BGM.
	; Bike Song Off still uses the map's walking BGM when riding.
	ld a, [wWalkBikeSurfState]
	and a
	jr z, .checkJohtoMapSong
	cp 1
	jp nz, .legacyStyle
	bit MUSIC_STYLE_BIKE_SONG_OFF_BIT, b
	jp z, .legacyStyle
.checkJohtoMapSong
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jp nz, .legacyStyle
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jp nz, .legacyStyle
	ld a, [wMapMusicSoundID]
	cp e
	jp nz, .legacyStyle
	call LookupJohtoMapGSCMusic
	and a
	jp z, .legacyStyle
	ld c, a ; Gold scene counterpart, not generic RBY song mapping
	ld a, b
	and MUSIC_STYLE_BASE_MASK
	cp MUSIC_STYLE_GSC
	jr z, .johtoGSC
	cp MUSIC_STYLE_RND
	jr z, .johtoRND
	jp .legacyStyle ; MUS-242: RBY/RBY+C share existing base-style path
.johtoGSC
	bit MUSIC_STYLE_GSC_CUSTOM_BIT, b
	jr z, .johtoUseGSC
	ld hl, MusicStyleCSTMMap
	call LookupMusicStyleMap
	and a
	jr z, .johtoUseGSC
	ld e, a
	ret
.johtoUseGSC
	ld e, c
	ret
.johtoRND
	; RND rolls only at normal song-start time, and only within this
	; map's RBY / Gold / optional custom counterparts.
	ld hl, MusicStyleCSTMMap
	call LookupMusicStyleMap
	and a
	jr z, .johtoRNDTwice
	ld b, a
.johtoRNDThree
	call Random
	and 3
	cp 3
	jr z, .johtoRNDThree
	and a
	ret z
	cp 1
	jr z, .johtoUseGSC
	ld e, b
	ret
.johtoRNDTwice
	call Random
	and 1
	ret z
	jr .johtoUseGSC
.legacyStyle
	ld a, b
	and MUSIC_STYLE_BASE_MASK
	cp MUSIC_STYLE_RND
	jr z,.random
	cp MUSIC_STYLE_GSC
	jr z,.gsc

	; RBY family. Custom is an independent preference bit remembered only here.
	bit MUSIC_STYLE_RBY_CUSTOM_BIT,b
	ret z
	ld hl,MusicStyleCSTMMap
	call LookupMusicStyleMap
	and a
	ret z
	ld e,a
	ret

.gsc
	; GSCC prefers a real CSTM counterpart, then falls back through GSC to RBY.
	bit MUSIC_STYLE_GSC_CUSTOM_BIT,b
	jr z,.gscOnly
	ld hl,MusicStyleCSTMMap
	call LookupMusicStyleMap
	and a
	jr nz,.replace
.gscOnly
	ld hl,MusicStyleGSCMap
	call LookupMusicStyleMap
	and a
	ret z
.replace
	ld e,a
	ret

.random
	; MUS-5.60.00: RND keeps the normal GSC/CSTM counterparts, then appends
	; any additional scene-compatible songs from MusicStyleRandomExtraMap.
	; RBY is always candidate 0. Pools are capped at eight total candidates,
	; so Random & 7 + rejection gives every available song equal probability.
	ld hl,MusicStyleGSCMap
	call LookupMusicStyleMap
	ld b,a ; primary GSC counterpart, or 0
	ld hl,MusicStyleCSTMMap
	call LookupMusicStyleMap
	ld c,a ; primary CSTM counterpart, or 0
	ld hl,MusicStyleRandomExtraMap
	call LookupMusicStyleRandomExtras
	ld d,a ; additional candidate count
	ld a,b
	and a
	jr z,.randomNoGSC
	inc d
.randomNoGSC
	ld a,c
	and a
	jr z,.randomNoCSTM
	inc d
.randomNoCSTM
	inc d ; original RBY request is always one candidate

.randomPick
	call Random
	and 7
	cp d
	jr nc,.randomPick
	and a
	jr z,.randomKeepRBY
	dec a
	ld d,a ; zero-based index among non-RBY candidates

	ld a,b
	and a
	jr z,.randomSkipGSC
	ld a,d
	and a
	jr z,.randomPickGSC
	dec d
.randomSkipGSC
	ld a,c
	and a
	jr z,.randomSkipCSTM
	ld a,d
	and a
	jr z,.randomPickCSTM
	dec d
.randomSkipCSTM
	; HL still points at the first extra candidate returned by the table lookup.
.randomExtraLoop
	ld a,d
	and a
	jr z,.randomPickExtra
	inc hl
	dec d
	jr .randomExtraLoop
.randomPickExtra
	ld e,[hl]
	jr .randomFinish
.randomPickCSTM
	ld e,c
	jr .randomFinish
.randomPickGSC
	ld e,b
	jr .randomFinish
.randomKeepRBY
	; E still contains the original RBY Music ID.
.randomFinish
	xor a
	ld d,a
	ret

LookupMusicStyleMap:
; INPUT: HL = pair table, E = legacy RBY ID. OUTPUT: A = mapped ID or 0.
.loop
	ld a,[hli]
	and a
	ret z
	cp e
	jr z,.found
	inc hl
	jr .loop
.found
	ld a,[hl]
	ret

LookupMusicStyleRandomExtras:
; MUS-5.60.00 table format: source ID, extra-count, extra Music IDs...; 0 ends.
; INPUT: HL = table, E = legacy RBY ID. OUTPUT: A = count, HL = first extra.
.loop
	ld a,[hli]
	and a
	ret z
	cp e
	jr z,.found
	ld a,[hli]
	ld d,a
.skip
	inc hl
	dec d
	jr nz,.skip
	jr .loop
.found
	ld a,[hli]
	ret

; Gold scene lookup for the *eight active* PAL241 native maps, not the old
; NPC branch mapconst numbers (which are NOT the shared $FC runtime identity).
; E=RBY song request; B=packed style. Output A=GSC counterpart or 0.
; Preserve B and E. `GetJohtoActiveSlot` returns compact slot through E.
LookupJohtoMapGSCMusic:
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz, .unresolved
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz, .unresolved
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID
    jp z, .southParkGate
    cp JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID
    jp z, .eastParkGate
    cp JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID
    jp z, .route35GoldenrodGate
    cp JOHTO_ILEX_AZALEA_GATE_LOCAL_ID
    jp z, .southForestGate
    cp JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID
    jp z, .northForestGate
    cp JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID
    jp z, .route38GateMusic
    cp JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID
    jp z, .route42GateMusic
    cp JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID
    jp z, .route43MahoganyGateMusic
    cp JOHTO_ROUTE_43_GATE_LOCAL_ID
    jp z, .route43GateMusic
    cp JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID
    jp z, .route2946GateMusic
    cp JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID
    jp z, .violetGate
    cp JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID
    jr z, .southGate
    cp JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID
    jp nz, .activeSlot
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ROUTE_36_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_RUINS_OF_ALPH_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.southGate
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ROUTE_32_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_RUINS_OF_ALPH_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.violetGate
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ROUTE_31_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_VIOLET_CITY_LOCAL_ID
    jp nz, .gateDefault
    jp .activeSlot
.route38GateMusic
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_38_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.route42GateMusic
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_42_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.route43MahoganyGateMusic
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_MAHOGANY_TOWN_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_43_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.route43GateMusic
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ROUTE_43_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.route2946GateMusic
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ROUTE_46_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_29_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.route35GoldenrodGate
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_GOLDENROD_CITY_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_35_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.southForestGate
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_AZALEA_TOWN_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ILEX_FOREST_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.northForestGate
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_ILEX_FOREST_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_34_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.southParkGate
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_NATIONAL_PARK_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_35_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.eastParkGate
    ld a, [wJohtoGateMusicSourceLocalID]
    cp JOHTO_NATIONAL_PARK_LOCAL_ID
    jp z, .activeSlot
    cp JOHTO_ROUTE_36_LOCAL_ID
    jp z, .activeSlot
    jp .gateDefault
.gateDefault
    ; Continue inside a gate has no reliable arrival-source WRAM yet.
    ; Use the gate's Gold default scene in that case, never a stale source.
    ld a, [wCurLocalMapID]
.activeSlot
    ; For a gate, A is the validated *source* stable ID, not gate ID.
    ; No scene change means the existing GSC/RND song keeps its cursor.
    push bc
    push de
    ld e, a
    callab GetJohtoActiveSlot
    ld a, e
    cp JOHTO_INVALID_ACTIVE_SLOT
    jr z, .popUnresolved
    callab JohtoActiveGSCMusicLookup397A
    ld a, e
    pop de
    pop bc
    ret
.popUnresolved
    pop de
    pop bc
.unresolved
    xor a
    ret

PUSHS
SECTION "Johto active GSC music roster 397A", ROMX, BANK[$66]
JohtoActiveGSCMusicLookup397A::
    ld c, e
    ld b, 0
    ld hl, JohtoActiveGSCMusic
    add hl, bc
    ld e, [hl]
    ret
JohtoActiveGSCMusic::
	; Slot order from data/johto_stable_id_slots.asm, NOT stable ID order.
	db MUSIC_GBP_GSC_NEW_BARK_TOWN   ; slot 0: ID 0 NewBark
	db MUSIC_GBP_GSC_ROUTE29         ; slot 1: ID 1 Route29
	db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot 2: ID 2 Cherrygrove
	db MUSIC_GBP_GSC_ROUTE30         ; slot 3: ID 3 Route30
	db MUSIC_GBP_GSC_ROUTE30         ; slot 4: ID 4 Route31 (Gold MUSIC_ROUTE_30)
	db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot 5: ID125 GuideGentsHouse
	db MUSIC_GBP_GSC_VIOLET_CITY     ; slot 6: ID 5 VioletCity
	db MUSIC_GBP_GSC_ROUTE30         ; slot 7: ID6 Violet Gate fallback only
	db MUSIC_GBP_GSC_ROUTE30         ; slot 8: ID 7 Route32, Gold MUSIC_ROUTE_30
	db MUSIC_GBP_GSC_ROUTE30         ; slot 9: ID102 South Gate fallback only
    db MUSIC_GBP_GSC_ROUTE30         ; slot10: ID20 Ruins outside (temporary scene)
    db MUSIC_GBP_GSC_ROUTE36         ; slot11: ID19 North Gate fallback only
    db MUSIC_GBP_GSC_ROUTE36         ; slot12: ID16 Route36
    db MUSIC_GBP_GSC_UNION_CAVE      ; slot13: ID 8 Union Cave 1F (Gold MUSIC_UNION_CAVE)
    db MUSIC_GBP_GSC_ROUTE30          ; slot14: Route33 Gold Route30 music
    db MUSIC_GBP_GSC_AZALEA_TOWN
    db MUSIC_GBP_GSC_ROUTE30 ; South gate neutral fallback
    db MUSIC_GBP_GSC_UNION_CAVE
    db MUSIC_GBP_GSC_ROUTE36 ; North gate neutral fallback
    db MUSIC_GBP_GSC_ROUTE36 ; Route34
    db MUSIC_GBP_GSC_GOLDENROD_CITY
    db MUSIC_GBP_GSC_ROUTE36 ; slot 21: Route35GoldenrodGate default
    db MUSIC_GBP_GSC_ROUTE36 ; slot 22: Route35
    db MUSIC_GBP_GSC_NATIONAL_PARK ; slot23 Park (GSC scene fallback)
    db MUSIC_GBP_GSC_ROUTE36 ; slot24 South Park gate, source overrides
    db MUSIC_GBP_GSC_ROUTE36 ; slot25 East Park gate, source overrides
    db MUSIC_GBP_GSC_ROUTE37 ; slot 26 Route37
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot 27 Ecruteak City
    db MUSIC_GBP_GSC_ROUTE37 ; slot28 Route38/Ecruteak gate, source override
    db MUSIC_GBP_GSC_ROUTE37 ; slot29 Route38
    db MUSIC_GBP_GSC_ROUTE37 ; slot30 Route39
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot31 Olivine City
    db MUSIC_GBP_GSC_ROUTE36 ; slot32 Route40
    db MUSIC_GBP_GSC_ROUTE36 ; slot33 Route41
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot34 Cianwood City
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot35 Route42 Ecruteak Gate, source overrides
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot36 Route42, original Gold music
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot37 Mahogany Town, original Gold music
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot38 north gate, source overrides
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot39 Route43, original Gold GSC song
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot40 Route43Gate, neutral source-music fallback
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot41 Lake of Rage, original Gold GSC song
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot42 Route44, original Gold GSC song
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot43 Blackthorn City, existing city tune placeholder (Gold Blackthorn song unavailable)
    db MUSIC_GBP_GSC_ROUTE36 ; slot44 Route45
    db MUSIC_GBP_GSC_ROUTE36 ; slot45 Route46
    db MUSIC_GBP_GSC_ROUTE29 ; slot46 Route29/46 Gate
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot47 interior center tune
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot48 Route32 Center (no Fly destination)
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot49 Azalea Center (existing town Fly only)
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot50 Violet Center
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot51 Goldenrod Center
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot52 Ecruteak Center
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot53 Olivine Center
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot54 Cianwood Center
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot55 Mahogany Center
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot56 Blackthorn Center
    db MUSIC_GBP_GSC_UNION_CAVE ; slot57 Union Cave B1F
    db MUSIC_GBP_GSC_UNION_CAVE ; slot58 Union Cave B2F
    db MUSIC_GBP_GSC_DARK_CAVE ; slot59 Slowpoke Well B1F (Gold MUSIC_DARK_CAVE)
    db MUSIC_GBP_GSC_DARK_CAVE ; slot60 Slowpoke Well B2F (Gold MUSIC_DARK_CAVE)
    db MUSIC_GBP_GSC_BURNED_TOWER ; slot61 Burned Tower 1F (Gold MUSIC_BURNED_TOWER)
    db MUSIC_GBP_GSC_BURNED_TOWER ; slot62 Burned Tower B1F (Gold MUSIC_BURNED_TOWER)
    db MUSIC_GBP_GSC_DARK_CAVE ; slot63 Dark Cave Violet entrance, Gold MUSIC_DARK_CAVE
    db MUSIC_GBP_GSC_DARK_CAVE ; slot64 Dark Cave Blackthorn entrance, same Gold MUSIC_DARK_CAVE
    db MUSIC_GBP_GSC_UNION_CAVE ; slot65 Ice Path 1F, interim cave music until original Ice Path theme exists
    db MUSIC_GBP_GSC_UNION_CAVE ; slot66 Ice Path B1F temporary cave theme
    db MUSIC_GBP_GSC_UNION_CAVE ; slot67 Ice Path B2F Mahogany temporary cave theme
    db MUSIC_GBP_GSC_UNION_CAVE ; slot68 Ice Path B3F temporary cave theme
    db MUSIC_GBP_GSC_UNION_CAVE ; slot69 Ice Path B2F Blackthorn temporary cave theme
    db MUSIC_GBP_GSC_UNION_CAVE ; slot70 Mount Mortar 1F outside, source GSC cave tune fallback
    db MUSIC_GBP_GSC_UNION_CAVE ; slot71 Mount Mortar 1F inside, same Gold cave tune fallback
    db MUSIC_GBP_GSC_UNION_CAVE ; slot72 Mount Mortar 2F original cave music fallback
    db MUSIC_GBP_GSC_UNION_CAVE ; slot73 Mount Mortar B1F original cave music fallback
    db MUSIC_GBP_GSC_UNION_CAVE ; slot74 Whirl Islands NW, Gold Union Cave
    db MUSIC_GBP_GSC_UNION_CAVE ; slot75 Whirl Islands NE
    db MUSIC_GBP_GSC_UNION_CAVE ; slot76 Whirl Islands SW
    db MUSIC_GBP_GSC_UNION_CAVE ; slot77 Whirl Islands SE
    db MUSIC_GBP_GSC_UNION_CAVE ; slot78 Whirl Islands CAVE
    db MUSIC_GBP_GSC_UNION_CAVE ; slot79 Whirl Islands B1F
    db MUSIC_GBP_GSC_UNION_CAVE ; slot80 Whirl Islands B2F
    db MUSIC_GBP_GSC_UNION_CAVE ; slot81 Whirl Islands Lugia chamber
    db MUSIC_GBP_GSC_DRAGONS_DEN ; slot82 Dragon Den
    db MUSIC_GBP_GSC_DRAGONS_DEN ; slot83 Dragon Den
    db MUSIC_GBP_GSC_DRAGONS_DEN ; slot84 Crystal Dragon Shrine
    db MUSIC_GBP_GSC_ROUTE26 ; slot85 Crystal Route27
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot86 Crystal house
    db MUSIC_GBP_GSC_UNION_CAVE ; slot87 Crystal Tohjo Falls
    db MUSIC_GBP_GSC_ROUTE26 ; slot88
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot89
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot90
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot91
    db MUSIC_GBP_GSC_VICTORY_ROAD ; slot92
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot93
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot94 Indigo Plateau lobby
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot95 WillsRoom
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot96 KogasRoom
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot97 BrunosRoom
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot98 KarensRoom
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot99 LancesRoom
    db MUSIC_GBP_GSC_NEW_BARK_TOWN ; slot100 HallOfFame
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot101 ROUTE_28
    db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot102 SILVER_CAVE_OUTSIDE
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot103 SILVER_CAVE_POKECENTER_1F
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot104 ROUTE_28_STEEL_WING_HOUSE
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot105 SILVER_CAVE_ROOM_1
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot106 SILVER_CAVE_ROOM_2
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot107 SILVER_CAVE_ROOM_3
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot108 SILVER_CAVE_ITEM_ROOMS
    db MUSIC_GBP_GSC_SPROUT_TOWER ; slot109 SPROUT_TOWER_1F
    db MUSIC_GBP_GSC_SPROUT_TOWER ; slot110 SPROUT_TOWER_2F
    db MUSIC_GBP_GSC_SPROUT_TOWER ; slot111 SPROUT_TOWER_3F
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot112 ECRUTEAK_TIN_TOWER_ENTRANCE
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot113 ECRUTEAK_TIN_TOWER_BACK_ENTRANCE
    db MUSIC_GBP_GSC_TIN_TOWER ; slot114 TIN_TOWER_1F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot115 TIN_TOWER_2F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot116 TIN_TOWER_3F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot117 TIN_TOWER_4F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot118 TIN_TOWER_5F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot119 TIN_TOWER_6F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot120 TIN_TOWER_7F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot121 TIN_TOWER_8F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot122 TIN_TOWER_9F
    db MUSIC_GBP_GSC_TIN_TOWER ; slot123 TIN_TOWER_ROOF
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot124 OLIVINE_LIGHTHOUSE_1F
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot125 OLIVINE_LIGHTHOUSE_2F
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot126 OLIVINE_LIGHTHOUSE_3F
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot127 OLIVINE_LIGHTHOUSE_4F
    db MUSIC_GBP_GSC_LIGHTHOUSE ; slot128 OLIVINE_LIGHTHOUSE_5F
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot129 OLIVINE_LIGHTHOUSE_6F
    db MUSIC_GBP_GSC_UNION_CAVE ; slot130 RUINS_OF_ALPH_RESEARCH_CENTER
    db MUSIC_GBP_GSC_UNION_CAVE ; slot131 RUINS_OF_ALPH_KABUTO_CHAMBER
    db MUSIC_GBP_GSC_UNION_CAVE ; slot132 RUINS_OF_ALPH_OMANYTE_CHAMBER
    db MUSIC_GBP_GSC_UNION_CAVE ; slot133 RUINS_OF_ALPH_AERODACTYL_CHAMBER
    db MUSIC_GBP_GSC_UNION_CAVE ; slot134 RUINS_OF_ALPH_HO_OH_CHAMBER
    db MUSIC_GBP_GSC_RUINS_OF_ALPH_INTERIOR ; slot135 RUINS_OF_ALPH_INNER_CHAMBER
    db MUSIC_GBP_GSC_ROCKET_HIDEOUT ; slot136 MAHOGANY_MART_1F
    db MUSIC_GBP_GSC_ROCKET_HIDEOUT ; slot137 TEAM_ROCKET_BASE_B1F
    db MUSIC_GBP_GSC_ROCKET_HIDEOUT ; slot138 TEAM_ROCKET_BASE_B2F
    db MUSIC_GBP_GSC_ROCKET_HIDEOUT ; slot139 TEAM_ROCKET_BASE_B3F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot140 RADIO_TOWER_1F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot141 RADIO_TOWER_2F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot142 RADIO_TOWER_3F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot143 RADIO_TOWER_4F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot144 RADIO_TOWER_5F
    db MUSIC_GBP_GSC_UNION_CAVE ; slot145 GOLDENROD_UNDERGROUND
    db MUSIC_GBP_GSC_UNION_CAVE ; slot146 GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot147 GOLDENROD_DEPT_STORE_B1F
    db MUSIC_GBP_GSC_UNION_CAVE ; slot148 GOLDENROD_UNDERGROUND_WAREHOUSE
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot149 GOLDENROD_DEPT_STORE_1F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot150 GOLDENROD_DEPT_STORE_2F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot151 GOLDENROD_DEPT_STORE_3F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot152 GOLDENROD_DEPT_STORE_4F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot153 GOLDENROD_DEPT_STORE_5F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot154 GOLDENROD_DEPT_STORE_6F
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot155 GOLDENROD_DEPT_STORE_ELEVATOR
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot156 OLIVINE_PORT
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot157 OLIVINE_PORT_PASSAGE
    db MUSIC_GBP_GSC_VERMILION_CITY ; slot158 VERMILION_PORT
    db MUSIC_GBP_GSC_SS_AQUA ; slot159 FAST_SHIP_1F
    db MUSIC_GBP_GSC_SS_AQUA ; slot160 FAST_SHIP_CABINS_NNW_NNE_NE
    db MUSIC_GBP_GSC_SS_AQUA ; slot161 FAST_SHIP_CABINS_SW_SSW_NW
    db MUSIC_GBP_GSC_SS_AQUA ; slot162 FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN
    db MUSIC_GBP_GSC_SS_AQUA ; slot163 FAST_SHIP_B1F
    db MUSIC_GBP_GSC_VERMILION_CITY ; slot164 VERMILION_PORT_PASSAGE
    db MUSIC_GBP_GSC_GYM ; slot165 VIOLET_GYM
    db MUSIC_GBP_GSC_GYM ; slot166 AZALEA_GYM
    db MUSIC_GBP_GSC_GYM ; slot167 GOLDENROD_GYM
    db MUSIC_GBP_GSC_GYM ; slot168 ECRUTEAK_GYM
    db MUSIC_GBP_GSC_GYM ; slot169 CIANWOOD_GYM
    db MUSIC_GBP_GSC_GYM ; slot170 OLIVINE_GYM
    db MUSIC_GBP_GSC_GYM ; slot171 MAHOGANY_GYM
    db MUSIC_GBP_GSC_GYM ; slot172 BLACKTHORN_GYM_1F
    db MUSIC_GBP_GSC_GYM ; slot173 BLACKTHORN_GYM_2F
    db MUSIC_GBP_GSC_ELMS_LAB ; slot174 ELMS_LAB
    db MUSIC_GBP_GSC_NEW_BARK_TOWN ; slot175 PLAYERS_HOUSE_1F
    db MUSIC_GBP_GSC_NEW_BARK_TOWN ; slot176 PLAYERS_HOUSE_2F
    db MUSIC_GBP_GSC_NEW_BARK_TOWN ; slot177 PLAYERS_NEIGHBORS_HOUSE
    db MUSIC_GBP_GSC_NEW_BARK_TOWN ; slot178 ELMS_HOUSE
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot179 CHERRYGROVE_MART
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot180 CHERRYGROVE_GYM_SPEECH_HOUSE
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot181 CHERRYGROVE_EVOLUTION_SPEECH_HOUSE
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot182 ROUTE_30_BERRY_HOUSE
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot183 MR_POKEMONS_HOUSE
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot184 VIOLET_MART
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot185 EARLS_POKEMON_ACADEMY
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot186 VIOLET_NICKNAME_SPEECH_HOUSE
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot187 VIOLET_KYLES_HOUSE
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot188 CHARCOAL_KILN
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot189 AZALEA_MART
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot190 KURTS_HOUSE
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot191 GOLDENROD_BIKE_SHOP
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot192 GOLDENROD_HAPPINESS_RATER
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot193 BILLS_FAMILYS_HOUSE
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot194 GOLDENROD_MAGNET_TRAIN_STATION
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot195 GOLDENROD_FLOWER_SHOP
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot196 GOLDENROD_PP_SPEECH_HOUSE
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot197 GOLDENROD_NAME_RATER
    db MUSIC_GBP_GSC_GAME_CORNER ; slot198 GOLDENROD_GAME_CORNER
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot199 DAY_CARE
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot200 ECRUTEAK_LUGIA_SPEECH_HOUSE
    db MUSIC_GBP_GSC_DANCING_HALL ; slot201 DANCE_THEATER
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot202 ECRUTEAK_MART
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot203 ECRUTEAK_ITEMFINDER_HOUSE
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot204 OLIVINE_TIMS_HOUSE
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot205 OLIVINE_HOUSE_BETA
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot206 OLIVINE_PUNISHMENT_SPEECH_HOUSE
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot207 OLIVINE_GOOD_ROD_HOUSE
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot208 OLIVINE_CAFE
    db MUSIC_GBP_GSC_VIOLET_CITY ; slot209 OLIVINE_MART
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot210 ROUTE_39_BARN
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot211 ROUTE_39_FARMHOUSE
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot212 MANIAS_HOUSE
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot213 CIANWOOD_PHARMACY
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot214 CIANWOOD_PHOTO_STUDIO
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot215 CIANWOOD_LUGIA_SPEECH_HOUSE
    db MUSIC_GBP_GSC_CHERRYGROVE_CITY ; slot216 MAHOGANY_RED_GYARADOS_SPEECH_HOUSE
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot217 LAKE_OF_RAGE_HIDDEN_POWER_HOUSE
    db MUSIC_GBP_GSC_LAKE_OF_RAGE ; slot218 LAKE_OF_RAGE_MAGIKARP_HOUSE
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot219 BLACKTHORN_DRAGON_SPEECH_HOUSE
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot220 BLACKTHORN_EMYS_HOUSE
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot221 BLACKTHORN_MART
    db MUSIC_GBP_GSC_AZALEA_TOWN ; slot222 MOVE_DELETERS_HOUSE
    db MUSIC_GBP_GSC_BUG_CATCHING_CONTEST ; slot223
    db MUSIC_GBP_GSC_GOLDENROD_CITY ; slot224
    db MUSIC_GBP_GSC_ECRUTEAK_CITY ; slot225 POKE_SEERS_HOUSE
    db MUSIC_GBP_GSC_ROUTE36 ; Tower Gate
    db MUSIC_GBP_GSC_BATTLE_TOWER_THEME ; Tower Outside
    db MUSIC_GBP_GSC_BATTLE_TOWER_LOBBY ; Tower Lobby
    db MUSIC_GBP_GSC_BATTLE_TOWER_LOBBY ; BattleTowerElevator
    db MUSIC_GBP_GSC_BATTLE_TOWER_THEME ; BattleTowerHallway
    db MUSIC_GBP_GSC_BATTLE_TOWER_THEME ; BattleTowerBattleRoom
    db MUSIC_GBP_GSC_UNION_CAVE ; slot232 RUINS_OF_ALPH_KABUTO_ITEM_ROOM
    db MUSIC_GBP_GSC_UNION_CAVE ; slot233 RUINS_OF_ALPH_KABUTO_WORD_ROOM
    db MUSIC_GBP_GSC_UNION_CAVE ; slot234 RUINS_OF_ALPH_OMANYTE_ITEM_ROOM
    db MUSIC_GBP_GSC_UNION_CAVE ; slot235 RUINS_OF_ALPH_OMANYTE_WORD_ROOM
    db MUSIC_GBP_GSC_UNION_CAVE ; slot236 RUINS_OF_ALPH_AERODACTYL_ITEM_ROOM
    db MUSIC_GBP_GSC_UNION_CAVE ; slot237 RUINS_OF_ALPH_AERODACTYL_WORD_ROOM
    db MUSIC_GBP_GSC_UNION_CAVE ; slot238 RUINS_OF_ALPH_HO_OH_ITEM_ROOM
    db MUSIC_GBP_GSC_UNION_CAVE ; slot239 RUINS_OF_ALPH_HO_OH_WORD_ROOM
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot240 shared 2F
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot241 trade room
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot242 colosseum
    db MUSIC_GBP_GSC_POKEMON_CENTER ; slot243 time capsule
JohtoActiveGSCMusicEnd::
ASSERT JohtoActiveGSCMusicEnd - JohtoActiveGSCMusic == NUM_JOHTO_ACTIVE_MAPS
POPS

; Maintain per-Gold-scene cache independently of the original RBY ID.
; Clears the raw song cache only when a true GSC/RND scene changes.
; The previous scene cache occupies a formerly unused existing WRAM byte;
; this function never adds to save size or rewrites any legacy map IDs.
CheckJohtoMusicSceneTransition::
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .kantoScene
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .kantoScene
	ld a, [wMapMusicSoundID]
	ld e, a
	call LookupJohtoMapGSCMusic
	and a
	jr z, .unresolvedScene
	ld c, a
	ld a, [wLastJohtoMusicSceneID]
	cp c
	ret z
	ld a, c
	ld [wLastJohtoMusicSceneID], a
	jr .considerRestart
.kantoScene
	ld a, [wLastJohtoMusicSceneID]
	and a
	ret z
.unresolvedScene
	xor a
	ld [wLastJohtoMusicSceneID], a
.considerRestart
	call ReadMusicStyleState
	and MUSIC_STYLE_BASE_MASK
	cp MUSIC_STYLE_GSC
	jr z, .checkWalking
	cp MUSIC_STYLE_RND
	ret nz
.checkWalking
	ld a, [wWalkBikeSurfState]
	and a
	jr z, .invalidateRawSong
	cp 1
	ret nz
	ld a, [wMusicStyle]
	bit MUSIC_STYLE_BIKE_SONG_OFF_BIT, a
	ret z
.invalidateRawSong
	xor a
	ld [wLastMusicSoundID], a
	ret

; Legacy RBY ID -> corresponding GSC direct-select ID.
; Shared RBY tracks without one clean GSC counterpart are deliberately omitted.
MusicStyleGSCMap:
	db MUSIC_PALLET_TOWN,          MUSIC_GBP_GSC_PALLET_TOWN
	db MUSIC_POKECENTER,           MUSIC_GBP_GSC_POKEMON_CENTER
	db MUSIC_GYM,                  MUSIC_GBP_GSC_GYM
	db MUSIC_CITIES1,              MUSIC_GBP_GSC_VIRIDIAN_CITY
	db MUSIC_CELADON,              MUSIC_GBP_GSC_CELADON_CITY
	db MUSIC_VERMILION,            MUSIC_GBP_GSC_VERMILION_CITY
	db MUSIC_LAVENDER,             MUSIC_GBP_GSC_LAVENDER_TOWN
	db MUSIC_SS_ANNE,              MUSIC_GBP_GSC_SS_AQUA
	db MUSIC_MEET_PROF_OAK,        MUSIC_GBP_GSC_PROF_OAK
	db MUSIC_MEET_RIVAL,           MUSIC_GBP_GSC_LOOK_RIVAL
	db MUSIC_PKMN_HEALED,          MUSIC_GBP_GSC_HEAL_POKEMON
	db MUSIC_ROUTES1,              MUSIC_GBP_GSC_ROUTE1
	db MUSIC_ROUTES2,              MUSIC_GBP_GSC_ROUTE2
	db MUSIC_ROUTES3,              MUSIC_GBP_GSC_ROUTE3
	db MUSIC_ROUTES4,              MUSIC_GBP_GSC_ROUTE12
	db MUSIC_INDIGO_PLATEAU,       MUSIC_GBP_GSC_INDIGO_PLATEAU
	db MUSIC_GYM_LEADER_BATTLE,    MUSIC_GBP_GSC_KANTO_GYM_BATTLE
	db MUSIC_TRAINER_BATTLE,       MUSIC_GBP_GSC_KANTO_TRAINER_BATTLE
	db MUSIC_WILD_BATTLE,          MUSIC_GBP_GSC_KANTO_WILD_BATTLE
	db MUSIC_FINAL_BATTLE,         MUSIC_GBP_GSC_CHAMPION_BATTLE
	db MUSIC_DEFEATED_TRAINER,     MUSIC_GBP_GSC_TRAINER_VICTORY
	db MUSIC_DEFEATED_WILD_MON,    MUSIC_GBP_GSC_WILD_POKEMON_VICTORY
	db MUSIC_DEFEATED_GYM_LEADER,  MUSIC_GBP_GSC_GYM_LEADER_VICTORY
	db MUSIC_TITLE_SCREEN,         MUSIC_GBP_GSC_TITLE_SCREEN
	db MUSIC_CREDITS,              MUSIC_GBP_GSC_CREDITS
	db MUSIC_HALL_OF_FAME,         MUSIC_GBP_GSC_HALL_OF_FAME
	db MUSIC_OAKS_LAB,             MUSIC_GBP_GSC_ELMS_LAB
	db MUSIC_BIKE_RIDING,          MUSIC_GBP_GSC_BICYCLE
	db MUSIC_SURFING,              MUSIC_GBP_GSC_SURF
	db MUSIC_GAME_CORNER,          MUSIC_GBP_GSC_GAME_CORNER
	db MUSIC_INTRO_BATTLE,         MUSIC_GBP_GSC_GOLD_SILVER_OPENING2
	db MUSIC_MEET_EVIL_TRAINER,    MUSIC_GBP_GSC_LOOK_ROCKET
	db MUSIC_MEET_FEMALE_TRAINER,  MUSIC_GBP_GSC_LOOK_LASS
	db MUSIC_MEET_MALE_TRAINER,    MUSIC_GBP_GSC_LOOK_YOUNGSTER
	db 0

; Legacy RBY ID -> corresponding track from the CSTM library.
; CSTM is intentionally sparse: no match means keep the original RBY track.
MusicStyleCSTMMap:
	db MUSIC_CITIES2,              MUSIC_GBP_CUSTOM_CERULEAN_GSC
	db MUSIC_CINNABAR,             MUSIC_GBP_CUSTOM_CINNABAR_GSC
	db MUSIC_ROUTES2,              MUSIC_GBP_CUSTOM_NUGGET_BRIDGE
	db MUSIC_GYM_LEADER_BATTLE,    MUSIC_GBP_CUSTOM_KANTO_GYM_LEADER_REMIX
	db MUSIC_WILD_BATTLE,          MUSIC_GBP_CUSTOM_NALJO_WILD_BATTLE
	db 0

; MUS-5.60.00: extra RND-only candidates. Deterministic RBY/GSC/Custom modes keep
; using the two counterpart maps above; this table only broadens Random variety.
; Keep total candidates per source <= 8, including RBY + primary GSC + CSTM.
MusicStyleRandomExtraMap:
	; Town/city families.
	db MUSIC_PALLET_TOWN, 1, MUSIC_GBP_GSC_NEW_BARK_TOWN
	db MUSIC_CITIES1, 3, MUSIC_GBP_GSC_GOLDENROD_CITY, MUSIC_GBP_GSC_VIOLET_CITY, MUSIC_GBP_GSC_CHERRYGROVE_CITY
	db MUSIC_CITIES2, 2, MUSIC_GBP_GSC_AZALEA_TOWN, MUSIC_GBP_GSC_ECRUTEAK_CITY
	db MUSIC_CELADON, 1, MUSIC_GBP_GSC_GOLDENROD_CITY
	db MUSIC_LAVENDER, 1, MUSIC_GBP_GSC_ECRUTEAK_CITY

	; Routes and outdoor challenge areas.
	db MUSIC_ROUTES1, 2, MUSIC_GBP_GSC_ROUTE29, MUSIC_GBP_GSC_ROUTE30
	db MUSIC_ROUTES2, 2, MUSIC_GBP_GSC_ROUTE36, MUSIC_GBP_GSC_ROUTE37
	db MUSIC_ROUTES3, 1, MUSIC_GBP_GSC_ROUTE26
	db MUSIC_SAFARI_ZONE, 2, MUSIC_GBP_GSC_NATIONAL_PARK, MUSIC_GBP_GSC_BUG_CATCHING_CONTEST

	; Battles: RND may choose any matching battle-family arrangement.
	db MUSIC_GYM_LEADER_BATTLE, 1, MUSIC_GBP_GSC_JOHTO_GYM_BATTLE
	db MUSIC_TRAINER_BATTLE, 3, MUSIC_GBP_GSC_JOHTO_TRAINER_BATTLE, MUSIC_GBP_GSC_RIVAL_BATTLE, MUSIC_GBP_GSC_ROCKET_BATTLE
	db MUSIC_WILD_BATTLE, 3, MUSIC_GBP_GSC_JOHTO_WILD_BATTLE, MUSIC_GBP_GSC_JOHTO_WILD_BATTLE_NIGHT, MUSIC_GBP_GSC_SUICUNE_BATTLE
	db MUSIC_FINAL_BATTLE, 1, MUSIC_GBP_GSC_RIVAL_BATTLE

	; Dungeons / hostile facilities.
	db MUSIC_DUNGEON1, 2, MUSIC_GBP_GSC_ROCKET_HIDEOUT, MUSIC_GBP_GSC_DARK_CAVE
	db MUSIC_DUNGEON2, 2, MUSIC_GBP_GSC_UNION_CAVE, MUSIC_GBP_GSC_RUINS_OF_ALPH_INTERIOR
	db MUSIC_DUNGEON3, 3, MUSIC_GBP_GSC_MT_MOON, MUSIC_GBP_GSC_VICTORY_ROAD, MUSIC_GBP_GSC_DRAGONS_DEN
	db MUSIC_CINNABAR_MANSION, 1, MUSIC_GBP_GSC_BURNED_TOWER
	db MUSIC_POKEMON_TOWER, 3, MUSIC_GBP_GSC_TIN_TOWER, MUSIC_GBP_GSC_SPROUT_TOWER, MUSIC_GBP_GSC_BURNED_TOWER
	db MUSIC_SILPH_CO, 2, MUSIC_GBP_GSC_ROCKET_HIDEOUT, MUSIC_GBP_GSC_ROCKET_THEME

	; Encounters / character themes.
	db MUSIC_MEET_PROF_OAK, 1, MUSIC_GBP_GSC_PROF_OAKS_POKEMON_TALK
	db MUSIC_MEET_EVIL_TRAINER, 1, MUSIC_GBP_GSC_ROCKET_THEME
	db MUSIC_MEET_FEMALE_TRAINER, 2, MUSIC_GBP_GSC_LOOK_BEAUTY, MUSIC_GBP_GSC_LOOK_KIMONO_GIRL
	db MUSIC_MEET_MALE_TRAINER, 4, MUSIC_GBP_GSC_LOOK_HIKER, MUSIC_GBP_GSC_LOOK_POKEMANIAC, MUSIC_GBP_GSC_LOOK_SAGE, MUSIC_GBP_GSC_LOOK_OFFICER

	; System / event themes with clear same-purpose alternates.
	db MUSIC_MUSEUM_GUY, 1, MUSIC_GBP_GSC_SHOW_ME_AROUND
	db MUSIC_JIGGLYPUFF_SONG, 1, MUSIC_GBP_GSC_POKEMON_LULLABY
	db MUSIC_TITLE_SCREEN, 1, MUSIC_GBP_GSC_MAIN_MENU
	db MUSIC_CREDITS, 1, MUSIC_GBP_GSC_POST_CREDITS
	db MUSIC_INTRO_BATTLE, 2, MUSIC_GBP_GSC_GOLD_SILVER_OPENING, MUSIC_GBP_GSC_CRYSTAL_OPENING
	db 0

SECTION "Runtime Options Wrapper", ROMX
StartMenuOptionWithWorldSwitch::
	; MUS-5.60.00: World still owns the no-LCD-disable tile refresh. Music Style
	; previews immediately inside DisplayOptionMenu, so exiting Options must not replay it.
	ld a,[wOptions]
	and 1 << 4
	push af
	xor a
	ld [H_AUTOBGTRANSFERENABLED],a
	call ClearScreen
	call UpdateSprites
	callba DisplayOptionMenu

	pop af ; old World
	ld c,a
	ld a,[wOptions]
	and 1 << 4
	cp c
	jr z,.appearanceUnchanged

	; Keep the no-white-flash World path in bank $35, beside the Snowy patch
	; tables it reads directly. This movable wrapper reaches those helpers with callba.
	callba OptionsLoadWorldTilesetDiffVBlank
	callba OptionsLoadWorldTextBoxDiffVBlank
	callba RedrawMapView
	ret

.appearanceUnchanged
	call LoadScreenTilesFromBuffer2 ; restore saved screen
	call LoadTextBoxTilePatterns
	ret
