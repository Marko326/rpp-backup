# REF-414P-001 TEST preview repair

## Apply
01 is incremental from the exact REF-414P working tree; 02 replaces all accumulated patches from formal REF-413 HEAD `847fefdc5f547a647fbffcfc8e020fe13b9dbf43`. Choose only one. The in-game version remains REF-414P@ because the full version source is not available for exact hash verification.

## Source repairs
- Initialize DE (rather than E) in `ShowStagedDexPreview414K`. The strict 16-bit page decoder explicitly rejects a nonzero D. If D was left dirty by the calling menu, the image load was bypassed even though the text rendered using the low byte. This is a verified source bug consistent with the video, not proof that it is the sole cause of the blank image.
- Display `Pic err` in the picture area on a rejected page/palette/header/picture pointer. Keep the complete-identity lookup and original front/back graphics loader; correct the help text to fit its 19 available tiles. The actual decompression and VRAM transfers need the full ROM to validate.
- Remove unconditional `GBPalWhiteOut` from every picture and data redraw; retain the original BG-transfer disable/re-enable and final normal palette operation. A cry now waits for release and resumes input without discarding/reloading the saved page. Exit retains original fade. This removes an explicit source of white flash, not a claim that the device has no residual flicker.
- `LoadStagedSpeciesPalette414L` now masks interrupts using the original IE value saved on the original stack, switches to WRAM2, copies eight RGB555 bytes, marks palette dirty, restores SVBK, then restores IE and DE. There are no stack operations or calls while the bank is changed. No new RAM or persistent data.

## Validation and limits
- The previous 414P cumulative patch was recovered. 64 complete added text files were extracted with their exact Git blob hashes, and 5 existing root documents match 414P target blobs and were reversed to the exact 413 doc hashes. Full previous project ZIP could not be materialized in the current environment.
- `python -m pytest -q tools/tests/test_ref414_preview_repair.py` passed five tests on the recovered sources. It executes the actual source semantics for all 256 initial D values and eight valid preview pages, 3 invalid pages, 1,024 palette/bank/interrupt-mask combinations, 28 invalid palette inputs, and checks stack/screen source constraints. It is not hardware emulation. The existing palette regression test was updated to include IE restoration; the full legacy suite was not rerun.
- Local incremental and cumulative changed-file patch sections are replayed forward and reverse against hash-verified inputs; the unaffected cumulative patch blocks are retained byte-for-byte. Full-tree patch replay is not possible in this session. No ROM build, MAP update, device test, commit or push. No production playable species was enabled. The next full-source round must verify the graphics loader, palette pipeline and battle/party consumers before opening high-page admission.

## Optional device check after local build
Normal gameplay is unchanged. If testing the TEST build: open the Pokédex list, press SELECT+START together; check front/back normal/shiny pages, press A for cry, SELECT for the data page and change levels. No need to fill the team or reach 251 species. If the image still fails, note whether `Pic err` appears and provide a short recording plus the new MAP. The existing TEST data scratch never writes the save.
