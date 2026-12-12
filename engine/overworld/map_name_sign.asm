; SHIP-5.19.57
; Crystal-style map-name sign for Red++ / Blue++.
;
; The sign follows the player's physical map landmark rather than Fly/Town Map POI
; aliases. Residential interiors keep their own names; ordinary Marts and Pokecenters
; inherit the surrounding area; neutral transit maps keep the previous landmark.
; Named multi-floor sites retain floor identities where they help navigation.
; MAPFLOOR-5.19.42 added a separate floor identity without duplicating Town Map names.
; MAPFLOOR-5.19.46 expands the same table to Pokemon Tower, Pokemon Mansion, and
; Team Rocket HQ, including B1F-B4F basement suffixes while elevators remain neutral.
; MAPFLOOR-5.19.48 fixes the Mansion B1F separator check.
; MAPFLOOR-5.19.49 gives Rocket Game Corner its own map-sign identity instead of
; treating the room as neutral between Celadon City and Team Rocket HQ.
; MAPFLOOR-5.19.50 adds Safari Zone area identities and floor labels for the main
; multi-level caves while keeping Safari rest/secret houses as transit interiors.
; BLDG-5.19.52 adds floor identities for Celadon Dept. Store, Celadon Mansion,
; and Pewter Museum while keeping the Dept. Store elevator as a transit map.
; ISLE-5.19.55 gives Faraway Island, Southern Island, and Navel Rock explicit
; map-sign identities instead of falling through AreaUnknownText.
; SHIP-5.19.56 gives S.S. Anne real deck/floor identities; cabin maps inherit
; their parent floor while Bow, Kitchen, and Captain remain distinct landmarks.
; SHIP-5.19.57 shortens the three room/deck labels and treats Vermilion Dock
; as a neutral bridge so Vermilion City appears only after reaching the city map.
;
; BG/window graphics are deliberately kept in CGB VRAM bank 1. Bank 0 remains owned
; by the normal overworld tiles, textbox/roof graphics, and NPC walking frames.

DEF MAP_NAME_SIGN_ATTR        EQU PAL_BG_TEXT | (1 << OAM_TILE_BANK) | (1 << OAM_PRIORITY)
DEF MAP_NAME_SIGN_BASEMENT       EQU 1 << 7
DEF MAP_NAME_SIGN_SPECIAL        EQU 1 << 6 ; private non-floor identity namespace
DEF MAP_NAME_SIGN_GAME_CORNER    EQU MAP_NAME_SIGN_SPECIAL | 0
DEF MAP_NAME_SIGN_SAFARI_CENTER  EQU MAP_NAME_SIGN_SPECIAL | 1
DEF MAP_NAME_SIGN_SAFARI_EAST    EQU MAP_NAME_SIGN_SPECIAL | 2
DEF MAP_NAME_SIGN_SAFARI_NORTH   EQU MAP_NAME_SIGN_SPECIAL | 3
DEF MAP_NAME_SIGN_SAFARI_WEST    EQU MAP_NAME_SIGN_SPECIAL | 4
DEF MAP_NAME_SIGN_FARAWAY_ISLAND EQU MAP_NAME_SIGN_SPECIAL | 5
DEF MAP_NAME_SIGN_SOUTHERN_ISLAND EQU MAP_NAME_SIGN_SPECIAL | 6
DEF MAP_NAME_SIGN_NAVEL_ROCK     EQU MAP_NAME_SIGN_SPECIAL | 7
DEF MAP_NAME_SIGN_SS_ANNE_BOW     EQU MAP_NAME_SIGN_SPECIAL | 8
DEF MAP_NAME_SIGN_SS_ANNE_KITCHEN EQU MAP_NAME_SIGN_SPECIAL | 9
DEF MAP_NAME_SIGN_SS_ANNE_CAPTAIN EQU MAP_NAME_SIGN_SPECIAL | 10
; REF-374Z: shift both 1F Outside/Inside single-line signs one tile right;
; B1F, 2F and other map signs keep their usual centering.
DEF MAP_NAME_SIGN_MORTAR_OUTSIDE EQU MAP_NAME_SIGN_SPECIAL | 11
DEF MAP_NAME_SIGN_MORTAR_INSIDE  EQU MAP_NAME_SIGN_SPECIAL | 12
DEF MAP_NAME_SIGN_LEAGUE_LORELEI EQU MAP_NAME_SIGN_SPECIAL | 13
DEF MAP_NAME_SIGN_LEAGUE_BRUNO EQU MAP_NAME_SIGN_SPECIAL | 14
DEF MAP_NAME_SIGN_LEAGUE_AGATHA EQU MAP_NAME_SIGN_SPECIAL | 15
DEF MAP_NAME_SIGN_LEAGUE_LANCE EQU MAP_NAME_SIGN_SPECIAL | 16
DEF MAP_NAME_SIGN_LEAGUE_CHAMPION EQU MAP_NAME_SIGN_SPECIAL | 17
DEF MAP_NAME_SIGN_LEAGUE_HALL_OF_FAME EQU MAP_NAME_SIGN_SPECIAL | 18
; Text scratch starts after the 20x4 frame in wTileMapBackup2.
; Do not define this with EQU: wTileMapBackup2 is a relocatable WRAM label in RGBDS 0.5.2.

LoadMapNameSignGFX::
; Called by LoadMapData with the LCD disabled. Keep a private copy of the normal
; font/textbox graphics in VRAM bank 1 so the popup never overwrites overworld VRAM.
; InterruptWrapper does not preserve rVBK, so mask all interrupt sources while
; bank 1 is selected instead of changing the caller's IME state with di/ei.
	ld a, [rIE]
	push af
	xor a
	ld [rIE], a
	ld a, 1
	ld [rVBK], a
	call LoadFontTilePatterns
	call LoadTextBoxTilePatterns
	xor a
	ld [rVBK], a
	pop af
	ld [rIE], a
	ret

PrimeMapNameSignForWarpPad::
; MAPFLOOR-5.19.44: warp-pad destinations are already loaded before EnterMapAnim.
; Prime the destination sign before the target floor fades in, so sprites/background
; details at the bottom cannot appear briefly before the Window covers them.
; Fly also uses wd732 bit 3, so keep Fly timing unchanged via wFlags_D733 bit 7.
	ld a, [wd732]
	bit 3, a
	ret z
	ld a, [wFlags_D733]
	bit 7, a
	ret nz
	; Postpone the warp-pad name Window until after the Flash Yes/No
	; dialogue. Fly retains its established early-sign behavior.
	ld a, [wFlashCaveVisitState]
	bit 7, a
	ret nz
	jp UpdateMapNameSign

; REF-375Q: draw only the new landmark's sign while Flash already owns
; the text Window. This is a pure name-resolution/render entry, NOT a call
; to UpdateMapNameSign (which would recurse into the Flash question).
; The sign uses VRAM bank 1 glyphs; after the VBlank transfer it can remain
; visible while CloseTextDisplay reloads bank 0 map and sprite graphics.
FlashPromptPrepareMapNameSign375Q::
	; Stop the text engine's continuous bank-0 Window transfers before
	; publishing the bank-1 sign, or the next VBlank would overwrite it.
	xor a
	ld [H_AUTOBGTRANSFERENABLED],a
	ld [wMapNameSignTimer],a
	ld hl,wFlashCaveVisitState
	res 6,[hl]
	; Reuse just the already-established name resolution/drawing branch.
	; Do not invoke the outer prompt/timer-entry logic recursively.
	call UpdateMapNameSign.mapChanged
	ld a,[wMapNameSignTimer]
	and a
	ret z ; no sign: let the standard close hide the text Window
	ld hl,wFlashCaveVisitState
	set 6,[hl] ; one-shot permission to preserve the prepared Window
	ret

UpdateMapNameSign::
	; A pending Flash question completes its own text/sprite restore.
	; If it prepared a sign, the outer frame only decrements its timer.
	callab JohtoFlashEntryPrompt375N
; Called once per normal overworld frame.
; A raw map change triggers a fresh Town Map landmark lookup; the popup appears only
; when the resolved name pointer actually changes.
	ld a, [wMapNameSignNamePtr + 1]
	and a
	jr z, .mapChanged ; WRAM starts at 0, so initialize even if the first map ID is 0

	call .GetIdentityKey
	ld b, a
	ld a, [wMapNameSignLastMap]
	cp b
	jr nz, .mapChanged
	ld a, [wCurRegion]
	ld b, a
	ld a, [wMapNameSignLastRegion]
	cp b
	jr nz, .mapChanged

	ld a, [wMapNameSignTimer]
	and a
	ret z

	; Menus/dialogue/field effects also own the Window. If another owner moved it,
	; do not resurrect a stale map sign when normal overworld control resumes.
	ld a, [H_AUTOBGTRANSFERENABLED]
	and a
	jr nz, .cancel
	ld a, [hWY]
	cp MAP_NAME_SIGN_Y
	jr nz, .cancel
	ld a, [rWY]
	cp MAP_NAME_SIGN_Y
	jr nz, .cancel

	ld hl, wMapNameSignTimer
	dec [hl]
	ret nz
	jr .hide
.GetIdentityKey
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .legacyIdentityKey
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .legacyIdentityKey
	; Keep the entire 0..255 stable local ID. Region is tracked in a
	; separate runtime-only byte, never encoded in this one-byte key.
	ld a, [wCurLocalMapID]
	ret
.legacyIdentityKey
	ld a, [wCurMap]
	ret

.hide
	ld a, SCREEN_HEIGHT_PIXELS
	ld [hWY], a
	ld [rWY], a
	ret

.cancel
	xor a
	ld [wMapNameSignTimer], a
	jr .hide

.mapChanged
	; REF-408: inspect the previous raw identity BEFORE overwriting it.
	; The carry result survives the existing identity bookkeeping via AF.
	call .IsAreaRoomReturn408B
	push af
	call .GetIdentityKey
	ld [wMapNameSignLastMap], a
	ld a, [wCurRegion]
	ld [wMapNameSignLastRegion], a
	pop af
	jr nc, .normalMapChanged408B
	; Store the parent area's identity, not the room's: re-entry must show
	; the room again and an ensuing outdoor transition must compare normally.
	call .ResolvePhysicalLandmark
	jp .storeWithoutShowing
.normalMapChanged408B
	; MAPSIGN-5.19.41: do not hide an already-visible sign before we know what
	; the new effective landmark is. If the new map needs another sign, keep the
	; Window at Y=112 and atomically replace its four rows during VBlank. This
	; matches Crystal's continuous frame behavior when crossing landmarks.
	; MAPSIGN-5.19.40: transit maps inherit the previous effective landmark.
	; This prevents same-route gates (Route 12/15/16/18, etc.) from forcing a
	; duplicate route popup when the player exits on either side. The Celadon
	; Dept. Store elevator remains neutral between the building's real floors.
	call .IsNeutralMap
	jr nz, .resolveLandmark
	ld a, [wMapNameSignNamePtr + 1]
	and a
	jp nz, .cancel ; already initialized: preserve the previous effective landmark

	; Loading a save directly inside a neutral map still needs a stable initial
	; landmark. Resolve its physical surroundings once, but never display it.
	; B returns the optional floor identity (0 = none).
	call .ResolvePhysicalLandmark
	jp .storeWithoutShowing

.resolveLandmark
	; MAPFLOOR: HL is the shared base name and B is a separate floor tag.
	; The tag makes movement between floors a real sign transition without needing
	; duplicate Town Map names for every floor.
	call .ResolvePhysicalLandmark

	ld a, [wMapNameSignNamePtr + 1]
	and a
	jr z, .storeWithoutShowing

	ld a, [wMapNameSignNamePtr]
	cp l
	jr nz, .newLandmark
	ld a, [wMapNameSignNamePtr + 1]
	cp h
	jr nz, .newLandmark
	ld a, [wMapNameSignFloor]
	cp b
	jr nz, .newLandmark
	; The resolved region key already distinguishes 1F Outside/Inside.
	; Same-name/same-floor map transfers keep the no-duplicate rule.
	jp .sameLandmark

