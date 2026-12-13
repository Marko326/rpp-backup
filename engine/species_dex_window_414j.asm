; REF-414J: 16-bit dense-ordinal viewport math. No persistent cursor or
; high-page menu producer; native menu uses these routines via low adapters.
; HL = maximum visible ordinal (1..498), DE = zero-based scroll, B = row.
; Validate returns HL = selected ordinal, DE unchanged, BC scratch, CY bad.
ValidateSpeciesDexWindow414J::
    ld a,h
    and a
    jr z,.lowMax
    cp 1
    jr nz,.bad
    ld a,l
    cp 243 ; $1f2 = 498
    jr nc,.bad
    jr .row
.lowMax
    ld a,l
    and a
    jr z,.bad
.row
    ld a,b
    cp 7
    jr nc,.bad
    push hl
    ld h,d
    ld l,e
    ld c,b
    inc c
    ld b,0
    add hl,bc
    jr c,.badPop
    ld b,h
    ld c,l
    pop hl
    ld a,b
    cp h
    jr c,.ok
    jr nz,.bad
    ld a,c
    cp l
    jr c,.ok
    jr nz,.bad
.ok
    ld h,b
    ld l,c
    and a
    ret
.badPop
    pop hl
.bad
    ld hl,0
    scf
    ret

; Page routines: same input, return DE=scroll, B=row, carry on invalid
; (reset outputs on invalid). Preserve the historical page behavior: right
; pins to the final row at the final page; left underflow resets to row zero.
SpeciesDexPageRight414J::
    push hl
    push bc
    call ValidateSpeciesDexWindow414J
    pop bc
    pop hl
    jr c,ResetSpeciesDexWindow414J
    ld a,h
    and a
    jr nz,.fullPage
    ld a,l
    cp 7
    jr nc,.fullPage
    ld de,0
    dec a
    ld b,a
    and a
    ret
.fullPage
    push bc
    ld bc,$fff9
    add hl,bc ; final page offset = maximum - 7
    push hl
    ld h,d
    ld l,e
    ld bc,7
    add hl,bc
    ld d,h
    ld e,l
    pop hl
    pop bc
    ld a,d
    cp h
    jr c,.done
    jr nz,.last
    ld a,e
    cp l
    jr c,.done
.last
    ld d,h
    ld e,l
    ld b,6
.done
    and a
    ret

SpeciesDexPageLeft414J::
    push hl
    push bc
    call ValidateSpeciesDexWindow414J
    pop bc
    pop hl
    jr c,ResetSpeciesDexWindow414J
    ld a,e
    sub 7
    ld e,a
    jr nc,.done
    ld a,d
    and a
    jr z,.first
    dec d
.done
    and a
    ret
.first
    ld de,0
    ld b,0
    and a
    ret
ResetSpeciesDexWindow414J::
    ld de,0
    ld b,0
    scf
    ret

; Legacy live bridge: old selection remains 8-bit; full arithmetic is in
; $70. No high offset is truncated into the old menu (fails closed).
LegacyDexPageRight414J::
    call LoadLegacyDexWindow414J
    call SpeciesDexPageRight414J
    jr StoreLegacyDexWindow414J
LegacyDexPageLeft414J::
    call LoadLegacyDexWindow414J
    call SpeciesDexPageLeft414J
StoreLegacyDexWindow414J::
    ld a,d
    and a
    jr z,.store
    ld e,0
    ld b,0
.store
    ld a,e
    ld [wListScrollOffset],a
    ld a,b
    ld [wCurrentMenuItem],a
    ret
LoadLegacyDexWindow414J::
    ld a,[wDexMaxSeenMon]
    ld l,a
    ld h,0
    ld a,[wListScrollOffset]
    ld e,a
    ld d,0
    ld a,[wCurrentMenuItem]
    ld b,a
    ret

; Actual side menu/SELECT/START selection. Return E=legacy dense ordinal,
; or zero/CY for invalid. Never pass a wrapped identity into the old Dex.
LegacyDexSelectedOrdinal414J::
    call LoadLegacyDexWindow414J
    call ValidateSpeciesDexWindow414J
    jr c,.bad
    ld a,h
    and a
    jr nz,.bad
    ld e,l
    ret
.bad
    ld e,0
    scf
    ret
