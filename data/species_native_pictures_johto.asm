; REF-416O: version-specific Johto front art and shared back art in BANK $72.
SECTION "Johto Native Pictures 416O $72", ROMX, BANK[$72]
StagedJohtoNativePicturesBank72Start416O::
StagedBayleefFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/bayleef.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/bayleef.pic"
ENDC
StagedBayleefFrontEnd416O::
StagedBayleefBack416O::
	INCBIN "pic/monback/bayleef.pic"
StagedBayleefBackEnd416O::
ASSERT BANK(StagedBayleefFront416O) == BANK(StagedBayleefBack416O)
ASSERT StagedBayleefFrontEnd416O - StagedBayleefFront416O <= $310
ASSERT StagedBayleefBackEnd416O - StagedBayleefBack416O <= $310
StagedMeganiumFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/meganium.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/meganium_silver.pic"
ENDC
StagedMeganiumFrontEnd416O::
StagedMeganiumBack416O::
	INCBIN "pic/monback/meganium.pic"
StagedMeganiumBackEnd416O::
ASSERT BANK(StagedMeganiumFront416O) == BANK(StagedMeganiumBack416O)
ASSERT StagedMeganiumFrontEnd416O - StagedMeganiumFront416O <= $310
ASSERT StagedMeganiumBackEnd416O - StagedMeganiumBack416O <= $310
StagedCyndaquilFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/cyndaquil.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/cyndaquil_silver.pic"
ENDC
StagedCyndaquilFrontEnd416O::
StagedCyndaquilBack416O::
	INCBIN "pic/monback/cyndaquil.pic"
StagedCyndaquilBackEnd416O::
ASSERT BANK(StagedCyndaquilFront416O) == BANK(StagedCyndaquilBack416O)
ASSERT StagedCyndaquilFrontEnd416O - StagedCyndaquilFront416O <= $310
ASSERT StagedCyndaquilBackEnd416O - StagedCyndaquilBack416O <= $310
StagedQuilavaFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/quilava.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/quilava_silver.pic"
ENDC
StagedQuilavaFrontEnd416O::
StagedQuilavaBack416O::
	INCBIN "pic/monback/quilava.pic"
StagedQuilavaBackEnd416O::
ASSERT BANK(StagedQuilavaFront416O) == BANK(StagedQuilavaBack416O)
ASSERT StagedQuilavaFrontEnd416O - StagedQuilavaFront416O <= $310
ASSERT StagedQuilavaBackEnd416O - StagedQuilavaBack416O <= $310
StagedTyphlosionFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/typhlosion.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/typhlosion_silver.pic"
ENDC
StagedTyphlosionFrontEnd416O::
StagedTyphlosionBack416O::
	INCBIN "pic/monback/typhlosion.pic"
StagedTyphlosionBackEnd416O::
ASSERT BANK(StagedTyphlosionFront416O) == BANK(StagedTyphlosionBack416O)
ASSERT StagedTyphlosionFrontEnd416O - StagedTyphlosionFront416O <= $310
ASSERT StagedTyphlosionBackEnd416O - StagedTyphlosionBack416O <= $310
StagedTotodileFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/totodile.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/totodile_silver.pic"
ENDC
StagedTotodileFrontEnd416O::
StagedTotodileBack416O::
	INCBIN "pic/monback/totodile.pic"
StagedTotodileBackEnd416O::
ASSERT BANK(StagedTotodileFront416O) == BANK(StagedTotodileBack416O)
ASSERT StagedTotodileFrontEnd416O - StagedTotodileFront416O <= $310
ASSERT StagedTotodileBackEnd416O - StagedTotodileBack416O <= $310
StagedCroconawFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/croconaw.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/croconaw_silver.pic"
ENDC
StagedCroconawFrontEnd416O::
StagedCroconawBack416O::
	INCBIN "pic/monback/croconaw.pic"
StagedCroconawBackEnd416O::
ASSERT BANK(StagedCroconawFront416O) == BANK(StagedCroconawBack416O)
ASSERT StagedCroconawFrontEnd416O - StagedCroconawFront416O <= $310
ASSERT StagedCroconawBackEnd416O - StagedCroconawBack416O <= $310
StagedFeraligatrFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/feraligatr.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/feraligatr_silver.pic"
ENDC
StagedFeraligatrFrontEnd416O::
StagedFeraligatrBack416O::
	INCBIN "pic/monback/feraligatr.pic"
