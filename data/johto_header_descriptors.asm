; P2-002: region-aware physical map key -> compact slot -> header descriptor.
; D = region, E = stable local map ID. Only MAP_REGION_JOHTO is accepted.
; Return on success: E = dense active slot, D = header ROM bank, HL = header address.
; Return on failure: E = $FF, D = 0, HL = 0. A/flags are volatile.
;
; callab restores the caller's ROM bank; use E/D/HL, never A or carry, as
; output across the far-call boundary. Do not dereference HL until the caller
; explicitly switches to the returned header bank D. In particular, calling
; this routine NEVER makes a still-inactive map playable.
;
; Header pointer and bank live in one descriptor to prevent skew between two
; independent parallel arrays. Slot n corresponds to bytes [3*n .. 3*n+2].
; A row MUST be added only alongside all other map runtime resources, a
; stable-ID map entry, and an increment of NUM_JOHTO_ACTIVE_MAPS.
; P3-001 registers New Bark Town (stable ID 0) and Route 29 (stable ID 1).
JohtoHeaderDescriptors::
    dw JohtoPilotNewBarkRuntimeHeader
    db BANK(JohtoPilotNewBarkRuntimeHeader)
    dw JohtoPilotRoute29RuntimeHeader
    db BANK(JohtoPilotRoute29RuntimeHeader)
    dw JohtoPilotCherrygroveRuntimeHeader
    db BANK(JohtoPilotCherrygroveRuntimeHeader)
    dw JohtoPilotRoute30RuntimeHeader
    db BANK(JohtoPilotRoute30RuntimeHeader)
    dw JohtoPilotRoute31RuntimeHeader
    db BANK(JohtoPilotRoute31RuntimeHeader)
    dw JohtoGuideGentsHouseRuntimeHeader
    db BANK(JohtoGuideGentsHouseRuntimeHeader)
    dw JohtoPilotVioletRuntimeHeader
    db BANK(JohtoPilotVioletRuntimeHeader)
    dw JohtoPilotVioletGateRuntimeHeader
    db BANK(JohtoPilotVioletGateRuntimeHeader)
    dw JohtoPilotRoute32RuntimeHeader
    db BANK(JohtoPilotRoute32RuntimeHeader)
    dw JohtoPilotAlphSouthGateRuntimeHeader
    db BANK(JohtoPilotAlphSouthGateRuntimeHeader)
    dw JohtoPilotAlphOutsideRuntimeHeader
    db BANK(JohtoPilotAlphOutsideRuntimeHeader)
    dw JohtoPilotAlphNorthGateRuntimeHeader
    db BANK(JohtoPilotAlphNorthGateRuntimeHeader)
    dw JohtoPilotRoute36RuntimeHeader
    db BANK(JohtoPilotRoute36RuntimeHeader)
    dw JohtoUnionCave1FRuntimeHeader
    db BANK(JohtoUnionCave1FRuntimeHeader)
    dw JohtoRoute33RuntimeHeader
    db BANK(JohtoRoute33RuntimeHeader)
    dw JohtoSouthAzaleaTownRuntimeHeader
    db BANK(JohtoSouthAzaleaTownRuntimeHeader)
    dw JohtoSouthIlexForestAzaleaGateRuntimeHeader
    db BANK(JohtoSouthIlexForestAzaleaGateRuntimeHeader)
    dw JohtoSouthIlexForestRuntimeHeader
    db BANK(JohtoSouthIlexForestRuntimeHeader)
    dw JohtoSouthRoute34IlexForestGateRuntimeHeader
    db BANK(JohtoSouthRoute34IlexForestGateRuntimeHeader)
    dw JohtoSouthRoute34RuntimeHeader
    db BANK(JohtoSouthRoute34RuntimeHeader)
    dw JohtoSouthGoldenrodCityRuntimeHeader
    db BANK(JohtoSouthGoldenrodCityRuntimeHeader)
    dw JohtoNorthRoute35GoldenrodGateRuntimeHeader
    db BANK(JohtoNorthRoute35GoldenrodGateRuntimeHeader)
    dw JohtoNorthRoute35RuntimeHeader
    db BANK(JohtoNorthRoute35RuntimeHeader)
    dw JohtoParkRuntimeHeader
    db BANK(JohtoParkRuntimeHeader)
    dw JohtoParkSouthGateRuntimeHeader
    db BANK(JohtoParkSouthGateRuntimeHeader)
    dw JohtoParkEastGateRuntimeHeader
    db BANK(JohtoParkEastGateRuntimeHeader)
    dw JohtoRoute37RuntimeHeader
    db BANK(JohtoRoute37RuntimeHeader)
    dw JohtoEcruteakRuntimeHeader
    db BANK(JohtoEcruteakRuntimeHeader)
    dw JohtoRoute38EcruteakGateRuntimeHeader
    db BANK(JohtoRoute38EcruteakGateRuntimeHeader)
    dw JohtoRoute38RuntimeHeader
    db BANK(JohtoRoute38RuntimeHeader)
    dw JohtoRoute39RuntimeHeader
    db BANK(JohtoRoute39RuntimeHeader)
    dw JohtoOlivineRuntimeHeader
    db BANK(JohtoOlivineRuntimeHeader)
    dw JohtoRoute40RuntimeHeader
    db BANK(JohtoRoute40RuntimeHeader)
    dw JohtoRoute41RuntimeHeader
    db BANK(JohtoRoute41RuntimeHeader)
    dw JohtoCianwoodRuntimeHeader
    db BANK(JohtoCianwoodRuntimeHeader)
    dw JohtoRoute42EcruteakGateRuntimeHeader
    db BANK(JohtoRoute42EcruteakGateRuntimeHeader)
    dw JohtoRoute42RuntimeHeader
    db BANK(JohtoRoute42RuntimeHeader)
    dw JohtoMahoganyRuntimeHeader
    db BANK(JohtoMahoganyRuntimeHeader)
    dw JohtoRoute43MahoganyGateRuntimeHeader
    db BANK(JohtoRoute43MahoganyGateRuntimeHeader)
    dw JohtoRoute43RuntimeHeader
    db BANK(JohtoRoute43RuntimeHeader)
    dw JohtoRoute43GateRuntimeHeader
    db BANK(JohtoRoute43GateRuntimeHeader)
    dw JohtoLakeOfRageRuntimeHeader
    db BANK(JohtoLakeOfRageRuntimeHeader)
    dw JohtoRoute44RuntimeHeader
    db BANK(JohtoRoute44RuntimeHeader)
    dw JohtoBlackthornRuntimeHeader
    db BANK(JohtoBlackthornRuntimeHeader)
    dw JohtoRoute45RuntimeHeader
    db BANK(JohtoRoute45RuntimeHeader)
    dw JohtoRoute46RuntimeHeader
    db BANK(JohtoRoute46RuntimeHeader)
    dw JohtoRoute29Route46GateRuntimeHeader
    db BANK(JohtoRoute29Route46GateRuntimeHeader)
    ; DEV-334: shared reusable Pokemon Center interior, slot 47 / Gold ID 123.
    dw JohtoSharedPokecenterRuntimeHeader
    db BANK(JohtoSharedPokecenterRuntimeHeader)
    dw JohtoRoute32PokecenterRuntimeHeader
    db BANK(JohtoRoute32PokecenterRuntimeHeader)
    ; REF-334: Azalea Town Gold Center, slot49 / stable ID135 (append only).
    dw JohtoAzaleaPokecenterRuntimeHeader
    db BANK(JohtoAzaleaPokecenterRuntimeHeader)
    dw JohtoVioletPokecenterRuntimeHeader
    db BANK(JohtoVioletPokecenterRuntimeHeader)
    dw JohtoGoldenrodPokecenterRuntimeHeader
    db BANK(JohtoGoldenrodPokecenterRuntimeHeader)
    dw JohtoEcruteakPokecenterRuntimeHeader
    db BANK(JohtoEcruteakPokecenterRuntimeHeader)
    dw JohtoOlivinePokecenterRuntimeHeader
    db BANK(JohtoOlivinePokecenterRuntimeHeader)
    dw JohtoCianwoodPokecenterRuntimeHeader
    db BANK(JohtoCianwoodPokecenterRuntimeHeader)
    dw JohtoMahoganyPokecenterRuntimeHeader
    db BANK(JohtoMahoganyPokecenterRuntimeHeader)
    dw JohtoBlackthornPokecenterRuntimeHeader
    db BANK(JohtoBlackthornPokecenterRuntimeHeader)
    dw JohtoUnionCaveB1FRuntimeHeader
    db BANK(JohtoUnionCaveB1FRuntimeHeader)
    dw JohtoUnionCaveB2FRuntimeHeader
    db BANK(JohtoUnionCaveB2FRuntimeHeader)
    dw JohtoSlowpokeWellB1FRuntimeHeader
    db BANK(JohtoSlowpokeWellB1FRuntimeHeader)
    dw JohtoSlowpokeWellB2FRuntimeHeader
    db BANK(JohtoSlowpokeWellB2FRuntimeHeader)
    dw JohtoBurnedTower1FRuntimeHeader
    db BANK(JohtoBurnedTower1FRuntimeHeader)
    dw JohtoBurnedTowerB1FRuntimeHeader
    db BANK(JohtoBurnedTowerB1FRuntimeHeader)
    dw JohtoDarkCaveRuntimeHeader
    db BANK(JohtoDarkCaveRuntimeHeader)
    dw JohtoDarkCaveBlackthornRuntimeHeader
    db BANK(JohtoDarkCaveBlackthornRuntimeHeader)
    dw JohtoIcePath1FRuntimeHeader367E
    db BANK(JohtoIcePath1FRuntimeHeader367E)
    dw JohtoIcePathB1FRuntimeHeader367K
    db BANK(JohtoIcePathB1FRuntimeHeader367K)
    dw JohtoIcePathB2FMahoganyRuntimeHeader368A
    db BANK(JohtoIcePathB2FMahoganyRuntimeHeader368A)
    dw JohtoIcePathB3FRuntimeHeader368B
    db BANK(JohtoIcePathB3FRuntimeHeader368B)
    dw JohtoIcePathB2FBlackthornRuntimeHeader368C
    db BANK(JohtoIcePathB2FBlackthornRuntimeHeader368C)
    ; REF-374L: stable ID91, append-only slot70
    dw JohtoMtMortarOutsideRuntimeHeader374L
    db BANK(JohtoMtMortarOutsideRuntimeHeader374L)
    ; REF-374N: Mount Mortar inner 1F, stable ID92 / append-only slot71
    dw JohtoMtMortarInsideRuntimeHeader374N
    db BANK(JohtoMtMortarInsideRuntimeHeader374N)
    ; REF-374O: append Gold Mt Mortar 2F slot72, B1F slot73
    dw JohtoMtMortar2FRuntimeHeader374O
    db BANK(JohtoMtMortar2FRuntimeHeader374O)
    dw JohtoMtMortarB1FRuntimeHeader374O
    db BANK(JohtoMtMortarB1FRuntimeHeader374O)
    dw JohtoWhirlNWRuntimeHeader376G
    db BANK(JohtoWhirlNWRuntimeHeader376G)
    dw JohtoWhirlNERuntimeHeader376H
    db BANK(JohtoWhirlNERuntimeHeader376H)
    dw JohtoWhirlSWRuntimeHeader376H
    db BANK(JohtoWhirlSWRuntimeHeader376H)
    dw JohtoWhirlSERuntimeHeader376H
    db BANK(JohtoWhirlSERuntimeHeader376H)
    dw JohtoWhirlCaveRuntimeHeader376I
    db BANK(JohtoWhirlCaveRuntimeHeader376I)
    dw JohtoWhirlB1FRuntimeHeader376I
    db BANK(JohtoWhirlB1FRuntimeHeader376I)
    dw JohtoWhirlB2FRuntimeHeader376J
    db BANK(JohtoWhirlB2FRuntimeHeader376J)
    dw JohtoWhirlLugiaRuntimeHeader376K
    db BANK(JohtoWhirlLugiaRuntimeHeader376K)
    dw JohtoDragonsDen1FRuntimeHeader379B
    db BANK(JohtoDragonsDen1FRuntimeHeader379B)
    dw JohtoDragonsDenB1FRuntimeHeader379B
    db BANK(JohtoDragonsDenB1FRuntimeHeader379B)
    dw JohtoDragonShrineRuntimeHeader379C
    db BANK(JohtoDragonShrineRuntimeHeader379C)
    dw JohtoRoute27ConnectedHeader381D
    db BANK(JohtoRoute27ConnectedHeader381D)
    dw JohtoRoute27HouseRuntimeHeader380B
    db BANK(JohtoRoute27HouseRuntimeHeader380B)
    dw JohtoTohjoFallsRuntimeHeader380B
    db BANK(JohtoTohjoFallsRuntimeHeader380B)
    dw JohtoRoute26ConnectedHeader381D
    db BANK(JohtoRoute26ConnectedHeader381D)
    dw JohtoRoute26HealHouseRuntimeHeader381B
    db BANK(JohtoRoute26HealHouseRuntimeHeader381B)
    dw JohtoRoute26SiblingsHouseRuntimeHeader381B
    db BANK(JohtoRoute26SiblingsHouseRuntimeHeader381B)
    dw JohtoVictoryRoadGateRuntimeHeader381B
    db BANK(JohtoVictoryRoadGateRuntimeHeader381B)
    dw JohtoVictoryRoadRuntimeHeader383B
    db BANK(JohtoVictoryRoadRuntimeHeader383B)
    dw JohtoRoute23RuntimeHeader383E
    db BANK(JohtoRoute23RuntimeHeader383E)
    dw JohtoIndigoPlateauRuntimeHeader384B
    db BANK(JohtoIndigoPlateauRuntimeHeader384B)
    dw JohtoWillsRoom384ERuntimeHeader
    db BANK(JohtoWillsRoom384ERuntimeHeader)
    dw JohtoKogasRoom384ERuntimeHeader
    db BANK(JohtoKogasRoom384ERuntimeHeader)
    dw JohtoBrunosRoom384ERuntimeHeader
    db BANK(JohtoBrunosRoom384ERuntimeHeader)
    dw JohtoKarensRoom384ERuntimeHeader
    db BANK(JohtoKarensRoom384ERuntimeHeader)
    dw JohtoLancesRoom384ERuntimeHeader
    db BANK(JohtoLancesRoom384ERuntimeHeader)
    dw JohtoHallOfFame384ERuntimeHeader
    db BANK(JohtoHallOfFame384ERuntimeHeader)
    dw JohtoRoute28385BHeader
    db BANK(JohtoRoute28385BHeader)
    dw JohtoSilverCaveOutside385BHeader
    db BANK(JohtoSilverCaveOutside385BHeader)
    dw JohtoSilverCavePokecenter1F385BHeader
    db BANK(JohtoSilverCavePokecenter1F385BHeader)
    dw JohtoRoute28SteelWingHouse385BHeader
    db BANK(JohtoRoute28SteelWingHouse385BHeader)
    dw JohtoSilverCaveRoom1385BHeader
    db BANK(JohtoSilverCaveRoom1385BHeader)
    dw JohtoSilverCaveRoom2385BHeader
    db BANK(JohtoSilverCaveRoom2385BHeader)
    dw JohtoSilverCaveRoom3385BHeader
    db BANK(JohtoSilverCaveRoom3385BHeader)
    dw JohtoSilverCaveItemRooms385BHeader
    db BANK(JohtoSilverCaveItemRooms385BHeader)
    dw JohtoSproutTower1FRuntimeHeader
    db BANK(JohtoSproutTower1FRuntimeHeader)
    dw JohtoSproutTower2FRuntimeHeader
    db BANK(JohtoSproutTower2FRuntimeHeader)
    dw JohtoSproutTower3FRuntimeHeader
    db BANK(JohtoSproutTower3FRuntimeHeader)
    dw JohtoEcruteakTinTowerEntranceRuntimeHeader
    db BANK(JohtoEcruteakTinTowerEntranceRuntimeHeader)
    dw JohtoEcruteakTinTowerBackEntranceRuntimeHeader
    db BANK(JohtoEcruteakTinTowerBackEntranceRuntimeHeader)
    dw JohtoTinTower1FRuntimeHeader
    db BANK(JohtoTinTower1FRuntimeHeader)
    dw JohtoTinTower2FRuntimeHeader
    db BANK(JohtoTinTower2FRuntimeHeader)
    dw JohtoTinTower3FRuntimeHeader
    db BANK(JohtoTinTower3FRuntimeHeader)
    dw JohtoTinTower4FRuntimeHeader
    db BANK(JohtoTinTower4FRuntimeHeader)
    dw JohtoTinTower5FRuntimeHeader
    db BANK(JohtoTinTower5FRuntimeHeader)
    dw JohtoTinTower6FRuntimeHeader
    db BANK(JohtoTinTower6FRuntimeHeader)
    dw JohtoTinTower7FRuntimeHeader
    db BANK(JohtoTinTower7FRuntimeHeader)
    dw JohtoTinTower8FRuntimeHeader
    db BANK(JohtoTinTower8FRuntimeHeader)
    dw JohtoTinTower9FRuntimeHeader
    db BANK(JohtoTinTower9FRuntimeHeader)
    dw JohtoTinTowerRoofRuntimeHeader
    db BANK(JohtoTinTowerRoofRuntimeHeader)
    dw JohtoOlivineLighthouse1FRuntimeHeader
    db BANK(JohtoOlivineLighthouse1FRuntimeHeader)
    dw JohtoOlivineLighthouse2FRuntimeHeader
    db BANK(JohtoOlivineLighthouse2FRuntimeHeader)
    dw JohtoOlivineLighthouse3FRuntimeHeader
    db BANK(JohtoOlivineLighthouse3FRuntimeHeader)
    dw JohtoOlivineLighthouse4FRuntimeHeader
    db BANK(JohtoOlivineLighthouse4FRuntimeHeader)
    dw JohtoOlivineLighthouse5FRuntimeHeader
    db BANK(JohtoOlivineLighthouse5FRuntimeHeader)
    dw JohtoOlivineLighthouse6FRuntimeHeader
    db BANK(JohtoOlivineLighthouse6FRuntimeHeader)
    dw JohtoRuinsOfAlphResearchCenterRuntimeHeader
    db BANK(JohtoRuinsOfAlphResearchCenterRuntimeHeader)
    dw JohtoRuinsOfAlphKabutoChamberCrystal412CHeader
    db BANK(JohtoRuinsOfAlphKabutoChamberCrystal412CHeader)
    dw JohtoRuinsOfAlphOmanyteChamberCrystal412CHeader
    db BANK(JohtoRuinsOfAlphOmanyteChamberCrystal412CHeader)
    dw JohtoRuinsOfAlphAerodactylChamberCrystal412CHeader
    db BANK(JohtoRuinsOfAlphAerodactylChamberCrystal412CHeader)
    dw JohtoRuinsOfAlphHoOhChamberCrystal412CHeader
    db BANK(JohtoRuinsOfAlphHoOhChamberCrystal412CHeader)
    dw JohtoRuinsOfAlphInnerChamberRuntimeHeader
    db BANK(JohtoRuinsOfAlphInnerChamberRuntimeHeader)
    dw JohtoMahoganyMart1FRuntimeHeader
    db BANK(JohtoMahoganyMart1FRuntimeHeader)
    dw JohtoTeamRocketBaseB1FRuntimeHeader
    db BANK(JohtoTeamRocketBaseB1FRuntimeHeader)
    dw JohtoTeamRocketBaseB2FRuntimeHeader
    db BANK(JohtoTeamRocketBaseB2FRuntimeHeader)
    dw JohtoTeamRocketBaseB3FRuntimeHeader
    db BANK(JohtoTeamRocketBaseB3FRuntimeHeader)
    dw JohtoRadioTower1FRuntimeHeader
    db BANK(JohtoRadioTower1FRuntimeHeader)
    dw JohtoRadioTower2FRuntimeHeader
    db BANK(JohtoRadioTower2FRuntimeHeader)
    dw JohtoRadioTower3FRuntimeHeader
    db BANK(JohtoRadioTower3FRuntimeHeader)
    dw JohtoRadioTower4FRuntimeHeader
    db BANK(JohtoRadioTower4FRuntimeHeader)
    dw JohtoRadioTower5FRuntimeHeader
    db BANK(JohtoRadioTower5FRuntimeHeader)
    dw JohtoGoldenrodUndergroundRuntimeHeader
    db BANK(JohtoGoldenrodUndergroundRuntimeHeader)
    dw JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeHeader
    db BANK(JohtoGoldenrodUndergroundSwitchRoomEntrancesRuntimeHeader)
    dw JohtoGoldenrodDeptStoreB1FRuntimeHeader
    db BANK(JohtoGoldenrodDeptStoreB1FRuntimeHeader)
    dw JohtoGoldenrodUndergroundWarehouseRuntimeHeader
    db BANK(JohtoGoldenrodUndergroundWarehouseRuntimeHeader)
    dw JohtoGoldenrodDeptStore1FRuntimeHeader
    db BANK(JohtoGoldenrodDeptStore1FRuntimeHeader)
    dw JohtoGoldenrodDeptStore2FRuntimeHeader
    db BANK(JohtoGoldenrodDeptStore2FRuntimeHeader)
    dw JohtoGoldenrodDeptStore3FRuntimeHeader
    db BANK(JohtoGoldenrodDeptStore3FRuntimeHeader)
    dw JohtoGoldenrodDeptStore4FRuntimeHeader
    db BANK(JohtoGoldenrodDeptStore4FRuntimeHeader)
    dw JohtoGoldenrodDeptStore5FRuntimeHeader
    db BANK(JohtoGoldenrodDeptStore5FRuntimeHeader)
    dw JohtoGoldenrodDeptStore6FRuntimeHeader
    db BANK(JohtoGoldenrodDeptStore6FRuntimeHeader)
    dw JohtoGoldenrodDeptStoreElevatorRuntimeHeader
    db BANK(JohtoGoldenrodDeptStoreElevatorRuntimeHeader)
    dw JohtoOlivinePortRuntimeHeader
    db BANK(JohtoOlivinePortRuntimeHeader)
    dw JohtoOlivinePortPassageRuntimeHeader
    db BANK(JohtoOlivinePortPassageRuntimeHeader)
    dw JohtoVermilionPortRuntimeHeader
    db BANK(JohtoVermilionPortRuntimeHeader)
    dw JohtoFastShip1FRuntimeHeader
    db BANK(JohtoFastShip1FRuntimeHeader)
    dw JohtoFastShipCabins_NNW_NNE_NERuntimeHeader
    db BANK(JohtoFastShipCabins_NNW_NNE_NERuntimeHeader)
    dw JohtoFastShipCabins_SW_SSW_NWRuntimeHeader
    db BANK(JohtoFastShipCabins_SW_SSW_NWRuntimeHeader)
    dw JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeHeader
    db BANK(JohtoFastShipCabins_SE_SSE_CaptainsCabinRuntimeHeader)
    dw JohtoFastShipB1FRuntimeHeader
    db BANK(JohtoFastShipB1FRuntimeHeader)
    dw JohtoVermilionPortPassageRuntimeHeader
    db BANK(JohtoVermilionPortPassageRuntimeHeader)
    dw JohtoVioletGymRuntimeHeader
    db BANK(JohtoVioletGymRuntimeHeader)
    dw JohtoAzaleaGymRuntimeHeader
    db BANK(JohtoAzaleaGymRuntimeHeader)
    dw JohtoGoldenrodGymRuntimeHeader
    db BANK(JohtoGoldenrodGymRuntimeHeader)
    dw JohtoEcruteakGymRuntimeHeader
    db BANK(JohtoEcruteakGymRuntimeHeader)
    dw JohtoCianwoodGymRuntimeHeader
    db BANK(JohtoCianwoodGymRuntimeHeader)
    dw JohtoOlivineGymRuntimeHeader
    db BANK(JohtoOlivineGymRuntimeHeader)
    dw JohtoMahoganyGymRuntimeHeader
    db BANK(JohtoMahoganyGymRuntimeHeader)
