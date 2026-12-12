; P2-004: source-authentic Gold pilot map geometry, NOT live Kanto mapconst IDs.
; These immutable source records preserve the original Gold map blocks. The
; twelve directed source-authentic connections feed the region-aware four-direction
; dispatcher (the Route31/Violet outdoor seam is preview-only; the gate uses
; registered Warps). Runtime blocks and headers remain separate in bank $43.
; Format: region (1), stable ID (1), width (1), height (1), source .blk ptr (2), ROM bank (1).
DEF JOHTO_PILOT_SOURCE_COUNT EQU 244
DEF JOHTO_PILOT_SOURCE_RECORD_BYTES EQU 7
DEF JOHTO_PILOT_SOURCE_CONNECTION_COUNT EQU 58
DEF JOHTO_PILOT_CONNECTION_BYTES EQU 5
DEF JOHTO_PILOT_SOURCE_BANK EQU $42
ASSERT NUM_JOHTO_ACTIVE_MAPS == JOHTO_PILOT_SOURCE_COUNT
ASSERT JOHTO_NEW_BARK_LOCAL_ID == 0
ASSERT JOHTO_ROUTE_29_LOCAL_ID == 1

JohtoSouthAzaleaTownGoldBlocks::
    INCBIN "maps/johto_pilot/AzaleaTown.gold.blk"
JohtoSouthIlexForestAzaleaGateGoldBlocks::
    INCBIN "maps/johto_pilot/IlexForestAzaleaGate.gold.blk"
JohtoSouthIlexForestGoldBlocks::
    INCBIN "maps/johto_pilot/IlexForest.gold.blk"
JohtoSouthRoute34IlexForestGateGoldBlocks::
    INCBIN "maps/johto_pilot/Route34IlexForestGate.gold.blk"
JohtoSouthRoute34GoldBlocks::
    INCBIN "maps/johto_pilot/Route34.gold.blk"
JohtoSouthGoldenrodCityGoldBlocks::
    INCBIN "maps/johto_pilot/GoldenrodCity.gold.blk"

JohtoNorthRoute35GoldenrodGateGoldBlocks::
    INCBIN "maps/johto_pilot/Route35GoldenrodGate.gold.blk"
JohtoNorthRoute35GoldBlocks::
    INCBIN "maps/johto_pilot/Route35.gold.blk"
ASSERT JohtoNorthRoute35GoldBlocks - JohtoNorthRoute35GoldenrodGateGoldBlocks == 20

JohtoParkGoldBlocks:: INCBIN "maps/johto_pilot/NationalPark.gold.blk"
JohtoParkSouthGateGoldBlocks:: INCBIN "maps/johto_pilot/Route35NationalParkGate.gold.blk"
JohtoParkEastGateGoldBlocks:: INCBIN "maps/johto_pilot/Route36NationalParkGate.gold.blk"
JohtoRoute37GoldBlocks:: INCBIN "maps/johto_pilot/Route37.gold.blk"
JohtoEcruteakGoldBlocks:: INCBIN "maps/johto_pilot/EcruteakCity.gold.blk"
JohtoRoute38EcruteakGateGoldBlocks:: INCBIN "maps/johto_pilot/Route38EcruteakGate.gold.blk"
JohtoRoute38GoldBlocks:: INCBIN "maps/johto_pilot/Route38.gold.blk"
JohtoRoute39GoldBlocks:: INCBIN "maps/johto_pilot/Route39.gold.blk"
JohtoOlivineGoldBlocks:: INCBIN "maps/johto_pilot/OlivineCity.gold.blk"
JohtoRoute40GoldBlocks:: INCBIN "maps/johto_pilot/Route40.gold.blk"
JohtoRoute41GoldBlocks:: INCBIN "maps/johto_pilot/Route41.gold.blk"
JohtoCianwoodGoldBlocks:: INCBIN "maps/johto_pilot/CianwoodCity.gold.blk"
JohtoRoute42EcruteakGateGoldBlocks:: INCBIN "maps/johto_pilot/Route42EcruteakGate.gold.blk"
JohtoRoute42GoldBlocks:: INCBIN "maps/johto_pilot/Route42.gold.blk"
JohtoMahoganyGoldBlocks:: INCBIN "maps/johto_pilot/MahoganyTown.gold.blk"
JohtoRoute43MahoganyGateGoldBlocks:: INCBIN "maps/johto_pilot/Route43MahoganyGate.gold.blk"
ASSERT @ - JohtoRoute43MahoganyGateGoldBlocks == 20
JohtoRoute43GoldBlocks:: INCBIN "maps/johto_pilot/Route43.gold.blk"
ASSERT @ - JohtoRoute43GoldBlocks == JOHTO_ROUTE_43_WIDTH * JOHTO_ROUTE_43_HEIGHT
; Gold Route43Gate and Route43MahoganyGate share NorthSouthGate (5x4).
JohtoRoute43GateGoldBlocks:: INCBIN "maps/johto_pilot/Route43Gate.gold.blk"
ASSERT @ - JohtoRoute43GateGoldBlocks == JOHTO_ROUTE43_GATE_WIDTH * JOHTO_ROUTE43_GATE_HEIGHT
JohtoLakeOfRageGoldBlocks:: INCBIN "maps/johto_pilot/LakeOfRage.gold.blk"
ASSERT @ - JohtoLakeOfRageGoldBlocks == JOHTO_LAKE_OF_RAGE_WIDTH * JOHTO_LAKE_OF_RAGE_HEIGHT
JohtoRoute44GoldBlocks:: INCBIN "maps/johto_pilot/Route44.gold.blk"
ASSERT @ - JohtoRoute44GoldBlocks == JOHTO_ROUTE_44_WIDTH * JOHTO_ROUTE_44_HEIGHT
JohtoBlackthornGoldBlocks:: INCBIN "maps/johto_pilot/BlackthornCity.gold.blk"
ASSERT @ - JohtoBlackthornGoldBlocks == JOHTO_BLACKTHORN_CITY_WIDTH * JOHTO_BLACKTHORN_CITY_HEIGHT
JohtoRoute45GoldBlocks:: INCBIN "maps/johto_pilot/Route45.gold.blk"
JohtoRoute46GoldBlocks:: INCBIN "maps/johto_pilot/Route46.gold.blk"
JohtoRoute29Route46GateGoldBlocks:: INCBIN "maps/johto_pilot/Route29Route46Gate.gold.blk"
ASSERT @ - JohtoRoute29Route46GateGoldBlocks == 5 * 4
JohtoCherrygrovePokecenterGoldBlocks::
    INCBIN "maps/johto_pilot/CherrygrovePokecenter1F.gold.blk"
