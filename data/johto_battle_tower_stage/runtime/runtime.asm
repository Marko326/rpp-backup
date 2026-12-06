; REF-410C: static Battle Tower; elevator is a closed door, no NPCs.
JohtoRoute40BattleTowerGateCrystalBlocks:: INCBIN "data/johto_battle_tower_stage/runtime/Route40BattleTowerGate.crystal.blk"
ASSERT @ - JohtoRoute40BattleTowerGateCrystalBlocks == 20
JohtoRoute40BattleTowerGateRuntimeBlocks:: INCBIN "maps/johto_pilot/Route29Route46Gate.runtime.blk"
ASSERT @ - JohtoRoute40BattleTowerGateRuntimeBlocks == 20
JohtoRoute40BattleTowerGateRuntimeHeader::
    db JOHTO_GATE
    db 4, 5
    dw JohtoRoute40BattleTowerGateRuntimeBlocks
    dw JohtoTowerScript410C
    dw JohtoTowerScript410C
    db 0
    dw JohtoRoute40BattleTowerGateRuntimeObjects
ASSERT @ - JohtoRoute40BattleTowerGateRuntimeHeader == 12
JohtoRoute40BattleTowerGateRuntimeObjects::
    db $0d
    db 4
    db 7, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoBattleTowerOutsideRuntimeBlocks:: INCBIN "data/johto_battle_tower_stage/runtime/BattleTowerOutside.crystal.blk"
ASSERT @ - JohtoBattleTowerOutsideRuntimeBlocks == 140
JohtoBattleTowerOutsideRuntimeHeader::
    db JOHTO_BATTLE_TOWER_OUTSIDE
    db 14, 10
    dw JohtoBattleTowerOutsideRuntimeBlocks
    dw JohtoTowerScript410C
    dw JohtoTowerScript410C
    db 0
    dw JohtoBattleTowerOutsideRuntimeObjects
ASSERT @ - JohtoBattleTowerOutsideRuntimeHeader == 12
JohtoBattleTowerOutsideRuntimeObjects::
    db $05
    db 4
    db 21, 8, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 21, 9, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 8, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 9, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoBattleTower1FRuntimeBlocks:: INCBIN "data/johto_battle_tower_stage/runtime/BattleTower1F.crystal.blk"
ASSERT @ - JohtoBattleTower1FRuntimeBlocks == 40
JohtoBattleTower1FRuntimeHeader::
    db JOHTO_BATTLE_TOWER_LOBBY
    db 5, 8
    dw JohtoBattleTower1FRuntimeBlocks
    dw JohtoTowerScript410C
    dw JohtoTowerScript410C
    db 0
    dw JohtoBattleTower1FRuntimeObjects
ASSERT @ - JohtoBattleTower1FRuntimeHeader == 12
JohtoBattleTower1FRuntimeObjects::
    db $00
    db 2
    db 9, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 8, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 0
JohtoTowerScript410C:
    call EnableAutoTextBoxDrawing
    ret
JohtoTowerOutsideGFX410C:: INCBIN "data/johto_battle_tower_stage/runtime/Outside.gfx.bin"
ASSERT @ - JohtoTowerOutsideGFX410C == $600
JohtoTowerOutsideMeta410C:: INCBIN "data/johto_battle_tower_stage/runtime/Outside.meta.bin"
ASSERT @ - JohtoTowerOutsideMeta410C == $400
JohtoTowerLobbyGFX410C:: INCBIN "data/johto_battle_tower_stage/runtime/Lobby.gfx.bin"
ASSERT @ - JohtoTowerLobbyGFX410C == $600
JohtoTowerLobbyMeta410C:: INCBIN "data/johto_battle_tower_stage/runtime/Lobby.meta.bin"
ASSERT @ - JohtoTowerLobbyMeta410C == $400
