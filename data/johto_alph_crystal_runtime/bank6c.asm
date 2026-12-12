; REF-412B: isolated Crystal hidden room assets and headers, bank $6C.
JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks::
JohtoRuinsOfAlphOmanyteItemRoomRuntimeBlocks::
JohtoRuinsOfAlphAerodactylItemRoomRuntimeBlocks::
JohtoRuinsOfAlphHoOhItemRoomRuntimeBlocks::
    INCBIN "data/johto_alph_crystal_runtime/ItemRoom.blk"
ASSERT @ - JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks == 20
JohtoAlphItemRoomGFX412B:: INCBIN "data/johto_alph_crystal_runtime/ItemRoom.compact.2bpp"
ASSERT @ - JohtoAlphItemRoomGFX412B == $600
JohtoAlphItemRoomMeta412B:: INCBIN "data/johto_alph_crystal_runtime/ItemRoom.metatiles.bin"
ASSERT @ - JohtoAlphItemRoomMeta412B == $400
ASSERT BANK(JohtoAlphItemRoomGFX412B) == BANK(JohtoAlphItemRoomMeta412B)
JohtoRuinsOfAlphKabutoWordRoomRuntimeBlocks::
    INCBIN "data/johto_alph_crystal_runtime/KabutoWordRoom.blk"
ASSERT @ - JohtoRuinsOfAlphKabutoWordRoomRuntimeBlocks == 70
JohtoAlphKabutoWordRoomGFX412B:: INCBIN "data/johto_alph_crystal_runtime/KabutoWordRoom.compact.2bpp"
ASSERT @ - JohtoAlphKabutoWordRoomGFX412B == $600
JohtoAlphKabutoWordRoomMeta412B:: INCBIN "data/johto_alph_crystal_runtime/KabutoWordRoom.metatiles.bin"
ASSERT @ - JohtoAlphKabutoWordRoomMeta412B == $400
ASSERT BANK(JohtoAlphKabutoWordRoomGFX412B) == BANK(JohtoAlphKabutoWordRoomMeta412B)
JohtoRuinsOfAlphKabutoItemRoomRuntimeHeader::
    db JOHTO_ALPH_ITEM_ROOM
    db 5, 4
    dw JohtoRuinsOfAlphKabutoItemRoomRuntimeBlocks
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphKabutoItemRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphKabutoItemRoomRuntimeHeader == 12
JohtoRuinsOfAlphKabutoItemRoomRuntimeObjects::
    db $00 ; Crystal border
    db 4
    db 9, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 9, 4, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 1, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 1, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoRuinsOfAlphKabutoWordRoomRuntimeHeader::
    db JOHTO_ALPH_KABUTO_WORD_ROOM
    db 7, 10
    dw JohtoRuinsOfAlphKabutoWordRoomRuntimeBlocks
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphKabutoWordRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphKabutoWordRoomRuntimeHeader == 12
JohtoRuinsOfAlphKabutoWordRoomRuntimeObjects::
    db $00 ; Crystal border
    db 3
    db 5, 9, 2, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 5, 10, 3, JOHTO_REGISTERED_WARP_SELECTOR ; ARRIVAL_ONLY
    db 11, 17, 3, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoRuinsOfAlphOmanyteItemRoomRuntimeHeader::
    db JOHTO_ALPH_ITEM_ROOM
    db 5, 4
    dw JohtoRuinsOfAlphOmanyteItemRoomRuntimeBlocks
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphOmanyteItemRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphOmanyteItemRoomRuntimeHeader == 12
JohtoRuinsOfAlphOmanyteItemRoomRuntimeObjects::
    db $00 ; Crystal border
    db 4
    db 9, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 9, 4, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 1, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 1, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoRuinsOfAlphAerodactylItemRoomRuntimeHeader::
    db JOHTO_ALPH_ITEM_ROOM
    db 5, 4
    dw JohtoRuinsOfAlphAerodactylItemRoomRuntimeBlocks
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphAerodactylItemRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphAerodactylItemRoomRuntimeHeader == 12
JohtoRuinsOfAlphAerodactylItemRoomRuntimeObjects::
    db $00 ; Crystal border
    db 4
    db 9, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 9, 4, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 1, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 1, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoRuinsOfAlphHoOhItemRoomRuntimeHeader::
    db JOHTO_ALPH_ITEM_ROOM
    db 5, 4
    dw JohtoRuinsOfAlphHoOhItemRoomRuntimeBlocks
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphHoOhItemRoomRuntimeObjects
ASSERT @ - JohtoRuinsOfAlphHoOhItemRoomRuntimeHeader == 12
JohtoRuinsOfAlphHoOhItemRoomRuntimeObjects::
    db $00 ; Crystal border
    db 4
    db 9, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 9, 4, 5, JOHTO_REGISTERED_WARP_SELECTOR ; DOWN_ONLY
    db 1, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 1, 4, 1, JOHTO_REGISTERED_WARP_SELECTOR ; STEP_IN_FALL
    db 0 ; signs
    db 0 ; NPCs/items
