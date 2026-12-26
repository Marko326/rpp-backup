; REF-376I: Gold B1F physical map, no events.
JohtoWhirlB1FRuntimeBlocks376I::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandB1F.gold.blk"
ASSERT @ - JohtoWhirlB1FRuntimeBlocks376I == 20 * 18
JohtoWhirlB1FRuntimeHeader376I::
    db JOHTO_DARK_CAVE
    db 18, 20
    dw JohtoWhirlB1FRuntimeBlocks376I
    dw JohtoWhirlB1FTextPointers376I
    dw JohtoWhirlB1FScript376I
    db 0
    dw JohtoWhirlB1FRuntimeObjects376I
ASSERT @ - JohtoWhirlB1FRuntimeHeader376I == 12
ASSERT BANK(JohtoWhirlB1FRuntimeHeader376I) == BANK(JohtoWhirlB1FRuntimeBlocks376I)
JohtoWhirlB1FScript376I::
    call EnableAutoTextBoxDrawing
    ret
JohtoWhirlB1FTextPointers376I:
JohtoWhirlB1FRuntimeObjects376I::
    db $09
    db 9
    db 5, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 -> WHIRL_ISLAND_NW
    db 3, 35, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 -> WHIRL_ISLAND_NE
    db 9, 29, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 -> WHIRL_ISLAND_NE
    db 31, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 -> WHIRL_ISLAND_SW
    db 31, 23, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #5 -> WHIRL_ISLAND_SW
    db 29, 31, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #6 -> WHIRL_ISLAND_SE
    db 21, 25, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #7 -> WHIRL_ISLAND_B2F
    db 27, 13, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #8 -> WHIRL_ISLAND_B2F
    db 21, 17, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #9 -> WHIRL_ISLAND_CAVE
    db 0 ; no items/signs
    db 1 ; Gold physical Strength boulder only; no NPCs/events
    object SPRITE_BOULDER, 23, 26, STAY, BOULDER_MOVEMENT_BYTE_2, $1
