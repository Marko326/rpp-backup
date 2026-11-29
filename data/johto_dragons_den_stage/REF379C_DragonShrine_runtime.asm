; REF-379C Crystal-only physical shrine, no story or NPCs.
JohtoDragonShrineRuntimeBlocks379C::
    INCBIN "data/johto_dragons_den_stage/DragonShrine.crystal.blk"
ASSERT @ - JohtoDragonShrineRuntimeBlocks379C == 5 * 5
JohtoDragonShrineRuntimeHeader379C::
    db JOHTO_DRAGON_SHRINE
    db 5, 5
    dw JohtoDragonShrineRuntimeBlocks379C
    dw JohtoDragonShrineTextPointers379C
    dw JohtoDragonShrineScript379C
    db 0
    dw JohtoDragonShrineRuntimeObjects379C
ASSERT @ - JohtoDragonShrineRuntimeHeader379C == 12
ASSERT BANK(JohtoDragonShrineRuntimeHeader379C) == BANK(JohtoDragonShrineRuntimeBlocks379C)
JohtoDragonShrineScript379C::
    call EnableAutoTextBoxDrawing
    ret
JohtoDragonShrineTextPointers379C:
JohtoDragonShrineRuntimeObjects379C::
    db $00
    db 2
    db 9, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0 ; no signs/items
    db 0 ; no NPCs/events