StagedFeraligatrBackEnd416O::
ASSERT BANK(StagedFeraligatrFront416O) == BANK(StagedFeraligatrBack416O)
ASSERT StagedFeraligatrFrontEnd416O - StagedFeraligatrFront416O <= $310
ASSERT StagedFeraligatrBackEnd416O - StagedFeraligatrBack416O <= $310
StagedSentretFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/sentret.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/sentret_silver.pic"
ENDC
StagedSentretFrontEnd416O::
StagedSentretBack416O::
	INCBIN "pic/monback/sentret.pic"
StagedSentretBackEnd416O::
ASSERT BANK(StagedSentretFront416O) == BANK(StagedSentretBack416O)
ASSERT StagedSentretFrontEnd416O - StagedSentretFront416O <= $310
ASSERT StagedSentretBackEnd416O - StagedSentretBack416O <= $310
StagedFurretFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/furret.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/furret_silver.pic"
ENDC
StagedFurretFrontEnd416O::
StagedFurretBack416O::
	INCBIN "pic/monback/furret.pic"
StagedFurretBackEnd416O::
ASSERT BANK(StagedFurretFront416O) == BANK(StagedFurretBack416O)
ASSERT StagedFurretFrontEnd416O - StagedFurretFront416O <= $310
ASSERT StagedFurretBackEnd416O - StagedFurretBack416O <= $310
StagedHoothootFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/hoothoot.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/hoothoot_silver.pic"
ENDC
StagedHoothootFrontEnd416O::
StagedHoothootBack416O::
	INCBIN "pic/monback/hoothoot.pic"
StagedHoothootBackEnd416O::
ASSERT BANK(StagedHoothootFront416O) == BANK(StagedHoothootBack416O)
ASSERT StagedHoothootFrontEnd416O - StagedHoothootFront416O <= $310
ASSERT StagedHoothootBackEnd416O - StagedHoothootBack416O <= $310
StagedNoctowlFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/noctowl.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/noctowl_silver.pic"
ENDC
StagedNoctowlFrontEnd416O::
StagedNoctowlBack416O::
	INCBIN "pic/monback/noctowl.pic"
StagedNoctowlBackEnd416O::
ASSERT BANK(StagedNoctowlFront416O) == BANK(StagedNoctowlBack416O)
ASSERT StagedNoctowlFrontEnd416O - StagedNoctowlFront416O <= $310
ASSERT StagedNoctowlBackEnd416O - StagedNoctowlBack416O <= $310
StagedLedybaFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/ledyba.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/ledyba_silver.pic"
ENDC
StagedLedybaFrontEnd416O::
StagedLedybaBack416O::
	INCBIN "pic/monback/ledyba.pic"
StagedLedybaBackEnd416O::
ASSERT BANK(StagedLedybaFront416O) == BANK(StagedLedybaBack416O)
ASSERT StagedLedybaFrontEnd416O - StagedLedybaFront416O <= $310
ASSERT StagedLedybaBackEnd416O - StagedLedybaBack416O <= $310
StagedLedianFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/ledian.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/ledian_silver.pic"
ENDC
StagedLedianFrontEnd416O::
StagedLedianBack416O::
	INCBIN "pic/monback/ledian.pic"
StagedLedianBackEnd416O::
ASSERT BANK(StagedLedianFront416O) == BANK(StagedLedianBack416O)
ASSERT StagedLedianFrontEnd416O - StagedLedianFront416O <= $310
ASSERT StagedLedianBackEnd416O - StagedLedianBack416O <= $310
StagedSpinarakFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/spinarak.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/spinarak.pic"
ENDC
StagedSpinarakFrontEnd416O::
StagedSpinarakBack416O::
	INCBIN "pic/monback/spinarak.pic"
StagedSpinarakBackEnd416O::
ASSERT BANK(StagedSpinarakFront416O) == BANK(StagedSpinarakBack416O)
ASSERT StagedSpinarakFrontEnd416O - StagedSpinarakFront416O <= $310
ASSERT StagedSpinarakBackEnd416O - StagedSpinarakBack416O <= $310
StagedAriadosFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/ariados.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/ariados.pic"
ENDC
StagedAriadosFrontEnd416O::
StagedAriadosBack416O::
	INCBIN "pic/monback/ariados.pic"
StagedAriadosBackEnd416O::
ASSERT BANK(StagedAriadosFront416O) == BANK(StagedAriadosBack416O)
ASSERT StagedAriadosFrontEnd416O - StagedAriadosFront416O <= $310
ASSERT StagedAriadosBackEnd416O - StagedAriadosBack416O <= $310
StagedNatuFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/natu.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/natu_silver.pic"
ENDC
StagedNatuFrontEnd416O::
StagedNatuBack416O::
	INCBIN "pic/monback/natu.pic"
