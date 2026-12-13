; REF-414E: these retain the original direct-call interface in bank $1c.
; All callers have SRAM bank 1 selected and audio suspended. MBC3 ROM and
; SRAM bank selectors are independent; Bankswitch restores the ROM bank.
LoadExtendedPartyFlagsFromSRAM::
    jpba LoadPartyAndDexSnapshot414I
SaveExtendedPartyFlagsToSRAM::
    jpba SaveLegacyPartyMoveFlags414E
InvalidatePartySpeciesSnapshot414E::
    xor a
    ld [sSpeciesIdentityHeader414B], a
    ret
SealPartySpeciesSnapshot414E::
    jpba CommitPartyAndDexSnapshot414I
