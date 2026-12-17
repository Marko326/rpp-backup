; REF-414Q: live battle palette / active-enemy redraw / party level-up
; routing. No high-page admission, save, or evolution authorization.
SpeciesBattleRuntimeStart414Q::

; D = legacy palette ID, E = battle BG slot (0 player, 1 enemy).
; Transform cache selection remains in SetPal_Battle_Common; this is the
; uncached ORIGINAL identity palette path. The caller is normally in WRAM2.
LoadBattlePokemonPalette414Q::
    xor a
    jr LoadBattlePalette414Q
LoadBattleShinyPokemonPalette414Q::
    ld a,1
LoadBattlePalette414Q::
    push de
    push af
    call ReadOriginalBattlePaletteIdentity414Q
    jr c,.invalid
    ld a,d
    and a
    jr nz,.native
    ld a,e
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.legacy
    call ResolveLowBattleDisplay416I
    jr c,.invalid
    call ValidateNativeHeader415U
    jr c,.invalid
.native
    pop af
    call ResolveStagedSpeciesPalette415R
    pop de
    jr nc,.copy
    ld hl,UnknownBattlePalette414Q
.copy
    jp CopyBattlePalette414Q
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
    ld hl,UnknownBattlePalette414Q
    jp CopyBattlePalette414Q

; E = side. DE = full original identity (D=0 for low page).
; CY invalid. Preserve SVBK and IE, and never touch the stack or call
; anything while bank 1 is temporarily selected from the caller's bank.
ReadOriginalBattlePaletteIdentity414Q::
    ld a,e
    cp 2
    jp nc,.bad
    ld a,[rIE]
    push af
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld c,a
    ld a,1
    ld [rSVBK],a
    ld a,e
    and a
    jp nz,.enemy
    ld a,[wBattleSpeciesPages414O]
    and $14
    ld b,a
    bit 2,b
    jr z,.playerSlot
    bit 4,b
    jr nz,.badPlayer
.playerSlot
    ; Species2 can be overwritten by party selection or picture animation.
    ; Classify the original low identity using the live slot too. Legacy
    ; palette IDs are still supplied by the caller, not by this reader.
    ld a,[wPlayerMonNumber]
    cp PARTY_LENGTH
    jr nc,.missingSlot
    ld e,a
    ld d,0
    ld a,[wPartyCount]
    cp PARTY_LENGTH + 1
    jr nc,.missingSlot
    cp e
    jr z,.missingSlot
    jr c,.missingSlot
    ld hl,wPartySpecies
    add hl,de
    ld a,[hl]
    bit 2,b
    jr nz,.checkNative
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.legacyList
    bit 4,b
    jr nz,.badPlayer
.checkNative
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld a,[hl]
    and MON_SIDECAR_LIVE_REJECT_MASK
    bit 2,b
    jr z,.lowSidecar
    cp MON_SIDECAR_SPECIES_MASK
    jr nz,.badPlayer
    jr .compareList
.lowSidecar
    and a
    jr nz,.badPlayer
.compareList
    ld hl,wPartySpecies
    add hl,de
    ld b,[hl] ; remember list byte; C still owns the saved WRAM bank
    ld a,[wPlayerMonNumber]
    ld hl,wPartyMons
    ld de,wPartyMon2 - wPartyMon1
    and a
    jr z,.compareNative
.advanceNative
    add hl,de
    dec a
    jr nz,.advanceNative
.compareNative
    ld a,[hl]
    cp b
    jr nz,.badPlayer
    ld e,b
    ld a,[wBattleSpeciesPages414O]
    and 4
    ld b,a
    jr .restore
.legacyList
    ld e,a
    jr .restore
.missingSlot
    ; Preserve legacy pre-slot initialization, but never use an unverified
    ; native low Species2 as an original party identity.
    bit 2,b
    jr nz,.badPlayer
    ld a,[wBattleMonSpecies2]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.badPlayer
    ld e,a
    jr .restore
.badPlayer
    ld b,$14
    jr .restore
.enemy
    ld a,[wBattleSpeciesPages414O]
    and $28
    srl a
    ld b,a
    ld a,[wEnemyMonSpecies2]
    ld e,a
.restore
    ld a,c
    ld [rSVBK],a
    pop af
    ld [rIE],a
    ld d,0
    bit 2,b
    jr z,.low
    bit 4,b
    jr nz,.bad
    ld d,1
    jr .valid
.low
    ld a,e
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.valid
    bit 4,b
    jr nz,.bad
.valid
    and a
    ret
