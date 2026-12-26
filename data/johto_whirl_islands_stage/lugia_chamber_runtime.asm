; REF-376K: Gold Lugia chamber physical map, no events.
JohtoWhirlLugiaRuntimeBlocks376K::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandLugiaChamber.gold.blk"
ASSERT @ - JohtoWhirlLugiaRuntimeBlocks376K == 10 * 9
JohtoWhirlLugiaRuntimeHeader376K::
    db JOHTO_DARK_CAVE
    db 9, 10
    dw JohtoWhirlLugiaRuntimeBlocks376K
    dw JohtoWhirlLugiaTextPointers376K
    dw JohtoWhirlLugiaScript376K
    db 0
    dw JohtoWhirlLugiaRuntimeObjects376K
ASSERT @ - JohtoWhirlLugiaRuntimeHeader376K == 12
ASSERT BANK(JohtoWhirlLugiaRuntimeHeader376K) == BANK(JohtoWhirlLugiaRuntimeBlocks376K)
JohtoWhirlLugiaScript376K::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlLugiaTextPointers376K:
JohtoWhirlLugiaRuntimeObjects376K::
    db $0F
    db 1
    db 13, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> WHIRL_ISLAND_B2F #3
    db 0 ; no items/signs
    db 0 ; no NPCs/events
