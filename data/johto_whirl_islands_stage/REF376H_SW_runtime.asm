; Gold Whirl Island SW — REF-376I internal connections active, B2F active; Lugia closed.
JohtoWhirlSWRuntimeBlocks376H::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandSW.gold.blk"
ASSERT @ - JohtoWhirlSWRuntimeBlocks376H == 10 * 9
JohtoWhirlSWRuntimeHeader376H::
    db JOHTO_DARK_CAVE
    db 9, 10
    dw JohtoWhirlSWRuntimeBlocks376H
    dw JohtoWhirlSWTextPointers376H
    dw JohtoWhirlSWScript376H
    db 0
    dw JohtoWhirlSWRuntimeObjects376H
ASSERT @ - JohtoWhirlSWRuntimeHeader376H == 12
ASSERT BANK(JohtoWhirlSWRuntimeHeader376H) == BANK(JohtoWhirlSWRuntimeBlocks376H)
JohtoWhirlSWScript376H::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlSWTextPointers376H:
JohtoWhirlSWRuntimeObjects376H::
    db $09
    db 5
    db 7, 5, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> ROUTE_41
    db 3, 17, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> WHIRL_ISLAND_B1F
    db 3, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 -> WHIRL_ISLAND_B1F
    db 15, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 -> WHIRL_ISLAND_NW
    db 15, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 -> WHIRL_ISLAND_B2F
    db 0 ; no items/signs
    db 0 ; no NPCs/events
