; FIX-272: ROM0 land-collision gateway for Gold-only maps.
; Enter only after sprite collision, outdoor seam, and exterior gate guards.
; Caller is in ROM0 and has checked wCurMap = JOHTO_RUNTIME_MAP_HANDLE.
; E=0: pass; E=1: wall; E=2: defer to legacy tile-pair/passability.
; Never mutate Kanto collision or the user's JP jump distances.
JohtoOverworldSouthLandDecision::
    ld e, 2
    ; DEV-337: Gold Center is an indoor Kanto-style collision tileset.
    ; Skip the long outdoor Gold-role dispatch on every interior step.
    ld a, [wCurLocalMapID]
    cp JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    jr c, .old412B
    cp JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID + 1
    jp c, .alph412B
.old412B
    cp JOHTO_ELMS_LAB_LOCAL_ID
    jr c, .notNewBarkLand397A
    cp JOHTO_ELMS_HOUSE_LOCAL_ID + 1
    jp c, .newBark397A
.notNewBarkLand397A
    cp JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_DAY_CARE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_BLACKTHORN_MART_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_MANIAS_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_CIANWOOD_PHARMACY_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID
    jp z, .tower411A
    cp JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID
    jp z, .tower411A
    cp JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID
    jp z, .tower411A
    cp JOHTO_POKE_SEERS_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID
    jr c, .notOlivineRange1403A
    cp JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID + 1
    jp c, .newBark397A
.notOlivineRange1403A
    cp JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_DANCE_THEATER_LOCAL_ID
    jp z, .dance402A
    cp JOHTO_ECRUTEAK_MART_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_CHARCOAL_KILN_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_AZALEA_MART_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_KURTS_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_VIOLET_MART_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_CHERRYGROVE_MART_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID
    jp z, .newBark397A
    cp JOHTO_VIOLET_GYM_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_AZALEA_GYM_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_GOLDENROD_GYM_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_ECRUTEAK_GYM_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_CIANWOOD_GYM_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_OLIVINE_GYM_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_MAHOGANY_GYM_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
    jp z, .gym396A
    cp JOHTO_OLIVINE_PORT_LOCAL_ID
    jp z, .ship395A
    cp JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID
    jp z, .ship395A
    cp JOHTO_VERMILION_PORT_LOCAL_ID
    jr c, .notShip395A
    cp JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID + 1
    jp c, .ship395A
.notShip395A
    cp JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID
    jp z, .dept394A
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jr c, .notDept394A
    cp JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID + 1
    jp c, .dept394A
.notDept394A
    cp JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID
    jr c, .notUnderground393A
    cp JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID + 1
    jp c, .underground393A
.notUnderground393A
    cp JOHTO_RADIO_TOWER_1F_LOCAL_ID
    jr c, .notRadio392A
    cp JOHTO_RADIO_TOWER_5F_LOCAL_ID + 1
    jp c, .radio392A
.notRadio392A
    cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID
    jr c, .notRocket391A
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID + 1
    jp c, .rocket391A
.notRocket391A
    cp JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID
    jr c, .notAlph390A
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID + 1
    jp c, .alph390A
.notAlph390A
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    jr c, .notLighthouse389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID + 1
    jp c, .lighthouse389A
.notLighthouse389A
    cp JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID
    jp z, .tin388A
    cp JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID
    jp z, .tin388A
    cp JOHTO_TIN_TOWER_ROOF_LOCAL_ID
    jp z, .tin388A
    cp JOHTO_TIN_TOWER_1F_LOCAL_ID
    jr c, .notTin388A
    cp JOHTO_TIN_TOWER_9F_LOCAL_ID + 1
    jp c, .tin388A
.notTin388A
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    jp z, .sprout387A
    cp JOHTO_SPROUT_TOWER_2F_LOCAL_ID
    jp z, .sprout387A
    cp JOHTO_SPROUT_TOWER_3F_LOCAL_ID
    jp z, .sprout387A
    cp JOHTO_ROUTE_28_LOCAL_ID
    jr c, .notSilver385B
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1
    jp c, .silver385B
.notSilver385B
    cp JOHTO_WILLS_ROOM_LOCAL_ID
    jr c, .notLeague384E
    cp JOHTO_HALL_OF_FAME_LOCAL_ID + 1
    jp c, .league384E