StagedNatuBackEnd416O::
ASSERT BANK(StagedNatuFront416O) == BANK(StagedNatuBack416O)
ASSERT StagedNatuFrontEnd416O - StagedNatuFront416O <= $310
ASSERT StagedNatuBackEnd416O - StagedNatuBack416O <= $310
StagedXatuFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/xatu.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/xatu_silver.pic"
ENDC
StagedXatuFrontEnd416O::
StagedXatuBack416O::
	INCBIN "pic/monback/xatu.pic"
StagedXatuBackEnd416O::
ASSERT BANK(StagedXatuFront416O) == BANK(StagedXatuBack416O)
ASSERT StagedXatuFrontEnd416O - StagedXatuFront416O <= $310
ASSERT StagedXatuBackEnd416O - StagedXatuBack416O <= $310
StagedMareepFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/mareep.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/mareep_silver.pic"
ENDC
StagedMareepFrontEnd416O::
StagedMareepBack416O::
	INCBIN "pic/monback/mareep.pic"
StagedMareepBackEnd416O::
ASSERT BANK(StagedMareepFront416O) == BANK(StagedMareepBack416O)
ASSERT StagedMareepFrontEnd416O - StagedMareepFront416O <= $310
ASSERT StagedMareepBackEnd416O - StagedMareepBack416O <= $310
StagedFlaaffyFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/flaaffy.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/flaaffy_silver.pic"
ENDC
StagedFlaaffyFrontEnd416O::
StagedFlaaffyBack416O::
	INCBIN "pic/monback/flaaffy.pic"
StagedFlaaffyBackEnd416O::
ASSERT BANK(StagedFlaaffyFront416O) == BANK(StagedFlaaffyBack416O)
ASSERT StagedFlaaffyFrontEnd416O - StagedFlaaffyFront416O <= $310
ASSERT StagedFlaaffyBackEnd416O - StagedFlaaffyBack416O <= $310
StagedAmpharosFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/ampharos.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/ampharos_silver.pic"
ENDC
StagedAmpharosFrontEnd416O::
StagedAmpharosBack416O::
	INCBIN "pic/monback/ampharos.pic"
StagedAmpharosBackEnd416O::
ASSERT BANK(StagedAmpharosFront416O) == BANK(StagedAmpharosBack416O)
ASSERT StagedAmpharosFrontEnd416O - StagedAmpharosFront416O <= $310
ASSERT StagedAmpharosBackEnd416O - StagedAmpharosBack416O <= $310
StagedMarillFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/marill.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/marill_silver.pic"
ENDC
StagedMarillFrontEnd416O::
StagedMarillBack416O::
	INCBIN "pic/monback/marill.pic"
StagedMarillBackEnd416O::
ASSERT BANK(StagedMarillFront416O) == BANK(StagedMarillBack416O)
ASSERT StagedMarillFrontEnd416O - StagedMarillFront416O <= $310
ASSERT StagedMarillBackEnd416O - StagedMarillBack416O <= $310
StagedAzumarillFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/azumarill.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/azumarill_silver.pic"
ENDC
StagedAzumarillFrontEnd416O::
StagedAzumarillBack416O::
	INCBIN "pic/monback/azumarill.pic"
StagedAzumarillBackEnd416O::
ASSERT BANK(StagedAzumarillFront416O) == BANK(StagedAzumarillBack416O)
ASSERT StagedAzumarillFrontEnd416O - StagedAzumarillFront416O <= $310
ASSERT StagedAzumarillBackEnd416O - StagedAzumarillBack416O <= $310
StagedJohtoNativePicturesBank72End416O::
ASSERT StagedJohtoNativePicturesBank72End416O <= $8000
; REF-416O: version-specific Johto front art and shared back art in BANK $74.
SECTION "Johto Native Pictures 416O $74", ROMX, BANK[$74]
StagedJohtoNativePicturesBank74Start416O::
StagedSudowoodoFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/sudowoodo.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/sudowoodo_silver.pic"
ENDC
StagedSudowoodoFrontEnd416O::
StagedSudowoodoBack416O::
	INCBIN "pic/monback/sudowoodo.pic"
StagedSudowoodoBackEnd416O::
ASSERT BANK(StagedSudowoodoFront416O) == BANK(StagedSudowoodoBack416O)
ASSERT StagedSudowoodoFrontEnd416O - StagedSudowoodoFront416O <= $310
ASSERT StagedSudowoodoBackEnd416O - StagedSudowoodoBack416O <= $310
StagedHoppipFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/hoppip.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/hoppip_silver.pic"
ENDC
StagedHoppipFrontEnd416O::
StagedHoppipBack416O::
	INCBIN "pic/monback/hoppip.pic"
