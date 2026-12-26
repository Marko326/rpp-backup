; REF-380B: Crystal Route27 family executable-format headers and map-local roles.
; Activated by REF-380D; original Crystal source remains separate from runtime remap.
; Keep all pointer targets and the connection mirror in the same ROMX section.
JohtoTohjoFalls_GFX380B:: INCBIN "gfx/tilesets/johto_tohjo_falls.2bpp"
ASSERT @ - JohtoTohjoFalls_GFX380B == 96 * 16
JohtoTohjoFalls_Block380B:: INCBIN "gfx/blocksets/johto_tohjo_falls.bst"
ASSERT @ - JohtoTohjoFalls_Block380B == 64 * 16
JohtoRoute27House_GFX380B:: INCBIN "gfx/tilesets/johto_route27_house.2bpp"
ASSERT @ - JohtoRoute27House_GFX380B == 96 * 16
JohtoRoute27House_Block380B:: INCBIN "gfx/blocksets/johto_route27_house.bst"
ASSERT @ - JohtoRoute27House_Block380B == 64 * 16
JohtoRoute27OriginalCrystalBlocks380D:: INCBIN "data/johto_route27_stage/Route27.crystal.blk"
ASSERT @ - JohtoRoute27OriginalCrystalBlocks380D == 40 * 9
JohtoRoute27Blocks380B:: INCBIN "data/johto_route27_stage/Route27.runtime.blk"
ASSERT @ - JohtoRoute27Blocks380B == 40 * 9
JohtoRoute27NewBarkMirror380B:: INCBIN "maps/johto_pilot/NewBarkTown.runtime.blk"
ASSERT @ - JohtoRoute27NewBarkMirror380B == 10 * 9
JohtoRoute27HouseBlocks380B:: INCBIN "data/johto_route27_stage/Route27SandstormHouse.crystal.blk"
ASSERT @ - JohtoRoute27HouseBlocks380B == 4 * 4
JohtoTohjoFallsBlocks380B:: INCBIN "data/johto_route27_stage/TohjoFalls.crystal.blk"
ASSERT @ - JohtoTohjoFallsBlocks380B == 15 * 9

JohtoRoute27RuntimeHeader380B::
    db JOHTO_PILOT
    db 9, 40
    dw JohtoRoute27Blocks380B
    dw JohtoRoute27FamilyTextPointers380B
    dw JohtoRoute27FamilyScript380B
    db WEST ; Route26 east boundary intentionally closed
    ; Crystal connection west, NewBarkTown, 0. Same-bank mirror.
    db JOHTO_RUNTIME_MAP_HANDLE
    dw JohtoRoute27NewBarkMirror380B + 10 - 3
    dw wOverworldMap + (40 + 6) * 3
    db 9
    db 10
    db 0
    db 10 * 2 - 1
    dw wOverworldMap + 6 + 2 * 10
    dw JohtoRoute27RuntimeObjects380B
ASSERT @ - JohtoRoute27RuntimeHeader380B == 23
JohtoRoute27HouseRuntimeHeader380B::
    db JOHTO_ROUTE27_HOUSE
    db 4, 4
    dw JohtoRoute27HouseBlocks380B
    dw JohtoRoute27FamilyTextPointers380B
    dw JohtoRoute27FamilyScript380B
    db 0
    dw JohtoRoute27HouseRuntimeObjects380B
ASSERT @ - JohtoRoute27HouseRuntimeHeader380B == 12
JohtoTohjoFallsRuntimeHeader380B::
    db JOHTO_TOHJO_FALLS
    db 9, 15
    dw JohtoTohjoFallsBlocks380B
    dw JohtoRoute27FamilyTextPointers380B
    dw JohtoRoute27FamilyScript380B
    db 0
    dw JohtoTohjoFallsRuntimeObjects380B
ASSERT @ - JohtoTohjoFallsRuntimeHeader380B == 12
ASSERT BANK(JohtoRoute27RuntimeHeader380B) == BANK(JohtoRoute27Blocks380B)
ASSERT BANK(JohtoRoute27RuntimeHeader380B) == BANK(JohtoRoute27NewBarkMirror380B)
ASSERT BANK(JohtoRoute27HouseRuntimeHeader380B) == BANK(JohtoRoute27HouseBlocks380B)
ASSERT BANK(JohtoTohjoFallsRuntimeHeader380B) == BANK(JohtoTohjoFallsBlocks380B)
ASSERT BANK(JohtoTohjoFalls_Block380B) == BANK(JohtoTohjoFalls_GFX380B)
ASSERT BANK(JohtoRoute27House_Block380B) == BANK(JohtoRoute27House_GFX380B)
JohtoRoute27FamilyScript380B::
    call EnableAutoTextBoxDrawing
    ret
JohtoRoute27FamilyTextPointers380B:
JohtoRoute27RuntimeObjects380B::
    db $35
    db 3
    db 7, 33, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #1, house
    db 5, 26, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #2, west falls
    db 5, 36, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #3, east falls
    db 0 ; no signs/items
    db 0 ; no NPCs or events
JohtoRoute27HouseRuntimeObjects380B::
    db $00
    db 2
    db 7, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0
    db 0
JohtoTohjoFallsRuntimeObjects380B::
    db $09
    db 2
    db 15, 13, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 15, 25, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 0
    db 0
