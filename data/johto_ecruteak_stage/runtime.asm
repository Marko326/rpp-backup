; REF-402A: Gold Ecruteak interiors; services and NPCs deferred.
JohtoEcruteakLugiaSpeechHouseRuntimeBlocks:: INCBIN "data/johto_ecruteak_stage/EcruteakLugiaSpeechHouse.gold.blk"
ASSERT @ - JohtoEcruteakLugiaSpeechHouseRuntimeBlocks == 16
JohtoEcruteakLugiaSpeechHouseRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 4
    dw JohtoEcruteakLugiaSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoEcruteakLugiaSpeechHouseRuntimeObjects
ASSERT @ - JohtoEcruteakLugiaSpeechHouseRuntimeHeader == 12
JohtoEcruteakLugiaSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 3, 11, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 11, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoEcruteakLugiaSpeechHouseRuntimeRoles:: INCBIN "data/johto_ecruteak_stage/EcruteakLugiaSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoEcruteakLugiaSpeechHouseRuntimeRoles == 64
JohtoDanceTheaterRuntimeBlocks:: INCBIN "data/johto_ecruteak_stage/DanceTheater.gold.blk"
ASSERT @ - JohtoDanceTheaterRuntimeBlocks == 42
JohtoDanceTheaterRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 7, 6
    dw JohtoDanceTheaterRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoDanceTheaterRuntimeObjects
ASSERT @ - JohtoDanceTheaterRuntimeHeader == 12
JohtoDanceTheaterRuntimeObjects::
    db $00
    db 2
    db 13, 5, 12, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 6, 12, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoDanceTheaterRuntimeRoles:: INCBIN "data/johto_ecruteak_stage/DanceTheater.gold_roles.bin"
ASSERT @ - JohtoDanceTheaterRuntimeRoles == 168
JohtoEcruteakMartRuntimeBlocks:: INCBIN "data/johto_ecruteak_stage/EcruteakMart.gold.blk"
ASSERT @ - JohtoEcruteakMartRuntimeBlocks == 24
JohtoEcruteakMartRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 6
    dw JohtoEcruteakMartRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoEcruteakMartRuntimeObjects
ASSERT @ - JohtoEcruteakMartRuntimeHeader == 12
JohtoEcruteakMartRuntimeObjects::
    db $00
    db 2
    db 7, 2, 13, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 13, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoEcruteakMartRuntimeRoles:: INCBIN "data/johto_ecruteak_stage/EcruteakMart.gold_roles.bin"
ASSERT @ - JohtoEcruteakMartRuntimeRoles == 96
JohtoEcruteakItemfinderHouseRuntimeBlocks:: INCBIN "data/johto_ecruteak_stage/EcruteakItemfinderHouse.gold.blk"
ASSERT @ - JohtoEcruteakItemfinderHouseRuntimeBlocks == 16
JohtoEcruteakItemfinderHouseRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 4
    dw JohtoEcruteakItemfinderHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoEcruteakItemfinderHouseRuntimeObjects
ASSERT @ - JohtoEcruteakItemfinderHouseRuntimeHeader == 12
JohtoEcruteakItemfinderHouseRuntimeObjects::
    db $00
    db 2
    db 7, 3, 14, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 14, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoEcruteakItemfinderHouseRuntimeRoles:: INCBIN "data/johto_ecruteak_stage/EcruteakItemfinderHouse.gold_roles.bin"
ASSERT @ - JohtoEcruteakItemfinderHouseRuntimeRoles == 64
