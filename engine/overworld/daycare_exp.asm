IncrementDayCareMonExp:
	ld a, [wDayCareInUse]
	rrca ; Lady occupancy only
	ret nc
	jpba IncrementLegacyDayCareExp415J
