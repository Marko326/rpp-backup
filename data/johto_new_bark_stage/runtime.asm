; REF-397A: five original Gold interiors. No story, objects, or new-game changes.
JohtoElmsLabRuntimeBlocks:: INCBIN "data/johto_new_bark_stage/ElmsLab.gold.blk"
ASSERT @ - JohtoElmsLabRuntimeBlocks == 30
JohtoElmsLabRuntimeHeader::
    db JOHTO_NEW_BARK_LAB
    db 6, 5
    dw JohtoElmsLabRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoElmsLabRuntimeObjects
ASSERT @ - JohtoElmsLabRuntimeHeader == 12
JohtoElmsLabRuntimeObjects::
    db $00
    db 2
    db 11, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 11, 5, 1, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 0, 0
JohtoElmsLabRuntimeRoles:: INCBIN "data/johto_new_bark_stage/ElmsLab.gold_roles.bin"
ASSERT @ - JohtoElmsLabRuntimeRoles == 120
JohtoPlayersHouse1FRuntimeBlocks:: INCBIN "data/johto_new_bark_stage/PlayersHouse1F.gold.blk"
ASSERT @ - JohtoPlayersHouse1FRuntimeBlocks == 20
JohtoPlayersHouse1FRuntimeHeader::
    db JOHTO_PLAYERS_HOUSE
    db 4, 5
    dw JohtoPlayersHouse1FRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoPlayersHouse1FRuntimeObjects
ASSERT @ - JohtoPlayersHouse1FRuntimeHeader == 12
JohtoPlayersHouse1FRuntimeObjects::
    db $00
    db 3
    db 7, 6, 2, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 7, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 0, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR ; STAIRCASE
    db 0, 0
JohtoPlayersHouse1FRuntimeRoles:: INCBIN "data/johto_new_bark_stage/PlayersHouse1F.gold_roles.bin"
ASSERT @ - JohtoPlayersHouse1FRuntimeRoles == 80
JohtoPlayersHouse2FRuntimeBlocks:: INCBIN "data/johto_new_bark_stage/PlayersHouse2F.gold.blk"
ASSERT @ - JohtoPlayersHouse2FRuntimeBlocks == 12
JohtoPlayersHouse2FRuntimeHeader::
    db JOHTO_PLAYERS_ROOM
    db 3, 4
    dw JohtoPlayersHouse2FRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoPlayersHouse2FRuntimeObjects
ASSERT @ - JohtoPlayersHouse2FRuntimeHeader == 12
JohtoPlayersHouse2FRuntimeObjects::
    db $00
    db 1
    db 0, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR ; STAIRCASE
    db 0, 0
JohtoPlayersHouse2FRuntimeRoles:: INCBIN "data/johto_new_bark_stage/PlayersHouse2F.gold_roles.bin"
ASSERT @ - JohtoPlayersHouse2FRuntimeRoles == 48
JohtoPlayersNeighborsHouseRuntimeBlocks:: INCBIN "data/johto_new_bark_stage/PlayersNeighborsHouse.gold.blk"
ASSERT @ - JohtoPlayersNeighborsHouseRuntimeBlocks == 16
JohtoPlayersNeighborsHouseRuntimeHeader::
    db JOHTO_SILVER_HOUSE
    db 4, 4
    dw JohtoPlayersNeighborsHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoPlayersNeighborsHouseRuntimeObjects
ASSERT @ - JohtoPlayersNeighborsHouseRuntimeHeader == 12
JohtoPlayersNeighborsHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 3, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 7, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 0, 0
JohtoPlayersNeighborsHouseRuntimeRoles:: INCBIN "data/johto_new_bark_stage/PlayersNeighborsHouse.gold_roles.bin"
ASSERT @ - JohtoPlayersNeighborsHouseRuntimeRoles == 64
JohtoElmsHouseRuntimeBlocks:: INCBIN "data/johto_new_bark_stage/ElmsHouse.gold.blk"
ASSERT @ - JohtoElmsHouseRuntimeBlocks == 16
JohtoElmsHouseRuntimeHeader::
    db JOHTO_PLAYERS_HOUSE
    db 4, 4
    dw JohtoElmsHouseRuntimeBlocks
    dw JohtoNewBarkInteriorScript397A
    dw JohtoNewBarkInteriorScript397A
    db 0
    dw JohtoElmsHouseRuntimeObjects
ASSERT @ - JohtoElmsHouseRuntimeHeader == 12
JohtoElmsHouseRuntimeObjects::
    db $00
    db 2
    db 7, 2, 4, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 7, 3, 4, JOHTO_REGISTERED_WARP_SELECTOR ; WARP_CARPET_DOWN
    db 0, 0
