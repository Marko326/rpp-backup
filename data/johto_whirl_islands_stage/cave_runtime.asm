; REF-376I: Gold CAVE physical map, no events.
JohtoWhirlCaveRuntimeBlocks376I::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandCave.gold.blk"
ASSERT @ - JohtoWhirlCaveRuntimeBlocks376I == 5 * 9
JohtoWhirlCaveRuntimeHeader376I::
    db JOHTO_DARK_CAVE
    db 9, 5
    dw JohtoWhirlCaveRuntimeBlocks376I
    dw JohtoWhirlCaveTextPointers376I
    dw JohtoWhirlCaveScript376I
    db 0
    dw JohtoWhirlCaveRuntimeObjects376I
ASSERT @ - JohtoWhirlCaveRuntimeHeader376I == 12
ASSERT BANK(JohtoWhirlCaveRuntimeHeader376I) == BANK(JohtoWhirlCaveRuntimeBlocks376I)
JohtoWhirlCaveScript376I::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlCaveTextPointers376I:
JohtoWhirlCaveRuntimeObjects376I::
    db $09
    db 2
    db 5, 7, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> WHIRL_ISLAND_B1F
    db 13, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> WHIRL_ISLAND_NW
    db 0 ; no items/signs
    db 0 ; no NPCs/events
