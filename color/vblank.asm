

; Fill the real CGB BG and OBJ palette RAM with black while the LCD is off.
; This is used by the battle scene setup to hide a stale white palette frame
; left by the encounter transition. The normal Red++ palette pipeline restores
; the battle palettes after the LCD is enabled again.
LoadBlackPalettesWhileLCDOff:
	push bc

	ld a, $80 ; start at color 0 and enable automatic index increment
	ld [rBGPI], a
	xor a ; RGB 0,0,0: both bytes of every color are zero
	ld c, $40 ; 8 palettes * 4 colors * 2 bytes
.bgPaletteLoop
	ld [rBGPD], a
	dec c
	jr nz, .bgPaletteLoop

	ld a, $80
	ld [rOBPI], a
	xor a
	ld c, $40
.objPaletteLoop
	ld [rOBPD], a
	dec c
	jr nz, .objPaletteLoop

	pop bc
	ret

; Prepare stuff to be done during vblank
; This is called from the lcd interrupt, at line $70
GbcPrepareVBlank:
	ld a,2
	ld [rSVBK],a

	; TEXT-5.62.205: choose the text region BEFORE staging its palettes.
	; Never modify the transfer portion from PrintLetterDelay directly:
	; doing so after the LCD preparation would desync tile IDs and colors.
	ld a, [hTextBottomRefreshRequest]
	and a
	jr z, .normalWindowTransfer
	xor a
	ld [hTextBottomRefreshRequest], a ; consume one-shot request
	ld a, [H_AUTOBGTRANSFERENABLED]
	and a
	jr z, .normalWindowTransfer
	ld a, [W2_UpdatedWindowPortion]
	and a
	jr nz, .normalWindowTransfer ; prior palette batch not consumed

	; Static palettes need three different thirds after a palette change.
	; Do not force the bottom third during that cycle or on a new map.
	ld a, [W2_TileBasedPalettes]
	and a
	jr nz, .selectTextRegion
	ld a, [W2_StaticPaletteMapChanged]
	and a
	jr nz, .normalWindowTransfer
	ld a, [H_AUTOBGTRANSFERDEST + 1]
	ld b, a
	ld a, [W2_LastAutoCopyDest]
	cp b
	jr nz, .normalWindowTransfer
.selectTextRegion
	ld a, TRANSFERBOTTOM
	ld [H_AUTOBGTRANSFERPORTION], a
.normalWindowTransfer
	call RefreshWindowPalettesPreVBlank
	; REF-382: a Window/menu reveal must not commit the old sea color 0.
	; Release the sea staging ownership before generating the normal BG buffer,
	; rather than spending the late VBlank palette budget on the restore call.
	ld a,[W2_JohtoSeaPaletteActive]
	and a
	jr z,.preparePalettes382A
	ldh a,[H_AUTOBGTRANSFERENABLED]
	and a
	jr z,.preparePalettes382A
	xor a
	ld [W2_JohtoSeaPaletteActive],a
	inc a
	ld [W2_ForceBGPUpdate],a
.preparePalettes382A
	call RefreshPalettesPreVBlank
	xor a
	ld [rSVBK],a
	ret

; Refresh palettes based on BGP and OBP registers
; Assumes wram bank 2 is loaded
RefreshPalettesPreVBlank:
	ld a,[W2_ForceBGPUpdate]
	or a
	jr nz,.updatebgp

	ld a,[rBGP]
	ld b,a
	ld a,[W2_LastBGP]
	cp b
	jr z,.checkSprPalettes

.updatebgp:
	ld a,1
	ld [W2_BgPaletteDataModified],a

	ld b,$00
	ld hl, W2_BgPaletteDataBuffer

	ld a,[rBGP]
	and a
	jr nz,.bgpNotWhite
	call SetWhiteColor
	jr .checkSprPalettes
.bgpNotWhite
	cp $ff
	jr nz,.bgpNotBlack
	call SetBlackColor
	jr .checkSprPalettes
.bgpNotBlack

.doNextBgPal:
	ld e,4

	ld a,[rBGP]
	ld d,a
	; REF-375R: the dark-cave $FE shade remap must darken the cave, not
	; the independent CGB text/name-sign UI in BG palette 7.  Keep the
	; textbox palette's normal color indices even when the cave is unlit.
	; Only palette 7 is exempt: palettes 0..6 still render Gold darkness.
	; DMG hardware has no per-tile BG palettes and retains its original $FE.
	ld a,b
	cp PAL_BG_TEXT
	jr nz,.checkFadeIdentity375R
	ld a,d
	cp $fe
	jr nz,.checkFadeIdentity375R
	ld d,$e4
.checkFadeIdentity375R
	; F9/FE doorway stages scale RGB555 directly, so keep the original
	; four-color index order instead of applying a second DMG shade remap.
	ldh a,[hDoorwayCGBFadeActive]
	and a
	jr z,.doNextBgColor
	ldh a,[rBGP]
	cp $f9
	jr z,.doorwayBgIdentity
	cp $fe
	jr nz,.doNextBgColor
.doorwayBgIdentity
	ld d,$e4

