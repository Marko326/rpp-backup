; REF-379B: Gold physical-only Dragon's Den; no objects, encounters or story.
JohtoDragonsDen1FRuntimeBlocks379B::
    INCBIN "data/johto_dragons_den_stage/DragonsDen1F.gold.blk"
ASSERT @ - JohtoDragonsDen1FRuntimeBlocks379B == 5 * 9
JohtoDragonsDen1FRuntimeHeader379B::
    db JOHTO_DARK_CAVE
    db 9, 5
    dw JohtoDragonsDen1FRuntimeBlocks379B
    dw JohtoDragonsDen1FTextPointers379B
    dw JohtoDragonsDen1FScript379B
    db 0 ; no seamless connections
    dw JohtoDragonsDen1FRuntimeObjects379B
ASSERT @ - JohtoDragonsDen1FRuntimeHeader379B == 12
ASSERT BANK(JohtoDragonsDen1FRuntimeHeader379B) == BANK(JohtoDragonsDen1FRuntimeBlocks379B)
JohtoDragonsDen1FScript379B::
    call EnableAutoTextBoxDrawing
    ret
JohtoDragonsDen1FTextPointers379B:
JohtoDragonsDen1FRuntimeObjects379B::
    db $09
    db 4
    db 5, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 13, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0 ; no signs/items
    db 0 ; no NPCs/events
