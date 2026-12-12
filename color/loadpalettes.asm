INCLUDE "color/data/map_palettes.asm"
INCLUDE "color/data/map_palette_sets.asm"
INCLUDE "color/data/roofpalettes.asm"

; Load colors for new map and tile placement
LoadTilesetPalette:
	push bc
	push de
	push hl
	ld a,[rSVBK]
	ld d,a
	xor a
	ld [rSVBK],a
	callab JohtoBGFamily393B ; E result survives Bankswitch, D retains former WRAM bank
	ld c,e
	ld a,[wCurMapTileset] ; Located in wram bank 1
	ld b,a
	ld a,$02
	ld [rSVBK],a
	push de ; push previous wram bank

	ld a,1
	ld [W2_TileBasedPalettes],a

	ld a,b ; Get wCurMapTileset
	push af
    ld a, c
    and a
    ld a, b
    jr z, .paletteSet379B
    ld a, c ; override BG family only, retain current tileset assignments
.paletteSet379B
	; FIX-267: retain the high byte of the tileset*8 palette-table offset.
	; ID $20 starts at $0100, not $0000 (the old SLA E wrapped).
	ld l,a
	ld h,0
	add hl,hl ; 2 * ID
	add hl,hl ; 4 * ID
	add hl,hl ; 8 * ID, full 16-bit
	ld de,MapPaletteSets
	add hl,de
	ld d,h
	ld e,l
	ld hl,W2_BgPaletteData ; palette data to be copied to wram at hl
	ld b,$08
.nextPalette
	ld c,$08
	ld a,[de] ; # at de is the palette index for MapPalettes
	inc de
	push de
	ld d,0
	ld e,a
	sla e
	rl d
	sla e
	rl d
	sla e
	rl d
	push hl
	ld hl, MapPalettes
	add hl,de
	ld d,h
	ld e,l ; de now points to map's palette data
	pop hl
.nextColor
	ld a,[de]
	inc de
	ld [hli],a
	dec c
	jr nz,.nextColor
	pop de
	dec b
	jr nz,.nextPalette

	; Start copying palette assignments
	pop af	; Retrieve wCurMapTileset
    cp JOHTO_SILVER_HOUSE
    jr c, .legacyAssignments385C
    sub JOHTO_SILVER_HOUSE
    ld l, a
    ld h, 0
    add hl, hl
    ld de, .nativePalettePointers395A
    add hl, de
    ld a, [hli]
    ld h, [hl]
    ld l, a
.silverAssignments385C
    ld de, W2_TilesetPaletteMap
    ld bc, $60
    ld a, BANK(JohtoSilverHousePalette385C)
    call FarCopyData2
    ld hl, W2_TilesetPaletteMap + $60
    jr .assignmentsDone385C
.nativePalettePointers395A
    dw JohtoSilverHousePalette385C
    dw JohtoSilverCavePalette385C
    dw JohtoSilverCavePalette385C
    dw JohtoTowerPalette387A
    dw JohtoTinTraditionalPalette388A
    dw JohtoLighthousePalette389A
    dw JohtoAlphFacilityPalette390A
    dw JohtoAlphRuinsPalette390A
    dw JohtoRocketUndergroundPalette391A
    dw JohtoRadioPalette392A
    dw JohtoUndergroundGatePalette393A
    dw JohtoDeptPalette394A
    dw JohtoPortPalette395A
    dw JohtoNewBarkLabPalette397A
    dw JohtoNewBarkPlayersHousePalette397A
    dw JohtoNewBarkPlayersRoomPalette397A
    dw JohtoMagnetStation401APalette
    dw JohtoGameCorner401APalette
    dw JohtoDept6FPalette409A
    dw JohtoDeptRoofPalette409A
    dw JohtoTowerOutsidePalette410C
    dw JohtoTowerLobbyPalette410C
    dw JohtoAlphItemRoomPalette412B
    dw JohtoAlphKabutoWordRoomPalette412B
    dw JohtoAlphOmanyteWordRoomPalette412B
    dw JohtoAlphAerodactylWordRoomPalette412B
    dw JohtoAlphHoOhWordRoomPalette412B
    dw JohtoAlphPuzzlePalette412C
    dw JohtoCenterLinkPalette413

.legacyAssignments385C
	ld hl,$0000
	cp $00
	jr z,.doneMultiplication
	ld c,a
	ld de,$0060	; Each palette assignment takes $60 bytes
.addLoop
	add hl,de
	dec c
	jr nz,.addLoop
.doneMultiplication:
	ld bc, MapPaletteAssignments
	add hl,bc
    ld de, W2_TilesetPaletteMap
    ld bc, $60
    ld a, BANK(MapPaletteAssignments)
    call FarCopyData2
    ld hl, W2_TilesetPaletteMap + $60

