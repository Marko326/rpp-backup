; REF-394A Gold Goldenrod Department Store and dynamic elevator.
JohtoGoldenrodDeptStore1FRuntimeBlocks:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore1F.gold.blk"
ASSERT @ - JohtoGoldenrodDeptStore1FRuntimeBlocks == 32
JohtoGoldenrodDeptStore1FRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 8
    dw JohtoGoldenrodDeptStore1FRuntimeBlocks
    dw JohtoDeptText394A
    dw JohtoDeptScript394A
    db 0
    dw JohtoGoldenrodDeptStore1FRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStore1FRuntimeHeader == 12
JohtoGoldenrodDeptStore1FRuntimeObjects::
    db $00
    db 4
    db 7, 7, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN
    db 7, 8, 5, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN
    db 0, 15, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 STAIRCASE
    db 0, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #4 STAIRCASE
    db 0, 0
JohtoGoldenrodDeptStore1FRuntimeRoles:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore1F.gold_roles.bin"
ASSERT @ - JohtoGoldenrodDeptStore1FRuntimeRoles == 128
JohtoGoldenrodDeptStore2FRuntimeBlocks:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore2F.gold.blk"
ASSERT @ - JohtoGoldenrodDeptStore2FRuntimeBlocks == 32
JohtoGoldenrodDeptStore2FRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 8
    dw JohtoGoldenrodDeptStore2FRuntimeBlocks
    dw JohtoDeptText394A
    dw JohtoDeptScript394A
    db 0
    dw JohtoGoldenrodDeptStore2FRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStore2FRuntimeHeader == 12
JohtoGoldenrodDeptStore2FRuntimeObjects::
    db $00
    db 3
    db 0, 12, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 0, 15, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 STAIRCASE
    db 0, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 STAIRCASE
    db 0, 0
JohtoGoldenrodDeptStore2FRuntimeRoles:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore2F.gold_roles.bin"
ASSERT @ - JohtoGoldenrodDeptStore2FRuntimeRoles == 128
JohtoGoldenrodDeptStore3FRuntimeBlocks:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore3F.gold.blk"
ASSERT @ - JohtoGoldenrodDeptStore3FRuntimeBlocks == 32
JohtoGoldenrodDeptStore3FRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 8
    dw JohtoGoldenrodDeptStore3FRuntimeBlocks
    dw JohtoDeptText394A
    dw JohtoDeptScript394A
    db 0
    dw JohtoGoldenrodDeptStore3FRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStore3FRuntimeHeader == 12
JohtoGoldenrodDeptStore3FRuntimeObjects::
    db $00
    db 3
    db 0, 12, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 0, 15, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 STAIRCASE
    db 0, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 STAIRCASE
    db 0, 0
JohtoGoldenrodDeptStore3FRuntimeRoles:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore3F.gold_roles.bin"
ASSERT @ - JohtoGoldenrodDeptStore3FRuntimeRoles == 128
JohtoGoldenrodDeptStore4FRuntimeBlocks:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore4F.gold.blk"
ASSERT @ - JohtoGoldenrodDeptStore4FRuntimeBlocks == 32
JohtoGoldenrodDeptStore4FRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 8
    dw JohtoGoldenrodDeptStore4FRuntimeBlocks
    dw JohtoDeptText394A
    dw JohtoDeptScript394A
    db 0
    dw JohtoGoldenrodDeptStore4FRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStore4FRuntimeHeader == 12
JohtoGoldenrodDeptStore4FRuntimeObjects::
    db $00
    db 3
    db 0, 12, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 0, 15, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 STAIRCASE
    db 0, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 STAIRCASE
    db 0, 0
JohtoGoldenrodDeptStore4FRuntimeRoles:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore4F.gold_roles.bin"
ASSERT @ - JohtoGoldenrodDeptStore4FRuntimeRoles == 128
JohtoGoldenrodDeptStore5FRuntimeBlocks:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore5F.gold.blk"
ASSERT @ - JohtoGoldenrodDeptStore5FRuntimeBlocks == 32
JohtoGoldenrodDeptStore5FRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 4, 8
    dw JohtoGoldenrodDeptStore5FRuntimeBlocks
    dw JohtoDeptText394A
    dw JohtoDeptScript394A
    db 0
    dw JohtoGoldenrodDeptStore5FRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStore5FRuntimeHeader == 12
