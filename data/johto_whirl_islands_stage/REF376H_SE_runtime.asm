; Gold Whirl Island SE — REF-376I internal connections active, B2F active; Lugia closed.
JohtoWhirlSERuntimeBlocks376H::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandSE.gold.blk"
ASSERT @ - JohtoWhirlSERuntimeBlocks376H == 5 * 9
JohtoWhirlSERuntimeHeader376H::
    db JOHTO_DARK_CAVE
    db 9, 5
    dw JohtoWhirlSERuntimeBlocks376H
    dw JohtoWhirlSETextPointers376H
    dw JohtoWhirlSEScript376H
    db 0
    dw JohtoWhirlSERuntimeObjects376H
ASSERT @ - JohtoWhirlSERuntimeHeader376H == 12
ASSERT BANK(JohtoWhirlSERuntimeHeader376H) == BANK(JohtoWhirlSERuntimeBlocks376H)
JohtoWhirlSEScript376H::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlSETextPointers376H:
JohtoWhirlSERuntimeObjects376H::
    db $0F
    db 2
    db 13, 5, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> ROUTE_41
    db 3, 5, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> WHIRL_ISLAND_B1F
    db 0 ; no items/signs
    db 0 ; no NPCs/events
