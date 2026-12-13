; REF-414K: high-page native-format reference assets. No registration.
; Header uses legacy 28-byte field layout, but index byte is deliberately 0.
; A full DE identity is mandatory; never feed this to a legacy identity consumer.
StagedSnubbullNativeHeader414K::
    db 0 ; invalid legacy index, full identity belongs to descriptor
    db 60,80,50,30,40, NORMAL,NORMAL,190,63
    INCBIN "pic/bmon/snubbull.pic",0,1
    dw StagedSnubbullFront414K,StagedSnubbullBack414K
    db $00,$0f,$00,$00 ; 32 tutor flags
    db 4 ; fast growth
    db $20,$00,$80,$a1,$02,$08,$20 ; 55 TM/HM flags
    db BANK(StagedSnubbullFront414K)
ASSERT @ - StagedSnubbullNativeHeader414K == wMonHPicBank + 1 - wMonHeader
StagedSnubbullPalette414K::
    dw $7fff,$35dc,$3547,$0000
    dw $7fff,$62b2,$681a,$0000
ASSERT @ - StagedSnubbullPalette414K == 16
StagedSnubbullNativeDex414K::
    db "Fairy@"
    db 2,0
    dw 170
    dw StagedSnubbullDexPage1414K,StagedSnubbullDexPage2414K
StagedSnubbullDexPage1414K::
    db "In truth, it is a"
    next "cowardly Pokémon."
    next "It growls eagerly@"
StagedSnubbullDexPage2414K::
    db "in order to hide"
    next "its fear from its"
    next "opponent.@"
StagedSnubbullNativeMoves414K::
    db 1
    dw TACKLE
    db 4
    dw TAIL_WHIP
    db 13
    dw BITE
    db 19
    dw LICK
    db 26
    dw ROAR
    db 34
    dw RAGE
    db 43
    dw TAKE_DOWN
    db 0
StagedSnubbullFront414K:: INCBIN "pic/bmon/snubbull.pic"
StagedSnubbullFrontEnd414K::
StagedSnubbullBack414K:: INCBIN "pic/monback/snubbull.pic"
StagedSnubbullBackEnd414K::
ASSERT BANK(StagedSnubbullFront414K) == BANK(StagedSnubbullBack414K)
ASSERT StagedSnubbullFrontEnd414K - StagedSnubbullFront414K <= $310
ASSERT StagedSnubbullBackEnd414K - StagedSnubbullBack414K <= $310

StagedGranbullNativeHeader414K::
    db 0 ; invalid legacy index, full identity belongs to descriptor
    db 90,120,75,45,60, NORMAL,NORMAL,75,178
    INCBIN "pic/bmon/granbull.pic",0,1
    dw StagedGranbullFront414K,StagedGranbullBack414K
    db $00,$0f,$00,$00 ; 32 tutor flags
    db 4 ; fast growth
    db $20,$40,$80,$a1,$02,$08,$20 ; 55 TM/HM flags
    db BANK(StagedGranbullFront414K)
ASSERT @ - StagedGranbullNativeHeader414K == wMonHPicBank + 1 - wMonHeader
StagedGranbullPalette414K::
    dw $7fff,$5997,$448f,$0000
    dw $7fff,$4293,$318e,$0000
ASSERT @ - StagedGranbullPalette414K == 16
StagedGranbullNativeDex414K::
    db "Fairy@"
    db 4,7
    dw 1070
    dw StagedGranbullDexPage1414K,StagedGranbullDexPage2414K
StagedGranbullDexPage1414K::
    db "It can make most"
    next "any Pokémon run"
    next "away simply by@"
StagedGranbullDexPage2414K::
    db "opening its mouth"
    next "wide to reveal its"
    next "big fangs.@"
StagedGranbullNativeMoves414K::
    db 1
    dw TACKLE
    db 4
    dw TAIL_WHIP
    db 13
    dw BITE
    db 19
    dw LICK
    db 28
    dw ROAR
    db 38
    dw RAGE
    db 51
    dw TAKE_DOWN
    db 0
StagedGranbullFront414K:: INCBIN "pic/bmon/granbull.pic"
StagedGranbullFrontEnd414K::
StagedGranbullBack414K:: INCBIN "pic/monback/granbull.pic"
StagedGranbullBackEnd414K::
ASSERT BANK(StagedGranbullFront414K) == BANK(StagedGranbullBack414K)
ASSERT StagedGranbullFrontEnd414K - StagedGranbullFront414K <= $310
ASSERT StagedGranbullBackEnd414K - StagedGranbullBack414K <= $310