.doNextBgColor:
	ld a,d
	call SetColor
	srl d
	srl d

	dec e
	jr nz,.doNextBgColor
	inc b
	bit 3,b ; b >= 8?
	jr z,.doNextBgPal

.checkSprPalettes
	ld a,[W2_ForceOBPUpdate]
	or a
	jr nz,.updateobjp
	ld a,[rOBP0]
	ld b,a
	ld a,[W2_LastOBP0]
	cp b
	jr nz,.updateobjp
	ld a,[rOBP1]
	ld b,a
	ld a,[W2_LastOBP1]
	cp b
	jr z,.end

.updateobjp
	ld a,1
	ld [W2_SprPaletteDataModified],a

	ld b,$08
	ld hl, W2_SprPaletteDataBuffer

	ld a,[rOBP0]
	and a
	jr nz,.obpNotWhite
	call SetWhiteColor
	jr .end
.obpNotWhite
	cp $ff
	jr nz,.obpNotBlack
	call SetBlackColor
	jr .end
.obpNotBlack

.doNextSprPal
	ld e,4

	ld a,[W2_UseOBP1]
	and a
	jr z,.obp0
	ld a,11
	cp b
	jr nc,.obp0
.obp1
	ld a,[rOBP1]
	ld d,a
	jr .checkDoorwaySprIdentity
.obp0
	ld a,[rOBP0]
	ld d,a

.checkDoorwaySprIdentity
	; BG and OBJ must use the same identity index order during RGB scaling.
	ldh a,[hDoorwayCGBFadeActive]
	and a
	jr z,.doNextSprColor
	ldh a,[rBGP]
	cp $f9
	jr z,.doorwaySprIdentity
	cp $fe
	jr nz,.doNextSprColor
.doorwaySprIdentity
	ld d,$e4

.doNextSprColor
	ld a,d
	call SetColor
	srl d
	srl d
	dec e
	jr nz,.doNextSprColor

	inc b
	bit 4,b ; b >= 16?
	jr z,.doNextSprPal

.end
	ld a,[rBGP]
	ld [W2_LastBGP],a
	ld a,[rOBP0]
	ld [W2_LastOBP0],a
	ld a,[rOBP1]
	ld [W2_LastOBP1],a
	xor a
	ld [W2_ForceBGPUpdate],a
	ld [W2_ForceOBPUpdate],a
	ret


; Draw window palettes; this is done before vblank so it can be efficiently DMA'd.
RefreshWindowPalettesPreVBlank:
	ld a,[H_AUTOBGTRANSFERENABLED]
	and a
	ret z

	ld a,[rSVBK]
	ld b,a
	ld a,$02
	ld [rSVBK],a
	push bc ; Push last wram bank

	; Check that vblank has updated the window from last frame (if not, let it catch up)
	ld hl, W2_UpdatedWindowPortion
	ld a,[hl]
	and a
	jp nz,.palettesDone
	ld [hl],1

	ld a,[H_AUTOBGTRANSFERPORTION]
	and a
	jr z,.firstThird
	dec a
	jr z,.secondThird
.thirdThird
	ld de,wTileMap+6*20*2
	jr .startCopy
.firstThird:
	ld de,wTileMap
	jr .startCopy
.secondThird:
	ld de,wTileMap+6*20

; de now points to map data in wram
.startCopy:

; BEGIN loading palettes

	ld hl, W2_ScreenPalettesBuffer

	ld b,6

	ld a,[W2_TileBasedPalettes]
	and a
	jr nz,.tileBasedPalettes

.staticMapPalettes:	; Palettes are loaded from a 20x18 grid of palettes
	; If the window transfer destination changed, we'll need to rewrite everything
	ld a,[W2_LastAutoCopyDest]
	ld b,a
	ld a,[H_AUTOBGTRANSFERDEST+1]
	cp b
	jr z,.noDestChange
	ld [W2_LastAutoCopyDest],a
	ld a,3
	ld [W2_StaticPaletteMapChanged],a
.noDestChange

	ld a,[W2_StaticPaletteMapChanged]
	and a
	jp z, .palettesDone

	ld [W2_StaticPaletteMapChanged_vbl],a ; Only this will signal vblank to refresh the window palettes

	dec a
	ld [W2_StaticPaletteMapChanged],a

	push hl
	ld h,d
	ld l,e
	ld de,W2_TilesetPaletteMap - wTileMap
	add hl,de
	ld d,h
	ld e,l ; de now points to the appropriate location in the palette grid @ W2_TilesetPaletteMap
	pop hl
	
	ld b,6
.drawRow_Pal
	ld c,20
.palLoop
	ld a,[de]
	inc de
	ld [hli],a
	dec c
	jr nz,.palLoop

	ld a,32-20
	add l
	ld l,a
	jr nc,.noCarry
	inc h
.noCarry
	dec b
	jr nz,.drawRow_Pal

	jr .palettesDone

.tileBasedPalettes:	; Palettes are loaded based on the tile at that location
	push hl
	ld h,d
	ld l,e
	pop de
.drawRow
	push bc
	ld b,W2_TilesetPaletteMap>>8
REPT 20
	ld a,[hli]
	ld c,a
	ld a,[bc]
	ld [de],a
	inc e
