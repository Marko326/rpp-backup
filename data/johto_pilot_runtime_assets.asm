; P2-005 / P3-001: executable-format graphics and blocks for the two-map pilot,
; isolated from untouched, byte-authentic Gold source data in bank $42.
; The adjusted runtime blocks use the Johto metatile mapping, never legacy Kanto IDs.
DEF JOHTO_PILOT_RUNTIME_RECORD_SIZE EQU 7
DEF JOHTO_PILOT_TILESET_ID EQU JOHTO_PILOT
ASSERT JOHTO_PILOT == 28
; P5-002 activates five source-audited outdoor maps; other stable IDs remain gated.
ASSERT JOHTO_NEW_BARK_LOCAL_ID == 0
ASSERT JOHTO_ROUTE_29_LOCAL_ID == 1
ASSERT NUM_JOHTO_ACTIVE_MAPS == 244 ; REF-413B: 240 + 4 Gold shared Center rooms

JohtoPilot_GFX:: INCBIN "gfx/tilesets/johto.2bpp"
JohtoPilot_Block:: INCBIN "gfx/blocksets/johto.bst"
; New block $8D: clone source Gold $63 but replace only the bottom-left
; 16x16 CUT_TREE with ordinary FLOOR tile $05. Bottom-right HEADBUTT
; pixels stay exactly unchanged. Never alter the original 141-block bst.
JohtoPilotVioletCutClearedBlock::
	db $05, $05, $05, $05, $05, $05, $05, $05
	db $05, $05, $1e, $1f, $05, $05, $3e, $3f
; ROUTES-251: three single-quadrant Cut replacements. Every other 8x8
; tile is byte-identical to Gold. $05 is the existing ordinary FLOOR art.
; Block $8E: original $67, Route30 top-left CUT_TREE -> FLOOR
JohtoPilotCutClearedBlock8E::
	db $05, $05, $05, $05, $05, $05, $05, $05
	db $1e, $1f, $05, $05, $3e, $3f, $05, $05
; Block $8F: original $5F, Route31 bottom-right CUT_TREE -> FLOOR
JohtoPilotCutClearedBlock8F::
	db $05, $05, $1e, $1f, $05, $05, $3e, $3f
	db $05, $05, $05, $05, $05, $05, $05, $05
; Block $90: original $5B, Route31 top-right CUT_TREE -> FLOOR
JohtoPilotCutClearedBlock90::
	db $1e, $1f, $05, $05, $3e, $3f, $05, $05
	db $05, $05, $05, $05, $05, $05, $05, $05
JohtoPilot_BlockEnd::
ASSERT JohtoPilot_BlockEnd - JohtoPilot_Block == 145 * 16

; REF-380B: Crystal Route27 uses original $06 (four LADDER quadrants).
; Existing RPP $06 is different art; append a new block and remap ONLY Route27.
JohtoPilotRoute27OriginalLadderBlock380B::
    db $07,$07,$07,$07,$07,$07,$07,$07
    db $07,$07,$07,$07,$07,$07,$07,$07
JohtoPilot_BlockEnd380B::
ASSERT JohtoPilotRoute27OriginalLadderBlock380B - JohtoPilot_Block == $91 * 16
ASSERT JohtoPilot_BlockEnd380B - JohtoPilot_Block == 146 * 16

; P6-INDOOR-005: JohtoPilot_Coll now lives in ROM0 (home.asm).
; Switchable-bank pointers were unsafe for unbanked collision readers.
ASSERT BANK(JohtoPilot_Coll) == 0

JohtoPilotNewBarkRuntimeBlocks::
    INCBIN "maps/johto_pilot/NewBarkTown.runtime.blk"
JohtoPilotNewBarkRuntimeBlocksEnd::
ASSERT JohtoPilotNewBarkRuntimeBlocksEnd - JohtoPilotNewBarkRuntimeBlocks == 10 * 9

JohtoPilotRoute29RuntimeBlocks::
    INCBIN "maps/johto_pilot/Route29.runtime.blk"
JohtoPilotRoute29RuntimeBlocksEnd::
ASSERT JohtoPilotRoute29RuntimeBlocksEnd - JohtoPilotRoute29RuntimeBlocks == 30 * 9

JohtoPilotCherrygroveRuntimeBlocks::
    INCBIN "maps/johto_pilot/CherrygroveCity.runtime.blk"
JohtoPilotCherrygroveRuntimeBlocksEnd::
ASSERT JohtoPilotCherrygroveRuntimeBlocksEnd - JohtoPilotCherrygroveRuntimeBlocks == JOHTO_CHERRYGROVE_WIDTH * JOHTO_CHERRYGROVE_HEIGHT

JohtoPilotRoute30RuntimeBlocks::
    INCBIN "maps/johto_pilot/Route30.runtime.blk"
JohtoPilotRoute30RuntimeBlocksEnd::
ASSERT JohtoPilotRoute30RuntimeBlocksEnd - JohtoPilotRoute30RuntimeBlocks == JOHTO_ROUTE_30_WIDTH * JOHTO_ROUTE_30_HEIGHT
JohtoPilotRoute31RuntimeBlocks::
    INCBIN "maps/johto_pilot/Route31.runtime.blk"
JohtoPilotRoute31RuntimeBlocksEnd::
ASSERT JohtoPilotRoute31RuntimeBlocksEnd - JohtoPilotRoute31RuntimeBlocks == JOHTO_ROUTE_31_WIDTH * JOHTO_ROUTE_31_HEIGHT

JohtoPilotRoute32RuntimeBlocks::
    INCBIN "maps/johto_pilot/Route32.runtime.blk"
JohtoPilotRoute32RuntimeBlocksEnd::
ASSERT JohtoPilotRoute32RuntimeBlocksEnd - JohtoPilotRoute32RuntimeBlocks == JOHTO_ROUTE_32_WIDTH * JOHTO_ROUTE_32_HEIGHT

JohtoPilotVioletRuntimeBlocks::
    INCBIN "maps/johto_pilot/VioletCity.runtime.blk"
JohtoPilotVioletRuntimeBlocksEnd::
ASSERT JohtoPilotVioletRuntimeBlocksEnd - JohtoPilotVioletRuntimeBlocks == JOHTO_VIOLET_CITY_WIDTH * JOHTO_VIOLET_CITY_HEIGHT

; Stable physical ID, registered tileset ID, width, height, block pointer, block bank.
; Not a map Header: no event, connection, Warp, sprite or collision fence
; may be enabled merely because a resource row appears here.
JohtoPilotRuntimeResourceDescriptors::
JohtoPilotNewBarkRuntimeDescriptor::
    db JOHTO_NEW_BARK_LOCAL_ID, JOHTO_PILOT_TILESET_ID, 10, 9
    dw JohtoPilotNewBarkRuntimeBlocks
    db BANK(JohtoPilotNewBarkRuntimeBlocks)
JohtoPilotRoute29RuntimeDescriptor::
    db JOHTO_ROUTE_29_LOCAL_ID, JOHTO_PILOT_TILESET_ID, 30, 9
    dw JohtoPilotRoute29RuntimeBlocks
    db BANK(JohtoPilotRoute29RuntimeBlocks)
JohtoPilotCherrygroveRuntimeDescriptor::
    db JOHTO_CHERRYGROVE_LOCAL_ID, JOHTO_PILOT_TILESET_ID, 20, 9
    dw JohtoPilotCherrygroveRuntimeBlocks
    db BANK(JohtoPilotCherrygroveRuntimeBlocks)
JohtoPilotRoute30RuntimeDescriptor::
    db JOHTO_ROUTE_30_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_ROUTE_30_WIDTH, JOHTO_ROUTE_30_HEIGHT
    dw JohtoPilotRoute30RuntimeBlocks
    db BANK(JohtoPilotRoute30RuntimeBlocks)
JohtoPilotRoute31RuntimeDescriptor::
    db JOHTO_ROUTE_31_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_ROUTE_31_WIDTH, JOHTO_ROUTE_31_HEIGHT
    dw JohtoPilotRoute31RuntimeBlocks
    db BANK(JohtoPilotRoute31RuntimeBlocks)
JohtoGuideGentsHouseRuntimeDescriptor::
    db JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID, JOHTO_HOUSE, JOHTO_GUIDE_GENTS_HOUSE_WIDTH, JOHTO_GUIDE_GENTS_HOUSE_HEIGHT
    dw JohtoGuideGentsHouseRuntimeBlocks
    db BANK(JohtoGuideGentsHouseRuntimeBlocks)
JohtoPilotVioletRuntimeDescriptor::
    db JOHTO_VIOLET_CITY_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_VIOLET_CITY_WIDTH, JOHTO_VIOLET_CITY_HEIGHT
    dw JohtoPilotVioletRuntimeBlocks
    db BANK(JohtoPilotVioletRuntimeBlocks)
JohtoPilotVioletGateRuntimeDescriptor::
    db JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE31_VIOLET_GATE_WIDTH, JOHTO_ROUTE31_VIOLET_GATE_HEIGHT
    dw JohtoPilotVioletGateRuntimeBlocks
    db BANK(JohtoPilotVioletGateRuntimeBlocks)
JohtoPilotRoute32RuntimeDescriptor::
    db JOHTO_ROUTE_32_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_ROUTE_32_WIDTH, JOHTO_ROUTE_32_HEIGHT
    dw JohtoPilotRoute32RuntimeBlocks
    db BANK(JohtoPilotRoute32RuntimeBlocks)
JohtoPilotAlphSouthGateRuntimeDescriptor::
    db JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE32_RUINS_GATE_WIDTH, JOHTO_ROUTE32_RUINS_GATE_HEIGHT
    dw JohtoPilotAlphSouthGateRuntimeBlocks
    db BANK(JohtoPilotAlphSouthGateRuntimeBlocks)
JohtoPilotAlphOutsideRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_RUINS_OF_ALPH_WIDTH, JOHTO_RUINS_OF_ALPH_HEIGHT
    dw JohtoPilotAlphOutsideRuntimeBlocks
    db BANK(JohtoPilotAlphOutsideRuntimeBlocks)
JohtoPilotAlphNorthGateRuntimeDescriptor::
    db JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE36_RUINS_GATE_WIDTH, JOHTO_ROUTE36_RUINS_GATE_HEIGHT
    dw JohtoPilotAlphNorthGateRuntimeBlocks
    db BANK(JohtoPilotAlphNorthGateRuntimeBlocks)
JohtoPilotRoute36RuntimeDescriptor::
    db JOHTO_ROUTE_36_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_ROUTE_36_WIDTH, JOHTO_ROUTE_36_HEIGHT
    dw JohtoPilotRoute36RuntimeBlocks
    db BANK(JohtoPilotRoute36RuntimeBlocks)
JohtoUnionCave1FRuntimeDescriptor::
    db JOHTO_UNION_CAVE_1F_LOCAL_ID, JOHTO_UNION_CAVE, JOHTO_UNION_CAVE_1F_WIDTH, JOHTO_UNION_CAVE_1F_HEIGHT
    dw JohtoUnionCave1FRuntimeBlocks
    db BANK(JohtoUnionCave1FRuntimeBlocks)
JohtoRoute33RuntimeDescriptor::
    db JOHTO_ROUTE_33_LOCAL_ID, JOHTO_MODERN, JOHTO_ROUTE_33_WIDTH, JOHTO_ROUTE_33_HEIGHT
    dw JohtoRoute33RuntimeBlocks
    db BANK(JohtoRoute33RuntimeBlocks)
JohtoSouthAzaleaTownDescriptor::
    db JOHTO_AZALEA_TOWN_LOCAL_ID, JOHTO_MODERN, 20, 9
    dw JohtoSouthAzaleaTownBlocks
    db BANK(JohtoSouthAzaleaTownBlocks)
JohtoSouthIlexForestAzaleaGateDescriptor::
    db JOHTO_ILEX_AZALEA_GATE_LOCAL_ID, JOHTO_GATE, 5, 4
    dw JohtoSouthIlexForestAzaleaGateBlocks
    db BANK(JohtoSouthIlexForestAzaleaGateBlocks)
JohtoSouthIlexForestDescriptor::
    db JOHTO_ILEX_FOREST_LOCAL_ID, JOHTO_ILEX_FOREST, 15, 27
    dw JohtoSouthIlexForestBlocks
    db BANK(JohtoSouthIlexForestBlocks)
JohtoSouthRoute34IlexForestGateDescriptor::
    db JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID, JOHTO_GATE, 5, 4
    dw JohtoSouthRoute34IlexForestGateBlocks
    db BANK(JohtoSouthRoute34IlexForestGateBlocks)
JohtoSouthRoute34Descriptor::
    db JOHTO_ROUTE_34_LOCAL_ID, JOHTO_MODERN, 10, 27
    dw JohtoSouthRoute34Blocks
    db BANK(JohtoSouthRoute34Blocks)
JohtoSouthGoldenrodCityDescriptor::
    db JOHTO_GOLDENROD_CITY_LOCAL_ID, JOHTO_MODERN, 20, 18
    dw JohtoSouthGoldenrodCityBlocks
    db BANK(JohtoSouthGoldenrodCityBlocks)
JohtoNorthRoute35GoldenrodGateDescriptor::
    db JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE35_GATE_WIDTH, JOHTO_ROUTE35_GATE_HEIGHT
    dw JohtoNorthRoute35GoldenrodGateBlocks
    db BANK(JohtoNorthRoute35GoldenrodGateBlocks)
JohtoNorthRoute35Descriptor::
    db JOHTO_ROUTE_35_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE35_WIDTH, JOHTO_ROUTE35_HEIGHT
    dw JohtoNorthRoute35Blocks
    db BANK(JohtoNorthRoute35Blocks)
JohtoParkDescriptor::
    db JOHTO_NATIONAL_PARK_LOCAL_ID, JOHTO_PARK, JOHTO_NATIONAL_PARK_WIDTH, JOHTO_NATIONAL_PARK_HEIGHT
    dw JohtoParkBlocks
    db BANK(JohtoParkBlocks)
JohtoParkSouthGateDescriptor::
    db JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID, JOHTO_PARK_GATE, JOHTO_ROUTE35_PARK_GATE_WIDTH, JOHTO_ROUTE35_PARK_GATE_HEIGHT
    dw JohtoParkSouthGateBlocks
    db BANK(JohtoParkSouthGateBlocks)
JohtoParkEastGateDescriptor::
    db JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID, JOHTO_PARK_GATE, JOHTO_ROUTE36_PARK_GATE_WIDTH, JOHTO_ROUTE36_PARK_GATE_HEIGHT
    dw JohtoParkEastGateBlocks
    db BANK(JohtoParkEastGateBlocks)