StagedHoppipBackEnd416O::
ASSERT BANK(StagedHoppipFront416O) == BANK(StagedHoppipBack416O)
ASSERT StagedHoppipFrontEnd416O - StagedHoppipFront416O <= $310
ASSERT StagedHoppipBackEnd416O - StagedHoppipBack416O <= $310
StagedSkiploomFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/skiploom.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/skiploom_silver.pic"
ENDC
StagedSkiploomFrontEnd416O::
StagedSkiploomBack416O::
	INCBIN "pic/monback/skiploom.pic"
StagedSkiploomBackEnd416O::
ASSERT BANK(StagedSkiploomFront416O) == BANK(StagedSkiploomBack416O)
ASSERT StagedSkiploomFrontEnd416O - StagedSkiploomFront416O <= $310
ASSERT StagedSkiploomBackEnd416O - StagedSkiploomBack416O <= $310
StagedJumpluffFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/jumpluff.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/jumpluff_silver.pic"
ENDC
StagedJumpluffFrontEnd416O::
StagedJumpluffBack416O::
	INCBIN "pic/monback/jumpluff.pic"
StagedJumpluffBackEnd416O::
ASSERT BANK(StagedJumpluffFront416O) == BANK(StagedJumpluffBack416O)
ASSERT StagedJumpluffFrontEnd416O - StagedJumpluffFront416O <= $310
ASSERT StagedJumpluffBackEnd416O - StagedJumpluffBack416O <= $310
StagedAipomFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/aipom.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/aipom_silver.pic"
ENDC
StagedAipomFrontEnd416O::
StagedAipomBack416O::
	INCBIN "pic/monback/aipom.pic"
StagedAipomBackEnd416O::
ASSERT BANK(StagedAipomFront416O) == BANK(StagedAipomBack416O)
ASSERT StagedAipomFrontEnd416O - StagedAipomFront416O <= $310
ASSERT StagedAipomBackEnd416O - StagedAipomBack416O <= $310
StagedSunkernFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/sunkern.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/sunkern_silver.pic"
ENDC
StagedSunkernFrontEnd416O::
StagedSunkernBack416O::
	INCBIN "pic/monback/sunkern.pic"
StagedSunkernBackEnd416O::
ASSERT BANK(StagedSunkernFront416O) == BANK(StagedSunkernBack416O)
ASSERT StagedSunkernFrontEnd416O - StagedSunkernFront416O <= $310
ASSERT StagedSunkernBackEnd416O - StagedSunkernBack416O <= $310
StagedSunfloraFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/sunflora.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/sunflora_silver.pic"
ENDC
StagedSunfloraFrontEnd416O::
StagedSunfloraBack416O::
	INCBIN "pic/monback/sunflora.pic"
StagedSunfloraBackEnd416O::
ASSERT BANK(StagedSunfloraFront416O) == BANK(StagedSunfloraBack416O)
ASSERT StagedSunfloraFrontEnd416O - StagedSunfloraFront416O <= $310
ASSERT StagedSunfloraBackEnd416O - StagedSunfloraBack416O <= $310
StagedYanmaFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/yanma.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/yanma_silver.pic"
ENDC
StagedYanmaFrontEnd416O::
StagedYanmaBack416O::
	INCBIN "pic/monback/yanma.pic"
StagedYanmaBackEnd416O::
ASSERT BANK(StagedYanmaFront416O) == BANK(StagedYanmaBack416O)
ASSERT StagedYanmaFrontEnd416O - StagedYanmaFront416O <= $310
ASSERT StagedYanmaBackEnd416O - StagedYanmaBack416O <= $310
StagedWooperFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/wooper.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/wooper_silver.pic"
ENDC
StagedWooperFrontEnd416O::
StagedWooperBack416O::
	INCBIN "pic/monback/wooper.pic"
StagedWooperBackEnd416O::
ASSERT BANK(StagedWooperFront416O) == BANK(StagedWooperBack416O)
ASSERT StagedWooperFrontEnd416O - StagedWooperFront416O <= $310
ASSERT StagedWooperBackEnd416O - StagedWooperBack416O <= $310
StagedQuagsireFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/quagsire.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/quagsire_silver.pic"
ENDC
StagedQuagsireFrontEnd416O::
StagedQuagsireBack416O::
	INCBIN "pic/monback/quagsire.pic"
