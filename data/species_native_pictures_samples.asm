; REF-416C: all staged pictures share the dedicated payload bank.
; Keep the catalog and its direct readers in $70.
StagedSnubbullFront414K:: INCBIN "pic/bmon/snubbull.pic"
StagedSnubbullFrontEnd414K::
StagedSnubbullBack414K:: INCBIN "pic/monback/snubbull.pic"
StagedSnubbullBackEnd414K::
ASSERT BANK(StagedSnubbullFront414K) == BANK(StagedSnubbullBack414K)
ASSERT StagedSnubbullFrontEnd414K - StagedSnubbullFront414K <= $310
ASSERT StagedSnubbullBackEnd414K - StagedSnubbullBack414K <= $310

StagedGranbullFront414K:: INCBIN "pic/bmon/granbull.pic"
StagedGranbullFrontEnd414K::
StagedGranbullBack414K:: INCBIN "pic/monback/granbull.pic"
StagedGranbullBackEnd414K::
ASSERT BANK(StagedGranbullFront414K) == BANK(StagedGranbullBack414K)
ASSERT StagedGranbullFrontEnd414K - StagedGranbullFront414K <= $310
ASSERT StagedGranbullBackEnd414K - StagedGranbullBack414K <= $310

StagedChikoritaFront416B:: INCBIN "pic/bmon/chikorita.pic"
StagedChikoritaFrontEnd416B::
StagedChikoritaBack416B:: INCBIN "pic/monback/chikorita.pic"
StagedChikoritaBackEnd416B::
ASSERT BANK(StagedChikoritaFront416B) == BANK(StagedChikoritaBack416B)
ASSERT StagedChikoritaFrontEnd416B - StagedChikoritaFront416B <= $310
ASSERT StagedChikoritaBackEnd416B - StagedChikoritaBack416B <= $310

ASSERT BANK(StagedSnubbullFront414K) == BANK(StagedGranbullFront414K)
ASSERT BANK(StagedSnubbullFront414K) == BANK(StagedChikoritaFront416B)
