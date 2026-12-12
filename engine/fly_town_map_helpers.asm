; REF-388A: Fly-only helpers kept in expansion bank $5F so the capacity-constrained
; overworld/Town Map/special-warp banks do not need to grow.



LoadPlayerSpriteGraphicsForFlyTownMap::
; Fly Map temporarily forces hTilesetType = 0. Keep the original loader for
; Walking/Bike, but reload only the four Surf tiles used by the current-player
; Town Map marker so Surf is not converted to Walking. BirdSprite starts at
; vSprites + $40 (tile 4), so these tiles do not overlap the Fly cursor.
	ld a, [wWalkBikeSurfState]
	cp 2
	jp nz, LoadPlayerSpriteGraphics
	call GetSurfPlayerSpriteGraphics
	ld hl, vNPCSprites
	ld c, 4
	jp CopyVideoData

LoadSurfingPlayerSpriteGraphicsByUser::
; Load the full overworld Surf sheet selected when Surf was started.
	call GetSurfPlayerSpriteGraphics
	ld hl, vNPCSprites
	ld c, $0c
	push bc
	push de
	push hl
	call CopyVideoData
	pop hl
	pop de
	pop bc
	ld a, $c0
	add e
	ld e, a
	jr nc, .noCarry
	inc d
.noCarry
	set 3, h
	jp CopyVideoData

GetSurfPlayerSpriteGraphics::
; SRF-5.62.64: Return DE = sheet, B = bank for local callers, H = bank for
; callers using callba (Bankswitch restores B on return).
; A removed/non-Surf-capable mount falls back to the ordinary Seel sheet.
	ld a, [wd728]
	bit 2, a
	jr z, .checkLapras
	call FindSurfingPikachuInParty
	jr c, .usePikachu
	ld hl, wd728
	res 2, [hl]
.checkLapras
	ld a, [wSurfingLaprasFlag]
	cp 1
	jr nz, .useSeel
	call FindSurfingLaprasInParty
	jr c, .useLapras
	xor a
	ld [wSurfingLaprasFlag], a
.useSeel
	ld de, SeelSprite
	ld b, BANK(SeelSprite)
	jr .returnBank
.usePikachu
	ld de, SurfingPikachu
	ld b, BANK(SurfingPikachu)
	jr .returnBank
.useLapras
	ld de, LaprasOverworldSprite
	ld b, BANK(LaprasOverworldSprite)
.returnBank
	ld h, b
	ret

PreferSurfingPokemonForFieldSurf::
; SRF-5.62.64: Water interaction prefers Surf Pikachu, then Surf Lapras.
; Manual party-menu Surf retains the exact Pokemon chosen by the player.
	call FindSurfingPikachuInParty
	jr c, .found
	call FindSurfingLaprasInParty
	ret nc
.found
	ld [wWhichPokemon], a
	ret

FindSurfingPikachuInParty:
	ld b, PIKACHU
	jr FindSurfingPokemonInParty

FindSurfingLaprasInParty:
	ld b, LAPRAS

FindSurfingPokemonInParty:
; Find the first party member of species B that actually knows Surf.
; out: carry set and A = party index if found; carry clear if not found.
	ld a, [wPartyCount]
	and a
	ret z
	ld c, 0
	ld de, wPartySpecies
	ld hl, wPartyMon1Moves
.checkPokemon
	ld a, [de]
	inc de
	cp b
	jr nz, .skipMoves
	ld a, [hli]
	cp SURF
	jr z, .found
	ld a, [hli]
	cp SURF
	jr z, .found
	ld a, [hli]
	cp SURF
	jr z, .found
	ld a, [hli]
	cp SURF
	jr z, .found
	ld a, wPartyMon2 - wPartyMon1 - NUM_MOVES
	jr .advanceMoves
.skipMoves
	ld a, wPartyMon2 - wPartyMon1
.advanceMoves
	add l
	ld l, a
	ld a, 0
	adc h
	ld h, a
	inc c
	ld a, [wPartyCount]
	cp c
	jr nz, .checkPokemon
	and a
	ret
.found
	ld a, c
	scf
	ret

StartSurfingWithSelectedPokemon::
; SRF-5.62.64: Record the selected mount, independent of party order.
	xor a
	ld [wSurfingLaprasFlag], a
	ld hl, wd728
	res 2, [hl]
	ld a, [wWhichPokemon]
	ld e, a
	ld d, 0
	ld hl, wPartySpecies
	add hl, de
	ld a, [hl]
	cp PIKACHU
	jr z, .pikachu
	cp LAPRAS
	jr nz, .gotSurfUser
	ld a, 1
	ld [wSurfingLaprasFlag], a
	jr .gotSurfUser
.pikachu
	ld hl, wd728
	set 2, [hl]
.gotSurfUser
	ld hl, wd730
	set 7, [hl]
	ld a, 2
	ld [wWalkBikeSurfState], a
	call PlayDefaultMusic
	ld hl, SurfingGotOnText
	jp PrintText

SurfingGotOnText:
	TX_FAR _SurfingGotOnText
	db "@"

InitTownMapLocationFromPlayerMap::
; Initialize ordinary Town Map Up/Down browsing from the player's displayed
; Town Map position rather than from Pallet Town.
;
; in: E = map/selector currently used to draw the player's Town Map position
; out: wWhichTownMapLocation = matching/nearest TownMapOrder index
;
; E is used deliberately: callab/callba replace A with the destination ROM bank,
; while DE survives Bankswitch. First use an exact selector match. If the player
; is on an interior map that is not itself in TownMapOrder, fall back to the
; nearest Town Map coordinates. F23.15fix keeps all Route 20/Seafoam pseudo
; selectors as real browse nodes, so the displayed selector can be scanned as-is.
	ld a, e
	cp JOHTO_RUNTIME_MAP_HANDLE
	jr nz, .kantoPlayerMap
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .kantoPlayerMap
	ld a, [wCurLocalMapID]
	ld e, a
	callab JohtoCenterLocation413
	callab GetJohtoActiveSlot
	ld a, e
	cp JOHTO_INVALID_ACTIVE_SLOT
	jr z, .nativeMapUnknown
	; Active slots and Town Map browsing indices are not interchangeable:
	; slot 5 is Guide Gent's House, but it browses at Cherrygrove (2).
	push de
	ld d, 0
	ld hl, JohtoPilotTownMapBrowseIndexBySlot
	add hl, de
	ld a, [hl]
	ld [wWhichTownMapLocation], a
	pop de
	ret
.nativeMapUnknown
	xor a
	ld [wWhichTownMapLocation], a
	ret
.kantoPlayerMap
	ld d, e ; preserve displayed selector for the exact-ID scan
	xor a
	ld [wBuffer + 1], a ; current TownMapOrder index
	ld hl, TownMapOrderAnchorMapIDs
.exactLoop
	ld a, [hli]
	cp $ff
	jr z, .findByCoords
	cp d
	jr z, .storeCurrentIndex
	ld a, [wBuffer + 1]
	inc a
	ld [wBuffer + 1], a
	jr .exactLoop
.storeCurrentIndex
	ld a, [wBuffer + 1]
	ld [wWhichTownMapLocation], a
	ret
.findByCoords
	ld e, d
	callba LoadTownMapEntryFromE
	ld a, d
	ld [wBuffer + 2], a ; player's Town Map y
	ld a, e
	ld [wBuffer + 3], a ; player's Town Map x
	ld a, $ff
	ld [wBuffer], a ; best Manhattan distance seen so far
	xor a
	ld [wBuffer + 1], a
	ld [wWhichTownMapLocation], a ; safe fallback = Pallet Town
	ld hl, TownMapOrderAnchorMapIDs
.coordLoop
	ld a, [hli]
	cp $ff
	ret z
	ld e, a ; E survives the far-call bankswitch
	push hl
	callba LoadTownMapEntryFromE ; returns D = y, E = x
	ld a, [wBuffer + 2]
	ld c, a
	ld a, d
	sub c
	jr nc, .haveYDistance
	cpl
	inc a
.haveYDistance
	ld h, a
	ld a, [wBuffer + 3]
	ld c, a
	ld a, e
	sub c
	jr nc, .haveXDistance
	cpl
	inc a
.haveXDistance
	add h
	jr z, .exactCoords
	ld c, a ; C = Manhattan distance for this TownMapOrder entry
	ld a, [wBuffer]
	cp c
	jr c, .next ; existing best is smaller
	jr z, .next ; keep the earlier entry when distances tie
	ld a, c
	ld [wBuffer], a
	ld a, [wBuffer + 1]
	ld [wWhichTownMapLocation], a
.next
	pop hl
	ld a, [wBuffer + 1]
	inc a
	ld [wBuffer + 1], a
	jr .coordLoop
.exactCoords
	ld a, [wBuffer + 1]
	ld [wWhichTownMapLocation], a
	pop hl
	ret