ENDR

	ld a,32-20
	add e
	ld e,a
	jr nc,.noCarry2
	inc d
.noCarry2
	pop bc
	dec b
	jr nz,.drawRow

.palettesDone:
	pop af
	ld [rSVBK],a
	ret


; REF-374M / REF-376L / REF-380G: native Gold and Crystal caves use
; $14-water / $40-waterfall 8x8 glyphs. Kanto's older animation
; targets $14 only and does not know the native Gold waterfall tile $40.
; hTilesetType remains INDOOR: never globally turn Dark Cave or Burned Tower
; back into CAVE, where tile $14 may hold rock/other static art.
; Called inside the map-load-guarded VBlank in color bank $2c.
JohtoMtMortarAnimateCaveWater374M:
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr z, .mortarWater374O
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr z, .mortarWater374O
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .mortarWater374O
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .mortarWater374O
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jr z, .mortarWater374O
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    ret nz
.mortarWater374O
    ; Avoid changing background tiles while battle or menu owns VRAM.
    ld a, [wIsInBattle]
    and a
    ret nz
    ld a, [H_AUTOBGTRANSFERENABLED]
    and a
    ret nz ; menu/text transfer owns BG VRAM
    ld a, [hTilesetType]
    and a
    ret nz ; do not affect independent animation mode

    ; REF-375K: Gold schedules a tile transfer in VBlank; this port runs
    ; after Red++'s extra BG, tile and OAM transfers. On an overloaded frame
    ; it can be past VBlank already. VRAM reads in mode 3 return unusable
    ; data, which 375J would then buffer and overwrite the $40 waterfall with.
    ; Defer the *whole animation phase*, including the $14-water update,
    ; until a genuine VBlank with enough scanlines left for either 16-byte
    ; transfer. Do not allow bank-1 CGB attribute tiles to be read as gfx.
    ld a, [rLY]
    cp $90 ; first VBlank scanline (144)
    ret c
    cp $98 ; allow through LY=151; two full VBlank lines remain for one 16-byte transfer
    ret nc
    ld a, [rSTAT]
    and %11
    cp 1 ; LCD mode 1 = VBlank (VRAM safely readable and writable)
    ret nz
    ld a, [rVBK]
    and 1
    ret nz ; graphics use VRAM bank 0, not CGB attribute bank 1

    push bc
    push de
    push hl
    ; REF-380G / REF-385E: select the expected glyph XOR while map WRAM is visible.
    ; Dark Cave Gold $40 = $66; native CAVE $40 (Crystal Tohjo, Gold Silver) = $81.
    ; D is preserved through phase selection and consumed only by .tileRead.
    ld d, $66
    ld a, [wCurLocalMapID]
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jr z, .nativeCaveChecksum385E
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr nz, .waterfallChecksumReady380G
.nativeCaveChecksum385E
    ld d, $81
.waterfallChecksumReady380G
    ; REF-375J: exact Gold/Crystal CAVE $40 tileframe positions:
    ; read on phase 8, scroll 2bpp buffer on 10,12,14, write on 16.
    ; Phase 18 is DoneTileAnimation: total 19 scheduled tileframes.
    ; 375H wrote each new row directly to visible VRAM; 375I stopped the
    ; waterfall entirely. Neither matches Gold's buffered animation.
    ; Stay on the caller's WRAM bank for battle/map guards and $14 water.
    ; Do not push/pop/ret while rSVBK=2: stack resides in banked WRAM1.
    ld a, [rSVBK]
    ld c, a
    ld a, 2
    ld [rSVBK], a
    ld a, c
    ld [W2_MortarWaterfallSavedSVBK], a

    ld a, [W2_MortarWaterfallAnimPhase]
    cp 19
    jr c, .validPhase
    xor a
.validPhase
    ld e, a
    inc a
    cp 19
    jr c, .savePhase
    xor a
.savePhase
    ld [W2_MortarWaterfallAnimPhase], a
    ld a, e
    cp 8
    jr z, .tileRead
    cp 10
    jr z, .tileScroll
    cp 12
    jr z, .tileScroll
    cp 14
    jr z, .tileScroll
    cp 16
    jr z, .tileWrite
    jp .tileFinished

.tileRead
    ld hl, vTileset + $40 * $10
    ld c, d ; seed with the selected glyph XOR; all row phases preserve it
    ld de, W2_MortarWaterfallTileBuffer
    ld b, $10
.readTileBytes
    ld a, [hli]
    ld [de], a
    xor c
    ld c, a
    inc de
    dec b
    jr nz, .readTileBytes
    ld a, c
    and a ; zero iff the selected glyph XOR matched
    jr z, .tileFinished
    ; A bad (e.g. all-$ff mode-3) read must never be written back.
    ; Retry the read slot on the next safe VBlank instead of advancing.
    ld a, 8
    ld [W2_MortarWaterfallAnimPhase], a
    jr .tileFinished

.tileScroll
    ; Exactly Gold ScrollTileDown: rotate one 2bpp pixel row downward
    ; inside the WRAM buffer, not the tile being scanned by the LCD.
    ld hl, W2_MortarWaterfallTileBuffer + $e
    ld d, [hl]
    inc hl
    ld e, [hl]
    dec hl
    ld b, 7