JohtoBlackthornGym1FHeaderDescriptor396D::
    dw JohtoBlackthornGym1FRuntimeHeader
    db BANK(JohtoBlackthornGym1FRuntimeHeader)
    dw JohtoBlackthornGym2FRuntimeHeader
    db BANK(JohtoBlackthornGym2FRuntimeHeader)
    dw JohtoElmsLabRuntimeHeader
    db BANK(JohtoElmsLabRuntimeHeader)
    dw JohtoPlayersHouse1FRuntimeHeader
    db BANK(JohtoPlayersHouse1FRuntimeHeader)
    dw JohtoPlayersHouse2FRuntimeHeader
    db BANK(JohtoPlayersHouse2FRuntimeHeader)
    dw JohtoPlayersNeighborsHouseRuntimeHeader
    db BANK(JohtoPlayersNeighborsHouseRuntimeHeader)
    dw JohtoElmsHouseRuntimeHeader
    db BANK(JohtoElmsHouseRuntimeHeader)
    dw JohtoCherrygroveMartRuntimeHeader
    db BANK(JohtoCherrygroveMartRuntimeHeader)
    dw JohtoCherrygroveGymSpeechHouseRuntimeHeader
    db BANK(JohtoCherrygroveGymSpeechHouseRuntimeHeader)
    dw JohtoCherrygroveEvolutionSpeechHouseRuntimeHeader
    db BANK(JohtoCherrygroveEvolutionSpeechHouseRuntimeHeader)
    dw JohtoRoute30BerryHouseRuntimeHeader
    db BANK(JohtoRoute30BerryHouseRuntimeHeader)
    dw JohtoMrPokemonsHouseRuntimeHeader
    db BANK(JohtoMrPokemonsHouseRuntimeHeader)
    dw JohtoVioletMartRuntimeHeader
    db BANK(JohtoVioletMartRuntimeHeader)
    dw JohtoEarlsPokemonAcademyRuntimeHeader
    db BANK(JohtoEarlsPokemonAcademyRuntimeHeader)
    dw JohtoVioletNicknameSpeechHouseRuntimeHeader
    db BANK(JohtoVioletNicknameSpeechHouseRuntimeHeader)
    dw JohtoVioletKylesHouseRuntimeHeader
    db BANK(JohtoVioletKylesHouseRuntimeHeader)
    dw JohtoCharcoalKilnRuntimeHeader
    db BANK(JohtoCharcoalKilnRuntimeHeader)
    dw JohtoAzaleaMartRuntimeHeader
    db BANK(JohtoAzaleaMartRuntimeHeader)
    dw JohtoKurtsHouseRuntimeHeader
    db BANK(JohtoKurtsHouseRuntimeHeader)
    dw JohtoGoldenrodBikeShopRuntimeHeader
    db BANK(JohtoGoldenrodBikeShopRuntimeHeader)
    dw JohtoGoldenrodHappinessRaterRuntimeHeader
    db BANK(JohtoGoldenrodHappinessRaterRuntimeHeader)
    dw JohtoBillsFamilysHouseRuntimeHeader
    db BANK(JohtoBillsFamilysHouseRuntimeHeader)
    dw JohtoGoldenrodMagnetTrainStationRuntimeHeader
    db BANK(JohtoGoldenrodMagnetTrainStationRuntimeHeader)
    dw JohtoGoldenrodFlowerShopRuntimeHeader
    db BANK(JohtoGoldenrodFlowerShopRuntimeHeader)
    dw JohtoGoldenrodPPSpeechHouseRuntimeHeader
    db BANK(JohtoGoldenrodPPSpeechHouseRuntimeHeader)
    dw JohtoGoldenrodNameRaterRuntimeHeader
    db BANK(JohtoGoldenrodNameRaterRuntimeHeader)
    dw JohtoGoldenrodGameCornerRuntimeHeader
    db BANK(JohtoGoldenrodGameCornerRuntimeHeader)
    dw JohtoDayCareRuntimeHeader
    db BANK(JohtoDayCareRuntimeHeader)
    dw JohtoEcruteakLugiaSpeechHouseRuntimeHeader
    db BANK(JohtoEcruteakLugiaSpeechHouseRuntimeHeader)
    dw JohtoDanceTheaterRuntimeHeader
    db BANK(JohtoDanceTheaterRuntimeHeader)
    dw JohtoEcruteakMartRuntimeHeader
    db BANK(JohtoEcruteakMartRuntimeHeader)
    dw JohtoEcruteakItemfinderHouseRuntimeHeader
    db BANK(JohtoEcruteakItemfinderHouseRuntimeHeader)
    dw JohtoOlivineTimsHouseRuntimeHeader
    db BANK(JohtoOlivineTimsHouseRuntimeHeader)
    dw JohtoOlivineHouseBetaRuntimeHeader
    db BANK(JohtoOlivineHouseBetaRuntimeHeader)
    dw JohtoOlivinePunishmentSpeechHouseRuntimeHeader
    db BANK(JohtoOlivinePunishmentSpeechHouseRuntimeHeader)
    dw JohtoOlivineGoodRodHouseRuntimeHeader
    db BANK(JohtoOlivineGoodRodHouseRuntimeHeader)
    dw JohtoOlivineCafeRuntimeHeader
    db BANK(JohtoOlivineCafeRuntimeHeader)
    dw JohtoOlivineMartRuntimeHeader
    db BANK(JohtoOlivineMartRuntimeHeader)
    dw JohtoRoute39BarnRuntimeHeader
    db BANK(JohtoRoute39BarnRuntimeHeader)
    dw JohtoRoute39FarmhouseRuntimeHeader
    db BANK(JohtoRoute39FarmhouseRuntimeHeader)
    dw JohtoManiasHouseRuntimeHeader
    db BANK(JohtoManiasHouseRuntimeHeader)
    dw JohtoCianwoodPharmacyRuntimeHeader
    db BANK(JohtoCianwoodPharmacyRuntimeHeader)
    dw JohtoCianwoodPhotoStudioRuntimeHeader
    db BANK(JohtoCianwoodPhotoStudioRuntimeHeader)
    dw JohtoCianwoodLugiaSpeechHouseRuntimeHeader
    db BANK(JohtoCianwoodLugiaSpeechHouseRuntimeHeader)
    dw JohtoMahoganyRedGyaradosSpeechHouseRuntimeHeader
    db BANK(JohtoMahoganyRedGyaradosSpeechHouseRuntimeHeader)
    dw JohtoLakeOfRageHiddenPowerHouseRuntimeHeader
    db BANK(JohtoLakeOfRageHiddenPowerHouseRuntimeHeader)
    dw JohtoLakeOfRageMagikarpHouseRuntimeHeader
    db BANK(JohtoLakeOfRageMagikarpHouseRuntimeHeader)
    dw JohtoBlackthornDragonSpeechHouseRuntimeHeader
    db BANK(JohtoBlackthornDragonSpeechHouseRuntimeHeader)
    dw JohtoBlackthornEmysHouseRuntimeHeader
    db BANK(JohtoBlackthornEmysHouseRuntimeHeader)
    dw JohtoBlackthornMartRuntimeHeader
    db BANK(JohtoBlackthornMartRuntimeHeader)
    dw JohtoMoveDeletersHouseRuntimeHeader
    db BANK(JohtoMoveDeletersHouseRuntimeHeader)
    dw JohtoParkContestRuntimeHeader
    db BANK(JohtoParkContestRuntimeHeader)
    dw JohtoGoldenrodDeptStoreRoofRuntimeHeader
    db BANK(JohtoGoldenrodDeptStoreRoofRuntimeHeader)
    dw JohtoPokeSeersHouseRuntimeHeader
    db BANK(JohtoPokeSeersHouseRuntimeHeader)
    dw JohtoRoute40BattleTowerGateRuntimeHeader
    db BANK(JohtoRoute40BattleTowerGateRuntimeHeader)
    dw JohtoBattleTowerOutsideRuntimeHeader
    db BANK(JohtoBattleTowerOutsideRuntimeHeader)
    dw JohtoBattleTower1FRuntimeHeader
    db BANK(JohtoBattleTower1FRuntimeHeader)
    dw JohtoBattleTowerElevatorRuntimeHeader
    db BANK(JohtoBattleTowerElevatorRuntimeHeader)
    dw JohtoBattleTowerHallwayRuntimeHeader
    db BANK(JohtoBattleTowerHallwayRuntimeHeader)
    dw JohtoBattleTowerBattleRoomRuntimeHeader
    db BANK(JohtoBattleTowerBattleRoomRuntimeHeader)
    dw JohtoRuinsOfAlphKabutoItemRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphKabutoItemRoomRuntimeHeader)
    dw JohtoRuinsOfAlphKabutoWordRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphKabutoWordRoomRuntimeHeader)
    dw JohtoRuinsOfAlphOmanyteItemRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphOmanyteItemRoomRuntimeHeader)
    dw JohtoRuinsOfAlphOmanyteWordRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphOmanyteWordRoomRuntimeHeader)
    dw JohtoRuinsOfAlphAerodactylItemRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphAerodactylItemRoomRuntimeHeader)
    dw JohtoRuinsOfAlphAerodactylWordRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphAerodactylWordRoomRuntimeHeader)
    dw JohtoRuinsOfAlphHoOhItemRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphHoOhItemRoomRuntimeHeader)
    dw JohtoRuinsOfAlphHoOhWordRoomRuntimeHeader
    db BANK(JohtoRuinsOfAlphHoOhWordRoomRuntimeHeader)
    dw JohtoPokecenter2FRuntimeHeader
    db BANK(JohtoPokecenter2FRuntimeHeader)
    dw JohtoTradeCenterRuntimeHeader
    db BANK(JohtoTradeCenterRuntimeHeader)
    dw JohtoColosseumRuntimeHeader
    db BANK(JohtoColosseumRuntimeHeader)
    dw JohtoTimeCapsuleRuntimeHeader
    db BANK(JohtoTimeCapsuleRuntimeHeader)