StagedQuagsireBackEnd416O::
ASSERT BANK(StagedQuagsireFront416O) == BANK(StagedQuagsireBack416O)
ASSERT StagedQuagsireFrontEnd416O - StagedQuagsireFront416O <= $310
ASSERT StagedQuagsireBackEnd416O - StagedQuagsireBack416O <= $310
StagedUnownFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/unown.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/unown.pic"
ENDC
StagedUnownFrontEnd416O::
StagedUnownBack416O::
	INCBIN "pic/monback/unown.pic"
StagedUnownBackEnd416O::
ASSERT BANK(StagedUnownFront416O) == BANK(StagedUnownBack416O)
ASSERT StagedUnownFrontEnd416O - StagedUnownFront416O <= $310
ASSERT StagedUnownBackEnd416O - StagedUnownBack416O <= $310
StagedWobbuffetFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/wobbuffet.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/wobbuffet_silver.pic"
ENDC
StagedWobbuffetFrontEnd416O::
StagedWobbuffetBack416O::
	INCBIN "pic/monback/wobbuffet.pic"
StagedWobbuffetBackEnd416O::
ASSERT BANK(StagedWobbuffetFront416O) == BANK(StagedWobbuffetBack416O)
ASSERT StagedWobbuffetFrontEnd416O - StagedWobbuffetFront416O <= $310
ASSERT StagedWobbuffetBackEnd416O - StagedWobbuffetBack416O <= $310
StagedGirafarigFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/girafarig.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/girafarig_silver.pic"
ENDC
StagedGirafarigFrontEnd416O::
StagedGirafarigBack416O::
	INCBIN "pic/monback/girafarig.pic"
StagedGirafarigBackEnd416O::
ASSERT BANK(StagedGirafarigFront416O) == BANK(StagedGirafarigBack416O)
ASSERT StagedGirafarigFrontEnd416O - StagedGirafarigFront416O <= $310
ASSERT StagedGirafarigBackEnd416O - StagedGirafarigBack416O <= $310
StagedPinecoFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/pineco.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/pineco_silver.pic"
ENDC
StagedPinecoFrontEnd416O::
StagedPinecoBack416O::
	INCBIN "pic/monback/pineco.pic"
StagedPinecoBackEnd416O::
ASSERT BANK(StagedPinecoFront416O) == BANK(StagedPinecoBack416O)
ASSERT StagedPinecoFrontEnd416O - StagedPinecoFront416O <= $310
ASSERT StagedPinecoBackEnd416O - StagedPinecoBack416O <= $310
StagedForretressFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/forretress.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/forretress_silver.pic"
ENDC
StagedForretressFrontEnd416O::
StagedForretressBack416O::
	INCBIN "pic/monback/forretress.pic"
StagedForretressBackEnd416O::
ASSERT BANK(StagedForretressFront416O) == BANK(StagedForretressBack416O)
ASSERT StagedForretressFrontEnd416O - StagedForretressFront416O <= $310
ASSERT StagedForretressBackEnd416O - StagedForretressBack416O <= $310
StagedDunsparceFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/dunsparce.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/dunsparce_silver.pic"
ENDC
StagedDunsparceFrontEnd416O::
StagedDunsparceBack416O::
	INCBIN "pic/monback/dunsparce.pic"
StagedDunsparceBackEnd416O::
ASSERT BANK(StagedDunsparceFront416O) == BANK(StagedDunsparceBack416O)
ASSERT StagedDunsparceFrontEnd416O - StagedDunsparceFront416O <= $310
ASSERT StagedDunsparceBackEnd416O - StagedDunsparceBack416O <= $310
StagedGligarFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/gligar.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/gligar_silver.pic"
ENDC
StagedGligarFrontEnd416O::
StagedGligarBack416O::
	INCBIN "pic/monback/gligar.pic"
StagedGligarBackEnd416O::
ASSERT BANK(StagedGligarFront416O) == BANK(StagedGligarBack416O)
ASSERT StagedGligarFrontEnd416O - StagedGligarFront416O <= $310
ASSERT StagedGligarBackEnd416O - StagedGligarBack416O <= $310
StagedQwilfishFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/qwilfish.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/qwilfish_silver.pic"
ENDC
StagedQwilfishFrontEnd416O::
StagedQwilfishBack416O::
	INCBIN "pic/monback/qwilfish.pic"
StagedQwilfishBackEnd416O::
ASSERT BANK(StagedQwilfishFront416O) == BANK(StagedQwilfishBack416O)
ASSERT StagedQwilfishFrontEnd416O - StagedQwilfishFront416O <= $310
ASSERT StagedQwilfishBackEnd416O - StagedQwilfishBack416O <= $310
StagedShuckleFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/shuckle.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/shuckle_silver.pic"
ENDC
StagedShuckleFrontEnd416O::
StagedShuckleBack416O::
	INCBIN "pic/monback/shuckle.pic"
