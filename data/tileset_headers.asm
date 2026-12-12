Tilesets:
	tileset Overworld_Block,   Overworld_GFX,   Overworld_Coll,   $FF,$FF,$FF, $52, OUTDOOR
	tileset RedsHouse1_Block,  RedsHouse1_GFX,  RedsHouse1_Coll,  $FF,$FF,$FF, $FF, INDOOR
	tileset Mart_Block,        Mart_GFX,        Mart_Coll,        32,49,255, 255, 0
	tileset Forest_Block,      Forest_GFX,      Forest_Coll,      $FF,$FF,$FF, $20, CAVE
	tileset RedsHouse2_Block,  RedsHouse2_GFX,  RedsHouse2_Coll,  $FF,$FF,$FF, $FF, INDOOR
	tileset OakTS_Block,       OakTS_GFX,       OakTS_Coll,       255,255,255, 255, 0
	tileset Pokecenter_Block,  Pokecenter_GFX,  Pokecenter_Coll,  92,75,255, 255, 0
	tileset Gym_Block,         Gym_GFX,         Gym_Coll,         $3A,$FF,$FF, $FF, OUTDOOR
	tileset House_Block,       House_GFX,       House_Coll,       54,255,255, 255, 0
	tileset ForestGate_Block,  ForestGate_GFX,  ForestGate_Coll,  $17,$32,$FF, $FF, INDOOR
	tileset Museum_Block,      Museum_GFX,      Museum_Coll,      64,81,255, 255, 0
	tileset Underground_Block, Underground_GFX, Underground_Coll, $FF,$FF,$FF, $FF, INDOOR
	tileset Gate_Block,        Gate_GFX,        Gate_Coll,        69,52,255, 255, 0
	tileset Ship_Block,        Ship_GFX,        Ship_Coll,        $FF,$FF,$FF, $FF, CAVE
	tileset ShipPort_Block,    ShipPort_GFX,    ShipPort_Coll,    $FF,$FF,$FF, $FF, CAVE
	tileset Cemetery_Block,    Cemetery_GFX,    Cemetery_Coll,    $12,$FF,$FF, $FF, INDOOR
	tileset Interior_Block,    Interior_GFX,    Interior_Coll,    $FF,$FF,$FF, $FF, INDOOR
	tileset Cavern_Block,      Cavern_GFX,      Cavern_Coll,      $FF,$FF,$FF, $FF, CAVE
	tileset Lobby_Block,       Lobby_GFX,       Lobby_Coll,       21,18,255, 255, 0
	tileset Mansion_Block,     Mansion_GFX,     Mansion_Coll,     $FF,$FF,$FF, $FF, INDOOR
	tileset Lab_Block,         Lab_GFX,         Lab_Coll,         $FF,$FF,$FF, $FF, INDOOR
	tileset Club_Block,        Club_GFX,        Club_Coll,        $07,$17,$FF, $FF, INDOOR
	tileset Facility_Block,    Facility_GFX,    Facility_Coll,    $12,$FF,$FF, $FF, CAVE
	tileset Plateau_Block,     Plateau_GFX,     Plateau_Coll,     $FF,$FF,$FF, $45, CAVE
	tileset Safari_Block,      Safari_GFX,      Safari_Coll,      $FF,$FF,$FF, $20, CAVE
	tileset Ferry_Block,       Ferry_GFX,       Ferry_Coll,       255,255,255, 19, OUTDOOR
	tileset Cavern_Block,      Ice_Cavern_GFX,  Cavern_Coll,      $FF,$FF,$FF, $FF, CAVE
	tileset Museum2_Block,     Museum2_GFX,     Museum_Coll,	  64,81,255, 255, 0
	; Johto graphics/blocks stay in ROMX; the unbanked collision readers require
	; a ROM0 passability pointer. Original Kanto tileset records stay untouched.
	tileset JohtoPilot_Block, JohtoPilot_GFX, JohtoPilot_Coll, $FF,$FF,$FF, $04, OUTDOOR
	; Gold house keeps separate graphics/blocks; collisions are in ROM0 too.
	tileset JohtoHouse_Block, JohtoHouse_GFX, JohtoHouse_Coll, $FF,$FF,$FF, $FF, INDOOR
	; Reuse the RPP Kanto gate collision vocabulary; dedicated Gold art/blocks.
	; REF-306: aCoord 8,7 probes the LOWER-left 8x8 tile in the front 16x16
	; counter cell (5,3), not its upper-left tile. That actual tile is $0E.
	; Keep the counter solid: this is a talk-range marker, not walkability.
	tileset JohtoGate_Block, JohtoGate_GFX, Gate_Coll, $0E,$FF,$FF, $FF, INDOOR
	; Gold CAVE environment, independent compact art and always-readable ROM0 collision.
	tileset JohtoUnionCave_Block, JohtoUnionCave_GFX, JohtoUnionCave_Coll, $FF,$FF,$FF, $FF, CAVE
	tileset JohtoModern_Block, JohtoModern_GFX, JohtoModern_Coll, $FF,$FF,$FF, $04, OUTDOOR
	tileset JohtoSouthForestBlocks, JohtoSouthForestGFX, JohtoIlexForest_Coll, $FF,$FF,$FF, $FF, CAVE
	tileset JohtoSouthGateBlocks, JohtoSouthGateGFX, Gate_Coll, $FF,$FF,$FF, $FF, INDOOR
	tileset JohtoPark_Block, JohtoPark_GFX, JohtoPilot_Coll, $FF,$FF,$FF, $04, OUTDOOR ; FIX-288: Gold Park tall grass
	tileset JohtoParkGate_Block, JohtoParkGate_GFX, Gate_Coll, $FF,$FF,$FF, $FF, INDOOR
	; Gold 5x4 art: three tile-ID swaps make Pokecenter_Coll equivalent to Gold $09/$2e.
	tileset JohtoSharedPokecenter_Block, JohtoSharedPokecenter_GFX, Pokecenter_Coll, $15,$FF,$FF, $FF, INDOOR
	; Burned Tower TOWER/DAY is a static interior: CAVE water animation overwrites
	; Gold rock art at tile $14, so use INDOOR (no tile animation).
	tileset JohtoBurnedTower1F_Block, JohtoBurnedTower1F_GFX, JohtoBurnedTower1F_Coll, $FF,$FF,$FF, $FF, INDOOR
	; B1F uses Gold CAVE / DAY artwork but must be STATIC: CAVE animates rock tile $14.
	tileset JohtoBurnedTowerB1F_Block, JohtoBurnedTowerB1F_GFX, JohtoBurnedTowerB1F_Coll, $FF,$FF,$FF, $FF, INDOOR
	tileset JohtoDarkCave_Block, JohtoDarkCave_GFX, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
	; Static 1F Gold art; no automatic ICE movement until a later candidate.
	tileset JohtoIcePath1FGoldBlocks367E, JohtoIcePath1FGoldGFX367E, JohtoIcePath_Coll, $FF,$FF,$FF,$FF, INDOOR
	tileset JohtoDragonDenCrystal_Block, JohtoDragonDenCrystal_GFX, JohtoDarkCave_Coll, $FF,$FF,$FF, $FF, OUTDOOR
	tileset JohtoDragonShrine_Block, JohtoDragonShrine_GFX, JohtoDarkCave_Coll, $FF,$FF,$FF, $FF, INDOOR
    tileset JohtoTohjoFalls_Block380B, JohtoTohjoFalls_GFX380B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoRoute27House_Block380B, JohtoRoute27House_GFX380B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoRoute23Metatiles383E, JohtoRoute23GFX383E, JohtoDarkCave_Coll, $FF,$FF,$FF,$52, OUTDOOR ; Gold KANTO tall grass (Route23/28/Silver outside)
    tileset JohtoIndigoPlateauMetatiles384B, JohtoIndigoPlateauGFX384B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoLeagueEliteFourMetatiles384E, JohtoLeagueEliteFourGFX384E, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoLeagueChampionMetatiles384E, JohtoLeagueChampionGFX384E, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoLeagueHallOfFameMetatiles384E, JohtoLeagueHallOfFameGFX384E, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoSilverHouse385BMeta, JohtoSilverHouse385BGFX, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoSilverCaveMeta385C, JohtoSilverCaveGFX385C, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoSilverCaveMeta385C, JohtoSilverCaveGFX385C, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoTowerMeta387A, JohtoTowerGFX387A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoTinTraditionalMeta388A, JohtoTinTraditionalGFX388A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoLighthouseMeta389A, JohtoLighthouseGFX389A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphFacilityMeta390A, JohtoAlphFacilityGFX390A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphRuinsMeta390A, JohtoAlphRuinsGFX390A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoRocketUndergroundMeta391A, JohtoRocketUndergroundGFX391A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoRadioMeta392A, JohtoRadioGFX392A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoUndergroundGateMeta393A, JohtoUndergroundGateGFX393A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoDeptMeta394A, JohtoDeptGFX394A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoPortMeta395A, JohtoPortGFX395A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoNewBarkLabMeta397A, JohtoNewBarkLabGFX397A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoNewBarkPlayersHouseMeta397A, JohtoNewBarkPlayersHouseGFX397A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoNewBarkPlayersRoomMeta397A, JohtoNewBarkPlayersRoomGFX397A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoMagnetStation401AMeta, JohtoMagnetStation401AGFX, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoGameCorner401AMeta, JohtoGameCorner401AGFX, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoDept6FMeta409A, JohtoDept6FGFX409A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoDeptRoofMeta409A, JohtoDeptRoofGFX409A, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoTowerOutsideMeta410C, JohtoTowerOutsideGFX410C, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, OUTDOOR
    tileset JohtoTowerLobbyMeta410C, JohtoTowerLobbyGFX410C, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphItemRoomMeta412B, JohtoAlphItemRoomGFX412B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphKabutoWordRoomMeta412B, JohtoAlphKabutoWordRoomGFX412B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphOmanyteWordRoomMeta412B, JohtoAlphOmanyteWordRoomGFX412B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphAerodactylWordRoomMeta412B, JohtoAlphAerodactylWordRoomGFX412B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphHoOhWordRoomMeta412B, JohtoAlphHoOhWordRoomGFX412B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoAlphPuzzleMeta412C, JohtoAlphPuzzleGFX412C, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
    tileset JohtoCenterLinkMeta413, JohtoCenterLinkGFX413, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR
TilesetsEnd::
ASSERT TilesetsEnd - Tilesets == (JOHTO_CENTER_LINK_ROOM + 1) * 12
ASSERT JOHTO_PILOT == 28
ASSERT JOHTO_HOUSE == 29
ASSERT JOHTO_GATE == 30
ASSERT JOHTO_UNION_CAVE == 31
ASSERT JOHTO_MODERN == 32
ASSERT BANK(JohtoModern_Block) == BANK(JohtoModern_GFX)
ASSERT BANK(JohtoIlexForest_Coll) == 0
ASSERT BANK(JohtoModern_Coll) == 0
ASSERT BANK(JohtoUnionCave_Block) == BANK(JohtoUnionCave_GFX)
ASSERT BANK(JohtoUnionCave_Coll) == 0
ASSERT BANK(JohtoBurnedTower1F_Block) == BANK(JohtoBurnedTower1F_GFX)
ASSERT BANK(JohtoBurnedTower1F_Coll) == 0
ASSERT BANK(JohtoBurnedTowerB1F_Block) == BANK(JohtoBurnedTowerB1F_GFX)
ASSERT BANK(JohtoBurnedTowerB1F_Coll) == 0
ASSERT BANK(JohtoGate_Block) == BANK(JohtoGate_GFX)
ASSERT BANK(JohtoHouse_Block) == BANK(JohtoHouse_GFX)
ASSERT BANK(JohtoHouse_Coll) == 0
ASSERT BANK(JohtoPilot_Block) == BANK(JohtoPilot_GFX)
ASSERT BANK(JohtoPilot_Coll) == 0

ASSERT BANK(JohtoDarkCave_Block) == BANK(JohtoDarkCave_GFX)
ASSERT BANK(JohtoDarkCave_Coll) == 0

ASSERT BANK(JohtoIcePath1FGoldBlocks367E) == BANK(JohtoIcePath1FGoldGFX367E)
ASSERT BANK(JohtoIcePath_Coll) == 0