.assignmentsDone385C
	; HAX: set route gate roofs (outside the tileset) to GRAY
	xor a ; GRAY
	rept 8
	ld [hli], a
	endr

	; Set the remaining values to CRYS_TEXTBOX for text
	ld b,$98 ;a0 - 8
	ld a,7;CRYS_TEXTBOX
.fillLoop
	ld [hli],a
	dec b
	jr nz,.fillLoop

	; There used to be special-case code for tile $78 here (pokeball in pc), but now
	; it uses palette 7 as well. Those areas still need to load the variant of the
	; textbox palette (PC_POKEBALL_PAL).

	; Switch to wram bank 1 just to read wCurMap
	xor a
	ld [rSVBK],a
	ld a,[wCurMap]
	ld b,a
	ld a,2
	ld [rSVBK],a

	; b holds the current Map ID
	; There used to be code here to hard-code different palette assignments in Celadon Mart
	; They were removed, as they do not apply to the new tileset
	; Any new map-specific overrides could be added here

    ; Restore Gold RGB5 roof colors for the local Johto map group.
    ; The GBC background roof lives in palette six; no map recolor for Kanto.
    call ApplyJohtoGoldRoofPalette269

	; Retrieve former wram bank
	pop af
	ld b,a

	xor a
	ld [rSVBK],a
	ld a,[wCurMapTileset]
	ld c,a

	ld a,b
	ld [rSVBK],a ; Restore previous wram bank

	ld a,c
	and a ; Check whether tileset 0 is loaded
	call z, LoadTownPalette
	cp PLATEAU ; tileset 0 isn't the only outside tileset
	call z, LoadTownPalette

	; Snowy 模式只覆盖与普通版不同的调色板和 tile palette 分配。
	callba ApplySnowPaletteOverrides

	; Gold darkness is not merely a DMG BGP remap. Source color 2 is
	; chosen by $FE for BG color 0. Keep the Gold yellow exit visible.
	call ApplyJohtoUnlitDarkCaveBGP374E

	pop hl
	pop de
	pop bc
	ret

 ; This helper is entered with WRAM bank 2 selected and leaves it selected.
