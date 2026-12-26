; REF-415K: mandatory high-page Lady snapshot and registered transfer.
; Same bank $70 as codecs. Bank 1 selected for saved-data routines.
; Registration remains closed in the production gate.
CheckRegisteredDayCare415K::
    ld de,wDayCareInUse
    call ReadPreparedDayCareSpecies414N
    ret c
    ld a,l
    jp ResolveRegisteredSpeciesIdentity414A

; Do not accept a high marker on low native data, or high native data
; without a valid committed record, even if the old main checksum matches.
AuthorizeSavedDayCare415K::
    ld a,[sMainData + (wDayCareInUse - wMainDataStart)]
    and $09
    cp $09
    jr z,.high
    ld hl,sSpeciesDayCareHeader414G
    jp IsHighSpeciesHeader414M
.high
    ld a,SPECIES_RECORD_DAYCARE
    ld hl,sSpeciesDayCareRecord414B
    ld de,sMainData + (wDayCareInUse - wMainDataStart)
    ld bc,sSpeciesDayCareHeader414G
    call ValidateHighSpeciesSnapshot414M
    ret c
    ld hl,sSpeciesDayCareRecord414B + 2
    ld a,[hli]
    ld c,[hl]
    jp ResolveRegisteredSpeciesIdentity414A

; Called before copying main data. Old optional snapshot invalidation
; is retained for low/empty Lady. A high record starts pending.
BeginDayCareSave415K::
    ld hl,sSpeciesDayCareHeader414G
    ld a,[wDayCareInUse]
    and $09
    cp $09
    jp z,BeginHighSpeciesSnapshot414M
    xor a
    ld [hl],a
    ret

; Called after the native checksum. High data is published only after
; the full record and binding CRC are ready; failure leaves pending.
PublishDayCareSave415K::
    ld a,[sMainData + (wDayCareInUse - wMainDataStart)]
    and $09
    cp $09
    jp nz,SealDayCareSnapshot414G
    ld a,SPECIES_RECORD_DAYCARE
    ld hl,sSpeciesDayCareRecord414B
    ld de,sMainData + (wDayCareInUse - wMainDataStart)
    call BuildHighSpeciesSnapshot414M
    ret c
    ld hl,sSpeciesDayCareHeader414G
    jp SealHighSpeciesSnapshot414M

; Read the actual returned last slot, not the previous menu selection.
; CY means handled high path (including corrupt data; no legacy fallback).
; DE=first move byte as in the original Lady return script.
TryDayCareReturnMoves415K::
    push de
    call GetDayCareReturnMaskPointer414G
    jr c,.handled
    bit MON_SIDECAR_SPECIES_BIT,[hl]
    jr z,.legacy
    ld a,[wPartyCount]
    dec a
    call ReadPreparedPartySpecies415T
    jr c,.handled
    ld d,h
    ld e,l
    call StagedSpeciesNativeMovesLocation414K
    jr c,.handled
    pop de
    push de
.loop
    ld a,[hli]
    and a
    jr z,.handled
    ld b,a
    ld a,[wCurEnemyLVL]
    cp b
    jr c,.handled
    ld a,[hli]
    ld c,a
    ld a,[hli]
    and a
    jr nz,.loop
    ld a,[wDayCareStartLevel]
    cp b
    jr nc,.loop
    ld a,c
    and a
    jr z,.loop
    cp EXT_MOVE_SLOT_ESCAPE
    jr nc,.loop
    push hl
    ld b,a
    ld a,[wExtendedMoveFlagsScratch]
    push af
    ld a,b
    ld [wExtendedMoveFlagsScratch],a
    call ApplyGeneratedLegacyMove414G
    pop af
    ld [wExtendedMoveFlagsScratch],a
    pop hl
    jr .loop
.legacy
    pop de
    jpba RegionalFormTryWriteStoredMonMoves
.handled
    pop de
    scf
    ret

; Both cry callers use the stored native low byte; the high flag is
; taken from the Lady on deposit and the actual last party slot on return.
PlayDayCareDepositCry415K::
    ld a,[wDayCareInUse]
    bit 3,a
    ld a,[wDayCareMonSpecies]
    jp nz,PlayHighBattleCry414P
    jp PlayCry

PlayDayCareReturnCry415K::
    ld a,[wPartyCount]
    and a
    ret z
    cp PARTY_LENGTH + 1
    ret nc
    dec a
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    bit MON_SIDECAR_SPECIES_BIT,[hl]
    ld a,[wDayCareMonSpecies]
    jp nz,PlayHighBattleCry414P
    jp PlayCry

; High-page Lady can grow, but cannot produce a legacy egg. Leave any
; previously pending legacy egg alone; no high parent may set the marker.
MarkLegacyDayCareEgg415K::
    ld a,[wDayCareInUse]
    and $09
    cp 1
    ret nz
    ld hl,wExtraFlags
    set 1,[hl]
    ret