JohtoHeaderDescriptorsEnd::
ASSERT JohtoHeaderDescriptorsEnd - JohtoHeaderDescriptors == NUM_JOHTO_ACTIVE_MAPS * JOHTO_HEADER_DESCRIPTOR_BYTES
ASSERT JOHTO_HEADER_DESCRIPTOR_BYTES == 3

ResolveJohtoHeaderDescriptor::
	ld a, d
	cp MAP_REGION_JOHTO
	jr nz, .invalid
	push bc
	callab GetJohtoActiveSlot ; E=slot / $ff; D preserved
	pop bc
	ld a, e
	cp JOHTO_INVALID_ACTIVE_SLOT
	jr z, .invalid
	; Guard against any malformed non-dense slot even if the mapper changes.
	cp NUM_JOHTO_ACTIVE_MAPS
	jr nc, .invalid

	push bc
	ld a, e
	cp (JohtoBlackthornGym1FHeaderDescriptor396D - JohtoHeaderDescriptors) / JOHTO_HEADER_DESCRIPTOR_BYTES
	jr nz, .regularHeader396D
	callab JohtoBlackthornHeader396D ; HL selected header, D bank, E unchanged
	pop bc
	ret
.regularHeader396D
	ld l, e
	ld h, 0
	ld c, e
	ld b, 0
	add hl, hl ; 2 * slot (16-bit)
	add hl, bc ; 3 * slot (16-bit, safe above slot 85)
	ld bc, JohtoHeaderDescriptors
	add hl, bc
	; Combined 3B descriptor: [lo, hi, bank].
	ld a, [hli]
	push af ; low byte of header pointer
	ld a, [hli] ; high byte of header pointer
	ld d, [hl] ; ROM bank of header
	ld h, a
	pop af
	ld l, a
	pop bc
	ret
.invalid
	ld e, JOHTO_INVALID_ACTIVE_SLOT
	ld d, 0
	ld hl, 0
	ret