.newLandmark
	ld a, l
	ld [wMapNameSignNamePtr], a
	ld a, h
	ld [wMapNameSignNamePtr + 1], a
	ld a, b
	ld [wMapNameSignFloor], a

	; Match Crystal's notable no-sign landmarks where this project has an
	; equivalent Town Map name. Unknown pseudo locations are also never shown.
	ld de, AreaUnknownText
	call .CompareNamePointer
	jp z, .cancel
	ld de, UndergroundPathName
	call .CompareNamePointer
	jp z, .cancel
	ld de, IndigoPlateauName
	call .CompareNamePointer
	jp z, .cancel

	; The resolved name itself lives in bank $1c. Copy a bounded 20-byte window
	; into private scratch just after the 4-row frame, then flatten Town Map's '_'
	; line break locally. This avoids clobbering the globally shared wBuffer.
	; This keeps the nearly-full bank $1c completely untouched.
	call .CopyMapNameToBuffer
	call .BuildMapNameSign
	call .CopyMapNameSignToWindow
	ld a, MAP_NAME_SIGN_FRAMES
	ld [wMapNameSignTimer], a
	ret

.storeWithoutShowing
	ld a, l
	ld [wMapNameSignNamePtr], a
	ld a, h
	ld [wMapNameSignNamePtr + 1], a
	ld a, b
	ld [wMapNameSignFloor], a
.sameLandmark
	; Same/neutral/no-sign transitions should still retire an old popup immediately.
	jp .cancel

.CompareNamePointer
; Compare current landmark pointer in wMapNameSignNamePtr against DE.
	ld a, [wMapNameSignNamePtr]
	cp e
	ret nz
	ld a, [wMapNameSignNamePtr + 1]
	cp d
	ret

.ResolvePhysicalLandmark
; Resolve the map-name sign from the real loaded map.
; out: HL = base landmark name pointer, B = optional floor identity (0 = none).
; MAPFLOOR-5.19.46 uses one shared table for supported multi-floor indoor sites.
; bit 7 of B marks a basement floor; normal floors use the low bits. 5.19.49
; reserves bit 6 as a private Game Corner identity tag with no floor suffix.
	call .ResolveKnownFloor
	ret c
	; P6-GATE-005: $FC is only the shared runtime handle, not a real
	; Kanto Town Map selector. Resolve the active Johto landmark by its
	; stable local ID, with text resident in this map-sign bank.
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jp nz, .resolveLegacyLandmark
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jp nz, .resolveLegacyLandmark
	ld a, [wCurLocalMapID]
    ld e, a
    callab JohtoCenterLocation413
    ld a, e
    cp JOHTO_VIOLET_MART_LOCAL_ID
    jp z, .johtoViolet
    cp JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID
    jp z, .johtoViolet131399A
    cp JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoViolet132399A
    cp JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID
    jp z, .johtoViolet134399A
    cp JOHTO_CHARCOAL_KILN_LOCAL_ID
    jp z, .johtoAzalea136400A
    cp JOHTO_AZALEA_MART_LOCAL_ID
    jp z, .johtoAzalea
    cp JOHTO_KURTS_HOUSE_LOCAL_ID
    jp z, .johtoAzalea138400A
    cp JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID
    jp z, .johtoGoldenrod141401A
    cp JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID
    jp z, .johtoGoldenrod142401A
    cp JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID
    jp z, .johtoGoldenrod143401A
    cp JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID
    jp z, .johtoGoldenrod144401A
    cp JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID
    jp z, .johtoGoldenrod145401A
    cp JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoGoldenrod147401A
    cp JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID
    jp z, .johtoGoldenrod148401A
    cp JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID
    jp z, .johtoGoldenrod156401A
    cp JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoEcruteak161402A
    cp JOHTO_DANCE_THEATER_LOCAL_ID
    jp z, .johtoEcruteak162402A
    cp JOHTO_ECRUTEAK_MART_LOCAL_ID
    jp z, .johtoEcruteak
    cp JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID
    jp z, .johtoEcruteak165402A
    cp JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID
    jp z, .johtoOlivine32403A
    cp JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID
    jp z, .johtoOlivine33403A
    cp JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoOlivine34403A
    cp JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID
    jp z, .johtoOlivine35403A
    cp JOHTO_OLIVINE_CAFE_LOCAL_ID
    jp z, .johtoOlivine36403A
    cp JOHTO_OLIVINE_MART_LOCAL_ID
    jp z, .johtoOlivine
    cp JOHTO_ROUTE_39_BARN_LOCAL_ID
    jp z, .johtoOlivine38403A
    cp JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID
    jp z, .johtoOlivine39403A
    cp JOHTO_MANIAS_HOUSE_LOCAL_ID
    jp z, .johtoCianwood40404A
    cp JOHTO_CIANWOOD_PHARMACY_LOCAL_ID
    jp z, .johtoCianwood43404A
    cp JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID
    jp z, .johtoCianwood44404A
    cp JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID
    jp z, .johtoTower410C
    cp JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    jp z, .johtoTower410C
    cp JOHTO_POKE_SEERS_HOUSE_LOCAL_ID
    jp z, .johtoSeer409C
    cp JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoCianwood45404A
    cp JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoMahoganyHouse75405A
    cp JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID
    jp z, .johtoMahoganyHouse78405A
    cp JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID
    jp z, .johtoMahoganyHouse79405A
    cp JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoBlackthornHouse82406A
    cp JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID
    jp z, .johtoBlackthornHouse83406A
    cp JOHTO_BLACKTHORN_MART_LOCAL_ID
    jp z, .johtoBlackthorn
    cp JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID
    jp z, .johtoBlackthornHouse86406A
    cp JOHTO_DAY_CARE_LOCAL_ID
    jp z, .johtoGoldenrod157401A
    cp JOHTO_CHERRYGROVE_MART_LOCAL_ID
    jp z, .johtoCherrygrove
    cp JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoCherry124398A
    cp JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID
    jp z, .johtoCherry126398A
    cp JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID
    jp z, .johtoCherry127398A
    cp JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID
    jp z, .johtoCherry128398A
    cp JOHTO_ELMS_LAB_LOCAL_ID
    jp z, .johtoNewBarkLab397A
    cp JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID
    jp z, .johtoNewBarkHome397A
    cp JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID
    jp z, .johtoNewBarkHome397A
    cp JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID
    jp z, .johtoNewBarkNeighbor397A
    cp JOHTO_ELMS_HOUSE_LOCAL_ID
    jp z, .johtoNewBarkElmHouse397A
	cp JOHTO_NEW_BARK_LOCAL_ID
	jp z, .johtoNewBark
	cp JOHTO_ROUTE_29_LOCAL_ID
	jp z, .johtoRoute29
	cp JOHTO_CHERRYGROVE_LOCAL_ID
	jp z, .johtoCherrygrove
	cp JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID
	jp z, .johtoGuideGentsHouse408C
	cp JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID
	jp z, .johtoCherrygrove
	cp JOHTO_ROUTE_30_LOCAL_ID
	jp z, .johtoRoute30
	cp JOHTO_ROUTE_31_LOCAL_ID
	jp z, .johtoRoute31
	cp JOHTO_VIOLET_CITY_LOCAL_ID
	jp z, .johtoViolet
	cp JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID
	jp z, .johtoViolet
	cp JOHTO_ROUTE_32_LOCAL_ID
	jp z, .johtoRoute32
	cp JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID
	jp z, .johtoRoute32
    cp JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID
    jp z, .johtoAlphResearch393C
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jp z, .johtoAlphKabuto393C
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID
    jp z, .johtoAlphOmanyte393C
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID
    jp z, .johtoAlphAerodactyl393C
    cp JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID
    jp z, .johtoAlphHoOh393C
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID
    jp z, .johtoAlphInner393C
    cp JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    jp z, .johtoAlphItem413G
    cp JOHTO_RUINS_OF_ALPH_KABUTO_WORD_ROOM_LOCAL_ID
    jp z, .johtoAlphWord413G
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_ITEM_ROOM_LOCAL_ID
    jp z, .johtoAlphItem413G
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_WORD_ROOM_LOCAL_ID
    jp z, .johtoAlphWord413G
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_ITEM_ROOM_LOCAL_ID
    jp z, .johtoAlphItem413G
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_WORD_ROOM_LOCAL_ID
    jp z, .johtoAlphWord413G
    cp JOHTO_RUINS_OF_ALPH_HO_OH_ITEM_ROOM_LOCAL_ID
    jp z, .johtoAlphItem413G
    cp JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID
    jp z, .johtoAlphWord413G
	cp JOHTO_RUINS_OF_ALPH_LOCAL_ID
	jp z, .johtoRuins
	cp JOHTO_ROUTE_36_LOCAL_ID
	jp z, .johtoRoute36
	cp JOHTO_UNION_CAVE_1F_LOCAL_ID
	jp z, .johtoUnionCave1F
	cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
	jp z, .johtoUnionCaveB1F
	cp JOHTO_UNION_CAVE_B2F_LOCAL_ID
	jp z, .johtoUnionCaveB2F
	cp JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID
	jp z, .johtoSlowpokeWellB1F
	cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID
	jp z, .johtoSlowpokeWellB2F
	cp JOHTO_BURNED_TOWER_1F_LOCAL_ID
	jp z, .johtoBurnedTower1F
	cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID
	jp z, .johtoBurnedTowerB1F
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jp z, .johtoDarkCave
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jp z, .johtoDarkCave
    cp JOHTO_ICE_PATH_1F_LOCAL_ID
    jp z, .johtoIcePath
    cp JOHTO_ICE_PATH_B1F_LOCAL_ID
    jp z, .johtoIcePathB1F
    cp JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID
    jp z, .johtoIcePathB2F
    cp JOHTO_ICE_PATH_B3F_LOCAL_ID
    jp z, .johtoIcePathB3F
    cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID
    jp z, .johtoIcePathB2F
	cp JOHTO_ROUTE_33_LOCAL_ID
	jp z, .johtoRoute33
	cp JOHTO_AZALEA_TOWN_LOCAL_ID
	jp z, .johtoAzalea
	cp JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID
	jp z, .johtoAzalea
	cp JOHTO_ILEX_FOREST_LOCAL_ID
	jp z, .johtoIlex
	cp JOHTO_ROUTE_34_LOCAL_ID
	jp z, .johtoRoute34
    ; REF-408: exterior GYM signage identifies these buildings; inherit the host city.
    cp JOHTO_VIOLET_GYM_LOCAL_ID
    jp z, .johtoViolet
    cp JOHTO_AZALEA_GYM_LOCAL_ID
    jp z, .johtoAzalea
    cp JOHTO_GOLDENROD_GYM_LOCAL_ID
    jp z, .johtoGoldenrod
    cp JOHTO_ECRUTEAK_GYM_LOCAL_ID
    jp z, .johtoEcruteak
    cp JOHTO_CIANWOOD_GYM_LOCAL_ID
    jp z, .johtoCianwood
    cp JOHTO_OLIVINE_GYM_LOCAL_ID
    jp z, .johtoOlivine
    cp JOHTO_MAHOGANY_GYM_LOCAL_ID
    jp z, .johtoMahogany
    cp JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID
    jp z, .johtoBlackthorn
    cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
    jp z, .johtoBlackthorn
    cp JOHTO_OLIVINE_PORT_LOCAL_ID
    jp z, .johtoShip60395A
    cp JOHTO_VERMILION_PORT_LOCAL_ID
    jp z, .johtoShip207395A
    cp JOHTO_FAST_SHIP_1F_LOCAL_ID
    jp z, .johtoShip208395A
    cp JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID
    jp z, .johtoShip209395A
    cp JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID
    jp z, .johtoShip210395A
    cp JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID
    jp z, .johtoShip211395A
    cp JOHTO_FAST_SHIP_B1F_LOCAL_ID
    jp z, .johtoShip212395A
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jp z, .johtoDept149394A
    cp JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID
    jp z, .johtoDept150394A
    cp JOHTO_GOLDENROD_DEPT_STORE_3F_LOCAL_ID
    jp z, .johtoDept151394A
    cp JOHTO_GOLDENROD_DEPT_STORE_4F_LOCAL_ID
    jp z, .johtoDept152394A
    cp JOHTO_GOLDENROD_DEPT_STORE_5F_LOCAL_ID
    jp z, .johtoDept153394A
    cp JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID
    jp z, .johtoDeptRoof409A
    cp JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID
    jp z, .johtoDept154394A
    cp JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID
    jp z, .johtoUnder186393A
    cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID
    jp z, .johtoUnderSwitch393C
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    jp z, .johtoUnder188393A
    cp JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID
    jp z, .johtoUnder189393A
    cp JOHTO_RADIO_TOWER_1F_LOCAL_ID
    jp z, .johtoRadio179392A
    cp JOHTO_RADIO_TOWER_2F_LOCAL_ID
    jp z, .johtoRadio180392A
    cp JOHTO_RADIO_TOWER_3F_LOCAL_ID
    jp z, .johtoRadio181392A
    cp JOHTO_RADIO_TOWER_4F_LOCAL_ID
    jp z, .johtoRadio182392A
    cp JOHTO_RADIO_TOWER_5F_LOCAL_ID
    jp z, .johtoRadio183392A
	cp JOHTO_GOLDENROD_CITY_LOCAL_ID
	jp z, .johtoGoldenrod
	cp JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID
	jp z, .johtoGoldenrod
	cp JOHTO_ROUTE_35_LOCAL_ID
	jp z, .johtoRoute35
	cp JOHTO_ROUTE_37_LOCAL_ID
	jp z, .johtoRoute37
	cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
	jp z, .johtoEcruteak
	cp JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID
	jp z, .johtoEcruteak
	cp JOHTO_ROUTE_38_LOCAL_ID
	jp z, .johtoRoute38
	cp JOHTO_ROUTE_39_LOCAL_ID
	jp z, .johtoRoute39
	cp JOHTO_OLIVINE_CITY_LOCAL_ID
	jp z, .johtoOlivine
	cp JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID
	jp z, .johtoOlivine
	cp JOHTO_ROUTE_40_LOCAL_ID
	jp z, .johtoRoute40
    cp JOHTO_WILLS_ROOM_LOCAL_ID
    jp z, .johtoLeagueWill384G
    cp JOHTO_KOGAS_ROOM_LOCAL_ID
    jp z, .johtoLeagueKoga384G
    cp JOHTO_BRUNOS_ROOM_LOCAL_ID
    jp z, .johtoLeagueBruno384G
    cp JOHTO_KARENS_ROOM_LOCAL_ID
    jp z, .johtoLeagueKaren384G
    cp JOHTO_LANCES_ROOM_LOCAL_ID
    jp z, .johtoLeagueLance384G
    cp JOHTO_HALL_OF_FAME_LOCAL_ID
    jp z, .johtoLeagueHall384G
    cp JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID
    jp z, .johtoIndigo384C
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    jp z, .johtoLighthouse1389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_2F_LOCAL_ID
    jp z, .johtoLighthouse2389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_3F_LOCAL_ID
    jp z, .johtoLighthouse3389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_4F_LOCAL_ID
    jp z, .johtoLighthouse4389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_5F_LOCAL_ID
    jp z, .johtoLighthouse5389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID
    jp z, .johtoLighthouse6389A
    cp JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID
    jp z, .johtoTinEntry393C
    cp JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID
    jp z, .johtoTinBack393C
    cp JOHTO_TIN_TOWER_ROOF_LOCAL_ID
    jp z, .johtoTinRoof388A
    cp JOHTO_TIN_TOWER_1F_LOCAL_ID
    jp z, .johtoTin1F388A
    cp JOHTO_TIN_TOWER_2F_LOCAL_ID
    jp z, .johtoTin2F388A
    cp JOHTO_TIN_TOWER_3F_LOCAL_ID
    jp z, .johtoTin3F388A
    cp JOHTO_TIN_TOWER_4F_LOCAL_ID
    jp z, .johtoTin4F388A
    cp JOHTO_TIN_TOWER_5F_LOCAL_ID
    jp z, .johtoTin5F388A
    cp JOHTO_TIN_TOWER_6F_LOCAL_ID
    jp z, .johtoTin6F388A
    cp JOHTO_TIN_TOWER_7F_LOCAL_ID
    jp z, .johtoTin7F388A
    cp JOHTO_TIN_TOWER_8F_LOCAL_ID
    jp z, .johtoTin8F388A
    cp JOHTO_TIN_TOWER_9F_LOCAL_ID
    jp z, .johtoTin9F388A
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    jp z, .johtoSprout1F387A
    cp JOHTO_SPROUT_TOWER_2F_LOCAL_ID
    jp z, .johtoSprout2F387A
    cp JOHTO_SPROUT_TOWER_3F_LOCAL_ID
    jp z, .johtoSprout3F387A
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp z, .johtoSilverRoom1393C
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jp z, .johtoSilverRoom2393C
    cp JOHTO_SILVER_CAVE_ROOM_3_LOCAL_ID
    jp z, .johtoSilverRoom3393C
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID
    jp z, .johtoSilverAnnex393C
    cp JOHTO_ROUTE_28_LOCAL_ID
    jp z, .johtoRoute28385B
    cp JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID
    jp z, .johtoRoute28SteelWingHouse408C
    cp JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    jp z, .johtoSilver385B
    cp JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID
    jp z, .johtoSilver385B
    cp JOHTO_ROUTE_23_LOCAL_ID
    jp z, .johtoRoute23383E
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    jp z, .johtoVictoryRoad383C
    cp JOHTO_ROUTE_26_LOCAL_ID
    jp z, .johtoRoute26381E
    cp JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID
    jp z, .johtoRoute26HealHouse408C
    cp JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID
    jp z, .johtoDayOfWeekSiblingsHouse408C
    cp JOHTO_ROUTE_27_LOCAL_ID
    jp z, .johtoRoute27380D
    cp JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID
    jp z, .johtoRoute27SandstormHouse408C
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, .johtoTohjoFalls380D
    cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
    jp z, .johtoDragonDen1F379B
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jp z, .johtoDragonDenB1F379B
    cp JOHTO_DRAGON_SHRINE_LOCAL_ID
    jp z, .johtoDragonShrine379C
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jp z, .johtoWhirl1F376N
    cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
    jp z, .johtoWhirlB1F376M
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jp z, .johtoWhirlB1F376M
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jp z, .johtoWhirlB2F376M
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jp z, .johtoWhirlLugia393C
    cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    jp z, .johtoWhirl1F376N
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jp z, .johtoWhirl1F376N
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jp z, .johtoWhirl1F376N
	cp JOHTO_ROUTE_41_LOCAL_ID
	jp z, .johtoRoute41
	cp JOHTO_CIANWOOD_CITY_LOCAL_ID
	jp z, .johtoCianwood
	cp JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID
	jp z, .johtoCianwood
    cp JOHTO_ROUTE_42_LOCAL_ID
    jp z, .johtoRoute42
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jp z, .johtoMtMortar1FOutside
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jp z, .johtoMtMortar1FInside
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jp z, .johtoMtMortar2F374O
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jp z, .johtoMtMortarB1F374O
    ; REF-408: the souvenir shop lacks exterior MART lettering.
    cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID
    jp z, .johtoMahoganyMart393C
    cp JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID
    jp z, .johtoRocketB1F391A
    cp JOHTO_TEAM_ROCKET_BASE_B2F_LOCAL_ID
    jp z, .johtoRocketB2F391A
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID
    jp z, .johtoRocketB3F391A
    cp JOHTO_MAHOGANY_TOWN_LOCAL_ID
    jp z, .johtoMahogany
    cp JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID
    jp z, .johtoMahogany
    cp JOHTO_ROUTE_43_LOCAL_ID
    jp z, .johtoRoute43
    cp JOHTO_LAKE_OF_RAGE_LOCAL_ID
    jp z, .johtoLakeOfRage
    cp JOHTO_ROUTE_44_LOCAL_ID
    jp z, .johtoRoute44
	cp JOHTO_BLACKTHORN_CITY_LOCAL_ID
	jp z, .johtoBlackthorn
	cp JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID
	jp z, .johtoBlackthorn
	cp JOHTO_ROUTE_45_LOCAL_ID
	jp z, .johtoRoute45
	cp JOHTO_ROUTE_46_LOCAL_ID
	jp z, .johtoRoute46
	cp JOHTO_NATIONAL_PARK_BUG_CONTEST_LOCAL_ID
	jp z, .johtoPark
	cp JOHTO_NATIONAL_PARK_LOCAL_ID
	jp z, .johtoPark
	; A neutral gate reached by Continue has no outdoor source saved
	; for sign purposes. Store a harmless placeholder without showing.
	; Unknown Johto maps must never consult the Kanto $FC entry.
	ld hl, .JohtoUnknownName
	jp .johtoResolved
