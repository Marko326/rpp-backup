; REF-415X: the original list UI now owns 16-bit compact registered rows.
; Keep the shared cursor/input engine and the legacy Info browser intact.
; Only menu-local window state lives in bank 3; no save format changes.
DexReadScroll415X::
    ld de,wNationalDexScroll415X
    jpba ReadNationalDexWord415X
DexReadMax415X::
    ld de,wNationalDexMax415X
    jpba ReadNationalDexWord415X
DexWriteScroll415X::
    jpba WriteNationalDexScroll415X
DexSelectedRow415X::
    call DexReadScroll415X
    ld d,h
    ld e,l
    jpba ValidateNationalDexWindow415X
DexSelectedStatus415X::
    call DexSelectedRow415X
    ret c
    ld d,h
    ld e,l
    jpba RegisteredNationalDexRowStatus415V

InitNationalDexSession415X::
    xor a
    ld [wCurrentMenuItem],a
    ld [wLastMenuItem],a
    ld de,0
    call DexWriteScroll415X
    call RefreshNationalDexMax415X
    ld a,[wPokedexSavedSelection]
    and a
    ret z
    ld de,wNationalDexSaved415X
    callba ReadNationalDexWord415X
    ld d,h
    ld e,l
    ld a,6
    ld [wCurrentMenuItem],a
    jp PositionNationalDexRow415X

SaveNationalDexSession415X::
    call DexSelectedRow415X
    jr nc,.valid
    ld hl,1
.valid
    ld d,h
    ld e,l
    callba WriteNationalDexSaved415X
    ld a,1 ; existing MainMenu clears this validity latch; stale bank-3 data ignored
    ld [wPokedexSavedSelection],a
    ret

RefreshNationalDexMax415X::
    callba HighestRegisteredNationalSeen415V
    jr c,.empty
    ld a,h
    or l
    jr nz,.valid
.empty
    ld hl,1 ; preserve stock empty Dex dashed placeholder
.valid
    ld d,h
    ld e,l
    callba WriteNationalDexMax415X
    call DexSelectedRow415X
    ret nc
    ld de,1
    xor a
    ld [wCurrentMenuItem],a
    jp PositionNationalDexRow415X

; DE=target one-based registered row, preferred viewport row in wCurrentMenuItem.
; Clamp stale saved rows to first; clamp scroll to final full page.
PositionNationalDexRow415X::
    push de
    call DexReadMax415X
    pop de
    ld a,d
    or e
    jr z,.invalid
    ld a,d
    cp h
    jr c,.valid
    jr nz,.invalid
    ld a,e
    cp l
    jr c,.valid
    jr z,.valid
.invalid
    ld de,1
.valid
    dec de ; zero-based target index
    push de
    ld bc,-7
    add hl,bc
    jr c,.haveMaxScroll
    ld hl,0
.haveMaxScroll
    push hl
    ld a,[wCurrentMenuItem]
    cp 7
    jr c,.preferred
    ld a,6
.preferred
    ld c,a
    ld a,e
    sub c
    ld l,a
    ld a,d
    sbc 0
    ld h,a
    jr nc,.haveScroll
    ld hl,0
.haveScroll
    pop de ; maximum scroll
    ld a,h
    cp d
    jr c,.useScroll
    jr nz,.clamp
    ld a,l
    cp e
    jr c,.useScroll
    jr z,.useScroll
.clamp
    ld h,d
    ld l,e
.useScroll
    pop de ; target index, difference is guaranteed 0..6
    ld a,e
    sub l
    ld [wCurrentMenuItem],a
    ld [wLastMenuItem],a
    ld d,h
    ld e,l
    jp DexWriteScroll415X

; Return B=number of visible rows. Existing HandleMenuInput uses this bound.
DexVisibleRows415X::
    call DexReadMax415X
    push hl
    call DexReadScroll415X
    ld d,h
    ld e,l
    pop hl
    ld a,l
    sub e
    ld l,a
    ld a,h
    sbc d
    jr c,.one
    jr nz,.seven
    ld a,l
    and a
    jr z,.one
    cp 7
    jr nc,.seven
    ld b,a
    ret
.one
    ld b,1
    ret
.seven
    ld b,7
    ret