JohtoRoute37RuntimeDescriptor::
    db JOHTO_ROUTE_37_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE37_WIDTH, JOHTO_ROUTE37_HEIGHT
    dw JohtoRoute37Blocks
    db BANK(JohtoRoute37Blocks)
JohtoEcruteakRuntimeDescriptor::
    db JOHTO_ECRUTEAK_CITY_LOCAL_ID, JOHTO_PILOT, JOHTO_ECRUTEAK_WIDTH, JOHTO_ECRUTEAK_HEIGHT
    dw JohtoEcruteakBlocks
    db BANK(JohtoEcruteakBlocks)
JohtoRoute38EcruteakGateRuntimeDescriptor::
    db JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE_38_ECRUTEAK_GATE_WIDTH, JOHTO_ROUTE_38_ECRUTEAK_GATE_HEIGHT
    dw JohtoRoute38EcruteakGateBlocks
    db BANK(JohtoRoute38EcruteakGateBlocks)
JohtoRoute38RuntimeDescriptor::
    db JOHTO_ROUTE_38_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE_38_WIDTH, JOHTO_ROUTE_38_HEIGHT
    dw JohtoRoute38Blocks
    db BANK(JohtoRoute38Blocks)
JohtoRoute39RuntimeDescriptor::
    db JOHTO_ROUTE_39_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE_39_WIDTH, JOHTO_ROUTE_39_HEIGHT
    dw JohtoRoute39Blocks
    db BANK(JohtoRoute39Blocks)
JohtoOlivineRuntimeDescriptor::
    db JOHTO_OLIVINE_CITY_LOCAL_ID, JOHTO_PILOT, JOHTO_OLIVINE_CITY_WIDTH, JOHTO_OLIVINE_CITY_HEIGHT
    dw JohtoOlivineBlocks
    db BANK(JohtoOlivineBlocks)
JohtoRoute40RuntimeDescriptor::
    db JOHTO_ROUTE_40_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE_40_WIDTH, JOHTO_ROUTE_40_HEIGHT
    dw JohtoRoute40Blocks
    db BANK(JohtoRoute40Blocks)
JohtoRoute41RuntimeDescriptor::
    db JOHTO_ROUTE_41_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE_41_WIDTH, JOHTO_ROUTE_41_HEIGHT
    dw JohtoRoute41Blocks
    db BANK(JohtoRoute41Blocks)
JohtoCianwoodRuntimeDescriptor::
    db JOHTO_CIANWOOD_CITY_LOCAL_ID, JOHTO_PILOT, JOHTO_CIANWOOD_CITY_WIDTH, JOHTO_CIANWOOD_CITY_HEIGHT
    dw JohtoCianwoodBlocks
    db BANK(JohtoCianwoodBlocks)
JohtoRoute42EcruteakGateRuntimeDescriptor::
    db JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE_42_ECRUTEAK_GATE_WIDTH, JOHTO_ROUTE_42_ECRUTEAK_GATE_HEIGHT
    dw JohtoRoute42EcruteakGateBlocks
    db BANK(JohtoRoute42EcruteakGateBlocks)
JohtoRoute42RuntimeDescriptor::
    db JOHTO_ROUTE_42_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE_42_WIDTH, JOHTO_ROUTE_42_HEIGHT
    dw JohtoRoute42Blocks
    db BANK(JohtoRoute42Blocks)
JohtoMahoganyRuntimeDescriptor::
    db JOHTO_MAHOGANY_TOWN_LOCAL_ID, JOHTO_PILOT, JOHTO_MAHOGANY_TOWN_WIDTH, JOHTO_MAHOGANY_TOWN_HEIGHT
    dw JohtoMahoganyBlocks
    db BANK(JohtoMahoganyBlocks)
JohtoRoute43MahoganyGateRuntimeDescriptor::
    db JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE43_MAHOGANY_GATE_WIDTH, JOHTO_ROUTE43_MAHOGANY_GATE_HEIGHT
    dw JohtoRoute43MahoganyGateBlocks
    db BANK(JohtoRoute43MahoganyGateBlocks)
JohtoRoute43RuntimeDescriptor::
    db JOHTO_ROUTE_43_LOCAL_ID, JOHTO_PILOT, JOHTO_ROUTE_43_WIDTH, JOHTO_ROUTE_43_HEIGHT
    dw JohtoRoute43Blocks
    db BANK(JohtoRoute43Blocks)
JohtoRoute43GateRuntimeDescriptor::
    db JOHTO_ROUTE_43_GATE_LOCAL_ID, JOHTO_GATE, JOHTO_ROUTE43_GATE_WIDTH, JOHTO_ROUTE43_GATE_HEIGHT
    dw JohtoRoute43GateBlocks
    db BANK(JohtoRoute43GateBlocks)
JohtoLakeOfRageRuntimeDescriptor::
    db JOHTO_LAKE_OF_RAGE_LOCAL_ID, JOHTO_PILOT, JOHTO_LAKE_OF_RAGE_WIDTH, JOHTO_LAKE_OF_RAGE_HEIGHT
    dw JohtoLakeOfRageBlocks
    db BANK(JohtoLakeOfRageBlocks)
JohtoRoute44RuntimeDescriptor::
    db JOHTO_ROUTE_44_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_ROUTE_44_WIDTH, JOHTO_ROUTE_44_HEIGHT
    dw JohtoRoute44Blocks
    db BANK(JohtoRoute44Blocks)
JohtoBlackthornRuntimeDescriptor::
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_BLACKTHORN_CITY_WIDTH, JOHTO_BLACKTHORN_CITY_HEIGHT
    dw JohtoBlackthornBlocks
    db BANK(JohtoBlackthornBlocks)
JohtoRoute45RuntimeDescriptor::
    db JOHTO_ROUTE_45_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_ROUTE_45_WIDTH, JOHTO_ROUTE_45_HEIGHT
    dw JohtoRoute45Blocks
    db BANK(JohtoRoute45Blocks)
JohtoRoute46RuntimeDescriptor::
    db JOHTO_ROUTE_46_LOCAL_ID, JOHTO_PILOT_TILESET_ID, JOHTO_ROUTE_46_WIDTH, JOHTO_ROUTE_46_HEIGHT
    dw JohtoRoute46Blocks
    db BANK(JohtoRoute46Blocks)
JohtoRoute29Route46GateRuntimeDescriptor::
    db JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, JOHTO_GATE, 5, 4
    dw JohtoRoute29Route46GateBlocks
    db BANK(JohtoRoute29Route46GateBlocks)
JohtoSharedPokecenterRuntimeDescriptor::
    db JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoRoute32PokecenterRuntimeDescriptor::
    db JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoAzaleaPokecenterRuntimeDescriptor::
    db JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoVioletPokecenterRuntimeDescriptor::
    db JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoGoldenrodPokecenterRuntimeDescriptor::
    db JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoEcruteakPokecenterRuntimeDescriptor::
    db JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoOlivinePokecenterRuntimeDescriptor::
    db JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoCianwoodPokecenterRuntimeDescriptor::
    db JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoMahoganyPokecenterRuntimeDescriptor::
    db JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoBlackthornPokecenterRuntimeDescriptor::
    db JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID, JOHTO_POKECENTER, 5, 4
    dw JohtoSharedPokecenterRuntimeBlocks
    db BANK(JohtoSharedPokecenterRuntimeBlocks)
JohtoUnionCaveB1FRuntimeDescriptor::
    db JOHTO_UNION_CAVE_B1F_LOCAL_ID, JOHTO_UNION_CAVE, JOHTO_UNION_CAVE_1F_WIDTH, JOHTO_UNION_CAVE_1F_HEIGHT
    dw JohtoUnionCaveB1FRuntimeBlocks
    db BANK(JohtoUnionCaveB1FRuntimeBlocks)
JohtoUnionCaveB2FRuntimeDescriptor::
    db JOHTO_UNION_CAVE_B2F_LOCAL_ID, JOHTO_UNION_CAVE, JOHTO_UNION_CAVE_1F_WIDTH, JOHTO_UNION_CAVE_1F_HEIGHT
    dw JohtoUnionCaveB2FRuntimeBlocks
    db BANK(JohtoUnionCaveB2FRuntimeBlocks)
JohtoSlowpokeWellB1FRuntimeDescriptor::
    db JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID, JOHTO_UNION_CAVE, JOHTO_SLOWPOKE_WELL_B1F_WIDTH, JOHTO_SLOWPOKE_WELL_B1F_HEIGHT
    dw JohtoSlowpokeWellB1FRuntimeBlocks
    db BANK(JohtoSlowpokeWellB1FRuntimeBlocks)
JohtoSlowpokeWellB2FRuntimeDescriptor::
    db JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID, JOHTO_UNION_CAVE, JOHTO_SLOWPOKE_WELL_B2F_WIDTH, JOHTO_SLOWPOKE_WELL_B2F_HEIGHT
    dw JohtoSlowpokeWellB2FRuntimeBlocks
    db BANK(JohtoSlowpokeWellB2FRuntimeBlocks)
JohtoBurnedTower1FRuntimeDescriptor::
    db JOHTO_BURNED_TOWER_1F_LOCAL_ID, JOHTO_BURNED_TOWER_1F, 10, 9
    dw JohtoBurnedTower1FRuntimeBlocks
    db BANK(JohtoBurnedTower1FRuntimeBlocks)
JohtoBurnedTowerB1FRuntimeDescriptor::
    db JOHTO_BURNED_TOWER_B1F_LOCAL_ID, JOHTO_BURNED_TOWER_B1F, JOHTO_BURNED_TOWER_B1F_WIDTH, JOHTO_BURNED_TOWER_B1F_HEIGHT
    dw JohtoBurnedTowerB1FRuntimeBlocks
    db BANK(JohtoBurnedTowerB1FRuntimeBlocks)
JohtoDarkCaveRuntimeDescriptor::
    db JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID, JOHTO_DARK_CAVE, JOHTO_DARK_CAVE_WIDTH, JOHTO_DARK_CAVE_HEIGHT
    dw JohtoDarkCaveRuntimeBlocks
    db BANK(JohtoDarkCaveRuntimeBlocks)
JohtoDarkCaveBlackthornRuntimeDescriptor::
    db JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID, JOHTO_DARK_CAVE, JOHTO_DARK_CAVE_BLACKTHORN_WIDTH, JOHTO_DARK_CAVE_BLACKTHORN_HEIGHT
    dw JohtoDarkCaveBlackthornRuntimeBlocks
    db BANK(JohtoDarkCaveBlackthornRuntimeBlocks)
JohtoIcePath1FRuntimeDescriptor::
    db JOHTO_ICE_PATH_1F_LOCAL_ID, JOHTO_ICE_PATH, JOHTO_ICE_PATH_1F_WIDTH, JOHTO_ICE_PATH_1F_HEIGHT
    dw JohtoIcePath1FRuntimeBlocks367E
    db BANK(JohtoIcePath1FRuntimeBlocks367E)
JohtoIcePathB1FRuntimeDescriptor::
    db JOHTO_ICE_PATH_B1F_LOCAL_ID, JOHTO_ICE_PATH, 10, 18
    dw JohtoIcePathB1FRuntimeBlocks367K
    db BANK(JohtoIcePathB1FRuntimeBlocks367K)
JohtoIcePathB2FMahoganyRuntimeDescriptor::
    db JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID, JOHTO_ICE_PATH, 10, 9
    dw JohtoIcePathB2FMahoganyRuntimeBlocks368A
    db BANK(JohtoIcePathB2FMahoganyRuntimeBlocks368A)
JohtoIcePathB3FRuntimeDescriptor::
    db JOHTO_ICE_PATH_B3F_LOCAL_ID, JOHTO_ICE_PATH, 10, 9
    dw JohtoIcePathB3FRuntimeBlocks368B
    db BANK(JohtoIcePathB3FRuntimeBlocks368B)
JohtoIcePathB2FBlackthornRuntimeDescriptor::
    db JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID, JOHTO_ICE_PATH, 5, 9
    dw JohtoIcePathB2FBlackthornRuntimeBlocks368C
    db BANK(JohtoIcePathB2FBlackthornRuntimeBlocks368C)
JohtoMtMortarOutsideRuntimeDescriptor374L::
    db JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID, JOHTO_DARK_CAVE, 20, 18
    dw JohtoMtMortarOutsideRuntimeBlocks374L
    db BANK(JohtoMtMortarOutsideRuntimeBlocks374L)
JohtoMtMortarInsideRuntimeDescriptor374N::
    db JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID, JOHTO_DARK_CAVE, 20, 27
    dw JohtoMtMortarInsideRuntimeBlocks374N
    db BANK(JohtoMtMortarInsideRuntimeBlocks374N)
JohtoMtMortar2FRuntimeDescriptor374O::
    db JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID, JOHTO_DARK_CAVE, 20, 18
    dw JohtoMtMortar2FRuntimeBlocks374O
    db BANK(JohtoMtMortar2FRuntimeBlocks374O)
JohtoMtMortarB1FRuntimeDescriptor374O::
    db JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID, JOHTO_DARK_CAVE, 20, 18
    dw JohtoMtMortarB1FRuntimeBlocks374O
    db BANK(JohtoMtMortarB1FRuntimeBlocks374O)
JohtoWhirlNWRuntimeDescriptor376G::
    db JOHTO_WHIRL_ISLAND_NW_LOCAL_ID, JOHTO_DARK_CAVE, 5, 9
    dw JohtoWhirlNWRuntimeBlocks376G
    db BANK(JohtoWhirlNWRuntimeBlocks376G)
JohtoWhirlNERuntimeDescriptor376H::
    db JOHTO_WHIRL_ISLAND_NE_LOCAL_ID, JOHTO_DARK_CAVE, 10, 9
    dw JohtoWhirlNERuntimeBlocks376H
    db BANK(JohtoWhirlNERuntimeBlocks376H)
JohtoWhirlSWRuntimeDescriptor376H::
    db JOHTO_WHIRL_ISLAND_SW_LOCAL_ID, JOHTO_DARK_CAVE, 10, 9
    dw JohtoWhirlSWRuntimeBlocks376H
    db BANK(JohtoWhirlSWRuntimeBlocks376H)
JohtoWhirlSERuntimeDescriptor376H::
    db JOHTO_WHIRL_ISLAND_SE_LOCAL_ID, JOHTO_DARK_CAVE, 5, 9
    dw JohtoWhirlSERuntimeBlocks376H
    db BANK(JohtoWhirlSERuntimeBlocks376H)
