; REF-411A physical maps + optional guide demonstration; no challenge events.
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
    dw JohtoTowerGuideTexts
    dw JohtoTowerGuideScript
    db 0
    dw JohtoBattleTower1FRuntimeObjects
ASSERT @ - JohtoBattleTower1FRuntimeHeader == 12
JohtoBattleTower1FRuntimeObjects::
    db $00
    db 3
    db 9, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 9, 8, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 1
    object SPRITE_CABLE_CLUB_WOMAN, 7, 6, STAY, DOWN, $1
JohtoTowerScript410C:
    call EnableAutoTextBoxDrawing
    ret
JohtoTowerOutsideGFX410C:: INCBIN "data/johto_battle_tower_stage/runtime/Outside.gfx.2bpp"
ASSERT @ - JohtoTowerOutsideGFX410C == $600
JohtoTowerOutsideMeta410C:: INCBIN "data/johto_battle_tower_stage/runtime/Outside.meta.bin"
ASSERT @ - JohtoTowerOutsideMeta410C == $400
JohtoTowerLobbyGFX410C:: INCBIN "data/johto_battle_tower_stage/runtime/Lobby.gfx.2bpp"
ASSERT @ - JohtoTowerLobbyGFX410C == $600
JohtoTowerLobbyMeta410C:: INCBIN "data/johto_battle_tower_stage/runtime/Lobby.meta.bin"
ASSERT @ - JohtoTowerLobbyMeta410C == $400

JohtoBattleTowerElevatorRuntimeBlocks:: INCBIN "data/johto_battle_tower_stage/runtime/BattleTowerElevator.crystal.blk"
ASSERT @ - JohtoBattleTowerElevatorRuntimeBlocks == 4
JohtoBattleTowerElevatorRuntimeHeader::
    db JOHTO_BATTLE_TOWER_LOBBY
    db 2, 2
    dw JohtoBattleTowerElevatorRuntimeBlocks
    dw JohtoTowerGuideTexts
    dw JohtoTowerGuideScript
    db 0
    dw JohtoBattleTowerElevatorRuntimeObjects
ASSERT @ - JohtoBattleTowerElevatorRuntimeHeader == 12
JohtoBattleTowerElevatorRuntimeObjects::
    db $00
    db 2
    db 3, 1, 2, JOHTO_REGISTERED_WARP_SELECTOR
    db 3, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 1
    object SPRITE_CABLE_CLUB_WOMAN, 1, 2, STAY, RIGHT, $1
JohtoBattleTowerElevatorRuntimeRoles:: INCBIN "data/johto_battle_tower_stage/runtime/Elevator.roles.bin"
ASSERT @ - JohtoBattleTowerElevatorRuntimeRoles == 16

JohtoBattleTowerHallwayRuntimeBlocks:: INCBIN "data/johto_battle_tower_stage/runtime/BattleTowerHallway.crystal.blk"
ASSERT @ - JohtoBattleTowerHallwayRuntimeBlocks == 22
JohtoBattleTowerHallwayRuntimeHeader::
    db JOHTO_BATTLE_TOWER_LOBBY
    db 2, 11
    dw JohtoBattleTowerHallwayRuntimeBlocks
    dw JohtoTowerGuideTexts
    dw JohtoTowerGuideScript
    db 0
    dw JohtoBattleTowerHallwayRuntimeObjects
ASSERT @ - JohtoBattleTowerHallwayRuntimeHeader == 12
JohtoBattleTowerHallwayRuntimeObjects::
    db $00
    db 6
    db 1, 11, 1, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 5, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 13, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 15, 0, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 1
    object SPRITE_CABLE_CLUB_WOMAN, 11, 2, STAY, DOWN, $1
JohtoBattleTowerHallwayRuntimeRoles:: INCBIN "data/johto_battle_tower_stage/runtime/Hallway.roles.bin"
ASSERT @ - JohtoBattleTowerHallwayRuntimeRoles == 88

JohtoBattleTowerBattleRoomRuntimeBlocks:: INCBIN "data/johto_battle_tower_stage/runtime/BattleTowerBattleRoom.crystal.blk"
ASSERT @ - JohtoBattleTowerBattleRoomRuntimeBlocks == 16
JohtoBattleTowerBattleRoomRuntimeHeader::
    db JOHTO_BATTLE_TOWER_LOBBY
    db 4, 4
    dw JohtoBattleTowerBattleRoomRuntimeBlocks
    dw JohtoTowerGuideTexts
    dw JohtoTowerGuideScript
    db 0
    dw JohtoBattleTowerBattleRoomRuntimeObjects
