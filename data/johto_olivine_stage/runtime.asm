; REF-403A: Gold Olivine and Route39 interiors. Beta house has no live entrance or exit.
JohtoOlivineTimsHouseRuntimeBlocks:: INCBIN "data/johto_olivine_stage/OlivineTimsHouse.gold.blk"
ASSERT @ - JohtoOlivineTimsHouseRuntimeBlocks == 16
JohtoOlivineTimsHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoOlivineTimsHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoOlivineTimsHouseRuntimeObjects
ASSERT @ - JohtoOlivineTimsHouseRuntimeHeader == 12
JohtoOlivineTimsHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoOlivineTimsHouseRuntimeRoles:: INCBIN "data/johto_olivine_stage/OlivineTimsHouse.gold_roles.bin"
ASSERT @ - JohtoOlivineTimsHouseRuntimeRoles == 64
JohtoOlivineHouseBetaRuntimeBlocks:: INCBIN "data/johto_olivine_stage/OlivineHouseBeta.gold.blk"
ASSERT @ - JohtoOlivineHouseBetaRuntimeBlocks == 16
JohtoOlivineHouseBetaRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoOlivineHouseBetaRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoOlivineHouseBetaRuntimeObjects
ASSERT @ - JohtoOlivineHouseBetaRuntimeHeader == 12
JohtoOlivineHouseBetaRuntimeObjects::
    db $00
    db 0
    db 0, 0
JohtoOlivineHouseBetaRuntimeRoles:: INCBIN "data/johto_olivine_stage/OlivineHouseBeta.gold_roles.bin"
ASSERT @ - JohtoOlivineHouseBetaRuntimeRoles == 64
JohtoOlivinePunishmentSpeechHouseRuntimeBlocks:: INCBIN "data/johto_olivine_stage/OlivinePunishmentSpeechHouse.gold.blk"
ASSERT @ - JohtoOlivinePunishmentSpeechHouseRuntimeBlocks == 16
JohtoOlivinePunishmentSpeechHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoOlivinePunishmentSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoOlivinePunishmentSpeechHouseRuntimeObjects
ASSERT @ - JohtoOlivinePunishmentSpeechHouseRuntimeHeader == 12
JohtoOlivinePunishmentSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoOlivinePunishmentSpeechHouseRuntimeRoles:: INCBIN "data/johto_olivine_stage/OlivinePunishmentSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoOlivinePunishmentSpeechHouseRuntimeRoles == 64
JohtoOlivineGoodRodHouseRuntimeBlocks:: INCBIN "data/johto_olivine_stage/OlivineGoodRodHouse.gold.blk"
ASSERT @ - JohtoOlivineGoodRodHouseRuntimeBlocks == 16
JohtoOlivineGoodRodHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoOlivineGoodRodHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoOlivineGoodRodHouseRuntimeObjects
ASSERT @ - JohtoOlivineGoodRodHouseRuntimeHeader == 12
JohtoOlivineGoodRodHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoOlivineGoodRodHouseRuntimeRoles:: INCBIN "data/johto_olivine_stage/OlivineGoodRodHouse.gold_roles.bin"
ASSERT @ - JohtoOlivineGoodRodHouseRuntimeRoles == 64
JohtoOlivineCafeRuntimeBlocks:: INCBIN "data/johto_olivine_stage/OlivineCafe.gold.blk"
ASSERT @ - JohtoOlivineCafeRuntimeBlocks == 16
JohtoOlivineCafeRuntimeHeader::
    db JOHTO_GAME_CORNER
    db 4, 4
    dw JohtoOlivineCafeRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoOlivineCafeRuntimeObjects
ASSERT @ - JohtoOlivineCafeRuntimeHeader == 12
JohtoOlivineCafeRuntimeObjects::
    db $00
    db 2
    db 7, 2, 8, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 8, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoOlivineCafeRuntimeRoles:: INCBIN "data/johto_olivine_stage/OlivineCafe.gold_roles.bin"
ASSERT @ - JohtoOlivineCafeRuntimeRoles == 64
JohtoOlivineMartRuntimeBlocks:: INCBIN "data/johto_olivine_stage/OlivineMart.gold.blk"
ASSERT @ - JohtoOlivineMartRuntimeBlocks == 24
JohtoOlivineMartRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 6
    dw JohtoOlivineMartRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoOlivineMartRuntimeObjects
ASSERT @ - JohtoOlivineMartRuntimeHeader == 12
JohtoOlivineMartRuntimeObjects::
    db $00
    db 2
    db 7, 2, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 9, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoOlivineMartRuntimeRoles:: INCBIN "data/johto_olivine_stage/OlivineMart.gold_roles.bin"
ASSERT @ - JohtoOlivineMartRuntimeRoles == 96
JohtoRoute39BarnRuntimeBlocks:: INCBIN "data/johto_olivine_stage/Route39Barn.gold.blk"
ASSERT @ - JohtoRoute39BarnRuntimeBlocks == 16
JohtoRoute39BarnRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 4
    dw JohtoRoute39BarnRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoRoute39BarnRuntimeObjects
ASSERT @ - JohtoRoute39BarnRuntimeHeader == 12
JohtoRoute39BarnRuntimeObjects::
    db $00
    db 2
    db 7, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoRoute39BarnRuntimeRoles:: INCBIN "data/johto_olivine_stage/Route39Barn.gold_roles.bin"
ASSERT @ - JohtoRoute39BarnRuntimeRoles == 64
JohtoRoute39FarmhouseRuntimeBlocks:: INCBIN "data/johto_olivine_stage/Route39Farmhouse.gold.blk"
ASSERT @ - JohtoRoute39FarmhouseRuntimeBlocks == 16
JohtoRoute39FarmhouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoRoute39FarmhouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoRoute39FarmhouseRuntimeObjects
ASSERT @ - JohtoRoute39FarmhouseRuntimeHeader == 12
JohtoRoute39FarmhouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoRoute39FarmhouseRuntimeRoles:: INCBIN "data/johto_olivine_stage/Route39Farmhouse.gold_roles.bin"
ASSERT @ - JohtoRoute39FarmhouseRuntimeRoles == 64