.bufferRow
    dec hl
    ld a, [hld]
    ld c, a
    ld a, [hli]
    inc hl
    ld [hli], a
    ld a, c
    ld [hl], a
    dec hl
    dec hl
    dec hl
    dec b
    jr nz, .bufferRow
    ld [hl], d
    inc hl
    ld [hl], e
    jr .tileFinished

.tileWrite
    ld hl, W2_MortarWaterfallTileBuffer
    ld de, vTileset + $40 * $10
    ld b, $10
.writeTileBytes
    ld a, [hli]
    ld [de], a
    inc de
    dec b
    jr nz, .writeTileBytes

.tileFinished
    ld a, [W2_MortarWaterfallSavedSVBK]
    ld [rSVBK], a
    ; Keep ordinary cave WATER $14's existing 16-frame left/right cycle.
    ld a, [hMovingBGTilesCounter1]
    inc a
    and 31
    ld [hMovingBGTilesCounter1], a
    and 15
    jr nz, .done
    ; REF-380G: the buffered $40 phase above may consume most of VBlank.
    ; Recheck before a second VRAM transfer. Even at the end of LY=152
    ; one full line remains for the 16-byte water rotation in CGB double speed.
    ; On a late frame roll back only the due $14 tick and retry next VBlank.
    ld a, [rLY]
    cp $90
    jr c, .deferWater380G
    cp $99
    jr nc, .deferWater380G
    ld a, [rSTAT]
    and %11
    cp 1
    jr nz, .deferWater380G
    ld a, [wMovingBGTilesCounter2]
    inc a
    and 7
    ld [wMovingBGTilesCounter2], a
    and 4
    ld hl, vTileset + $14 * $10
    ld c, $10
    jr nz, .waterLeft
.waterRight
    ld a, [hl]
    rrca
    ld [hli], a
    dec c
    jr nz, .waterRight
    jr .done
.waterLeft
    ld a, [hl]
    rlca
    ld [hli], a
    dec c
    jr nz, .waterLeft
    jr .done
.deferWater380G
    ld a, [hMovingBGTilesCounter1]
    dec a
    and 31
    ld [hMovingBGTilesCounter1], a
.done
    pop hl
    pop de
    pop bc
    ret

; REF-376D: Gold sea animation, shared by Route41 and its two direct
; neighbours. Only these maps own the Gold writer; other maps retain stock.
JohtoSeaAnimationMap376D:
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurMapTileset]
    cp JOHTO_DRAGONS_DEN_CRYSTAL
    jr nz, .ordinarySea376D
    ld a, [wCurLocalMapID]
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    ret
.ordinarySea376D
    cp JOHTO_PILOT
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_27_LOCAL_ID
    ret z
    cp JOHTO_ROUTE_41_LOCAL_ID
    ret z
    cp JOHTO_ROUTE_40_LOCAL_ID
    ret z
    cp JOHTO_CIANWOOD_CITY_LOCAL_ID
    ret

JohtoAnimateWhirlpool376B:
    ld a, [hTilesetType]
    cp OUTDOOR
    jp nz, JohtoSeaRestorePalette376D
    ld a, [wIsInBattle]
    and a
    jp nz, JohtoSeaRestorePalette376D
    ld a, [H_AUTOBGTRANSFERENABLED]
    and a
    jp nz, JohtoSeaRestorePalette376D
    ld a, [rBGP]
    cp $e4 ; never overlay during fades, dark or non-standard palettes
    jp nz, JohtoSeaRestorePalette376D
    ld a, [rLY]
    cp $90
    ret c
    cp $94 ; one tile, leave time for subsequent palette transfer
    ret nc
    ld a, [rSTAT]
    and %11
    cp 1
    ret nz
    ld a, [rVBK]
    and 1
    ret nz
    ; No calls or stack operations with WRAM bank 2 selected.
    ld a, [rSVBK]
    ld c, a
    ld a, 2
    ld [rSVBK], a
    ld a, [W2_JohtoWhirlpoolPhase]
    cp 104 ; 8 Gold ticks x 13 slots, water uses all eight ticks
    jr c, .valid
    xor a
.valid
    ld b, a
    inc a
    cp 104
    jr c, .save
    xor a
.save
    ld [W2_JohtoWhirlpoolPhase], a
    ld a, c
    ld [rSVBK], a
    ld a, b
    ld c, 0 ; Gold tick 0..7
.frame
    cp 13
    jr c, .slot
    sub 13
    inc c
    jr .frame
.slot
    and a
    jr z, .water
    cp 3
    jp z, .palette
    cp 5
    jr z, .flower
    sub 6
    ret c
    cp 4
    ret nc
    ; Four contiguous 64-byte quadrant sources, one 16-byte frame each.
    ld b, a
    add a
    ld e, a
    ld d, 0
    ld hl, .destinations
    add hl, de
    ld a, [hli]
    ld e, a
    ld d, [hl]
    ld a, b
    rrca
    rrca
    and $c0
    ld b, a
    ld a, c
    and 3 ; Whirlpool repeats every four Gold ticks
    swap a
    add b
    ld l, a
    ld h, 0
    ld bc, .frames
    add hl, bc
    jr .copyTile
