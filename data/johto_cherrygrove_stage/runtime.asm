; REF-398A: original Gold blocks, native shared atlases, no NPC/story.
JohtoCherrygroveMartRuntimeBlocks:: INCBIN "data/johto_cherrygrove_stage/CherrygroveMart.gold.blk"
ASSERT @ - JohtoCherrygroveMartRuntimeBlocks == 24
JohtoCherrygroveMartRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 6
    dw JohtoCherrygroveMartRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoCherrygroveMartRuntimeObjects
ASSERT @ - JohtoCherrygroveMartRuntimeHeader == 12
JohtoCherrygroveMartRuntimeObjects::
    db $00
    db 2
    db 7, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoCherrygroveMartRuntimeRoles:: INCBIN "data/johto_cherrygrove_stage/CherrygroveMart.gold_roles.bin"
ASSERT @ - JohtoCherrygroveMartRuntimeRoles == 96
JohtoCherrygroveGymSpeechHouseRuntimeBlocks:: INCBIN "data/johto_cherrygrove_stage/CherrygroveGymSpeechHouse.gold.blk"
ASSERT @ - JohtoCherrygroveGymSpeechHouseRuntimeBlocks == 16
JohtoCherrygroveGymSpeechHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoCherrygroveGymSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoCherrygroveGymSpeechHouseRuntimeObjects
ASSERT @ - JohtoCherrygroveGymSpeechHouseRuntimeHeader == 12
JohtoCherrygroveGymSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoCherrygroveGymSpeechHouseRuntimeRoles:: INCBIN "data/johto_cherrygrove_stage/CherrygroveGymSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoCherrygroveGymSpeechHouseRuntimeRoles == 64
JohtoCherrygroveEvolutionSpeechHouseRuntimeBlocks:: INCBIN "data/johto_cherrygrove_stage/CherrygroveEvolutionSpeechHouse.gold.blk"
ASSERT @ - JohtoCherrygroveEvolutionSpeechHouseRuntimeBlocks == 16
JohtoCherrygroveEvolutionSpeechHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoCherrygroveEvolutionSpeechHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoCherrygroveEvolutionSpeechHouseRuntimeObjects
ASSERT @ - JohtoCherrygroveEvolutionSpeechHouseRuntimeHeader == 12
JohtoCherrygroveEvolutionSpeechHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoCherrygroveEvolutionSpeechHouseRuntimeRoles:: INCBIN "data/johto_cherrygrove_stage/CherrygroveEvolutionSpeechHouse.gold_roles.bin"
ASSERT @ - JohtoCherrygroveEvolutionSpeechHouseRuntimeRoles == 64
JohtoRoute30BerryHouseRuntimeBlocks:: INCBIN "data/johto_cherrygrove_stage/Route30BerryHouse.gold.blk"
ASSERT @ - JohtoRoute30BerryHouseRuntimeBlocks == 16
JohtoRoute30BerryHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoRoute30BerryHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoRoute30BerryHouseRuntimeObjects
ASSERT @ - JohtoRoute30BerryHouseRuntimeHeader == 12
JohtoRoute30BerryHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoRoute30BerryHouseRuntimeRoles:: INCBIN "data/johto_cherrygrove_stage/Route30BerryHouse.gold_roles.bin"
ASSERT @ - JohtoRoute30BerryHouseRuntimeRoles == 64
JohtoMrPokemonsHouseRuntimeBlocks:: INCBIN "data/johto_cherrygrove_stage/MrPokemonsHouse.gold.blk"
ASSERT @ - JohtoMrPokemonsHouseRuntimeBlocks == 16
JohtoMrPokemonsHouseRuntimeHeader::
    db JOHTO_ALPH_FACILITY
    db 4, 4
    dw JohtoMrPokemonsHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoMrPokemonsHouseRuntimeObjects
ASSERT @ - JohtoMrPokemonsHouseRuntimeHeader == 12
JohtoMrPokemonsHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoMrPokemonsHouseRuntimeRoles:: INCBIN "data/johto_cherrygrove_stage/MrPokemonsHouse.gold_roles.bin"
ASSERT @ - JohtoMrPokemonsHouseRuntimeRoles == 64
; C=1 before step / C=0 after step. Called after UP-facing guard.
JohtoCherryDoorMatch398A:
    ld hl, .doors
.loop
    ld a, [hli]
    cp $ff
    ret z
    ld b, a
    ld a, [wCurLocalMapID]
    cp b
    jr nz, .skip
    ld a, [hli]
    ld b, a
    ld a, [wXCoord]
    cp b
    jr nz, .skipY
    ld a, [hli]
    add c
    ld b, a
    ld a, [wYCoord]
    cp b
    jr nz, .loop
    ld e, 1
    ret
.skip
    inc hl
.skipY
    inc hl
    jr .loop
.doors
    db JOHTO_CHERRYGROVE_LOCAL_ID, 23, 3
    db JOHTO_CHERRYGROVE_LOCAL_ID, 17, 7
    db JOHTO_CHERRYGROVE_LOCAL_ID, 31, 11
    db JOHTO_ROUTE_30_LOCAL_ID, 7, 39
    db JOHTO_ROUTE_30_LOCAL_ID, 17, 5
    db JOHTO_CHERRYGROVE_LOCAL_ID, 25, 9
    db JOHTO_CHERRYGROVE_LOCAL_ID, 29, 3
    db JOHTO_VIOLET_CITY_LOCAL_ID, 9, 17
    db JOHTO_VIOLET_CITY_LOCAL_ID, 30, 17
    db JOHTO_VIOLET_CITY_LOCAL_ID, 3, 15
    db JOHTO_VIOLET_CITY_LOCAL_ID, 21, 29
    db JOHTO_VIOLET_CITY_LOCAL_ID, 23, 5
    db JOHTO_VIOLET_CITY_LOCAL_ID, 31, 25
    db JOHTO_ECRUTEAK_CITY_LOCAL_ID, 5, 21
    db JOHTO_ECRUTEAK_CITY_LOCAL_ID, 23, 21
    db JOHTO_ECRUTEAK_CITY_LOCAL_ID, 29, 21
    db JOHTO_ECRUTEAK_CITY_LOCAL_ID, 13, 27
    db JOHTO_OLIVINE_CITY_LOCAL_ID, 25, 11
    db JOHTO_OLIVINE_CITY_LOCAL_ID, 29, 11
    db JOHTO_OLIVINE_CITY_LOCAL_ID, 13, 15
    db JOHTO_OLIVINE_CITY_LOCAL_ID, 7, 21
    db JOHTO_OLIVINE_CITY_LOCAL_ID, 19, 17
    db JOHTO_ROUTE_39_LOCAL_ID, 1, 3
    db JOHTO_ROUTE_39_LOCAL_ID, 5, 3
    db JOHTO_CIANWOOD_CITY_LOCAL_ID, 17, 41
    db JOHTO_CIANWOOD_CITY_LOCAL_ID, 15, 47
    db JOHTO_CIANWOOD_CITY_LOCAL_ID, 9, 31
    db JOHTO_CIANWOOD_CITY_LOCAL_ID, 15, 37
    db JOHTO_CIANWOOD_CITY_LOCAL_ID, 5, 17
    db JOHTO_MAHOGANY_TOWN_LOCAL_ID, 17, 7
    db JOHTO_LAKE_OF_RAGE_LOCAL_ID, 7, 3
    db JOHTO_LAKE_OF_RAGE_LOCAL_ID, 27, 31
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, 13, 21
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, 29, 23
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, 15, 29
    db JOHTO_BLACKTHORN_CITY_LOCAL_ID, 9, 31
    db $ff
