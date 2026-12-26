; REF-396D: Gold Blackthorn puzzle; three designated stone/PIT pairs.
; Reuse four existing event slots, never shift the 139-byte event array.
DEF JOHTO_BLACKTHORN_FLAGS_396D EQU EVENT_JOHTO_BLACKTHORN_GYM_STONE1_396D / 8
ASSERT EVENT_JOHTO_BLACKTHORN_GYM_STONE1_396D == $40a
ASSERT EVENT_JOHTO_BLACKTHORN_GYM_STONE2_396D == $40b
ASSERT EVENT_JOHTO_BLACKTHORN_GYM_STONE3_396D == $40c
ASSERT EVENT_JOHTO_BLACKTHORN_GYM_INIT_396D == $40d
ASSERT JOHTO_BLACKTHORN_FLAGS_396D == 129
ASSERT JOHTO_BLACKTHORN_FLAGS_396D < 139

; All eight visual/collision states are derived from the same saved bits.
; 0..6 use partial assets; 7 uses the previous solved preview assets.
JohtoBlackthornPartialBlocks396D:: INCBIN "data/johto_gym_stage/BlackthornGym1F.partial_blocks396d.bin"
ASSERT @ - JohtoBlackthornPartialBlocks396D == 7 * 45
JohtoBlackthornPartialRoles396D:: INCBIN "data/johto_gym_stage/BlackthornGym1F.partial_roles396d.bin"
ASSERT @ - JohtoBlackthornPartialRoles396D == 7 * 180
JohtoBlackthornHeaderState0396D:
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornPartialBlocks396D + 0 * 45
    dw JohtoGymText396A, JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornHeaderState0396D == 12
JohtoBlackthornHeaderState1396D:
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornPartialBlocks396D + 1 * 45
    dw JohtoGymText396A, JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornHeaderState1396D == 12
JohtoBlackthornHeaderState2396D:
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornPartialBlocks396D + 2 * 45
    dw JohtoGymText396A, JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornHeaderState2396D == 12
JohtoBlackthornHeaderState3396D:
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornPartialBlocks396D + 3 * 45
    dw JohtoGymText396A, JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornHeaderState3396D == 12
JohtoBlackthornHeaderState4396D:
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornPartialBlocks396D + 4 * 45
    dw JohtoGymText396A, JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornHeaderState4396D == 12
JohtoBlackthornHeaderState5396D:
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornPartialBlocks396D + 5 * 45
    dw JohtoGymText396A, JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornHeaderState5396D == 12
JohtoBlackthornHeaderState6396D:
    db JOHTO_ELITE_FOUR_ROOM
    db 9, 5
    dw JohtoBlackthornPartialBlocks396D + 6 * 45
    dw JohtoGymText396A, JohtoGymText396A
    db 0
    dw JohtoBlackthornGym1FRuntimeObjects
ASSERT @ - JohtoBlackthornHeaderState6396D == 12
JohtoBlackthornHeaders396D:
    dw JohtoBlackthornHeaderState0396D
    dw JohtoBlackthornHeaderState1396D
    dw JohtoBlackthornHeaderState2396D
    dw JohtoBlackthornHeaderState3396D
    dw JohtoBlackthornHeaderState4396D
    dw JohtoBlackthornHeaderState5396D
    dw JohtoBlackthornHeaderState6396D
    dw JohtoBlackthornGym1FRuntimeHeader
ASSERT @ - JohtoBlackthornHeaders396D == 16
JohtoBlackthornRoles396D:
    dw JohtoBlackthornPartialRoles396D + 0 * 180
    dw JohtoBlackthornPartialRoles396D + 1 * 180
    dw JohtoBlackthornPartialRoles396D + 2 * 180
    dw JohtoBlackthornPartialRoles396D + 3 * 180
    dw JohtoBlackthornPartialRoles396D + 4 * 180
    dw JohtoBlackthornPartialRoles396D + 5 * 180
    dw JohtoBlackthornPartialRoles396D + 6 * 180
    dw JohtoBlackthornGym1FRuntimeRoles
ASSERT @ - JohtoBlackthornRoles396D == 16

; Initialize only our four bits, leaving all neighboring events intact.
; Older saves must be outside Blackthorn Gym when upgrading from 396C.
JohtoBlackthornState396D:
    ld a, [wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D]
    bit 5, a
    jr nz, .ready
    and $e3
    or $20
    ld [wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D], a
.ready
    and $1c
    rrca
    rrca
    ret
