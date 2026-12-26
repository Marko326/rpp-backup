; Shared scratch constructor for all 65 directory identities, in BANK $77.
; A=level 1..100, DE=full identity, BC=packed DVs. SAME BANK entry.
; DE preserved, carry invalid. No registration or persistent writes.
; Header reads execute in $76; learnset rows are copied from $76.
; Stock PP, EXP and stats are reused.
BuildJohtoMon416R::
    and a
    jp z,.bad
    cp 101
    jp nc,.bad
    push af
    push de
    push bc
    callba MaterializeJohtoHeader416O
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
    callba CopyLoadedHeaderTypes415U
    ld hl,wPlayerID
    ld de,wLoadedMonOTID
    ld bc,2
    call CopyData
    pop de
    push de
    call BuildJohtoMoves416R
    jr c,.badMoves
    callba BuildStagedPP414P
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
    ld hl,wLoadedMonHPExp - 1
    ld de,wLoadedMonMaxHP
    call CalcStats
    ld hl,wLoadedMonMaxHP
    ld de,wLoadedMonHP
    ld bc,2
    call CopyData
    pop af
    ld [wCurEnemyLVL],a
    pop de
    and a
    ret
.badMoves
    pop de
    scf
    ret
.badStack
    pop bc
    pop de
    pop af
.bad
    scf
    ret

; DE=identity, wLoadedMonLevel and zeroed move slots supplied by the
; scratch constructor. Same record ABI as the sample constructor, but
; read each row via FarCopyData, never dereference a $76 pointer in $77.
; Three zero-effort bytes in the owned scratch record are temporary only.
; They are cleared before calculating stats. No roster publication.
BuildJohtoMoves416R::
    callba SpeciesDirectoryNativeMoves416O
    ret c
.loop
    ld de,wLoadedMonHPExp
    ld bc,1
    ld a,BANK(SpeciesDirectoryNativeMoves416O)
    call FarCopyData
    ld a,[wLoadedMonHPExp]
    and a
    jr z,.done
    ld b,a
    ld a,[wLoadedMonLevel]
    cp b
    jr c,.done
    ld de,wLoadedMonHPExp + 1
    ld bc,2
    ld a,BANK(SpeciesDirectoryNativeMoves416O)
    call FarCopyData
    ld a,[wLoadedMonHPExp + 1]
    ld c,a
    ld a,[wLoadedMonHPExp + 2]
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
.done
    xor a
    ld [wLoadedMonHPExp],a
    ld [wLoadedMonHPExp + 1],a
    ld [wLoadedMonHPExp + 2],a
    ret

; Active battle header adapter. DE=full identity, HL=wMonHeader on
; success, CY on failure. Preserve DE through both far-call paths.
; Existing three samples keep their original headers even when corrupt:
; never fall through from a failed sample lookup to the candidate data.
; All other native identities require the existing production gate.
; This does not admit an identity to the battle, roster or save.
MaterializeBattleNativeHeader416S::
    call ClassifyBattleNativeData416U
    ret c
    jr z,.sample
    jpba MaterializeJohtoHeader416O
.sample
    jpba MaterializeStagedSpeciesHeader414L

; NC/Z old sample, NC/NZ candidate directory, CY invalid. DE preserved.
; No header/picture/palette reads here. All live native consumers share
; precisely the existing sample exceptions and registration policy.
ClassifyBattleNativeData416U::
    ld a,d
    and a
    jr z,.low
    cp 1
    jr nz,.bad
    ld a,e
    cp LOW(STAGED_SNUBBULL_414J)
    jr z,.sample
    cp LOW(STAGED_GRANBULL_414J)
    jr z,.sample
    jr .registered
.low
    ld a,e
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.bad
    jr nz,.registered
    callba CheckRegisteredBattleHeader416S
    ret c
.sample
    xor a
    ret
.registered
    callba CheckRegisteredBattleHeader416S
    ret c
    or 1
    ret
.bad
    ld hl,0
    scf
    ret

; Full identity in DE. Success HL=front pointer, D=dim/E=picture bank.
; A bad old sample must not fall through to the candidate directory.
ResolveBattleNativeFront416U::
    call ClassifyBattleNativeData416U
    ret c
    jr z,.sample
    callba ResolveJohtoFrontPicture416U
    jr .validate
.sample
    callba ResolveSampleBattleFront416U
.validate
    ret c
    ld a,h
    cp $40
    jr c,.bad
    cp $80
    jr nc,.bad
    ld a,e
    cp $72
    jr z,.dimensions
    cp $74
    jr z,.dimensions
    cp $75
    jr nz,.bad
.dimensions
    ld a,d
    and $f
    jr z,.bad
    cp 8
    jr nc,.bad
    ld a,d
    swap a
    and $f
    jr z,.bad
    cp 8
    jr nc,.bad
    and a
    ret
.bad
    scf
    ret

; Redraw used to refresh wMonHeader as well as the picture. Preserve that
; contract, but do not write it until the full picture descriptor is valid.
PrepareBattleNativeRedraw416U::
    push de
    call ResolveBattleNativeFront416U
    pop bc
    ret c
    push de
    push hl
    ld d,b
    ld e,c
    call MaterializeBattleNativeHeader416S
    pop hl
    pop de
    ret

; D=legacy palette ID, E=side. Original identity reader has the same
; WRAM-bank/interrupt ownership as before; only its consumer moved to $77.
LoadBattlePokemonPalette414Q::
    xor a
    jr LoadBattlePalette414Q
LoadBattleShinyPokemonPalette414Q::
    ld a,1