JohtoWhirlCaveRuntimeDescriptor376I::
    db JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID, JOHTO_DARK_CAVE, 5, 9
    dw JohtoWhirlCaveRuntimeBlocks376I
    db BANK(JohtoWhirlCaveRuntimeBlocks376I)
JohtoWhirlB1FRuntimeDescriptor376I::
    db JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID, JOHTO_DARK_CAVE, 20, 18
    dw JohtoWhirlB1FRuntimeBlocks376I
    db BANK(JohtoWhirlB1FRuntimeBlocks376I)
JohtoWhirlB2FRuntimeDescriptor376J::
    db JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID, JOHTO_DARK_CAVE, 10, 18
    dw JohtoWhirlB2FRuntimeBlocks376J
    db BANK(JohtoWhirlB2FRuntimeBlocks376J)
JohtoWhirlLugiaRuntimeDescriptor376K::
    db JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID, JOHTO_DARK_CAVE, 10, 9
    dw JohtoWhirlLugiaRuntimeBlocks376K
    db BANK(JohtoWhirlLugiaRuntimeBlocks376K)
JohtoDragonsDen1FRuntimeDescriptor379B::
    db JOHTO_DRAGONS_DEN_1F_LOCAL_ID, JOHTO_DARK_CAVE, 5, 9
    dw JohtoDragonsDen1FRuntimeBlocks379B
    db BANK(JohtoDragonsDen1FRuntimeBlocks379B)
JohtoDragonsDenB1FRuntimeDescriptor379B::
    db JOHTO_DRAGONS_DEN_B1F_LOCAL_ID, JOHTO_DRAGONS_DEN_CRYSTAL, 20, 18
    dw JohtoDragonsDenB1FRuntimeBlocks379B
    db BANK(JohtoDragonsDenB1FRuntimeBlocks379B)
JohtoDragonShrineRuntimeDescriptor379C::
    db JOHTO_DRAGON_SHRINE_LOCAL_ID, JOHTO_DRAGON_SHRINE, 5, 5
    dw JohtoDragonShrineRuntimeBlocks379C
    db BANK(JohtoDragonShrineRuntimeBlocks379C)
JohtoRoute27RuntimeDescriptor380D::
    db JOHTO_ROUTE_27_LOCAL_ID, JOHTO_PILOT, 40, 9
    dw JohtoRoute27Blocks380B
    db BANK(JohtoRoute27Blocks380B)
JohtoRoute27HouseRuntimeDescriptor380D::
    db JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID, JOHTO_ROUTE27_HOUSE, 4, 4
    dw JohtoRoute27HouseBlocks380B
    db BANK(JohtoRoute27HouseBlocks380B)
JohtoTohjoFallsRuntimeDescriptor380D::
    db JOHTO_TOHJO_FALLS_LOCAL_ID, JOHTO_TOHJO_FALLS, 15, 9
    dw JohtoTohjoFallsBlocks380B
    db BANK(JohtoTohjoFallsBlocks380B)
JohtoRoute26ActiveDescriptor0381E::
    db JOHTO_ROUTE_26_LOCAL_ID, JOHTO_PILOT, 10, 54
    dw JohtoRoute26ConnectionMirror381D
    db BANK(JohtoRoute26ConnectionMirror381D)
JohtoRoute26ActiveDescriptor1381E::
    db JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID, JOHTO_ROUTE27_HOUSE, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
JohtoRoute26ActiveDescriptor2381E::
    db JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID, JOHTO_ROUTE27_HOUSE, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
JohtoRoute26ActiveDescriptor3381E::
    db JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, JOHTO_PARK_GATE, 10, 9
    dw JohtoVictoryRoadGateBlocks381B
    db BANK(JohtoVictoryRoadGateBlocks381B)
JohtoVictoryRoadActiveDescriptor383C::
    db JOHTO_VICTORY_ROAD_LOCAL_ID, JOHTO_DARK_CAVE, 10, 36
    dw JohtoVictoryRoadBlocks383B
    db BANK(JohtoVictoryRoadBlocks383B)

JohtoRoute23ActiveDescriptor383E::
    db JOHTO_ROUTE_23_LOCAL_ID, JOHTO_ROUTE23, 10, 9
    dw JohtoRoute23Blocks383E
    db BANK(JohtoRoute23Blocks383E)
JohtoIndigoPlateauActiveDescriptor384C::
    db JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID, JOHTO_INDIGO_PLATEAU, 9, 7
    dw JohtoIndigoPlateauBlocks384B
    db BANK(JohtoIndigoPlateauBlocks384B)
JohtoWillsRoom384EDescriptor::
    db JOHTO_WILLS_ROOM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 9
    dw JohtoWillsRoom384EBlocks
    db BANK(JohtoWillsRoom384EBlocks)
JohtoKogasRoom384EDescriptor::
    db JOHTO_KOGAS_ROOM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 9
    dw JohtoKogasRoom384EBlocks
    db BANK(JohtoKogasRoom384EBlocks)
JohtoBrunosRoom384EDescriptor::
    db JOHTO_BRUNOS_ROOM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 9
    dw JohtoBrunosRoom384EBlocks
    db BANK(JohtoBrunosRoom384EBlocks)
JohtoKarensRoom384EDescriptor::
    db JOHTO_KARENS_ROOM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 9
    dw JohtoKarensRoom384EBlocks
    db BANK(JohtoKarensRoom384EBlocks)
JohtoLancesRoom384EDescriptor::
    db JOHTO_LANCES_ROOM_LOCAL_ID, JOHTO_CHAMPIONS_ROOM, 5, 12
    dw JohtoLancesRoom384EBlocks
    db BANK(JohtoLancesRoom384EBlocks)
JohtoHallOfFame384EDescriptor::
    db JOHTO_HALL_OF_FAME_LOCAL_ID, JOHTO_HALL_OF_FAME, 5, 7
    dw JohtoHallOfFame384EBlocks
    db BANK(JohtoHallOfFame384EBlocks)
JohtoRoute28385BDescriptor::
    db JOHTO_ROUTE_28_LOCAL_ID, JOHTO_ROUTE23, 20, 9
    dw JohtoRoute28385BBlocks
    db BANK(JohtoRoute28385BBlocks)
JohtoSilverCaveOutside385BDescriptor::
    db JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID, JOHTO_ROUTE23, 20, 18
    dw JohtoSilverCaveOutside385BBlocks
    db BANK(JohtoSilverCaveOutside385BBlocks)
JohtoSilverCavePokecenter1F385BDescriptor::
    db JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID, JOHTO_INDIGO_PLATEAU, 5, 4
    dw JohtoSilverCavePokecenter1F385BBlocks
    db BANK(JohtoSilverCavePokecenter1F385BBlocks)
JohtoRoute28SteelWingHouse385BDescriptor::
    db JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoRoute28SteelWingHouse385BBlocks
    db BANK(JohtoRoute28SteelWingHouse385BBlocks)
JohtoSilverCaveRoom1385BDescriptor::
    db JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID, JOHTO_DARK_CAVE, 10, 18
    dw JohtoSilverCaveRoom1385BBlocks
    db BANK(JohtoSilverCaveRoom1385BBlocks)
JohtoSilverCaveRoom2385BDescriptor::
    db JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID, JOHTO_SILVER_CAVE_NITE, 15, 18
    dw JohtoSilverCaveRoom2385BBlocks
    db BANK(JohtoSilverCaveRoom2385BBlocks)
JohtoSilverCaveRoom3385BDescriptor::
    db JOHTO_SILVER_CAVE_ROOM_3_LOCAL_ID, JOHTO_SILVER_CAVE_DAY, 10, 18
    dw JohtoSilverCaveRoom3385BBlocks
    db BANK(JohtoSilverCaveRoom3385BBlocks)
JohtoSilverCaveItemRooms385BDescriptor::
    db JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID, JOHTO_SILVER_CAVE_NITE, 10, 9
    dw JohtoSilverCaveItemRooms385BBlocks
    db BANK(JohtoSilverCaveItemRooms385BBlocks)
JohtoSproutTower1FRuntimeDescriptor::
    db JOHTO_SPROUT_TOWER_1F_LOCAL_ID, JOHTO_TOWER, 10, 8
    dw JohtoSproutTower1FRuntimeBlocks
    db BANK(JohtoSproutTower1FRuntimeBlocks)
JohtoSproutTower2FRuntimeDescriptor::
    db JOHTO_SPROUT_TOWER_2F_LOCAL_ID, JOHTO_TOWER, 10, 8
    dw JohtoSproutTower2FRuntimeBlocks
    db BANK(JohtoSproutTower2FRuntimeBlocks)
JohtoSproutTower3FRuntimeDescriptor::
    db JOHTO_SPROUT_TOWER_3F_LOCAL_ID, JOHTO_TOWER, 10, 8
    dw JohtoSproutTower3FRuntimeBlocks
    db BANK(JohtoSproutTower3FRuntimeBlocks)
JohtoEcruteakTinTowerEntranceRuntimeDescriptor::
    db JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoEcruteakTinTowerEntranceRuntimeBlocks
    db BANK(JohtoEcruteakTinTowerEntranceRuntimeBlocks)
JohtoEcruteakTinTowerBackEntranceRuntimeDescriptor::
    db JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 4, 4
    dw JohtoEcruteakTinTowerBackEntranceRuntimeBlocks
    db BANK(JohtoEcruteakTinTowerBackEntranceRuntimeBlocks)
JohtoTinTower1FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_1F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower1FRuntimeBlocks
    db BANK(JohtoTinTower1FRuntimeBlocks)
JohtoTinTower2FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_2F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower2FRuntimeBlocks
    db BANK(JohtoTinTower2FRuntimeBlocks)
JohtoTinTower3FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_3F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower3FRuntimeBlocks
    db BANK(JohtoTinTower3FRuntimeBlocks)
JohtoTinTower4FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_4F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower4FRuntimeBlocks
    db BANK(JohtoTinTower4FRuntimeBlocks)
JohtoTinTower5FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_5F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower5FRuntimeBlocks
    db BANK(JohtoTinTower5FRuntimeBlocks)
JohtoTinTower6FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_6F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower6FRuntimeBlocks
    db BANK(JohtoTinTower6FRuntimeBlocks)
JohtoTinTower7FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_7F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower7FRuntimeBlocks
    db BANK(JohtoTinTower7FRuntimeBlocks)
JohtoTinTower8FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_8F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower8FRuntimeBlocks
    db BANK(JohtoTinTower8FRuntimeBlocks)
JohtoTinTower9FRuntimeDescriptor::
    db JOHTO_TIN_TOWER_9F_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTower9FRuntimeBlocks
    db BANK(JohtoTinTower9FRuntimeBlocks)
JohtoTinTowerRoofRuntimeDescriptor::
    db JOHTO_TIN_TOWER_ROOF_LOCAL_ID, JOHTO_TOWER, 10, 9
    dw JohtoTinTowerRoofRuntimeBlocks
    db BANK(JohtoTinTowerRoofRuntimeBlocks)
JohtoOlivineLighthouse1FRuntimeDescriptor::
    db JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID, JOHTO_LIGHTHOUSE, 10, 9
    dw JohtoOlivineLighthouse1FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse1FRuntimeBlocks)
JohtoOlivineLighthouse2FRuntimeDescriptor::
    db JOHTO_OLIVINE_LIGHTHOUSE_2F_LOCAL_ID, JOHTO_LIGHTHOUSE, 10, 9
    dw JohtoOlivineLighthouse2FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse2FRuntimeBlocks)
JohtoOlivineLighthouse3FRuntimeDescriptor::
    db JOHTO_OLIVINE_LIGHTHOUSE_3F_LOCAL_ID, JOHTO_LIGHTHOUSE, 10, 9
    dw JohtoOlivineLighthouse3FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse3FRuntimeBlocks)
JohtoOlivineLighthouse4FRuntimeDescriptor::
    db JOHTO_OLIVINE_LIGHTHOUSE_4F_LOCAL_ID, JOHTO_LIGHTHOUSE, 10, 9
    dw JohtoOlivineLighthouse4FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse4FRuntimeBlocks)
JohtoOlivineLighthouse5FRuntimeDescriptor::
    db JOHTO_OLIVINE_LIGHTHOUSE_5F_LOCAL_ID, JOHTO_LIGHTHOUSE, 10, 9
    dw JohtoOlivineLighthouse5FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse5FRuntimeBlocks)
JohtoOlivineLighthouse6FRuntimeDescriptor::
    db JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID, JOHTO_LIGHTHOUSE, 10, 9
    dw JohtoOlivineLighthouse6FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse6FRuntimeBlocks)
JohtoRuinsOfAlphResearchCenterRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID, JOHTO_ALPH_FACILITY, 4, 4
    dw JohtoRuinsOfAlphResearchCenterRuntimeBlocks
    db BANK(JohtoRuinsOfAlphResearchCenterRuntimeBlocks)
JohtoRuinsOfAlphKabutoChamberRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID, JOHTO_ALPH_PUZZLE_ROOM, 4, 5
    dw JohtoAlphPuzzleBlocks412C
    db BANK(JohtoAlphPuzzleBlocks412C)
JohtoRuinsOfAlphOmanyteChamberRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID, JOHTO_ALPH_PUZZLE_ROOM, 4, 5
    dw JohtoAlphPuzzleBlocks412C
    db BANK(JohtoAlphPuzzleBlocks412C)
JohtoRuinsOfAlphAerodactylChamberRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID, JOHTO_ALPH_PUZZLE_ROOM, 4, 5
    dw JohtoAlphPuzzleBlocks412C
    db BANK(JohtoAlphPuzzleBlocks412C)
JohtoRuinsOfAlphHoOhChamberRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID, JOHTO_ALPH_PUZZLE_ROOM, 4, 5
    dw JohtoAlphPuzzleBlocks412C
    db BANK(JohtoAlphPuzzleBlocks412C)
JohtoRuinsOfAlphInnerChamberRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID, JOHTO_ALPH_RUINS, 10, 14
    dw JohtoRuinsOfAlphInnerChamberRuntimeBlocks
    db BANK(JohtoRuinsOfAlphInnerChamberRuntimeBlocks)
JohtoMahoganyMart1FRuntimeDescriptor::
    db JOHTO_MAHOGANY_MART_1F_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 4, 4
    dw JohtoMahoganyMart1FRuntimeBlocks
    db BANK(JohtoMahoganyMart1FRuntimeBlocks)
