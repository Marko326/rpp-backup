; REF-405A: Gold Mahogany/Lake of Rage interiors. Three houses; services deferred.
JohtoMahoganyRedGyaradosSpeechHouseRuntimeBlocks:: INCBIN "data/johto_mahogany_stage/MahoganyRedGyaradosSpeechHouse.gold.blk"
ASSERT @ - JohtoMahoganyRedGyaradosSpeechHouseRuntimeBlocks == 16
JohtoMahoganyRedGyaradosSpeechHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoMahoganyRedGyaradosSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoMahoganyRedGyaradosSpeechHouseRuntimeObjects
ASSERT @ - JohtoMahoganyRedGyaradosSpeechHouseRuntimeHeader == 12
JohtoMahoganyRedGyaradosSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoMahoganyRedGyaradosSpeechHouseRuntimeRoles:: INCBIN "data/johto_mahogany_stage/MahoganyRedGyaradosSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoMahoganyRedGyaradosSpeechHouseRuntimeRoles == 64
JohtoLakeOfRageHiddenPowerHouseRuntimeBlocks:: INCBIN "data/johto_mahogany_stage/LakeOfRageHiddenPowerHouse.gold.blk"
ASSERT @ - JohtoLakeOfRageHiddenPowerHouseRuntimeBlocks == 16
JohtoLakeOfRageHiddenPowerHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoLakeOfRageHiddenPowerHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoLakeOfRageHiddenPowerHouseRuntimeObjects
ASSERT @ - JohtoLakeOfRageHiddenPowerHouseRuntimeHeader == 12
JohtoLakeOfRageHiddenPowerHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoLakeOfRageHiddenPowerHouseRuntimeRoles:: INCBIN "data/johto_mahogany_stage/LakeOfRageHiddenPowerHouse.gold_roles.bin"
ASSERT @ - JohtoLakeOfRageHiddenPowerHouseRuntimeRoles == 64
JohtoLakeOfRageMagikarpHouseRuntimeBlocks:: INCBIN "data/johto_mahogany_stage/LakeOfRageMagikarpHouse.gold.blk"
ASSERT @ - JohtoLakeOfRageMagikarpHouseRuntimeBlocks == 16
JohtoLakeOfRageMagikarpHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoLakeOfRageMagikarpHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoLakeOfRageMagikarpHouseRuntimeObjects
ASSERT @ - JohtoLakeOfRageMagikarpHouseRuntimeHeader == 12
JohtoLakeOfRageMagikarpHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoLakeOfRageMagikarpHouseRuntimeRoles:: INCBIN "data/johto_mahogany_stage/LakeOfRageMagikarpHouse.gold_roles.bin"
ASSERT @ - JohtoLakeOfRageMagikarpHouseRuntimeRoles == 64
