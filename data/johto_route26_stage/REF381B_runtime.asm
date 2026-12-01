; REF-381B: linked but UNREGISTERED runtime-format resources in ROMX $55.
; No map selector, connection, Warp routing, global field dispatch or ID allocation.
; Two houses share the exact House1 layout/roles; object ordinals remain independent.
; Gate uses Park Gate art only: original tile assignments match, map-local collision
; and shared-gate behavior still require activation review. No external exit active.
JohtoRoute26Blocks381B:: INCBIN "data/johto_route26_stage/Route26.runtime.blk"
ASSERT @ - JohtoRoute26Blocks381B == 540
JohtoRoute26HouseBlocks381B:: INCBIN "data/johto_route26_stage/Route26HealHouse.crystal.blk"
ASSERT @ - JohtoRoute26HouseBlocks381B == 16
JohtoVictoryRoadGateBlocks381B:: INCBIN "data/johto_route26_stage/VictoryRoadGate.crystal.blk"
ASSERT @ - JohtoVictoryRoadGateBlocks381B == 90

JohtoRoute26RuntimeHeader381B::
    db JOHTO_PILOT
    db 54, 10
    dw JohtoRoute26Blocks381B
    dw JohtoRoute26FamilyTextPointers381B
    dw JohtoRoute26FamilyScript381B
    db 0 ; all connections closed until activation
    dw JohtoRoute26RuntimeObjects381B
ASSERT @ - JohtoRoute26RuntimeHeader381B == 12
ASSERT BANK(JohtoRoute26RuntimeHeader381B) == BANK(JohtoRoute26Blocks381B)

JohtoRoute26HealHouseRuntimeHeader381B::
    db JOHTO_ROUTE27_HOUSE
    db 4, 4
    dw JohtoRoute26HouseBlocks381B
    dw JohtoRoute26FamilyTextPointers381B
    dw JohtoRoute26FamilyScript381B
    db 0 ; all connections closed until activation
    dw JohtoRoute26HealHouseRuntimeObjects381B
ASSERT @ - JohtoRoute26HealHouseRuntimeHeader381B == 12
ASSERT BANK(JohtoRoute26HealHouseRuntimeHeader381B) == BANK(JohtoRoute26HouseBlocks381B)

JohtoRoute26SiblingsHouseRuntimeHeader381B::
    db JOHTO_ROUTE27_HOUSE
    db 4, 4
    dw JohtoRoute26HouseBlocks381B
    dw JohtoRoute26FamilyTextPointers381B
    dw JohtoRoute26FamilyScript381B
    db 0 ; all connections closed until activation
    dw JohtoRoute26SiblingsHouseRuntimeObjects381B
ASSERT @ - JohtoRoute26SiblingsHouseRuntimeHeader381B == 12
ASSERT BANK(JohtoRoute26SiblingsHouseRuntimeHeader381B) == BANK(JohtoRoute26HouseBlocks381B)

JohtoVictoryRoadGateRuntimeHeader381B::
    db JOHTO_PARK_GATE
    db 9, 10
    dw JohtoVictoryRoadGateBlocks381B
    dw JohtoRoute26FamilyTextPointers381B
    dw JohtoRoute26FamilyScript381B
    db 0 ; all connections closed until activation
    dw JohtoVictoryRoadGateRuntimeObjects381B
ASSERT @ - JohtoVictoryRoadGateRuntimeHeader381B == 12
ASSERT BANK(JohtoVictoryRoadGateRuntimeHeader381B) == BANK(JohtoVictoryRoadGateBlocks381B)

JohtoRoute26FamilyScript381B::
    call EnableAutoTextBoxDrawing
    ret
JohtoRoute26FamilyTextPointers381B:
JohtoRoute26RuntimeObjects381B::
    db $05
    db 3
    db 5, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #1
    db 57, 15, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #2
    db 71, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #3
    db 0 ; no signs/items
    db 0 ; no NPCs/events
JohtoRoute26HealHouseRuntimeObjects381B::
    db $00
    db 2
    db 7, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #1
    db 7, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #2
    db 0 ; no signs/items
    db 0 ; no NPCs/events
JohtoRoute26SiblingsHouseRuntimeObjects381B::
    db $00
    db 2
    db 7, 2, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #1
    db 7, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #2
    db 0 ; no signs/items
    db 0 ; no NPCs/events
JohtoVictoryRoadGateRuntimeObjects381B::
    db $00
    db 8
    db 7, 17, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #1 external CLOSED
    db 7, 18, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #2 external CLOSED
    db 17, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #3
    db 17, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #4
    db 0, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #5 external CLOSED
    db 0, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #6 external CLOSED
    db 7, 1, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #7 external CLOSED
    db 7, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #8 external CLOSED
    db 0 ; no signs/items
    db 0 ; no NPCs/events
