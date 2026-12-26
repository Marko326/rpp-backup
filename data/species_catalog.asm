; REF-414J: real Crystal reference facts for the first high-page family.
; Source: pret/pokecrystal data/pokemon/{base_stats,evos_attacks,cries,dex_entries}.
; This bank-local catalog is read-only. Neither entry is playable yet.
DEF STAGED_SNUBBULL_414J EQU $101
DEF STAGED_GRANBULL_414J EQU $102
StagedSpeciesCatalog414J::
    dw STAGED_SNUBBULL_414J
    dw StagedSnubbullBase414J,StagedSnubbullName414J,StagedSnubbullDex414J
    dw StagedSnubbullEvo414J,StagedSnubbullCry414J,StagedSnubbullMoves414J
    dw STAGED_GRANBULL_414J
    dw StagedGranbullBase414J,StagedGranbullName414J,StagedGranbullDex414J
    dw StagedGranbullEvo414J,StagedGranbullCry414J,StagedGranbullMoves414J
ASSERT @ - StagedSpeciesCatalog414J == STAGED_SPECIES_COUNT_414J * 14

; Stats: HP/Atk/Def/Speed/SpAtk/SpDef, type1/type2 (Crystal NORMAL),
; catch/experience, female percentage, hatch cycles, growth category
; (4=fast in Gen II). 13 bytes. Do not memcpy to the RPP mon header.
StagedSnubbullBase414J::
    db 60,80,50,30,40,40, NORMAL,NORMAL,190,63,75,20,4
ASSERT @ - StagedSnubbullBase414J == 13
StagedGranbullBase414J::
    db 90,120,75,45,60,60, NORMAL,NORMAL,75,178,75,20,4
ASSERT @ - StagedGranbullBase414J == 13
; Plain main-charmap, not the packed legacy names table.
SETCHARMAP main
StagedSnubbullName414J:: db "Snubbull@"
StagedGranbullName414J:: db "Granbull@"
; Dex facts: official national number, height (feet/inches decimal encoding
; as in Crystal), weight (tenths of a pound). Not the project's dense index.
StagedSnubbullDex414J:: dw 209,200,170
StagedGranbullDex414J:: dw 210,407,1070
; Evolution: level, full 16-bit RPP target. Zero level+target = no evolution.
StagedSnubbullEvo414J::
    db 23
    dw STAGED_GRANBULL_414J
StagedGranbullEvo414J::
    db 0
    dw 0
; Original Crystal cry parameters: waveform ID, signed 16-bit pitch,
; 16-bit length. No truncation to the legacy RPP pitch byte or override.
StagedSnubbullCry414J:: dw $42,274,232
StagedGranbullCry414J:: dw $42,0,384
; Learnset: level, original Gen II move ID, full RPP move ID (0 = unsupported
; / not yet mapped). Explicit raw ID avoids silently aliasing RPP's $b8
; (OUTRAGE) when Crystal's $b8 means SCARY_FACE. No native learnset producer.
StagedSnubbullMoves414J::
    db 1,$21
    dw TACKLE
    db 1,$b8
    dw 0
    db 4,$27
    dw TAIL_WHIP
    db 8,$cc
    dw 0
    db 13,$2c
    dw BITE
    db 19,$7a
    dw LICK
    db 26,$2e
    dw ROAR
    db 34,$63
    dw RAGE
    db 43,$24
    dw TAKE_DOWN
    db 0
StagedGranbullMoves414J::
    db 1,$21
    dw TACKLE
    db 1,$b8
    dw 0
    db 4,$27
    dw TAIL_WHIP
    db 8,$cc
    dw 0
    db 13,$2c
    dw BITE
    db 19,$7a
    dw LICK
    db 28,$2e
    dw ROAR
    db 38,$63
    dw RAGE
    db 51,$24
    dw TAKE_DOWN
    db 0
ASSERT @ - StagedGranbullMoves414J == 9 * 4 + 1
ASSERT StagedGranbullMoves414J - StagedSnubbullMoves414J == 9 * 4 + 1
ASSERT BANK(StagedSpeciesCatalog414J) == $70

; REF-416D: Polished Crystal Chikorita cry, matched to RPP Cry_31.
StagedChikoritaName416D:: db "Chikorita@"
StagedChikoritaCry416D:: dw $31,$fff0,$00b0