; Carry only for an actual legacy identity, never for a colliding high byte.
IsLegacyDexIdentity415X::
    ld a,d
    and a
    ret nz
    ld a,e
    and a
    ret z
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    ret

; DE=complete seen identity. Existing cry engine handles low page; native
; adapter takes the complete high identity, with no old-species fallback.
PlayNationalDexCry415X::
    call IsLegacyDexIdentity415X
    jr nc,.native
    ld a,e
    jp PlayCry
.native
    ld a,d
    cp 1
    ret nz
    jpba PlayHighDexCry415X

; DE is no longer used as a row lookup key; the list loop initializes the
; sequential cursor once per redraw. HL=left edge of the original number column.
; Render the official number independently of the legacy low-byte identity.
DrawNationalDexListRow415X::
    push hl ; destination
    callba NextNationalDexListCursor415Z
    jp c,.invalid
    push de ; status flags
    push hl ; full identity
    ld d,h
    ld e,l
    callba SpeciesToNationalDex414S
    jp c,.badNumber
    ld a,h
    ld h,l
    ld l,a
    push hl ; big-endian number in memory for stock PrintNumber
    ld hl,sp + 6 ; destination below number, identity, status
    ld a,[hli]
    ld h,[hl]
    ld l,a
    ld bc,-SCREEN_WIDTH
    add hl,bc
    push hl
    ld hl,sp + 2
    ld d,h
    ld e,l
    pop hl
    lb bc,LEADING_ZEROES | 2,3
    call PrintNumber
    pop bc ; number
    pop de ; identity
    pop bc ; status (C)
    pop hl ; number column
    inc hl
    inc hl ; ball remains in column 3, name starts in column 4
    push hl
    push bc
    push de
    call IsLegacyDexIdentity415X
    jr nc,.nativeBall
    ld a,e
    ld [wd11e],a
    ld d,h
    ld e,l
    callba RegionalDexDrawPokedexListBall
    jr .ballDone
.nativeBall
    ld d,h
    ld e,l
    bit 1,c
    jr z,.emptyBall
    callba DrawOwnedDexListBall415X
    jr .ballDone
.emptyBall
    callba DrawEmptyDexListBall415X
.ballDone
    pop de
    pop bc
    pop hl
    push hl
    bit 0,c
    jr z,.dashes
    call IsLegacyDexIdentity415X
    jr nc,.nativeName
    ld a,e
    ld [wd11e],a
    call GetMonName
    jr .printName
.nativeName
    ld a,d
    cp 1
    jr nz,.dashes
    callba GetStagedSpeciesName414P
    jr nc,.printName
.dashes
    ld de,.dashedLine
.printName
    pop hl
    inc hl
    jp PlaceString
.badNumber
    pop hl ; full identity
    pop de ; status
.invalid
    pop hl
    inc hl
    inc hl
    push hl
    ld d,h
    ld e,l
    callba DrawEmptyDexListBall415X
    jr .dashes
.dashedLine
    db "----------@"

; REF-415Y/415Z: one dispatcher for both existing Info renderers. The bank-3
; view word is a list cursor during list drawing, then a transition mailbox
; here (bit 14 = pending). This entry overwrites the cursor with full identity.
; DE=initial identity; DE=last identity on normal exit. A transition always
; runs the previous renderer's normal teardown before the next setup.
ShowNationalDexInfo415Y::
.loop
    push de
    callba WriteNativeDexView415Y ; clear any previous pending/mode bits
    pop de
    call IsLegacyDexIdentity415X
    jr nc,.native
    ld a,e
    ld [wd11e],a
    call ShowPokedexDataInternal
    ld a,[wd11e]
    ld e,a
    ld d,0
    jr .returned
.native
    push de
    callba ShowHighRegisteredDex415X
    pop de
.returned
    push de
    ld de,wNativeDexView415X
    callba ReadNationalDexWord415X
    pop de
    bit 6,h
    ret z
    res 6,h
    res 7,h
    ld d,h
    ld e,l
    ; EndSession restores text tiles. Reload Dex tiles before either renderer.
    push de
    call GBPalWhiteOut
    callab LoadPokedexTilePatterns
    pop de
    jr .loop