.johtoNewBark
	ld hl, .JohtoNewBarkName
	jp .johtoResolved
.johtoRoute29
	ld hl, .JohtoRoute29Name
	jp .johtoResolved
.johtoCherrygrove
	ld hl, .JohtoCherrygroveName
	jp .johtoResolved
.johtoRoute30
	ld hl, .JohtoRoute30Name
	jp .johtoResolved
.johtoRoute31
	ld hl, .JohtoRoute31Name
	jp .johtoResolved
.johtoViolet
	ld hl, .JohtoVioletName
	jp .johtoResolved
.johtoRuins
	ld hl, .JohtoRuinsName
	jp .johtoResolved
.johtoRoute33
	ld hl, .JohtoRoute33Name
	jp .johtoResolved
; REF-374M: floor identity is separate from the common landmark pointer.
; Only these already activated floors are registered (not future cave stages).
.johtoUnionCave1F
    ld hl, .JohtoUnionCaveName
    ld b, 1
    ret
.johtoUnionCaveB1F
    ld hl, .JohtoUnionCaveName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoUnionCaveB2F
    ld hl, .JohtoUnionCaveName
    ld b, MAP_NAME_SIGN_BASEMENT | 2
    ret
.johtoSlowpokeWellB1F
    ld hl, .JohtoSlowpokeWellName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoSlowpokeWellB2F
    ld hl, .JohtoSlowpokeWellName
    ld b, MAP_NAME_SIGN_BASEMENT | 2
    ret
.johtoBurnedTower1F
    ld hl, .JohtoBurnedTowerName
    ld b, 1
    ret
.johtoBurnedTowerB1F
    ld hl, .JohtoBurnedTowerName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoDarkCave
    ld hl, .JohtoDarkCaveName
    jp .johtoResolved
.johtoIcePath
    ld hl, .JohtoIcePathName
    ld b, 1 ; 1F: reuse the existing Kanto map-sign floor suffix path
    ret
.johtoIcePathB1F
    ld hl, .JohtoIcePathName
    ld b, $81 ; B1F uses the existing Kanto basement floor suffix
    ret
.johtoIcePathB2F
    ld hl, .JohtoIcePathName
    ld b, $82 ; B2F uses the existing Kanto basement floor suffix
    ret
.johtoIcePathB3F
    ld hl, .JohtoIcePathName
    ld b, $83 ; B3F uses existing basement suffix
    ret
.johtoRoute36
	ld hl, .JohtoRoute36Name
	jp .johtoResolved
.johtoRoute32
	ld hl, .JohtoRoute32Name
.johtoResolved
	ld b, 0
	ret
.johtoAzalea
	ld hl, .JohtoAzaleaName
	jp .johtoResolved
.johtoIlex
	ld hl, .JohtoIlexName
	jp .johtoResolved
.johtoRoute34
	ld hl, .JohtoRoute34Name
	jp .johtoResolved
.johtoViolet129399A
    ld hl, .JohtoViolet129399AName
    ld b, 0
    ret

.johtoViolet131399A
    ld hl, .JohtoViolet131399AName
    ld b, 0
    ret

.johtoViolet132399A
    ld hl, .JohtoViolet132399AName
    ld b, 0
    ret

.johtoViolet134399A
    ld hl, .JohtoViolet134399AName
    ld b, 0
    ret

.johtoAzalea136400A
    ld hl, .JohtoAzalea136400AName
    ld b, 0
    ret

.johtoAzalea137400A
    ld hl, .JohtoAzalea137400AName
    ld b, 0
    ret

.johtoAzalea138400A
    ld hl, .JohtoAzalea138400AName
    ld b, 0
    ret

.johtoGoldenrod141401A
    ld hl, .JohtoGoldenrod141401AName
    ld b, 0
    ret

.johtoGoldenrod142401A
    ld hl, .JohtoGoldenrod142401AName
    ld b, 0
    ret

.johtoGoldenrod143401A
    ld hl, .JohtoGoldenrod143401AName
    ld b, 0
    ret

.johtoGoldenrod144401A
    ld hl, .JohtoGoldenrod144401AName
    ld b, 0
    ret

.johtoGoldenrod145401A
    ld hl, .JohtoGoldenrod145401AName
    ld b, 0
    ret

.johtoGoldenrod147401A
    ld hl, .JohtoGoldenrod147401AName
    ld b, 0
    ret

.johtoGoldenrod148401A
    ld hl, .JohtoGoldenrod148401AName
    ld b, 0
    ret