.water
    ld a, c
    and 6
    add a
    add a
    add a ; four 16-byte water frames, every other tick
    ld l, a
    ld h, 0
    ld bc, .waterFrames
    add hl, bc
    ld de, vTileset + $14 * $10
    jr .copyTile
.flower
    ld a, c
    and 2
    add a
    add a
    add a ; two CGB frames
    ld l, a
    ld h, 0
    ld bc, .flowerFrames
    add hl, bc
    ld de, vTileset + $03 * $10
.copyTile
    ; Four VBlank lines still remain at $96; one 16-byte tile fits.
    ld a, [rLY]
    cp $96
    ret nc
    ld b, $10
.copy
    ld a, [hli]
    ld [de], a
    inc de
    dec b
    jr nz, .copy
    ret
.palette
    ; Gold cycles color 0 of the WATER palette through 0,1,2,1.
    ; Stage only that color in RPP's ordinary palette buffer; existing
    ; RefreshPalettesVBlank owns hardware writes and scanline guards.
    ld a, c
    and 1
    ret nz
    ld a, c
    and 6
    cp 6
    jr nz, .paletteOffset
    ld a, 2
.paletteOffset
    ld l, a
    ld h, 0
    ld de, W2_BgPaletteData + PAL_BG_WATER * 8
    add hl, de
    ld a, [rSVBK]
    ld c, a
    ld a, 2
    ld [rSVBK], a
    ld a, [hli]
    ld [W2_BgPaletteDataBuffer + PAL_BG_WATER * 8], a
    ld a, [hl]
    ld [W2_BgPaletteDataBuffer + PAL_BG_WATER * 8 + 1], a
    ld a, 1
    ld [W2_BgPaletteDataModified], a
    ld [W2_JohtoSeaPaletteActive], a
    ld a, c
    ld [rSVBK], a
    ret
.destinations
    dw vTileset + $32 * $10, vTileset + $33 * $10
    dw vTileset + $42 * $10, vTileset + $43 * $10
.frames
    INCBIN "gfx/tilesets/whirlpool/1.2bpp"
    INCBIN "gfx/tilesets/whirlpool/2.2bpp"
    INCBIN "gfx/tilesets/whirlpool/3.2bpp"
    INCBIN "gfx/tilesets/whirlpool/4.2bpp"
    ASSERT @ - .frames == 4 * 4 * $10
.waterFrames
    INCBIN "gfx/tilesets/johto_sea_anim/water.2bpp"
    ASSERT @ - .waterFrames == 4 * $10
.flowerFrames
    INCBIN "gfx/tilesets/johto_sea_anim/flower1.2bpp"
    INCBIN "gfx/tilesets/johto_sea_anim/flower2.2bpp"
    ASSERT @ - .flowerFrames == 2 * $10

; Menu, battle, fade or non-sea map: request the normal source palette on
; the next pre-VBlank. Never change W2_BgPaletteData itself.
JohtoSeaRestorePalette376D:
    ld a, [rSVBK]
    ld c, a
    ld a, 2
    ld [rSVBK], a
    ld a, [W2_JohtoSeaPaletteActive]
    and a
    jr z, .done
    xor a
    ld [W2_JohtoSeaPaletteActive], a
    inc a
    ld [W2_ForceBGPUpdate], a
.done
    ld a, c
    ld [rSVBK], a
    ret

; This is the last vblank-timing-sensitive thing that's called
GbcVBlankHook:
	; ANM-5.61.67: battle animations that need full-frame horizontal Window
	; movement stage the next WX in fixed WRAM. Commit it here, still inside
	; VBlank, before any visible scanline can observe a half-updated frame.
	ld a, [wBattleAnimRasterMode]
	cp 1 ; mode 1 is the shared Aeroblast/Crunch/Cross Chop WX latch
	jr nz, .battleAnimWXDone
	ld a, [wBattleAnimWX]
	ld [rWX], a
.battleAnimWXDone
	; REF-376L: run the Gold $40 waterfall transfer before sea/stock tile
	; animation work in this late hook. The old placement could reach the
	; $96 cutoff after those writers and defer every waterfall phase.
	; Keep the map-load guard ahead of every VRAM writer.
	ldh a,[hMapLoadVRAMSafeFlag]
	and a
	jr nz,.mapLoadMovingBg376D
IF DEF(BATTLE_TEST_BUILD)
	; REF-414R: the staged picture uses vTileset/vFrontPic. Skip ALL map
	; tile writers, even during AutoBG=0 redraws; do not suppress BG copies,
	; normal palette commits or picture attribute updates.
	ld a,[wStagedPreviewOwnsVram414R]
	and a
	jr nz,.mapLoadMovingBg376D
