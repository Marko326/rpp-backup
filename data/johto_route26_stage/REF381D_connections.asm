; Dormant connected headers, same BANK $54 as the existing Route27 assets.
; The active header descriptor still selects the original closed Route27 header.
; Both candidate headers refer to one shared Route26 runtime layout in this bank.
JohtoRoute26ConnectionMirror381D::
    INCBIN "data/johto_route26_stage/Route26.runtime.blk"
ASSERT @ - JohtoRoute26ConnectionMirror381D == 540
JohtoRoute27ConnectedHeader381D::
    db JOHTO_PILOT
    db 9, 40
    dw JohtoRoute27Blocks380B
    dw JohtoRoute27FamilyTextPointers380B
    dw JohtoRoute27FamilyScript380B
    db WEST | EAST
    ; West remains exactly the active New Bark connection.
    db JOHTO_RUNTIME_MAP_HANDLE
    dw JohtoRoute27NewBarkMirror380B + 7
    dw wOverworldMap + 138
    db 9, 10, 0, 19
    dw wOverworldMap + 26
    ; East: original offset -45 blocks. Include three extra preview rows.
    db JOHTO_RUNTIME_MAP_HANDLE
    dw JohtoRoute26ConnectionMirror381D + 420
    dw wOverworldMap + 43
    db 12, 10, 90, 0
    dw wOverworldMap + 17
    dw JohtoRoute27RuntimeObjects380B
ASSERT @ - JohtoRoute27ConnectedHeader381D == 34
JohtoRoute26ConnectedHeader381D::
    db JOHTO_PILOT
    db 54, 10
    dw JohtoRoute26ConnectionMirror381D
    dw JohtoRoute27FamilyTextPointers380B
    dw JohtoRoute27FamilyScript380B
    db WEST
    ; West: original offset +45 blocks, Y adjustment -90 ($a6).
    db JOHTO_RUNTIME_MAP_HANDLE
    dw JohtoRoute27Blocks380B + 37
    dw wOverworldMap + 768
    db 9, 40, $a6, 79
    dw wOverworldMap + 86
    dw JohtoRoute26ConnectedObjects381D
ASSERT @ - JohtoRoute26ConnectedHeader381D == 23
JohtoRoute26ConnectedObjects381D::
    db $05
    db 3
    db 5, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 57, 15, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 71, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0
    db 0
ASSERT @ - JohtoRoute26ConnectedObjects381D == 16
ASSERT BANK(JohtoRoute27ConnectedHeader381D) == BANK(JohtoRoute27Blocks380B)
ASSERT BANK(JohtoRoute27ConnectedHeader381D) == BANK(JohtoRoute27NewBarkMirror380B)
ASSERT BANK(JohtoRoute27ConnectedHeader381D) == BANK(JohtoRoute26ConnectionMirror381D)
ASSERT BANK(JohtoRoute26ConnectedHeader381D) == BANK(JohtoRoute27Blocks380B)
ASSERT BANK(JohtoRoute26ConnectedHeader381D) == BANK(JohtoRoute26ConnectionMirror381D)
ASSERT BANK(JohtoRoute26ConnectedHeader381D) == BANK(JohtoRoute26ConnectedObjects381D)
ASSERT BANK(JohtoRoute26ConnectedHeader381D) == BANK(JohtoRoute27FamilyScript380B)
ASSERT BANK(JohtoRoute26ConnectedHeader381D) == BANK(JohtoRoute27FamilyTextPointers380B)

; Prepared registry records, not part of any live table. Raw Route26 source
; remains distinct from the runtime remap (twelve ladder blocks).
JohtoRoute26OriginalBlocks381D::
    INCBIN "data/johto_route26_stage/Route26.crystal.blk"
ASSERT @ - JohtoRoute26OriginalBlocks381D == 540
JohtoRoute26HeaderRows381D::
    dw JohtoRoute26ConnectedHeader381D
    db BANK(JohtoRoute26ConnectedHeader381D)
    dw JohtoRoute26HealHouseRuntimeHeader381B
    db BANK(JohtoRoute26HealHouseRuntimeHeader381B)
    dw JohtoRoute26SiblingsHouseRuntimeHeader381B
    db BANK(JohtoRoute26SiblingsHouseRuntimeHeader381B)
    dw JohtoVictoryRoadGateRuntimeHeader381B
    db BANK(JohtoVictoryRoadGateRuntimeHeader381B)
ASSERT @ - JohtoRoute26HeaderRows381D == 4 * JOHTO_HEADER_DESCRIPTOR_BYTES
JohtoRoute26SourceRows381D::
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, 10, 54
    dw JohtoRoute26OriginalBlocks381D
    db BANK(JohtoRoute26OriginalBlocks381D)
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
    db MAP_REGION_JOHTO, JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 10, 9
    dw JohtoVictoryRoadGateBlocks381B
    db BANK(JohtoVictoryRoadGateBlocks381B)
ASSERT @ - JohtoRoute26SourceRows381D == 4 * JOHTO_PILOT_SOURCE_RECORD_BYTES
JohtoRoute26RuntimeRows381D::
    db JOHTO_ROUTE_26_LOCAL_ID, JOHTO_PILOT, 10, 54
    dw JohtoRoute26ConnectionMirror381D
    db BANK(JohtoRoute26ConnectionMirror381D)
    db JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID, JOHTO_ROUTE27_HOUSE, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
    db JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID, JOHTO_ROUTE27_HOUSE, 4, 4
    dw JohtoRoute26HouseBlocks381B
    db BANK(JohtoRoute26HouseBlocks381B)
    db JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, JOHTO_PARK_GATE, 10, 9
    dw JohtoVictoryRoadGateBlocks381B
    db BANK(JohtoVictoryRoadGateBlocks381B)
ASSERT @ - JohtoRoute26RuntimeRows381D == 4 * JOHTO_PILOT_RUNTIME_RECORD_SIZE
JohtoRoute26WarpRows381D::
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, 2, MAP_REGION_JOHTO, JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID, 1, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 2, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID, 3, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
ASSERT @ - JohtoRoute26WarpRows381D == 9 * JOHTO_REGISTERED_WARP_RECORD_BYTES
JohtoRoute26DirectRows381D::
    db MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID
    db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID
ASSERT @ - JohtoRoute26DirectRows381D == 10