.johtoGoldenrod156401A
    ld hl, .JohtoGoldenrod156401AName
    ld b, 0
    ret

.johtoEcruteak161402A
    ld hl, .JohtoEcruteak161402AName
    ld b, 0
    ret

.johtoEcruteak162402A
    ld hl, .JohtoEcruteak162402AName
    ld b, 0
    ret

.johtoEcruteak163402A
    ld hl, .JohtoEcruteak163402AName
    ld b, 0
    ret

.johtoEcruteak165402A
    ld hl, .JohtoEcruteak165402AName
    ld b, 0
    ret

.johtoOlivine32403A
    ld hl, .JohtoOlivine32403AName
    ld b, 0
    ret

.johtoOlivine33403A
    ld hl, .JohtoOlivine33403AName
    ld b, 0
    ret

.johtoOlivine34403A
    ld hl, .JohtoOlivine34403AName
    ld b, 0
    ret

.johtoOlivine35403A
    ld hl, .JohtoOlivine35403AName
    ld b, 0
    ret

.johtoOlivine36403A
    ld hl, .JohtoOlivine36403AName
    ld b, 0
    ret

.johtoOlivine37403A
    ld hl, .JohtoOlivine37403AName
    ld b, 0
    ret

.johtoOlivine38403A
    ld hl, .JohtoOlivine38403AName
    ld b, 0
    ret

.johtoOlivine39403A
    ld hl, .JohtoOlivine39403AName
    ld b, 0
    ret

.johtoCianwood40404A
    ld hl, .JohtoCianwood40404AName
    ld b, 0
    ret

.johtoCianwood43404A
    ld hl, .JohtoCianwood43404AName
    ld b, 0
    ret

.johtoCianwood44404A
    ld hl, .JohtoCianwood44404AName
    ld b, 0
    ret

.johtoSeer409C
    ld hl, .JohtoSeer409CName
    ld b, 0
    ret

.johtoCianwood45404A
    ld hl, .JohtoCianwood45404AName
    ld b, 0
    ret

.johtoMahoganyHouse75405A
    ld hl, .JohtoMahoganyHouse75405AName
    ld b, 0
    ret

.johtoMahoganyHouse78405A
    ld hl, .JohtoMahoganyHouse78405AName
    ld b, 0
    ret

.johtoMahoganyHouse79405A
    ld hl, .JohtoMahoganyHouse79405AName
    ld b, 0
    ret

.johtoBlackthornHouse82406A
    ld hl, .JohtoBlackthornHouse82406AName
    ld b, 0
    ret

.johtoBlackthornHouse83406A
    ld hl, .JohtoBlackthornHouse83406AName
    ld b, 0
    ret

.johtoBlackthornHouse84406A
    ld hl, .JohtoBlackthornHouse84406AName
    ld b, 0
    ret

.johtoBlackthornHouse86406A
    ld hl, .JohtoBlackthornHouse86406AName
    ld b, 0
    ret

.johtoGoldenrod157401A
    ld hl, .JohtoGoldenrod157401AName
    ld b, 0
    ret

.johtoCherry122398A
    ld hl, .JohtoCherry122398AName
    ld b, 0
    ret

.johtoCherry124398A
    ld hl, .JohtoCherry124398AName
    ld b, 0
    ret

.johtoCherry126398A
    ld hl, .JohtoCherry126398AName
    ld b, 0
    ret

.johtoCherry127398A
    ld hl, .JohtoCherry127398AName
    ld b, 0
    ret

.johtoCherry128398A
    ld hl, .JohtoCherry128398AName
    ld b, 0
    ret

.johtoNewBarkLab397A
    ld hl, .JohtoNewBarkLab397AName
    ld b, 0
    ret

.johtoNewBarkHome397A
    ld hl, .JohtoNewBarkHome397AName
    ld b, 0
    ret

.johtoNewBarkNeighbor397A
    ld hl, .JohtoNewBarkNeighbor397AName
    ld b, 0
    ret

.johtoNewBarkElmHouse397A
    ld hl, .JohtoNewBarkElmHouse397AName
    ld b, 0
    ret

; REF-408: residential interiors all get their own room name.
.johtoGuideGentsHouse408C
	ld hl, .JohtoGuideGentsHouse408CName
	ld b, 0
	ret

.johtoRoute27SandstormHouse408C
	ld hl, .JohtoRoute27SandstormHouse408CName
	ld b, 0
	ret

.johtoRoute26HealHouse408C
	ld hl, .JohtoRoute26HealHouse408CName
	ld b, 0
	ret

.johtoDayOfWeekSiblingsHouse408C
	ld hl, .JohtoDayOfWeekSiblingsHouse408CName
	ld b, 0
	ret

.johtoRoute28SteelWingHouse408C
	ld hl, .JohtoRoute28SteelWingHouse408CName
	ld b, 0
	ret

.johtoGym130396A
    ld hl, .JohtoGym130396AName
    ld b, 0
    ret
.johtoGym139396A
    ld hl, .JohtoGym139396AName
    ld b, 0
    ret
.johtoGym140396A
    ld hl, .JohtoGym140396AName
    ld b, 0
    ret
.johtoGym164396A
    ld hl, .JohtoGym164396AName
    ld b, 0
    ret
.johtoGym41396A
    ld hl, .JohtoGym41396AName
    ld b, 0
    ret
.johtoGym31396A
    ld hl, .JohtoGym31396AName
    ld b, 0
    ret
.johtoGym76396A
    ld hl, .JohtoGym76396AName
    ld b, 0
    ret
.johtoGym80396A
    ld hl, .JohtoGym80396AName
    ld b, 0
    ret
.johtoGym81396A
    ld hl, .JohtoGym81396AName
    ld b, 2
    ret
.johtoShip60395A
    ld hl, .JohtoShip60395AName
    ld b, 0
    ret
.johtoShip61395A
    ld hl, .JohtoShip61395AName
    ld b, 0
    ret
.johtoShip207395A
    ld hl, .JohtoShip207395AName
    ld b, 0
    ret
.johtoShip208395A
    ld hl, .JohtoShip208395AName
    ld b, 1
    ret
.johtoShip209395A
    ld hl, .JohtoShip209395AName
    ld b, 0
    ret
.johtoShip210395A
    ld hl, .JohtoShip210395AName
    ld b, 0
    ret
.johtoShip211395A
    ld hl, .JohtoShip211395AName
    ld b, 0
    ret
.johtoShip212395A
    ld hl, .JohtoShip212395AName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoShip213395A
    ld hl, .JohtoShip213395AName
    ld b, 0
    ret
.johtoDept149394A
    ld hl, .JohtoDeptStore393AName
    ld b, 1
    ret
.johtoDept150394A
    ld hl, .JohtoDeptStore393AName
    ld b, 2
    ret
.johtoDept151394A
    ld hl, .JohtoDeptStore393AName
    ld b, 3
    ret
.johtoDept152394A
    ld hl, .JohtoDeptStore393AName
    ld b, 4
    ret
.johtoDept153394A
    ld hl, .JohtoDeptStore393AName
    ld b, 5
    ret
.johtoTower410C
    ld hl, .JohtoTower410CName
    ld b, 0
    ret
.johtoDeptRoof409A
    ld hl, .JohtoDeptRoof409AName
    ld b, 0
    ret
.johtoDept154394A
    ld hl, .JohtoDeptStore393AName
    ld b, 6
    ret
.johtoDept155394A
    ld hl, .JohtoDeptElevator394AName
    ld b, 0
    ret
.johtoUnder186393A
    ld hl, .JohtoUnderground393AName
    ld b, 0
    ret
.johtoUnder188393A
    ld hl, .JohtoDeptStore393AName
    ld b, $81
    ret
.johtoUnder189393A
    ld hl, .JohtoWarehouse393AName
    ld b, 0
    ret

.johtoRadio179392A
    ld hl, .JohtoRadio392AName
    ld b, 1
    ret
.johtoRadio180392A
    ld hl, .JohtoRadio392AName
    ld b, 2
    ret
.johtoRadio181392A
    ld hl, .JohtoRadio392AName
    ld b, 3
    ret
.johtoRadio182392A
    ld hl, .JohtoRadio392AName
    ld b, 4
    ret
.johtoRadio183392A
    ld hl, .JohtoRadio392AName
    ld b, 5
    ret

.johtoGoldenrod
	ld hl, .JohtoGoldenrodName
	jp .johtoResolved
.johtoRoute37
	ld hl, .JohtoRoute37Name
	jp .johtoResolved
.johtoEcruteak
	ld hl, .JohtoEcruteakName
	jp .johtoResolved
.johtoRoute38
	ld hl, .JohtoRoute38Name
	jp .johtoResolved
.johtoRoute39
	ld hl, .JohtoRoute39Name
	jp .johtoResolved
.johtoOlivine
	ld hl, .JohtoOlivineName
	jp .johtoResolved
.johtoRoute40
	ld hl, .JohtoRoute40Name
	jp .johtoResolved
; REF-376N: four surface caves share 1F; connecting cave and Lugia
; chamber inherit the adjacent B1F/B2F via their Gold cave-mouth links.
.johtoLeagueWill384G
    ld hl, .JohtoLeagueWill384GName
    ld b, 0
    ret
.johtoLeagueKoga384G
    ld hl, .JohtoLeagueKoga384GName
    ld b, 0
    ret
.johtoLeagueBruno384G
    ld hl, .JohtoLeagueBruno384GName
    ld b, 0
    ret
.johtoLeagueKaren384G
    ld hl, .JohtoLeagueKaren384GName
    ld b, 0
    ret
.johtoLeagueLance384G
    ld hl, .JohtoLeagueLance384GName
    ld b, 0
    ret
.johtoLeagueHall384G
    ld hl, .JohtoLeagueHall384GName
    ld b, 0
    ret
.johtoIndigo384C
    ld hl, .JohtoIndigoPlateauName
    ld b, 0
    ret

.johtoRoute28385B
    ld hl, .JohtoRoute28Name
    ld b, 0
    ret
.johtoLighthouse1389A
    ld hl, .JohtoLighthouse389AName
    ld b, 1
    ret
.johtoLighthouse2389A
    ld hl, .JohtoLighthouse389AName
    ld b, 2
    ret
.johtoLighthouse3389A
    ld hl, .JohtoLighthouse389AName
    ld b, 3
    ret
.johtoLighthouse4389A
    ld hl, .JohtoLighthouse389AName
    ld b, 4
    ret
.johtoLighthouse5389A
    ld hl, .JohtoLighthouse389AName
    ld b, 5
    ret
.johtoLighthouse6389A
    ld hl, .JohtoLighthouse389AName
    ld b, 6
    ret
.johtoTinRoof388A
    ld hl, .JohtoTinRoof388AName
    ld b, 0
    ret
.johtoTin1F388A
    ld hl, .JohtoTinTower388AName
    ld b, 1
    ret
.johtoTin2F388A
    ld hl, .JohtoTinTower388AName
    ld b, 2
    ret
.johtoTin3F388A
    ld hl, .JohtoTinTower388AName
    ld b, 3
    ret
.johtoTin4F388A
    ld hl, .JohtoTinTower388AName
    ld b, 4
    ret
.johtoTin5F388A
    ld hl, .JohtoTinTower388AName
    ld b, 5
    ret
.johtoTin6F388A
    ld hl, .JohtoTinTower388AName
    ld b, 6
    ret
.johtoTin7F388A
    ld hl, .JohtoTinTower388AName
    ld b, 7
    ret
.johtoTin8F388A
    ld hl, .JohtoTinTower388AName
    ld b, 8
    ret
.johtoTin9F388A
    ld hl, .JohtoTinTower388AName
    ld b, 9
    ret
.johtoSprout1F387A
    ld hl, .JohtoSproutTowerName
    ld b, 1
    ret
.johtoSprout2F387A
    ld hl, .JohtoSproutTowerName
    ld b, 2
    ret
.johtoSprout3F387A
    ld hl, .JohtoSproutTowerName
    ld b, 3
    ret
.johtoSilver385B
    ld hl, .JohtoSilverName
    ld b, 0
    ret
.johtoRoute23383E
    ld hl, .JohtoRoute23Name
    ld b, 0
    ret
.johtoVictoryRoad383C
    ld hl, .JohtoVictoryRoadName
    ld b, 0
    ret
.johtoRoute26381E
    ld hl, .JohtoRoute26Name
    ld b, 0
    ret