JohtoElmsHouseRuntimeRoles:: INCBIN "data/johto_new_bark_stage/ElmsHouse.gold_roles.bin"
ASSERT @ - JohtoElmsHouseRuntimeRoles == 64
JohtoNewBarkLabGFX397A:: INCBIN "data/johto_new_bark_stage/lab.gold_96tiles.2bpp"
ASSERT @ - JohtoNewBarkLabGFX397A == $600
JohtoNewBarkLabMeta397A:: INCBIN "data/johto_new_bark_stage/lab.gold_metatiles.bin"
ASSERT @ - JohtoNewBarkLabMeta397A == $400
JohtoNewBarkPlayersHouseGFX397A:: INCBIN "data/johto_new_bark_stage/players_house.gold_96tiles.2bpp"
ASSERT @ - JohtoNewBarkPlayersHouseGFX397A == $600
JohtoNewBarkPlayersHouseMeta397A:: INCBIN "data/johto_new_bark_stage/players_house.gold_metatiles.bin"
ASSERT @ - JohtoNewBarkPlayersHouseMeta397A == $400
JohtoNewBarkPlayersRoomGFX397A:: INCBIN "data/johto_new_bark_stage/players_room.gold_96tiles.2bpp"
ASSERT @ - JohtoNewBarkPlayersRoomGFX397A == $600
JohtoNewBarkPlayersRoomMeta397A:: INCBIN "data/johto_new_bark_stage/players_room.gold_metatiles.bin"
ASSERT @ - JohtoNewBarkPlayersRoomMeta397A == $400
JohtoNewBarkInteriorScript397A:
    call EnableAutoTextBoxDrawing
    ret
; Width in D, height in E. Header is H,W.
JohtoNewBarkGrid397A:
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID
    jp z, .towerGate410C
    cp JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID
    jp z, .towerOutside410C
    cp JOHTO_BATTLE_TOWER_1F_LOCAL_ID
    jp z, .towerLobby410C
    cp JOHTO_ELMS_LAB_LOCAL_ID
    jp z, .map117
    cp JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID
    jp z, .map118
    cp JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID
    jp z, .map119
    cp JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID
    jp z, .map120
    cp JOHTO_ELMS_HOUSE_LOCAL_ID
    jp z, .map121
    cp JOHTO_CHERRYGROVE_MART_LOCAL_ID
    jp z, .map122
    cp JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID
    jp z, .map124
    cp JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID
    jp z, .map126
    cp JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID
    jp z, .map127
    cp JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID
    jp z, .map128
    cp JOHTO_VIOLET_MART_LOCAL_ID
    jp z, .map129
    cp JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID
    jp z, .map131
    cp JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID
    jp z, .map132
    cp JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID
    jp z, .map134
    cp JOHTO_CHARCOAL_KILN_LOCAL_ID
    jp z, .map136
    cp JOHTO_AZALEA_MART_LOCAL_ID
    jp z, .map137
    cp JOHTO_KURTS_HOUSE_LOCAL_ID
    jp z, .map138
    cp JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID
    jp z, .map141
    cp JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID
    jp z, .map142
    cp JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID
    jp z, .map143
    cp JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID
    jp z, .map144
    cp JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID
    jp z, .map145
    cp JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID
    jp z, .map147
    cp JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID
    jp z, .map148
    cp JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID
    jp z, .map156
    cp JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .map161
    cp JOHTO_DANCE_THEATER_LOCAL_ID
    jp z, .map162
    cp JOHTO_ECRUTEAK_MART_LOCAL_ID
    jp z, .map163
    cp JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID
    jp z, .map165
    cp JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID
    jp z, .map32
    cp JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID
    jp z, .map33
    cp JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID
    jp z, .map34
    cp JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID
    jp z, .map35
    cp JOHTO_OLIVINE_CAFE_LOCAL_ID
    jp z, .map36
    cp JOHTO_OLIVINE_MART_LOCAL_ID
    jp z, .map37
    cp JOHTO_ROUTE_39_BARN_LOCAL_ID
    jp z, .map38
    cp JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID
    jp z, .map39
    cp JOHTO_MANIAS_HOUSE_LOCAL_ID
    jp z, .map40
    cp JOHTO_CIANWOOD_PHARMACY_LOCAL_ID
    jp z, .map43
    cp JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID
    jp z, .map44
    cp JOHTO_POKE_SEERS_HOUSE_LOCAL_ID
    jp z, .seer409C
    cp JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID
    jp z, .map45
    cp JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID
    jp z, .map75
    cp JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID
    jp z, .map78
    cp JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID
    jp z, .map79
    cp JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID
    jp z, .map82
    cp JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID
    jp z, .map83
    cp JOHTO_BLACKTHORN_MART_LOCAL_ID
    jp z, .map84
    cp JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID
    jp z, .map86
    cp JOHTO_DAY_CARE_LOCAL_ID
    jp z, .map157
    and a
    ret
