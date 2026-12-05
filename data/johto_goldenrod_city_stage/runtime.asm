; REF-401A: Gold Goldenrod and Day Care. Train exits intentionally inactive.
JohtoGoldenrodBikeShopRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodBikeShop.gold.blk"
ASSERT @ - JohtoGoldenrodBikeShopRuntimeBlocks == 16
JohtoGoldenrodBikeShopRuntimeHeader::
    db JOHTO_CHAMPIONS_ROOM
    db 4, 4
    dw JohtoGoldenrodBikeShopRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoGoldenrodBikeShopRuntimeObjects
ASSERT @ - JohtoGoldenrodBikeShopRuntimeHeader == 12
JohtoGoldenrodBikeShopRuntimeObjects::
    db $00
    db 2
    db 7, 2, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoGoldenrodBikeShopRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodBikeShop.gold_roles.bin"
ASSERT @ - JohtoGoldenrodBikeShopRuntimeRoles == 64
JohtoGoldenrodHappinessRaterRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodHappinessRater.gold.blk"
ASSERT @ - JohtoGoldenrodHappinessRaterRuntimeBlocks == 16
JohtoGoldenrodHappinessRaterRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoGoldenrodHappinessRaterRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoGoldenrodHappinessRaterRuntimeObjects
ASSERT @ - JohtoGoldenrodHappinessRaterRuntimeHeader == 12
JohtoGoldenrodHappinessRaterRuntimeObjects::
    db $00
    db 2
    db 7, 2, 8, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 8, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoGoldenrodHappinessRaterRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodHappinessRater.gold_roles.bin"
ASSERT @ - JohtoGoldenrodHappinessRaterRuntimeRoles == 64
JohtoBillsFamilysHouseRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/BillsFamilysHouse.gold.blk"
ASSERT @ - JohtoBillsFamilysHouseRuntimeBlocks == 16
JohtoBillsFamilysHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoBillsFamilysHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoBillsFamilysHouseRuntimeObjects
ASSERT @ - JohtoBillsFamilysHouseRuntimeHeader == 12
JohtoBillsFamilysHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoBillsFamilysHouseRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/BillsFamilysHouse.gold_roles.bin"
ASSERT @ - JohtoBillsFamilysHouseRuntimeRoles == 64
JohtoGoldenrodMagnetTrainStationRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodMagnetTrainStation.gold.blk"
ASSERT @ - JohtoGoldenrodMagnetTrainStationRuntimeBlocks == 90
JohtoGoldenrodMagnetTrainStationRuntimeHeader::
    db JOHTO_MAGNET_STATION
    db 9, 10
    dw JohtoGoldenrodMagnetTrainStationRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoGoldenrodMagnetTrainStationRuntimeObjects
ASSERT @ - JohtoGoldenrodMagnetTrainStationRuntimeHeader == 12
JohtoGoldenrodMagnetTrainStationRuntimeObjects::
    db $00
    db 2
    db 17, 8, 10, JOHTO_REGISTERED_WARP_SELECTOR
    db 17, 9, 10, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoGoldenrodMagnetTrainStationRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodMagnetTrainStation.gold_roles.bin"
ASSERT @ - JohtoGoldenrodMagnetTrainStationRuntimeRoles == 360
JohtoGoldenrodFlowerShopRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodFlowerShop.gold.blk"
ASSERT @ - JohtoGoldenrodFlowerShopRuntimeBlocks == 16
JohtoGoldenrodFlowerShopRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoGoldenrodFlowerShopRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoGoldenrodFlowerShopRuntimeObjects
ASSERT @ - JohtoGoldenrodFlowerShopRuntimeHeader == 12
JohtoGoldenrodFlowerShopRuntimeObjects::
    db $00
    db 2
    db 7, 2, 11, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 11, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoGoldenrodFlowerShopRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodFlowerShop.gold_roles.bin"
ASSERT @ - JohtoGoldenrodFlowerShopRuntimeRoles == 64
JohtoGoldenrodPPSpeechHouseRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodPPSpeechHouse.gold.blk"
ASSERT @ - JohtoGoldenrodPPSpeechHouseRuntimeBlocks == 16
JohtoGoldenrodPPSpeechHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoGoldenrodPPSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoGoldenrodPPSpeechHouseRuntimeObjects
ASSERT @ - JohtoGoldenrodPPSpeechHouseRuntimeHeader == 12
JohtoGoldenrodPPSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 12, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 12, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoGoldenrodPPSpeechHouseRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodPPSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoGoldenrodPPSpeechHouseRuntimeRoles == 64
JohtoGoldenrodNameRaterRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodNameRater.gold.blk"
ASSERT @ - JohtoGoldenrodNameRaterRuntimeBlocks == 16
JohtoGoldenrodNameRaterRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoGoldenrodNameRaterRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoGoldenrodNameRaterRuntimeObjects
ASSERT @ - JohtoGoldenrodNameRaterRuntimeHeader == 12
JohtoGoldenrodNameRaterRuntimeObjects::
    db $00
    db 2
    db 7, 2, 13, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 13, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoGoldenrodNameRaterRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodNameRater.gold_roles.bin"
ASSERT @ - JohtoGoldenrodNameRaterRuntimeRoles == 64
JohtoGoldenrodGameCornerRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodGameCorner.gold.blk"
ASSERT @ - JohtoGoldenrodGameCornerRuntimeBlocks == 70
JohtoGoldenrodGameCornerRuntimeHeader::
    db JOHTO_GAME_CORNER
    db 7, 10
    dw JohtoGoldenrodGameCornerRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoGoldenrodGameCornerRuntimeObjects
ASSERT @ - JohtoGoldenrodGameCornerRuntimeHeader == 12
JohtoGoldenrodGameCornerRuntimeObjects::
    db $00
    db 2
    db 13, 2, 14, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 3, 14, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoGoldenrodGameCornerRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/GoldenrodGameCorner.gold_roles.bin"
ASSERT @ - JohtoGoldenrodGameCornerRuntimeRoles == 280
JohtoDayCareRuntimeBlocks:: INCBIN "data/johto_goldenrod_city_stage/DayCare.gold.blk"
ASSERT @ - JohtoDayCareRuntimeBlocks == 20
JohtoDayCareRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 5
    dw JohtoDayCareRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoDayCareRuntimeObjects
ASSERT @ - JohtoDayCareRuntimeHeader == 12
JohtoDayCareRuntimeObjects::
    db $00
    db 4
    db 5, 0, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 6, 0, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoDayCareRuntimeRoles:: INCBIN "data/johto_goldenrod_city_stage/DayCare.gold_roles.bin"
ASSERT @ - JohtoDayCareRuntimeRoles == 80