ENDC
	; REF-382: the Window transfer has already spent much of this VBlank.
	; When it has a pending BG/OBJ palette transaction, skip optional map
	; animation dispatch for this frame. 376 added map lookups and a WRAM2
	; sea restore even on ordinary Johto maps, before the $97 palette cutoff.
	; Keep the existing row/column and scanline guards and real commit ACK.
	; With no pending palette, preserve the original animation scheduling.
	ldh a,[H_AUTOBGTRANSFERENABLED]
	and a
	jr z,.worldAnimation382A
	ld a,2
	ldh [rSVBK],a
	ld hl,W2_BgPaletteDataModified
	ld a,[hli]
	or [hl] ; adjacent W2_SprPaletteDataModified
	jr nz,.skipMovingBgTiles350B ; bank 2 remains selected for palette path
	xor a
	ldh [rSVBK],a ; restore map WRAM before calling animation code
.worldAnimation382A
    ; REF-410E: Crystal Battle Tower exterior uses a static dedicated atlas.
    ; Its tile IDs overlap stock water ($14) and flower ($03) animation slots,
    ; so skip every generic/cave/sea writer for this map only.
    ld a, [wCurMapTileset]
    cp JOHTO_BATTLE_TOWER_OUTSIDE
    jr z, .afterSea376D
    cp JOHTO_BATTLE_TOWER_LOBBY
    jr z, .afterSea376D
    cp JOHTO_ALPH_ITEM_ROOM
    jr nc, .afterSea376D ; REF-412B static hidden-room atlases
    call JohtoMtMortarAnimateCaveWater374M
    call JohtoSeaAnimationMap376D
    jr nz, .stockMovingBg376D
    call JohtoAnimateWhirlpool376B
    jr .afterSea376D
.stockMovingBg376D
    call JohtoSeaRestorePalette376D
    ld a, [wCurMapTileset]
    cp JOHTO_TOWER
    jr nz, .stockTiles387A
    callab JohtoTowerAnimate387A
    jr .afterSea376D
.stockTiles387A
    call UpdateMovingBgTiles ; keep stock animation on all non-sea maps
.afterSea376D
    jr .skipMovingBgTiles350B
.mapLoadMovingBg376D
    call JohtoSeaRestorePalette376D
.skipMovingBgTiles350B

	; Use the hblank interrupt to get a head-start with vblank stuff
	ld a,[rIE]
	or 2
	ld [rIE],a
	ld a,$6e
	ld [$ff45],a
	ld a,[rSTAT]
	or $40
	ld [rSTAT],a

	ld a,2
	ld [rSVBK],a

	; Don't try to refresh palette if a row or column was drawn this frame.
	; This isn't really necessary, but it prevents a 1-frame artifact that occurs when
	; transitioning between screens, where all sprites are white.
	ld hl,W2_DrewRowOrColumn
	ld a,[hl]
	and a
	jr nz,.pictureAttributes

	call RefreshPalettesVBlank
.pictureAttributes
	; A stale status-screen attribute batch is another direct VRAM writer. Do
	; not let it touch the destination BG map during an LCD-on door load.
	ldh a,[hMapLoadVRAMSafeFlag]
	and a
	jr nz,.end
	; SUMMARY15: VBlankCopy has already completed this frame's frontpic graphics
	; batch. If a StatusScreen dual-palette wipe armed a matching batch, switch
	; exactly those 7x7 Window-map cells to palette 2 before leaving VBlank. This
	; must still run if a row/column redraw suppressed palette RAM work this frame.
	call StatusScreen_UpdatePictureAttributesVBlank

.end
	xor a
	ld [W2_DrewRowOrColumn],a
	ld [rSVBK],a
	ret

; If necessary, copy palettes which were generated in the pre-vblank routines.
; It takes ~1024 cycles (1.1 scanlines) to write 8 palettes.
; So for each operation, it checks that it's not further than line $97. It'll have lines
; $98 and $00 to work with.
StatusScreen_UpdatePictureAttributesVBlank:
	; GbcVBlankHook keeps rSVBK = 2 for color WRAM, but wStatusScreenPage lives
	; in WRAM bank 1. Read the armed wipe state from the correct bank, then
	; restore bank 2 before continuing the normal color VBlank path.
	ld a, 1
	ld [rSVBK], a
	ld a, [wStatusScreenPage]
	ld c, a
	ld a, 2
	ld [rSVBK], a
	ld a, c
	bit STATUS_SCREEN_WIPE_ACTIVE_F, a
	ret z
	and STATUS_SCREEN_WIPE_BATCH_MASK
	rrca
	rrca
	rrca
	ld b, a ; batch 0..6
	add a
	add a
	add a ; table index = batch * 8
	ld e, a
	; Both front and back now use the same right-to-left tilemap. VBlank
	; never switches attribute order while a 49-tile wipe is in progress.
	ld hl, StatusScreenPictureAttrOffsets
	ld d, 0
	add hl, de
	ld a, b
	cp 6
	ld b, 8
	jr nz, .countReady
	ld b, 1
.countReady
	; Page 1 lives in vBGMap1/$9c00; Page 2 in vBGMap0/$9800.
	ld a, c
	and STATUS_SCREEN_PAGE_MASK
	ld d, vBGMap1 / $100
	cp 2
	jr nz, .destReady
	ld d, vBGMap0 / $100
.destReady
	ld a, 1
	ld [rVBK], a
	ld c, 2
