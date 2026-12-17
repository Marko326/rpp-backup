; REF-414K/416B: staged low/high-page native-format assets. No registration.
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

; REF-416B: first low-page native record, planned full identity 209.
; Stats/type/growth and images from supplied Polished Crystal. Dex text is
; explicitly provisional; name/cry in 416D reference catalog, no gameplay registration.
StagedChikoritaNativeHeader416B::
    db 0 ; invalid legacy index, full identity belongs to descriptor
    db 45,49,65,45,65, GRASS,GRASS,45,64
    INCBIN "pic/bmon/chikorita.pic",0,1
    dw StagedChikoritaFront416B,StagedChikoritaBack416B
    db 0,0,0,0 ; tutor flags pending
    db 3 ; medium slow
    db $a4,$82,$32,$80,$03,$08,$46 ; mapped TM/HM flags
    db BANK(StagedChikoritaFront416B)
ASSERT @ - StagedChikoritaNativeHeader416B == wMonHPicBank + 1 - wMonHeader
StagedChikoritaPalette416B::
    dw $7fff,$32f5,$0283,$0000
    dw $7fff,$32fd,$01da,$0000
ASSERT @ - StagedChikoritaPalette416B == 16
StagedChikoritaNativeDex416B::
    db "Leaf@"
    db 2,11
    dw 141
    dw StagedChikoritaDexPending416B,StagedChikoritaDexPending416B
StagedChikoritaDexPending416B::
    db "Data pending.@"
StagedChikoritaNativeMoves416B::
    db 1
    dw TACKLE
    db 1
    dw GROWL
    db 6
    dw RAZOR_LEAF
    db 9
    dw POISONPOWDER
    db 17
    dw REFLECT
    db 17
    dw LIGHT_SCREEN
    db 34
    dw BODY_SLAM
    db 45
    dw SOLARBEAM
    db 0