.map117
    ld hl, JohtoElmsLabRuntimeRoles
    ld de, $0a0c
    scf
    ret
.map118
    ld hl, JohtoPlayersHouse1FRuntimeRoles
    ld de, $0a08
    scf
    ret
.map119
    ld hl, JohtoPlayersHouse2FRuntimeRoles
    ld de, $0806
    scf
    ret
.map120
    ld hl, JohtoPlayersNeighborsHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map121
    ld hl, JohtoElmsHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map122
    ld hl, JohtoCherrygroveMartRuntimeRoles
    ld de, $0c08
    scf
    ret
.map124
    ld hl, JohtoCherrygroveGymSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map126
    ld hl, JohtoCherrygroveEvolutionSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map127
    ld hl, JohtoRoute30BerryHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map128
    ld hl, JohtoMrPokemonsHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map129
    ld hl, JohtoVioletMartRuntimeRoles
    ld de, $0c08
    scf
    ret
.map131
    ld hl, JohtoEarlsPokemonAcademyRuntimeRoles
    ld de, $0810
    scf
    ret
.map132
    ld hl, JohtoVioletNicknameSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map134
    ld hl, JohtoVioletKylesHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map136
    ld hl, JohtoCharcoalKilnRuntimeRoles
    ld de, $0808
    scf
    ret
.map137
    ld hl, JohtoAzaleaMartRuntimeRoles
    ld de, $0c08
    scf
    ret
.map138
    ld hl, JohtoKurtsHouseRuntimeRoles
    ld de, $1008
    scf
    ret
.map141
    ld hl, JohtoGoldenrodBikeShopRuntimeRoles
    ld de, $0808
    scf
    ret
.map142
    ld hl, JohtoGoldenrodHappinessRaterRuntimeRoles
    ld de, $0808
    scf
    ret
.map143
    ld hl, JohtoBillsFamilysHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map144
    ld hl, JohtoGoldenrodMagnetTrainStationRuntimeRoles
    ld de, $1412
    scf
    ret
.map145
    ld hl, JohtoGoldenrodFlowerShopRuntimeRoles
    ld de, $0808
    scf
    ret
.map147
    ld hl, JohtoGoldenrodPPSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map148
    ld hl, JohtoGoldenrodNameRaterRuntimeRoles
    ld de, $0808
    scf
    ret
.map156
    ld hl, JohtoGoldenrodGameCornerRuntimeRoles
    ld de, $140e
    scf
    ret
.map157
    ld hl, JohtoDayCareRuntimeRoles
    ld de, $0a08
    scf
    ret
.map161
    ld hl, JohtoEcruteakLugiaSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map162
    ld hl, JohtoDanceTheaterRuntimeRoles
    ld de, $0c0e
    scf
    ret
.map163
    ld hl, JohtoEcruteakMartRuntimeRoles
    ld de, $0c08
    scf
    ret
.map165
    ld hl, JohtoEcruteakItemfinderHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map32
    ld hl, JohtoOlivineTimsHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map33
    ld hl, JohtoOlivineHouseBetaRuntimeRoles
    ld de, $0808
    scf
    ret
.map34
    ld hl, JohtoOlivinePunishmentSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map35
    ld hl, JohtoOlivineGoodRodHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map36
    ld hl, JohtoOlivineCafeRuntimeRoles
    ld de, $0808
    scf
    ret
.map37
    ld hl, JohtoOlivineMartRuntimeRoles
    ld de, $0c08
    scf
    ret
.map38
    ld hl, JohtoRoute39BarnRuntimeRoles
    ld de, $0808
    scf
    ret
.map39
    ld hl, JohtoRoute39FarmhouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map40
    ld hl, JohtoManiasHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map43
    ld hl, JohtoCianwoodPharmacyRuntimeRoles
    ld de, $0808
    scf
    ret
.map44
    ld hl, JohtoCianwoodPhotoStudioRuntimeRoles
    ld de, $0808
    scf
    ret
.towerGate410C
    ld hl, JohtoRoute40BattleTowerGateRuntimeRoles
    ld de, $0a08
    scf
    ret
