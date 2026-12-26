; REF-376J: Gold B2F physical map, no events.
JohtoWhirlB2FRuntimeBlocks376J::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandB2F.gold.blk"
ASSERT @ - JohtoWhirlB2FRuntimeBlocks376J == 10 * 18
JohtoWhirlB2FRuntimeHeader376J::
    db JOHTO_DARK_CAVE
    db 18, 10
    dw JohtoWhirlB2FRuntimeBlocks376J
    dw JohtoWhirlB2FTextPointers376J
    dw JohtoWhirlB2FScript376J
    db 0
    dw JohtoWhirlB2FRuntimeObjects376J
ASSERT @ - JohtoWhirlB2FRuntimeHeader376J == 12
ASSERT BANK(JohtoWhirlB2FRuntimeHeader376J) == BANK(JohtoWhirlB2FRuntimeBlocks376J)
JohtoWhirlB2FScript376J::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlB2FTextPointers376J:
JohtoWhirlB2FRuntimeObjects376J::
    db $2E
    db 4
    db 5, 11, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> WHIRL_ISLAND_B1F
    db 11, 7, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> WHIRL_ISLAND_B1F
    db 25, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 -> WHIRL_ISLAND_LUGIA_CHAMBER
    db 31, 13, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 -> WHIRL_ISLAND_SW
    db 0 ; no items/signs
    db 0 ; no NPCs/events
