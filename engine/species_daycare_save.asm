; REF-414G: optional native-bound Day Care Lady record, low-page only.
; Native main data owns the packed Lady sidecar; the optional record cannot
; override a newer legacy save. Bank 1 is already enabled by Save/LoadSAV0.
DEF DAYCARE_SNAPSHOT_MAGIC0 EQU $e4
DEF DAYCARE_SNAPSHOT_MAGIC1 EQU $43

DayCareSnapshotStart414G::
; Reject unregistered active low bytes and active high species. Inactive
; native payload is not a registered mon. Check before sealing or loading.
CheckSavedDayCareLowPage414G::
    ld a,[sMainData + (wDayCareInUse - wMainDataStart)]
    bit 0,a
    jr z,.empty
    bit 3,a
    jr nz,.bad
    ld a,[sMainData + (wDayCareMon - wMainDataStart)]
    and a
    jr z,.bad
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nc,.bad
    ld a,[sMainData + (wDayCareInUse - wMainDataStart)]
    call DecodePackedDayCareSidecar414G
    ld c,a
    ld a,1
    and a
    ret
.empty
    xor a
    ld c,a
    ret
.bad
    scf
    ret

ComputeDayCareSnapshotCRC414G::
    ld hl,sMainData + (wDayCareInUse - wMainDataStart)
    ld bc,wDayCareMon2Name - wDayCareInUse
    ld de,$ffff
    call UpdateSpeciesSnapshotCRC414E
    ld hl,sSpeciesDayCareRecord414B
    ld bc,SPECIES_RECORD_BYTES
    jp UpdateSpeciesSnapshotCRC414E

SealDayCareSnapshot414G::
    xor a
    ld [sSpeciesDayCareHeader414G],a
    call CheckSavedDayCareLowPage414G
    ret c
    ld hl,sSpeciesDayCareRecord414B
    ld de,sMainData + (wDayCareMon - wMainDataStart)
    call BuildNativeDayCareRecord414D
    ret c
    call ComputeDayCareSnapshotCRC414G
    ld hl,sSpeciesDayCareHeader414G + 2
    ld [hl],e
    inc hl
    ld [hl],d
    ld a,DAYCARE_SNAPSHOT_MAGIC1
    ld [sSpeciesDayCareHeader414G + 1],a
    ld a,DAYCARE_SNAPSHOT_MAGIC0
    ld [sSpeciesDayCareHeader414G],a
    ret

ValidateDayCareSnapshot414G::
    ld a,[sSpeciesDayCareHeader414G]
    cp DAYCARE_SNAPSHOT_MAGIC0
    jr nz,.bad
    ld a,[sSpeciesDayCareHeader414G + 1]
    cp DAYCARE_SNAPSHOT_MAGIC1
    jr nz,.bad
    call CheckSavedDayCareLowPage414G
    ret c
    push bc
    ld hl,sSpeciesDayCareRecord414B
    ld de,sMainData + (wDayCareMon - wMainDataStart)
    call MatchNativeDayCareRecord414D
    pop bc
    ret c
    ld a,[sSpeciesDayCareRecord414B + 3]
    cp c
    jr nz,.bad
    call ComputeDayCareSnapshotCRC414G
    ld hl,sSpeciesDayCareHeader414G + 2
    ld a,[hli]
    cp e
    jr nz,.bad
    ld a,[hl]
    cp d
    jr nz,.bad
    and a
    ret
.bad
    scf
    ret

; Only run after the old main checksum and the high-page guard passed.
; If the optional record is valid, restore equivalent flags. Otherwise the
; already-loaded native byte is authoritative (legacy save / stale snapshot).
LoadDayCareSnapshot414G::
    call ValidateDayCareSnapshot414G
    ret c
    ld a,[wDayCareInUse]
    bit 0,a
    ret z
    and $07
    ld b,a
    ld a,[sSpeciesDayCareRecord414B + 3]
    swap a
    or b
    ld [wDayCareInUse],a
    ret
DayCareSnapshotEnd414G::
ASSERT DayCareSnapshotEnd414G - DayCareSnapshotStart414G <= $180
ASSERT wDayCareMon2Name - wDayCareInUse == 1 + NAME_LENGTH * 2 + wBoxMon2 - wBoxMon1