.towerOutside410C
    ld hl, JohtoBattleTowerOutsideRuntimeRoles
    ld de, $141c
    scf
    ret
.towerLobby410C
    ld hl, JohtoBattleTower1FRuntimeRoles
    ld de, $100a
    scf
    ret
.seer409C
    ld hl, JohtoPokeSeersHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map45
    ld hl, JohtoCianwoodLugiaSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map75
    ld hl, JohtoMahoganyRedGyaradosSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map78
    ld hl, JohtoLakeOfRageHiddenPowerHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map79
    ld hl, JohtoLakeOfRageMagikarpHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map82
    ld hl, JohtoBlackthornDragonSpeechHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map83
    ld hl, JohtoBlackthornEmysHouseRuntimeRoles
    ld de, $0808
    scf
    ret
.map84
    ld hl, JohtoBlackthornMartRuntimeRoles
    ld de, $0c08
    scf
    ret
.map86
    ld hl, JohtoMoveDeletersHouseRuntimeRoles
    ld de, $0808
    scf
    ret
JohtoNewBarkTarget397A:
    call JohtoNewBarkGrid397A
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
JohtoNewBarkEdge397A::
    call JohtoNewBarkTarget397A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoNewBarkRole397A:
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
JohtoNewBarkCurrentRole397A:
    call JohtoNewBarkGrid397A
    jr nc, .bad
    ld a, [wYCoord]
    cp e
    jr nc, .bad
    ld b, a
    ld a, [wXCoord]
    cp d
    jr nc, .bad
    ld c, a
    call JohtoNewBarkRole397A
    ret
.bad
    ld a, 1 ; WALL
    ret
JohtoNewBarkCarpet397A::
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_LEFT
    jr z, .left401A
    cp PLAYER_DIR_DOWN
    jr nz, .no
    call JohtoNewBarkCurrentRole397A
    cp 3
    jr .check401A
.left401A
    call JohtoNewBarkCurrentRole397A
    cp 14 ; original left carpet
.check401A
    jr nz, .no
    ld e, 1
    ret
.no
    ld e, 0
    ret
JohtoNewBarkMode397A::
    call JohtoNewBarkCurrentRole397A
    cp 2 ; STAIRCASE
    ld e, 1 ; carpet collision only
    ret nz
    ld e, 2 ; step-on stairs
    ret
JohtoNewBarkLand397A::
    call JohtoNewBarkCarpet397A
    ld a, e
    and a
    jr nz, .blocked
    call JohtoNewBarkCurrentRole397A
    ; REF-407C: Gold HOP_DOWN is land. Adjacent WALL blocks the step;
    ; Dance Theater's gateway then tries a coordinate-guarded hop.
    cp 16 ; UP_WALL: no upward departure
    jr nz, .target401A
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .blocked
.target401A
    call JohtoNewBarkTarget397A
    jr nc, .blocked
    call JohtoNewBarkRole397A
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
; Town door match: C=1 before step, C=0 after step; exact coordinates only.
JohtoNewBarkDoorBefore397A::
    ld c, 1
    jr JohtoNewBarkDoorMatch397A
JohtoNewBarkDoorAfter397A::
    ld c, 0
    call JohtoNewBarkDoorMatch397A
    ld a, e
    and a
    ret z
    ld e, 2
    ret
JohtoNewBarkDoorMatch397A:
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_NEW_BARK_LOCAL_ID
    jp nz, JohtoCherryDoorMatch398A
    ld a, [wXCoord]
    cp 6
    jr z, .door0
    cp 13
    jr z, .door1
    cp 3
    jr z, .door2
    cp 11
    jr z, .door3
    ret
.door0
    ld a, 3
    jr .match
.door1
    ld a, 5
    jr .match
.door2
    ld a, 11
    jr .match
.door3
    ld a, 13
    jr .match
.match
    add c
    ld b, a
    ld a, [wYCoord]
    cp b
    ret nz
    ld e, 1
    ret

JohtoRoute40BattleTowerGateRuntimeRoles:: INCBIN "data/johto_battle_tower_stage/runtime/Gate.roles.bin"
ASSERT @ - JohtoRoute40BattleTowerGateRuntimeRoles == 80
JohtoBattleTowerOutsideRuntimeRoles:: INCBIN "data/johto_battle_tower_stage/runtime/Outside.roles.bin"
ASSERT @ - JohtoBattleTowerOutsideRuntimeRoles == 560
JohtoBattleTower1FRuntimeRoles:: INCBIN "data/johto_battle_tower_stage/runtime/Lobby.roles.bin"
ASSERT @ - JohtoBattleTower1FRuntimeRoles == 160
