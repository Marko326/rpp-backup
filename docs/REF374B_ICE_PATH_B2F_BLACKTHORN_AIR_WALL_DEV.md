# REF-374B@ — Ice Path B2F Blackthorn ledge false-wall regression

## User evidence and root cause

- User still image `69672.png` shows the upper-left B2F Blackthorn Side ledge area. Reconstructed Gold tilemap alignment is (+16,+64) from screenshot to map pixels, consistent with player near `(X=5,Y=8)`, the unique Gold `HOP_DOWN_LEFT` quadrant.
- User test video `374A.mp4` is ~77.13s and includes Burned Tower falls, Ice Path B1F Strength drops, B2F Mahogany arrival, and Rock Smash tests. Reviewing sampled frames did not establish sustained BG top/bottom tearing; it does not include exhaustive B2F Blackthorn ledge-direction input. B2F landed stone first-visible-frame timing remains unaccepted and unchanged.
- Existing `JohtoIcePathB2FBlackthornLandDecision368C` denied RIGHT from the *current* `HOP_DOWN_LEFT` cell and UP from the *current* `HOP_DOWN` cells. The existing Gold jump handler `HandleLedges` triggers only for LEFT/DOWN at `(5,8)` and DOWN at `(6..9,8)`; other directions are normal land steps. The original Gold `data/collision/collision_permissions.asm` assigns `LAND_TILE` to `COLL_HOP_DOWN_LEFT` and `COLL_HOP_DOWN`, and original player code `.TryJump` uses these directions as jump eligibility, not a universal movement prohibition.
- Five adjacent, legal, real transitions were incorrectly denied: `(5,8) RIGHT→(6,8)` plus `(6..9,8) UP→(6..9,7)`. This is an invisible wall, not a new map graphic or REF-374A VBlank margin problem.

## Actual changes and preservation

- `data/johto_ice_path_stage/ice_path_b2f_blackthorn_runtime_368c.asm`: only `UP_WALL` continues to reject outgoing north; HOP source tiles use the target's ordinary land decision when the existing `HandleLedges` has not triggered a jump. Original target WALL, ICE, ladder, hop check and all legal jump scripts are untouched. No new BANK0 code or event/SRAM/warp/graphics changes.
- Version advances from developer `REF-374A@` to `REF-374B@`. This is not a formal accepted milestone and has no Git Commit or Push.
- The REF-368C legacy source audit now rejects the old over-restrictive `.currentDownHop` / `.currentDownLeftHop` implementation instead of requiring it. The new `tools/johto_ice_path_air_wall_374b_audit.py` independently reconstructs each of five real Gold role grids from `.blk` plus collision table, guards the five legal moves and original jump table, and is registered before frozen historical gates in the current validation entrypoint. Six pytest cases include five fault-injection/contract checks and one clean-pass check.
- The old REF-374A shake and REF-373O static guards now accept the current developer version without changing their protected behavior.
- Historical B2F Mahogany first-visible-frame stone delay is explicitly retained; the REF-369U temporary pre-refresh remains reverted. No elevator, generic shake, enemy battle, field item, NPC, or other map behavior changed.

## Verified locally (source only)

- `python tools/johto_ice_path_air_wall_374b_audit.py --root .`: PASS, five Gold maps consistent and Gold one-way ledge geometry preserved.
- `python -m pytest -q tools/tests/test_johto_ice_path_air_wall_374b.py`: 6 passed. Negative injections for wrong jump direction, wrong UP_WALL, altered role data, altered runtime block and branch polarity are caught.
- `python tools/johto_fall_shake_margin_374a_audit.py --root .`: PASS and six REF-374A negative mutations.
- `python tools/verify_ref373o_dynamic_shake_guard.py`: PASS.
- `python tools/asm_symbol_preflight.py`: 2135 ASM files PASS. `python tools/johto_table_assert_preflight.py --root .`: PASS. `python tools/johto_warp_field_entry_gate.py --root .`: 168 passed, 0 failed.
- Targeted prior Ice Path pytest selection + REF-374B tests: **52 passed, 4 failed**. The **same four failures** occur on the unchanged REF-374A baseline (46 passed, 4 failed without new tests): historic REF-368/369 exact-version assumptions, and older B3F audit still expecting an unimplemented Rock Smash object contract. Their failures must not be relabeled as clean or deleted for this fix.
- `python tools/johto_ice_path_b2f_blackthorn_368c_audit.py --root .` and `johto_ice_path_stair_ledge_368d_audit.py`: existing exact REF-369@ developer version assumptions fail in both REF-374A and REF-374B.
- **Not performed:** compiling/linking Red/Blue/TEST Red/TEST Blue ROMs, MAP inspection, dynamic Gold emulator trace, or user device acceptance.

## Five-map scope and limits

| Gold Ice Path map | Grid | Gold `.blk`/live `.blk`/role parity | Adjacent step false walls due to current HOP rule |
| --- | ---: | --- | ---: |
| 1F | 40×36 | exact | 0 |
| B1F | 20×36 | exact | 0 |
| B2F Mahogany | 20×18 | exact | 0 |
| B2F Blackthorn | 10×18 | exact | 5 before; 0 after |
| B3F | 20×18 | exact | 0 |

This table covers terrain collision and the specifically checked Gold ledge semantics, not every runtime NPC/Strength/SRAM occupancy or every movement frame. Two separate B2F zones are distinct map IDs: 96 Mahogany (pits/ice) and 97 Blackthorn (hops).

## Device minimum acceptance

1. B2F Blackthorn: from `(5,8)` travel RIGHT onto `(6,8)`; from `(6..9,8)` travel UP onto ice. Neither should bump or force an unintended jump.
2. From `(5,8)`, LEFT and DOWN must still jump; from `(6..9,8)`, DOWN must still jump. Try invalid approach directions and the two ladders, then Save/return.
3. Briefly smoke-test 1F ledge, B1F Strength/PIT and its known B2F Mahogany arrival, B3F stairs, REF-374A Burning Tower/Ice Path fall shaking, and Rock Smash. In the first B2F Mahogany arrival, separately note stone's first-visible-frame delay.

Static tests do **not** prove on-device correctness. Under project policy, wait for user acceptance before formal cleanup or Git submission.
