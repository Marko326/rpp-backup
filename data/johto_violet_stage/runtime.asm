; REF-399A: original Gold interiors, shared atlases; services/story deferred.
JohtoVioletMartRuntimeBlocks:: INCBIN "data/johto_violet_stage/VioletMart.gold.blk"
ASSERT @ - JohtoVioletMartRuntimeBlocks == 24
JohtoVioletMartRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 6
    dw JohtoVioletMartRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoVioletMartRuntimeObjects
ASSERT @ - JohtoVioletMartRuntimeHeader == 12
JohtoVioletMartRuntimeObjects::
    db $00
    db 2
    db 7, 2, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoVioletMartRuntimeRoles:: INCBIN "data/johto_violet_stage/VioletMart.gold_roles.bin"
ASSERT @ - JohtoVioletMartRuntimeRoles == 96
JohtoEarlsPokemonAcademyRuntimeBlocks:: INCBIN "data/johto_violet_stage/EarlsPokemonAcademy.gold.blk"
ASSERT @ - JohtoEarlsPokemonAcademyRuntimeBlocks == 32
JohtoEarlsPokemonAcademyRuntimeHeader::
    db JOHTO_NEW_BARK_LAB
    db 8, 4
    dw JohtoEarlsPokemonAcademyRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoEarlsPokemonAcademyRuntimeObjects
ASSERT @ - JohtoEarlsPokemonAcademyRuntimeHeader == 12
JohtoEarlsPokemonAcademyRuntimeObjects::
    db $00
    db 2
    db 15, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 4, 6, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoEarlsPokemonAcademyRuntimeRoles:: INCBIN "data/johto_violet_stage/EarlsPokemonAcademy.gold_roles.bin"
ASSERT @ - JohtoEarlsPokemonAcademyRuntimeRoles == 128
JohtoVioletNicknameSpeechHouseRuntimeBlocks:: INCBIN "data/johto_violet_stage/VioletNicknameSpeechHouse.gold.blk"
ASSERT @ - JohtoVioletNicknameSpeechHouseRuntimeBlocks == 16
JohtoVioletNicknameSpeechHouseRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 4
    dw JohtoVioletNicknameSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoVioletNicknameSpeechHouseRuntimeObjects
ASSERT @ - JohtoVioletNicknameSpeechHouseRuntimeHeader == 12
JohtoVioletNicknameSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 7, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoVioletNicknameSpeechHouseRuntimeRoles:: INCBIN "data/johto_violet_stage/VioletNicknameSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoVioletNicknameSpeechHouseRuntimeRoles == 64
JohtoVioletKylesHouseRuntimeBlocks:: INCBIN "data/johto_violet_stage/VioletKylesHouse.gold.blk"
ASSERT @ - JohtoVioletKylesHouseRuntimeBlocks == 16
JohtoVioletKylesHouseRuntimeHeader::
    db JOHTO_TRADITIONAL_HOUSE
    db 4, 4
    dw JohtoVioletKylesHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoVioletKylesHouseRuntimeObjects
ASSERT @ - JohtoVioletKylesHouseRuntimeHeader == 12
JohtoVioletKylesHouseRuntimeObjects::
    db $00
    db 2
    db 7, 3, 8, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 8, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoVioletKylesHouseRuntimeRoles:: INCBIN "data/johto_violet_stage/VioletKylesHouse.gold_roles.bin"
ASSERT @ - JohtoVioletKylesHouseRuntimeRoles == 64