JohtoAlphHiddenText6C412B:
JohtoAlphHiddenScript6C412B:
    call EnableAutoTextBoxDrawing
    ret

; Explicit runtime role ABI: 0 FLOOR, 1 WALL, 2 PIT (step-on fall), 3 DOWN carpet.
JohtoAlphItemRoomRoles412B:: INCBIN "data/johto_alph_crystal_runtime/ItemRoom.roles.bin"
ASSERT @ - JohtoAlphItemRoomRoles412B == 80
JohtoAlphKabutoWordRoomRoles412B:: INCBIN "data/johto_alph_crystal_runtime/KabutoWordRoom.roles.bin"
ASSERT @ - JohtoAlphKabutoWordRoomRoles412B == 280
JohtoAlphOmanyteWordRoomRoles412B:: INCBIN "data/johto_alph_crystal_runtime/OmanyteWordRoom.roles.bin"
ASSERT @ - JohtoAlphOmanyteWordRoomRoles412B == 320
JohtoAlphAerodactylWordRoomRoles412B:: INCBIN "data/johto_alph_crystal_runtime/AerodactylWordRoom.roles.bin"
ASSERT @ - JohtoAlphAerodactylWordRoomRoles412B == 280
JohtoAlphHoOhWordRoomRoles412B:: INCBIN "data/johto_alph_crystal_runtime/HoOhWordRoom.roles.bin"
ASSERT @ - JohtoAlphHoOhWordRoomRoles412B == 480
JohtoAlphHiddenGrid412B:
    ld a, [wCurLocalMapID]
    cp JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    jr z, .ItemRoom
    cp JOHTO_RUINS_OF_ALPH_KABUTO_WORD_ROOM_LOCAL_ID
    jr z, .KabutoWordRoom
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_ITEM_ROOM_LOCAL_ID
    jr z, .ItemRoom
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_WORD_ROOM_LOCAL_ID
    jr z, .OmanyteWordRoom
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_ITEM_ROOM_LOCAL_ID
    jr z, .ItemRoom
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_WORD_ROOM_LOCAL_ID
    jr z, .AerodactylWordRoom
    cp JOHTO_RUINS_OF_ALPH_HO_OH_ITEM_ROOM_LOCAL_ID
    jr z, .ItemRoom
    cp JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID
    jr z, .HoOhWordRoom
    and a
    ret
.ItemRoom
    ld hl, JohtoAlphItemRoomRoles412B
    ld de, $080a
    scf
    ret
.KabutoWordRoom
    ld hl, JohtoAlphKabutoWordRoomRoles412B
    ld de, $140e
    scf
    ret
.OmanyteWordRoom
    ld hl, JohtoAlphOmanyteWordRoomRoles412B
    ld de, $1410
    scf
    ret
.AerodactylWordRoom
    ld hl, JohtoAlphAerodactylWordRoomRoles412B
    ld de, $140e
    scf
    ret
