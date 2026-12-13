; Oak Lab preview: temporarily treat the currently selected Starter as owned
; so ShowPokedexData renders height, weight and description for arbitrary
; configured Starter species instead of only the original three.
StarterDex:
	; RegionalFormShowStarterDex keeps the selected internal Species in
	; wCapturedMonSpecies for this synchronous one-shot. Convert it to the
	; Pokédex-number bit index before touching wPokedexOwned.
	ld a,[wCapturedMonSpecies]
	ld [wd11e],a
	callba LegacyDexOwnedTest414H
	ld a,e
	push af ; remember actual pre-preview ownership
	callba LegacyDexOwnedSet414H

	; ShowPokedexData expects the internal Species ID again.
	ld a,[wCapturedMonSpecies]
	ld [wd11e],a
	predef ShowPokedexData

	; Starter preview runs before ownership is awarded. Restore the temporary
	; owned bit so merely inspecting a ball never changes Pokédex progress.
	ld a,[wCapturedMonSpecies]
	ld [wd11e],a
	pop af
	and a
	jr nz,.alreadyOwned
	callba LegacyDexOwnedReset414H
.alreadyOwned
	ld a,[wCapturedMonSpecies]
	ld [wd11e],a
	ret