.attrLoop
	ld a, [hli]
	ld e, a
	ld a, c
	ld [de], a
	dec b
	jr nz, .attrLoop
	xor a
	ld [rVBK], a
	; Clear the producer/consumer handshake bit in the same WRAM bank that armed
	; it. Return to bank 2 because GbcVBlankHook clears W2_DrewRowOrColumn next.
	ld a, 1
	ld [rSVBK], a
	ld hl, wStatusScreenPage
	res STATUS_SCREEN_WIPE_ACTIVE_F, [hl]
	ld a, 2
	ld [rSVBK], a
	ret

; Tile-id order for a flipped 7x7 frontpic. coord(1,0) is the left edge; tile 0
; starts at the upper-right and IDs advance down each column, then move left.
; Each byte is the offset inside the 32x32 Window BG map for one tile ID.
StatusScreenPictureAttrOffsets:
	db 7, 39, 71, 103, 135, 167, 199
	db 6, 38, 70, 102, 134, 166, 198
	db 5, 37, 69, 101, 133, 165, 197
	db 4, 36, 68, 100, 132, 164, 196
	db 3, 35, 67, 99, 131, 163, 195
	db 2, 34, 66, 98, 130, 162, 194
	db 1, 33, 65, 97, 129, 161, 193

RefreshPalettesVBlank:
	; REF-351B: an ordinary doorway fade changes BG and OBJ together. Wait
	; until both prepared buffers are ready, then commit both within one VBlank
	; budget so no frame mixes two different fade levels.
	ldh a,[hDoorwayCGBFadeActive]
	and a
	jr z,.normalPaletteRefresh
	ldh a,[rBGP]
	cp $f9
	jr z,.doorwayPaletteBatch
	cp $fe
	jr z,.doorwayPaletteBatch
	cp $ff
	jr nz,.normalPaletteRefresh
.doorwayPaletteBatch
	ld a,[W2_BgPaletteDataModified]
	and a
	ret z
	ld a,[W2_SprPaletteDataModified]
	and a
	ret z
	call .checkScanline
	jr nc,.end
	ld a,$80
	ld [rBGPI],a
	ld c,rBGPD&$ff
	ld hl,W2_BgPaletteDataBuffer
	call .load8
	ld a,$80
	ld [rOBPI],a
	ld c,rOBPD&$ff
	ld hl,W2_SprPaletteDataBuffer
	call .load8
	xor a
	ld [W2_BgPaletteDataModified],a
	ld [W2_SprPaletteDataModified],a
	ret

.normalPaletteRefresh
.checkBgPalettes
	ld a,[W2_BgPaletteDataModified]
	and a
	jr z, .checkSpritePalettes

	; Check there's enough time in vblank
	call .checkScanline
	jr nc,.end

	ld a,$80
	ld [rBGPI],a
	ld c, rBGPD&$ff
	ld hl, W2_BgPaletteDataBuffer
	call .load8

	xor a
	ld [W2_BgPaletteDataModified],a

.checkSpritePalettes
	ld a,[W2_SprPaletteDataModified]
	and a
	jr z, .end

	; Check there's enough time in vblank
	call .checkScanline
	jr nc,.end

	ld a,$80
	ld [rOBPI],a
	ld c, rOBPD&$ff
	ld hl, W2_SprPaletteDataBuffer
	call .load8

	xor a
	ld [W2_SprPaletteDataModified],a

.end
	ret

; Loads 8 palettes. Parameters:
; c = data register (ie. rBGPD)
; hl = source
.load8:
rept 64
	ld a,[hli]
	ld [$ff00+c],a
endr
	ret

; Sets carry flag if there's enough time to load another 8 palettes
.checkScanline
	ld a,[rLY]
	cp $97
	ret nc
	cp $90
	ccf
	ret

; Sets a palette color from palette #b to the index of last 2 bits of a.
; hl points to a buffer to store the palettes at.
; Used in pre-vblank routines.
SetColor:
	push de
	and 3
	add a
	ld d,a
	ld a,b
	add a
	add a
	add a
	add d
	ld d,W2_BgPaletteData>>8
	ld e,a		; de points to W2_BgPaletteData (or SprPaletteData)
	; During ordinary doors, stages F9 and FE read a precomputed, uniformly
	; scaled RGB555 copy. Other fades use the untouched source palettes.
	ldh a,[hDoorwayCGBFadeActive]
	and a
	jr z,.paletteSourceReady
	ldh a,[rBGP]
	cp $f9
	jr z,.scaledPaletteSource
	cp $fe
	jr nz,.paletteSourceReady
	ld a,e
	add LOW(W2_DoorwayFadeOneThirdBuffer)
	ld e,a
.scaledPaletteSource
	ld d,HIGH(W2_DoorwayFadeTwoThirdsBuffer)
.paletteSourceReady

	ld a,[de]
	inc de
	ld [hli],a
	ld a,[de]
	ld [hli],a

	pop de
	ret

SetBlackColor:
	xor a
	ld c,8*8
.loop
	ld [hli],a
	dec c
	jr nz,.loop
	ret

SetWhiteColor:
	ld a,$ff
	ld c,8*8
.loop
	ld [hli],a
	dec c
	jr nz,.loop
	ret