LoadBattlePalette414Q::
    push de
    push af
    callba ReadOriginalBattlePaletteIdentity414Q
    jr c,.invalid
    ld a,d
    and a
    jr nz,.native
    ld a,e
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.legacy
.native
    pop af
    pop bc ; C = original side, A = shiny; D = identity page
    add a,a
    add a,a
    or d
    bit 0,c
    jr z,.packed
    or 2
.packed
    ld d,a
    jp LoadBattleNativePalette416U
.legacy
    pop af
    pop de
    and a
    jr nz,.legacyShiny
    jpba RegionalFormLoadBattlePokemonPalette
.legacyShiny
    jpba RegionalFormLoadBattleShinyPokemonPalette
.invalid
    pop af
    pop de
    jpba CopyUnknownBattlePalette416U

; DE packs page bit 0, side bit 1 and shiny bit 2 into D.
; New data and sample data are copied in their own respective ROM banks.
; Never pass a ROM pointer to a copier in a different bank.
LoadBattleNativePalette416U::
    push de
    res 1,d
    res 2,d
    call ClassifyBattleNativeData416U
    pop de
    jr c,.unknown
    jr z,.sample
    push de
    callba LoadJohtoDirectoryPalette416U
    pop de
    ret nc
    jr .unknown
.sample
    push de
    callba LoadSampleBattlePalette416U
    pop de
    ret nc
.unknown
    ld a,d
    and 2
    srl a
    ld e,a
    jpba CopyUnknownBattlePalette416U

ASSERT BANK(MaterializeBattleNativeHeader416S) == $77
ASSERT BANK(ClassifyBattleNativeData416U) == $77
ASSERT BANK(ResolveJohtoFrontPicture416U) == $76
ASSERT BANK(LoadJohtoDirectoryPalette416U) == $76
ASSERT BANK(ResolveSampleBattleFront416U) == $70
ASSERT BANK(LoadSampleBattlePalette416U) == $70
ASSERT BANK(CopyUnknownBattlePalette416U) == $70
ASSERT BANK(ReadOriginalBattlePaletteIdentity414Q) == $70
ASSERT BANK(CheckRegisteredBattleHeader416S) == $70
ASSERT BANK(MaterializeStagedSpeciesHeader414L) == $70

ASSERT BANK(BuildJohtoMon416R) == $77
ASSERT BANK(MaterializeJohtoHeader416O) == $76
ASSERT BANK(BuildJohtoMoves416R) == $77
ASSERT BANK(SpeciesDirectoryNativeMoves416O) == $76
ASSERT BANK(FarCopyData) == 0
ASSERT BANK(CopyLoadedHeaderTypes415U) == $70
ASSERT BANK(BuildStagedPP414P) == $70
ASSERT BANK(FillMemory) == 0
ASSERT BANK(CopyData) == 0
ASSERT BANK(CalcStats) == 0

IF DEF(BATTLE_TEST_BUILD)
; Static help only, no bank-local directory pointer crosses the far tail.
DrawJohtoPreviewHelp416U::
    coord hl,1,15
    ld de,.help1
    call PlaceString
    coord hl,1,16
    ld de,.help2
    call PlaceString
    coord hl,1,17
    ld de,.help3
    call PlaceString
    ld a,1
    ld [H_AUTOBGTRANSFERENABLED],a
    call Delay3
    jp GBPalNormal
.help1: db "U/D:Mon L/R:Page@"
.help2: db "A:Cry START:Stats@"
.help3: db "SEL:Old B:End@"
ASSERT BANK(PlaceString) == 0
ASSERT BANK(Delay3) == 0
ASSERT BANK(GBPalNormal) == 0


; DE=original preview page. The far-call return destroys A/BC, so recover
; shiny bit from the saved page rather than using the decoder's A output.
ShowJohtoCreationTest416R::
    push de
    callba ResolveJohtoPreviewPage416O
    pop bc
    ret c
    bit 1,c
    ld bc,$8888
    jr z,.normal
    ld bc,(ATKDEFDV_SHINY << 8) | SPDSPCDV_SHINY
.normal
    ld a,22
.page
    push af
    push de
    push bc
    call RenderJohtoCreationTest416R
    callba WaitJohtoPreviewRelease416O
.read
    call DelayFrame
    call Joypad
    ldh a,[hJoyPressed]
    and B_BUTTON | D_UP | D_DOWN | D_LEFT | D_RIGHT
    jr z,.read
    ld l,a
    pop bc
    pop de
    pop af
    bit 1,l
    ret nz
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

RenderJohtoCreationTest416R::
    push af
    push de
    push bc
    xor a
    ld [H_AUTOBGTRANSFERENABLED],a
    call ClearScreen
    call LoadFontTilePatterns
    ld b,SET_PAL_GENERIC
    call RunPaletteCommand
    pop bc
    pop de
    pop af
    call BuildJohtoMon416R
    jr c,.bad
    callba CopyJohtoRuntimeName416R
    jr c,.bad
    coord hl,1,0
    call PlaceString
    callba DrawJohtoCreationFields416R
    ret
.bad
    callba DrawStagedCreationError416K
    ret
ASSERT BANK(CopyJohtoRuntimeName416R) == $76
ASSERT BANK(DrawJohtoCreationFields416R) == $73
ASSERT BANK(DrawStagedCreationError416K) == $73
ASSERT BANK(WaitJohtoPreviewRelease416O) == $73
ASSERT BANK(DelayFrame) == 0
ASSERT BANK(Joypad) == 0
ASSERT BANK(ClearScreen) == 0
ASSERT BANK(LoadFontTilePatterns) == 0
ASSERT BANK(RunPaletteCommand) == 0
ASSERT BANK(PlaceString) == 0
ENDC
