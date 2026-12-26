; REF-379C: Crystal physical-only Dragon's Den; no NPCs, encounters or story.
JohtoDragonsDenB1FRuntimeBlocks379B::
    INCBIN "data/johto_dragons_den_stage/DragonsDenB1F.crystal.blk"
ASSERT @ - JohtoDragonsDenB1FRuntimeBlocks379B == 20 * 18
JohtoDragonsDenB1FRuntimeHeader379B::
    db JOHTO_DRAGONS_DEN_CRYSTAL
    db 18, 20
    dw JohtoDragonsDenB1FRuntimeBlocks379B
    dw JohtoDragonsDenB1FTextPointers379B
    dw JohtoDragonsDenB1FScript379B
    db 0 ; no seamless connections
    dw JohtoDragonsDenB1FRuntimeObjects379B
ASSERT @ - JohtoDragonsDenB1FRuntimeHeader379B == 12
ASSERT BANK(JohtoDragonsDenB1FRuntimeHeader379B) == BANK(JohtoDragonsDenB1FRuntimeBlocks379B)
JohtoDragonsDenB1FScript379B::
    call EnableAutoTextBoxDrawing
    ret
JohtoDragonsDenB1FTextPointers379B:
JohtoDragonsDenB1FRuntimeObjects379B::
    db $71
    db 2
    db 3, 20, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 29, 19, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal shrine door
    db 0 ; no signs/items
    db 0 ; no NPCs/events
