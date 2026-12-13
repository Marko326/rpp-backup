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
    jr z,.legacy
    call StagedSpeciesPaletteLocation414K
    jr c,.invalid
    pop af
    and a
    jr z,.copy
    ld bc,8
    add hl,bc
.copy
    pop de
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

; E = side. DE = full original identity for high, D=0 for legacy.
; CY invalid. Preserve SVBK and IE, and never touch the stack or call
; anything while bank 1 is temporarily selected from the caller's bank.
ReadOriginalBattlePaletteIdentity414Q::
    ld a,e
    cp 2
    jr nc,.bad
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
    jr nz,.enemy
    ld a,[wBattleSpeciesPages414O]
    and $14
    ld b,a
    ld a,[wBattleMonSpecies2]
    ld e,a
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
.low
    and a
    ret
.bad
    scf
    ret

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
; Low path preserves the old validated legacy loader. High path never asks
; IndexToPokedex or the old low-byte picture-bank exceptions to resolve it.
RedrawCurrentEnemyBattlePic414Q::
    ld a,[wBattleSpeciesPages414O]
    bit 1,a
    jr nz,.high
    call LoadCurrentEnemyBattleHeader414O
    coord hl,12,0
    jp LoadFrontSpriteByMonIndex
.high
    bit 5,a
    ret nz
    ld a,[wEnemyMonSpecies]
    ld e,a
    ld d,1
    call MaterializeStagedSpeciesHeader414L
    ret c
    call StagedSpeciesFrontLocation414K
    ret c
    ld a,l
    ld [wSpriteInputPtr],a
    ld a,h
    ld [wSpriteInputPtr + 1],a
    push de
    ld a,e
    call UncompressSpriteData
    pop de
    ld a,d
    ld c,a
    ld de,vFrontPic
    call LoadUncompressedSpriteData
    xor a
    ld [hStartTileID],a
    ld [wSpriteFlipped],a
    coord hl,12,0
    predef CopyUncompressedPicToTilemap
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