; Mirror TownMapOrder in this roomy expansion bank. The entries come from the
; same macro as the real list, so geographic-order edits cannot make them drift.
TownMapOrderAnchorMapIDsLeadingSentinel:
	db $ff
TownMapOrderAnchorMapIDs:
	TownMapOrderEntries
TownMapOrderAnchorMapIDsEnd:
	db $ff

GetFlyTownMapPlayerMap::
; Return the logical Town Map area for the player's current position.
; Route 20 contains both Seafoam land and the west/east sea lanes, so classify
; that map before the generic landmark-anchor overrides.
;
; out: D = map/selector whose Town Map coordinates/name should be displayed.
	ld a, [wCurMap]
	ld d, a
	; F23.12n Route 20 / Seafoam geography is kept in roomy bank $34.
	; The helper sets carry when it handled the current map and returns D as
	; the logical Town Map selector; otherwise D remains the real map ID.
	callba ClassifyRoute20SeafoamTownMap
	ret c
.scanOverrides
	ld hl, FlyTownMapPlayerOverrides
.loop
	ld a, [hli]
	cp $ff
	ret z
	cp d
	jr nz, .skipMapEntry
	ld a, [hli]
	ld e, a ; anchor y
	ld a, [wYCoord]
	cp e
	jr z, .checkX
	inc e ; also accept the tile immediately below the anchor
	cp e
	jr nz, .skipXAndSelector
.checkX
	ld a, [hli]
	ld e, a
	ld a, [wXCoord]
	cp e
	jr nz, .skipSelector
	ld d, [hl]
	ret
.skipMapEntry
	inc hl ; anchor y
	inc hl ; x
	inc hl ; selector map
	jr .loop
.skipXAndSelector
	inc hl ; x
	inc hl ; selector map
	jr .loop
.skipSelector
	inc hl ; selector map
	jr .loop


FlyTownMapPlayerOverrides:
	; actual map, anchor y, anchor x, Town Map selector
	; The immediately lower tile is also treated as the same landmark.
	;
	; Fly landing anchors. Mt. Moon and Rock Tunnel intentionally retain their
	; legacy Pokemon Center landing points so opening Town Map after Fly keeps the
	; selected landmark name/position.
	db ROUTE_4,        5, 11, MT_MOON_3
	db ROUTE_10,      19, 11, ROCK_TUNNEL_1
	db ROUTE_10,      39,  6, POWER_PLANT
	db CERULEAN_CITY, 11,  4, UNKNOWN_DUNGEON_1
	db ROUTE_25,       3, 45, BILLS_HOUSE
	db FUCHSIA_CITY,   3, 18, SAFARI_ZONE_ENTRANCE
	db ROUTE_23,      31,  4, VICTORY_ROAD_1
	db ROUTE_2,        9, 12, DIGLETTS_CAVE_EXIT ; Diglett's Cave Route 2 side
	db ROUTE_11,       5,  4, DIGLETTS_CAVE_ENTRANCE ; Diglett's Cave Route 11 side

	; Additional real entrances that share the same Town Map landmark. These do
	; not change Fly destinations; they only make ordinary Town Map display
	; consistent where that extra entrance is intentionally treated as the same
	; landmark. Victory Road intentionally keeps only its Fly-side Route 23 anchor.
	db ROUTE_4,        5, 18, MT_MOON_3
	db ROUTE_4,        5, 24, MT_MOON_3
	db ROUTE_10,      17,  8, ROCK_TUNNEL_1
	db ROUTE_10,      53,  8, ROCK_TUNNEL_1
	db $ff


UpdateSeafoamEntranceSource::
; DEV-336: EnterMap already calls this ROMX hook after map data and warp
; objects are loaded. Re-arm Johto Gold Pokecenter's collision-only carpets
; on arrival without adding a new call to the capacity-constrained ROM0.
; The two registered carpet cells (3,7)/(4,7) require standing+DOWN,
; and may never behave as generic STEP_ON warps.
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .checkSeafoam
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID
    jr z, .centerArrival
    cp JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID
    ret nz
.centerArrival
    ld hl, wd736
    res 2, [hl]
    callba IsPlayerStandingOnWarp
    ret
.checkSeafoam
; Remember which Route 20 side was used to enter Seafoam Islands 1F and unlock
; only that entrance's Fly destination. This keeps the two entrances independent:
; wWarpedFromWhichWarp is the zero-based index of the source Route 20 warp:
;   source index 0 / Route 20 (48,5) = west/red-side Seafoam Fly point (flag2 bit 1)
;   source index 1 / Route 20 (58,9) = original east-side Seafoam Fly point (flag1 bit 4)
; The source byte is temporary; the unlock bits themselves are saved permanently.
; Only overwrite the source on a real Route 20 -> Seafoam 1F transition. Internal
; Seafoam floor changes must preserve the latest external entrance.
	ld a, [wCurMap]
	cp SEAFOAM_ISLANDS_1
	ret nz
	ld a, [wWarpedFromWhichMap]
	cp ROUTE_20
	ret nz
	ld a, [wWarpedFromWhichWarp]
	and a ; Route 20 source warp index 0 = (48,5), west/red side
	jr z, .west
	cp 1 ; Route 20 source warp index 1 = (58,9), east side
	ret nz
	ld a, 2
	ld [wSeafoamEntranceSource], a
	ld hl, wSpecialFlyVisitedFlag
	set 4, [hl] ; original/east Seafoam destination
	ret
.west
	ld a, 1
	ld [wSeafoamEntranceSource], a
	ld hl, wSpecialFlyVisitedFlag2
	set 1, [hl] ; west/red-side Seafoam destination
	ret

FindCityFlyLocationFromSpecialAnchor::
; Switch from the Fly special axis back to the city axis without losing the
; current geographic position.
;
; in:  D = 0 for Down/previous, 1 for Up/next
;      E = currently selected special Fly selector
;      wBuffer = already rebuilt city Fly list
; out: DE = pointer to the selected visited city entry in wBuffer
;
; Find the special selector's explicit TownMapOrder anchor, then walk normal
; Town Map geography in the requested direction. City map IDs are the original
; contiguous PALLET_TOWN..SAFFRON_CITY Fly entries, so wBuffer + 1 + map ID is
; their availability slot. Locked/unvisited cities are skipped; wrap happens
; only after reaching the corresponding end of TownMapOrder.
	ld a, d
	push af ; direction
	ld c, e ; special selector
	ld hl, SpecialFlyLocationEntries
.findSpecialRow
	ld a, [hli]
	cp $ff
	jp z, .fallback
	cp c
	jr z, .haveSpecialRow
	inc hl ; TownMapOrder anchor
	inc hl ; flag-byte offset
	inc hl ; bit mask
	jr .findSpecialRow
.haveSpecialRow
	ld c, [hl] ; TownMapOrder anchor
	ld hl, TownMapOrderAnchorMapIDs
.findAnchor
	ld a, [hli]
	cp $ff
	jp z, .fallback
	cp c
	jr nz, .findAnchor
	dec hl ; point at the matched special anchor
	pop af ; direction
	and a
	jr nz, .scanNext

.scanPrevious
	dec hl
	ld a, [hl]
	cp $ff
	jr z, .wrapPrevious
	call .tryCity
	jr nc, .scanPrevious
	ret
.wrapPrevious
	ld hl, TownMapOrderAnchorMapIDsEnd
	jr .scanPrevious

.scanNext
	inc hl
	ld a, [hl]
	cp $ff
	jr z, .wrapNext
	call .tryCity
	jr nc, .scanNext
	ret
.wrapNext
	ld hl, TownMapOrderAnchorMapIDsLeadingSentinel
	jr .scanNext

.tryCity
; in: A = TownMapOrder map ID, HL = scan pointer
; out: carry set and DE = city-list pointer when this is a visited Fly city;
;      carry clear otherwise. HL scan pointer is preserved on failure.
	cp SAFFRON_CITY + 1
	jr nc, .notCity
	push hl
	ld e, a
	ld d, 0
	ld hl, wBuffer + 1
	add hl, de
	ld a, [hl]
	cp $fe
	jr z, .unavailableCity
	cp $ff
	jr z, .unavailableCity
	ld d, h
	ld e, l
	pop hl
	scf
	ret
.unavailableCity
	pop hl
.notCity
	and a ; clear carry
	ret

.fallback
; Defensive fallback for a future special selector/anchor table mismatch.
; Normal saves always have at least Pallet Town available.
	pop af
	ld hl, wBuffer + 1
.findFirstVisitedCity
	ld a, [hli]
	cp $ff
	jr z, .fallbackPallet
	cp $fe
	jr z, .findFirstVisitedCity
	dec hl
	ld d, h
	ld e, l
	ret
.fallbackPallet
	ld de, wBuffer + 1
	ret