JohtoTeamRocketBaseB1FRuntimeDescriptor::
    db JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID, JOHTO_ROCKET_UNDERGROUND, 15, 9
    dw JohtoTeamRocketBaseB1FRuntimeBlocks
    db BANK(JohtoTeamRocketBaseB1FRuntimeBlocks)
JohtoTeamRocketBaseB2FRuntimeDescriptor::
    db JOHTO_TEAM_ROCKET_BASE_B2F_LOCAL_ID, JOHTO_ALPH_FACILITY, 15, 9
    dw JohtoTeamRocketBaseB2FRuntimeBlocks
    db BANK(JohtoTeamRocketBaseB2FRuntimeBlocks)
JohtoTeamRocketBaseB3FRuntimeDescriptor::
    db JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID, JOHTO_ALPH_FACILITY, 15, 9
    dw JohtoTeamRocketBaseB3FRuntimeBlocks
    db BANK(JohtoTeamRocketBaseB3FRuntimeBlocks)
JohtoRadioTower1FRuntimeDescriptor::
    db JOHTO_RADIO_TOWER_1F_LOCAL_ID, JOHTO_RADIO_TOWER, 9, 4
    dw JohtoRadioTower1FRuntimeBlocks
    db BANK(JohtoRadioTower1FRuntimeBlocks)
JohtoRadioTower2FRuntimeDescriptor::
    db JOHTO_RADIO_TOWER_2F_LOCAL_ID, JOHTO_RADIO_TOWER, 9, 4
    dw JohtoRadioTower2FRuntimeBlocks
    db BANK(JohtoRadioTower2FRuntimeBlocks)
JohtoRadioTower3FRuntimeDescriptor::
    db JOHTO_RADIO_TOWER_3F_LOCAL_ID, JOHTO_RADIO_TOWER, 9, 4
    dw JohtoRadioTower3FRuntimeBlocks
    db BANK(JohtoRadioTower3FRuntimeBlocks)
JohtoRadioTower4FRuntimeDescriptor::
    db JOHTO_RADIO_TOWER_4F_LOCAL_ID, JOHTO_RADIO_TOWER, 9, 4
    dw JohtoRadioTower4FRuntimeBlocks
    db BANK(JohtoRadioTower4FRuntimeBlocks)
JohtoRadioTower5FRuntimeDescriptor::
    db JOHTO_RADIO_TOWER_5F_LOCAL_ID, JOHTO_RADIO_TOWER, 9, 4
    dw JohtoRadioTower5FRuntimeBlocks
    db BANK(JohtoRadioTower5FRuntimeBlocks)
JohtoGoldenrodUndergroundRuntimeDescriptor::
    db JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID, JOHTO_GOLDENROD_UNDERGROUND_GATE, 15, 18
    dw JohtoGoldenrodUndergroundRuntimeBlocks
    db BANK(JohtoGoldenrodUndergroundRuntimeBlocks)
JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeDescriptor::
    db JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 15, 18
    dw JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeBlocks
    db BANK(JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeBlocks)
JohtoGoldenrodDeptStoreB1FRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID, JOHTO_ROCKET_UNDERGROUND, 10, 9
    dw JohtoGoldenrodDeptStoreB1FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStoreB1FRuntimeBlocks)
JohtoGoldenrodUndergroundWarehouseRuntimeDescriptor::
    db JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID, JOHTO_ROCKET_UNDERGROUND, 10, 9
    dw JohtoGoldenrodUndergroundWarehouseRuntimeBlocks
    db BANK(JohtoGoldenrodUndergroundWarehouseRuntimeBlocks)
JohtoGoldenrodDeptStore1FRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID, JOHTO_DEPT_STORE, 8, 4
    dw JohtoGoldenrodDeptStore1FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore1FRuntimeBlocks)
JohtoGoldenrodDeptStore2FRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID, JOHTO_DEPT_STORE, 8, 4
    dw JohtoGoldenrodDeptStore2FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore2FRuntimeBlocks)
JohtoGoldenrodDeptStore3FRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_3F_LOCAL_ID, JOHTO_DEPT_STORE, 8, 4
    dw JohtoGoldenrodDeptStore3FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore3FRuntimeBlocks)
JohtoGoldenrodDeptStore4FRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_4F_LOCAL_ID, JOHTO_DEPT_STORE, 8, 4
    dw JohtoGoldenrodDeptStore4FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore4FRuntimeBlocks)
JohtoGoldenrodDeptStore5FRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_5F_LOCAL_ID, JOHTO_DEPT_STORE, 8, 4
    dw JohtoGoldenrodDeptStore5FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore5FRuntimeBlocks)
JohtoGoldenrodDeptStore6FRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID, JOHTO_DEPT_6F_409A, 8, 4
    dw JohtoGoldenrodDeptStore6FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore6FRuntimeBlocks)
JohtoGoldenrodDeptStoreElevatorRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID, JOHTO_DEPT_STORE, 2, 2
    dw JohtoGoldenrodDeptStoreElevatorRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStoreElevatorRuntimeBlocks)
JohtoOlivinePortRuntimeDescriptor::
    db JOHTO_OLIVINE_PORT_LOCAL_ID, JOHTO_PORT, 10, 18
    dw JohtoOlivinePortRuntimeBlocks
    db BANK(JohtoOlivinePortRuntimeBlocks)
JohtoOlivinePortPassageRuntimeDescriptor::
    db JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID, JOHTO_ROCKET_UNDERGROUND, 10, 9
    dw JohtoOlivinePortPassageRuntimeBlocks
    db BANK(JohtoOlivinePortPassageRuntimeBlocks)
JohtoVermilionPortRuntimeDescriptor::
    db JOHTO_VERMILION_PORT_LOCAL_ID, JOHTO_PORT, 10, 18
    dw JohtoVermilionPortRuntimeBlocks
    db BANK(JohtoVermilionPortRuntimeBlocks)
JohtoFastShip1FRuntimeDescriptor::
    db JOHTO_FAST_SHIP_1F_LOCAL_ID, JOHTO_LIGHTHOUSE, 16, 9
    dw JohtoFastShip1FRuntimeBlocks
    db BANK(JohtoFastShip1FRuntimeBlocks)
JohtoFastShipCabins_NNW_NNE_NERuntimeDescriptor::
    db JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID, JOHTO_LIGHTHOUSE, 4, 16
    dw JohtoFastShipCabins_NNW_NNE_NERuntimeBlocks
    db BANK(JohtoFastShipCabins_NNW_NNE_NERuntimeBlocks)
JohtoFastShipCabins_SW_SSW_NWRuntimeDescriptor::
    db JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID, JOHTO_LIGHTHOUSE, 4, 16
    dw JohtoFastShipCabins_SW_SSW_NWRuntimeBlocks
    db BANK(JohtoFastShipCabins_SW_SSW_NWRuntimeBlocks)
JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeDescriptor::
    db JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID, JOHTO_LIGHTHOUSE, 5, 17
    dw JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeBlocks
    db BANK(JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeBlocks)
JohtoFastShipB1FRuntimeDescriptor::
    db JOHTO_FAST_SHIP_B1F_LOCAL_ID, JOHTO_LIGHTHOUSE, 16, 8
    dw JohtoFastShipB1FRuntimeBlocks
    db BANK(JohtoFastShipB1FRuntimeBlocks)
JohtoVermilionPortPassageRuntimeDescriptor::
    db JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID, JOHTO_ROCKET_UNDERGROUND, 10, 9
    dw JohtoVermilionPortPassageRuntimeBlocks
    db BANK(JohtoVermilionPortPassageRuntimeBlocks)
JohtoVioletGymRuntimeDescriptor::
    db JOHTO_VIOLET_GYM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 8
    dw JohtoVioletGymRuntimeBlocks
    db BANK(JohtoVioletGymRuntimeBlocks)
JohtoAzaleaGymRuntimeDescriptor::
    db JOHTO_AZALEA_GYM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 8
    dw JohtoAzaleaGymRuntimeBlocks
    db BANK(JohtoAzaleaGymRuntimeBlocks)
JohtoGoldenrodGymRuntimeDescriptor::
    db JOHTO_GOLDENROD_GYM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 10, 9
    dw JohtoGoldenrodGymRuntimeBlocks
    db BANK(JohtoGoldenrodGymRuntimeBlocks)
JohtoEcruteakGymRuntimeDescriptor::
    db JOHTO_ECRUTEAK_GYM_LOCAL_ID, JOHTO_TOWER, 5, 9
    dw JohtoEcruteakGymRuntimeBlocks
    db BANK(JohtoEcruteakGymRuntimeBlocks)
JohtoCianwoodGymRuntimeDescriptor::
    db JOHTO_CIANWOOD_GYM_LOCAL_ID, JOHTO_TOWER, 5, 9
    dw JohtoCianwoodGymRuntimeBlocks
    db BANK(JohtoCianwoodGymRuntimeBlocks)
JohtoOlivineGymRuntimeDescriptor::
    db JOHTO_OLIVINE_GYM_LOCAL_ID, JOHTO_CHAMPIONS_ROOM, 5, 8
    dw JohtoOlivineGymRuntimeBlocks
    db BANK(JohtoOlivineGymRuntimeBlocks)
JohtoMahoganyGymRuntimeDescriptor::
    db JOHTO_MAHOGANY_GYM_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 9
    dw JohtoMahoganyGymRuntimeBlocks
    db BANK(JohtoMahoganyGymRuntimeBlocks)
JohtoBlackthornGym1FRuntimeDescriptor::
    db JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 9
    dw JohtoBlackthornGym1FRuntimeBlocks
    db BANK(JohtoBlackthornGym1FRuntimeBlocks)
JohtoBlackthornGym2FRuntimeDescriptor::
    db JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID, JOHTO_ELITE_FOUR_ROOM, 5, 9
    dw JohtoBlackthornGym2FRuntimeBlocks
    db BANK(JohtoBlackthornGym2FRuntimeBlocks)
JohtoElmsLabRuntimeDescriptor::
    db JOHTO_ELMS_LAB_LOCAL_ID, JOHTO_NEW_BARK_LAB, 5, 6
    dw JohtoElmsLabRuntimeBlocks
    db BANK(JohtoElmsLabRuntimeBlocks)
JohtoPlayersHouse1FRuntimeDescriptor::
    db JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID, JOHTO_PLAYERS_HOUSE, 5, 4
    dw JohtoPlayersHouse1FRuntimeBlocks
    db BANK(JohtoPlayersHouse1FRuntimeBlocks)
JohtoPlayersHouse2FRuntimeDescriptor::
    db JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID, JOHTO_PLAYERS_ROOM, 4, 3
    dw JohtoPlayersHouse2FRuntimeBlocks
    db BANK(JohtoPlayersHouse2FRuntimeBlocks)
JohtoPlayersNeighborsHouseRuntimeDescriptor::
    db JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoPlayersNeighborsHouseRuntimeBlocks
    db BANK(JohtoPlayersNeighborsHouseRuntimeBlocks)
JohtoElmsHouseRuntimeDescriptor::
    db JOHTO_ELMS_HOUSE_LOCAL_ID, JOHTO_PLAYERS_HOUSE, 4, 4
    dw JohtoElmsHouseRuntimeBlocks
    db BANK(JohtoElmsHouseRuntimeBlocks)
JohtoCherrygroveMartRuntimeDescriptor::
    db JOHTO_CHERRYGROVE_MART_LOCAL_ID, JOHTO_DEPT_STORE, 6, 4
    dw JohtoCherrygroveMartRuntimeBlocks
    db BANK(JohtoCherrygroveMartRuntimeBlocks)
JohtoCherrygroveGymSpeechHouseRuntimeDescriptor::
    db JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoCherrygroveGymSpeechHouseRuntimeBlocks
    db BANK(JohtoCherrygroveGymSpeechHouseRuntimeBlocks)
JohtoCherrygroveEvolutionSpeechHouseRuntimeDescriptor::
    db JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoCherrygroveEvolutionSpeechHouseRuntimeBlocks
    db BANK(JohtoCherrygroveEvolutionSpeechHouseRuntimeBlocks)
JohtoRoute30BerryHouseRuntimeDescriptor::
    db JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoRoute30BerryHouseRuntimeBlocks
    db BANK(JohtoRoute30BerryHouseRuntimeBlocks)
JohtoMrPokemonsHouseRuntimeDescriptor::
    db JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID, JOHTO_ALPH_FACILITY, 4, 4
    dw JohtoMrPokemonsHouseRuntimeBlocks
    db BANK(JohtoMrPokemonsHouseRuntimeBlocks)
JohtoVioletMartRuntimeDescriptor::
    db JOHTO_VIOLET_MART_LOCAL_ID, JOHTO_DEPT_STORE, 6, 4
    dw JohtoVioletMartRuntimeBlocks
    db BANK(JohtoVioletMartRuntimeBlocks)
JohtoEarlsPokemonAcademyRuntimeDescriptor::
    db JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID, JOHTO_NEW_BARK_LAB, 4, 8
    dw JohtoEarlsPokemonAcademyRuntimeBlocks
    db BANK(JohtoEarlsPokemonAcademyRuntimeBlocks)
JohtoVioletNicknameSpeechHouseRuntimeDescriptor::
    db JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 4, 4
    dw JohtoVioletNicknameSpeechHouseRuntimeBlocks
    db BANK(JohtoVioletNicknameSpeechHouseRuntimeBlocks)
JohtoVioletKylesHouseRuntimeDescriptor::
    db JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 4, 4
    dw JohtoVioletKylesHouseRuntimeBlocks
    db BANK(JohtoVioletKylesHouseRuntimeBlocks)
JohtoCharcoalKilnRuntimeDescriptor::
    db JOHTO_CHARCOAL_KILN_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoCharcoalKilnRuntimeBlocks
    db BANK(JohtoCharcoalKilnRuntimeBlocks)
JohtoAzaleaMartRuntimeDescriptor::
    db JOHTO_AZALEA_MART_LOCAL_ID, JOHTO_DEPT_STORE, 6, 4
    dw JohtoAzaleaMartRuntimeBlocks
    db BANK(JohtoAzaleaMartRuntimeBlocks)
JohtoKurtsHouseRuntimeDescriptor::
    db JOHTO_KURTS_HOUSE_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 8, 4
    dw JohtoKurtsHouseRuntimeBlocks
    db BANK(JohtoKurtsHouseRuntimeBlocks)
JohtoGoldenrodBikeShopRuntimeDescriptor::
    db JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID, JOHTO_CHAMPIONS_ROOM, 4, 4
    dw JohtoGoldenrodBikeShopRuntimeBlocks
    db BANK(JohtoGoldenrodBikeShopRuntimeBlocks)