StagedShuckleBackEnd416O::
ASSERT BANK(StagedShuckleFront416O) == BANK(StagedShuckleBack416O)
ASSERT StagedShuckleFrontEnd416O - StagedShuckleFront416O <= $310
ASSERT StagedShuckleBackEnd416O - StagedShuckleBack416O <= $310
StagedTeddiursaFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/teddiursa.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/teddiursa_silver.pic"
ENDC
StagedTeddiursaFrontEnd416O::
StagedTeddiursaBack416O::
	INCBIN "pic/monback/teddiursa.pic"
StagedTeddiursaBackEnd416O::
ASSERT BANK(StagedTeddiursaFront416O) == BANK(StagedTeddiursaBack416O)
ASSERT StagedTeddiursaFrontEnd416O - StagedTeddiursaFront416O <= $310
ASSERT StagedTeddiursaBackEnd416O - StagedTeddiursaBack416O <= $310
StagedUrsaringFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/ursaring.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/ursaring_silver.pic"
ENDC
StagedUrsaringFrontEnd416O::
StagedUrsaringBack416O::
	INCBIN "pic/monback/ursaring.pic"
StagedUrsaringBackEnd416O::
ASSERT BANK(StagedUrsaringFront416O) == BANK(StagedUrsaringBack416O)
ASSERT StagedUrsaringFrontEnd416O - StagedUrsaringFront416O <= $310
ASSERT StagedUrsaringBackEnd416O - StagedUrsaringBack416O <= $310
StagedSwinubFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/swinub.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/swinub.pic"
ENDC
StagedSwinubFrontEnd416O::
StagedSwinubBack416O::
	INCBIN "pic/monback/swinub.pic"
StagedSwinubBackEnd416O::
ASSERT BANK(StagedSwinubFront416O) == BANK(StagedSwinubBack416O)
ASSERT StagedSwinubFrontEnd416O - StagedSwinubFront416O <= $310
ASSERT StagedSwinubBackEnd416O - StagedSwinubBack416O <= $310
StagedPiloswineFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/piloswine.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/piloswine_silver.pic"
ENDC
StagedPiloswineFrontEnd416O::
StagedPiloswineBack416O::
	INCBIN "pic/monback/piloswine.pic"
StagedPiloswineBackEnd416O::
ASSERT BANK(StagedPiloswineFront416O) == BANK(StagedPiloswineBack416O)
ASSERT StagedPiloswineFrontEnd416O - StagedPiloswineFront416O <= $310
ASSERT StagedPiloswineBackEnd416O - StagedPiloswineBack416O <= $310
StagedCorsolaFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/corsola.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/corsola_silver.pic"
ENDC
StagedCorsolaFrontEnd416O::
StagedCorsolaBack416O::
	INCBIN "pic/monback/corsola.pic"
StagedCorsolaBackEnd416O::
ASSERT BANK(StagedCorsolaFront416O) == BANK(StagedCorsolaBack416O)
ASSERT StagedCorsolaFrontEnd416O - StagedCorsolaFront416O <= $310
ASSERT StagedCorsolaBackEnd416O - StagedCorsolaBack416O <= $310
StagedRemoraidFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/remoraid.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/remoraid_silver.pic"
ENDC
StagedRemoraidFrontEnd416O::
StagedRemoraidBack416O::
	INCBIN "pic/monback/remoraid.pic"
StagedRemoraidBackEnd416O::
ASSERT BANK(StagedRemoraidFront416O) == BANK(StagedRemoraidBack416O)
ASSERT StagedRemoraidFrontEnd416O - StagedRemoraidFront416O <= $310
ASSERT StagedRemoraidBackEnd416O - StagedRemoraidBack416O <= $310
StagedOctilleryFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/octillery.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/octillery_silver.pic"
ENDC
StagedOctilleryFrontEnd416O::
StagedOctilleryBack416O::
	INCBIN "pic/monback/octillery.pic"
StagedOctilleryBackEnd416O::
ASSERT BANK(StagedOctilleryFront416O) == BANK(StagedOctilleryBack416O)
ASSERT StagedOctilleryFrontEnd416O - StagedOctilleryFront416O <= $310
ASSERT StagedOctilleryBackEnd416O - StagedOctilleryBack416O <= $310
StagedDelibirdFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/delibird.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/delibird_silver.pic"
ENDC
StagedDelibirdFrontEnd416O::
StagedDelibirdBack416O::
	INCBIN "pic/monback/delibird.pic"