BuildSpecialFlyLocationsList::
; Build the special horizontal-axis list in the same geographic browsing order
; as TownMapOrder, rather than in historical feature/bit-assignment order.
; Each table row is: selector, TownMapOrder anchor, flag-byte offset from
; wSpecialFlyVisitedFlag2, bit mask. The saved bit assignments stay unchanged.
	ld hl, wBuffer
	ld [hl], $ff
	inc hl
	ld de, SpecialFlyLocationEntries
.loop
	ld a, [de]
	inc de
	cp $ff
	jr z, .done
	ld c, a ; selector
	inc de ; skip TownMapOrder anchor
	ld a, [de]
	inc de
	push hl
	ld hl, wSpecialFlyVisitedFlag2
	and a
	jr z, .gotFlagByte
	inc hl ; offset 1 = wSpecialFlyVisitedFlag
.gotFlagByte
	ld a, [hl]
	pop hl
	ld b, a
	ld a, [de]
	inc de
	and b
	ld a, $fe
	jr z, .store
	ld a, c
.store
	ld [hli], a
	jr .loop
.done
	ld [hl], $ff
	ret

BuildSpecialFlyLocationsListFromCityAnchor::
; Match ROM-1.46: from a city, find the geographically nearest unlocked
; special in the requested direction; once on the special axis, Left/Right
; traverse the independent preferred-order list (not geography order).
;
; in:  D = 0 Left, 1 Right; E = current city map selector
; out: DE = boundary pointer consumed by moveSpecialLeft/Right
;      carry set = Right, carry clear = Left
;      wBuffer = special Fly list (leading/end sentinels, locked=$fe)
; Keep wBuffer + 25 for the direction: the 14-entry list ends at +15.
	push de
	call BuildSpecialFlyLocationsList
	pop de
	ld a, d
	ld [wBuffer + 25], a
	; Find the current city in the ordinary geographic TownMapOrder.
	ld hl, TownMapOrderAnchorMapIDs
	ld b, 0
.findCityAnchor
	ld a, [hli]
	cp $ff
	jr z, .cityNotFound
	cp e
	jr z, .haveCityAnchor
	inc b
	jr .findCityAnchor
.cityNotFound
	ld b, 0 ; same safe Pallet fallback as the previous implementation
.haveCityAnchor
	; Scan ALL special entries, even though their display order is not sorted
	; geographically.  Keep closest distance in C and best list pointer on
	; stack; equal-distance ties keep the earliest ROM-1.46-style list entry.
	ld de, 0
	push de
	ld hl, SpecialFlyAnchorIndices
	ld de, wBuffer + 1
	ld c, $ff
.scanCandidate
	ld a, [de]
	cp $ff
	jr z, .scanDone
	cp $fe
	jr z, .nextCandidate
	ld a, [wBuffer + 25]
	and a
	jr z, .leftCandidate
	ld a, [hl] ; Right: special - city, only nonnegative distances
	sub b
	jr c, .nextCandidate
	jr .compareDistance
.leftCandidate
	ld a, b ; Left: city - special, only nonnegative distances
	sub [hl]
	jr c, .nextCandidate
.compareDistance
	cp c
	jr nc, .nextCandidate
	ld c, a
	pop af ; discard previous best pointer
	push de
.nextCandidate
	inc hl
	inc de
	jr .scanCandidate
.scanDone
	pop de ; chosen special pointer, or zero if there is no candidate here
	ld a, d
	or e
	jr z, .wrapDirection
	ld a, [wBuffer + 25]
	and a
	jr z, .selectedLeft
	dec de ; caller's Right loop first increments HL
	scf
	ret
.selectedLeft
	inc de ; caller's Left loop first decrements HL
	and a
	ret
.wrapDirection
	ld a, [wBuffer + 25]
	and a
	jr z, .wrapLeft
	ld de, wBuffer ; Right starts at first unlocked entry
	scf
	ret
.wrapLeft
	ld de, wBuffer + 1 + (SpecialFlyLocationEntriesEnd - SpecialFlyLocationEntries) / 4
	and a ; Left starts at last unlocked entry
	ret

SpecialFlyLocationEntries:
	; selector, TownMapOrder anchor, flag-byte offset (0=flag2, 1=flag1), bit mask
	; ROM-1.46 special-axis order, with RPP-only Mt. Moon Square retained.
	; Anchor column is geographic map identity, NOT the list position.
	db VIRIDIAN_FOREST,         VIRIDIAN_FOREST,          0, %00000100 ; flag2 bit 2
	db DIGLETTS_CAVE_EXIT,      DIGLETTS_CAVE_EXIT,       0, %00001000 ; flag2 bit 3, Route 2 side
	db MT_MOON_3,               MT_MOON_1,                1, %00000001 ; flag1 bit 0
	db MT_MOON_SQUARE,          MT_MOON_SQUARE,           1, %00000010 ; flag1 bit 1
	db UNKNOWN_DUNGEON_1,       UNKNOWN_DUNGEON_1,        1, %00100000 ; flag1 bit 5, Cerulean Cave
	db BILLS_HOUSE,             BILLS_HOUSE,              1, %01000000 ; flag1 bit 6, Sea Cottage
	db ROCK_TUNNEL_1,           ROCK_TUNNEL_POKECENTER,   1, %00000100 ; flag1 bit 2
	db POWER_PLANT,             POWER_PLANT,              1, %00001000 ; flag1 bit 3
	db DIGLETTS_CAVE_ENTRANCE, DIGLETTS_CAVE_ENTRANCE,  0, %00010000 ; flag2 bit 4, Route 11 side
	db CELADON_MART_ROOF,       CELADON_MART_ROOF,        0, %00100000 ; flag2 bit 5
	db SAFARI_ZONE_ENTRANCE,    SAFARI_ZONE_EAST,         1, %10000000 ; flag1 bit 7
	db SEAFOAM_ISLANDS_1,       SEAFOAM_ISLANDS_2,        1, %00010000 ; flag1 bit 4, east side
	db UNUSED_MAP_F1,           UNUSED_MAP_F1,            0, %00000010 ; flag2 bit 1, west/red side
	db VICTORY_ROAD_1,          VICTORY_ROAD_3,           0, %00000001 ; flag2 bit 0
SpecialFlyLocationEntriesEnd:
	db $ff

; Geographic TownMapOrder indices parallel to the preferred-order entries.
; Keep aligned if entries change. City -> special selection uses these indices,
; while special -> city still uses the original selector anchors above.
SpecialFlyAnchorIndices:
	db 4, 5, 8, 9, 11, 15, 22, 24, 20, 30, 41, 44, 45, 51
SpecialFlyAnchorIndicesEnd:
ASSERT SpecialFlyAnchorIndicesEnd - SpecialFlyAnchorIndices == (SpecialFlyLocationEntriesEnd - SpecialFlyLocationEntries) / 4


MarkSpecialFlyLocationVisited::
	callab JohtoPilotRecordFlyVisit
; Unlock extra Fly destinations only when the player actually loads the chosen
; landmark map. Diglett's Cave remains entrance-based because its two ends are
; distinct Fly destinations. Bits 0-7 use wSpecialFlyVisitedFlag; bit indices 8+ map
; to the corresponding bits of wSpecialFlyVisitedFlag2. Seafoam is handled separately by
; UpdateSeafoamEntranceSource so each Route 20 entrance unlocks independently.
	ld a, [wCurMap]
	ld d, a
	ld hl, SpecialFlyVisitedMaps
.loop
	ld a, [hli]
	cp $ff
	ret z
	cp d
	jr z, .found
	inc hl ; skip destination bit index
	jr .loop
.found
	ld c, [hl]
	ld hl, wSpecialFlyVisitedFlag
	ld a, c
	cp 8
	jr c, .setFlag
	sub 8
	ld c, a
	ld hl, wSpecialFlyVisitedFlag2
.setFlag
	ld b, FLAG_SET
	predef FlagActionPredef
	ret

SpecialFlyVisitedMaps:
	; map, special Fly bit index
	; Mt. Moon, Rock Tunnel, and Cerulean Cave unlock only from their canonical
	; first/entrance floor. Seafoam is intentionally absent here because its two
	; Route 20 entrances now have separate unlock bits.
	db MT_MOON_1, 0
	db MT_MOON_SQUARE, 1
	db ROCK_TUNNEL_1, 2
	db POWER_PLANT, 3
	db UNKNOWN_DUNGEON_1, 5
	db BILLS_HOUSE, 6
	db SAFARI_ZONE_ENTRANCE, 7
	db VIRIDIAN_FOREST, 10 ; flag2 bit 2
	db DIGLETTS_CAVE_EXIT, 11 ; flag2 bit 3, Route 2 side
	db DIGLETTS_CAVE_ENTRANCE, 12 ; flag2 bit 4, Route 11 side
	db CELADON_MART_ROOF, 13 ; flag2 bit 5
	db VICTORY_ROAD_1, 8
	db $ff