.HoOhWordRoom
    ld hl, JohtoAlphHoOhWordRoomRoles412B
    ld de, $1418
    scf
    ret
JohtoAlphHiddenTarget412B:
    call JohtoAlphHiddenGrid412B
    ret nc
.haveGrid412C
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
JohtoAlphHiddenRole412B:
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
JohtoAlphHiddenLand412B::
    call JohtoAlphHiddenTarget412B
    jr nc, .blocked
    call JohtoAlphHiddenRole412B
    and a ; FLOOR
    jr z, .allowed
    cp 2 ; PIT: exact object warp dispatch takes over after the step
    jr z, .allowed
    cp 3 ; DOWN carpet
    jr nz, .blocked ; WALL/unknown role closed
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret

; REF-412C: closed unsolved for production, open unsolved for TEST only.
; No WRAM/SRAM/event flag allocation. Solved floor and real riddles follow later.
JohtoAlphPuzzleGFX412C:: INCBIN "data/johto_alph_crystal_runtime/PuzzleStates.compact.2bpp"
ASSERT @ - JohtoAlphPuzzleGFX412C == $600
JohtoAlphPuzzleMeta412C:: INCBIN "data/johto_alph_crystal_runtime/PuzzleStates.metatiles.bin"
ASSERT @ - JohtoAlphPuzzleMeta412C == $400
ASSERT BANK(JohtoAlphPuzzleGFX412C) == BANK(JohtoAlphPuzzleMeta412C)
JohtoAlphPuzzleBlocks412C::
IF DEF(BATTLE_TEST_BUILD)
    INCBIN "data/johto_alph_crystal_runtime/open_unsolved.blk"
ELSE
    INCBIN "data/johto_alph_crystal_runtime/closed_unsolved.blk"
ENDC
ASSERT @ - JohtoAlphPuzzleBlocks412C == 20
JohtoAlphPuzzleRoles412C::
IF DEF(BATTLE_TEST_BUILD)
    INCBIN "data/johto_alph_crystal_runtime/open_unsolved.roles.bin"
ELSE
    INCBIN "data/johto_alph_crystal_runtime/closed_unsolved.roles.bin"
ENDC
ASSERT @ - JohtoAlphPuzzleRoles412C == 80
JohtoRuinsOfAlphKabutoChamberCrystal412CHeader::
    db JOHTO_ALPH_PUZZLE_ROOM
    db 5, 4
    dw JohtoAlphPuzzleBlocks412C
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphKabutoChamberCrystal412CObjects
ASSERT @ - JohtoRuinsOfAlphKabutoChamberCrystal412CHeader == 12
JohtoRuinsOfAlphKabutoChamberCrystal412CObjects::
    db $00
    db 6
    db 9, 3, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 4, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; source #4, TEST-only hidden wall
    db 1, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; receiver #5, never a departure
    db 0, 0
JohtoRuinsOfAlphOmanyteChamberCrystal412CHeader::
    db JOHTO_ALPH_PUZZLE_ROOM
    db 5, 4
    dw JohtoAlphPuzzleBlocks412C
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphOmanyteChamberCrystal412CObjects
ASSERT @ - JohtoRuinsOfAlphOmanyteChamberCrystal412CHeader == 12
JohtoRuinsOfAlphOmanyteChamberCrystal412CObjects::
    db $00
    db 6
    db 9, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 6, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; source #4, TEST-only hidden wall
    db 1, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; receiver #5, never a departure
    db 0, 0
JohtoRuinsOfAlphAerodactylChamberCrystal412CHeader::
    db JOHTO_ALPH_PUZZLE_ROOM
    db 5, 4
    dw JohtoAlphPuzzleBlocks412C
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphAerodactylChamberCrystal412CObjects
ASSERT @ - JohtoRuinsOfAlphAerodactylChamberCrystal412CHeader == 12
JohtoRuinsOfAlphAerodactylChamberCrystal412CObjects::
    db $00
    db 6
    db 9, 3, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 7, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 8, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; source #4, TEST-only hidden wall
    db 1, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; receiver #5, never a departure
    db 0, 0