ApplyJohtoGoldRoofPalette269:
    xor a
    ld [rSVBK],a
    ld a,[wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz,.done
    ld a,[wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz,.done
    ld a,[wCurMapTileset]
    cp JOHTO_BATTLE_TOWER_OUTSIDE
    jp z,.cianwood
    cp JOHTO_PILOT
    jp z,.select
    cp JOHTO_MODERN
    jp nz,.done
.select
    ld a,[wCurLocalMapID]
    cp JOHTO_ROUTE_33_LOCAL_ID
    jp z,.azalea
    cp JOHTO_AZALEA_TOWN_LOCAL_ID
    jp z,.azalea
    cp JOHTO_ROUTE_34_LOCAL_ID
    jp z,.goldenrod
    cp JOHTO_GOLDENROD_CITY_LOCAL_ID
    jp z,.goldenrod
    cp JOHTO_VIOLET_CITY_LOCAL_ID
    jp z,.violet
    cp JOHTO_ROUTE_32_LOCAL_ID
    jp z,.violet
    cp JOHTO_ROUTE_36_LOCAL_ID
    jp z,.violet
    cp JOHTO_ROUTE_42_LOCAL_ID
    jp z,.route42
    cp JOHTO_MAHOGANY_TOWN_LOCAL_ID
    jp z,.route42
    ; REF-323: Route44 shows the adjacent Mahogany roofs during the eastward scroll.
    cp JOHTO_ROUTE_44_LOCAL_ID
    jp z,.route42
    cp JOHTO_ROUTE_40_LOCAL_ID
    jp z,.cianwood
    cp JOHTO_ROUTE_41_LOCAL_ID
    jp z,.cianwood
    cp JOHTO_CIANWOOD_CITY_LOCAL_ID
    jp z,.cianwood
    cp JOHTO_CHERRYGROVE_LOCAL_ID
    jp z,.cherrygrove
    cp JOHTO_ROUTE_30_LOCAL_ID
    jp z,.cherrygrove
    cp JOHTO_ROUTE_31_LOCAL_ID
    jp z,.cherrygrove
    cp JOHTO_NEW_BARK_LOCAL_ID
    jp z,.newbark
    cp JOHTO_ROUTE_29_LOCAL_ID
    jp nz,.done
.newbark
    ld de,JohtoNewBarkRoofPalette269
    jp .copy
.cherrygrove
    ld de,JohtoCherrygroveRoofPalette269
    jp .copy
.violet
    ld de,JohtoVioletRoofPalette269
    jp .copy
.azalea
    ld de,JohtoAzaleaRoofPalette269
    jp .copy
.goldenrod
    ld de,JohtoGoldenrodRoofPalette269
    jp .copy
.cianwood
    ld de,JohtoCianwoodRoofPalette299
    jp .copy
.route42
    ld de,JohtoRoute42RoofPalette300
.copy
    ld a,2
    ld [rSVBK],a
    ld hl,W2_BgPaletteData + 6 * 8
    ld b,8
.loop
    ld a,[de]
    ld [hli],a
    inc de
    dec b
    jp nz,.loop
    ret
.done
    ld a,2
    ld [rSVBK],a
    ret

 ; REF-374E: Only the two active Johto Dark Cave maps in the unlit state.
; The usual $FE BGP maps BG color 0 to source color 2 and colors 1-3 to
; source color 3. Gold DARKNESS uses near-black color 0 for other cave pals,
; but a bright (30,30,11) yellow color 0 for the exit hint. Palette 7 is
; the textbox and is intentionally excluded from the dark cave override.
; Source palettes are freshly rebuilt by LoadTilesetPalette, so Flash/map exit
; can restore the normal CAVE colors without a persistent palette cache.
ApplyJohtoUnlitDarkCaveBGP374E:
	push de ; only pop after restoring the caller's WRAM bank
	ld a, [rSVBK]
	ld d, a ; D stores the original bank; do not clobber it in the loop
	xor a
	ld [rSVBK], a
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jp nz, .done
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .done
	ld a, [wCurMapTileset]
	cp JOHTO_DARK_CAVE
	jr nz, .done
	ld a, [wCurLocalMapID]
	cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
	jr z, .checkDark
	cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
	jr nz, .done
.checkDark
	ld a, [wMapPalOffset]
	cp 12
	jr nz, .done
	ld a, 2
	ld [rSVBK], a
	ld hl, W2_BgPaletteData + 4 ; BG palette 0, source RGB5 color 2
	ld b, 7 ; slots 0..6, excluding textbox 7
	ld c, 0
.loop
	ld a, c
	cp PAL_BG_YELLOW
	jr z, .yellow
	; RGB5 (1,1,2) = $0821 (little endian)
	ld a, $21
	ld [hli], a
	ld a, $08
	jr .finishColor
.yellow
	; RGB5 (30,30,11) = $2bde (Gold DARKNESS yellow)
	ld a, $de
	ld [hli], a
	ld a, $2b
.finishColor
	ld [hl], a
	; Next palette color 2: seven increments from the high byte.
	rept 7
		inc hl
	endr
	inc c
	dec b
	jr nz, .loop
	ld a, 1
	ld [W2_ForceBGPUpdate], a
.done
	ld a, d
	ld [rSVBK], a
	pop de
	ret

; Gold gfx/tilesets/roofs.pal; RGB5 units (do not interpolate).
JohtoNewBarkRoofPalette269:
    RGB 27,31,27
    RGB 20,31,14
    RGB 11,23,05
    RGB 07,07,07
JohtoCherrygroveRoofPalette269:
    RGB 27,31,27
    RGB 31,14,28
    RGB 31,05,21
    RGB 07,07,07
JohtoVioletRoofPalette269:
    RGB 27,31,27
    RGB 24,14,31
    RGB 13,07,21
    RGB 07,07,07
JohtoAzaleaRoofPalette269:
    RGB 27,31,27
    RGB 22,20,10
    RGB 17,14,03
    RGB 07,07,07
JohtoGoldenrodRoofPalette269:
    RGB 27,31,27
    RGB 25,25,00
    RGB 20,17,08
    RGB 07,07,07
JohtoCianwoodRoofPalette299:
    RGB 27,31,27
    RGB 15,10,31
    RGB 07,05,15
    RGB 07,07,07
JohtoRoute42RoofPalette300:
    RGB 27,31,27
    RGB 12,19,00
    RGB 06,10,00
    RGB 07,07,07

; Towns have different roof colors while using the same tileset
LoadTownPalette:
	ld a,[rSVBK]
	ld b,a
	xor a
	ld [rSVBK],a

	; Get the current map.
	ld a,[wCurMap]
	ld c,a
	cp MT_MOON_SQUARE ; Uses Pewter City roof
	jr nz, .notMtMoonSquare
	ld c, PEWTER_CITY
.notMtMoonSquare
	cp ROUTE_6 ; Route 6 has 2 rows in saffron city; check if player is there or not.
	jr nz, .notRoute6
	ld a,[wYCoord]
	cp 2
	jr nc, .notRoute6
	ld c,SAFFRON_CITY
.notRoute6
	ld a,c
	add a
	ld c,a

	ld a,$02
	ld [rSVBK],a
	push bc ; push previous wram bank

	push de
	push hl
	ld hl, RoofPalettes
	ld b, 0
	add hl, bc
	ld e, [hl]
	inc hl
	ld d, [hl]
	ld hl, W2_BgPaletteData + $32
	ld b,$04
.copyLoop
	ld a,[de]
	inc de
	ld [hli],a
	dec b
	jr nz,.copyLoop
	pop hl
	pop de

	ld a, [wCurMap]
	ld [W2_TownMapLoaded],a

	pop af
	ld [rSVBK],a ; Restore wram bank
	ret
