; REF-414P: construct an actual 44-byte native party record in scratch.
; Same bank $70 only. No writes to roster, dex, SRAM, or authorization.
; A=level (1..100), DE=full identity, BC=two packed DV bytes.
; CY on invalid identity/level; on success DE=identity, C=species sidecar.
; wLoadedMon contains the native record, which MUST travel with C.
SpeciesCreateStart414P::
BuildStagedMon414P::
    and a
    jp z,.bad
    cp 101
    jp nc,.bad
    push af
    push de
    push bc
    call MaterializeStagedSpeciesHeader414L
    jp c,.badStack
    xor a
    ld hl,wLoadedMon
    ld bc,wPartyMon2 - wPartyMon1
    call FillMemory
    pop bc
    ld a,b
    ld [wLoadedMonDVs],a
    ld a,c
    ld [wLoadedMonDVs + 1],a
    pop de
    pop af
    ld [wLoadedMonLevel],a
    ld [wLoadedMonBoxLevel],a
    push de
    ld a,e
    ld [wLoadedMonSpecies],a
    call CopyLoadedHeaderTypes415U
    ld hl,wPlayerID
    ld de,wLoadedMonOTID
    ld bc,2
    call CopyData
    pop de
    push de
    call BuildStagedMoves414P
    call BuildStagedPP414P
    ; Use the same experience and stat routines as ordinary AddPartyMon.
    ld a,[wCurEnemyLVL]
    push af
    ld a,[wLoadedMonLevel]
    ld [wCurEnemyLVL],a
    ld d,a
    callab CalcExperience
    ld hl,hExperience
    ld de,wLoadedMonExp
    ld bc,3
    call CopyData
    ld b,0
    call CalcLoadedMonStats415U
    ld hl,wLoadedMonMaxHP
    ld de,wLoadedMonHP
    ld bc,2
    call CopyData
    pop af
    ld [wCurEnemyLVL],a
    pop de
    ; A native record may be low-page. Only identity bit 8 sets the sidecar.
    ld c,0
    bit 0,d
    jr z,.sidecarReady
    ld c,MON_SIDECAR_SPECIES_MASK
.sidecarReady
    and a
    ret
.badStack
    pop bc
    pop de
    pop af
.bad
    scf
    ret

; Only called after the same identity has passed native header validation.
; Read level/16-bit move rows; do not truncate unsupported extended IDs.
; Keep the most recent four distinct implemented legacy moves, in order.
BuildStagedMoves414P::
    call StagedSpeciesNativeMovesLocation414K
    ret c
.loop
    ld a,[hli]
    and a
    ret z
    ld b,a
    ld a,[wLoadedMonLevel]
    cp b
    ret c
    ld a,[hli]
    ld c,a
    ld a,[hli]
    and a
    jr nz,.loop
    ld a,c
    and a
    jr z,.loop
    cp EXT_MOVE_SLOT_ESCAPE
    jr nc,.loop
    push hl
    ld hl,wLoadedMonMoves
    ld b,NUM_MOVES
.scan
    ld a,[hl]
    cp c
    jr z,.next
    and a
    jr z,.insert
    inc hl
    dec b
    jr nz,.scan
    ; All four slots occupied: discard oldest, shift the rest left.
    ld hl,wLoadedMonMoves
    ld de,wLoadedMonMoves + 1
    ld b,NUM_MOVES - 1
.shift
    ld a,[de]
    inc de
    ld [hli],a
    dec b
    jr nz,.shift
.insert
    ld [hl],c
.next
    pop hl
    jr .loop

; Read one PP byte directly from the actual legacy move table. No guessed PP,
; no temporary name buffer and no extra bank-specific move IDs.
BuildStagedPP414P::
    ld hl,wLoadedMonMoves
    ld de,wLoadedMonPP
    ld b,NUM_MOVES
.loop
    ld a,[hli]
    and a
    jr z,.empty
    dec a
    push hl
    push de
    push bc
    ld hl,Moves + 5
    ld bc,MoveEnd - Moves
    call AddNTimes
    ld bc,1
    ld a,BANK(Moves)
    call FarCopyData
    pop bc
    pop de
    pop hl
    jr .next
.empty
    ld [de],a
.next
    inc de
    dec b
    jr nz,.loop
    ret