.johtoRoute27380D
    ld hl, .JohtoRoute27Name
    ld b, 0
    ret
.johtoRoute27House380D
    ld hl, .JohtoRoute27Name
    ld b, 0
    ret
.johtoTohjoFalls380D
    ld hl, .JohtoTohjoFallsName
    ld b, 0
    ret

.johtoDragonDen1F379B
    ld hl, .JohtoDragonDenName
    ld b, 1
    ret
.johtoDragonDenB1F379B
    ld hl, .JohtoDragonDenName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoDragonShrine379C
    ld hl, .JohtoDragonShrineName
    ld b, 0
    ret
.johtoWhirl1F376N
    ld hl, .JohtoWhirlIslandsName
    ld b, 1
    ret
.johtoWhirlB1F376M
    ld hl, .JohtoWhirlIslandsName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoWhirlB2F376M
    ld hl, .JohtoWhirlIslandsName
    ld b, MAP_NAME_SIGN_BASEMENT | 2
    ret
.johtoRoute41
	ld hl, .JohtoRoute41Name
	jp .johtoResolved
.johtoCianwood
	ld hl, .JohtoCianwoodName
	jp .johtoResolved
.johtoRoute42
    ld hl, .JohtoRoute42Name
    jp .johtoResolved
.johtoMtMortar2F374O
    ld hl, .JohtoMtMortarName
    ld b, 2
    ret
.johtoMtMortarB1F374O
    ld hl, .JohtoMtMortarName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoMtMortar1FOutside
    ld hl, .JohtoMtMortarName
    ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE
    ret
.johtoMtMortar1FInside
    ld hl, .JohtoMtMortarName
    ld b, MAP_NAME_SIGN_MORTAR_INSIDE
    ret
.johtoRocketB1F391A
    ld hl, .JohtoRocketName
    ld b, MAP_NAME_SIGN_BASEMENT | 1
    ret
.johtoRocketB2F391A
    ld hl, .JohtoRocketName
    ld b, MAP_NAME_SIGN_BASEMENT | 2
    ret
.johtoRocketB3F391A
    ld hl, .JohtoRocketName
    ld b, MAP_NAME_SIGN_BASEMENT | 3
    ret
.johtoMahogany
    ld hl, .JohtoMahoganyName
    jp .johtoResolved
.johtoRoute43
    ld hl, .JohtoRoute43Name
    jp .johtoResolved
.johtoLakeOfRage
    ld hl, .JohtoLakeOfRageName
    jp .johtoResolved
.johtoRoute44
    ld hl, .JohtoRoute44Name
    jp .johtoResolved
.johtoBlackthorn
    ld hl, .JohtoBlackthornName
    jp .johtoResolved
.johtoRoute45
    ld hl, .JohtoRoute45Name
    jp .johtoResolved
.johtoRoute46
    ld hl, .JohtoRoute46Name
    jp .johtoResolved
.johtoPark
	ld hl, .JohtoParkName
	jp .johtoResolved
.johtoRoute35
	ld hl, .JohtoRoute35Name
	jp .johtoResolved
.johtoAlphResearch393C
    ld hl, .JohtoAlphResearch393CName
    ld b, 0
    ret
.johtoAlphKabuto393C
    ld hl, .JohtoAlphKabuto393CName
    ld b, 0
    ret
.johtoAlphOmanyte393C
    ld hl, .JohtoAlphOmanyte393CName
    ld b, 0
    ret
.johtoAlphAerodactyl393C
    ld hl, .JohtoAlphAerodactyl393CName
    ld b, 0
    ret
.johtoAlphHoOh393C
    ld hl, .JohtoAlphHoOh393CName
    ld b, 0
    ret
.johtoAlphInner393C
    ld hl, .JohtoAlphInner393CName
    ld b, 0
    ret
.johtoAlphItem413G
    ld hl, .JohtoAlphItem413GName
    ld b, 0
    ret
.johtoAlphWord413G
    ld hl, .JohtoAlphWord413GName
    ld b, 0
    ret
.johtoSilverRoom1393C
    ld hl, .JohtoSilverRoom1393CName
    ld b, 0
    ret
.johtoSilverRoom2393C
    ld hl, .JohtoSilverRoom2393CName
    ld b, 0
    ret
.johtoSilverRoom3393C
    ld hl, .JohtoSilverRoom3393CName
    ld b, 0
    ret
.johtoSilverAnnex393C
    ld hl, .JohtoSilverAnnex393CName
    ld b, 0
    ret
.johtoTinEntry393C
    ld hl, .JohtoTinEntry393CName
    ld b, 0
    ret
.johtoTinBack393C
    ld hl, .JohtoTinBack393CName
    ld b, 0
    ret
.johtoMahoganyMart393C
    ld hl, .JohtoMahoganyMart393CName
    ld b, 0
    ret
.johtoUnderSwitch393C
    ld hl, .JohtoUnderSwitch393CName
    ld b, 0
    ret
.johtoWhirlLugia393C
    ld hl, .JohtoWhirlLugia393CName
    ld b, MAP_NAME_SIGN_BASEMENT | 2
    ret

.resolveLegacyLandmark
	ld a, [wCurMap]
	cp CELADON_MANSION_4
	jp z, .celadonMansionRoof
	cp CELADON_MANSION_5
	jp z, .celadonMansionRoof
	cp SAFARI_ZONE_CENTER
	jp z, .safariCenter
	cp SAFARI_ZONE_EAST
	jp z, .safariEast
	cp SAFARI_ZONE_NORTH
	jp z, .safariNorth
	cp SAFARI_ZONE_WEST
	jp z, .safariWest
	cp FARAWAY_ISLAND_OUTSIDE
	jp z, .farawayIsland
	cp FARAWAY_ISLAND_INSIDE
	jp z, .farawayIsland
	cp SOUTHERN_ISLAND_OUTSIDE
	jp z, .southernIsland
	cp SOUTHERN_ISLAND_INSIDE
	jp z, .southernIsland
	cp NAVEL_ROCK_FERRY_DOCK
	jp z, .navelRock
	cp NAVEL_ROCK_OUTSIDE
	jp z, .navelRock
	cp NAVEL_ROCK_CAVE_1
	jp z, .navelRock
	cp NAVEL_ROCK_CAVE_2
	jp z, .navelRock
	cp NAVEL_ROCK_LUGIA_ROOM
	jp z, .navelRock
	cp SS_ANNE_5
	jp z, .ssAnneBow
	cp SS_ANNE_6
	jp z, .ssAnneKitchen
	cp SS_ANNE_7
	jp z, .ssAnneCaptain
	cp GAME_CORNER
	jp z, .gameCorner
	cp ROCK_TUNNEL_POKECENTER
	jr z, .route10
	cp BILLS_HOUSE
	jr z, .route25
	cp DIGLETTS_CAVE_EXIT
	jr z, .route2
	cp DIGLETTS_CAVE_ENTRANCE
	jr z, .route11
	cp SAFARI_ZONE_ENTRANCE
	jr z, .fuchsiaCity
	ld e, a
	callab LoadTownMapEntryFromE
	ld b, 0
	ret
.route2
	ld e, ROUTE_2
	jp .load
.route10
	ld e, ROUTE_10
	jr .load
.route11
	ld e, ROUTE_11
	jr .load
.route25
	ld e, ROUTE_25
	jr .load
.fuchsiaCity
	ld e, FUCHSIA_CITY
	jr .load
.celadonMansionRoof
	; BLDG-5.19.52: rooftop room and outdoor roof share one effective landmark.
	ld hl, .CeladonMansionRoofName
	ld b, 0
	ret
.safariCenter
	ld e, SAFARI_ZONE_CENTER
	callab LoadTownMapEntryFromE
	ld b, MAP_NAME_SIGN_SAFARI_CENTER
	ret
.safariEast
	ld e, SAFARI_ZONE_EAST
	callab LoadTownMapEntryFromE
	ld b, MAP_NAME_SIGN_SAFARI_EAST
	ret
.safariNorth
	ld e, SAFARI_ZONE_NORTH
	callab LoadTownMapEntryFromE
	ld b, MAP_NAME_SIGN_SAFARI_NORTH
	ret
.safariWest
	ld e, SAFARI_ZONE_WEST
	callab LoadTownMapEntryFromE
	ld b, MAP_NAME_SIGN_SAFARI_WEST
	ret
.farawayIsland
	ld hl, .FarawayIslandName
	ld b, MAP_NAME_SIGN_FARAWAY_ISLAND
	ret
.southernIsland
	ld hl, .SouthernIslandName
	ld b, MAP_NAME_SIGN_SOUTHERN_ISLAND
	ret
.navelRock
	ld hl, .NavelRockName
	ld b, MAP_NAME_SIGN_NAVEL_ROCK
	ret
.gameCorner
	; The original Celadon sign calls this place "Rocket Game Corner". Keep the
	; existing Celadon Town Map pointer for identity storage, but add a private
	; non-floor tag so entering the building is a real sign transition.
	ld e, GAME_CORNER
	callab LoadTownMapEntryFromE
	ld b, MAP_NAME_SIGN_GAME_CORNER
	ret
.ssAnneBow
	ld hl, .SSAnneBowName
	ld b, MAP_NAME_SIGN_SS_ANNE_BOW
	ret
.ssAnneKitchen
	ld hl, .SSAnneKitchenName
	ld b, MAP_NAME_SIGN_SS_ANNE_KITCHEN
	ret
.ssAnneCaptain
	ld hl, .SSAnneCaptainName
	ld b, MAP_NAME_SIGN_SS_ANNE_CAPTAIN
	ret
.load
	callab LoadTownMapEntryFromE
	ld b, 0
	ret

.ResolveKnownFloor
; Carry = set when wCurMap is a supported multi-floor map.
; Entry format: map id, floor tag, base-name pointer. $ff terminates the table.
	ld a, [wCurMap]
	ld c, a
	ld hl, .KnownFloorMapList
.loopKnownFloors
	ld a, [hli]
	cp $ff
	jr z, .notKnownFloor
	cp c
	jr z, .knownFloorFound
	inc hl ; skip floor tag
	inc hl ; skip name pointer low byte
	inc hl ; skip name pointer high byte
	jr .loopKnownFloors
.knownFloorFound
	ld b, [hl]
	inc hl
	ld a, [hli]
	ld h, [hl]
	ld l, a
	scf
	ret
.notKnownFloor
	and a ; clear carry
	ret

