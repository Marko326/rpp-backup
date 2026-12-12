ClearVariablesOnEnterMap:
	ld a, SCREEN_HEIGHT_PIXELS
	ld [hWY], a
	ld [rWY], a
	xor a
	ld [H_AUTOBGTRANSFERENABLED], a
	ld [wStepCounter], a
	ld [wLoneAttackNo], a
	ld [hJoyPressed], a
	ld [hJoyReleased], a
	ld [hJoyHeld], a
	ld [wActionResultOrTookBattleTurn], a
	ld [wIcePathSlideHeading], a ; REF-368F: never auto-slide on map/warp/Continue arrival
	ld hl, wCardKeyDoorY
	ld [hli], a
	ld [hl], a
	ld hl, wWhichTrade
	ld bc, wStandingOnWarpPadOrHole - wWhichTrade
	call FillMemory
    callab JohtoTowerGuideEntry
    ; Moved from near-full Bank $03 to $54; existing far-call callers unchanged.
    ; Arm exact DOWN carpets on entry without adding bytes to ROM0.
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_ELMS_LAB_LOCAL_ID
    jr c, .notNewBarkArm397A
    cp JOHTO_ELMS_HOUSE_LOCAL_ID + 1
    jp c, .arm380D
.notNewBarkArm397A
    cp JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_DAY_CARE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_BLACKTHORN_MART_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_MANIAS_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CIANWOOD_PHARMACY_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_POKE_SEERS_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID
    jr c, .notOlivineRange1403A
    cp JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID + 1
    jp c, .arm380D
.notOlivineRange1403A
    cp JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_DANCE_THEATER_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_ECRUTEAK_MART_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CHARCOAL_KILN_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_AZALEA_MART_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_KURTS_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_VIOLET_MART_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CHERRYGROVE_MART_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_VIOLET_GYM_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_AZALEA_GYM_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_GOLDENROD_GYM_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_ECRUTEAK_GYM_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_CIANWOOD_GYM_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_OLIVINE_GYM_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_MAHOGANY_GYM_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
    jp z, .arm380D
    ; Shared Elite Four graphics are not a League map: bypass scene arming.
    cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_OLIVINE_CITY_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_POKECENTER_2F_LOCAL_ID
    jp z, .arm380D
    cp JOHTO_ROUTE_28_LOCAL_ID
    jr c, .ordinary385C
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1
    jr c, .arm380D
.ordinary385C
    ld a, [wCurMapTileset]
    cp JOHTO_ELITE_FOUR_ROOM
    jr z, .armLeague384G
    cp JOHTO_CHAMPIONS_ROOM
    jr z, .armLeague384G
    cp JOHTO_HALL_OF_FAME
    jr z, .armLeague384G
    cp JOHTO_INDIGO_PLATEAU
    jr z, .resetLeague384H
    cp JOHTO_SILVER_HOUSE
    jr z, .arm380D
    cp JOHTO_TOWER
    jr z, .arm380D
    cp JOHTO_PORT
    jp z, .arm380D
    cp JOHTO_DEPT_6F_409A
    jp z, .arm380D
    cp JOHTO_DEPT_ROOF_409A
    jp z, .arm380D
    cp JOHTO_BATTLE_TOWER_OUTSIDE
    jp z, .arm380D
    cp JOHTO_BATTLE_TOWER_LOBBY
    jp nc, .arm380D ; REF-412B appended static hidden-room tilesets
    cp JOHTO_DEPT_STORE
    jr z, .arm380D
    cp JOHTO_GOLDENROD_UNDERGROUND_GATE
    jr z, .arm380D
    cp JOHTO_RADIO_TOWER
    jr z, .arm380D
    cp JOHTO_ROCKET_UNDERGROUND
    jr z, .arm380D
    cp JOHTO_ALPH_FACILITY
    jr z, .arm380D
    cp JOHTO_ALPH_RUINS
    jr z, .arm380D
    cp JOHTO_LIGHTHOUSE
    jr z, .arm380D
    cp JOHTO_TRADITIONAL_HOUSE
    jr z, .arm380D
    cp JOHTO_ROUTE23
    jr z, .arm380D
    cp JOHTO_DARK_CAVE
    jr nz, .other380D
    ld a, [wCurLocalMapID]
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    ret nz
    jr .arm380D
.other380D
    cp JOHTO_TOHJO_FALLS
    jr z, .arm380D
    cp JOHTO_ROUTE27_HOUSE
    ret nz
.arm380D
    ld hl, wd736
    res 2, [hl]
    callba IsPlayerStandingOnWarp
	ret

.armLeague384G
    callab JohtoLeagueArmEntry384G
    jr .arm380D

.resetLeague384H
    callab JohtoLeagueReset384H
    jr .arm380D
