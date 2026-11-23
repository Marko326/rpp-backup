# REF-374M — Mount Mortar 1F Outside: sign, floors and cave water animation

## Basis / status

- Base: Git `c05a4fc9714195983a3c0575c961081e80487ad2` (formal REF-373; `常规功能备份` branch, confirmed in REF-373 export). Current incremental is the actual REF-374L candidate. Game label becomes `REF-374M@`; the Mount Mortar 1F Outside active map remains ID91 / slot70, 71 active maps.
- User screenshot shows the popup literal `Johto` while standing inside Mt. Mortar; root cause is missing ID91 dispatch in `engine/overworld/map_name_sign.asm`, not a missing map load or Warp.
- Original Gold landmark: `data/maps/landmarks.asm` has `MtMortarName: db "MT.MORTAR@"`. Project popup uses `Mt.Mortar@` and existing floor suffix: **Mt.Mortar 1F**.
- Existing Johto cave floor identities added: Union Cave (1F/B1F/B2F), Slowpoke Well (B1F/B2F), Burned Tower (1F/B1F); Ice Path already shows floors. Dark Cave Violet/Blackthorn are two halves of the *same level*, so remain `Dark Cave`. Do not pre-register inactivated Mortar stages.

## Water and waterfall — separate animation from collision

- **Mechanism:** the runtime `GbcVBlankHook` already calls `UpdateMovingBgTiles` at `color/vblank.asm`; it does not depend on the commented-out earlier hook in `home/vblank.asm`. The stock routine short-circuits on `hTilesetType=INDOOR`.
- The shared `JOHTO_DARK_CAVE` tileset intentionally remains `INDOOR` to protect other cave artwork. In its Gold `.bst`, block 15 consists of tile `$14` (water) and block 44 consists of tile `$40` (waterfall). Gold `TilesetDarkCaveAnim` animates tile `$14` horizontally and `$40` vertically.
- New guarded VBlank function updates these two tile glyphs **only** for the activated Mount Mortar 1F Outside stable local ID, only while not in a battle/menu/map upload. Water rotates left/right every 16 display frames, waterfall glyph scrolls downward every 8 display frames. This approximates the native pattern, but not an exact Gold-cycle timing guarantee (Gold uses a more complex command/colour-frame scheme). Actual VBlank fit, speed and final colour must be verified on device; no ROM builds were performed.
- Physical collision is unchanged: Gold outside region has 268 WATER tiles, 48 WATERFALL tiles. The latter remain blocked, with no Waterfall ability added, no forced waterfall movement, and no access to inactive internal floors.

## Verification

- `python tools/johto_mortar_name_water_374m_audit.py --root .`
- `python -m pytest -q tools/tests/test_johto_mortar_name_water_374m.py`
- `python tools/asm_symbol_preflight.py`
- Existing Mount Mortar L audit adjusted only to permit successor version M; K original resources stay frozen; its stage-aware gate now explicitly recognizes the activated L/M branch, not the inactive K branch.
- No GB RGBDS link, no Red/Blue/TEST ROM/MAP or phone timing. Must test popup on entry, floor suffixes on stair transitions, ripple and waterfall graphics during scrolling, menus, save/return, Surf and blocking waterfall.

## What is intentionally not done

- No 1F Inside/B1F/2F activation, NPC, items, plot, encounters, field Waterfall, special event bits or new SRAM/WRAM bytes.
- No alteration to Ice Path ledge timing; REF-374J cadence remains the user-approved state.
- No Commit or Push and no formal cleanup split.