JohtoGoldenrodDeptStore5FRuntimeObjects::
    db $00
    db 3
    db 0, 12, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 0, 15, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 STAIRCASE
    db 0, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #3 STAIRCASE
    db 0, 0
JohtoGoldenrodDeptStore5FRuntimeRoles:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore5F.gold_roles.bin"
ASSERT @ - JohtoGoldenrodDeptStore5FRuntimeRoles == 128
JohtoGoldenrodDeptStore6FGoldOriginal409A:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStore6F.gold.blk"
JohtoGoldenrodDeptStore6FRuntimeBlocks:: INCBIN "data/johto_dept_store_crystal_stage/GoldenrodDeptStore6F.runtime.blk"
ASSERT @ - JohtoGoldenrodDeptStore6FRuntimeBlocks == 32
JohtoGoldenrodDeptStore6FRuntimeHeader::
    db JOHTO_DEPT_6F_409A
    db 4, 8
    dw JohtoGoldenrodDeptStore6FRuntimeBlocks
    dw JohtoDeptText394A
    dw JohtoDeptScript394A
    db 0
    dw JohtoGoldenrodDeptStore6FRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStore6FRuntimeHeader == 12
JohtoGoldenrodDeptStore6FRuntimeObjects::
    db $00
    db 3
    db 0, 15, 1, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 STAIRCASE
    db 0, 2, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 STAIRCASE
    db 0, 13, 0, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #3 roof
    db 0, 0
JohtoGoldenrodDeptStore6FRuntimeRoles:: INCBIN "data/johto_dept_store_crystal_stage/6F.roles.bin"
ASSERT @ - JohtoGoldenrodDeptStore6FRuntimeRoles == 128
JohtoGoldenrodDeptStoreElevatorRuntimeBlocks:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStoreElevator.gold.blk"
ASSERT @ - JohtoGoldenrodDeptStoreElevatorRuntimeBlocks == 4
JohtoGoldenrodDeptStoreElevatorRuntimeHeader::
    db JOHTO_DEPT_STORE
    db 2, 2
    dw JohtoGoldenrodDeptStoreElevatorRuntimeBlocks
    dw JohtoDeptElevatorTexts394A
    dw JohtoDeptElevatorScript394A
    db 0
    dw JohtoGoldenrodDeptStoreElevatorRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStoreElevatorRuntimeHeader == 12
JohtoGoldenrodDeptStoreElevatorRuntimeObjects::
    db $00
    db 2
    db 3, 1, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #1 WARP_CARPET_DOWN dynamic destination overridden in resolver
    db 3, 2, 3, JOHTO_REGISTERED_WARP_SELECTOR ; Gold #2 WARP_CARPET_DOWN dynamic destination overridden in resolver
    db 1 ; panel sign
    db 0, 3, 1
    db 0
JohtoGoldenrodDeptStoreElevatorRuntimeRoles:: INCBIN "data/johto_dept_store_stage/GoldenrodDeptStoreElevator.gold_roles.bin"
ASSERT @ - JohtoGoldenrodDeptStoreElevatorRuntimeRoles == 16
JohtoGoldenrodDeptStoreRoofRuntimeBlocks:: INCBIN "data/johto_dept_store_crystal_stage/GoldenrodDeptStoreRoof.crystal.blk"
ASSERT @ - JohtoGoldenrodDeptStoreRoofRuntimeBlocks == 32
JohtoGoldenrodDeptStoreRoofRuntimeHeader::
    db JOHTO_DEPT_ROOF_409A, 4, 8
    dw JohtoGoldenrodDeptStoreRoofRuntimeBlocks
    dw JohtoDeptText394A
    dw JohtoDeptScript394A
    db 0
    dw JohtoGoldenrodDeptStoreRoofRuntimeObjects
ASSERT @ - JohtoGoldenrodDeptStoreRoofRuntimeHeader == 12
JohtoGoldenrodDeptStoreRoofRuntimeObjects::
    db $24
    db 1
    db 1, 13, 2, JOHTO_REGISTERED_WARP_SELECTOR ; Crystal #1 to 6F #3
    db 0, 0
JohtoGoldenrodDeptStoreRoofRuntimeRoles:: INCBIN "data/johto_dept_store_crystal_stage/Roof.roles.bin"
ASSERT @ - JohtoGoldenrodDeptStoreRoofRuntimeRoles == 128
JohtoDeptText394A:
JohtoDeptScript394A:
    call EnableAutoTextBoxDrawing
    ret