JohtoGoldenrodHappinessRaterRuntimeDescriptor::
    db JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoGoldenrodHappinessRaterRuntimeBlocks
    db BANK(JohtoGoldenrodHappinessRaterRuntimeBlocks)
JohtoBillsFamilysHouseRuntimeDescriptor::
    db JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoBillsFamilysHouseRuntimeBlocks
    db BANK(JohtoBillsFamilysHouseRuntimeBlocks)
JohtoGoldenrodMagnetTrainStationRuntimeDescriptor::
    db JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID, JOHTO_MAGNET_STATION, 10, 9
    dw JohtoGoldenrodMagnetTrainStationRuntimeBlocks
    db BANK(JohtoGoldenrodMagnetTrainStationRuntimeBlocks)
JohtoGoldenrodFlowerShopRuntimeDescriptor::
    db JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoGoldenrodFlowerShopRuntimeBlocks
    db BANK(JohtoGoldenrodFlowerShopRuntimeBlocks)
JohtoGoldenrodPPSpeechHouseRuntimeDescriptor::
    db JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoGoldenrodPPSpeechHouseRuntimeBlocks
    db BANK(JohtoGoldenrodPPSpeechHouseRuntimeBlocks)
JohtoGoldenrodNameRaterRuntimeDescriptor::
    db JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoGoldenrodNameRaterRuntimeBlocks
    db BANK(JohtoGoldenrodNameRaterRuntimeBlocks)
JohtoGoldenrodGameCornerRuntimeDescriptor::
    db JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID, JOHTO_GAME_CORNER, 10, 7
    dw JohtoGoldenrodGameCornerRuntimeBlocks
    db BANK(JohtoGoldenrodGameCornerRuntimeBlocks)
JohtoDayCareRuntimeDescriptor::
    db JOHTO_DAY_CARE_LOCAL_ID, JOHTO_SILVER_HOUSE, 5, 4
    dw JohtoDayCareRuntimeBlocks
    db BANK(JohtoDayCareRuntimeBlocks)
JohtoEcruteakLugiaSpeechHouseRuntimeDescriptor::
    db JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 4, 4
    dw JohtoEcruteakLugiaSpeechHouseRuntimeBlocks
    db BANK(JohtoEcruteakLugiaSpeechHouseRuntimeBlocks)
JohtoDanceTheaterRuntimeDescriptor::
    db JOHTO_DANCE_THEATER_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 6, 7
    dw JohtoDanceTheaterRuntimeBlocks
    db BANK(JohtoDanceTheaterRuntimeBlocks)
JohtoEcruteakMartRuntimeDescriptor::
    db JOHTO_ECRUTEAK_MART_LOCAL_ID, JOHTO_DEPT_STORE, 6, 4
    dw JohtoEcruteakMartRuntimeBlocks
    db BANK(JohtoEcruteakMartRuntimeBlocks)
JohtoEcruteakItemfinderHouseRuntimeDescriptor::
    db JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 4, 4
    dw JohtoEcruteakItemfinderHouseRuntimeBlocks
    db BANK(JohtoEcruteakItemfinderHouseRuntimeBlocks)
JohtoOlivineTimsHouseRuntimeDescriptor::
    db JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoOlivineTimsHouseRuntimeBlocks
    db BANK(JohtoOlivineTimsHouseRuntimeBlocks)
JohtoOlivineHouseBetaRuntimeDescriptor::
    db JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoOlivineHouseBetaRuntimeBlocks
    db BANK(JohtoOlivineHouseBetaRuntimeBlocks)
JohtoOlivinePunishmentSpeechHouseRuntimeDescriptor::
    db JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoOlivinePunishmentSpeechHouseRuntimeBlocks
    db BANK(JohtoOlivinePunishmentSpeechHouseRuntimeBlocks)
JohtoOlivineGoodRodHouseRuntimeDescriptor::
    db JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoOlivineGoodRodHouseRuntimeBlocks
    db BANK(JohtoOlivineGoodRodHouseRuntimeBlocks)
JohtoOlivineCafeRuntimeDescriptor::
    db JOHTO_OLIVINE_CAFE_LOCAL_ID, JOHTO_GAME_CORNER, 4, 4
    dw JohtoOlivineCafeRuntimeBlocks
    db BANK(JohtoOlivineCafeRuntimeBlocks)
JohtoOlivineMartRuntimeDescriptor::
    db JOHTO_OLIVINE_MART_LOCAL_ID, JOHTO_DEPT_STORE, 6, 4
    dw JohtoOlivineMartRuntimeBlocks
    db BANK(JohtoOlivineMartRuntimeBlocks)
JohtoRoute39BarnRuntimeDescriptor::
    db JOHTO_ROUTE_39_BARN_LOCAL_ID, JOHTO_TRADITIONAL_HOUSE, 4, 4
    dw JohtoRoute39BarnRuntimeBlocks
    db BANK(JohtoRoute39BarnRuntimeBlocks)
JohtoRoute39FarmhouseRuntimeDescriptor::
    db JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoRoute39FarmhouseRuntimeBlocks
    db BANK(JohtoRoute39FarmhouseRuntimeBlocks)
JohtoManiasHouseRuntimeDescriptor::
    db JOHTO_MANIAS_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoManiasHouseRuntimeBlocks
    db BANK(JohtoManiasHouseRuntimeBlocks)
JohtoCianwoodPharmacyRuntimeDescriptor::
    db JOHTO_CIANWOOD_PHARMACY_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoCianwoodPharmacyRuntimeBlocks
    db BANK(JohtoCianwoodPharmacyRuntimeBlocks)
JohtoCianwoodPhotoStudioRuntimeDescriptor::
    db JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoCianwoodPhotoStudioRuntimeBlocks
    db BANK(JohtoCianwoodPhotoStudioRuntimeBlocks)
JohtoCianwoodLugiaSpeechHouseRuntimeDescriptor::
    db JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoCianwoodLugiaSpeechHouseRuntimeBlocks
    db BANK(JohtoCianwoodLugiaSpeechHouseRuntimeBlocks)
JohtoMahoganyRedGyaradosSpeechHouseRuntimeDescriptor::
    db JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoMahoganyRedGyaradosSpeechHouseRuntimeBlocks
    db BANK(JohtoMahoganyRedGyaradosSpeechHouseRuntimeBlocks)
JohtoLakeOfRageHiddenPowerHouseRuntimeDescriptor::
    db JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoLakeOfRageHiddenPowerHouseRuntimeBlocks
    db BANK(JohtoLakeOfRageHiddenPowerHouseRuntimeBlocks)
JohtoLakeOfRageMagikarpHouseRuntimeDescriptor::
    db JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoLakeOfRageMagikarpHouseRuntimeBlocks
    db BANK(JohtoLakeOfRageMagikarpHouseRuntimeBlocks)
JohtoBlackthornDragonSpeechHouseRuntimeDescriptor::
    db JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoBlackthornDragonSpeechHouseRuntimeBlocks
    db BANK(JohtoBlackthornDragonSpeechHouseRuntimeBlocks)
JohtoBlackthornEmysHouseRuntimeDescriptor::
    db JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoBlackthornEmysHouseRuntimeBlocks
    db BANK(JohtoBlackthornEmysHouseRuntimeBlocks)
JohtoBlackthornMartRuntimeDescriptor::
    db JOHTO_BLACKTHORN_MART_LOCAL_ID, JOHTO_DEPT_STORE, 6, 4
    dw JohtoBlackthornMartRuntimeBlocks
    db BANK(JohtoBlackthornMartRuntimeBlocks)
JohtoMoveDeletersHouseRuntimeDescriptor::
    db JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoMoveDeletersHouseRuntimeBlocks
    db BANK(JohtoMoveDeletersHouseRuntimeBlocks)
JohtoParkContestDescriptor::
    db JOHTO_NATIONAL_PARK_BUG_CONTEST_LOCAL_ID, JOHTO_PARK, JOHTO_NATIONAL_PARK_WIDTH, JOHTO_NATIONAL_PARK_HEIGHT
    dw JohtoParkBlocks
    db BANK(JohtoParkBlocks)
JohtoGoldenrodDeptStoreRoofRuntimeDescriptor::
    db JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID, JOHTO_DEPT_ROOF_409A, 8, 4
    dw JohtoGoldenrodDeptStoreRoofRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStoreRoofRuntimeBlocks)
JohtoPokeSeersHouseRuntimeDescriptor::
    db JOHTO_POKE_SEERS_HOUSE_LOCAL_ID, JOHTO_SILVER_HOUSE, 4, 4
    dw JohtoPokeSeersHouseRuntimeBlocks
    db BANK(JohtoPokeSeersHouseRuntimeBlocks)
JohtoRoute40BattleTowerGateRuntimeDescriptor::
    db JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, JOHTO_GATE, 5, 4
    dw JohtoRoute40BattleTowerGateRuntimeBlocks
    db BANK(JohtoRoute40BattleTowerGateRuntimeBlocks)
JohtoBattleTowerOutsideRuntimeDescriptor::
    db JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, JOHTO_BATTLE_TOWER_OUTSIDE, 10, 14
    dw JohtoBattleTowerOutsideRuntimeBlocks
    db BANK(JohtoBattleTowerOutsideRuntimeBlocks)
JohtoBattleTower1FRuntimeDescriptor::
    db JOHTO_BATTLE_TOWER_1F_LOCAL_ID, JOHTO_BATTLE_TOWER_LOBBY, 8, 5
    dw JohtoBattleTower1FRuntimeBlocks
    db BANK(JohtoBattleTower1FRuntimeBlocks)
JohtoBattleTowerElevatorRuntimeDescriptor::
    db JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, JOHTO_BATTLE_TOWER_LOBBY, 2, 2
    dw JohtoBattleTowerElevatorRuntimeBlocks
    db BANK(JohtoBattleTowerElevatorRuntimeBlocks)
JohtoBattleTowerHallwayRuntimeDescriptor::
    db JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, JOHTO_BATTLE_TOWER_LOBBY, 11, 2
    dw JohtoBattleTowerHallwayRuntimeBlocks
    db BANK(JohtoBattleTowerHallwayRuntimeBlocks)
JohtoBattleTowerBattleRoomRuntimeDescriptor::
    db JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, JOHTO_BATTLE_TOWER_LOBBY, 4, 4
    dw JohtoBattleTowerBattleRoomRuntimeBlocks
    db BANK(JohtoBattleTowerBattleRoomRuntimeBlocks)
JohtoRuinsOfAlphKabutoItemRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID, JOHTO_ALPH_ITEM_ROOM, 4, 5
    dw JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks)
JohtoRuinsOfAlphKabutoWordRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_KABUTO_WORD_ROOM_LOCAL_ID, JOHTO_ALPH_KABUTO_WORD_ROOM, 10, 7
    dw JohtoRuinsOfAlphKabutoWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphKabutoWordRoomRuntimeBlocks)
JohtoRuinsOfAlphOmanyteItemRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_OMANYTE_ITEM_ROOM_LOCAL_ID, JOHTO_ALPH_ITEM_ROOM, 4, 5
    dw JohtoRuinsOfAlphOmanyteItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphOmanyteItemRoomRuntimeBlocks)
JohtoRuinsOfAlphOmanyteWordRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_OMANYTE_WORD_ROOM_LOCAL_ID, JOHTO_ALPH_OMANYTE_WORD_ROOM, 10, 8
    dw JohtoRuinsOfAlphOmanyteWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphOmanyteWordRoomRuntimeBlocks)
JohtoRuinsOfAlphAerodactylItemRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_AERODACTYL_ITEM_ROOM_LOCAL_ID, JOHTO_ALPH_ITEM_ROOM, 4, 5
    dw JohtoRuinsOfAlphAerodactylItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphAerodactylItemRoomRuntimeBlocks)
JohtoRuinsOfAlphAerodactylWordRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_AERODACTYL_WORD_ROOM_LOCAL_ID, JOHTO_ALPH_AERODACTYL_WORD_ROOM, 10, 7
    dw JohtoRuinsOfAlphAerodactylWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphAerodactylWordRoomRuntimeBlocks)
JohtoRuinsOfAlphHoOhItemRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_HO_OH_ITEM_ROOM_LOCAL_ID, JOHTO_ALPH_ITEM_ROOM, 4, 5
    dw JohtoRuinsOfAlphHoOhItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphHoOhItemRoomRuntimeBlocks)
JohtoRuinsOfAlphHoOhWordRoomRuntimeDescriptor::
    db JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID, JOHTO_ALPH_HO_OH_WORD_ROOM, 10, 12
    dw JohtoRuinsOfAlphHoOhWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphHoOhWordRoomRuntimeBlocks)
JohtoPokecenter2FRuntimeDescriptor::
    db JOHTO_POKECENTER_2F_LOCAL_ID, JOHTO_INDIGO_PLATEAU, 8, 4
    dw JohtoPokecenter2FRuntimeBlocks
    db BANK(JohtoPokecenter2FRuntimeBlocks)
JohtoTradeCenterRuntimeDescriptor::
    db JOHTO_TRADE_CENTER_LOCAL_ID, JOHTO_CENTER_LINK_ROOM, 5, 4
    dw JohtoTradeCenterRuntimeBlocks
    db BANK(JohtoTradeCenterRuntimeBlocks)
JohtoColosseumRuntimeDescriptor::
    db JOHTO_COLOSSEUM_LOCAL_ID, JOHTO_CENTER_LINK_ROOM, 5, 4
    dw JohtoColosseumRuntimeBlocks
    db BANK(JohtoColosseumRuntimeBlocks)
JohtoTimeCapsuleRuntimeDescriptor::
    db JOHTO_TIME_CAPSULE_LOCAL_ID, JOHTO_CENTER_LINK_ROOM, 5, 4
    dw JohtoTimeCapsuleRuntimeBlocks
    db BANK(JohtoTimeCapsuleRuntimeBlocks)
JohtoPilotRuntimeResourceDescriptorsEnd::
ASSERT JohtoPilotRuntimeResourceDescriptorsEnd - JohtoPilotRuntimeResourceDescriptors == NUM_JOHTO_ACTIVE_MAPS * JOHTO_PILOT_RUNTIME_RECORD_SIZE