TryLoadSpecialTownMapEntry::
; Exact Town Map entries for selector/entrance/interior IDs that must not be inserted into
; InternalMapEntries (that table intentionally uses range/upper-bound semantics).
; in: E = map/selector ID
; out on match: carry set, D = y, E = x, HL = name pointer
; out on miss: carry clear
	ld a, e
	cp JOHTO_RUNTIME_MAP_HANDLE
	jp z, .johtoPilot
	ld a, e
	; LNK-5.55.00: Cable Club maps need exact room names instead of the
	; InternalMapEntries upper-bound fallback to Pokemon League.
	cp TRADE_CENTER
	jr z, .tradeCenter
	cp COLOSSEUM
	jr z, .colosseum
	cp UNUSED_MAP_F1
	jr z, .seafoamWest
	cp UNUSED_MAP_F2
	jr z, .route20West
	cp UNUSED_MAP_F3
	jr z, .route19East
	cp DIGLETTS_CAVE_EXIT
	jr z, .diglettRoute2
	cp DIGLETTS_CAVE_ENTRANCE
	jr z, .diglettRoute11
	cp CELADON_MART_ROOF
	jr z, .celadonMartRoof
	and a ; clear carry
	ret
.johtoPilot
	ld a, [wCurRegion]
	cp MAP_REGION_JOHTO
	jr nz, .johtoPilotUnknown
	ld a, [wCurLocalMapID]
	ld e, a
	callab JohtoCenterLocation413
	callab GetJohtoActiveSlot
	ld a, e
	cp JOHTO_INVALID_ACTIVE_SLOT
	jr z, .johtoPilotUnknown
	ld e, a
	call LoadJohtoPilotTownMapEntryFromSlot
	scf
	ret
.johtoPilotUnknown
	ld d, 0
	ld e, 0
	ld hl, AreaUnknownText
	scf ; $FC must never fall through to ExternalMapEntries[$FC]
	ret
.tradeCenter
	ld d, 36
	ld e, 92
	ld hl, TradeCenterName
	scf
	ret
.colosseum
	ld d, 36
	ld e, 92
	ld hl, ColosseumName
	ld a, [wLinkBattleMode]
	cp LINK_MODE_COLOSSEUM_50
	jr nz, .colosseumNameReady
	ld hl, Colosseum50Name
.colosseumNameReady
	scf
	ret
.seafoamWest
	ld d, 140
	ld e, 72
	ld hl, SeafoamIslandsName
	scf
	ret
.route20West
	ld d, 148
	ld e, 70
	ld hl, Route20Name
	scf
	ret
.route19East
	ld d, 148
	ld e, 90
	ld hl, Route19Name
	scf
	ret
.diglettRoute2
	ld d, 68
	ld e, 68
	ld hl, DiglettsCaveName
	scf
	ret
.diglettRoute11
	ld d, 84
	ld e, 124
	ld hl, DiglettsCaveName
	scf
	ret
.celadonMartRoof
	ld d, 68
	ld e, 92
	ld hl, CeladonDeptRoofName
	scf
	ret