.KnownFloorMapList
	; REF-393C: Kanto League rooms need distinct private identities, like Johto.
	db LORELEIS_ROOM, MAP_NAME_SIGN_LEAGUE_LORELEI
	dw PokemonLeagueName
	db BRUNOS_ROOM, MAP_NAME_SIGN_LEAGUE_BRUNO
	dw PokemonLeagueName
	db AGATHAS_ROOM, MAP_NAME_SIGN_LEAGUE_AGATHA
	dw PokemonLeagueName
	db LANCES_ROOM, MAP_NAME_SIGN_LEAGUE_LANCE
	dw PokemonLeagueName
	db CHAMPIONS_ROOM, MAP_NAME_SIGN_LEAGUE_CHAMPION
	dw PokemonLeagueName
	db HALL_OF_FAME, MAP_NAME_SIGN_LEAGUE_HALL_OF_FAME
	dw PokemonLeagueName
	; Silph Co. 1F-11F. The elevator remains neutral below.
	db SILPH_CO_1F, 1
	dw SilphCoName
	db SILPH_CO_2F, 2
	dw SilphCoName
	db SILPH_CO_3F, 3
	dw SilphCoName
	db SILPH_CO_4F, 4
	dw SilphCoName
	db SILPH_CO_5F, 5
	dw SilphCoName
	db SILPH_CO_6F, 6
	dw SilphCoName
	db SILPH_CO_7F, 7
	dw SilphCoName
	db SILPH_CO_8F, 8
	dw SilphCoName
	db SILPH_CO_9F, 9
	dw SilphCoName
	db SILPH_CO_10F, 10
	dw SilphCoName
	db SILPH_CO_11F, 11
	dw SilphCoName

	; Pokemon Tower 1F-7F.
	db POKEMONTOWER_1, 1
	dw PokemonTowerName
	db POKEMONTOWER_2, 2
	dw PokemonTowerName
	db POKEMONTOWER_3, 3
	dw PokemonTowerName
	db POKEMONTOWER_4, 4
	dw PokemonTowerName
	db POKEMONTOWER_5, 5
	dw PokemonTowerName
	db POKEMONTOWER_6, 6
	dw PokemonTowerName
	db POKEMONTOWER_7, 7
	dw PokemonTowerName

	; Pokemon Mansion 1F-3F and B1F.
	db MANSION_1, 1
	dw PokemonMansionName
	db MANSION_2, 2
	dw PokemonMansionName
	db MANSION_3, 3
	dw PokemonMansionName
	db MANSION_4, MAP_NAME_SIGN_BASEMENT | 1
	dw PokemonMansionName

	; Team Rocket HQ B1F-B4F. The elevator remains neutral below.
	db ROCKET_HIDEOUT_1, MAP_NAME_SIGN_BASEMENT | 1
	dw RocketHQName
	db ROCKET_HIDEOUT_2, MAP_NAME_SIGN_BASEMENT | 2
	dw RocketHQName
	db ROCKET_HIDEOUT_3, MAP_NAME_SIGN_BASEMENT | 3
	dw RocketHQName
	db ROCKET_HIDEOUT_4, MAP_NAME_SIGN_BASEMENT | 4
	dw RocketHQName

	; BLDG-5.19.52: Celadon Dept. Store 1F-5F. Elevator stays neutral below;
	; the existing rooftop name remains a separate landmark.
	db CELADON_MART_1, 1
	dw .CeladonDeptStoreName
	db CELADON_MART_2, 2
	dw .CeladonDeptStoreName
	db CELADON_MART_3, 3
	dw .CeladonDeptStoreName
	db CELADON_MART_4, 4
	dw .CeladonDeptStoreName
	db CELADON_MART_5, 5
	dw .CeladonDeptStoreName

	; Celadon Mansion 1F-3F. Maps 4/5 share the Roof identity above.
	db CELADON_MANSION_1, 1
	dw .CeladonMansionName
	db CELADON_MANSION_2, 2
	dw .CeladonMansionName
	db CELADON_MANSION_3, 3
	dw .CeladonMansionName

	; Pewter Museum 1F-2F.
	db MUSEUM_1F, 1
	dw .PewterMuseumName
	db MUSEUM_2F, 2
	dw .PewterMuseumName

	; SHIP-5.19.56: S.S. Anne decks/floors. Cabin maps deliberately reuse the
	; parent floor identity, so entering/leaving a cabin does not retrigger the sign.
	db SS_ANNE_1, 1
	dw SSAnneName
	db SS_ANNE_8, 1 ; 1F rooms
	dw SSAnneName
	db SS_ANNE_2, 2
	dw SSAnneName
	db SS_ANNE_9, 2 ; 2F rooms
	dw SSAnneName
	db SS_ANNE_3, 3
	dw SSAnneName
	db SS_ANNE_4, MAP_NAME_SIGN_BASEMENT | 1
	dw SSAnneName
	db SS_ANNE_10, MAP_NAME_SIGN_BASEMENT | 1 ; B1F rooms
	dw SSAnneName

	; Mt. Moon 1F/B1F/B2F.
	db MT_MOON_1, 1
	dw MountMoonName
	db MT_MOON_2, MAP_NAME_SIGN_BASEMENT | 1
	dw MountMoonName
	db MT_MOON_3, MAP_NAME_SIGN_BASEMENT | 2
	dw MountMoonName

	; Rock Tunnel 1F/B1F.
	db ROCK_TUNNEL_1, 1
	dw RockTunnelName
	db ROCK_TUNNEL_2, MAP_NAME_SIGN_BASEMENT | 1
	dw RockTunnelName

	; Victory Road 1F-3F.
	db VICTORY_ROAD_1, 1
	dw VictoryRoadName
	db VICTORY_ROAD_2, 2
	dw VictoryRoadName
	db VICTORY_ROAD_3, 3
	dw VictoryRoadName

	; Cerulean Cave 1F/2F/B1F.
	db UNKNOWN_DUNGEON_1, 1
	dw CeruleanCaveName
	db UNKNOWN_DUNGEON_2, 2
	dw CeruleanCaveName
	db UNKNOWN_DUNGEON_3, MAP_NAME_SIGN_BASEMENT | 1
	dw CeruleanCaveName

	; Seafoam Islands 1F/B1F-B4F.
	db SEAFOAM_ISLANDS_1, 1
	dw SeafoamIslandsName
	db SEAFOAM_ISLANDS_2, MAP_NAME_SIGN_BASEMENT | 1
	dw SeafoamIslandsName
	db SEAFOAM_ISLANDS_3, MAP_NAME_SIGN_BASEMENT | 2
	dw SeafoamIslandsName
	db SEAFOAM_ISLANDS_4, MAP_NAME_SIGN_BASEMENT | 3
	dw SeafoamIslandsName
	db SEAFOAM_ISLANDS_5, MAP_NAME_SIGN_BASEMENT | 4
	dw SeafoamIslandsName
	db $ff

.IsNeutralMap
; REF-408 neutral policy: gatehouses, elevators and connector passages.
; Use BOTH region and stable ID: testing the shared $FC handle alone would
; hide all Johto towns. Preserve the previous landmark and cancel its popup.
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .legacyNeutralMap
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .legacyNeutralMap
	ld a, [wCurLocalMapID]
	cp JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID
	ret z
	cp JOHTO_ILEX_AZALEA_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID
	ret z
	cp JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID
	ret z
    cp JOHTO_ROUTE_43_GATE_LOCAL_ID
	ret z
    cp JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID
    ret z
    cp JOHTO_VICTORY_ROAD_GATE_LOCAL_ID
    ret z
	cp JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID
	ret z
	cp JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID
	ret z
	cp JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID
	ret z
    cp JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID
    ret z
    cp JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID
    ret z
    cp JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID
    ret z
    cp JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID
    ret z
.legacyNeutralMap
; Z = set for maps that must not become a new effective map-sign landmark.
; Safari rest/secret houses inherit the outdoor Safari area. Once Center/East/North/West
; have separate identities, treating the rooms as normal maps would incorrectly fall
; back to the generic Safari Zone name every time the player enters one.
	ld a, [wCurMap]
	ld c, a
	ld hl, .NeutralMapList
.loopNeutralMaps
	ld a, [hli]
	cp c
	ret z
	cp $ff
	jr nz, .loopNeutralMaps
	or 1 ; force NZ for the terminator
	ret

.NeutralMapList
	db VIRIDIAN_FOREST_EXIT, ROUTE_2_GATE, VIRIDIAN_FOREST_ENTRANCE
	db ROUTE_5_GATE, PATH_ENTRANCE_ROUTE_5
	db ROUTE_6_GATE, PATH_ENTRANCE_ROUTE_6
	db ROUTE_7_GATE, PATH_ENTRANCE_ROUTE_7, PATH_ENTRANCE_ROUTE_7_COPY
	db ROUTE_8_GATE, PATH_ENTRANCE_ROUTE_8
	db ROUTE_11_GATE_1F, ROUTE_11_GATE_2F
	db ROUTE_12_GATE_1F, ROUTE_12_GATE_2F
	db ROUTE_15_GATE_1F, ROUTE_15_GATE_2F
	db ROUTE_16_GATE_1F, ROUTE_16_GATE_2F
	db ROUTE_18_GATE_1F, ROUTE_18_GATE_2F
	db ROUTE_19_GATE, ROUTE_22_GATE, SAFARI_ZONE_ENTRANCE
	db SAFARI_ZONE_REST_HOUSE_1, SAFARI_ZONE_REST_HOUSE_2
	db SAFARI_ZONE_REST_HOUSE_3, SAFARI_ZONE_REST_HOUSE_4, SAFARI_ZONE_SECRET_HOUSE
	db DIGLETTS_CAVE_EXIT, DIGLETTS_CAVE_ENTRANCE
	; MAPFLOOR: elevators inherit the floor last visited. Exiting onto another
	; floor then compares that floor tag and shows the destination.
	db SILPH_CO_ELEVATOR, ROCKET_HIDEOUT_ELEVATOR
	; BLDG-5.19.52: the department-store floors now have real floor identities;
	; only the elevator remains a neutral bridge between them.
	db CELADON_MART_ELEVATOR
	; SHIP-5.19.57: keep the S.S. Anne identity on the dock. Vermilion City
	; becomes effective only after the player reaches the actual city map.
	db VERMILION_DOCK
	db $ff

.CopyMapNameToBuffer
; Copy enough bytes for every Town Map name (validated <= 18 rendered columns).
; Rocket Game Corner uses a private label in this roomy map-sign bank because the
; original MapNames bank has only a few bytes of layout slack left.
	ld a, [wMapNameSignFloor]
	bit 6, a
	jp nz, .copySpecialName

	; BLDG-5.19.52: new building names live in this roomy map-sign bank instead
	; of consuming the shared Town Map name bank. They still use the normal floor
	; suffix path, so only the source-copy step differs.
	ld de, .CeladonDeptStoreName
	call .CompareNamePointer
	jr z, .copyLocalName
	ld de, .CeladonMansionName
	call .CompareNamePointer
	jr z, .copyLocalName
	ld de, .CeladonMansionRoofName
	call .CompareNamePointer
	jr z, .copyLocalName
	ld de, .PewterMuseumName
	call .CompareNamePointer
	jr z, .copyLocalName

	; Native Johto names live in this same ROMX section, not in the Kanto
	; MapNames bank $1C. Reuse the bounded local copy path below.
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .copyKantoName
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jp z, .copyLocalName
.copyKantoName
	ld a, [wMapNameSignNamePtr]
	ld l, a
	ld a, [wMapNameSignNamePtr + 1]
	ld h, a
	ld de, wTileMapBackup2 + 4 * SCREEN_WIDTH
	ld bc, SCREEN_WIDTH
	ld a, BANK(MapNames)
	call FarCopyData2
	ld hl, wTileMapBackup2 + 4 * SCREEN_WIDTH
.normalize
	ld a, [hl]
	cp "_"
	jr nz, .checkEnd
	ld [hl], " "
.checkEnd
	cp "@"
	jr z, .appendFloor
	inc hl
	jr .normalize

.copyLocalName
	ld a, [wMapNameSignNamePtr]
	ld e, a
	ld a, [wMapNameSignNamePtr + 1]
	ld d, a
	ld hl, wTileMapBackup2 + 4 * SCREEN_WIDTH
.copyLocalNameLoop
	ld a, [de]
	inc de
	ld [hli], a
	cp "@"
	jr nz, .copyLocalNameLoop
	dec hl ; point back at the terminator so the floor suffix can replace it

.appendFloor
; MAPFLOOR-5.19.46: append " nF" or " BnF" to the copied display text only.
; The base-name pointer remains unchanged; wMapNameSignFloor is also part of identity.
	ld a, [wMapNameSignFloor]
	and a
	ret z
	; Pokemon Mansion and Seafoam Islands are both exactly 18 columns with a normal
	; floor suffix, but 19 columns as "... BnF". Omit only the basement separator
	; for these two names; all other floor labels retain the normal space.
	ld c, a
	bit 7, a
	jr z, .writeFloorSeparator
	ld de, PokemonMansionName
	call .CompareNamePointer
	jr z, .omitFloorSeparator
	ld de, SeafoamIslandsName
	call .CompareNamePointer
	jr z, .omitFloorSeparator
.writeFloorSeparator
	ld a, c
	ld [hl], " "
	inc hl
.omitFloorSeparator
	ld a, c
.checkBasementPrefix
	bit 7, a
	jr z, .floorNumberReady
	ld [hl], "B"
	inc hl
	and $7f
.floorNumberReady
	ld b, a
	ld c, 0
	ld a, b
.countFloorTens
	cp 10
	jr c, .writeFloorDigits
	sub 10
	inc c
	jr .countFloorTens
.writeFloorDigits
	ld b, a ; ones digit
	ld a, c
	and a
	jr z, .writeFloorOnes
	add "0"
	ld [hli], a
.writeFloorOnes
	ld a, b
	add "0"
	ld [hli], a
	ld [hl], "F"
	inc hl
	ld [hl], "@"
	ret

.copySpecialName
	; bit 6 selects a private display string in this bank. The low six bits are
	; the table index; these variants participate in landmark identity but never
	; receive a floor suffix.
	and $3f
	add a
	ld c, a
	ld b, 0
	ld hl, .SpecialNameTable
	add hl, bc
	ld a, [hli]
	ld d, [hl]
	ld e, a
	ld hl, wTileMapBackup2 + 4 * SCREEN_WIDTH
.copySpecialNameLoop
	ld a, [de]
	inc de
	ld [hli], a
	cp "@"
	jr nz, .copySpecialNameLoop
	ret

