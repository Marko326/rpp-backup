; REF-400A: original Gold interiors, shared atlases; services/story deferred.
JohtoCharcoalKilnRuntimeBlocks:: INCBIN "data/johto_azalea_stage/CharcoalKiln.gold.blk"
ASSERT @ - JohtoCharcoalKilnRuntimeBlocks == 16
JohtoCharcoalKilnRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoCharcoalKilnRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoCharcoalKilnRuntimeObjects
ASSERT @ - JohtoCharcoalKilnRuntimeHeader == 12
JohtoCharcoalKilnRuntimeObjects::
    db $00
    db 2
    db 7, 2, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoCharcoalKilnRuntimeRoles:: INCBIN "data/johto_azalea_stage/CharcoalKiln.gold_roles.bin"
ASSERT @ - JohtoCharcoalKilnRuntimeRoles == 64
JohtoAzaleaMartRuntimeBlocks:: INCBIN "data/johto_azalea_stage/AzaleaMart.gold.blk"
ASSERT @ - JohtoAzaleaMartRuntimeBlocks == 24
JohtoAzaleaMartRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 6
    dw JohtoAzaleaMartRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoAzaleaMartRuntimeObjects
ASSERT @ - JohtoAzaleaMartRuntimeHeader == 12
JohtoAzaleaMartRuntimeObjects::
    db $00
    db 2
    db 7, 2, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoAzaleaMartRuntimeRoles:: INCBIN "data/johto_azalea_stage/AzaleaMart.gold_roles.bin"
ASSERT @ - JohtoAzaleaMartRuntimeRoles == 96
JohtoKurtsHouseRuntimeBlocks:: INCBIN "data/johto_azalea_stage/KurtsHouse.gold.blk"
ASSERT @ - JohtoKurtsHouseRuntimeBlocks == 32
JohtoKurtsHouseRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 8
    dw JohtoKurtsHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoKurtsHouseRuntimeObjects
ASSERT @ - JohtoKurtsHouseRuntimeHeader == 12
JohtoKurtsHouseRuntimeObjects::
    db $00
    db 2
    db 7, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoKurtsHouseRuntimeRoles:: INCBIN "data/johto_azalea_stage/KurtsHouse.gold_roles.bin"
ASSERT @ - JohtoKurtsHouseRuntimeRoles == 128