.bad
    scf
    ret

; Shared by battle, staged preview and first-capture Dex.
; HL = bank-local 8-byte RGB555 record, E = slot. Full four-color copy.
; Keep the unrelated slot, WRAM selection and interrupt mask intact.
CopyBattlePalette414Q::
    ld a,e
    cp 2
    ret nc
    and a
    ld de,W2_BgPaletteData
    jr z,.target
    ld de,W2_BgPaletteData + 8
.target
    ld a,[rIE]
    push af
    xor a
    ld [rIE],a
    ld a,[rSVBK]
    ld b,a
    ld a,2
    ld [rSVBK],a
    ld c,8
.copy
    ld a,[hli]
    ld [de],a
    inc de
    dec c
    jr nz,.copy
    ld a,1
    ld [W2_BgPaletteDataModified],a
    ld a,b
    ld [rSVBK],a
    pop af
    ld [rIE],a
    and a
    ret
UnknownBattlePalette414Q::
    dw $7fff,$56b5,$294a,$0000

; Active enemy animation redraw (including Transform). Deliberate stock
; replacements still use the original animation path, not this entry.
; Legacy path preserves the old loader. Native paths never ask
; IndexToPokedex or the old low-byte picture-bank exceptions to resolve it.
RedrawCurrentEnemyBattlePic414Q::
    call ClassifyCurrentEnemyPicture416J
    ret c
    jr nz,.native
    call LoadCurrentEnemyBattleHeader414O
    coord hl,12,0
    jp LoadFrontSpriteByMonIndex
.native
    call MaterializeStagedSpeciesHeader414L
    ret c
    call StagedSpeciesFrontLocation414K
    ret c
    call LoadResolvedNativePicture415S
    xor a
    ld [hStartTileID],a
    ld [wSpriteFlipped],a
    coord hl,12,0
    predef CopyUncompressedPicToTilemap
    ret

; Shared initial/front redraw selector. CY invalid, Z legacy (DE preserved
; for the stock destination), NZ native with DE=full identity. The low
; native path must pass registration before using the picture catalog.
ClassifyCurrentEnemyPicture416J::
    ld a,[wBattleSpeciesPages414O]
    bit 5,a
    jr nz,.bad
    bit 1,a
    jr nz,.high
    ld a,[wEnemyMonSpecies]
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr c,.legacy
    call ResolveLowBattleDisplay416I
    ret c
    jr .native
.high
    ld a,[wEnemyMonSpecies]
    ld e,a
    ld d,1
.native
    call ValidateNativeHeader415U
    ret c
    ld a,1
    and a
    ret
.legacy
    xor a
    ret
.bad
    scf
    ret

; Same carry ABI as RegionalFormTryLearnLevelMove: CY means handled
; (even if no row matched); NC lets the caller try its stock learnset.
; The sidecar, not wd11e or the active transformed mon, selects the high
; learnset. Invalid high identities MUST NOT fall through to a low row.
TryLearnSelectedPartyLevelMove414Q::
    ld a,[wWhichPokemon]
    cp PARTY_LENGTH
    jr nc,.handled
    call SelectedPartyHighBit414O
    jr nz,.high
    jpba RegionalFormTryLearnLevelMove
.high
    call ReadSelectedPartyIdentity414O
    jr c,.handled
    ld a,h
    cp 1
    jr nz,.handled
    ld a,l
    push af
    ld d,h
    ld e,l
    call StagedSpeciesNativeMovesLocation414K
    jr c,.restore
.loop
    ld a,[hli]
    and a
    jr z,.restore
    ld b,a
    ld a,[hli]
    ld d,a
    ld a,[hli]
    and a
    jr nz,.loop ; unsupported extended identity is not truncated
    ld a,d
    and a
    jr z,.loop
    cp EXT_MOVE_SLOT_ESCAPE
    jr nc,.loop
    ld a,[wCurEnemyLVL]
    cp b
    jr nz,.loop
    push hl
    ld e,0
    callba TryLearnPartyLevelMove
    pop hl
    jr .loop
.restore
    pop af
    ld [wd11e],a
.handled
    scf
    ret
SpeciesBattleRuntimeEnd414Q::
ASSERT SpeciesBattleRuntimeEnd414Q - SpeciesBattleRuntimeStart414Q <= $200
ASSERT BANK(ClassifyCurrentEnemyPicture416J) == BANK(LoadInitialWildFront415F)
ASSERT BANK(ClassifyCurrentEnemyPicture416J) == BANK(ResolveLowBattleDisplay416I)