ASSERT @ - JohtoCherrygrovePokecenterGoldBlocks == 5 * 4
JohtoRoute32PokecenterGoldBlocks:: INCBIN "maps/johto_pilot/Route32Pokecenter1F.gold.blk"
ASSERT @ - JohtoRoute32PokecenterGoldBlocks == 5 * 4
JohtoAzaleaPokecenterGoldBlocks:: INCBIN "maps/johto_pilot/AzaleaPokecenter1F.gold.blk"
ASSERT @ - JohtoAzaleaPokecenterGoldBlocks == 5 * 4
JohtoVioletPokecenterGoldBlocks:: INCBIN "maps/johto_pilot/VioletPokecenter1F.gold.blk"
ASSERT @ - JohtoVioletPokecenterGoldBlocks == 5 * 4
; Keep each ASSERT adjacent to its own 5x4 Gold block resource.
JohtoGoldenrodPokecenterGoldBlocks:: INCBIN "maps/johto_pilot/GoldenrodPokecenter1F.gold.blk"
ASSERT @ - JohtoGoldenrodPokecenterGoldBlocks == 5 * 4
JohtoMahoganyPokecenterGoldBlocks:: INCBIN "maps/johto_pilot/MahoganyPokecenter1F.gold.blk"
ASSERT @ - JohtoMahoganyPokecenterGoldBlocks == 5 * 4
JohtoCianwoodPokecenterGoldBlocks:: INCBIN "maps/johto_pilot/CianwoodPokecenter1F.gold.blk"
ASSERT @ - JohtoCianwoodPokecenterGoldBlocks == 5 * 4
JohtoOlivinePokecenterGoldBlocks:: INCBIN "maps/johto_pilot/OlivinePokecenter1F.gold.blk"
ASSERT @ - JohtoOlivinePokecenterGoldBlocks == 5 * 4
JohtoEcruteakPokecenterGoldBlocks:: INCBIN "maps/johto_pilot/EcruteakPokecenter1F.gold.blk"
ASSERT @ - JohtoEcruteakPokecenterGoldBlocks == 5 * 4
JohtoBlackthornPokecenterGoldBlocks:: INCBIN "maps/johto_pilot/BlackthornPokecenter1F.gold.blk"
ASSERT @ - JohtoBlackthornPokecenterGoldBlocks == 5 * 4
JohtoBurnedTower1FGoldBlocks:: INCBIN "maps/johto_pilot/BurnedTower1F.gold.blk"
ASSERT @ - JohtoBurnedTower1FGoldBlocks == 10 * 9
JohtoBurnedTowerB1FGoldBlocks:: INCBIN "maps/johto_pilot/BurnedTowerB1F.gold.blk"
ASSERT @ - JohtoBurnedTowerB1FGoldBlocks == JOHTO_BURNED_TOWER_B1F_WIDTH * JOHTO_BURNED_TOWER_B1F_HEIGHT
JohtoDarkCaveVioletGoldBlocks:: INCBIN "maps/johto_pilot/DarkCaveVioletEntrance.gold.blk"
ASSERT @ - JohtoDarkCaveVioletGoldBlocks == JOHTO_DARK_CAVE_WIDTH * JOHTO_DARK_CAVE_HEIGHT
JohtoDarkCaveBlackthornGoldBlocks:: INCBIN "maps/johto_pilot/DarkCaveBlackthornEntrance.gold.blk"
ASSERT @ - JohtoDarkCaveBlackthornGoldBlocks == JOHTO_DARK_CAVE_BLACKTHORN_WIDTH * JOHTO_DARK_CAVE_BLACKTHORN_HEIGHT
JohtoIcePath1FSourceGoldBlocks:: INCBIN "maps/johto_ice_path_stage/IcePath1F.gold.blk"
ASSERT @ - JohtoIcePath1FSourceGoldBlocks == JOHTO_ICE_PATH_1F_WIDTH * JOHTO_ICE_PATH_1F_HEIGHT
JohtoIcePathB1FSourceGoldBlocks367K:: INCBIN "maps/johto_ice_path_stage/IcePathB1F.gold.blk"
ASSERT @ - JohtoIcePathB1FSourceGoldBlocks367K == 10 * 18
JohtoIcePathB2FMahoganySourceGoldBlocks368A:: INCBIN "maps/johto_ice_path_stage/IcePathB2FMahoganySide.gold.blk"
ASSERT @ - JohtoIcePathB2FMahoganySourceGoldBlocks368A == 10 * 9
JohtoIcePathB3FSourceGoldBlocks368B:: INCBIN "maps/johto_ice_path_stage/IcePathB3F.gold.blk"
ASSERT @ - JohtoIcePathB3FSourceGoldBlocks368B == 10 * 9
JohtoIcePathB2FBlackthornSourceGoldBlocks368C:: INCBIN "maps/johto_ice_path_stage/IcePathB2FBlackthornSide.gold.blk"
ASSERT @ - JohtoIcePathB2FBlackthornSourceGoldBlocks368C == 5 * 9
JohtoMtMortarOutsideSourceGoldBlocks374L::
    INCBIN "data/johto_mount_mortar_stage/MountMortar1FOutside.gold.blk"
ASSERT @ - JohtoMtMortarOutsideSourceGoldBlocks374L == 20 * 18
; REF-380A: move only this immutable original resource to the empty $54 bank.
; Preserve source descriptor order, its BANK(label), all runtime blocks and
; the connection table/resolver in $42. PUSHS/POPS restores this section.
PUSHS
SECTION "Johto Mt Mortar inner original source", ROMX, BANK[$54]
JohtoMtMortarInsideSourceGoldBlocks374N::
    INCBIN "data/johto_mount_mortar_stage/MountMortar1FInside.gold.blk"
ASSERT @ - JohtoMtMortarInsideSourceGoldBlocks374N == 20 * 27
ASSERT BANK(JohtoMtMortarInsideSourceGoldBlocks374N) == $54
POPS
PUSHS
SECTION "Johto Mt Mortar source blocks 395A", ROMX, BANK[$64]
JohtoMtMortar2FSourceGoldBlocks374O::
    INCBIN "data/johto_mount_mortar_stage/MountMortar2FInside.gold.blk"
ASSERT @ - JohtoMtMortar2FSourceGoldBlocks374O == 20 * 18
JohtoMtMortarB1FSourceGoldBlocks374O::
    INCBIN "data/johto_mount_mortar_stage/MountMortarB1F.gold.blk"