; Active-slot-ordered Johto Town Map entries. Name pointers are resolved by their owning banks.
JohtoPilotTownMapEntries::
    db 116, 148
    dw JohtoPilotNewBarkTownName
    db 116, 136
    dw JohtoPilotRoute29Name
    db 116, 108
    dw JohtoPilotCherrygroveName
    db 96, 108
    dw JohtoPilotRoute30Name
    db 76, 104
    dw JohtoPilotRoute31Name
    ; Slot 5: Guide Gent's House (stable ID 125) shares Cherrygrove's Town Map area.
    ; This is an indoor map entry, not an additional Fly destination.
    db 116, 108
    dw JohtoPilotCherrygroveName
    db 76, 92
    dw JohtoPilotVioletName
    db 76, 104
    dw JohtoPilotRoute31Name
    ; Slot 8: Route32 (stable ID 7), Gold landmark index 7.
    db 108, 92
    dw JohtoPilotRoute32Name
    ; Slot 9: Route32/Alph gate inherits the Route32-side landmark.
    db 108, 92
    dw JohtoPilotRoute32Name
    ; Slot 10: Ruins of Alph outside, Gold landmark 8.
    db 92, 84
    dw JohtoPilotRuinsOfAlphName
    db 76, 72 ; north gate Route36 name/landmark
    dw JohtoPilotRoute36Name
    db 76, 72 ; Route36 Gold landmark index 19
    dw JohtoPilotRoute36Name
    db 140, 92 ; Gold Union Cave landmark 9
    dw JohtoPilotUnionCaveName
    db 140, 90 ; Route33 Gold landmark index 10
    dw JohtoPilotRoute33Name
    db 140, 76
    dw JohtoPilotSouthAzaleaName
    db 140, 76
    dw JohtoPilotSouthAzaleaName
    db 136, 60
    dw JohtoPilotSouthIlexName
    db 128, 60
    dw JohtoPilotSouthRoute34Name
    db 128, 60
    dw JohtoPilotSouthRoute34Name
    db 108, 60
    dw JohtoPilotSouthGoldenrodName
    db 92, 60 ; slot 21 Route35 Goldenrod Gate, neutral Route35 label
    dw JohtoPilotNorthRoute35Name
    db 92, 60 ; slot 22 Route35 Gold landmark
    dw JohtoPilotNorthRoute35Name
    db 76, 60 ; slot23 National Park
    dw JohtoPilotNationalParkName
    db 92, 60 ; slot24 south park gate inherits Route35 landmark
    dw JohtoPilotNorthRoute35Name
    db 76, 72 ; slot25 east park gate inherits Route36 landmark
    dw JohtoPilotRoute36Name
    db 68, 76 ; slot 26 Route37
    dw JohtoPilotRoute37Name
    db 60, 76 ; slot 27 Ecruteak City
    dw JohtoPilotEcruteakName
    db 60, 60 ; slot 28 Route38/Ecruteak gate inherits Route38 landmark
    dw JohtoPilotRoute38Name
    db 60, 60 ; slot 29 Route38 Gold landmark 24
    dw JohtoPilotRoute38Name
    db 64, 44 ; slot 30 Route39 Gold landmark 25
    dw JohtoPilotRoute39Name
    db 76, 44 ; slot 31 Olivine City Gold landmark 26
    dw JohtoPilotOlivineName
    db 80, 36 ; slot 32 Route40 Gold landmark 28
    dw JohtoPilotRoute40Name
    db 116, 36 ; slot 33 Route41 Gold landmark 30
    dw JohtoPilotRoute41Name
    db 116, 28 ; slot 34 Cianwood City Gold landmark 31
    dw JohtoPilotCianwoodName
    db 60, 100 ; slot35 Route42 east gate inherits Route42 landmark 32
    dw JohtoPilotRoute42Name
    db 60, 100 ; slot36 Route42
    dw JohtoPilotRoute42Name
    db 60, 116 ; slot37 Mahogany Town landmark 34
    dw JohtoPilotMahoganyName
    db 60, 116 ; slot38 Route43MahoganyGate, parent Mahogany
    dw JohtoPilotMahoganyName
    db 52, 116 ; slot39 Route43, Gold landmark35
    dw JohtoPilotRoute43Name
    db 52, 116 ; slot40 Route43Gate, neutral: Route43 parent landmark35
    dw JohtoPilotRoute43Name
    db 44, 116 ; slot41 Lake of Rage, Gold landmark36
    dw JohtoPilotLakeOfRageName
    db 60, 128 ; slot42 Route44, Gold landmark37
    dw JohtoPilotRoute44Name
    db 60, 140 ; slot43 Blackthorn City, Gold landmark39
    dw JohtoPilotBlackthornName
    db 80, 140 ; slot44 Route45, Gold landmark41
    dw JohtoPilotRoute45Name
    db 104, 132 ; slot45 Route46, Gold landmark43
    dw JohtoPilotRoute46Name
    db 116, 136 ; slot46 Gate, Route29 landmark1
    dw JohtoPilotRoute29Name
    db 116, 108 ; slot47 Cherrygrove Pokecenter shares Cherrygrove landmark
    dw JohtoPilotCherrygroveName
    db 108, 92 ; slot48 Route32 Pokecenter shares Route32 landmark, not a Fly stop
    dw JohtoPilotRoute32Name
    db 140, 76 ; slot49 Azalea Center, same Town Map point as Azalea Town
    dw JohtoPilotSouthAzaleaName
    db 76, 92 ; slot50 Violet Center
    dw JohtoPilotVioletName
    db 108, 60 ; slot51 Goldenrod Center
    dw JohtoPilotSouthGoldenrodName
    db 60, 76 ; slot52 Ecruteak Center
    dw JohtoPilotEcruteakName
    db 76, 44 ; slot53 Olivine Center
    dw JohtoPilotOlivineName
    db 116, 28 ; slot54 Cianwood Center
    dw JohtoPilotCianwoodName
    db 60, 116 ; slot55 Mahogany Center
    dw JohtoPilotMahoganyName
    db 60, 140 ; slot56 Blackthorn Center inherits Blackthorn City
    dw JohtoPilotBlackthornName
    db 140, 92 ; slot57 Union Cave B1F inherits cave landmark
    dw JohtoPilotUnionCaveName
    db 140, 92 ; slot58 Union Cave B2F inherits cave landmark
    dw JohtoPilotUnionCaveName
    db 138, 78 ; slot59 Slowpoke Well B1F
    dw JohtoPilotSlowpokeWellName
    db 138, 78 ; slot60 Slowpoke Well B2F
    dw JohtoPilotSlowpokeWellName
    db 60, 76 ; slot61 Burned Tower 1F -> Ecruteak City landmark
    dw JohtoPilotEcruteakName
    db 60, 76 ; slot62 Burned Tower B1F -> Ecruteak City landmark
    dw JohtoPilotEcruteakName
    db 76, 104 ; slot63 Dark Cave inherits Route31 Town Map landmark
    dw JohtoPilotRoute31Name
    db 80, 140 ; slot64 Dark Cave Blackthorn side follows Route45 landmark
    dw JohtoPilotRoute45Name
    db 54, 138 ; slot65 Ice Path 1F Gold landmark
    dw JohtoPilotIcePathName
    db 54, 138 ; slot66 Ice Path B1F shares 1F landmark
    dw JohtoPilotIcePathName
    db 54, 138 ; slot67 Ice Path B2F Mahogany Side
    dw JohtoPilotIcePathName
    db 54, 138 ; slot68 Ice Path B3F
    dw JohtoPilotIcePathName
    db 54, 138 ; slot69 Ice Path B2F Blackthorn Side
    dw JohtoPilotIcePathName
    db 60,  92 ; slot70 Mount Mortar 1F Outside, Gold Mt.Mortar landmark
    dw JohtoPilotMtMortarName
    db 60,  92 ; slot71 Mount Mortar 1F Inside, Gold Mt.Mortar landmark
    dw JohtoPilotMtMortarName
    db 60,  92 ; slot72 Mount Mortar 2F, Gold Mt.Mortar landmark
    dw JohtoPilotMtMortarName
    db 60,  92 ; slot73 Mount Mortar B1F, Gold Mt.Mortar landmark
    dw JohtoPilotMtMortarName
    db 108, 36 ; slot74 Whirl Islands
    dw JohtoPilotWhirlIslandsName
    db 108, 36 ; slot75 Whirl Islands NE
    dw JohtoPilotWhirlIslandsName
    db 108, 36 ; slot76 Whirl Islands SW
    dw JohtoPilotWhirlIslandsName
    db 108, 36 ; slot77 Whirl Islands SE
    dw JohtoPilotWhirlIslandsName
    db 108, 36 ; slot78 Whirl Islands CAVE
    dw JohtoPilotWhirlIslandsName
    db 108, 36 ; slot79 Whirl Islands B1F
    dw JohtoPilotWhirlIslandsName
    db 108, 36 ; slot80 Whirl Islands B2F
    dw JohtoPilotWhirlIslandsName
    db 108, 36 ; slot81 Whirl Islands Lugia chamber
    dw JohtoPilotWhirlIslandsName
    db 52, 140 ; slot82 Dragon Den, Gold browse landmark
    dw JohtoPilotDragonsDenName
    db 52, 140 ; slot83 Dragon Den, Gold browse landmark
    dw JohtoPilotDragonsDenName
    db 52, 140 ; slot84 Crystal Dragon Shrine
    dw JohtoPilotDragonShrineName
    db 116, 156 ; slot85 directly east of New Bark Town
    dw JohtoPilotRoute27Name
    db 116, 156 ; slot86 house inherits Route27
    dw JohtoPilotRoute27Name
    db 108, 152 ; slot87 above New Bark Town / Route27 midpoint
    dw JohtoPilotTohjoFallsName
    db 100, 156 ; slot88 Route26 east-edge proxy
    dw JohtoPilotRoute26Name
    db 100, 156 ; slot89 Route26 east-edge proxy
    dw JohtoPilotRoute26Name
    db 100, 156 ; slot90 Route26 east-edge proxy
    dw JohtoPilotRoute26Name
    db 100, 156 ; slot91 Route26 east-edge proxy
    dw JohtoPilotRoute26Name
    db 84, 156 ; slot92 Victory Road east-edge proxy
    dw JohtoPilotVictoryRoadName
    db 72, 156 ; slot93 Route23 east-edge proxy
    dw JohtoPilotRoute23Name
    db 60, 156 ; slot94 Indigo Plateau
    dw JohtoPilotIndigoPlateauName
    db 60, 156 ; slot95 WillsRoom
    dw JohtoPilotIndigoPlateauName
    db 60, 156 ; slot96 KogasRoom
    dw JohtoPilotIndigoPlateauName
    db 60, 156 ; slot97 BrunosRoom
    dw JohtoPilotIndigoPlateauName
    db 60, 156 ; slot98 KarensRoom
    dw JohtoPilotIndigoPlateauName
    db 60, 156 ; slot99 LancesRoom
    dw JohtoPilotIndigoPlateauName
    db 60, 156 ; slot100 HallOfFame
    dw JohtoPilotIndigoPlateauName
    db 36, 156 ; slot101 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 36, 156 ; slot102 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 36, 156 ; slot103 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 36, 156 ; slot104 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 36, 156 ; slot105 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 36, 156 ; slot106 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 36, 156 ; slot107 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 36, 156 ; slot108 Silver Cave proxy
    dw JohtoPilotSilverCave385BName
    db 74, 93 ; slot109 Sprout Tower
    dw JohtoPilotSproutTower387AName
    db 74, 93 ; slot110 Sprout Tower
    dw JohtoPilotSproutTower387AName
    db 74, 93 ; slot111 Sprout Tower
    dw JohtoPilotSproutTower387AName
    db 60, 76 ; slot112 ECRUTEAK_TIN_TOWER_ENTRANCE
    dw JohtoPilotEcruteakName
    db 60, 76 ; slot113 ECRUTEAK_TIN_TOWER_BACK_ENTRANCE
    dw JohtoPilotEcruteakName
    db 58, 78 ; slot114 TIN_TOWER_1F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot115 TIN_TOWER_2F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot116 TIN_TOWER_3F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot117 TIN_TOWER_4F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot118 TIN_TOWER_5F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot119 TIN_TOWER_6F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot120 TIN_TOWER_7F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot121 TIN_TOWER_8F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot122 TIN_TOWER_9F
    dw JohtoPilotTinTower388AName
    db 58, 78 ; slot123 TIN_TOWER_ROOF
    dw JohtoPilotTinTower388AName
    db 78, 46 ; slot124 Lighthouse
    dw JohtoPilotLighthouse389AName
    db 78, 46 ; slot125 Lighthouse
    dw JohtoPilotLighthouse389AName
    db 78, 46 ; slot126 Lighthouse
    dw JohtoPilotLighthouse389AName
    db 78, 46 ; slot127 Lighthouse
    dw JohtoPilotLighthouse389AName
    db 78, 46 ; slot128 Lighthouse
    dw JohtoPilotLighthouse389AName
    db 78, 46 ; slot129 Lighthouse
    dw JohtoPilotLighthouse389AName
    db 92, 84 ; slot130 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot131 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot132 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot133 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot134 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot135 Alph
    dw JohtoPilotRuinsOfAlphName
    db 60, 116 ; slot136 Mahogany
    dw JohtoPilotMahoganyName
    db 60, 116 ; slot137 Mahogany
    dw JohtoPilotMahoganyName
    db 60, 116 ; slot138 Mahogany
    dw JohtoPilotMahoganyName
    db 60, 116 ; slot139 Mahogany
    dw JohtoPilotMahoganyName
    db 108, 60 ; slot140 Radio Tower
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot141 Radio Tower
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot142 Radio Tower
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot143 Radio Tower
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot144 Radio Tower
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot145 GOLDENROD_UNDERGROUND
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot146 GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot147 GOLDENROD_DEPT_STORE_B1F
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot148 GOLDENROD_UNDERGROUND_WAREHOUSE
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot149 GOLDENROD_DEPT_STORE_1F
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot150 GOLDENROD_DEPT_STORE_2F
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot151 GOLDENROD_DEPT_STORE_3F
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot152 GOLDENROD_DEPT_STORE_4F
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot153 GOLDENROD_DEPT_STORE_5F
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot154 GOLDENROD_DEPT_STORE_6F
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot155 GOLDENROD_DEPT_STORE_ELEVATOR
    dw JohtoPilotSouthGoldenrodName
    db 76, 44 ; slot156 OLIVINE_PORT; Johto browse transit anchor
    dw JohtoPilotOlivineName
    db 76, 44 ; slot157 OLIVINE_PORT_PASSAGE; Johto browse transit anchor
    dw JohtoPilotOlivineName
    db 76, 44 ; slot158 VERMILION_PORT; Johto browse transit anchor
    dw JohtoPilotVermilionPort395AName
    db 76, 44 ; slot159 FAST_SHIP_1F; Johto browse transit anchor
    dw JohtoPilotAqua395AName
    db 76, 44 ; slot160 FAST_SHIP_CABINS_NNW_NNE_NE; Johto browse transit anchor
    dw JohtoPilotAqua395AName
    db 76, 44 ; slot161 FAST_SHIP_CABINS_SW_SSW_NW; Johto browse transit anchor
    dw JohtoPilotAqua395AName
    db 76, 44 ; slot162 FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN; Johto browse transit anchor
    dw JohtoPilotAqua395AName
    db 76, 44 ; slot163 FAST_SHIP_B1F; Johto browse transit anchor
    dw JohtoPilotAqua395AName
    db 76, 44 ; slot164 VERMILION_PORT_PASSAGE; Johto browse transit anchor
    dw JohtoPilotVermilionPort395AName
    db 76, 92 ; slot165 VIOLET_GYM
    dw JohtoPilotVioletName
    db 140, 76 ; slot166 AZALEA_GYM
    dw JohtoPilotSouthAzaleaName
    db 108, 60 ; slot167 GOLDENROD_GYM
    dw JohtoPilotSouthGoldenrodName
    db 60, 76 ; slot168 ECRUTEAK_GYM
    dw JohtoPilotEcruteakName
    db 116, 28 ; slot169 CIANWOOD_GYM
    dw JohtoPilotCianwoodName
    db 76, 44 ; slot170 OLIVINE_GYM
    dw JohtoPilotOlivineName
    db 60, 116 ; slot171 MAHOGANY_GYM
    dw JohtoPilotMahoganyName
    db 60, 140 ; slot172 BLACKTHORN_GYM_1F
    dw JohtoPilotBlackthornName
    db 60, 140 ; slot173 BLACKTHORN_GYM_2F
    dw JohtoPilotBlackthornName
    db 116, 148 ; slot174 ELMS_LAB
    dw JohtoPilotNewBarkTownName
    db 116, 148 ; slot175 PLAYERS_HOUSE_1F
    dw JohtoPilotNewBarkTownName
    db 116, 148 ; slot176 PLAYERS_HOUSE_2F
    dw JohtoPilotNewBarkTownName
    db 116, 148 ; slot177 PLAYERS_NEIGHBORS_HOUSE
    dw JohtoPilotNewBarkTownName
    db 116, 148 ; slot178 ELMS_HOUSE
    dw JohtoPilotNewBarkTownName
    db 116, 108 ; slot179 CHERRYGROVE_MART
    dw JohtoPilotCherrygroveName
    db 116, 108 ; slot180 CHERRYGROVE_GYM_SPEECH_HOUSE
    dw JohtoPilotCherrygroveName
    db 116, 108 ; slot181 CHERRYGROVE_EVOLUTION_SPEECH_HOUSE
    dw JohtoPilotCherrygroveName
    db 96, 108 ; slot182 ROUTE_30_BERRY_HOUSE
    dw JohtoPilotRoute30Name
    db 96, 108 ; slot183 MR_POKEMONS_HOUSE
    dw JohtoPilotRoute30Name
    db 76, 92 ; slot184 VIOLET_MART
    dw JohtoPilotVioletName
    db 76, 92 ; slot185 EARLS_POKEMON_ACADEMY
    dw JohtoPilotVioletName
    db 76, 92 ; slot186 VIOLET_NICKNAME_SPEECH_HOUSE
    dw JohtoPilotVioletName
    db 76, 92 ; slot187 VIOLET_KYLES_HOUSE
    dw JohtoPilotVioletName
    db 140, 76 ; slot188 CHARCOAL_KILN
    dw JohtoPilotSouthAzaleaName
    db 140, 76 ; slot189 AZALEA_MART
    dw JohtoPilotSouthAzaleaName
    db 140, 76 ; slot190 KURTS_HOUSE
    dw JohtoPilotSouthAzaleaName
    db 108, 60 ; slot191 GOLDENROD_BIKE_SHOP
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot192 GOLDENROD_HAPPINESS_RATER
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot193 BILLS_FAMILYS_HOUSE
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot194 GOLDENROD_MAGNET_TRAIN_STATION
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot195 GOLDENROD_FLOWER_SHOP
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot196 GOLDENROD_PP_SPEECH_HOUSE
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot197 GOLDENROD_NAME_RATER
    dw JohtoPilotSouthGoldenrodName
    db 108, 60 ; slot198 GOLDENROD_GAME_CORNER
    dw JohtoPilotSouthGoldenrodName
    db 128, 60 ; slot199 DAY_CARE
    dw JohtoPilotSouthRoute34Name
    db 60, 76 ; slot200 ECRUTEAK_LUGIA_SPEECH_HOUSE
    dw JohtoPilotEcruteakName
    db 60, 76 ; slot201 DANCE_THEATER
    dw JohtoPilotEcruteakName
    db 60, 76 ; slot202 ECRUTEAK_MART
    dw JohtoPilotEcruteakName
    db 60, 76 ; slot203 ECRUTEAK_ITEMFINDER_HOUSE
    dw JohtoPilotEcruteakName
    db 76, 44 ; slot204 OLIVINE_TIMS_HOUSE
    dw JohtoPilotOlivineName
    db 76, 44 ; slot205 OLIVINE_HOUSE_BETA
    dw JohtoPilotOlivineName
    db 76, 44 ; slot206 OLIVINE_PUNISHMENT_SPEECH_HOUSE
    dw JohtoPilotOlivineName
    db 76, 44 ; slot207 OLIVINE_GOOD_ROD_HOUSE
    dw JohtoPilotOlivineName
    db 76, 44 ; slot208 OLIVINE_CAFE
    dw JohtoPilotOlivineName
    db 76, 44 ; slot209 OLIVINE_MART
    dw JohtoPilotOlivineName
    db 64, 44 ; slot210 ROUTE_39_BARN
    dw JohtoPilotRoute39Name
    db 64, 44 ; slot211 ROUTE_39_FARMHOUSE
    dw JohtoPilotRoute39Name
    db 116, 28 ; slot212 MANIAS_HOUSE
    dw JohtoPilotCianwoodName
    db 116, 28 ; slot213 CIANWOOD_PHARMACY
    dw JohtoPilotCianwoodName
    db 116, 28 ; slot214 CIANWOOD_PHOTO_STUDIO
    dw JohtoPilotCianwoodName
    db 116, 28 ; slot215 CIANWOOD_LUGIA_SPEECH_HOUSE
    dw JohtoPilotCianwoodName
    db 60, 116 ; slot216 MAHOGANY_RED_GYARADOS_SPEECH_HOUSE
    dw JohtoPilotMahoganyName
    db 44, 116 ; slot217 LAKE_OF_RAGE_HIDDEN_POWER_HOUSE
    dw JohtoPilotLakeOfRageName
    db 44, 116 ; slot218 LAKE_OF_RAGE_MAGIKARP_HOUSE
    dw JohtoPilotLakeOfRageName
    db 60, 140 ; slot219 BLACKTHORN_DRAGON_SPEECH_HOUSE
    dw JohtoPilotBlackthornName
    db 60, 140 ; slot220 BLACKTHORN_EMYS_HOUSE
    dw JohtoPilotBlackthornName
    db 60, 140 ; slot221 BLACKTHORN_MART
    dw JohtoPilotBlackthornName
    db 60, 140 ; slot222 MOVE_DELETERS_HOUSE
    dw JohtoPilotBlackthornName
    db 76, 60 ; slot223 contest park
    dw JohtoPilotNationalParkName
    db 108, 60 ; slot224 GOLDENROD_DEPT_STORE_ROOF
    dw JohtoPilotSouthGoldenrodName
    db 116, 28 ; slot225 POKE_SEERS_HOUSE
    dw JohtoPilotCianwoodName
    db 80, 36
    dw JohtoPilotRoute40Name
    db 80, 36
    dw JohtoPilotRoute40Name
    db 80, 36
    dw JohtoPilotRoute40Name
    db 80, 36
    dw JohtoPilotRoute40Name
    db 80, 36
    dw JohtoPilotRoute40Name
    db 80, 36
    dw JohtoPilotRoute40Name
    db 92, 84 ; slot232 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot233 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot234 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot235 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot236 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot237 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot238 Alph
    dw JohtoPilotRuinsOfAlphName
    db 92, 84 ; slot239 Alph
    dw JohtoPilotRuinsOfAlphName
    db 116, 108 ; shared 2F fallback, actual source resolved at runtime
    dw JohtoPilotCherrygroveName
    db 116, 108 ; shared 2F fallback, actual source resolved at runtime
    dw JohtoPilotCherrygroveName
    db 116, 108 ; shared 2F fallback, actual source resolved at runtime
    dw JohtoPilotCherrygroveName
    db 116, 108 ; shared 2F fallback, actual source resolved at runtime
    dw JohtoPilotCherrygroveName