JohtoDeptGrid394A:
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID
    jr z, .roof409A
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jr z, .map149
    cp JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID
    jr z, .map150
    cp JOHTO_GOLDENROD_DEPT_STORE_3F_LOCAL_ID
    jr z, .map151
    cp JOHTO_GOLDENROD_DEPT_STORE_4F_LOCAL_ID
    jr z, .map152
    cp JOHTO_GOLDENROD_DEPT_STORE_5F_LOCAL_ID
    jr z, .map153
    cp JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID
    jr z, .map154
    cp JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID
    jr z, .map155
    and a
    ret
.map149
    ld hl, JohtoGoldenrodDeptStore1FRuntimeRoles
    ld de, $1008
    scf
    ret
.map150
    ld hl, JohtoGoldenrodDeptStore2FRuntimeRoles
    ld de, $1008
    scf
    ret
.map151
    ld hl, JohtoGoldenrodDeptStore3FRuntimeRoles
    ld de, $1008
    scf
    ret
.map152
    ld hl, JohtoGoldenrodDeptStore4FRuntimeRoles
    ld de, $1008
    scf
    ret
.map153
    ld hl, JohtoGoldenrodDeptStore5FRuntimeRoles
    ld de, $1008
    scf
    ret
.map154
    ld hl, JohtoGoldenrodDeptStore6FRuntimeRoles
    ld de, $1008
    scf
    ret
.map155
    ld hl, JohtoGoldenrodDeptStoreElevatorRuntimeRoles
    ld de, $0404
    scf
    ret
.roof409A
    ld hl, JohtoGoldenrodDeptStoreRoofRuntimeRoles
    ld de, $1008
    scf
    ret
JohtoDeptTarget394A:
    call JohtoDeptGrid394A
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
JohtoDeptEdge394A::
    call JohtoDeptTarget394A
    ld e, 1
    ret nc
    ld e, 0
    ret
; HL base, D width, B=y, C=x.
JohtoDeptRole394A:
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
JohtoDeptLand394A::
    call JohtoDeptTarget394A
    jr nc, .blocked
    call JohtoDeptRole394A
    and a
    jr z, .allowed
    cp 26 ; STAIRCASE
    jr z, .allowed
    cp 14 ; DOWN carpet
    jr z, .allowed
    cp 33 ; LEFT carpet without Warp (5F)
    jr z, .allowed
    cp 34 ; RIGHT carpet without Warp (5F)
    jr nz, .blocked
.allowed
    ld e, 0
    ret
.blocked
    ld e, 1
    ret
JohtoDeptMode394A::
    ld e, 1 ; directional carpets never trigger on entering cell
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_DEPT_STORE_ROOF_LOCAL_ID
    jp z, .roof409A
    ld a, [wYCoord]
    and a
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jr z, .map149
    cp JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID
    jr z, .map150
    cp JOHTO_GOLDENROD_DEPT_STORE_3F_LOCAL_ID
    jr z, .map151
    cp JOHTO_GOLDENROD_DEPT_STORE_4F_LOCAL_ID
    jr z, .map152
    cp JOHTO_GOLDENROD_DEPT_STORE_5F_LOCAL_ID
    jr z, .map153
    cp JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID
    jr z, .map154
    ret
.map149
    ld a, [wXCoord]
    cp 15
    jp z, .warp
    cp 2
    jp z, .warp
    ret
.map150
    ld a, [wXCoord]
    cp 12
    jp z, .warp
    cp 15
    jp z, .warp
    cp 2
    jp z, .warp
    ret
.map151
    ld a, [wXCoord]
    cp 12
    jp z, .warp
    cp 15
    jp z, .warp
    cp 2
    jp z, .warp
    ret
.map152
    ld a, [wXCoord]
    cp 12
    jp z, .warp
    cp 15
    jp z, .warp
    cp 2
    jp z, .warp
    ret
.map153
    ld a, [wXCoord]
    cp 12
    jp z, .warp
    cp 15
    jp z, .warp
    cp 2
    jp z, .warp
    ret
.map154
    ld a, [wXCoord]
    cp 13
    jp z, .warp
    cp 15
    jp z, .warp
    cp 2
    jp z, .warp
    ret
.roof409A
    ld a, [wYCoord]
    cp 1
    ret nz
    ld a, [wXCoord]
    cp 13
    ret nz