StagedDelibirdBackEnd416O::
ASSERT BANK(StagedDelibirdFront416O) == BANK(StagedDelibirdBack416O)
ASSERT StagedDelibirdFrontEnd416O - StagedDelibirdFront416O <= $310
ASSERT StagedDelibirdBackEnd416O - StagedDelibirdBack416O <= $310
StagedMantineFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/mantine.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/mantine_silver.pic"
ENDC
StagedMantineFrontEnd416O::
StagedMantineBack416O::
	INCBIN "pic/monback/mantine.pic"
StagedMantineBackEnd416O::
ASSERT BANK(StagedMantineFront416O) == BANK(StagedMantineBack416O)
ASSERT StagedMantineFrontEnd416O - StagedMantineFront416O <= $310
ASSERT StagedMantineBackEnd416O - StagedMantineBack416O <= $310
StagedPhanpyFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/phanpy.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/phanpy_silver.pic"
ENDC
StagedPhanpyFrontEnd416O::
StagedPhanpyBack416O::
	INCBIN "pic/monback/phanpy.pic"
StagedPhanpyBackEnd416O::
ASSERT BANK(StagedPhanpyFront416O) == BANK(StagedPhanpyBack416O)
ASSERT StagedPhanpyFrontEnd416O - StagedPhanpyFront416O <= $310
ASSERT StagedPhanpyBackEnd416O - StagedPhanpyBack416O <= $310
StagedJohtoNativePicturesBank74End416O::
ASSERT StagedJohtoNativePicturesBank74End416O <= $8000
; REF-416O: version-specific Johto front art and shared back art in BANK $75.
SECTION "Johto Native Pictures 416O $75", ROMX, BANK[$75]
StagedJohtoNativePicturesBank75Start416O::
StagedChikoritaFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/chikorita_gold.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/chikorita_silver.pic"
ENDC
StagedChikoritaFrontEnd416O::
StagedChikoritaBack416O::
	INCBIN "pic/monback/chikorita_gold.pic"
StagedChikoritaBackEnd416O::
ASSERT BANK(StagedChikoritaFront416O) == BANK(StagedChikoritaBack416O)
ASSERT StagedChikoritaFrontEnd416O - StagedChikoritaFront416O <= $310
ASSERT StagedChikoritaBackEnd416O - StagedChikoritaBack416O <= $310
StagedSnubbullFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/snubbull_gold.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/snubbull_silver.pic"
ENDC
StagedSnubbullFrontEnd416O::
StagedSnubbullBack416O::
	INCBIN "pic/monback/snubbull_gold.pic"
StagedSnubbullBackEnd416O::
ASSERT BANK(StagedSnubbullFront416O) == BANK(StagedSnubbullBack416O)
ASSERT StagedSnubbullFrontEnd416O - StagedSnubbullFront416O <= $310
ASSERT StagedSnubbullBackEnd416O - StagedSnubbullBack416O <= $310
StagedGranbullFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/granbull_gold.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/granbull_silver.pic"
ENDC
StagedGranbullFrontEnd416O::
StagedGranbullBack416O::
	INCBIN "pic/monback/granbull_gold.pic"
StagedGranbullBackEnd416O::
ASSERT BANK(StagedGranbullFront416O) == BANK(StagedGranbullBack416O)
ASSERT StagedGranbullFrontEnd416O - StagedGranbullFront416O <= $310
ASSERT StagedGranbullBackEnd416O - StagedGranbullBack416O <= $310
StagedDonphanFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/donphan.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/donphan_silver.pic"
ENDC
StagedDonphanFrontEnd416O::
StagedDonphanBack416O::
	INCBIN "pic/monback/donphan.pic"
StagedDonphanBackEnd416O::
ASSERT BANK(StagedDonphanFront416O) == BANK(StagedDonphanBack416O)
ASSERT StagedDonphanFrontEnd416O - StagedDonphanFront416O <= $310
ASSERT StagedDonphanBackEnd416O - StagedDonphanBack416O <= $310
StagedStantlerFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/stantler.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/stantler_silver.pic"
ENDC
StagedStantlerFrontEnd416O::
StagedStantlerBack416O::
	INCBIN "pic/monback/stantler.pic"
StagedStantlerBackEnd416O::
ASSERT BANK(StagedStantlerFront416O) == BANK(StagedStantlerBack416O)
ASSERT StagedStantlerFrontEnd416O - StagedStantlerFront416O <= $310
ASSERT StagedStantlerBackEnd416O - StagedStantlerBack416O <= $310
StagedSmeargleFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/smeargle.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/smeargle_silver.pic"
ENDC
StagedSmeargleFrontEnd416O::
StagedSmeargleBack416O::
	INCBIN "pic/monback/smeargle.pic"