; Read-only descriptor selector. Input E=stable physical Johto local ID.
; Success: D=ROM bank, HL=descriptor in D; failure: D=0/HL=0.
; A/flags are not outputs through callab; this does NOT activate a map.
JohtoPilotGetRuntimeResourceDescriptor::
    ld a, e
    cp JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    jr c, .old412B
    cp JOHTO_TIME_CAPSULE_LOCAL_ID + 1
    jr nc, .old412B
    sub JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    push bc
    ld c, a
    add a, a
    add a, a
    add a, a
    sub c ; seven bytes per record
    ld l, a
    ld h, 0
    ld bc, JohtoRuinsOfAlphKabutoItemRoomRuntimeDescriptor
    add hl, bc
    pop bc
    ld d, BANK(JohtoRuinsOfAlphKabutoItemRoomRuntimeDescriptor)
    ret
.old412B
    cp JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID
    jp z, .towerGate410C
    cp JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID
    jp z, .towerOutside410C
    cp JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    jp z, .towerLobby410C
    cp JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID
    jp z, .towerElevator411A
    cp JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID
    jp z, .towerHallway411A
    cp JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID
    jp z, .towerBattleRoom411A
    cp JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID
    jp z, .goldenrod141401A
    cp JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID
    jp z, .goldenrod142401A
    cp JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID
    jp z, .goldenrod143401A
    cp JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID
    jp z, .goldenrod144401A
    cp JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID
    jp z, .goldenrod145401A
    cp JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID
    jp z, .goldenrod147401A
    cp JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID
    jp z, .goldenrod148401A
    cp JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID
    jp z, .goldenrod156401A
    cp JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .ecruteak161402A
    cp JOHTO_DANCE_THEATER_LOCAL_ID
    jp z, .ecruteak162402A
    cp JOHTO_ECRUTEAK_MART_LOCAL_ID
    jp z, .ecruteak163402A
    cp JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID
    jp z, .ecruteak165402A
    cp JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID
    jp z, .olivine32403A
    cp JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID
    jp z, .olivine33403A
    cp JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID
    jp z, .olivine34403A
    cp JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID
    jp z, .olivine35403A
    cp JOHTO_OLIVINE_CAFE_LOCAL_ID
    jp z, .olivine36403A
    cp JOHTO_OLIVINE_MART_LOCAL_ID
    jp z, .olivine37403A
    cp JOHTO_ROUTE_39_BARN_LOCAL_ID
    jp z, .olivine38403A
    cp JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID
    jp z, .olivine39403A
    cp JOHTO_MANIAS_HOUSE_LOCAL_ID
    jp z, .cianwood40404A
    cp JOHTO_CIANWOOD_PHARMACY_LOCAL_ID
    jp z, .cianwood43404A
    cp JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID
    jp z, .cianwood44404A
    cp JOHTO_POKE_SEERS_HOUSE_LOCAL_ID
    jp z, .seer409C
    cp JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .cianwood45404A
    cp JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID
    jp z, .mahogany75405A
    cp JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID
    jp z, .mahogany78405A
    cp JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID
    jp z, .mahogany79405A
    cp JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID
    jp z, .blackthorn82406A
    cp JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID
    jp z, .blackthorn83406A
    cp JOHTO_BLACKTHORN_MART_LOCAL_ID
    jp z, .blackthorn84406A
    cp JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID
    jp z, .blackthorn86406A
    cp JOHTO_DAY_CARE_LOCAL_ID
    jp z, .goldenrod157401A
    cp JOHTO_CHARCOAL_KILN_LOCAL_ID
    jp z, .azalea136400A
    cp JOHTO_AZALEA_MART_LOCAL_ID
    jp z, .azalea137400A
    cp JOHTO_KURTS_HOUSE_LOCAL_ID
    jp z, .azalea138400A
    cp JOHTO_VIOLET_MART_LOCAL_ID
    jp z, .violet129399A
    cp JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID
    jp z, .violet131399A
    cp JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID
    jp z, .violet132399A
    cp JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID
    jp z, .violet134399A
    cp JOHTO_CHERRYGROVE_MART_LOCAL_ID
    jp z, .cherry122398A
    cp JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID
    jp z, .cherry124398A
    cp JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID
    jp z, .cherry126398A
    cp JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID
    jp z, .cherry127398A
    cp JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID
    jp z, .cherry128398A
    cp JOHTO_ELMS_LAB_LOCAL_ID
    jp z, .newBark117397A
    cp JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID
    jp z, .newBark118397A
    cp JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID
    jp z, .newBark119397A
    cp JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID
    jp z, .newBark120397A
    cp JOHTO_ELMS_HOUSE_LOCAL_ID
    jp z, .newBark121397A
    cp JOHTO_VIOLET_GYM_LOCAL_ID
    jp z, .gym130396A
    cp JOHTO_AZALEA_GYM_LOCAL_ID
    jp z, .gym139396A
    cp JOHTO_GOLDENROD_GYM_LOCAL_ID
    jp z, .gym140396A
    cp JOHTO_ECRUTEAK_GYM_LOCAL_ID
    jp z, .gym164396A
    cp JOHTO_CIANWOOD_GYM_LOCAL_ID
    jp z, .gym41396A
    cp JOHTO_OLIVINE_GYM_LOCAL_ID
    jp z, .gym31396A
    cp JOHTO_MAHOGANY_GYM_LOCAL_ID
    jp z, .gym76396A
    cp JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID
    jp z, .gym80396A
    cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
    jp z, .gym81396A
    cp JOHTO_OLIVINE_PORT_LOCAL_ID
    jp z, .ship60395A
    cp JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID
    jp z, .ship61395A
    cp JOHTO_VERMILION_PORT_LOCAL_ID
    jp z, .ship207395A
    cp JOHTO_FAST_SHIP_1F_LOCAL_ID
    jp z, .ship208395A
    cp JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID
    jp z, .ship209395A
    cp JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID
    jp z, .ship210395A
    cp JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID
    jp z, .ship211395A
    cp JOHTO_FAST_SHIP_B1F_LOCAL_ID
    jp z, .ship212395A
    cp JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID
    jp z, .ship213395A
    cp JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID
    jp z, .deptRoof409A
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jr c, .notDept394A
    cp JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID + 1
    jp c, .dept394A
.notDept394A
    cp JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID
    jp z, .underground186393A
    cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID
    jp z, .underground187393A
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    jp z, .underground188393A
    cp JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID
    jp z, .underground189393A
    cp JOHTO_RADIO_TOWER_1F_LOCAL_ID
    jp z, .radio179392A
    cp JOHTO_RADIO_TOWER_2F_LOCAL_ID
    jp z, .radio180392A
    cp JOHTO_RADIO_TOWER_3F_LOCAL_ID
    jp z, .radio181392A
    cp JOHTO_RADIO_TOWER_4F_LOCAL_ID
    jp z, .radio182392A
    cp JOHTO_RADIO_TOWER_5F_LOCAL_ID
    jp z, .radio183392A
    cp JOHTO_MAHOGANY_MART_1F_LOCAL_ID
    jp z, .rocket87391A
    cp JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID
    jp z, .rocket88391A
    cp JOHTO_TEAM_ROCKET_BASE_B2F_LOCAL_ID
    jp z, .rocket89391A
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID
    jp z, .rocket90391A
    cp JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID
    jp z, .alph108390A
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jp z, .alph109390A
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID
    jp z, .alph110390A
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID
    jp z, .alph111390A
    cp JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID
    jp z, .alph112390A
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID
    jp z, .alph113390A
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    jp z, .lighthouse1389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_2F_LOCAL_ID
    jp z, .lighthouse2389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_3F_LOCAL_ID
    jp z, .lighthouse3389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_4F_LOCAL_ID
    jp z, .lighthouse4389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_5F_LOCAL_ID
    jp z, .lighthouse5389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID
    jp z, .lighthouse6389A
    cp JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID
    jp z, .tin0388A
    cp JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID
    jp z, .tin1388A
    cp JOHTO_TIN_TOWER_1F_LOCAL_ID
    jp z, .tin2388A
    cp JOHTO_TIN_TOWER_2F_LOCAL_ID
    jp z, .tin3388A
    cp JOHTO_TIN_TOWER_3F_LOCAL_ID
    jp z, .tin4388A
    cp JOHTO_TIN_TOWER_4F_LOCAL_ID
    jp z, .tin5388A
    cp JOHTO_TIN_TOWER_5F_LOCAL_ID
    jp z, .tin6388A
    cp JOHTO_TIN_TOWER_6F_LOCAL_ID
    jp z, .tin7388A
    cp JOHTO_TIN_TOWER_7F_LOCAL_ID
    jp z, .tin8388A
    cp JOHTO_TIN_TOWER_8F_LOCAL_ID
    jp z, .tin9388A
    cp JOHTO_TIN_TOWER_9F_LOCAL_ID
    jp z, .tin10388A
    cp JOHTO_TIN_TOWER_ROOF_LOCAL_ID
    jp z, .tin11388A
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    jp z, .sprout0387A
    cp JOHTO_SPROUT_TOWER_2F_LOCAL_ID
    jp z, .sprout1387A
    cp JOHTO_SPROUT_TOWER_3F_LOCAL_ID
    jp z, .sprout2387A
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID
    jp z, .silver7385B
    cp JOHTO_SILVER_CAVE_ROOM_3_LOCAL_ID
    jp z, .silver6385B
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jp z, .silver5385B
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jp z, .silver4385B
    cp JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID
    jp z, .silver3385B
    cp JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID
    jp z, .silver2385B
    cp JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    jp z, .silver1385B
    cp JOHTO_ROUTE_28_LOCAL_ID
    jp z, .silver0385B
    cp JOHTO_WILLS_ROOM_LOCAL_ID
    jp z, .league95
    cp JOHTO_KOGAS_ROOM_LOCAL_ID
    jp z, .league96
    cp JOHTO_BRUNOS_ROOM_LOCAL_ID
    jp z, .league97
    cp JOHTO_KARENS_ROOM_LOCAL_ID
    jp z, .league98
    cp JOHTO_LANCES_ROOM_LOCAL_ID
    jp z, .league99
    cp JOHTO_HALL_OF_FAME_LOCAL_ID
    jp z, .league100
    cp JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID
    jp z, .indigo384C
    cp JOHTO_ROUTE_23_LOCAL_ID
    jp z, .route23383E
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    jp z, .victoryRoad383C
    cp JOHTO_ROUTE_26_LOCAL_ID
    jp z, .route26Active0381E
    cp JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID
    jp z, .route26Active1381E
    cp JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID
    jp z, .route26Active2381E
    cp JOHTO_VICTORY_ROAD_GATE_LOCAL_ID
    jp z, .route26Active3381E
    cp JOHTO_ROUTE_27_LOCAL_ID
    jp z, .route27Family0380D
    cp JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID
    jp z, .route27Family1380D
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, .route27Family2380D
    cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
    jp z, .dragonDen0379B
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jp z, .dragonDen1379B
    cp JOHTO_DRAGON_SHRINE_LOCAL_ID
    jp z, .dragonShrine379C
    cp JOHTO_NEW_BARK_LOCAL_ID
    jp z, .newBark
    cp JOHTO_ROUTE_29_LOCAL_ID
    jp z, .route29
    cp JOHTO_CHERRYGROVE_LOCAL_ID
    jp z, .cherrygrove
    cp JOHTO_ROUTE_30_LOCAL_ID
    jp z, .route30
    cp JOHTO_ROUTE_31_LOCAL_ID
    jp z, .route31
    cp JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID
    jp z, .guideHouse
    cp JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID
    jp z, .sharedPokecenter
    cp JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID
    jp z, .route32Pokecenter
    cp JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID
    jp z, .azaleaPokecenter
    cp JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID
    jp z, .violetPokecenter
    cp JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID
    jp z, .goldenrodPokecenter
    cp JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID
    jp z, .ecruteakPokecenter
    cp JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID
    jp z, .olivinePokecenter
    cp JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID
    jp z, .cianwoodPokecenter
    cp JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID
    jp z, .mahoganyPokecenter
    cp JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID
    jp z, .blackthornPokecenter
    cp JOHTO_VIOLET_CITY_LOCAL_ID
    jp z, .violet
    cp JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID
    jp z, .gate
    cp JOHTO_ROUTE_32_LOCAL_ID
    jp z, .route32
    cp JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID
    jp z, .alphGate
    cp JOHTO_RUINS_OF_ALPH_LOCAL_ID
    jp z, .alphOutside
    cp JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID
    jp z, .alphNorthGate
    cp JOHTO_ROUTE_36_LOCAL_ID
    jp z, .route36
    cp JOHTO_UNION_CAVE_1F_LOCAL_ID
    jp z, .unionCave
    cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
    jp z, .unionCaveB1F
    cp JOHTO_UNION_CAVE_B2F_LOCAL_ID
    jp z, .unionCaveB2F
    cp JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID
    jp z, .slowpokeWellB1F
    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID
    jp z, .slowpokeWellB2F
    cp JOHTO_BURNED_TOWER_1F_LOCAL_ID
    jp z, .burnedTower1F
    cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID
    jp z, .burnedTowerB1F
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jp z, .darkCaveBlackthorn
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
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jp z, .darkCave
    cp JOHTO_ROUTE_33_LOCAL_ID
    jp z, .route33
    cp JOHTO_AZALEA_TOWN_LOCAL_ID
    jp z, .southAzaleaTown
    cp JOHTO_ILEX_AZALEA_GATE_LOCAL_ID
    jp z, .southIlexForestAzaleaGate
    cp JOHTO_ILEX_FOREST_LOCAL_ID
    jp z, .southIlexForest
    cp JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID
    jp z, .southRoute34IlexForestGate
    cp JOHTO_ROUTE_34_LOCAL_ID
    jp z, .southRoute34
    cp JOHTO_GOLDENROD_CITY_LOCAL_ID
    jp z, .southGoldenrodCity
    cp JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID
    jp z, .route35GoldenrodGate
    cp JOHTO_ROUTE_35_LOCAL_ID
    jp z, .route35
    cp JOHTO_ROUTE_37_LOCAL_ID
    jp z, .route37
    cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
    jp z, .ecruteak
    cp JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID
    jp z, .route38Gate
    cp JOHTO_ROUTE_38_LOCAL_ID
    jp z, .route38
    cp JOHTO_ROUTE_39_LOCAL_ID
    jp z, .route39
    cp JOHTO_OLIVINE_CITY_LOCAL_ID
    jp z, .olivine
    cp JOHTO_ROUTE_40_LOCAL_ID
    jp z, .route40
    cp JOHTO_ROUTE_41_LOCAL_ID
    jp z, .route41
    cp JOHTO_CIANWOOD_CITY_LOCAL_ID
    jp z, .cianwood
    cp JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID
    jp z, .route42Gate
    cp JOHTO_ROUTE_42_LOCAL_ID
    jp z, .route42
    cp JOHTO_MAHOGANY_TOWN_LOCAL_ID
    jp z, .mahogany
    cp JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID
    jp z, .mahoganyNorthGate
    cp JOHTO_ROUTE_43_LOCAL_ID
    jp z, .route43
    cp JOHTO_ROUTE_43_GATE_LOCAL_ID
    jp z, .route43Gate
    cp JOHTO_LAKE_OF_RAGE_LOCAL_ID
    jp z, .lakeOfRage
    cp JOHTO_ROUTE_44_LOCAL_ID
    jp z, .route44
    cp JOHTO_BLACKTHORN_CITY_LOCAL_ID
    jp z, .blackthorn
    cp JOHTO_ROUTE_45_LOCAL_ID
    jp z, .route45
    cp JOHTO_ROUTE_46_LOCAL_ID
    jp z, .route46
    cp JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID
    jp z, .route2946Gate
    cp JOHTO_NATIONAL_PARK_BUG_CONTEST_LOCAL_ID
    jp z, .parkContest407A
    cp JOHTO_NATIONAL_PARK_LOCAL_ID
    jp z, .park
    cp JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID
    jp z, .parkSouthGate
    cp JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID
    jp z, .parkEastGate
    ld d, 0
    ld hl, 0
    ret