.warp
    ld e, 2
    ret
JohtoDeptCarpet394A::
    ld e, 0
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jr z, .first
    cp JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID
    ret nz
    ld a, [wYCoord]
    cp 3
    ret nz
    ld a, [wXCoord]
    cp 1
    jr z, .yes
    cp 2
    ret nz
    jr .yes
.first
    ld a, [wYCoord]
    cp 7
    ret nz
    ld a, [wXCoord]
    cp 7
    jr z, .yes
    cp 8
    ret nz
.yes
    ld e, 1
    ret

; Entry records real source, not wCurMap=$FC. Both exit lanes use chosen floor.
; D=stable source, E=registered target. E result survives Bankswitch.
JohtoDeptResolve394A::
    ld a, d
    cp JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID
    jr z, .exit
    ld a, d
    ld [wJohtoDeptElevatorFloor394A], a
    ret
.exit
    call JohtoDeptGetFloor394A
    ld e, a
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    jr z, .basement
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jr z, .first
    cp JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID
    jr z, .top
    ld a, 2 ; 2F–5F: Gold #3 (zero based 2)
    jr .store
.first
    ld a, 3 ; 1F: Gold #4
    jr .store
.top
.basement
    ld a, 1 ; B1F/6F: Gold #2
.store
    ld [wDestinationWarpID], a
    ret
JohtoDeptGetFloor394A:
    ld a, [wJohtoDeptElevatorFloor394A]
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    ret z
    cp JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    jr c, .fallback
    cp JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID + 1
    ret c
.fallback
    ld a, JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID
    ret

JohtoDeptElevatorScript394A:
    ld hl, wCurrentMapScriptFlags
    bit 7, [hl]
    res 7, [hl]
    call nz, JohtoDeptShake394A
    xor a
    ld [wAutoTextBoxDrawingControl], a
    inc a
    ld [wDoNotWaitForButtonPressAfterDisplayingText], a
    ret
JohtoDeptShake394A:
    jpba ShakeBuildingElevator
JohtoDeptElevatorTexts394A:
    dw JohtoDeptElevatorMenu394A
JohtoDeptElevatorMenu394A:
    TX_ASM
    ld hl, JohtoDeptFloorList394A
    call LoadItemList
    ld hl, JohtoDeptWhichFloor394A
    call PrintText
    ld hl, wItemList
    ld a, l
    ld [wListPointer], a
    ld a, h
    ld [wListPointer + 1], a
    ld a, [wListScrollOffset]
    push af
    xor a
    ld [wListScrollOffset], a
    call JohtoDeptGetFloor394A
    cp JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
    jr z, .basement
    sub JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID - 1
    jr .cursor
.basement
    xor a
.cursor
    cp 3
    jr c, .row
    sub 2
    ld [wListScrollOffset], a
    ld a, 2
.row
    ld [wCurrentMenuItem], a
    xor a
    ld [wPrintItemPrices], a
    ld a, SPECIALLISTMENU
    ld [wListMenuID], a
    call DisplayListMenuID
    pop bc
    ld a, b
    ld [wListScrollOffset], a
    jp c, TextScriptEnd ; cancel leaves current floor unchanged
    ld a, [wWhichPokemon]
    cp 7
    jp nc, TextScriptEnd
    and a
    jr z, .chooseB1
    add JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID - 1
    jr .choose
.chooseB1
    ld a, JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID
.choose
    ld b, a
    call JohtoDeptGetFloor394A
    cp b
    jp z, TextScriptEnd ; same floor: no shake
    ld a, b
    ld [wJohtoDeptElevatorFloor394A], a
    ld hl, wCurrentMapScriptFlags
    set 7, [hl]
    jp TextScriptEnd
JohtoDeptFloorList394A:
    db 7, FLOOR_B1F, FLOOR_1F, FLOOR_2F, FLOOR_3F, FLOOR_4F, FLOOR_5F, FLOOR_6F, $FF
JohtoDeptWhichFloor394A:
    text "Which floor?"
    done
    db "@"
JohtoDeptGFX394A:: INCBIN "data/johto_dept_store_stage/mart.gold_96tiles.2bpp"
ASSERT @ - JohtoDeptGFX394A == $600
JohtoDeptMeta394A:: INCBIN "data/johto_dept_store_stage/mart.gold_metatiles.bin"
ASSERT @ - JohtoDeptMeta394A == $400
