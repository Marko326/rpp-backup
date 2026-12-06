; REF-404A: Gold Cianwood interiors. Four Gold houses; services deferred.
JohtoManiasHouseRuntimeBlocks:: INCBIN "data/johto_cianwood_stage/ManiasHouse.gold.blk"
ASSERT @ - JohtoManiasHouseRuntimeBlocks == 16
JohtoManiasHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoManiasHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoManiasHouseRuntimeObjects
ASSERT @ - JohtoManiasHouseRuntimeHeader == 12
JohtoManiasHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoManiasHouseRuntimeRoles:: INCBIN "data/johto_cianwood_stage/ManiasHouse.gold_roles.bin"
ASSERT @ - JohtoManiasHouseRuntimeRoles == 64
JohtoCianwoodPharmacyRuntimeBlocks:: INCBIN "data/johto_cianwood_stage/CianwoodPharmacy.gold.blk"
ASSERT @ - JohtoCianwoodPharmacyRuntimeBlocks == 16
JohtoCianwoodPharmacyRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoCianwoodPharmacyRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoCianwoodPharmacyRuntimeObjects
ASSERT @ - JohtoCianwoodPharmacyRuntimeHeader == 12
JohtoCianwoodPharmacyRuntimeObjects::
    db $00
    db 2
    db 7, 2, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoCianwoodPharmacyRuntimeRoles:: INCBIN "data/johto_cianwood_stage/CianwoodPharmacy.gold_roles.bin"
ASSERT @ - JohtoCianwoodPharmacyRuntimeRoles == 64
JohtoCianwoodPhotoStudioRuntimeBlocks:: INCBIN "data/johto_cianwood_stage/CianwoodPhotoStudio.gold.blk"
ASSERT @ - JohtoCianwoodPhotoStudioRuntimeBlocks == 16
JohtoCianwoodPhotoStudioRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoCianwoodPhotoStudioRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoCianwoodPhotoStudioRuntimeObjects
ASSERT @ - JohtoCianwoodPhotoStudioRuntimeHeader == 12
JohtoCianwoodPhotoStudioRuntimeObjects::
    db $00
    db 2
    db 7, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoCianwoodPhotoStudioRuntimeRoles:: INCBIN "data/johto_cianwood_stage/CianwoodPhotoStudio.gold_roles.bin"
ASSERT @ - JohtoCianwoodPhotoStudioRuntimeRoles == 64
JohtoCianwoodLugiaSpeechHouseRuntimeBlocks:: INCBIN "data/johto_cianwood_stage/CianwoodLugiaSpeechHouse.gold.blk"
ASSERT @ - JohtoCianwoodLugiaSpeechHouseRuntimeBlocks == 16
JohtoCianwoodLugiaSpeechHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoCianwoodLugiaSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoCianwoodLugiaSpeechHouseRuntimeObjects
ASSERT @ - JohtoCianwoodLugiaSpeechHouseRuntimeHeader == 12
JohtoCianwoodLugiaSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoCianwoodLugiaSpeechHouseRuntimeRoles:: INCBIN "data/johto_cianwood_stage/CianwoodLugiaSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoCianwoodLugiaSpeechHouseRuntimeRoles == 64

; REF-409C: Crystal-only Seer house, shared Gold house layout/tileset.
JohtoPokeSeersHouseRuntimeBlocks:: INCBIN "data/johto_cianwood_stage/PokeSeersHouse.crystal.blk"
ASSERT @ - JohtoPokeSeersHouseRuntimeBlocks == 16
JohtoPokeSeersHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoPokeSeersHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoPokeSeersHouseRuntimeObjects
ASSERT @ - JohtoPokeSeersHouseRuntimeHeader == 12
JohtoPokeSeersHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoPokeSeersHouseRuntimeRoles:: INCBIN "data/johto_cianwood_stage/PokeSeersHouse.gold_roles.bin"
ASSERT @ - JohtoPokeSeersHouseRuntimeRoles == 64