ASSERT @ - JohtoMtMortarB1FSourceGoldBlocks374O == 20 * 18
POPS
JohtoPilotSourceRecords::
    db MAP_REGION_JOHTO, JOHTO_NEW_BARK_LOCAL_ID, 10, 9
    dw JohtoPilotNewBarkGoldBlocks
    db BANK(JohtoPilotNewBarkGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_29_LOCAL_ID, 30, 9
    dw JohtoPilotRoute29GoldBlocks
    db BANK(JohtoPilotRoute29GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_LOCAL_ID, 20, 9
    dw JohtoPilotCherrygroveGoldBlocks
    db BANK(JohtoPilotCherrygroveGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_30_LOCAL_ID, JOHTO_ROUTE_30_WIDTH, JOHTO_ROUTE_30_HEIGHT
    dw JohtoPilotRoute30GoldBlocks
    db BANK(JohtoPilotRoute30GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_31_LOCAL_ID, JOHTO_ROUTE_31_WIDTH, JOHTO_ROUTE_31_HEIGHT
    dw JohtoPilotRoute31GoldBlocks
    db BANK(JohtoPilotRoute31GoldBlocks)
    ; Source verified against provided reference branch: Gold GuideGentsHouse, 4x4.
    db MAP_REGION_JOHTO, JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID, JOHTO_GUIDE_GENTS_HOUSE_WIDTH, JOHTO_GUIDE_GENTS_HOUSE_HEIGHT
    dw JohtoGuideGentsHouseSourceBlocks
    db BANK(JohtoGuideGentsHouseSourceBlocks)
    db MAP_REGION_JOHTO, JOHTO_VIOLET_CITY_LOCAL_ID, JOHTO_VIOLET_CITY_WIDTH, JOHTO_VIOLET_CITY_HEIGHT
    dw JohtoPilotVioletGoldBlocks
    db BANK(JohtoPilotVioletGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID, JOHTO_ROUTE31_VIOLET_GATE_WIDTH, JOHTO_ROUTE31_VIOLET_GATE_HEIGHT
    dw JohtoPilotVioletGateGoldBlocks
    db BANK(JohtoPilotVioletGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_32_LOCAL_ID, JOHTO_ROUTE_32_WIDTH, JOHTO_ROUTE_32_HEIGHT
    dw JohtoPilotRoute32GoldBlocks
    db BANK(JohtoPilotRoute32GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID, JOHTO_ROUTE32_RUINS_GATE_WIDTH, JOHTO_ROUTE32_RUINS_GATE_HEIGHT
    dw JohtoPilotAlphSouthGateGoldBlocks
    db BANK(JohtoPilotAlphSouthGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_LOCAL_ID, JOHTO_RUINS_OF_ALPH_WIDTH, JOHTO_RUINS_OF_ALPH_HEIGHT
    dw JohtoPilotAlphOutsideGoldBlocks
    db BANK(JohtoPilotAlphOutsideGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID, JOHTO_ROUTE36_RUINS_GATE_WIDTH, JOHTO_ROUTE36_RUINS_GATE_HEIGHT
    dw JohtoPilotAlphNorthGateGoldBlocks
    db BANK(JohtoPilotAlphNorthGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_36_LOCAL_ID, JOHTO_ROUTE_36_WIDTH, JOHTO_ROUTE_36_HEIGHT
    dw JohtoPilotRoute36GoldBlocks
    db BANK(JohtoPilotRoute36GoldBlocks)
    ; Gold original bytes must not be confused with the compact runtime block indexes.
    db MAP_REGION_JOHTO, JOHTO_UNION_CAVE_1F_LOCAL_ID, JOHTO_UNION_CAVE_1F_WIDTH, JOHTO_UNION_CAVE_1F_HEIGHT
    dw JohtoUnionCave1FGoldBlocks
    db BANK(JohtoUnionCave1FGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_33_LOCAL_ID, JOHTO_ROUTE_33_WIDTH, JOHTO_ROUTE_33_HEIGHT
    dw JohtoRoute33GoldBlocks
    db BANK(JohtoRoute33GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_AZALEA_TOWN_LOCAL_ID, 20, 9
    dw JohtoSouthAzaleaTownGoldBlocks
    db BANK(JohtoSouthAzaleaTownGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ILEX_AZALEA_GATE_LOCAL_ID, 5, 4
    dw JohtoSouthIlexForestAzaleaGateGoldBlocks
    db BANK(JohtoSouthIlexForestAzaleaGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ILEX_FOREST_LOCAL_ID, 15, 27
    dw JohtoSouthIlexForestGoldBlocks
    db BANK(JohtoSouthIlexForestGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID, 5, 4
    dw JohtoSouthRoute34IlexForestGateGoldBlocks
    db BANK(JohtoSouthRoute34IlexForestGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_34_LOCAL_ID, 10, 27
    dw JohtoSouthRoute34GoldBlocks
    db BANK(JohtoSouthRoute34GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_CITY_LOCAL_ID, 20, 18
    dw JohtoSouthGoldenrodCityGoldBlocks
    db BANK(JohtoSouthGoldenrodCityGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID, JOHTO_ROUTE35_GATE_WIDTH, JOHTO_ROUTE35_GATE_HEIGHT
    dw JohtoNorthRoute35GoldenrodGateGoldBlocks
    db BANK(JohtoNorthRoute35GoldenrodGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_35_LOCAL_ID, JOHTO_ROUTE35_WIDTH, JOHTO_ROUTE35_HEIGHT
    dw JohtoNorthRoute35GoldBlocks
    db BANK(JohtoNorthRoute35GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_NATIONAL_PARK_LOCAL_ID, JOHTO_NATIONAL_PARK_WIDTH, JOHTO_NATIONAL_PARK_HEIGHT
    dw JohtoParkGoldBlocks
    db BANK(JohtoParkGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID, JOHTO_ROUTE35_PARK_GATE_WIDTH, JOHTO_ROUTE35_PARK_GATE_HEIGHT
    dw JohtoParkSouthGateGoldBlocks
    db BANK(JohtoParkSouthGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID, JOHTO_ROUTE36_PARK_GATE_WIDTH, JOHTO_ROUTE36_PARK_GATE_HEIGHT
    dw JohtoParkEastGateGoldBlocks
    db BANK(JohtoParkEastGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_37_LOCAL_ID, JOHTO_ROUTE37_WIDTH, JOHTO_ROUTE37_HEIGHT
    dw JohtoRoute37GoldBlocks
    db BANK(JohtoRoute37GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_CITY_LOCAL_ID, JOHTO_ECRUTEAK_WIDTH, JOHTO_ECRUTEAK_HEIGHT
    dw JohtoEcruteakGoldBlocks
    db BANK(JohtoEcruteakGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID, JOHTO_ROUTE_38_ECRUTEAK_GATE_WIDTH, JOHTO_ROUTE_38_ECRUTEAK_GATE_HEIGHT
    dw JohtoRoute38EcruteakGateGoldBlocks
    db BANK(JohtoRoute38EcruteakGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_38_LOCAL_ID, JOHTO_ROUTE_38_WIDTH, JOHTO_ROUTE_38_HEIGHT
    dw JohtoRoute38GoldBlocks
    db BANK(JohtoRoute38GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_39_LOCAL_ID, JOHTO_ROUTE_39_WIDTH, JOHTO_ROUTE_39_HEIGHT
    dw JohtoRoute39GoldBlocks
    db BANK(JohtoRoute39GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_CITY_LOCAL_ID, JOHTO_OLIVINE_CITY_WIDTH, JOHTO_OLIVINE_CITY_HEIGHT
    dw JohtoOlivineGoldBlocks
    db BANK(JohtoOlivineGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_40_LOCAL_ID, JOHTO_ROUTE_40_WIDTH, JOHTO_ROUTE_40_HEIGHT
    dw JohtoRoute40GoldBlocks
    db BANK(JohtoRoute40GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_41_LOCAL_ID, JOHTO_ROUTE_41_WIDTH, JOHTO_ROUTE_41_HEIGHT
    dw JohtoRoute41GoldBlocks
    db BANK(JohtoRoute41GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_CIANWOOD_CITY_LOCAL_ID, JOHTO_CIANWOOD_CITY_WIDTH, JOHTO_CIANWOOD_CITY_HEIGHT
    dw JohtoCianwoodGoldBlocks
    db BANK(JohtoCianwoodGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID, JOHTO_ROUTE_42_ECRUTEAK_GATE_WIDTH, JOHTO_ROUTE_42_ECRUTEAK_GATE_HEIGHT
    dw JohtoRoute42EcruteakGateGoldBlocks
    db BANK(JohtoRoute42EcruteakGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_42_LOCAL_ID, JOHTO_ROUTE_42_WIDTH, JOHTO_ROUTE_42_HEIGHT
    dw JohtoRoute42GoldBlocks
    db BANK(JohtoRoute42GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_MAHOGANY_TOWN_LOCAL_ID, JOHTO_MAHOGANY_TOWN_WIDTH, JOHTO_MAHOGANY_TOWN_HEIGHT
    dw JohtoMahoganyGoldBlocks
    db BANK(JohtoMahoganyGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID, JOHTO_ROUTE43_MAHOGANY_GATE_WIDTH, JOHTO_ROUTE43_MAHOGANY_GATE_HEIGHT
    dw JohtoRoute43MahoganyGateGoldBlocks
    db BANK(JohtoRoute43MahoganyGateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_43_LOCAL_ID, JOHTO_ROUTE_43_WIDTH, JOHTO_ROUTE_43_HEIGHT
    dw JohtoRoute43GoldBlocks
    db BANK(JohtoRoute43GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_43_GATE_LOCAL_ID, JOHTO_ROUTE43_GATE_WIDTH, JOHTO_ROUTE43_GATE_HEIGHT
    dw JohtoRoute43GateGoldBlocks
    db BANK(JohtoRoute43GateGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_LAKE_OF_RAGE_LOCAL_ID, JOHTO_LAKE_OF_RAGE_WIDTH, JOHTO_LAKE_OF_RAGE_HEIGHT
    dw JohtoLakeOfRageGoldBlocks
    db BANK(JohtoLakeOfRageGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_44_LOCAL_ID, JOHTO_ROUTE_44_WIDTH, JOHTO_ROUTE_44_HEIGHT
    dw JohtoRoute44GoldBlocks
    db BANK(JohtoRoute44GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_CITY_LOCAL_ID, JOHTO_BLACKTHORN_CITY_WIDTH, JOHTO_BLACKTHORN_CITY_HEIGHT
    dw JohtoBlackthornGoldBlocks
    db BANK(JohtoBlackthornGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_45_LOCAL_ID, 10, 45
    dw JohtoRoute45GoldBlocks
    db BANK(JohtoRoute45GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_46_LOCAL_ID, 10, 18
    dw JohtoRoute46GoldBlocks
    db BANK(JohtoRoute46GoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID, 5, 4
    dw JohtoRoute29Route46GateGoldBlocks
    db BANK(JohtoRoute29Route46GateGoldBlocks)
    ; Gold 5x4 source layout; runtime uses the converted Johto 5x4 shared interior.
    db MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoCherrygrovePokecenterGoldBlocks
    db BANK(JohtoCherrygrovePokecenterGoldBlocks)
    ; Gold Route32Pokecenter1F uses shared Pokecenter1F.blk byte-for-byte.
    ; Reuse the source Gold blocks (do not spend another ROMX copy).
    db MAP_REGION_JOHTO, JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoRoute32PokecenterGoldBlocks
    db BANK(JohtoRoute32PokecenterGoldBlocks)
    ; Gold AzaleaPokecenter1F preserves its independent source-asset identity.
    ; The 5x4 runtime blocks are still shared across all three centers.
    db MAP_REGION_JOHTO, JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoAzaleaPokecenterGoldBlocks
    db BANK(JohtoAzaleaPokecenterGoldBlocks)
    ; REF-335: VioletPokecenter1F uses Gold shared Pokecenter1F layout.
    db MAP_REGION_JOHTO, JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoVioletPokecenterGoldBlocks
    db BANK(JohtoVioletPokecenterGoldBlocks)
    ; REF-335: GoldenrodPokecenter1F uses Gold shared Pokecenter1F layout.
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoGoldenrodPokecenterGoldBlocks
    db BANK(JohtoGoldenrodPokecenterGoldBlocks)
    ; REF-336: Ecruteak Center uses source-exact Gold 5x4 Pokecenter1F.
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoEcruteakPokecenterGoldBlocks
    db BANK(JohtoEcruteakPokecenterGoldBlocks)
    ; REF-336: Olivine Center uses source-exact Gold 5x4 Pokecenter1F.
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoOlivinePokecenterGoldBlocks
    db BANK(JohtoOlivinePokecenterGoldBlocks)
    ; REF-336: Cianwood Center uses source-exact Gold 5x4 Pokecenter1F.
    db MAP_REGION_JOHTO, JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoCianwoodPokecenterGoldBlocks
    db BANK(JohtoCianwoodPokecenterGoldBlocks)
    ; REF-336: Mahogany Center uses source-exact Gold 5x4 Pokecenter1F.
    db MAP_REGION_JOHTO, JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoMahoganyPokecenterGoldBlocks
    db BANK(JohtoMahoganyPokecenterGoldBlocks)
    ; REF-338: Gold Blackthorn Center is the same 5x4 source, unique stable ID85.
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoBlackthornPokecenterGoldBlocks
    db BANK(JohtoBlackthornPokecenterGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_UNION_CAVE_B1F_LOCAL_ID, JOHTO_UNION_CAVE_1F_WIDTH, JOHTO_UNION_CAVE_1F_HEIGHT
    dw JohtoUnionCaveB1FGoldBlocks
    db BANK(JohtoUnionCaveB1FGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_UNION_CAVE_B2F_LOCAL_ID, JOHTO_UNION_CAVE_1F_WIDTH, JOHTO_UNION_CAVE_1F_HEIGHT
    dw JohtoUnionCaveB2FGoldBlocks
    db BANK(JohtoUnionCaveB2FGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID, JOHTO_SLOWPOKE_WELL_B1F_WIDTH, JOHTO_SLOWPOKE_WELL_B1F_HEIGHT
    dw JohtoSlowpokeWellB1FGoldBlocks
    db BANK(JohtoSlowpokeWellB1FGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID, JOHTO_SLOWPOKE_WELL_B2F_WIDTH, JOHTO_SLOWPOKE_WELL_B2F_HEIGHT
    dw JohtoSlowpokeWellB2FGoldBlocks
    db BANK(JohtoSlowpokeWellB2FGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_BURNED_TOWER_1F_LOCAL_ID, 10, 9
    dw JohtoBurnedTower1FGoldBlocks
    db BANK(JohtoBurnedTower1FGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_BURNED_TOWER_B1F_LOCAL_ID, JOHTO_BURNED_TOWER_B1F_WIDTH, JOHTO_BURNED_TOWER_B1F_HEIGHT
    dw JohtoBurnedTowerB1FGoldBlocks
    db BANK(JohtoBurnedTowerB1FGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID, JOHTO_DARK_CAVE_WIDTH, JOHTO_DARK_CAVE_HEIGHT
    dw JohtoDarkCaveVioletGoldBlocks
    db BANK(JohtoDarkCaveVioletGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID, JOHTO_DARK_CAVE_BLACKTHORN_WIDTH, JOHTO_DARK_CAVE_BLACKTHORN_HEIGHT
    dw JohtoDarkCaveBlackthornGoldBlocks
    db BANK(JohtoDarkCaveBlackthornGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ICE_PATH_1F_LOCAL_ID, JOHTO_ICE_PATH_1F_WIDTH, JOHTO_ICE_PATH_1F_HEIGHT
    dw JohtoIcePath1FSourceGoldBlocks
    db BANK(JohtoIcePath1FSourceGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_ICE_PATH_B1F_LOCAL_ID, 10, 18
    dw JohtoIcePathB1FSourceGoldBlocks367K
    db BANK(JohtoIcePathB1FSourceGoldBlocks367K)
    db MAP_REGION_JOHTO, JOHTO_ICE_PATH_B2F_MAHOGANY_SIDE_LOCAL_ID, 10, 9
    dw JohtoIcePathB2FMahoganySourceGoldBlocks368A
    db BANK(JohtoIcePathB2FMahoganySourceGoldBlocks368A)
    db MAP_REGION_JOHTO, JOHTO_ICE_PATH_B3F_LOCAL_ID, 10, 9
    dw JohtoIcePathB3FSourceGoldBlocks368B
    db BANK(JohtoIcePathB3FSourceGoldBlocks368B)
    db MAP_REGION_JOHTO, JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID, 5, 9
    dw JohtoIcePathB2FBlackthornSourceGoldBlocks368C
    db BANK(JohtoIcePathB2FBlackthornSourceGoldBlocks368C)
    ; REF-374L active slot70 physical source (not connected by a seamless edge)
    db MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID, 20, 18
    dw JohtoMtMortarOutsideSourceGoldBlocks374L
    db BANK(JohtoMtMortarOutsideSourceGoldBlocks374L)
    ; REF-374N append-only slot71: original Gold Mt Mortar inner 1F
    db MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID, 20, 27
    dw JohtoMtMortarInsideSourceGoldBlocks374N
    db BANK(JohtoMtMortarInsideSourceGoldBlocks374N)
    ; REF-374O append-only slot72/73 Gold Mt Mortar 2F and B1F
    db MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID, 20, 18
    dw JohtoMtMortar2FSourceGoldBlocks374O
    db BANK(JohtoMtMortar2FSourceGoldBlocks374O)
    db MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID, 20, 18
    dw JohtoMtMortarB1FSourceGoldBlocks374O
    db BANK(JohtoMtMortarB1FSourceGoldBlocks374O)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_NW_LOCAL_ID, 5, 9
    dw JohtoWhirlNWRuntimeBlocks376G
    db BANK(JohtoWhirlNWRuntimeBlocks376G)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_NE_LOCAL_ID, 10, 9
    dw JohtoWhirlNERuntimeBlocks376H
    db BANK(JohtoWhirlNERuntimeBlocks376H)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_SW_LOCAL_ID, 10, 9
    dw JohtoWhirlSWRuntimeBlocks376H
    db BANK(JohtoWhirlSWRuntimeBlocks376H)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_SE_LOCAL_ID, 5, 9
    dw JohtoWhirlSERuntimeBlocks376H
    db BANK(JohtoWhirlSERuntimeBlocks376H)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID, 5, 9
    dw JohtoWhirlCaveRuntimeBlocks376I
    db BANK(JohtoWhirlCaveRuntimeBlocks376I)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID, 20, 18
    dw JohtoWhirlB1FRuntimeBlocks376I
    db BANK(JohtoWhirlB1FRuntimeBlocks376I)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID, 10, 18
    dw JohtoWhirlB2FRuntimeBlocks376J
    db BANK(JohtoWhirlB2FRuntimeBlocks376J)
    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID, 10, 9
    dw JohtoWhirlLugiaRuntimeBlocks376K
    db BANK(JohtoWhirlLugiaRuntimeBlocks376K)
    db MAP_REGION_JOHTO, JOHTO_DRAGONS_DEN_1F_LOCAL_ID, 5, 9
    dw JohtoDragonsDen1FRuntimeBlocks379B
    db BANK(JohtoDragonsDen1FRuntimeBlocks379B)
    db MAP_REGION_JOHTO, JOHTO_DRAGONS_DEN_B1F_LOCAL_ID, 20, 18
    dw JohtoDragonsDenB1FRuntimeBlocks379B
    db BANK(JohtoDragonsDenB1FRuntimeBlocks379B)
    db MAP_REGION_JOHTO, JOHTO_DRAGON_SHRINE_LOCAL_ID, 5, 5
    dw JohtoDragonShrineRuntimeBlocks379C
    db BANK(JohtoDragonShrineRuntimeBlocks379C)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID, 40, 9
    dw JohtoRoute27OriginalCrystalBlocks380D
    db BANK(JohtoRoute27OriginalCrystalBlocks380D)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute27HouseBlocks380B
    db BANK(JohtoRoute27HouseBlocks380B)
    db MAP_REGION_JOHTO, JOHTO_TOHJO_FALLS_LOCAL_ID, 15, 9
    dw JohtoTohjoFallsBlocks380B
    db BANK(JohtoTohjoFallsBlocks380B)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, 10, 54
    dw JohtoRoute26OriginalBlocks381D
    db BANK(JohtoRoute26OriginalBlocks381D)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
    db MAP_REGION_JOHTO, JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 10, 9
    dw JohtoVictoryRoadGateBlocks381B
    db BANK(JohtoVictoryRoadGateBlocks381B)
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_LOCAL_ID, 10, 36
    dw JohtoVictoryRoadOriginal383C
    db BANK(JohtoVictoryRoadOriginal383C)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_23_LOCAL_ID, 10, 9
    dw JohtoRoute23Blocks383E
    db BANK(JohtoRoute23Blocks383E)
    db MAP_REGION_JOHTO, JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID, 9, 7
    dw JohtoIndigoPlateauBlocks384B
    db BANK(JohtoIndigoPlateauBlocks384B)
    db MAP_REGION_JOHTO, JOHTO_WILLS_ROOM_LOCAL_ID, 5, 9
    dw JohtoWillsRoom384EOriginal
    db BANK(JohtoWillsRoom384EOriginal)
    db MAP_REGION_JOHTO, JOHTO_KOGAS_ROOM_LOCAL_ID, 5, 9
    dw JohtoKogasRoom384EOriginal
    db BANK(JohtoKogasRoom384EOriginal)
    db MAP_REGION_JOHTO, JOHTO_BRUNOS_ROOM_LOCAL_ID, 5, 9
    dw JohtoBrunosRoom384EOriginal
    db BANK(JohtoBrunosRoom384EOriginal)
    db MAP_REGION_JOHTO, JOHTO_KARENS_ROOM_LOCAL_ID, 5, 9
    dw JohtoKarensRoom384EOriginal
    db BANK(JohtoKarensRoom384EOriginal)
    db MAP_REGION_JOHTO, JOHTO_LANCES_ROOM_LOCAL_ID, 5, 12
    dw JohtoLancesRoom384EOriginal
    db BANK(JohtoLancesRoom384EOriginal)
    db MAP_REGION_JOHTO, JOHTO_HALL_OF_FAME_LOCAL_ID, 5, 7
    dw JohtoHallOfFame384EOriginal
    db BANK(JohtoHallOfFame384EOriginal)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_28_LOCAL_ID, 20, 9
    dw JohtoRoute28385BBlocks
    db BANK(JohtoRoute28385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID, 20, 18
    dw JohtoSilverCaveOutside385BBlocks
    db BANK(JohtoSilverCaveOutside385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID, 5, 4
    dw JohtoSilverCavePokecenter1F385BBlocks
    db BANK(JohtoSilverCavePokecenter1F385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute28SteelWingHouse385BBlocks
    db BANK(JohtoRoute28SteelWingHouse385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID, 10, 18
    dw JohtoSilverCaveRoom1385BBlocks
    db BANK(JohtoSilverCaveRoom1385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID, 15, 18
    dw JohtoSilverCaveRoom2385BBlocks
    db BANK(JohtoSilverCaveRoom2385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_ROOM_3_LOCAL_ID, 10, 18
    dw JohtoSilverCaveRoom3385BBlocks
    db BANK(JohtoSilverCaveRoom3385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID, 10, 9
    dw JohtoSilverCaveItemRooms385BBlocks
    db BANK(JohtoSilverCaveItemRooms385BBlocks)
    db MAP_REGION_JOHTO, JOHTO_SPROUT_TOWER_1F_LOCAL_ID, 10, 8
    dw JohtoSproutTower1FRuntimeBlocks
    db BANK(JohtoSproutTower1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_SPROUT_TOWER_2F_LOCAL_ID, 10, 8
    dw JohtoSproutTower2FRuntimeBlocks
    db BANK(JohtoSproutTower2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_SPROUT_TOWER_3F_LOCAL_ID, 10, 8
    dw JohtoSproutTower3FRuntimeBlocks
    db BANK(JohtoSproutTower3FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID, 10, 9
    dw JohtoEcruteakTinTowerEntranceRuntimeBlocks
    db BANK(JohtoEcruteakTinTowerEntranceRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID, 4, 4
    dw JohtoEcruteakTinTowerBackEntranceRuntimeBlocks
    db BANK(JohtoEcruteakTinTowerBackEntranceRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_1F_LOCAL_ID, 10, 9
    dw JohtoTinTower1FRuntimeBlocks
    db BANK(JohtoTinTower1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_2F_LOCAL_ID, 10, 9
    dw JohtoTinTower2FRuntimeBlocks
    db BANK(JohtoTinTower2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_3F_LOCAL_ID, 10, 9
    dw JohtoTinTower3FRuntimeBlocks
    db BANK(JohtoTinTower3FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_4F_LOCAL_ID, 10, 9
    dw JohtoTinTower4FRuntimeBlocks
    db BANK(JohtoTinTower4FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_5F_LOCAL_ID, 10, 9
    dw JohtoTinTower5FRuntimeBlocks
    db BANK(JohtoTinTower5FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_6F_LOCAL_ID, 10, 9
    dw JohtoTinTower6FRuntimeBlocks
    db BANK(JohtoTinTower6FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_7F_LOCAL_ID, 10, 9
    dw JohtoTinTower7FRuntimeBlocks
    db BANK(JohtoTinTower7FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_8F_LOCAL_ID, 10, 9
    dw JohtoTinTower8FRuntimeBlocks
    db BANK(JohtoTinTower8FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_9F_LOCAL_ID, 10, 9
    dw JohtoTinTower9FRuntimeBlocks
    db BANK(JohtoTinTower9FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIN_TOWER_ROOF_LOCAL_ID, 10, 9
    dw JohtoTinTowerRoofRuntimeBlocks
    db BANK(JohtoTinTowerRoofRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID, 10, 9
    dw JohtoOlivineLighthouse1FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_LIGHTHOUSE_2F_LOCAL_ID, 10, 9
    dw JohtoOlivineLighthouse2FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_LIGHTHOUSE_3F_LOCAL_ID, 10, 9
    dw JohtoOlivineLighthouse3FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse3FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_LIGHTHOUSE_4F_LOCAL_ID, 10, 9
    dw JohtoOlivineLighthouse4FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse4FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_LIGHTHOUSE_5F_LOCAL_ID, 10, 9
    dw JohtoOlivineLighthouse5FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse5FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID, 10, 9
    dw JohtoOlivineLighthouse6FRuntimeBlocks
    db BANK(JohtoOlivineLighthouse6FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID, 4, 4
    dw JohtoRuinsOfAlphResearchCenterRuntimeBlocks
    db BANK(JohtoRuinsOfAlphResearchCenterRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID, 4, 5
    dw JohtoRuinsOfAlphKabutoChamberOriginalBlocks
    db BANK(JohtoRuinsOfAlphKabutoChamberOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID, 4, 5
    dw JohtoRuinsOfAlphOmanyteChamberOriginalBlocks
    db BANK(JohtoRuinsOfAlphOmanyteChamberOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID, 4, 5
    dw JohtoRuinsOfAlphAerodactylChamberOriginalBlocks
    db BANK(JohtoRuinsOfAlphAerodactylChamberOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID, 4, 5
    dw JohtoRuinsOfAlphHoOhChamberOriginalBlocks
    db BANK(JohtoRuinsOfAlphHoOhChamberOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID, 10, 14
    dw JohtoRuinsOfAlphInnerChamberRuntimeBlocks
    db BANK(JohtoRuinsOfAlphInnerChamberRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_MAHOGANY_MART_1F_LOCAL_ID, 4, 4
    dw JohtoMahoganyMart1FOriginalBlocks
    db BANK(JohtoMahoganyMart1FOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID, 15, 9
    dw JohtoTeamRocketBaseB1FRuntimeBlocks
    db BANK(JohtoTeamRocketBaseB1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TEAM_ROCKET_BASE_B2F_LOCAL_ID, 15, 9
    dw JohtoTeamRocketBaseB2FOriginalBlocks
    db BANK(JohtoTeamRocketBaseB2FOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID, 15, 9
    dw JohtoTeamRocketBaseB3FOriginalBlocks
    db BANK(JohtoTeamRocketBaseB3FOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_RADIO_TOWER_1F_LOCAL_ID, 9, 4
    dw JohtoRadioTower1FRuntimeBlocks
    db BANK(JohtoRadioTower1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RADIO_TOWER_2F_LOCAL_ID, 9, 4
    dw JohtoRadioTower2FRuntimeBlocks
    db BANK(JohtoRadioTower2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RADIO_TOWER_3F_LOCAL_ID, 9, 4
    dw JohtoRadioTower3FOriginalBlocks
    db BANK(JohtoRadioTower3FOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_RADIO_TOWER_4F_LOCAL_ID, 9, 4
    dw JohtoRadioTower4FRuntimeBlocks
    db BANK(JohtoRadioTower4FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RADIO_TOWER_5F_LOCAL_ID, 9, 4
    dw JohtoRadioTower5FRuntimeBlocks
    db BANK(JohtoRadioTower5FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID, 15, 18
    dw JohtoGoldenrodUndergroundRuntimeBlocks
    db BANK(JohtoGoldenrodUndergroundRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID, 15, 18
    dw JohtoGoldenrodUndergroundSwitchRoomEntrancesOriginalBlocks
    db BANK(JohtoGoldenrodUndergroundSwitchRoomEntrancesOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID, 10, 9
    dw JohtoGoldenrodDeptStoreB1FOriginalBlocks
    db BANK(JohtoGoldenrodDeptStoreB1FOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID, 10, 9
    dw JohtoGoldenrodUndergroundWarehouseRuntimeBlocks
    db BANK(JohtoGoldenrodUndergroundWarehouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID, 8, 4
    dw JohtoGoldenrodDeptStore1FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID, 8, 4
    dw JohtoGoldenrodDeptStore2FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_3F_LOCAL_ID, 8, 4
    dw JohtoGoldenrodDeptStore3FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore3FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_4F_LOCAL_ID, 8, 4
    dw JohtoGoldenrodDeptStore4FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore4FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_5F_LOCAL_ID, 8, 4
    dw JohtoGoldenrodDeptStore5FRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStore5FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID, 8, 4
    dw JohtoGoldenrodDeptStore6FGoldOriginal409A
    db BANK(JohtoGoldenrodDeptStore6FGoldOriginal409A)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID, 2, 2
    dw JohtoGoldenrodDeptStoreElevatorRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStoreElevatorRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_PORT_LOCAL_ID, 10, 18
    dw JohtoOlivinePortRuntimeBlocks
    db BANK(JohtoOlivinePortRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID, 10, 9
    dw JohtoOlivinePortPassageRuntimeBlocks
    db BANK(JohtoOlivinePortPassageRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_VERMILION_PORT_LOCAL_ID, 10, 18
    dw JohtoVermilionPortRuntimeBlocks
    db BANK(JohtoVermilionPortRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_FAST_SHIP_1F_LOCAL_ID, 16, 9
    dw JohtoFastShip1FRuntimeBlocks
    db BANK(JohtoFastShip1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID, 4, 16
    dw JohtoFastShipCabins_NNW_NNE_NERuntimeBlocks
    db BANK(JohtoFastShipCabins_NNW_NNE_NERuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID, 4, 16
    dw JohtoFastShipCabins_SW_SSW_NWRuntimeBlocks
    db BANK(JohtoFastShipCabins_SW_SSW_NWRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID, 5, 17
    dw JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeBlocks
    db BANK(JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_FAST_SHIP_B1F_LOCAL_ID, 16, 8
    dw JohtoFastShipB1FRuntimeBlocks
    db BANK(JohtoFastShipB1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID, 10, 9
    dw JohtoVermilionPortPassageRuntimeBlocks
    db BANK(JohtoVermilionPortPassageRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_VIOLET_GYM_LOCAL_ID, 5, 8
    dw JohtoVioletGymRuntimeBlocks
    db BANK(JohtoVioletGymRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_AZALEA_GYM_LOCAL_ID, 5, 8
    dw JohtoAzaleaGymRuntimeBlocks
    db BANK(JohtoAzaleaGymRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_GYM_LOCAL_ID, 10, 9
    dw JohtoGoldenrodGymRuntimeBlocks
    db BANK(JohtoGoldenrodGymRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_GYM_LOCAL_ID, 5, 9
    dw JohtoEcruteakGymRuntimeBlocks
    db BANK(JohtoEcruteakGymRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CIANWOOD_GYM_LOCAL_ID, 5, 9
    dw JohtoCianwoodGymRuntimeBlocks
    db BANK(JohtoCianwoodGymRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_GYM_LOCAL_ID, 5, 8
    dw JohtoOlivineGymRuntimeBlocks
    db BANK(JohtoOlivineGymRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_MAHOGANY_GYM_LOCAL_ID, 5, 9
    dw JohtoMahoganyGymRuntimeBlocks
    db BANK(JohtoMahoganyGymRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID, 5, 9
    dw JohtoBlackthornGym1FRuntimeOriginalBlocks
    db BANK(JohtoBlackthornGym1FRuntimeOriginalBlocks)
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID, 5, 9
    dw JohtoBlackthornGym2FRuntimeBlocks
    db BANK(JohtoBlackthornGym2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ELMS_LAB_LOCAL_ID, 5, 6
    dw JohtoElmsLabRuntimeBlocks
    db BANK(JohtoElmsLabRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID, 5, 4
    dw JohtoPlayersHouse1FRuntimeBlocks
    db BANK(JohtoPlayersHouse1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID, 4, 3
    dw JohtoPlayersHouse2FRuntimeBlocks
    db BANK(JohtoPlayersHouse2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoPlayersNeighborsHouseRuntimeBlocks
    db BANK(JohtoPlayersNeighborsHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ELMS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoElmsHouseRuntimeBlocks
    db BANK(JohtoElmsHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_MART_LOCAL_ID, 6, 4
    dw JohtoCherrygroveMartRuntimeBlocks
    db BANK(JohtoCherrygroveMartRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoCherrygroveGymSpeechHouseRuntimeBlocks
    db BANK(JohtoCherrygroveGymSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoCherrygroveEvolutionSpeechHouseRuntimeBlocks
    db BANK(JohtoCherrygroveEvolutionSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute30BerryHouseRuntimeBlocks
    db BANK(JohtoRoute30BerryHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoMrPokemonsHouseRuntimeBlocks
    db BANK(JohtoMrPokemonsHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_VIOLET_MART_LOCAL_ID, 6, 4
    dw JohtoVioletMartRuntimeBlocks
    db BANK(JohtoVioletMartRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID, 4, 8
    dw JohtoEarlsPokemonAcademyRuntimeBlocks
    db BANK(JohtoEarlsPokemonAcademyRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoVioletNicknameSpeechHouseRuntimeBlocks
    db BANK(JohtoVioletNicknameSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID, 4, 4
    dw JohtoVioletKylesHouseRuntimeBlocks
    db BANK(JohtoVioletKylesHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CHARCOAL_KILN_LOCAL_ID, 4, 4
    dw JohtoCharcoalKilnRuntimeBlocks
    db BANK(JohtoCharcoalKilnRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_AZALEA_MART_LOCAL_ID, 6, 4
    dw JohtoAzaleaMartRuntimeBlocks
    db BANK(JohtoAzaleaMartRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_KURTS_HOUSE_LOCAL_ID, 8, 4
    dw JohtoKurtsHouseRuntimeBlocks
    db BANK(JohtoKurtsHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID, 4, 4
    dw JohtoGoldenrodBikeShopRuntimeBlocks
    db BANK(JohtoGoldenrodBikeShopRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID, 4, 4
    dw JohtoGoldenrodHappinessRaterRuntimeBlocks
    db BANK(JohtoGoldenrodHappinessRaterRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoBillsFamilysHouseRuntimeBlocks
    db BANK(JohtoBillsFamilysHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID, 10, 9
    dw JohtoGoldenrodMagnetTrainStationRuntimeBlocks
    db BANK(JohtoGoldenrodMagnetTrainStationRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID, 4, 4
    dw JohtoGoldenrodFlowerShopRuntimeBlocks
    db BANK(JohtoGoldenrodFlowerShopRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoGoldenrodPPSpeechHouseRuntimeBlocks
    db BANK(JohtoGoldenrodPPSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID, 4, 4
    dw JohtoGoldenrodNameRaterRuntimeBlocks
    db BANK(JohtoGoldenrodNameRaterRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID, 10, 7
    dw JohtoGoldenrodGameCornerRuntimeBlocks
    db BANK(JohtoGoldenrodGameCornerRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_DAY_CARE_LOCAL_ID, 5, 4
    dw JohtoDayCareRuntimeBlocks
    db BANK(JohtoDayCareRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoEcruteakLugiaSpeechHouseRuntimeBlocks
    db BANK(JohtoEcruteakLugiaSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_DANCE_THEATER_LOCAL_ID, 6, 7
    dw JohtoDanceTheaterRuntimeBlocks
    db BANK(JohtoDanceTheaterRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_MART_LOCAL_ID, 6, 4
    dw JohtoEcruteakMartRuntimeBlocks
    db BANK(JohtoEcruteakMartRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID, 4, 4
    dw JohtoEcruteakItemfinderHouseRuntimeBlocks
    db BANK(JohtoEcruteakItemfinderHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoOlivineTimsHouseRuntimeBlocks
    db BANK(JohtoOlivineTimsHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID, 4, 4
    dw JohtoOlivineHouseBetaRuntimeBlocks
    db BANK(JohtoOlivineHouseBetaRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoOlivinePunishmentSpeechHouseRuntimeBlocks
    db BANK(JohtoOlivinePunishmentSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID, 4, 4
    dw JohtoOlivineGoodRodHouseRuntimeBlocks
    db BANK(JohtoOlivineGoodRodHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_CAFE_LOCAL_ID, 4, 4
    dw JohtoOlivineCafeRuntimeBlocks
    db BANK(JohtoOlivineCafeRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_MART_LOCAL_ID, 6, 4
    dw JohtoOlivineMartRuntimeBlocks
    db BANK(JohtoOlivineMartRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_39_BARN_LOCAL_ID, 4, 4
    dw JohtoRoute39BarnRuntimeBlocks
    db BANK(JohtoRoute39BarnRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute39FarmhouseRuntimeBlocks
    db BANK(JohtoRoute39FarmhouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_MANIAS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoManiasHouseRuntimeBlocks
    db BANK(JohtoManiasHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CIANWOOD_PHARMACY_LOCAL_ID, 4, 4
    dw JohtoCianwoodPharmacyRuntimeBlocks
    db BANK(JohtoCianwoodPharmacyRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID, 4, 4
    dw JohtoCianwoodPhotoStudioRuntimeBlocks
    db BANK(JohtoCianwoodPhotoStudioRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoCianwoodLugiaSpeechHouseRuntimeBlocks
    db BANK(JohtoCianwoodLugiaSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoMahoganyRedGyaradosSpeechHouseRuntimeBlocks
    db BANK(JohtoMahoganyRedGyaradosSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID, 4, 4
    dw JohtoLakeOfRageHiddenPowerHouseRuntimeBlocks
    db BANK(JohtoLakeOfRageHiddenPowerHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID, 4, 4
    dw JohtoLakeOfRageMagikarpHouseRuntimeBlocks
    db BANK(JohtoLakeOfRageMagikarpHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID, 4, 4
    dw JohtoBlackthornDragonSpeechHouseRuntimeBlocks
    db BANK(JohtoBlackthornDragonSpeechHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoBlackthornEmysHouseRuntimeBlocks
    db BANK(JohtoBlackthornEmysHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_MART_LOCAL_ID, 6, 4
    dw JohtoBlackthornMartRuntimeBlocks
    db BANK(JohtoBlackthornMartRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoMoveDeletersHouseRuntimeBlocks
    db BANK(JohtoMoveDeletersHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_NATIONAL_PARK_BUG_CONTEST_LOCAL_ID, JOHTO_NATIONAL_PARK_WIDTH, JOHTO_NATIONAL_PARK_HEIGHT
    dw JohtoParkGoldBlocks
    db BANK(JohtoParkGoldBlocks)
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID, 8, 4
    dw JohtoGoldenrodDeptStoreRoofRuntimeBlocks
    db BANK(JohtoGoldenrodDeptStoreRoofRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_POKE_SEERS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoPokeSeersHouseRuntimeBlocks
    db BANK(JohtoPokeSeersHouseRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID, 5, 4
    dw JohtoRoute40BattleTowerGateCrystalBlocks
    db BANK(JohtoRoute40BattleTowerGateCrystalBlocks)
    db MAP_REGION_JOHTO, JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID, 10, 14
    dw JohtoBattleTowerOutsideRuntimeBlocks
    db BANK(JohtoBattleTowerOutsideRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BATTLE_TOWER_1F_LOCAL_ID, 8, 5
    dw JohtoBattleTower1FRuntimeBlocks
    db BANK(JohtoBattleTower1FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID, 2, 2
    dw JohtoBattleTowerElevatorRuntimeBlocks
    db BANK(JohtoBattleTowerElevatorRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID, 11, 2
    dw JohtoBattleTowerHallwayRuntimeBlocks
    db BANK(JohtoBattleTowerHallwayRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID, 4, 4
    dw JohtoBattleTowerBattleRoomRuntimeBlocks
    db BANK(JohtoBattleTowerBattleRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID, 5, 4
    dw JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_KABUTO_WORD_ROOM_LOCAL_ID, 7, 10
    dw JohtoRuinsOfAlphKabutoWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphKabutoWordRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_OMANYTE_ITEM_ROOM_LOCAL_ID, 5, 4
    dw JohtoRuinsOfAlphOmanyteItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphOmanyteItemRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_OMANYTE_WORD_ROOM_LOCAL_ID, 8, 10
    dw JohtoRuinsOfAlphOmanyteWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphOmanyteWordRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_AERODACTYL_ITEM_ROOM_LOCAL_ID, 5, 4
    dw JohtoRuinsOfAlphAerodactylItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphAerodactylItemRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_AERODACTYL_WORD_ROOM_LOCAL_ID, 7, 10
    dw JohtoRuinsOfAlphAerodactylWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphAerodactylWordRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_HO_OH_ITEM_ROOM_LOCAL_ID, 5, 4
    dw JohtoRuinsOfAlphHoOhItemRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphHoOhItemRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID, 12, 10
    dw JohtoRuinsOfAlphHoOhWordRoomRuntimeBlocks
    db BANK(JohtoRuinsOfAlphHoOhWordRoomRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_POKECENTER_2F_LOCAL_ID, 8, 4
    dw JohtoPokecenter2FRuntimeBlocks
    db BANK(JohtoPokecenter2FRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TRADE_CENTER_LOCAL_ID, 5, 4
    dw JohtoTradeCenterRuntimeBlocks
    db BANK(JohtoTradeCenterRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_COLOSSEUM_LOCAL_ID, 5, 4
    dw JohtoColosseumRuntimeBlocks
    db BANK(JohtoColosseumRuntimeBlocks)
    db MAP_REGION_JOHTO, JOHTO_TIME_CAPSULE_LOCAL_ID, 5, 4
    dw JohtoTimeCapsuleRuntimeBlocks
    db BANK(JohtoTimeCapsuleRuntimeBlocks)
JohtoPilotSourceRecordsEnd::
ASSERT JohtoPilotSourceRecordsEnd - JohtoPilotSourceRecords == JOHTO_PILOT_SOURCE_COUNT * JOHTO_PILOT_SOURCE_RECORD_BYTES

; Region-aware adjacency registry, valid for WEST/EAST/NORTH/SOUTH.
; One row: source region, source local ID (Kanto mapconst for Kanto), direction,
; target region, target local ID. Six bidirectional pairs are registered,
; including the preview-only Route31/Violet outdoor seam.
; A future Kanto↔Johto seam must be explicitly registered both ways.
JohtoPilotSourceConnections::
    db MAP_REGION_JOHTO, JOHTO_NEW_BARK_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_29_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_29_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_NEW_BARK_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_29_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_29_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ROUTE_30_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_30_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_CHERRYGROVE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_30_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ROUTE_31_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_31_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_30_LOCAL_ID
    ; Preview seam is structurally registered but direction-movement remains
    ; blocked by JohtoPilotIsClosedOutdoorEdge; passage uses gate collision Warps.
    db MAP_REGION_JOHTO, JOHTO_ROUTE_31_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_VIOLET_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VIOLET_CITY_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_31_LOCAL_ID
    ; Gold south/north seam (offset 0); only lane x14/15 is traversable.
    db MAP_REGION_JOHTO, JOHTO_VIOLET_CITY_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_32_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_32_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_VIOLET_CITY_LOCAL_ID
    ; Route33/Azalea and Route34/Goldenrod are same-tileset Gold seams.
    db MAP_REGION_JOHTO, JOHTO_ROUTE_33_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_AZALEA_TOWN_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_AZALEA_TOWN_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_33_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_34_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_GOLDENROD_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_GOLDENROD_CITY_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_34_LOCAL_ID
    ; SEAM-289: verified Gold Route35/36 + Route36/Violet direct edges.
    db MAP_REGION_JOHTO, JOHTO_ROUTE_35_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ROUTE_36_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_36_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_35_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_36_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_VIOLET_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VIOLET_CITY_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_36_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_36_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ROUTE_37_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_37_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_36_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_37_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ECRUTEAK_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_CITY_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_37_LOCAL_ID
    ; West corridor visual topology and direct outdoor movement seams.
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_CITY_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_38_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_38_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ECRUTEAK_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_38_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_39_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_39_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_38_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_39_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_OLIVINE_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_CITY_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ROUTE_39_LOCAL_ID
    ; MAP-299: completed Gold sea chain, reciprocal and source-audited.
    db MAP_REGION_JOHTO, JOHTO_OLIVINE_CITY_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_40_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_40_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_OLIVINE_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_40_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_41_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_41_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ROUTE_40_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_41_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_CIANWOOD_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_CIANWOOD_CITY_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_41_LOCAL_ID
    ; MAP-300: east topology. Ecruteak/Route42 direct edge is preview-only; travel uses gate Warps.
    db MAP_REGION_JOHTO, JOHTO_ECRUTEAK_CITY_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_42_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_42_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ECRUTEAK_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_42_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_MAHOGANY_TOWN_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_MAHOGANY_TOWN_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_42_LOCAL_ID
    ; DEV-321: Gold Route43 <-> Lake of Rage north/south seam, offsets -5/+5 blocks.
    db MAP_REGION_JOHTO, JOHTO_ROUTE_43_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_LAKE_OF_RAGE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_LAKE_OF_RAGE_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_43_LOCAL_ID
    ; DEV-324: Gold Mahogany EAST <-> Route44 WEST, offset 0.
    db MAP_REGION_JOHTO, JOHTO_MAHOGANY_TOWN_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_44_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_44_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_MAHOGANY_TOWN_LOCAL_ID
    ; DEV-326: Gold Route44 EAST <-> Blackthorn City WEST, +9 / -9 block offsets.
    db MAP_REGION_JOHTO, JOHTO_ROUTE_44_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_BLACKTHORN_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_CITY_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_44_LOCAL_ID
    ; DEV-328: source-accurate southern physical routes and preview-only Route46/Route29.
    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_CITY_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_45_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_45_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_BLACKTHORN_CITY_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_45_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_46_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_46_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_45_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_46_LOCAL_ID, SOUTH, MAP_REGION_JOHTO, JOHTO_ROUTE_29_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_29_LOCAL_ID, NORTH, MAP_REGION_JOHTO, JOHTO_ROUTE_46_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_NEW_BARK_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_NEW_BARK_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_28_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_28_LOCAL_ID
JohtoPilotSourceConnectionsEnd::
ASSERT JohtoPilotSourceConnectionsEnd - JohtoPilotSourceConnections == JOHTO_PILOT_SOURCE_CONNECTION_COUNT * JOHTO_PILOT_CONNECTION_BYTES

JohtoPilotNewBarkGoldBlocks::
    INCBIN "maps/johto_pilot/NewBarkTown.gold.blk"
JohtoPilotNewBarkGoldBlocksEnd::
ASSERT JohtoPilotNewBarkGoldBlocksEnd - JohtoPilotNewBarkGoldBlocks == 10 * 9
JohtoPilotRoute29GoldBlocks::
    INCBIN "maps/johto_pilot/Route29.gold.blk"
JohtoPilotRoute29GoldBlocksEnd::
ASSERT JohtoPilotRoute29GoldBlocksEnd - JohtoPilotRoute29GoldBlocks == 30 * 9
JohtoPilotCherrygroveGoldBlocks::
    INCBIN "maps/johto_pilot/CherrygroveCity.gold.blk"
JohtoPilotCherrygroveGoldBlocksEnd::
ASSERT JohtoPilotCherrygroveGoldBlocksEnd - JohtoPilotCherrygroveGoldBlocks == 20 * 9
JohtoPilotRoute30GoldBlocks::
    INCBIN "maps/johto_pilot/Route30.gold.blk"
JohtoPilotRoute30GoldBlocksEnd::
ASSERT JohtoPilotRoute30GoldBlocksEnd - JohtoPilotRoute30GoldBlocks == JOHTO_ROUTE_30_WIDTH * JOHTO_ROUTE_30_HEIGHT
JohtoPilotRoute31GoldBlocks::
    INCBIN "maps/johto_pilot/Route31.gold.blk"
JohtoPilotRoute31GoldBlocksEnd::
ASSERT JohtoPilotRoute31GoldBlocksEnd - JohtoPilotRoute31GoldBlocks == JOHTO_ROUTE_31_WIDTH * JOHTO_ROUTE_31_HEIGHT

JohtoGuideGentsHouseSourceBlocks::
    INCBIN "maps/johto_pilot/GuideGentsHouse.reference.blk"
JohtoGuideGentsHouseSourceBlocksEnd::
JohtoPilotVioletGoldBlocks::
    INCBIN "maps/johto_pilot/VioletCity.gold.blk"
JohtoPilotVioletGoldBlocksEnd::
ASSERT JohtoPilotVioletGoldBlocksEnd - JohtoPilotVioletGoldBlocks == JOHTO_VIOLET_CITY_WIDTH * JOHTO_VIOLET_CITY_HEIGHT
JohtoPilotVioletGateGoldBlocks::
    INCBIN "maps/johto_pilot/Route31VioletGate.gold.blk"
JohtoPilotVioletGateGoldBlocksEnd::
JohtoPilotRoute32GoldBlocks::
    INCBIN "maps/johto_pilot/Route32.gold.blk"
JohtoPilotRoute32GoldBlocksEnd::
JohtoPilotAlphSouthGateGoldBlocks::
    INCBIN "maps/johto_pilot/Route32RuinsOfAlphGate.gold.blk"
JohtoPilotAlphSouthGateGoldBlocksEnd::
JohtoPilotAlphOutsideGoldBlocks::
    INCBIN "maps/johto_pilot/RuinsOfAlphOutside.gold.blk"
JohtoPilotAlphOutsideGoldBlocksEnd::
JohtoPilotAlphNorthGateGoldBlocks::
    INCBIN "maps/johto_pilot/Route36RuinsOfAlphGate.gold.blk"
JohtoPilotAlphNorthGateGoldBlocksEnd::
JohtoPilotRoute36GoldBlocks::
    INCBIN "maps/johto_pilot/Route36.gold.blk"
JohtoPilotRoute36GoldBlocksEnd::
ASSERT JohtoPilotAlphNorthGateGoldBlocksEnd - JohtoPilotAlphNorthGateGoldBlocks == 5 * 4
ASSERT JohtoPilotRoute36GoldBlocksEnd - JohtoPilotRoute36GoldBlocks == 30 * 9
ASSERT JohtoPilotAlphSouthGateGoldBlocksEnd - JohtoPilotAlphSouthGateGoldBlocks == JOHTO_ROUTE32_RUINS_GATE_WIDTH * JOHTO_ROUTE32_RUINS_GATE_HEIGHT
ASSERT JohtoPilotAlphOutsideGoldBlocksEnd - JohtoPilotAlphOutsideGoldBlocks == JOHTO_RUINS_OF_ALPH_WIDTH * JOHTO_RUINS_OF_ALPH_HEIGHT
ASSERT JohtoPilotRoute32GoldBlocksEnd - JohtoPilotRoute32GoldBlocks == JOHTO_ROUTE_32_WIDTH * JOHTO_ROUTE_32_HEIGHT
ASSERT JohtoPilotVioletGateGoldBlocksEnd - JohtoPilotVioletGateGoldBlocks == JOHTO_ROUTE31_VIOLET_GATE_WIDTH * JOHTO_ROUTE31_VIOLET_GATE_HEIGHT
ASSERT JohtoGuideGentsHouseSourceBlocksEnd - JohtoGuideGentsHouseSourceBlocks == JOHTO_GUIDE_GENTS_HOUSE_WIDTH * JOHTO_GUIDE_GENTS_HOUSE_HEIGHT
ASSERT BANK(JohtoGuideGentsHouseSourceBlocks) == JOHTO_PILOT_SOURCE_BANK

; Original GSC Johto 4x4-tile metatiles: kept intact for later gfx mapping.
; This is NOT the RGBDS/RPP tileset header, collision or sprite implementation.
JohtoPilotGoldMetatiles::
    INCBIN "data/johto_pilot/johto_metatiles.gold.bin"
JohtoPilotGoldMetatilesEnd::
ASSERT JohtoPilotGoldMetatilesEnd - JohtoPilotGoldMetatiles == $800
ASSERT BANK(JohtoPilotNewBarkGoldBlocks) == JOHTO_PILOT_SOURCE_BANK
ASSERT BANK(JohtoPilotRoute29GoldBlocks) == JOHTO_PILOT_SOURCE_BANK
ASSERT BANK(JohtoPilotCherrygroveGoldBlocks) == JOHTO_PILOT_SOURCE_BANK
ASSERT BANK(JohtoPilotRoute30GoldBlocks) == JOHTO_PILOT_SOURCE_BANK
ASSERT BANK(JohtoPilotRoute31GoldBlocks) == JOHTO_PILOT_SOURCE_BANK

JohtoUnionCave1FGoldBlocks::
    INCBIN "maps/johto_pilot/UnionCave1F.gold.blk"
JohtoUnionCave1FGoldBlocksEnd::
ASSERT JohtoUnionCave1FGoldBlocksEnd - JohtoUnionCave1FGoldBlocks == JOHTO_UNION_CAVE_1F_WIDTH * JOHTO_UNION_CAVE_1F_HEIGHT
JohtoUnionCaveB1FGoldBlocks::
    INCBIN "maps/johto_pilot/UnionCaveB1F.gold.blk"
JohtoUnionCaveB1FGoldBlocksEnd::
ASSERT JohtoUnionCaveB1FGoldBlocksEnd - JohtoUnionCaveB1FGoldBlocks == JOHTO_UNION_CAVE_1F_WIDTH * JOHTO_UNION_CAVE_1F_HEIGHT
JohtoUnionCaveB2FGoldBlocks::
    INCBIN "maps/johto_pilot/UnionCaveB2F.gold.blk"
JohtoUnionCaveB2FGoldBlocksEnd::
ASSERT JohtoUnionCaveB2FGoldBlocksEnd - JohtoUnionCaveB2FGoldBlocks == JOHTO_UNION_CAVE_1F_WIDTH * JOHTO_UNION_CAVE_1F_HEIGHT
JohtoSlowpokeWellB1FGoldBlocks::
    INCBIN "maps/johto_pilot/SlowpokeWellB1F.gold.blk"
JohtoSlowpokeWellB1FGoldBlocksEnd::
ASSERT JohtoSlowpokeWellB1FGoldBlocksEnd - JohtoSlowpokeWellB1FGoldBlocks == JOHTO_SLOWPOKE_WELL_B1F_WIDTH * JOHTO_SLOWPOKE_WELL_B1F_HEIGHT
JohtoSlowpokeWellB2FGoldBlocks::
    INCBIN "maps/johto_pilot/SlowpokeWellB2F.gold.blk"
JohtoSlowpokeWellB2FGoldBlocksEnd::
ASSERT JohtoSlowpokeWellB2FGoldBlocksEnd - JohtoSlowpokeWellB2FGoldBlocks == JOHTO_SLOWPOKE_WELL_B2F_WIDTH * JOHTO_SLOWPOKE_WELL_B2F_HEIGHT

; Gold source original Route33 uses JOHTO_MODERN, never JOHTO_PILOT.
JohtoRoute33GoldBlocks::
    INCBIN "maps/johto_pilot/Route33.gold.blk"
JohtoRoute33GoldBlocksEnd::
ASSERT JohtoRoute33GoldBlocksEnd - JohtoRoute33GoldBlocks == JOHTO_ROUTE_33_WIDTH * JOHTO_ROUTE_33_HEIGHT
