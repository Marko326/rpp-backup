; REF-414J: read-only, typed reference catalog for staged new species.
; The old live registration gate is deliberately independent. A catalog hit
; does not authorize capture, native headers, save writes, or battle entry.
; Full DE input and HL pointer / E bank output survive Bankswitch; the
; explicit selector is set INSIDE each entry, not passed through A/BC.
DEF STAGED_SPECIES_COUNT_414J EQU 2
StagedSpeciesCatalogStart414J::
StagedSpeciesBaseLocation414J::
    xor a
    jr ResolveStagedSpeciesMetadata414J
StagedSpeciesNameLocation414J::
    ld a,1
    jr ResolveStagedSpeciesMetadata414J
StagedSpeciesDexLocation414J::
    ld a,2
    jr ResolveStagedSpeciesMetadata414J
StagedSpeciesEvolutionLocation414J::
    ld a,3
    jr ResolveStagedSpeciesMetadata414J
StagedSpeciesCryLocation414J::
    ld a,4
    jr ResolveStagedSpeciesMetadata414J
StagedSpeciesMovesLocation414J::
    ld a,5
ResolveStagedSpeciesMetadata414J::
    ; DE=full identity, A=typed selector (same-bank entry). Not a legacy
    ; metadata pointer: read according to the typed record contracts below.
    cp 6
    jr nc,.bad
    ld b,a
    ; Low-page native sample: only name and cry are reference-ready.
    ld a,d
    and a
    jr nz,.high
    ld a,e
    cp SPECIES_IDENTITY_LEGACY_COUNT + 1
    jr nz,.bad
    ld a,b
    cp 1
    ld hl,StagedChikoritaName416D
    jr z,.direct
    cp 4
    jr nz,.bad
    ld hl,StagedChikoritaCry416D
.direct
    ld de,BANK(StagedSpeciesCatalog414J)
    and a
    ret
.high
    ld c,STAGED_SPECIES_COUNT_414J
    ld hl,StagedSpeciesCatalog414J
.scan
    ld a,[hli]
    cp e
    jr nz,.skipHigh
    ld a,[hli]
    cp d
    jr z,.found
    jr .skipPointers
.skipHigh
    inc hl
.skipPointers
    push de
    ld de,12 ; six pointer words
    add hl,de
    pop de
    dec c
    jr nz,.scan
.bad
    ld hl,0
    ld de,0
    xor a
    scf
    ret
.found
    ld c,b
    ld b,0
    add hl,bc
    add hl,bc
    ld a,[hli]
    ld h,[hl]
    ld l,a
    ld de,BANK(StagedSpeciesCatalog414J)
    and a
    ret
; Prepare the existing audio engine's full parameter ABI from the staged
; reference row. DE=full identity; DE=waveform ID on success. This is
; deliberately not called from gameplay yet. Invalid -> no audio RAM writes.
LoadStagedSpeciesCryParams414J::
    call StagedSpeciesCryLocation414J
    ret c
    ld a,[hli]
    ld e,a
    ld a,[hli]
    ld d,a
    ld a,[hli]
    ld [CryPitch],a
    ld a,[hli]
    ld [CryEcho],a ; high byte of the 16-bit pitch in PlayCry_
    ld a,[hli]
    ld [CryLength],a
    ld a,[hl]
    ld [CryLength + 1],a
    and a
    ret
StagedSpeciesCatalogCodeEnd414J::
ASSERT CryEcho == CryPitch + 1
ASSERT CryLength == CryPitch + 2

; Data stays in the same bank as the typed resolver. Reference records are
; not native BaseStats, packed names, dex text, cry headers or evos tables.
; In particular no pointer to a different species' sprite is fabricated.
INCLUDE "data/species_catalog_414j.asm"
StagedSpeciesCatalogEnd414J::
ASSERT StagedSpeciesCatalogEnd414J - StagedSpeciesCatalogStart414J <= $300