; BLDG-5.19.52: local building labels. Floor suffixes are appended by the shared
; floor formatter; the roof name is already final text.
.CeladonDeptStoreName
	db "Celadon Dept.@"
.CeladonMansionName
	db "Celadon Mansion@"
.CeladonMansionRoofName
	db "Celadon Mans. Roof@"
.PewterMuseumName
	db "Pewter Museum@"

.SpecialNameTable
	dw .GameCornerName
	dw .SafariCenterName
	dw .SafariEastName
	dw .SafariNorthName
	dw .SafariWestName
	dw .FarawayIslandName
	dw .SouthernIslandName
	dw .NavelRockName
	dw .SSAnneBowName
	dw .SSAnneKitchenName
	dw .SSAnneCaptainName
	dw .MortarOutsideName
	dw .MortarInsideName
	dw .KantoLeagueLORELEI393CName
	dw .KantoLeagueBRUNO393CName
	dw .KantoLeagueAGATHA393CName
	dw .KantoLeagueLANCE393CName
	dw .KantoLeagueCHAMPION393CName
	dw .KantoLeagueHALL_OF_FAME393CName

.GameCornerName
	db "Rocket Game Corner@"
.SafariCenterName
	db "Safari Zone Center@"
.SafariEastName
	db "Safari Zone East@"
.SafariNorthName
	db "Safari Zone North@"
.SafariWestName
	db "Safari Zone West@"
.FarawayIslandName
	db "Faraway Island@"
.SouthernIslandName
	db "Southern Island@"
.NavelRockName
	db "Navel Rock@"
.SSAnneBowName
	db "Bow@"
.SSAnneKitchenName
	db "Kitchen@"
.SSAnneCaptainName
	db "Captain's Room@"
.MortarOutsideName
	db "Mt.Mortar Outside@"
.MortarInsideName
	db "Mt.Mortar Inside@"

.KantoLeagueLORELEI393CName
	db "Lorelei's Room@"
.KantoLeagueBRUNO393CName
	db "Bruno's Room@"
.KantoLeagueAGATHA393CName
	db "Agatha's Room@"
.KantoLeagueLANCE393CName
	db "Lance's Room@"
.KantoLeagueCHAMPION393CName
	db "Champion's Room@"
.KantoLeagueHALL_OF_FAME393CName
	db "Hall of Fame@"

.BuildMapNameSign
; Build a 20x4 frame in wTileMapBackup2 using graphics already mirrored in VRAM1.
	ld hl, wTileMapBackup2
	ld b, 2
	ld c, SCREEN_WIDTH - 2
	call TextBoxBorder

	; REF-374Z: both 1F names start at column 2 (one tile right of 374Y).
	; Other floors and signs still use the original centered placement.

	; Count rendered width. $54 is the "Poké" dictionary token used by the three
	; Pokémon landmark names and expands to four visible characters.
	ld de, wTileMapBackup2 + 4 * SCREEN_WIDTH
	ld c, 0
.countName
	ld a, [de]
	inc de
	cp "@"
	jr z, .haveLength
	cp $54
	jr nz, .oneCharacter
	inc c
	inc c
	inc c
.oneCharacter
	inc c
	jr .countName
.haveLength
	; The two 1F region tags are distinct from normal floor numbers.
	; Both 1F strings start at x=2, with I/O in column 12.
	; Guard physical Johto identity so unrelated signs cannot use this rule.
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .centerName
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .centerName
	ld a, [wMapNameSignFloor]
	cp MAP_NAME_SIGN_MORTAR_OUTSIDE
	jr z, .mortar1FColumn
	cp MAP_NAME_SIGN_MORTAR_INSIDE
	jr nz, .centerName
.mortar1FColumn
	ld c, 2
	jr .positionName
.centerName
	ld a, SCREEN_WIDTH
	sub c
	srl a
	ld c, a
.positionName
	ld b, 0
	ld hl, wTileMapBackup2 + 2 * SCREEN_WIDTH
	add hl, bc
	ld de, wTileMapBackup2 + 4 * SCREEN_WIDTH

	; PlaceString normally honors the global letter delay. Suppress it only while
	; constructing this off-screen tile buffer, then restore the caller's flags.
	ld a, [wd730]
	push af
	set 6, a
	ld [wd730], a
	call PlaceString
	pop af
	ld [wd730], a
	ret


.CopyMapNameSignToWindow
; Copy four rows to Window BG map $9c00 during a clean VBlank. Then write matching
; CGB attributes with palette 7 + VRAM bank 1 + BG priority, mirroring Crystal's
; text-palette/priority behavior without touching the normal overworld buffers.
;
; Always wait for a fresh VBlank rather than assuming the call happened early enough
; in the current one to finish both the tile and attribute copies safely. Mask all
; interrupt sources while waiting so InterruptWrapper cannot alter rVBK and the normal
; VBlank handler cannot consume the transfer window. Preserve the caller's IME state.
	ld a, [rIE]
	push af
	xor a
	ld [rIE], a
.waitVisible
	ld a, [rLY]
	cp SCREEN_HEIGHT_PIXELS
	jr nc, .waitVisible
.waitVBlank
	ld a, [rLY]
	cp SCREEN_HEIGHT_PIXELS
	jr c, .waitVBlank

	xor a
	ld [rVBK], a
	ld de, wTileMapBackup2
	ld hl, vBGMap1
	ld b, 4
.copyTileRow
	ld c, SCREEN_WIDTH
.copyTile
	ld a, [de]
	inc de
	ld [hli], a
	dec c
	jr nz, .copyTile
	ld a, BG_MAP_WIDTH - SCREEN_WIDTH
	add l
	ld l, a
	jr nc, .tileRowReady
	inc h
.tileRowReady
	dec b
	jr nz, .copyTileRow

	ld a, 1
	ld [rVBK], a
	ld hl, vBGMap1
	ld b, 4
.copyAttrRow
	ld c, SCREEN_WIDTH
	ld a, MAP_NAME_SIGN_ATTR
.copyAttr
	ld [hli], a
	dec c
	jr nz, .copyAttr
	ld a, BG_MAP_WIDTH - SCREEN_WIDTH
	add l
	ld l, a
	jr nc, .attrRowReady
	inc h
.attrRowReady
	dec b
	jr nz, .copyAttrRow

	xor a
	ld [rVBK], a
	ld a, 7
	ld [rWX], a
	ld a, MAP_NAME_SIGN_Y
	ld [hWY], a
	ld [rWY], a

	; This VBlank was intentionally owned by the sign transfer. Drop its pending
	; interrupt request so the normal handler cannot run late after VRAM is locked.
	ld a, [rIF]
	res 0, a
	ld [rIF], a
	pop af
	ld [rIE], a
	ret

; P6-GATE-005: section-local name strings for the six currently available
; Johto outdoor landmarks. Do not spend bytes in the full MapNames bank.
.JohtoAlphResearch393CName: db "Alph Research Ctr@"
.JohtoAlphKabuto393CName: db "Kabuto Chamber@"
.JohtoAlphOmanyte393CName: db "Omanyte Chamber@"
.JohtoAlphAerodactyl393CName: db "Aerodactyl Chamber@"
.JohtoAlphHoOh393CName: db "Ho-Oh Chamber@"
.JohtoAlphInner393CName: db "Alph Inner Chamber@"
.JohtoAlphItem413GName: db "Alph Item Room@"
.JohtoAlphWord413GName: db "Alph Word Room@"
.JohtoSilverRoom1393CName: db "Silver Cave Room 1@"
.JohtoSilverRoom2393CName: db "Silver Cave Room 2@"
.JohtoSilverRoom3393CName: db "Silver Cave Room 3@"
.JohtoSilverAnnex393CName: db "Silver Cave Annex@"
.JohtoTinEntry393CName: db "Tin Tower Entry@"
.JohtoTinBack393CName: db "Tin Tower Back@"
.JohtoMahoganyMart393CName: db "Mahogany Mart@"
.JohtoUnderSwitch393CName: db "Switch Room@"
.JohtoWhirlLugia393CName: db "Lugia Chamber@"
.JohtoUnknownName:      db "Johto@"
.JohtoNewBarkName:      db "New Bark Town@"
.JohtoRoute29Name:      db "Route 29@"
.JohtoCherrygroveName:  db "Cherrygrove City@"
.JohtoRoute30Name:      db "Route 30@"
.JohtoRoute31Name:      db "Route 31@"
.JohtoVioletName:       db "Violet City@"
.JohtoRoute36Name: db "Route 36@"
.JohtoUnionCaveName: db "Union Cave@"
.JohtoSlowpokeWellName: db "Slowpoke Well@"
.JohtoBurnedTowerName: db "Burned Tower@"
.JohtoDarkCaveName: db "Dark Cave@"
.JohtoIcePathName: db "Ice Path@"
.JohtoWhirlIslandsName: db "Whirl Islands@"
.JohtoRoute26Name: db "Route 26@"
.JohtoVictoryRoadName: db "Victory Road@"
.JohtoIndigoPlateauName: db "Indigo Plateau@"
.JohtoLeagueWill384GName: db "Will's Room@"
.JohtoLeagueKoga384GName: db "Koga's Room@"
.JohtoLeagueBruno384GName: db "Bruno's Room@"
.JohtoLeagueKaren384GName: db "Karen's Room@"
.JohtoLeagueLance384GName: db "Lance's Room@"
.JohtoLeagueHall384GName: db "Hall of Fame@"
.JohtoRoute28Name: db "Route 28@"
.JohtoSilverName: db "Silver Cave@"
.JohtoTinTower388AName: db "Tin Tower@"
.JohtoLighthouse389AName: db "Lighthouse@"
.JohtoTinRoof388AName: db "Tin Tower Roof@"
.JohtoSproutTowerName: db "Sprout Tower@"
.JohtoRoute23Name: db "Route 23@"
.JohtoRoute27Name: db "Route 27@"
.JohtoTohjoFallsName: db "Tohjo Falls@"
.JohtoDragonDenName: db "Dragon's Den@"
.JohtoDragonShrineName: db "Dragon Shrine@"
.JohtoMtMortarName: db "Mt.Mortar@" ; Gold landmark spelling
.JohtoRoute33Name: db "Route 33@"
.JohtoRoute32Name:      db "Route 32@"
.JohtoRuinsName: db "Ruins Of Alph@"
.JohtoAzaleaName: db "Azalea Town@"
.JohtoIlexName: db "Ilex Forest@"
.JohtoRoute34Name: db "Route 34@"
.JohtoUnderground393AName: db "Underground@"
.JohtoDeptStore393AName: db "Dept Store@"
.JohtoTower410CName: db "Battle Tower@"
.JohtoDeptRoof409AName: db "Dept Store Roof@"
.JohtoDeptElevator394AName: db "Dept Elevator@"
.JohtoViolet129399AName: db "Violet Mart@"
.JohtoViolet131399AName: db "Pokemon Academy@"
.JohtoViolet132399AName: db "Nickname House@"
.JohtoViolet134399AName: db "Kyle's House@"
.JohtoAzalea136400AName: db "Charcoal Kiln@"
.JohtoAzalea137400AName: db "Azalea Mart@"
.JohtoAzalea138400AName: db "Kurt's House@"
.JohtoGoldenrod141401AName: db "Bike Shop@"
.JohtoGoldenrod142401AName: db "Happiness Rater@"
.JohtoGoldenrod143401AName: db "Bill's Family@"
.JohtoGoldenrod144401AName: db "Magnet Train@"
.JohtoGoldenrod145401AName: db "Flower Shop@"
.JohtoGoldenrod147401AName: db "PP House@"
.JohtoGoldenrod148401AName: db "Name Rater@"
.JohtoGoldenrod156401AName: db "Game Corner@"
.JohtoEcruteak161402AName: db "Lugia Speech House@"
.JohtoEcruteak162402AName: db "Dance Theater@"
.JohtoEcruteak163402AName: db "Ecruteak Mart@"
.JohtoEcruteak165402AName: db "Itemfinder House@"
.JohtoOlivine32403AName: db "Tim's House@"
.JohtoOlivine33403AName: db "Olivine House@"
.JohtoOlivine34403AName: db "Speech House@"
.JohtoOlivine35403AName: db "Good Rod House@"
.JohtoOlivine36403AName: db "Olivine Cafe@"
.JohtoOlivine37403AName: db "Olivine Mart@"
.JohtoOlivine38403AName: db "Moomoo Barn@"
.JohtoOlivine39403AName: db "Moomoo Farmhouse@"
.JohtoCianwood40404AName: db "Mania's House@"
.JohtoCianwood43404AName: db "Pharmacy@"
.JohtoCianwood44404AName: db "Photo Studio@"
.JohtoSeer409CName: db "Poke Seer's House@"
.JohtoCianwood45404AName: db "Speech House@"
.JohtoMahoganyHouse75405AName: db "Speech House@"
.JohtoMahoganyHouse78405AName: db "Hidden Power House@"
.JohtoMahoganyHouse79405AName: db "Magikarp House@"
.JohtoBlackthornHouse82406AName: db "Dragon Speech Hse@"
.JohtoBlackthornHouse83406AName: db "Emy's House@"
.JohtoBlackthornHouse84406AName: db "Blackthorn Mart@"
.JohtoBlackthornHouse86406AName: db "Move Deleter House@"
.JohtoGoldenrod157401AName: db "Day Care@"
.JohtoCherry122398AName: db "Cherrygrove Mart@"
.JohtoCherry124398AName: db "Gym Speech House@"
.JohtoCherry126398AName: db "Evolution House@"
.JohtoCherry127398AName: db "Berry House@"
.JohtoCherry128398AName: db "Mr.Pokemon's House@"
; REF-408 residential names for houses that previously inherited the outdoor name.
.JohtoGuideGentsHouse408CName: db "Guide Gent's House@"
.JohtoRoute26HealHouse408CName: db "Heal House@"
.JohtoDayOfWeekSiblingsHouse408CName: db "Day-of-Week House@"
.JohtoRoute27SandstormHouse408CName: db "Sandstorm House@"
.JohtoRoute28SteelWingHouse408CName: db "Steel Wing House@"
.JohtoNewBarkLab397AName: db "Elm's Lab@"
.JohtoNewBarkHome397AName: db "Player's House@"
.JohtoNewBarkNeighbor397AName: db "Neighbor's House@"
.JohtoNewBarkElmHouse397AName: db "Elm's House@"
.JohtoGym130396AName: db "Violet Gym@"
.JohtoGym139396AName: db "Azalea Gym@"
.JohtoGym140396AName: db "Goldenrod Gym@"
.JohtoGym164396AName: db "Ecruteak Gym@"
.JohtoGym41396AName: db "Cianwood Gym@"
.JohtoGym31396AName: db "Olivine Gym@"
.JohtoGym76396AName: db "Mahogany Gym@"
.JohtoGym80396AName: db "Blackthorn Gym@"
.JohtoGym81396AName: db "Blackthorn Gym@"
.JohtoShip60395AName: db "Olivine Port@"
.JohtoShip61395AName: db "Olivine Passage@"
.JohtoShip207395AName: db "Vermilion Port@"
.JohtoShip208395AName: db "S.S. Aqua@"
.JohtoShip209395AName: db "Aqua North Cabins@"
.JohtoShip210395AName: db "Aqua West Cabins@"
.JohtoShip211395AName: db "Aqua East Cabins@"
.JohtoShip212395AName: db "S.S. Aqua@"
.JohtoShip213395AName: db "Vermilion Passage@"
.JohtoWarehouse393AName: db "Warehouse@"
.JohtoRadio392AName: db "Radio Tower@"
.JohtoGoldenrodName: db "Goldenrod City@"
.JohtoRoute35Name: db "Route 35@"
.JohtoParkName: db "National Park@"
.JohtoRoute37Name: db "Route 37@"
.JohtoEcruteakName: db "Ecruteak City@"
.JohtoRoute38Name: db "Route 38@"
.JohtoRoute39Name: db "Route 39@"
.JohtoOlivineName: db "Olivine City@"
.JohtoRoute40Name: db "Route 40@"
.JohtoRoute41Name: db "Route 41@"
.JohtoCianwoodName: db "Cianwood City@"
.JohtoRoute42Name: db "Route 42@"
.JohtoRocketName: db "Rocket Base@"
.JohtoMahoganyName: db "Mahogany Town@"
.JohtoRoute43Name: db "Route 43@"
.JohtoLakeOfRageName: db "Lake of Rage@"
.JohtoRoute44Name: db "Route 44@"
.JohtoBlackthornName: db "Blackthorn City@"
.JohtoRoute45Name: db "Route 45@"
.JohtoRoute46Name: db "Route 46@"