; Prepare the ordinary-door CGB palette copy for the target BGP stage.
; The caller stores the target stage before changing rBGP/rOBP0/rOBP1, so an
; interrupt cannot observe a new DMG mapping with an old scaled RGB buffer.
; RGB555 is little-endian: R=bits 0..4, G=bits 5..9, B=bits 10..14.
DoorwayFadePreparePalette:
	ldh a,[hDoorwayFadeTargetBGP]
	cp $f9
	jr nz,.checkOneThird
	ld hl,DoorwayFadeScaleTwoThirds
	ld de,W2_DoorwayFadeTwoThirdsBuffer
	jr .scalePalette
.checkOneThird
	cp $fe
	ret nz ; E4 uses the original palettes; FF is handled by SetBlackColor.
	ld hl,DoorwayFadeScaleOneThird
	ld de,W2_DoorwayFadeOneThirdBuffer
.scalePalette
	ldh a,[rSVBK]
	ldh [hDoorwayFadeSavedSVBK],a
	ld a,2
	ld [rSVBK],a
	; Save the full table address in WRAM bank 2. The tables live inside the
	; monolithic bank2C section, so inline ALIGN cannot guarantee page alignment.
	ld a,l
	ld [W2_DoorwayFadeScaleTableLow],a
	ld a,h
	ld [W2_DoorwayFadeScaleTableHigh],a
	ld hl,W2_BgPaletteData
	ld c,64 ; 8 BG + 8 OBJ palettes, four RGB555 colors each
.colorLoop
	ld a,[hli]
	ld [W2_DoorwayFadeTempLow],a
	ld a,[hli]
	ld [W2_DoorwayFadeTempHigh],a

	; Red component: low byte bits 0..4.
	push hl
	push de
	ld a,[W2_DoorwayFadeTempLow]
	and $1f
	ld e,a
	ld d,0
	ld a,[W2_DoorwayFadeScaleTableLow]
	ld l,a
	ld a,[W2_DoorwayFadeScaleTableHigh]
	ld h,a
	add hl,de
	ld a,[hl]
	ld [W2_DoorwayFadeTempR],a
	pop de
	pop hl

	; Green component: low byte bits 5..7, then high byte bits 0..1.
	push hl
	push de
	ld a,[W2_DoorwayFadeTempLow]
	srl a
	srl a
	srl a
	srl a
	srl a
	ld e,a
	ld a,[W2_DoorwayFadeTempHigh]
	and 3
	add a
	add a
	add a
	or e
	ld e,a
	ld d,0
	ld a,[W2_DoorwayFadeScaleTableLow]
	ld l,a
	ld a,[W2_DoorwayFadeScaleTableHigh]
	ld h,a
	add hl,de
	ld a,[hl]
	ld [W2_DoorwayFadeTempG],a
	pop de
	pop hl

	; Blue component: high byte bits 2..6.
	push hl
	push de
	ld a,[W2_DoorwayFadeTempHigh]
	srl a
	srl a
	and $1f
	ld e,a
	ld d,0
	ld a,[W2_DoorwayFadeScaleTableLow]
	ld l,a
	ld a,[W2_DoorwayFadeScaleTableHigh]
	ld h,a
	add hl,de
	ld a,[hl]
	ld [W2_DoorwayFadeTempB],a
	pop de
	pop hl

	; Repack the three scaled 5-bit channels into little-endian RGB555.
	push de
	ld a,[W2_DoorwayFadeTempG]
	and 7
	add a
	add a
	add a
	add a
	add a
	ld e,a
	ld a,[W2_DoorwayFadeTempR]
	or e
	ld [W2_DoorwayFadeTempOut],a
	pop de
	ld a,[W2_DoorwayFadeTempOut]
	ld [de],a
	inc de

	push de
	ld a,[W2_DoorwayFadeTempG]
	srl a
	srl a
	srl a
	ld e,a
	ld a,[W2_DoorwayFadeTempB]
	add a
	add a
	or e
	ld [W2_DoorwayFadeTempOut],a
	pop de
	ld a,[W2_DoorwayFadeTempOut]
	ld [de],a
	inc de

	dec c
	jp nz,.colorLoop
	ldh a,[hDoorwayFadeSavedSVBK]
	ld [rSVBK],a
	ret

; Floor-scaled 5-bit channel values. Use a full 16-bit base pointer because
; this file is included in the monolithic bank2C section: an inline ALIGN here
; cannot insert linker-relocatable padding at the current section offset.
DoorwayFadeScaleTwoThirds:
	db 0,0,1,2,2,3,4,4,5,6,6,7,8,8,9,10
	db 10,11,12,12,13,14,14,15,16,16,17,18,18,19,20,20
DoorwayFadeScaleTwoThirdsEnd:
ASSERT DoorwayFadeScaleTwoThirdsEnd - DoorwayFadeScaleTwoThirds == 32

DoorwayFadeScaleOneThird:
	db 0,0,0,1,1,1,2,2,2,3,3,3,4,4,4,5
	db 5,5,6,6,6,7,7,7,8,8,8,9,9,9,10,10
DoorwayFadeScaleOneThirdEnd:
ASSERT DoorwayFadeScaleOneThirdEnd - DoorwayFadeScaleOneThird == 32