.alphNorthGate
    ld hl, JohtoPilotAlphNorthGateRuntimeDescriptor
    jp .valid
.unionCave
    ld hl, JohtoUnionCave1FRuntimeDescriptor
    jp .valid
.unionCaveB1F
    ld hl, JohtoUnionCaveB1FRuntimeDescriptor
    jp .valid
.unionCaveB2F
    ld hl, JohtoUnionCaveB2FRuntimeDescriptor
    jp .valid
.slowpokeWellB1F
    ld hl, JohtoSlowpokeWellB1FRuntimeDescriptor
    jp .valid
.slowpokeWellB2F
    ld hl, JohtoSlowpokeWellB2FRuntimeDescriptor
    jp .valid
.burnedTower1F
    ld hl, JohtoBurnedTower1FRuntimeDescriptor
    jp .valid
.burnedTowerB1F
    ld hl, JohtoBurnedTowerB1FRuntimeDescriptor
    jp .valid
.darkCave
    ld hl, JohtoDarkCaveRuntimeDescriptor
    jp .valid
.darkCaveBlackthorn
    ld hl, JohtoDarkCaveBlackthornRuntimeDescriptor
    jp .valid
.icePath1F
    ld hl, JohtoIcePath1FRuntimeDescriptor
    jp .valid
.icePathB1F
    ld hl, JohtoIcePathB1FRuntimeDescriptor
    jp .valid
.icePathB2FMahogany
    ld hl, JohtoIcePathB2FMahoganyRuntimeDescriptor
    jp .valid
.icePathB3F
    ld hl, JohtoIcePathB3FRuntimeDescriptor
    jp .valid
.icePathB2FBlackthorn
    ld hl, JohtoIcePathB2FBlackthornRuntimeDescriptor
    jp .valid
.southAzaleaTown
    ld hl, JohtoSouthAzaleaTownDescriptor
    jp .valid
.southIlexForestAzaleaGate
    ld hl, JohtoSouthIlexForestAzaleaGateDescriptor
    jp .valid
.southIlexForest
    ld hl, JohtoSouthIlexForestDescriptor
    jp .valid
.southRoute34IlexForestGate
    ld hl, JohtoSouthRoute34IlexForestGateDescriptor
    jp .valid
.southRoute34
    ld hl, JohtoSouthRoute34Descriptor
    jp .valid
.southGoldenrodCity
    ld hl, JohtoSouthGoldenrodCityDescriptor
    jp .valid
.route35GoldenrodGate
    ld hl, JohtoNorthRoute35GoldenrodGateDescriptor
    jp .valid
.route35
    ld hl, JohtoNorthRoute35Descriptor
    jp .valid
.route37
    ld hl, JohtoRoute37RuntimeDescriptor
    jp .valid
.ecruteak
    ld hl, JohtoEcruteakRuntimeDescriptor
    jp .valid
.route38Gate
    ld hl, JohtoRoute38EcruteakGateRuntimeDescriptor
    jp .valid
.route38
    ld hl, JohtoRoute38RuntimeDescriptor
    jp .valid
.route39
    ld hl, JohtoRoute39RuntimeDescriptor
    jp .valid
.olivine
    ld hl, JohtoOlivineRuntimeDescriptor
    jp .valid
.route40
    ld hl, JohtoRoute40RuntimeDescriptor
    jp .valid
.route41
    ld hl, JohtoRoute41RuntimeDescriptor
    jp .valid
.cianwood
    ld hl, JohtoCianwoodRuntimeDescriptor
    jp .valid
.route42Gate
    ld hl, JohtoRoute42EcruteakGateRuntimeDescriptor
    jp .valid
.route42
    ld hl, JohtoRoute42RuntimeDescriptor
    jp .valid
.mahogany
    ld hl, JohtoMahoganyRuntimeDescriptor
    jp .valid
.mahoganyNorthGate
    ld hl, JohtoRoute43MahoganyGateRuntimeDescriptor
    jp .valid
.route43
    ld hl, JohtoRoute43RuntimeDescriptor
    jp .valid
.route43Gate
    ld hl, JohtoRoute43GateRuntimeDescriptor
    jp .valid
.lakeOfRage
    ld hl, JohtoLakeOfRageRuntimeDescriptor
    jp .valid
.route44
    ld hl, JohtoRoute44RuntimeDescriptor
    jp .valid
.blackthorn
    ld hl, JohtoBlackthornRuntimeDescriptor
    jp .valid
.route45
    ld hl, JohtoRoute45RuntimeDescriptor
    jp .valid
.route46
    ld hl, JohtoRoute46RuntimeDescriptor
    jp .valid
.route2946Gate
    ld hl, JohtoRoute29Route46GateRuntimeDescriptor
    jp .valid
.parkContest407A
    ld hl, JohtoParkContestDescriptor
    jp .valid
.park
    ld hl, JohtoParkDescriptor
    jp .valid
.parkSouthGate
    ld hl, JohtoParkSouthGateDescriptor
    jp .valid
.parkEastGate
    ld hl, JohtoParkEastGateDescriptor
    jp .valid
.route33
    ld hl, JohtoRoute33RuntimeDescriptor
    jp .valid
.route36
    ld hl, JohtoPilotRoute36RuntimeDescriptor
    jp .valid
.alphGate
    ld hl, JohtoPilotAlphSouthGateRuntimeDescriptor
    jp .valid
.alphOutside
    ld hl, JohtoPilotAlphOutsideRuntimeDescriptor
    jp .valid
.newBark
    ld hl, JohtoPilotNewBarkRuntimeDescriptor
    jr .valid
.route29
    ld hl, JohtoPilotRoute29RuntimeDescriptor
    jr .valid
.cherrygrove
    ld hl, JohtoPilotCherrygroveRuntimeDescriptor
    jr .valid
.route30
    ld hl, JohtoPilotRoute30RuntimeDescriptor
    jr .valid
.route31
    ld hl, JohtoPilotRoute31RuntimeDescriptor
    jr .valid
.guideHouse
    ld hl, JohtoGuideGentsHouseRuntimeDescriptor
    jr .valid
.sharedPokecenter
    ld hl, JohtoSharedPokecenterRuntimeDescriptor
    jp .valid
.route32Pokecenter
    ld hl, JohtoRoute32PokecenterRuntimeDescriptor
    jp .valid
.azaleaPokecenter
    ld hl, JohtoAzaleaPokecenterRuntimeDescriptor
    jp .valid
.violetPokecenter
    ld hl, JohtoVioletPokecenterRuntimeDescriptor
    jp .valid
.goldenrodPokecenter
    ld hl, JohtoGoldenrodPokecenterRuntimeDescriptor
    jp .valid
.ecruteakPokecenter
    ld hl, JohtoEcruteakPokecenterRuntimeDescriptor
    jp .valid
.olivinePokecenter
    ld hl, JohtoOlivinePokecenterRuntimeDescriptor
    jp .valid
.cianwoodPokecenter
    ld hl, JohtoCianwoodPokecenterRuntimeDescriptor
    jp .valid
.mahoganyPokecenter
    ld hl, JohtoMahoganyPokecenterRuntimeDescriptor
    jp .valid
.blackthornPokecenter
    ld hl, JohtoBlackthornPokecenterRuntimeDescriptor
    jp .valid
.violet
    ld hl, JohtoPilotVioletRuntimeDescriptor
    jr .valid
.gate
    ld hl, JohtoPilotVioletGateRuntimeDescriptor
    jr .valid
.route32
    ld hl, JohtoPilotRoute32RuntimeDescriptor
    jr .valid
.dragonDen0379B
    ld hl, JohtoDragonsDen1FRuntimeDescriptor379B
    jr .valid
.dragonDen1379B
    ld hl, JohtoDragonsDenB1FRuntimeDescriptor379B
    jr .valid
.dragonShrine379C
    ld hl, JohtoDragonShrineRuntimeDescriptor379C
    jr .valid
.valid
    ld d, BANK(JohtoPilotRuntimeResourceDescriptors)
    ret
.route27Family0380D
    ld hl, JohtoRoute27RuntimeDescriptor380D
    jp .valid
.route27Family1380D
    ld hl, JohtoRoute27HouseRuntimeDescriptor380D
    jp .valid
.route27Family2380D
    ld hl, JohtoTohjoFallsRuntimeDescriptor380D
    jp .valid
.violet129399A
    ld hl, JohtoVioletMartRuntimeDescriptor
    ld d, BANK(JohtoVioletMartRuntimeDescriptor)
    ret
.violet131399A
    ld hl, JohtoEarlsPokemonAcademyRuntimeDescriptor
    ld d, BANK(JohtoEarlsPokemonAcademyRuntimeDescriptor)
    ret
.violet132399A
    ld hl, JohtoVioletNicknameSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoVioletNicknameSpeechHouseRuntimeDescriptor)
    ret
.violet134399A
    ld hl, JohtoVioletKylesHouseRuntimeDescriptor
    ld d, BANK(JohtoVioletKylesHouseRuntimeDescriptor)
    ret
.azalea136400A
    ld hl, JohtoCharcoalKilnRuntimeDescriptor
    ld d, BANK(JohtoCharcoalKilnRuntimeDescriptor)
    ret
.azalea137400A
    ld hl, JohtoAzaleaMartRuntimeDescriptor
    ld d, BANK(JohtoAzaleaMartRuntimeDescriptor)
    ret
.azalea138400A
    ld hl, JohtoKurtsHouseRuntimeDescriptor
    ld d, BANK(JohtoKurtsHouseRuntimeDescriptor)
    ret
.goldenrod141401A
    ld hl, JohtoGoldenrodBikeShopRuntimeDescriptor
    ld d, BANK(JohtoGoldenrodBikeShopRuntimeDescriptor)
    ret
.goldenrod142401A
    ld hl, JohtoGoldenrodHappinessRaterRuntimeDescriptor
    ld d, BANK(JohtoGoldenrodHappinessRaterRuntimeDescriptor)
    ret
.goldenrod143401A
    ld hl, JohtoBillsFamilysHouseRuntimeDescriptor
    ld d, BANK(JohtoBillsFamilysHouseRuntimeDescriptor)
    ret
.goldenrod144401A
    ld hl, JohtoGoldenrodMagnetTrainStationRuntimeDescriptor
    ld d, BANK(JohtoGoldenrodMagnetTrainStationRuntimeDescriptor)
    ret
.goldenrod145401A
    ld hl, JohtoGoldenrodFlowerShopRuntimeDescriptor
    ld d, BANK(JohtoGoldenrodFlowerShopRuntimeDescriptor)
    ret
.goldenrod147401A
    ld hl, JohtoGoldenrodPPSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoGoldenrodPPSpeechHouseRuntimeDescriptor)
    ret
.goldenrod148401A
    ld hl, JohtoGoldenrodNameRaterRuntimeDescriptor
    ld d, BANK(JohtoGoldenrodNameRaterRuntimeDescriptor)
    ret
.goldenrod156401A
    ld hl, JohtoGoldenrodGameCornerRuntimeDescriptor
    ld d, BANK(JohtoGoldenrodGameCornerRuntimeDescriptor)
    ret
.ecruteak161402A
    ld hl, JohtoEcruteakLugiaSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoEcruteakLugiaSpeechHouseRuntimeDescriptor)
    ret
.ecruteak162402A
    ld hl, JohtoDanceTheaterRuntimeDescriptor
    ld d, BANK(JohtoDanceTheaterRuntimeDescriptor)
    ret
.ecruteak163402A
    ld hl, JohtoEcruteakMartRuntimeDescriptor
    ld d, BANK(JohtoEcruteakMartRuntimeDescriptor)
    ret
.ecruteak165402A
    ld hl, JohtoEcruteakItemfinderHouseRuntimeDescriptor
    ld d, BANK(JohtoEcruteakItemfinderHouseRuntimeDescriptor)
    ret
.olivine32403A
    ld hl, JohtoOlivineTimsHouseRuntimeDescriptor
    ld d, BANK(JohtoOlivineTimsHouseRuntimeDescriptor)
    ret
.olivine33403A
    ld hl, JohtoOlivineHouseBetaRuntimeDescriptor
    ld d, BANK(JohtoOlivineHouseBetaRuntimeDescriptor)
    ret
.olivine34403A
    ld hl, JohtoOlivinePunishmentSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoOlivinePunishmentSpeechHouseRuntimeDescriptor)
    ret
.olivine35403A
    ld hl, JohtoOlivineGoodRodHouseRuntimeDescriptor
    ld d, BANK(JohtoOlivineGoodRodHouseRuntimeDescriptor)
    ret
.olivine36403A
    ld hl, JohtoOlivineCafeRuntimeDescriptor
    ld d, BANK(JohtoOlivineCafeRuntimeDescriptor)
    ret
.olivine37403A
    ld hl, JohtoOlivineMartRuntimeDescriptor
    ld d, BANK(JohtoOlivineMartRuntimeDescriptor)
    ret
.olivine38403A
    ld hl, JohtoRoute39BarnRuntimeDescriptor
    ld d, BANK(JohtoRoute39BarnRuntimeDescriptor)
    ret