JohtoPilotTownMapEntriesEnd::
ASSERT JohtoPilotTownMapEntriesEnd - JohtoPilotTownMapEntries == NUM_JOHTO_ACTIVE_MAPS * 4

; Slot -> geographic Town Map browse index; do not assume a sparse indoor map
; uses its active slot as the browse index. Keep this in sync with the slot table.
JohtoPilotTownMapBrowseIndexBySlot:
    db 0, 1, 2, 3, 4, 2, 5, 4, 7, 7, 8, 19, 19, 9, 10, 11, 11, 13, 14, 14, 15, 17, 17, 18, 17, 19, 20, 21, 24, 24, 25, 26, 28, 30, 31, 32, 32, 34, 34, 35, 35, 36, 37, 39, 41, 43, 1, 2
    db 7 ; slot48 Route32 Center
    db 11 ; slot49 Azalea Center inherits city browse index
    db 5 ; slot50 Violet Center inherits city browse index
    db 15 ; slot51 Goldenrod Center inherits city browse index
    db 21 ; slot52 Ecruteak Center
    db 26 ; slot53 Olivine Center
    db 31 ; slot54 Cianwood Center
    db 34 ; slot55 Mahogany Center
    db 39 ; slot56 Blackthorn Center
    db 9 ; slot57 Union Cave B1F -> Union Cave
    db 9 ; slot58 Union Cave B2F -> Union Cave
    db 12 ; slot59 Slowpoke Well B1F -> Slowpoke Well
    db 12 ; slot60 Slowpoke Well B2F -> Slowpoke Well
    db 21 ; slot61 Burned Tower 1F -> Ecruteak City
    db 21 ; slot62 Burned Tower B1F -> Ecruteak City
    db 4  ; slot63 Dark Cave Violet side -> Route31
    db 41 ; slot64 Dark Cave Blackthorn side -> Route45
    db 38 ; slot65 Ice Path 1F -> Gold IcePath browse index
    db 38 ; slot66 Ice Path B1F Gold landmark
    db 38 ; slot67 Ice Path B2F Mahogany Side Gold landmark
    db 38 ; slot68 Ice Path B3F Gold landmark
    db 38 ; slot69 Ice Path B2F Blackthorn Side Gold landmark
    db 33 ; slot70 Mount Mortar 1F Outside, Gold Mt.Mortar
    db 33 ; slot71 Mount Mortar 1F Inside
    db 33 ; slot72 Mount Mortar 2F
    db 33 ; slot73 Mount Mortar B1F
    db 29 ; slot74 Whirl Islands
    db 29 ; slot75 Whirl Islands NE
    db 29 ; slot76 Whirl Islands SW
    db 29 ; slot77 Whirl Islands SE
    db 29 ; slot78 Whirl Islands CAVE
    db 29 ; slot79 Whirl Islands B1F
    db 29 ; slot80 Whirl Islands B2F
    db 29 ; slot81 Whirl Islands Lugia chamber
    db 40 ; slot82 Dragon Den
    db 40 ; slot83 Dragon Den
    db 40 ; slot84 Crystal Dragon Shrine
    db 50 ; slot85 Route27
    db 50 ; slot86 Route27 house
    db 49 ; slot87 Tohjo Falls
    db 48, 48, 48, 48 ; slots88..91 Route26 landmark
    db 47 ; slot92 Victory Road
    db 46 ; slot93 Route23
    db 45 ; slot94 Indigo Plateau
    db 45 ; slot95 WillsRoom
    db 45 ; slot96 KogasRoom
    db 45 ; slot97 BrunosRoom
    db 45 ; slot98 KarensRoom
    db 45 ; slot99 LancesRoom
    db 45 ; slot100 HallOfFame
    db 44 ; slot101
    db 44 ; slot102
    db 44 ; slot103
    db 44 ; slot104
    db 44 ; slot105
    db 44 ; slot106
    db 44 ; slot107
    db 44 ; slot108
    db 6 ; slot109
    db 6 ; slot110
    db 6 ; slot111
    db 21 ; slot112
    db 21 ; slot113
    db 22 ; slot114
    db 22 ; slot115
    db 22 ; slot116
    db 22 ; slot117
    db 22 ; slot118
    db 22 ; slot119
    db 22 ; slot120
    db 22 ; slot121
    db 22 ; slot122
    db 22 ; slot123
    db 27 ; slot124
    db 27 ; slot125
    db 27 ; slot126
    db 27 ; slot127
    db 27 ; slot128
    db 27 ; slot129
    db 8 ; slot130
    db 8 ; slot131
    db 8 ; slot132
    db 8 ; slot133
    db 8 ; slot134
    db 8 ; slot135
    db 34 ; slot136
    db 34 ; slot137
    db 34 ; slot138
    db 34 ; slot139
    db 15 ; slot140
    db 15 ; slot141
    db 15 ; slot142
    db 15 ; slot143
    db 15 ; slot144
    db 15 ; slot145
    db 15 ; slot146
    db 15 ; slot147
    db 15 ; slot148
    db 15 ; slot149
    db 15 ; slot150
    db 15 ; slot151
    db 15 ; slot152
    db 15 ; slot153
    db 15 ; slot154
    db 15 ; slot155
    db 26 ; slot156
    db 26 ; slot157
    db 26 ; slot158
    db 26 ; slot159
    db 26 ; slot160
    db 26 ; slot161
    db 26 ; slot162
    db 26 ; slot163
    db 26 ; slot164
    db 5 ; slot165
    db 11 ; slot166
    db 15 ; slot167
    db 21 ; slot168
    db 31 ; slot169
    db 26 ; slot170
    db 34 ; slot171
    db 39 ; slot172
    db 39 ; slot173
    db 0 ; slot174
    db 0 ; slot175
    db 0 ; slot176
    db 0 ; slot177
    db 0 ; slot178
    db 2 ; slot179
    db 2 ; slot180
    db 2 ; slot181
    db 3 ; slot182
    db 3 ; slot183
    db 5 ; slot184
    db 5 ; slot185
    db 5 ; slot186
    db 5 ; slot187
    db 11 ; slot188
    db 11 ; slot189
    db 11 ; slot190
    db 15 ; slot191
    db 15 ; slot192
    db 15 ; slot193
    db 15 ; slot194
    db 15 ; slot195
    db 15 ; slot196
    db 15 ; slot197
    db 15 ; slot198
    db 14 ; slot199
    db 21 ; slot200
    db 21 ; slot201
    db 21 ; slot202
    db 21 ; slot203
    db 26 ; slot204
    db 26 ; slot205
    db 26 ; slot206
    db 26 ; slot207
    db 26 ; slot208
    db 26 ; slot209
    db 25 ; slot210
    db 25 ; slot211
    db 31 ; slot212
    db 31 ; slot213
    db 31 ; slot214
    db 31 ; slot215
    db 34 ; slot216
    db 36 ; slot217
    db 36 ; slot218
    db 39 ; slot219
    db 39 ; slot220
    db 39 ; slot221
    db 39 ; slot222
    db 18 ; slot223 contest park shares landmark
    db 15 ; slot224 GOLDENROD_DEPT_STORE_ROOF
    db 31 ; slot225 POKE_SEERS_HOUSE
    db 28 ; Tower Gate
    db 28 ; Tower Outside
    db 28 ; Tower Lobby
    db 28 ; BattleTowerElevator
    db 28 ; BattleTowerHallway
    db 28 ; BattleTowerBattleRoom
    db 8 ; slot232 Alph
    db 8 ; slot233 Alph
    db 8 ; slot234 Alph
    db 8 ; slot235 Alph
    db 8 ; slot236 Alph
    db 8 ; slot237 Alph
    db 8 ; slot238 Alph
    db 8 ; slot239 Alph
    db 2, 2, 2, 2 ; shared 2F fallback only