; REF-408: exact, directional indoor-map -> owning-area pairs.
; Residential maps, ordinary Marts and named facilities share this policy.
; Input: old wMapNameSignLastMap/Region and current runtime map identity.
; Output: carry set only for an exact child-room -> parent-area return.
; Clobbers A, BC, D, HL. No new RAM or persistent visit history.
; REF-408: directional return suppression for named and inherited indoor maps.
; The source map is matched together with the exact destination area. Entering
; the room is unaffected, so its own name still appears on every entry.
.IsAreaRoomReturn408B
	ld a, [wMapNameSignNamePtr + 1]
	and a
	ret z ; first Continue / initialization stays on its existing path
	ld a, [wCurMap]
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .legacyAreaRoomReturn413E
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .notAreaRoomReturn408B
	ld a, [wMapNameSignLastRegion]
	cp MAP_REGION_JOHTO
	jr nz, .notAreaRoomReturn408B
	ld a, [wCurLocalMapID]
	ld b, a ; exact destination parent area
	ld a, [wMapNameSignLastMap]
	ld c, a ; exact source indoor map
	ld hl, .AreaRoomReturns408B
	ld d, (.AreaRoomReturnsEnd408B - .AreaRoomReturns408B) / 2
.areaRoomReturnLoop408B
	ld a, [hli]
	cp c
	jr nz, .skipAreaRoomDestination408B
	ld a, [hli]
	cp b
	jr z, .matchedAreaRoomReturn408B
	jr .nextAreaRoomReturn408B
.skipAreaRoomDestination408B
	inc hl
.nextAreaRoomReturn408B
	dec d
	jr nz, .areaRoomReturnLoop408B
.notAreaRoomReturn408B
	and a ; clear carry on all non-matches
	ret
.matchedAreaRoomReturn408B
	scf
	ret

.legacyAreaRoomReturn413E
	; REF-413E: local named building returns in the legacy region only.
	ld a, [wCurRegion]
	cp MAP_REGION_KANTO
	jr nz, .notAreaRoomReturn408B
	ld a, [wMapNameSignLastRegion]
	cp MAP_REGION_KANTO
	jr nz, .notAreaRoomReturn408B
	ld a, [wCurMap]
	ld b, a
	ld a, [wMapNameSignLastMap]
	ld c, a
	ld hl, .LegacyAreaRoomReturns413E
	ld d, (.LegacyAreaRoomReturnsEnd413E - .LegacyAreaRoomReturns413E) / 2
	jr .areaRoomReturnLoop408B

.AreaRoomReturns408B
	; Exact named/inherited room -> local parent. Alph entry names are preserved.
	db JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID, JOHTO_CHERRYGROVE_LOCAL_ID
	db JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID, JOHTO_CHERRYGROVE_LOCAL_ID
	db JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID, JOHTO_ROUTE_32_LOCAL_ID
	db JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID, JOHTO_AZALEA_TOWN_LOCAL_ID
	db JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
	db JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID, JOHTO_MAHOGANY_TOWN_LOCAL_ID
	db JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
	db JOHTO_BURNED_TOWER_1F_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID, JOHTO_ROUTE_27_LOCAL_ID
	db JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID, JOHTO_ROUTE_26_LOCAL_ID
	db JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID, JOHTO_ROUTE_26_LOCAL_ID
	db JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
	db JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID, JOHTO_ROUTE_28_LOCAL_ID
	db JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
	db JOHTO_SPROUT_TOWER_1F_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
	db JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_TIN_TOWER_1F_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_MAHOGANY_MART_1F_LOCAL_ID, JOHTO_MAHOGANY_TOWN_LOCAL_ID
	db JOHTO_RADIO_TOWER_1F_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_VIOLET_GYM_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
	db JOHTO_AZALEA_GYM_LOCAL_ID, JOHTO_AZALEA_TOWN_LOCAL_ID
	db JOHTO_GOLDENROD_GYM_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_ECRUTEAK_GYM_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_CIANWOOD_GYM_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
	db JOHTO_OLIVINE_GYM_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_MAHOGANY_GYM_LOCAL_ID, JOHTO_MAHOGANY_TOWN_LOCAL_ID
	db JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
	db JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
	db JOHTO_ELMS_LAB_LOCAL_ID, JOHTO_NEW_BARK_LOCAL_ID
	db JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID, JOHTO_NEW_BARK_LOCAL_ID
	db JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID, JOHTO_NEW_BARK_LOCAL_ID
	db JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID, JOHTO_NEW_BARK_LOCAL_ID
	db JOHTO_ELMS_HOUSE_LOCAL_ID, JOHTO_NEW_BARK_LOCAL_ID
	db JOHTO_CHERRYGROVE_MART_LOCAL_ID, JOHTO_CHERRYGROVE_LOCAL_ID
	db JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID, JOHTO_CHERRYGROVE_LOCAL_ID
	db JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID, JOHTO_CHERRYGROVE_LOCAL_ID
	db JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID, JOHTO_ROUTE_30_LOCAL_ID
	db JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID, JOHTO_ROUTE_30_LOCAL_ID
	db JOHTO_VIOLET_MART_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
	db JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
	db JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
	db JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID, JOHTO_VIOLET_CITY_LOCAL_ID
	db JOHTO_CHARCOAL_KILN_LOCAL_ID, JOHTO_AZALEA_TOWN_LOCAL_ID
	db JOHTO_AZALEA_MART_LOCAL_ID, JOHTO_AZALEA_TOWN_LOCAL_ID
	db JOHTO_KURTS_HOUSE_LOCAL_ID, JOHTO_AZALEA_TOWN_LOCAL_ID
	db JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID, JOHTO_GOLDENROD_CITY_LOCAL_ID
	db JOHTO_DAY_CARE_LOCAL_ID, JOHTO_ROUTE_34_LOCAL_ID
	db JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_DANCE_THEATER_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_ECRUTEAK_MART_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID, JOHTO_ECRUTEAK_CITY_LOCAL_ID
	db JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_OLIVINE_CAFE_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_OLIVINE_MART_LOCAL_ID, JOHTO_OLIVINE_CITY_LOCAL_ID
	db JOHTO_ROUTE_39_BARN_LOCAL_ID, JOHTO_ROUTE_39_LOCAL_ID
	db JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID, JOHTO_ROUTE_39_LOCAL_ID
	db JOHTO_MANIAS_HOUSE_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
	db JOHTO_CIANWOOD_PHARMACY_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
	db JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
	db JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
	db JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID, JOHTO_MAHOGANY_TOWN_LOCAL_ID
	db JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID, JOHTO_LAKE_OF_RAGE_LOCAL_ID
	db JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID, JOHTO_LAKE_OF_RAGE_LOCAL_ID
	db JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
	db JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
	db JOHTO_BLACKTHORN_MART_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
	db JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID, JOHTO_BLACKTHORN_CITY_LOCAL_ID
	db JOHTO_POKE_SEERS_HOUSE_LOCAL_ID, JOHTO_CIANWOOD_CITY_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_KABUTO_WORD_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_OMANYTE_ITEM_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_OMANYTE_WORD_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_AERODACTYL_ITEM_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_AERODACTYL_WORD_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_HO_OH_ITEM_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
	db JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID
.AreaRoomReturnsEnd408B
ASSERT (.AreaRoomReturnsEnd408B - .AreaRoomReturns408B) % 2 == 0
ASSERT (.AreaRoomReturnsEnd408B - .AreaRoomReturns408B) / 2 > 0
ASSERT (.AreaRoomReturnsEnd408B - .AreaRoomReturns408B) / 2 < 256

; Keep independent cave entrances/exits and floor signs unchanged.
.LegacyAreaRoomReturns413E
	db MUSEUM_1F, PEWTER_CITY
	db CELADON_MART_1, CELADON_CITY
	db CELADON_MANSION_1, CELADON_CITY
	db GAME_CORNER, CELADON_CITY
	db POKEMONTOWER_1, LAVENDER_TOWN
	db MANSION_1, CINNABAR_ISLAND
	db SILPH_CO_1F, SAFFRON_CITY
.LegacyAreaRoomReturnsEnd413E
ASSERT (.LegacyAreaRoomReturnsEnd413E - .LegacyAreaRoomReturns413E) / 2 == 7
