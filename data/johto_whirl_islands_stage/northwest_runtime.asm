; Gold Whirl Island NW — REF-376I internal connections active, B2F active; Lugia closed.
JohtoWhirlNWRuntimeBlocks376G::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandNW.gold.blk"
ASSERT @ - JohtoWhirlNWRuntimeBlocks376G == 5 * 9
JohtoWhirlNWRuntimeHeader376G::
    db JOHTO_DARK_CAVE
    db 9, 5
    dw JohtoWhirlNWRuntimeBlocks376G
    dw JohtoWhirlNWTextPointers376G
    dw JohtoWhirlNWScript376G
    db 0
    dw JohtoWhirlNWRuntimeObjects376G
ASSERT @ - JohtoWhirlNWRuntimeHeader376G == 12
ASSERT BANK(JohtoWhirlNWRuntimeHeader376G) == BANK(JohtoWhirlNWRuntimeBlocks376G)
JohtoWhirlNWScript376G::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlNWTextPointers376G:
JohtoWhirlNWRuntimeObjects376G::
    db $09
    db 4
    db 7, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> ROUTE_41
    db 3, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> WHIRL_ISLAND_B1F
    db 15, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 -> WHIRL_ISLAND_SW
    db 15, 7, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 -> WHIRL_ISLAND_CAVE
    db 0 ; no items/signs
    db 0 ; no NPCs/events