JohtoPilotTownMapBrowseIndexBySlotEnd:
ASSERT JohtoPilotTownMapBrowseIndexBySlotEnd - JohtoPilotTownMapBrowseIndexBySlot == NUM_JOHTO_ACTIVE_MAPS

LoadJohtoPilotTownMapEntryFromSlot::
; in: E = dense active slot; out: D = Y, E = X, HL = map name pointer.
    ld a, e
    cp NUM_JOHTO_ACTIVE_MAPS
    jr c, .validSlot
    xor a
.validSlot
    ld l, a
    ld h, 0
    add hl, hl
    add hl, hl
    ld bc, JohtoPilotTownMapEntries
    add hl, bc
    ld a, [hli]
    ld d, a
    ld a, [hli]
    ld e, a
    ld a, [hli]
    ld h, [hl]
    ld l, a
    ret

TryLoadSpecialFlyWarpData::
; in: D = Fly selector (never a physical Johto ID).
; out: carry set when fully resolved; no Kanto table lookups for Johto.
    ; REF-365: the legacy rope destination is last heal center. Reroute only
    ; a verified Johto Dark Cave rope/Dig special warp to its saved road mouth.
    ; wd732 bit6 was consumed/cleared by LoadSpecialWarpData before this call.
    ld a, [wd732]
    bit 3, a
    jr z, .ordinaryFly365
    ; REF-374G: reject an invalid saved mouth here as well as at item/menu
    ; eligibility: never fall back to the last healing center mid-transition.
    callab JohtoEscapeIsTarget374G
    jr nc, .otherSpecialRope374G
    callab JohtoEscapeAllowed374G
    jp nc, SoftReset
    callab JohtoEscapeApply374G
    scf
    ret
