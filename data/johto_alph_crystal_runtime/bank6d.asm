; REF-412B: isolated Crystal hidden room assets and headers, bank $6D.
JohtoRuinsOfAlphOmanyteWordRoomRuntimeBlocks::
    INCBIN "data/johto_alph_crystal_runtime/OmanyteWordRoom.blk"
ASSERT @ - JohtoRuinsOfAlphOmanyteWordRoomRuntimeBlocks == 80
JohtoAlphOmanyteWordRoomGFX412B:: INCBIN "data/johto_alph_crystal_runtime/OmanyteWordRoom.compact.2bpp"
ASSERT @ - JohtoAlphOmanyteWordRoomGFX412B == $600
JohtoAlphOmanyteWordRoomMeta412B:: INCBIN "data/johto_alph_crystal_runtime/OmanyteWordRoom.metatiles.bin"
ASSERT @ - JohtoAlphOmanyteWordRoomMeta412B == $400
ASSERT BANK(JohtoAlphOmanyteWordRoomGFX412B) == BANK(JohtoAlphOmanyteWordRoomMeta412B)
JohtoRuinsOfAlphAerodactylWordRoomRuntimeBlocks::
    INCBIN "data/johto_alph_crystal_runtime/AerodactylWordRoom.blk"
ASSERT @ - JohtoRuinsOfAlphAerodactylWordRoomRuntimeBlocks == 70
JohtoAlphAerodactylWordRoomGFX412B:: INCBIN "data/johto_alph_crystal_runtime/AerodactylWordRoom.compact.2bpp"
ASSERT @ - JohtoAlphAerodactylWordRoomGFX412B == $600
JohtoAlphAerodactylWordRoomMeta412B:: INCBIN "data/johto_alph_crystal_runtime/AerodactylWordRoom.metatiles.bin"
ASSERT @ - JohtoAlphAerodactylWordRoomMeta412B == $400
ASSERT BANK(JohtoAlphAerodactylWordRoomGFX412B) == BANK(JohtoAlphAerodactylWordRoomMeta412B)
JohtoRuinsOfAlphHoOhWordRoomRuntimeBlocks::
    INCBIN "data/johto_alph_crystal_runtime/HoOhWordRoom.blk"
ASSERT @ - JohtoRuinsOfAlphHoOhWordRoomRuntimeBlocks == 120
JohtoAlphHoOhWordRoomGFX412B:: INCBIN "data/johto_alph_crystal_runtime/HoOhWordRoom.compact.2bpp"
ASSERT @ - JohtoAlphHoOhWordRoomGFX412B == $600
JohtoAlphHoOhWordRoomMeta412B:: INCBIN "data/johto_alph_crystal_runtime/HoOhWordRoom.metatiles.bin"
ASSERT @ - JohtoAlphHoOhWordRoomMeta412B == $400
ASSERT BANK(JohtoAlphHoOhWordRoomGFX412B) == BANK(JohtoAlphHoOhWordRoomMeta412B)
JohtoRuinsOfAlphOmanyteWordRoomRuntimeHeader::
    db JOHTO_ALPH_OMANYTE_WORD_ROOM
    db 8, 10
    dw JohtoRuinsOfAlphOmanyteWordRoomRuntimeBlocks
    dw JohtoAlphHiddenText6D412B
    dw JohtoAlphHiddenScript6D412B
    db 0
    dw JohtoRuinsOfAlphOmanyteWordRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphOmanyteWordRoomRuntimeHeader == 12
JohtoRuinsOfAlphOmanyteWordRoomRuntimeObjects::
    db $00 ; Crystal border
    db 3
    db 7, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 7, 10, 3, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 13, 17, 5, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoRuinsOfAlphAerodactylWordRoomRuntimeHeader::
    db JOHTO_ALPH_AERODACTYL_WORD_ROOM
    db 7, 10
    dw JohtoRuinsOfAlphAerodactylWordRoomRuntimeBlocks
    dw JohtoAlphHiddenText6D412B
    dw JohtoAlphHiddenScript6D412B
    db 0
    dw JohtoRuinsOfAlphAerodactylWordRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphAerodactylWordRoomRuntimeHeader == 12
JohtoRuinsOfAlphAerodactylWordRoomRuntimeObjects::
    db $00 ; Crystal border
    db 3
    db 5, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 5, 10, 3, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 11, 17, 7, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoRuinsOfAlphHoOhWordRoomRuntimeHeader::
    db JOHTO_ALPH_HO_OH_WORD_ROOM
    db 12, 10
    dw JohtoRuinsOfAlphHoOhWordRoomRuntimeBlocks
    dw JohtoAlphHiddenText6D412B
    dw JohtoAlphHiddenScript6D412B
    db 0
    dw JohtoRuinsOfAlphHoOhWordRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphHoOhWordRoomRuntimeHeader == 12
JohtoRuinsOfAlphHoOhWordRoomRuntimeObjects::
    db $00 ; Crystal border
    db 3
    db 9, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 9, 10, 3, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 21, 17, 1, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoAlphHiddenText6D412B:
JohtoAlphHiddenScript6D412B:
    call EnableAutoTextBoxDrawing
    ret