; A=level, DE=full source identity. CY unless an evolution is available.
; DE returns full target, never a legacy byte. Does NOT mutate a mon.
ResolveStagedLevelEvolution414P::
    and a
    jr z,.bad
    cp 101
    jr nc,.bad
    push de ; full source identity, not the locator's returned bank
    push af
    call StagedSpeciesEvolutionLocation414J
    jr c,.badPop
    pop af
    ld b,a
    ld a,[hli]
    and a
    jr z,.badSource
    ld c,a
    ld a,b
    cp c
    jr c,.badSource
    ld a,[hli]
    ld e,a
    ld d,[hl]
    pop bc ; source
    ld a,d
    cp b
    jr nz,.validate
    ld a,e
    cp c
    jr z,.bad ; self-evolution cannot publish or retrigger
.validate
    call ValidateNativeHeader415U
    ret nc
    jr .bad
.badPop
    pop af
.badSource
    pop de
.bad
    ld de,0
    scf
    ret
; Shared scratch adapters for construction and evolution. The caller
; owns identity, effort policy (B), current level and publication.
CopyLoadedHeaderTypes415U::
    ld hl,wMonHTypes
    ld de,wLoadedMonType
    ld bc,3
    jp CopyData

CalcLoadedMonStats415U::
    ld hl,wLoadedMonHPExp - 1
    ld de,wLoadedMonMaxHP
    jp CalcStats
SpeciesCreateEnd414P::
ASSERT SpeciesCreateEnd414P - SpeciesCreateStart414P <= $200

IF DEF(BATTLE_TEST_BUILD)
; Called only from the existing TEST dex preview, never normal gameplay.
; E=picture preview page. Preserve the selected normal/shiny DV state.
ShowStagedCreationTest414P::
    call ResolveStagedPreviewPage414L
    ret c
    ; The shared page decoder returns the correct shiny selector for BOTH
    ; page layouts. Bit 2 alone would misclassify the low-page sample.
    and a
    ld bc,$8888
    jr z,.normal
    ld bc,(ATKDEFDV_SHINY << 8) | SPDSPCDV_SHINY
.normal
    ld a,22
.page
    push af
    push de
    push bc
    call RenderStagedCreationTest414P
    call StagedDexWaitRelease414K
.read
    call DelayFrame
    call Joypad
    ldh a,[hJoyPressed]
    and A_BUTTON | B_BUTTON | D_UP | D_DOWN | D_LEFT | D_RIGHT
    jr z,.read
    ld l,a
    pop bc
    pop de
    pop af
    bit 1,l
    ret nz
    bit 0,l
    jr nz,.evolve
    bit 5,l
    jr nz,.decrement
    bit 4,l
    jr nz,.increment
    bit 6,l
    jr nz,.plusTen
    sub 10
    jr c,.minimum
    jr z,.minimum
    jr .page
.minimum
    ld a,1
    jr .page
.plusTen
    add 10
    cp 101
    jr c,.page
    ld a,100
    jr .page
.decrement
    cp 1
    jr z,.page
    dec a
    jr .page
.increment
    cp 100
    jr z,.page
    inc a
    jr .page
.evolve
    push af
    push bc
    push de
    call ResolveStagedLevelEvolution414P
    jr c,.noEvolution
    ; Switch the scratch preview to the full target, not the real roster.
    pop hl
    jr .evolutionDone
.noEvolution
    pop de
.evolutionDone
    pop bc
    pop af
    jr .page

RenderStagedCreationTest414P::
    push af
    push de
    push bc
    ; Repeated level changes should not deliberately flash the whole screen.
    xor a
    ld [H_AUTOBGTRANSFERENABLED],a
    call ClearScreen
    call LoadFontTilePatterns
    ld b,SET_PAL_GENERIC
    call RunPaletteCommand
    pop bc
    pop de
    pop af
    call BuildStagedMon414P
    jp c,.bad
    push de
    call StagedSpeciesNameLocation414J
    ld d,h
    ld e,l
    coord hl,1,0
    call PlaceString
    coord hl,1,1
    ld de,.idText
    call PlaceString
    pop de
    coord hl,4,1
    call PrintStagedPreviewWord414K
    ; All remaining fields are scratch RAM or local text. The far tail
    ; needs no incoming registers; the caller restores level/DVs/identity.
    jpba DrawStagedCreationFields416K
.bad
    jpba DrawStagedCreationError416K
.idText: db "ID@"