JohtoBlackthornHeader396D::
    push de ; resolver E is the active slot, preserve it
    ld hl, JohtoBlackthornHeaders396D
    call JohtoBlackthornStatePointer396D
    pop de
    ld d, BANK(JohtoBlackthornGym1FRuntimeHeader)
    ret
JohtoBlackthornSelectRoles396D:
    ld hl, JohtoBlackthornRoles396D
JohtoBlackthornStatePointer396D:
    call JohtoBlackthornState396D
    add a, a
    ld e, a
    ld d, 0
    add hl, de
    ld a, [hli]
    ld h, [hl]
    ld l, a
    ret

; BC = target Y,X. A = saved bit mask, carry = matching undropped source.
; Gold StoneTable only reacts to these three specific pairs. Reject a wrong
; stone at a PIT instead of letting it permanently obstruct a player Warp.
JohtoBlackthornCanDrop396D:
    call JohtoBlackthornState396D
    ld a, [wBoulderSpriteIndex]
    dec a
    cp 3
    jr nc, .no
    ld e, a
    ld d, 0
    ld hl, JohtoBlackthornDropPairs396D
    add hl, de
    add hl, de
    add hl, de
    ld a, [hli]
    cp b
    jr nz, .no
    ld a, [hli]
    cp c
    jr nz, .no
    ld d, [hl]
    ld a, [wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D]
    and d
    jr nz, .no
    ld a, d
    scf
    ret
.no
    and a
    ret
JohtoBlackthornDropPairs396D:
    db 3, 8, $04 ; Gold stone1 -> warp5 -> 1F block (4,1), $3b
    db 5, 2, $08 ; Gold stone2 -> warp3 -> 1F block (1,2), $3a
    db 7, 8, $10 ; Gold stone3 -> warp4 -> 1F block (4,3), $3b

JohtoBlackthornScript396D:
    call EnableAutoTextBoxDrawing
    call JohtoBlackthornState396D
    call JohtoBlackthornHideDropped396D
    ld hl, wFlags_0xcd60
    bit 7, [hl]
    ret z
    ld a, [wd730]
    bit 0, a
    ret nz
    res 7, [hl]
    ; Re-read the finished sprite coordinates, not intended push target.
    ld a, [wBoulderSpriteIndex]
    and a
    ret z
    cp 4
    ret nc
    swap a
    ld e, a
    ld d, 0
    ld hl, wSpriteStateData2 + 4
    add hl, de
    ld a, [hli]
    sub 4
    ld b, a
    ld a, [hl]
    sub 4
    ld c, a
    call JohtoBlackthornCanDrop396D
    ret nc
    ld hl, wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D
    or [hl]
    ld [hl], a
    call JohtoBlackthornHideDropped396D
    ; Reuse the established Gold pause, strength sound, quake, dialogue.
    ld c, 60
    call DelayFrames
    callab RockSmashPrepareVerticalMargins373O
    ld a, GSSFX_BURNED_TOWER_STRENGTH
    call PlaySound
    callab JohtoIcePathGoldQuake369M
    ld c, 16
    call DelayFrames
    xor a
    ld [wJohtoGoldDustFrames], a
    ld [wJohtoGoldDustSlot2Frames369R], a
    ld a, 7 ; text pointer after six sprite text IDs
    ld [hSpriteIndexOrTextID], a
    jp DisplayTextID

; Retain picture IDs: hide frame and both map coordinates, as Ice Path does.
JohtoBlackthornHideDropped396D:
    ld a, [wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D]
    bit 2, a
    jr z, .second
    ld a, $ff
    ld [wSpriteStateData1 + $12], a
    ld [wSpriteStateData2 + $14], a
    ld [wSpriteStateData2 + $15], a
.second
    ld a, [wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D]
    bit 3, a
    jr z, .third
    ld a, $ff
    ld [wSpriteStateData1 + $22], a
    ld [wSpriteStateData2 + $24], a
    ld [wSpriteStateData2 + $25], a
.third
    ld a, [wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D]
    bit 4, a
    ret z
    ld a, $ff
    ld [wSpriteStateData1 + $32], a
    ld [wSpriteStateData2 + $34], a
    ld [wSpriteStateData2 + $35], a
    ret
JohtoBlackthornTextPointers396D:
    dw JohtoCianwoodGymStoneText396C, JohtoCianwoodGymStoneText396C
    dw JohtoCianwoodGymStoneText396C, JohtoCianwoodGymStoneText396C
    dw JohtoCianwoodGymStoneText396C, JohtoCianwoodGymStoneText396C
    dw JohtoBlackthornFallText396D
ASSERT @ - JohtoBlackthornTextPointers396D == 7 * 2
JohtoBlackthornFallText396D:
    text "The boulder fell"
    line "through!"
    done
    db "@"