.olivine39403A
    ld hl, JohtoRoute39FarmhouseRuntimeDescriptor
    ld d, BANK(JohtoRoute39FarmhouseRuntimeDescriptor)
    ret
.cianwood40404A
    ld hl, JohtoManiasHouseRuntimeDescriptor
    ld d, BANK(JohtoManiasHouseRuntimeDescriptor)
    ret
.cianwood43404A
    ld hl, JohtoCianwoodPharmacyRuntimeDescriptor
    ld d, BANK(JohtoCianwoodPharmacyRuntimeDescriptor)
    ret
.cianwood44404A
    ld hl, JohtoCianwoodPhotoStudioRuntimeDescriptor
    ld d, BANK(JohtoCianwoodPhotoStudioRuntimeDescriptor)
    ret
.seer409C
    ld hl, JohtoPokeSeersHouseRuntimeDescriptor
    ld d, BANK(JohtoPokeSeersHouseRuntimeDescriptor)
    ret
.cianwood45404A
    ld hl, JohtoCianwoodLugiaSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoCianwoodLugiaSpeechHouseRuntimeDescriptor)
    ret
.mahogany75405A
    ld hl, JohtoMahoganyRedGyaradosSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoMahoganyRedGyaradosSpeechHouseRuntimeDescriptor)
    ret
.mahogany78405A
    ld hl, JohtoLakeOfRageHiddenPowerHouseRuntimeDescriptor
    ld d, BANK(JohtoLakeOfRageHiddenPowerHouseRuntimeDescriptor)
    ret
.mahogany79405A
    ld hl, JohtoLakeOfRageMagikarpHouseRuntimeDescriptor
    ld d, BANK(JohtoLakeOfRageMagikarpHouseRuntimeDescriptor)
    ret
.blackthorn82406A
    ld hl, JohtoBlackthornDragonSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoBlackthornDragonSpeechHouseRuntimeDescriptor)
    ret
.blackthorn83406A
    ld hl, JohtoBlackthornEmysHouseRuntimeDescriptor
    ld d, BANK(JohtoBlackthornEmysHouseRuntimeDescriptor)
    ret
.blackthorn84406A
    ld hl, JohtoBlackthornMartRuntimeDescriptor
    ld d, BANK(JohtoBlackthornMartRuntimeDescriptor)
    ret
.blackthorn86406A
    ld hl, JohtoMoveDeletersHouseRuntimeDescriptor
    ld d, BANK(JohtoMoveDeletersHouseRuntimeDescriptor)
    ret

.goldenrod157401A
    ld hl, JohtoDayCareRuntimeDescriptor
    ld d, BANK(JohtoDayCareRuntimeDescriptor)
    ret
.cherry122398A
    ld hl, JohtoCherrygroveMartRuntimeDescriptor
    ld d, BANK(JohtoCherrygroveMartRuntimeDescriptor)
    ret
.cherry124398A
    ld hl, JohtoCherrygroveGymSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoCherrygroveGymSpeechHouseRuntimeDescriptor)
    ret
.cherry126398A
    ld hl, JohtoCherrygroveEvolutionSpeechHouseRuntimeDescriptor
    ld d, BANK(JohtoCherrygroveEvolutionSpeechHouseRuntimeDescriptor)
    ret
.cherry127398A
    ld hl, JohtoRoute30BerryHouseRuntimeDescriptor
    ld d, BANK(JohtoRoute30BerryHouseRuntimeDescriptor)
    ret
.cherry128398A
    ld hl, JohtoMrPokemonsHouseRuntimeDescriptor
    ld d, BANK(JohtoMrPokemonsHouseRuntimeDescriptor)
    ret
.newBark117397A
    ld hl, JohtoElmsLabRuntimeDescriptor
    ld d, BANK(JohtoElmsLabRuntimeDescriptor)
    ret
.newBark118397A
    ld hl, JohtoPlayersHouse1FRuntimeDescriptor
    ld d, BANK(JohtoPlayersHouse1FRuntimeDescriptor)
    ret
.newBark119397A
    ld hl, JohtoPlayersHouse2FRuntimeDescriptor
    ld d, BANK(JohtoPlayersHouse2FRuntimeDescriptor)
    ret
.newBark120397A
    ld hl, JohtoPlayersNeighborsHouseRuntimeDescriptor
    ld d, BANK(JohtoPlayersNeighborsHouseRuntimeDescriptor)
    ret
.newBark121397A
    ld hl, JohtoElmsHouseRuntimeDescriptor
    ld d, BANK(JohtoElmsHouseRuntimeDescriptor)
    ret
.gym130396A
    ld hl, JohtoVioletGymRuntimeDescriptor
    jp .valid
.gym139396A
    ld hl, JohtoAzaleaGymRuntimeDescriptor
    jp .valid
.gym140396A
    ld hl, JohtoGoldenrodGymRuntimeDescriptor
    jp .valid
.gym164396A
    ld hl, JohtoEcruteakGymRuntimeDescriptor
    jp .valid
.gym41396A
    ld hl, JohtoCianwoodGymRuntimeDescriptor
    jp .valid
.gym31396A
    ld hl, JohtoOlivineGymRuntimeDescriptor
    jp .valid
.gym76396A
    ld hl, JohtoMahoganyGymRuntimeDescriptor
    jp .valid
.gym80396A
    ld hl, JohtoBlackthornGym1FRuntimeDescriptor
    jp .valid
.gym81396A
    ld hl, JohtoBlackthornGym2FRuntimeDescriptor
    jp .valid
.ship60395A
    ld hl, JohtoOlivinePortRuntimeDescriptor
    jp .valid
.ship61395A
    ld hl, JohtoOlivinePortPassageRuntimeDescriptor
    jp .valid
.ship207395A
    ld hl, JohtoVermilionPortRuntimeDescriptor
    jp .valid
.ship208395A
    ld hl, JohtoFastShip1FRuntimeDescriptor
    jp .valid
.ship209395A
    ld hl, JohtoFastShipCabins_NNW_NNE_NERuntimeDescriptor
    jp .valid
.ship210395A
    ld hl, JohtoFastShipCabins_SW_SSW_NWRuntimeDescriptor
    jp .valid
.ship211395A
    ld hl, JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeDescriptor
    jp .valid
.ship212395A
    ld hl, JohtoFastShipB1FRuntimeDescriptor
    jp .valid
.ship213395A
    ld hl, JohtoVermilionPortPassageRuntimeDescriptor
    jp .valid
.deptRoof409A
    ld hl, JohtoGoldenrodDeptStoreRoofRuntimeDescriptor
    jp .valid
.dept394A
    sub JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    ld l, a
    ld h, 0
    ld e, a
    ld d, 0
    add hl, hl
    add hl, hl
    add hl, hl
    ; 7 bytes per descriptor: 8*n - n.
    ld a, l
    sub e
    ld l, a
    ld de, JohtoGoldenrodDeptStore1FRuntimeDescriptor
    add hl, de
    jp .valid
.underground186393A
    ld hl, JohtoGoldenrodUndergroundRuntimeDescriptor
    jp .valid
.underground187393A
    ld hl, JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeDescriptor
    jp .valid
.underground188393A
    ld hl, JohtoGoldenrodDeptStoreB1FRuntimeDescriptor
    jp .valid
.underground189393A
    ld hl, JohtoGoldenrodUndergroundWarehouseRuntimeDescriptor
    jp .valid
.radio179392A
    ld hl, JohtoRadioTower1FRuntimeDescriptor
    jp .valid
.radio180392A
    ld hl, JohtoRadioTower2FRuntimeDescriptor
    jp .valid
.radio181392A
    ld hl, JohtoRadioTower3FRuntimeDescriptor
    jp .valid
.radio182392A
    ld hl, JohtoRadioTower4FRuntimeDescriptor
    jp .valid
.radio183392A
    ld hl, JohtoRadioTower5FRuntimeDescriptor
    jp .valid
.rocket87391A
    ld hl, JohtoMahoganyMart1FRuntimeDescriptor
    jp .valid
.rocket88391A
    ld hl, JohtoTeamRocketBaseB1FRuntimeDescriptor
    jp .valid
.rocket89391A
    ld hl, JohtoTeamRocketBaseB2FRuntimeDescriptor
    jp .valid
.rocket90391A
    ld hl, JohtoTeamRocketBaseB3FRuntimeDescriptor
    jp .valid
.alph108390A
    ld hl, JohtoRuinsOfAlphResearchCenterRuntimeDescriptor
    jp .valid
.alph109390A
    ld hl, JohtoRuinsOfAlphKabutoChamberRuntimeDescriptor
    jp .valid
.alph110390A
    ld hl, JohtoRuinsOfAlphOmanyteChamberRuntimeDescriptor
    jp .valid
.alph111390A
    ld hl, JohtoRuinsOfAlphAerodactylChamberRuntimeDescriptor
    jp .valid
.alph112390A
    ld hl, JohtoRuinsOfAlphHoOhChamberRuntimeDescriptor
    jp .valid
.alph113390A
    ld hl, JohtoRuinsOfAlphInnerChamberRuntimeDescriptor
    jp .valid
.lighthouse1389A
    ld hl, JohtoOlivineLighthouse1FRuntimeDescriptor
    jp .valid
.lighthouse2389A
    ld hl, JohtoOlivineLighthouse2FRuntimeDescriptor
    jp .valid
.lighthouse3389A
    ld hl, JohtoOlivineLighthouse3FRuntimeDescriptor
    jp .valid
.lighthouse4389A
    ld hl, JohtoOlivineLighthouse4FRuntimeDescriptor
    jp .valid
.lighthouse5389A
    ld hl, JohtoOlivineLighthouse5FRuntimeDescriptor
    jp .valid
.lighthouse6389A
    ld hl, JohtoOlivineLighthouse6FRuntimeDescriptor
    jp .valid
.tin0388A
    ld hl, JohtoEcruteakTinTowerEntranceRuntimeDescriptor
    jp .valid
.tin1388A
    ld hl, JohtoEcruteakTinTowerBackEntranceRuntimeDescriptor
    jp .valid
.tin2388A
    ld hl, JohtoTinTower1FRuntimeDescriptor
    jp .valid
.tin3388A
    ld hl, JohtoTinTower2FRuntimeDescriptor
    jp .valid
.tin4388A
    ld hl, JohtoTinTower3FRuntimeDescriptor
    jp .valid
.tin5388A
    ld hl, JohtoTinTower4FRuntimeDescriptor
    jp .valid
.tin6388A
    ld hl, JohtoTinTower5FRuntimeDescriptor
    jp .valid
.tin7388A
    ld hl, JohtoTinTower6FRuntimeDescriptor
    jp .valid
.tin8388A
    ld hl, JohtoTinTower7FRuntimeDescriptor
    jp .valid
.tin9388A
    ld hl, JohtoTinTower8FRuntimeDescriptor
    jp .valid
.tin10388A
    ld hl, JohtoTinTower9FRuntimeDescriptor
    jp .valid
.tin11388A
    ld hl, JohtoTinTowerRoofRuntimeDescriptor
    jp .valid
.sprout0387A
    ld hl, JohtoSproutTower1FRuntimeDescriptor
    jp .valid
.sprout1387A
    ld hl, JohtoSproutTower2FRuntimeDescriptor
    jp .valid
.sprout2387A
    ld hl, JohtoSproutTower3FRuntimeDescriptor
    jp .valid
.silver0385B
    ld hl, JohtoRoute28385BDescriptor
    jp .valid
.silver1385B
    ld hl, JohtoSilverCaveOutside385BDescriptor
    jp .valid
.silver2385B
    ld hl, JohtoSilverCavePokecenter1F385BDescriptor
    jp .valid
.silver3385B
    ld hl, JohtoRoute28SteelWingHouse385BDescriptor
    jp .valid
.silver4385B
    ld hl, JohtoSilverCaveRoom1385BDescriptor
    jp .valid
.silver5385B
    ld hl, JohtoSilverCaveRoom2385BDescriptor
    jp .valid
.silver6385B
    ld hl, JohtoSilverCaveRoom3385BDescriptor
    jp .valid
.silver7385B
    ld hl, JohtoSilverCaveItemRooms385BDescriptor
    jp .valid
.league95
    ld hl, JohtoWillsRoom384EDescriptor
    jp .valid

.league96
    ld hl, JohtoKogasRoom384EDescriptor
    jp .valid

.league97
    ld hl, JohtoBrunosRoom384EDescriptor
    jp .valid

.league98
    ld hl, JohtoKarensRoom384EDescriptor
    jp .valid

.league99
    ld hl, JohtoLancesRoom384EDescriptor
    jp .valid

.league100
    ld hl, JohtoHallOfFame384EDescriptor
    jp .valid

.indigo384C
    ld hl, JohtoIndigoPlateauActiveDescriptor384C
    jp .valid

.route23383E
    ld hl, JohtoRoute23ActiveDescriptor383E
    jp .valid
.victoryRoad383C
    ld hl, JohtoVictoryRoadActiveDescriptor383C
    jp .valid
.route26Active0381E
    ld hl, JohtoRoute26ActiveDescriptor0381E
    jp .valid
.route26Active1381E
    ld hl, JohtoRoute26ActiveDescriptor1381E
    jp .valid
.route26Active2381E
    ld hl, JohtoRoute26ActiveDescriptor2381E
    jp .valid
.route26Active3381E
    ld hl, JohtoRoute26ActiveDescriptor3381E
    jp .valid

.towerGate410C
    ld hl, JohtoRoute40BattleTowerGateRuntimeDescriptor
    ld d, BANK(JohtoRoute40BattleTowerGateRuntimeDescriptor)
    ret
.towerOutside410C
    ld hl, JohtoBattleTowerOutsideRuntimeDescriptor
    ld d, BANK(JohtoBattleTowerOutsideRuntimeDescriptor)
    ret
.towerLobby410C
    ld hl, JohtoBattleTower1FRuntimeDescriptor
    ld d, BANK(JohtoBattleTower1FRuntimeDescriptor)
    ret

.towerElevator411A
    ld hl, JohtoBattleTowerElevatorRuntimeDescriptor
    ld d, BANK(JohtoBattleTowerElevatorRuntimeDescriptor)
    ret

.towerHallway411A
    ld hl, JohtoBattleTowerHallwayRuntimeDescriptor
    ld d, BANK(JohtoBattleTowerHallwayRuntimeDescriptor)
    ret

.towerBattleRoom411A
    ld hl, JohtoBattleTowerBattleRoomRuntimeDescriptor
    ld d, BANK(JohtoBattleTowerBattleRoomRuntimeDescriptor)
    ret