.notLeague384E
    cp JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID
    jp z, .indigo384C
    cp JOHTO_ROUTE_23_LOCAL_ID
    jp z, .route23383E
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    jp z, .victoryRoad383C
    cp JOHTO_ROUTE_26_LOCAL_ID
    jp z, .route26Hops381E
    cp JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID
    jp z, .route26Family381E
    cp JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID
    jp z, .route26Family381E
    cp JOHTO_VICTORY_ROAD_GATE_LOCAL_ID
    jp z, .route26Family381E
    cp JOHTO_ROUTE_27_LOCAL_ID
    jp z, .route27Hops380C
    cp JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID
    jp z, .route27Family380C
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, .route27Family380C
    cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
    jp z, .dragonDen379B
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jp z, .dragonDen379B
    cp JOHTO_DRAGON_SHRINE_LOCAL_ID
    jp z, .dragonDen379B
    cp JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID
    ret z
    cp JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID
    ret z
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jp z, .mountMortarOutside374L
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jp z, .mountMortarInside374N
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jp z, .mountMortarDeep374O
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jp z, .mountMortarDeep374O
    cp JOHTO_UNION_CAVE_1F_LOCAL_ID
    jp z, .unionCave
    cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
    jp z, .unionCave
    cp JOHTO_UNION_CAVE_B2F_LOCAL_ID
    jp z, .unionCave
    cp JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID
    jp z, .unionCave
    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID
    jp z, .unionCave
    cp JOHTO_BURNED_TOWER_1F_LOCAL_ID
    jp z, .burnedTower1F
    cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID
    jp z, .burnedTowerB1F
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_ICE_PATH_1F_LOCAL_ID
    jp z, .icePath1F
    cp JOHTO_ICE_PATH_B1F_LOCAL_ID
    jp z, .icePathB1F
    cp JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID
    jp z, .icePathB2FMahogany
    cp JOHTO_ICE_PATH_B3F_LOCAL_ID
    jp z, .icePathB3F
    cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID
    jp z, .icePathB2FBlackthorn
    ; Gold Route32 Center DOOR (11,73), approached from (11,74) UP.
    ; The generic Gold role can otherwise treat the door as a solid wall.
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .cherryApproach
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_32_LOCAL_ID
    jr nz, .cherryApproach
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .cherryApproach
    ld a, [wXCoord]
    cp 11
    jr nz, .cherryApproach
    ld a, [wYCoord]
    cp 74
    jr nz, .cherryApproach
    ld e, 0
    ret
.cherryApproach
    ; Original Cherrygrove guide's-house approach exception.
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .southMaps
    ld a, [wCurLocalMapID]
    cp JOHTO_CHERRYGROVE_LOCAL_ID
    jr nz, .southMaps
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .southMaps
    ld a, [wXCoord]
    cp 25
    jr z, .cherryGuideApproach
    cp 29
    jr nz, .southMaps
    ld a, [wYCoord]
    cp 4 ; approach Gold Pokecenter door at (Y3,X29)
    jr nz, .southMaps
    ld e, 0
    ret
.cherryGuideApproach
    ld a, [wYCoord]
    cp 10 ; original Gold Guide Gent door at (Y9,X25)
    jr nz, .southMaps
    ld e, 0
    ret
.southMaps
    ; FIX-285: 17 Route35 / 18 Goldenrod north gate were registered after
    ; FIX-272's 10..15 interval. Route35 collision must enter the Gold role
    ; grid, not fall back to legacy 8x8 tile passability (fence can be crossed).
    ; Local ID 16 is Route36: preserve its existing independent movement.
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_37_LOCAL_ID
    jp z, .activeSouthMap
    cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
    jp z, .activeSouthMap
    cp JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID
    jp z, .activeSouthMap
    cp JOHTO_ROUTE_38_LOCAL_ID
    jp z, .activeSouthMap
    cp JOHTO_ROUTE_39_LOCAL_ID
    jp z, .activeSouthMap
    cp JOHTO_OLIVINE_CITY_LOCAL_ID
    jp z, .activeSouthMap
    cp JOHTO_ROUTE_40_LOCAL_ID
    jr z, .westSeaMap
    cp JOHTO_ROUTE_41_LOCAL_ID
    jr z, .westSeaMap
    cp JOHTO_CIANWOOD_CITY_LOCAL_ID
    jr z, .westSeaMap
    cp JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID
    jr z, .eastMap
    cp JOHTO_ROUTE_42_LOCAL_ID
    jr z, .eastMap
    cp JOHTO_MAHOGANY_TOWN_LOCAL_ID
    jr z, .eastMap
    cp JOHTO_ROUTE_43_LOCAL_ID
    jr z, .eastMap
    ; REF-319: Lake of Rage uses the same exact Gold quadrant role grid as
    ; Route42/43/Mahogany.  Do not fall back to the legacy JOHTO_PILOT tile
    ; whitelist: shared visual tile IDs are FLOOR at some coordinates and
    ; WALL/HOP barriers at others.
    cp JOHTO_LAKE_OF_RAGE_LOCAL_ID
    jr z, .eastMap
    ; DEV-328: ID69..73 share ROMX Gold roles; ID70 IcePath remains
    ; unregistered and fails closed in JohtoEastSpatialRoleAhead.
    cp JOHTO_ROUTE_44_LOCAL_ID
    jr c, .afterEastSouth
    cp JOHTO_ROUTE_46_LOCAL_ID + 1
    jr c, .eastMap
