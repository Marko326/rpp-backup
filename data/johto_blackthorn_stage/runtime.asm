; REF-406A: Gold Blackthorn interiors. Four interiors; services deferred.
JohtoBlackthornDragonSpeechHouseRuntimeBlocks:: INCBIN "data/johto_blackthorn_stage/BlackthornDragonSpeechHouse.gold.blk"
ASSERT @ - JohtoBlackthornDragonSpeechHouseRuntimeBlocks == 16
JohtoBlackthornDragonSpeechHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoBlackthornDragonSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoBlackthornDragonSpeechHouseRuntimeObjects
ASSERT @ - JohtoBlackthornDragonSpeechHouseRuntimeHeader == 12
JohtoBlackthornDragonSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoBlackthornDragonSpeechHouseRuntimeRoles:: INCBIN "data/johto_blackthorn_stage/BlackthornDragonSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoBlackthornDragonSpeechHouseRuntimeRoles == 64
JohtoBlackthornEmysHouseRuntimeBlocks:: INCBIN "data/johto_blackthorn_stage/BlackthornEmysHouse.gold.blk"
ASSERT @ - JohtoBlackthornEmysHouseRuntimeBlocks == 16
JohtoBlackthornEmysHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoBlackthornEmysHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoBlackthornEmysHouseRuntimeObjects
ASSERT @ - JohtoBlackthornEmysHouseRuntimeHeader == 12
JohtoBlackthornEmysHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoBlackthornEmysHouseRuntimeRoles:: INCBIN "data/johto_blackthorn_stage/BlackthornEmysHouse.gold_roles.bin"
ASSERT @ - JohtoBlackthornEmysHouseRuntimeRoles == 64
JohtoBlackthornMartRuntimeBlocks:: INCBIN "data/johto_blackthorn_stage/BlackthornMart.gold.blk"
ASSERT @ - JohtoBlackthornMartRuntimeBlocks == 24
JohtoBlackthornMartRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 6
    dw JohtoBlackthornMartRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoBlackthornMartRuntimeObjects
ASSERT @ - JohtoBlackthornMartRuntimeHeader == 12
JohtoBlackthornMartRuntimeObjects::
    db $00
    db 2
    db 7, 2, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoBlackthornMartRuntimeRoles:: INCBIN "data/johto_blackthorn_stage/BlackthornMart.gold_roles.bin"
ASSERT @ - JohtoBlackthornMartRuntimeRoles == 96
JohtoMoveDeletersHouseRuntimeBlocks:: INCBIN "data/johto_blackthorn_stage/MoveDeletersHouse.gold.blk"
ASSERT @ - JohtoMoveDeletersHouseRuntimeBlocks == 16
JohtoMoveDeletersHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoMoveDeletersHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoMoveDeletersHouseRuntimeObjects
ASSERT @ - JohtoMoveDeletersHouseRuntimeHeader == 12
JohtoMoveDeletersHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoMoveDeletersHouseRuntimeRoles:: INCBIN "data/johto_blackthorn_stage/MoveDeletersHouse.gold_roles.bin"
ASSERT @ - JohtoMoveDeletersHouseRuntimeRoles == 64