JohtoRuinsOfAlphHoOhChamberCrystal412CHeader::
    db JOHTO_ALPH_PUZZLE_ROOM
    db 5, 4
    dw JohtoAlphPuzzleBlocks412C
    dw JohtoAlphHiddenText6C412B
    dw JohtoAlphHiddenScript6C412B
    db 0
    dw JohtoRuinsOfAlphHoOhChamberCrystal412CObjects
ASSERT @ - JohtoRuinsOfAlphHoOhChamberCrystal412CHeader == 12
JohtoRuinsOfAlphHoOhChamberCrystal412CObjects::
    db $00
    db 6
    db 9, 3, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 9, 4, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 3, 3, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 PIT (disabled puzzle branch)
    db 3, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 PIT (disabled puzzle branch)
    db 0, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; source #4, TEST-only hidden wall
    db 1, 4, 0, JOHTO_REGISTERED_WARP_SELECTOR ; receiver #5, never a departure
    db 0, 0

JohtoAlphPuzzleLand412C::
    ld hl, JohtoAlphPuzzleRoles412C
    ld de, $080a
    call JohtoAlphHiddenTarget412B.haveGrid412C
    jr nc, .blocked
    call JohtoAlphHiddenRole412B
    and a
    jr z, .allowed
    cp 3 ; carpet
    jr z, .allowed
    cp 4 ; TEST-only CAVE, present only in open role grid
    jr nz, .blocked
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret

; E=2 step-on fall, E=1 no step-on transfer. All FLOOR arrival records
; and DOWN carpets suppress generic tile warp handling.
JohtoAlphHiddenMode412C::
    call JohtoAlphHiddenGrid412B
    jr nc, .noStep
    ld a, [wYCoord]
    cp e
    jr nc, .noStep
    ld b, a
    ld a, [wXCoord]
    cp d
    jr nc, .noStep
    ld c, a
    call JohtoAlphHiddenRole412B
    cp 2
    jr nz, .noStep
    ld e, 2
    ret
.noStep
    ld e, 1
    ret

; E=1 only for the two actual bottom carpets and outward DOWN.
JohtoAlphHiddenCarpet412C::
    ld e, 0
    ld a, [wCurLocalMapID]
    sub JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    cp 8
    ret nc
    and 1
    ret nz ; word rooms have no collision exits
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 9
    ret nz
    ld a, [wXCoord]
    cp 3
    jr z, .yes
    cp 4
    ret nz
.yes
    ld e, 1
    ret

; Called before resolving source identity, only from the shared fall hook.
; E=1 for the original exact hidden-room PIT ordinals. Receiver-only FLOOR
; ordinals 0/1 cannot enter the falling path.
JohtoAlphHiddenFall412C::
    ld e, 0
    ld a, [wCurLocalMapID]
    sub JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    cp 8
    ret nc
    and 1
    jr nz, .word
    ld a, [wWarpedFromWhichWarp]
    cp 2
    ret c
    cp 4
    ret nc
    sub 2
    ld d, a
    ld a, [wDestinationWarpID]
    cp d
    ret nz
    jr .yes
.word
    ld a, [wWarpedFromWhichWarp]
    cp 2
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_RUINS_OF_ALPH_KABUTO_WORD_ROOM_LOCAL_ID
    jr z, .kabuto412C
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_WORD_ROOM_LOCAL_ID
    jr z, .omanyte412C
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_WORD_ROOM_LOCAL_ID
    jr z, .aerodactyl412C
    ld d, 1
    jr .checkWord412C
.kabuto412C
    ld d, 3
    jr .checkWord412C
.omanyte412C
    ld d, 5
    jr .checkWord412C
.aerodactyl412C
    ld d, 7
.checkWord412C
    ld a, [wDestinationWarpID]
    cp d
    ret nz
.yes
    ld e, 1
    ret