.afterEastSouth
    cp JOHTO_ROUTE_35_LOCAL_ID
    jr z, .activeSouthMap
    cp JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID
    jr z, .activeSouthMap
    cp JOHTO_NATIONAL_PARK_BUG_CONTEST_LOCAL_ID
    jr z, .activeSouthMap
    cp JOHTO_NATIONAL_PARK_LOCAL_ID
    jr z, .activeSouthMap
    cp JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID
    jr z, .activeSouthMap
    cp JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID
    jr z, .activeSouthMap
    cp JOHTO_AZALEA_TOWN_LOCAL_ID
    jr c, .route33
    cp JOHTO_GOLDENROD_CITY_LOCAL_ID + 1
    jr nc, .route33
.activeSouthMap
    ; The accepted ledge handler starts the simulated two-input jump.
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoSouthSpatialStep
    ret
.westSeaMap
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoWestSeaSpatialStep
    ret
.eastMap
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoEastSpatialStep
    ret
.route33
    cp JOHTO_ROUTE_33_LOCAL_ID
    ret nz ; E=2, non-south/legacy map
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoRoute33StepPolicy
    ret
.burnedTower1F
    callab JohtoBurnedTower1FLandDecision
    ret
.burnedTowerB1F
    ; Gold HOP cells are passable; HandleLedges owns the two-cell jump.
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoBurnedTowerB1FLandDecision
    ret
.icePath1F
    ; The Gold 1F ledges need HandleLedges before ordinary collision,
    ; just like Blackthorn B2F. The 2-cell landing guard prevents a third
    ; scripted walk; after landing, REF-374I hands off to ICE auto-slide.
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoIcePath1FLandDecision367F
    ret
.icePathB1F
    ; B2F PIT and lower stairs remain sealed; no Strength push yet.
    callab JohtoIcePathB1FLandDecision367K
    ret
.icePathB2FMahogany
    ; B2F Mahogany B1F/B3F ladders active; ICE PIT arrival slots sealed.
    callab JohtoIcePathB2FMahoganyLandDecision368A
    ret
.icePathB3F
    ; Gold B3F both ladders now connect to B2F Mahogany and Blackthorn.
    callab JohtoIcePathB3FLandDecision368B
    ret
.icePathB2FBlackthorn
    ; REF-368C: directed HOP ledges (including DOWN_LEFT) and Gold role policy.
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoIcePathB2FBlackthornLandDecision368C
    ret
.darkCave
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoDarkCaveLandDecision
    ret
.mountMortarDeep374O
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoMtMortarDeepLandDecision374O
    ret
.mountMortarInside374N
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoMtMortarInsideLandDecision374N
    ret
.tin388A
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoTinLand388A
    ret
.dance402A
    ; REF-407C: Gold TryStep precedes TryJump. Walk on both stage stairs.
    callab JohtoNewBarkLand397A
    ld a, e
    and a
    ret z
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    ld e, 1 ; HandleLedges may clobber E even when no hop starts.
    ret

.newBark397A
    callab JohtoNewBarkLand397A
    ret
.gym396A
    callab JohtoGymLand396A
    ret
.ship395A
    callab JohtoShipLand395A
    ret
.dept394A
    callab JohtoDeptLand394A
    ret
.underground393A
    callab JohtoUndergroundLand393A
    ret
.radio392A
    callab JohtoRadioLand392A
    ret
.rocket391A
    callab JohtoRocketLand391A
    ret
.alph390A
    ld a, [wCurLocalMapID]
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jr c, .goldAlph412C
    cp JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID + 1
    jr nc, .goldAlph412C
    callab JohtoAlphPuzzleLand412C
    ret
.goldAlph412C
    callab JohtoAlphLand390A
    ret
.lighthouse389A
    callab JohtoLighthouseLand389A
    ret
.sprout387A
    callab JohtoSproutLand387A
    ret
.silver385B
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoSilver385BLand
    ret
.league384E
    callab JohtoLeagueLand384E
    ret

.indigo384C
    callab JohtoIndigoPlateauLandState384C
    ret

.route23383E
    callab JohtoRoute23Land383E
    ret
.victoryRoad383C
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoVictoryRoadLand383C
    ret
.route26Hops381E
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
.route26Family381E
    callab JohtoRoute26Land381E
    ret
.route27Hops380C
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
.route27Family380C
    callab JohtoRoute27FamilyLandDecision380B
    ret
.dragonDen379B
    callab JohtoDragonsDenLandDecision379B
    ret
.mountMortarOutside374L
    callab JohtoMtMortarOutsideLandDecision374L
    ret

.unionCave
    ; Gold Cave UP_WALL is directional LAND, not a solid 16x16 cell.
    ; Handle the B1F HOP_RIGHT first, then make an exact coordinate decision.
    callab HandleLedges
    ld a, [wd736]
    bit 6, a
    jp nz, .allowJump
    callab JohtoUnionCaveGoldLandDecision
    ret
.allowJump
    ld e, 0
    ret

.tower411A
    callab JohtoTowerLand411A
    ret

.alph412B
    callab JohtoAlphHiddenLand412B
    ret
