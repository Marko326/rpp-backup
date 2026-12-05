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