StagedSmeargleBackEnd416O::
ASSERT BANK(StagedSmeargleFront416O) == BANK(StagedSmeargleBack416O)
ASSERT StagedSmeargleFrontEnd416O - StagedSmeargleFront416O <= $310
ASSERT StagedSmeargleBackEnd416O - StagedSmeargleBack416O <= $310
StagedRaikouFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/raikou.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/raikou.pic"
ENDC
StagedRaikouFrontEnd416O::
StagedRaikouBack416O::
	INCBIN "pic/monback/raikou.pic"
StagedRaikouBackEnd416O::
ASSERT BANK(StagedRaikouFront416O) == BANK(StagedRaikouBack416O)
ASSERT StagedRaikouFrontEnd416O - StagedRaikouFront416O <= $310
ASSERT StagedRaikouBackEnd416O - StagedRaikouBack416O <= $310
StagedEnteiFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/entei.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/entei.pic"
ENDC
StagedEnteiFrontEnd416O::
StagedEnteiBack416O::
	INCBIN "pic/monback/entei.pic"
StagedEnteiBackEnd416O::
ASSERT BANK(StagedEnteiFront416O) == BANK(StagedEnteiBack416O)
ASSERT StagedEnteiFrontEnd416O - StagedEnteiFront416O <= $310
ASSERT StagedEnteiBackEnd416O - StagedEnteiBack416O <= $310
StagedSuicuneFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/suicune.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/suicune.pic"
ENDC
StagedSuicuneFrontEnd416O::
StagedSuicuneBack416O::
	INCBIN "pic/monback/suicune.pic"
StagedSuicuneBackEnd416O::
ASSERT BANK(StagedSuicuneFront416O) == BANK(StagedSuicuneBack416O)
ASSERT StagedSuicuneFrontEnd416O - StagedSuicuneFront416O <= $310
ASSERT StagedSuicuneBackEnd416O - StagedSuicuneBack416O <= $310
StagedLarvitarFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/larvitar.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/larvitar_silver.pic"
ENDC
StagedLarvitarFrontEnd416O::
StagedLarvitarBack416O::
	INCBIN "pic/monback/larvitar.pic"
StagedLarvitarBackEnd416O::
ASSERT BANK(StagedLarvitarFront416O) == BANK(StagedLarvitarBack416O)
ASSERT StagedLarvitarFrontEnd416O - StagedLarvitarFront416O <= $310
ASSERT StagedLarvitarBackEnd416O - StagedLarvitarBack416O <= $310
StagedPupitarFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/pupitar.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/pupitar_silver.pic"
ENDC
StagedPupitarFrontEnd416O::
StagedPupitarBack416O::
	INCBIN "pic/monback/pupitar.pic"
StagedPupitarBackEnd416O::
ASSERT BANK(StagedPupitarFront416O) == BANK(StagedPupitarBack416O)
ASSERT StagedPupitarFrontEnd416O - StagedPupitarFront416O <= $310
ASSERT StagedPupitarBackEnd416O - StagedPupitarBack416O <= $310
StagedTyranitarFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/tyranitar.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/tyranitar_silver.pic"
ENDC
StagedTyranitarFrontEnd416O::
StagedTyranitarBack416O::
	INCBIN "pic/monback/tyranitar.pic"
StagedTyranitarBackEnd416O::
ASSERT BANK(StagedTyranitarFront416O) == BANK(StagedTyranitarBack416O)
ASSERT StagedTyranitarFrontEnd416O - StagedTyranitarFront416O <= $310
ASSERT StagedTyranitarBackEnd416O - StagedTyranitarBack416O <= $310
StagedCelebiFront416O::
IF DEF(_RED)
	INCBIN "pic/bmon/celebi.pic"
ELIF DEF(_BLUE)
	INCBIN "pic/bmon/celebi_silver.pic"
ENDC
StagedCelebiFrontEnd416O::
StagedCelebiBack416O::
	INCBIN "pic/monback/celebi.pic"
StagedCelebiBackEnd416O::
ASSERT BANK(StagedCelebiFront416O) == BANK(StagedCelebiBack416O)
ASSERT StagedCelebiFrontEnd416O - StagedCelebiFront416O <= $310
ASSERT StagedCelebiBackEnd416O - StagedCelebiBack416O <= $310
StagedJohtoNativePicturesBank75End416O::
ASSERT StagedJohtoNativePicturesBank75End416O <= $8000