; TEST-only presentation, outside the full $70 codec. Keep construction,
; catalog pointer dereference and ID rendering in their original bank.
PUSHS
SECTION "Staged Creation Test UI 416K", ROMX, BANK[$73]
DrawStagedCreationFields416K::
    call DrawStagedCreationFieldsBody416R
    coord hl,1,17
    ld de,.help2
    call PlaceString
    jp FinishStagedCreationDraw416K
.help2: db "A:Evolve B:Back@"

DrawJohtoCreationFields416R::
    call DrawStagedCreationFieldsBody416R
    coord hl,1,17
    ld de,.help2
    call PlaceString
    jp FinishStagedCreationDraw416K
.help2: db "B:Back to preview@"

DrawStagedCreationFieldsBody416R::
    coord hl,10,1
    ld de,.lvText
    call PlaceString
    coord hl,14,1
    ld de,wLoadedMonLevel
    lb bc,1,3
    call PrintNumber
    coord hl,1,3
    ld de,.hpText
    call PlaceString
    coord hl,5,3
    ld de,wLoadedMonMaxHP
    lb bc,2,3
    call PrintNumber
    coord hl,10,3
    ld de,.atkText
    call PlaceString
    coord hl,15,3
    ld de,wLoadedMonAttack
    lb bc,2,3
    call PrintNumber
    coord hl,1,4
    ld de,.defText
    call PlaceString
    coord hl,5,4
    ld de,wLoadedMonDefense
    lb bc,2,3
    call PrintNumber
    coord hl,10,4
    ld de,.spdText
    call PlaceString
    coord hl,15,4
    ld de,wLoadedMonSpeed
    lb bc,2,3
    call PrintNumber
    coord hl,1,5
    ld de,.spcText
    call PlaceString
    coord hl,5,5
    ld de,wLoadedMonSpecial
    lb bc,2,3
    call PrintNumber
    coord hl,1,6
    ld de,.expText
    call PlaceString
    coord hl,6,6
    ld de,wLoadedMonExp
    lb bc,3,7
    call PrintNumber
    coord hl,1,8
    ld de,.movesText
    call PlaceString
    coord hl,1,9
    ld a,[wLoadedMonMoves]
    ld de,wLoadedMonPP
    call PrintStagedCreationMove414P
    coord hl,1,10
    ld a,[wLoadedMonMoves + 1]
    ld de,wLoadedMonPP + 1
    call PrintStagedCreationMove414P
    coord hl,1,11
    ld a,[wLoadedMonMoves + 2]
    ld de,wLoadedMonPP + 2
    call PrintStagedCreationMove414P
    coord hl,1,12
    ld a,[wLoadedMonMoves + 3]
    ld de,wLoadedMonPP + 3
    call PrintStagedCreationMove414P
    coord hl,1,14
    ld de,.testText
    call PlaceString
    coord hl,1,16
    ld de,.help1
    call PlaceString
    ret
.lvText: db "Lv@"
.hpText: db "HP@"
.atkText: db "ATK@"
.defText: db "DEF@"
.spdText: db "SPD@"
.spcText: db "SPC@"
.expText: db "EXP@"
.movesText: db "Moves          PP@"
.testText: db "TEST - Not saved@"
.help1: db "L/R:1  U/D:10@"

DrawStagedCreationError416K::
    coord hl,1,0
    ld de,.badText
    call PlaceString
    jr FinishStagedCreationDraw416K
.badText: db "Invalid species@"
FinishStagedCreationDraw416K::
    ld a,1
    ld [H_AUTOBGTRANSFERENABLED],a
    call Delay3
    jp GBPalNormal
; HL=row, A=move, DE=PP address. Standard legacy names only.
PrintStagedCreationMove414P::
    and a
    ret z
    push hl
    push de
    ld [wd11e],a
    call GetMoveName
    call PlaceString
    pop de
    pop hl
    ld bc,15
    add hl,bc
    lb bc,1,2
    jp PrintNumber
ASSERT BANK(DrawStagedCreationFields416K) == $73
ASSERT BANK(DrawStagedCreationError416K) == BANK(DrawStagedCreationFields416K)
ASSERT BANK(PrintStagedCreationMove414P) == BANK(DrawStagedCreationFields416K)
ASSERT BANK(PlaceString) == 0
ASSERT BANK(PrintNumber) == 0
ASSERT BANK(GetMoveName) == 0
ASSERT BANK(Delay3) == 0
ASSERT BANK(GBPalNormal) == 0
POPS
ENDC