ASSERT @ - JohtoBattleTowerBattleRoomRuntimeHeader == 12
JohtoBattleTowerBattleRoomRuntimeObjects::
    db $00
    db 2
    db 7, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 7, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR
    db 0, 1
    object SPRITE_CABLE_CLUB_WOMAN, 1, 6, STAY, RIGHT, $1
JohtoBattleTowerBattleRoomRuntimeRoles:: INCBIN "data/johto_battle_tower_stage/runtime/BattleRoom.roles.bin"
ASSERT @ - JohtoBattleTowerBattleRoomRuntimeRoles == 64

; REF-411A: same role codec and movement checks as New Bark, local to $6B.
JohtoTowerGrid411A:
    ld a, [wCurLocalMapID]
    cp JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID
    jr z, .Elevator
    cp JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID
    jr z, .Hallway
    cp JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID
    jr z, .BattleRoom
    and a
    ret
.Elevator
    ld hl, JohtoBattleTowerElevatorRuntimeRoles
    ld de, $0404
    scf
    ret
.Hallway
    ld hl, JohtoBattleTowerHallwayRuntimeRoles
    ld de, $1604
    scf
    ret
.BattleRoom
    ld hl, JohtoBattleTowerBattleRoomRuntimeRoles
    ld de, $0808
    scf
    ret
JohtoTowerTarget411A:
    call JohtoTowerGrid411A
    ret nc
    ld a, [wYCoord]
    cp e
    jr nc, .bad
    ld b, a
    ld a, [wXCoord]
    cp d
    jr nc, .bad
    ld c, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .bad
    inc c
    jr .check
.up
    dec b
    jr .check
.down
    inc b
    jr .check
.left
    dec c
.check
    ld a, b
    cp e
    jr nc, .bad
    ld a, c
    cp d
    jr nc, .bad
    scf
    ret
.bad
    and a
    ret
JohtoTowerEdge411A::
    call JohtoTowerTarget411A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoTowerRole411A:
    ld a, d
    ld d, 0
    ld e, c
    add hl, de
    ld e, a
    ld a, b
    and a
    jr z, .done
.row
    add hl, de
    dec a
    jr nz, .row
.done
    ld a, [hl]
    ret
JohtoTowerCurrentRole411A:
    call JohtoTowerGrid411A
    jr nc, .bad
    ld a, [wYCoord]
    cp e
    jr nc, .bad
    ld b, a
    ld a, [wXCoord]
    cp d
    jr nc, .bad
    ld c, a
    call JohtoTowerRole411A
    ret
.bad
    ld a, 1 ; WALL
    ret
JohtoTowerCarpet411A::
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_LEFT
    jr z, .left401A
    cp PLAYER_DIR_DOWN
    jr nz, .no
    call JohtoTowerCurrentRole411A
    cp 3
    jr .check401A
.left401A
    call JohtoTowerCurrentRole411A
    cp 14 ; original left carpet
.check401A
    jr nz, .no
    ld e, 1
    ret
.no
    ld e, 0
    ret
JohtoTowerMode411A::
    call JohtoTowerCurrentRole411A
    cp 2 ; STAIRCASE
    ld e, 1 ; carpet collision only
    ret nz
    ld e, 2 ; step-on stairs
    ret
JohtoTowerLand411A::
    call JohtoTowerCarpet411A
    ld a, e
    and a
    jr nz, .blocked
    call JohtoTowerCurrentRole411A
    ; REF-407C: Gold HOP_DOWN is land. Adjacent WALL blocks the step;
    ; Dance Theater's gateway then tries a coordinate-guarded hop.
    cp 16 ; UP_WALL: no upward departure
    jr nz, .target401A
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .blocked
.target401A
    call JohtoTowerTarget411A
    jr nc, .blocked
    call JohtoTowerRole411A
    and a ; FLOOR
    jr z, .allowed
    cp 2 ; STAIRCASE
    jr z, .allowed
    cp 3 ; DOWN carpet
    jr z, .allowed
    cp 14 ; LEFT carpet
    jr z, .allowed
    cp 17 ; HOP_DOWN: takeoff is passable, including approach stairs
    jr z, .allowed
    cp 16 ; UP_WALL: no downward entry
    jr nz, .blocked
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret

INCLUDE "data/johto_battle_tower_stage/runtime/guide.asm"