.otherSpecialRope374G
    ld a, [wCurMapTileset]
    cp JOHTO_ICE_PATH
    jr nz, .darkCaveEscape365
    callab JohtoIcePathEscapeAllowed368D
    jr nc, .ordinaryFly365
    callab JohtoIcePathApplyEscape368D
    scf
    ret
.darkCaveEscape365
    callab JohtoDarkCaveEscapeAllowed365
    jr nc, .ordinaryFly365
    callab JohtoDarkCaveApplyEscape365
    scf
    ret
.ordinaryFly365
	ld a, d
	cp JOHTO_PILOT_FLY_SELECTOR
	jr nz, .otherFly
	; Keep the $35 bank small. The native region/warp payload lives in
	; floating ROMX and never feeds $FD to the legacy Kanto Fly table.
	callab JohtoPilotApplyNewBarkFlyWarp
	scf
	ret
.otherFly
	ld hl, SpecialFlyWarpData
.loop
	ld a, [hli]
	cp $ff
	ret z ; CP equality clears carry
	cp d
	jr z, .found
	ld bc, 7 ; actual map + six FLYWARP_DATA bytes
	add hl, bc
	jr .loop
.found
	ld a, [hli]
	ld [wDestinationMap], a
	ld [wCurMap], a
	ld de, wCurrentTileBlockMapViewPointer
	ld c, 6
.copyWarpData
	ld a, [hli]
	ld [de], a
	inc de
	dec c
	jr nz, .copyWarpData
	scf
	ret

SpecialFlyWarpData:
	; selector map, actual destination map, six-byte FLYWARP_DATA record
	db MT_MOON_3, ROUTE_4
	FLYWARP_DATA ROUTE_4_WIDTH, 6, 11
	db MT_MOON_SQUARE, MT_MOON_SQUARE
	FLYWARP_DATA MT_MOON_SQUARE_WIDTH, 10, 19
	db ROCK_TUNNEL_1, ROUTE_10
	FLYWARP_DATA ROUTE_10_WIDTH, 20, 11
	db POWER_PLANT, ROUTE_10
	FLYWARP_DATA ROUTE_10_WIDTH, 40, 6
	db CELADON_MART_ROOF, CELADON_MART_ROOF
	; Land two steps below the vending machine and two steps right of the nearby man.
	FLYWARP_DATA CELADON_MART_ROOF_WIDTH, 4, 12
	db SEAFOAM_ISLANDS_1, ROUTE_20
	FLYWARP_DATA ROUTE_20_WIDTH, 10, 58
	db UNUSED_MAP_F1, ROUTE_20 ; Seafoam west/red-side pseudo selector
	FLYWARP_DATA ROUTE_20_WIDTH, 6, 48
	db UNKNOWN_DUNGEON_1, CERULEAN_CITY
	FLYWARP_DATA CERULEAN_CITY_WIDTH, 12, 4
	db BILLS_HOUSE, ROUTE_25
	FLYWARP_DATA ROUTE_25_WIDTH, 4, 45
	db SAFARI_ZONE_ENTRANCE, FUCHSIA_CITY
	FLYWARP_DATA FUCHSIA_CITY_WIDTH, 4, 18
	db VIRIDIAN_FOREST, VIRIDIAN_FOREST
	; Match the normal south-gate entry after its automatic step into the forest.
	FLYWARP_DATA VIRIDIAN_FOREST_WIDTH, 46, 16
	db DIGLETTS_CAVE_EXIT, ROUTE_2
	FLYWARP_DATA ROUTE_2_WIDTH, 10, 12
	db DIGLETTS_CAVE_ENTRANCE, ROUTE_11
	FLYWARP_DATA ROUTE_11_WIDTH, 6, 4
	db VICTORY_ROAD_1, ROUTE_23
	FLYWARP_DATA ROUTE_23_WIDTH, 32, 4
	db $ff

; Keep Town Map UI graphics out of the nearly-full bank $1C. Both callers use
; BANK(label), so these assets are safe to keep with the expansion-bank helpers.
TownMapCursor:
	INCBIN "gfx/town_map_cursor.1bpp"
TownMapCursorEnd:

MonNestIcon:
	INCBIN "gfx/mon_nest_icon.2bpp"
MonNestIconEnd:

JohtoPilotVioletName:: db "Violet City@"
; Route32 uses this helper's Bank $35, not a cross-bank pointer into the
; floating Gold landmark table used by Continue/Save.
JohtoPilotRuinsOfAlphName: db "Ruins_Of Alph@"
JohtoPilotRoute32Name:: db "Route 32@"
JohtoPilotRoute33Name:: db "Route 33@"
JohtoPilotRoute36Name:: db "Route 36@"

JohtoPilotUnionCaveName:: db "Union Cave@"
JohtoPilotDarkCaveName:: db "Dark Cave@"
JohtoPilotSlowpokeWellName:: db "Slowpoke Well@"

JohtoPilotSouthAzaleaName:: db "Azalea Town@"
JohtoPilotSouthIlexName:: db "Ilex Forest@"
JohtoPilotSouthRoute34Name:: db "Route 34@"
JohtoPilotSouthGoldenrodName:: db "Goldenrod City@"

JohtoPilotNorthRoute35Name:: db "Route 35@"
JohtoPilotNationalParkName:: db "National Park@"
JohtoPilotRoute37Name:: db "Route 37@"
JohtoPilotEcruteakName:: db "Ecruteak City@"
JohtoPilotRoute38Name:: db "Route 38@"
JohtoPilotRoute39Name:: db "Route 39@"
JohtoPilotOlivineName:: db "Olivine City@"
JohtoPilotRoute40Name:: db "Route 40@"
JohtoPilotRoute41Name:: db "Route 41@"
JohtoPilotCianwoodName:: db "Cianwood City@"
JohtoPilotRoute42Name:: db "Route 42@"
JohtoPilotWhirlIslandsName:: db "Whirl Islands@"
JohtoPilotRoute26Name:: db "Route 26@"
JohtoPilotVictoryRoadName:: db "Victory_Road@"
JohtoPilotRoute23Name:: db "Route 23@"
JohtoPilotIndigoPlateauName:: db "Indigo_Plateau@"
JohtoPilotRoute27Name:: db "Route 27@"
JohtoPilotTohjoFallsName:: db "Tohjo Falls@"
JohtoPilotDragonsDenName:: db "Dragon's Den@"
JohtoPilotDragonShrineName:: db "Dragon Shrine@"
JohtoPilotMtMortarName:: db "Mt.Mortar@"
JohtoPilotMahoganyName:: db "Mahogany Town@"
JohtoPilotRoute43Name:: db "Route 43@"
JohtoPilotLakeOfRageName:: db "Lake of Rage@"
JohtoPilotRoute44Name:: db "Route 44@"
JohtoPilotIcePathName:: db "Ice Path@"
JohtoPilotBlackthornName:: db "Blackthorn City@"
JohtoPilotRoute45Name:: db "Route 45@"
JohtoPilotRoute46Name:: db "Route 46@"

JohtoPilotSilverCave385BName:: db "Silver Cave@"
JohtoPilotSproutTower387AName:: db "Sprout Tower@"
JohtoPilotTinTower388AName:: db "Tin Tower@"
JohtoPilotLighthouse389AName:: db "Lighthouse@"

JohtoPilotAqua395AName:: db "S.S. Aqua@"
JohtoPilotVermilionPort395AName:: db "Vermilion Port@"
