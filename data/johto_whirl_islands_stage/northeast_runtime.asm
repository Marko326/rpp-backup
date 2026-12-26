; Gold Whirl Island NE — REF-376I internal connections active, B2F active; Lugia closed.
JohtoWhirlNERuntimeBlocks376H::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandNE.gold.blk"
ASSERT @ - JohtoWhirlNERuntimeBlocks376H == 10 * 9
JohtoWhirlNERuntimeHeader376H::
    db JOHTO_DARK_CAVE
    db 9, 10
    dw JohtoWhirlNERuntimeBlocks376H
    dw JohtoWhirlNETextPointers376H
    dw JohtoWhirlNEScript376H
    db 0
    dw JohtoWhirlNERuntimeObjects376H
ASSERT @ - JohtoWhirlNERuntimeHeader376H == 12
ASSERT BANK(JohtoWhirlNERuntimeHeader376H) == BANK(JohtoWhirlNERuntimeBlocks376H)
JohtoWhirlNEScript376H::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlNETextPointers376H:
JohtoWhirlNERuntimeObjects376H::
    db $09
    db 3
    db 13, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> ROUTE_41
    db 3, 17, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> WHIRL_ISLAND_B1F
    db 11, 13, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 -> WHIRL_ISLAND_B1F
    db 0 ; no items/signs
    db 0 ; no NPCs/events
