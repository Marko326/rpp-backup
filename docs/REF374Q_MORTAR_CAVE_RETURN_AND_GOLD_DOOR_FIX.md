# REF-374Q | Mount Mortar reverse-cave warp and doorstep correction

## Evidence and failure

`71982.png` shows the avatar standing at the upper cave mouth after returning from a deeper map. REF-374P added immediate STEP_ON warp triggering, but its `JohtoPilotGateArrivalStep` treated *all* Mt Mortar destinations as stationary. This is a separate missing step-out from the original P entry fix.

## Known working reference

Read `docs/REF365_DARK_CAVE_BLACKTHORN_DEV.md` (REF-365C actual device feedback) and `engine/johto_pilot_runtime.asm`. The Dark Cave `(17,1)` CAVE-return triggers one simulated `D_DOWN` to the verified `FLOOR(17,2)`. The same dispatcher explicitly leaves dark-cave carpets stationary. The fix therefore belongs to the shared **arrival step** gateway, not a new per-stair Warp tile whitelist or coordinate shift in the map data.

## New exact transition contract

| Gold destination in 1FOutside (X,Y) | role | automatic step to | next role | reason |
| --- | --- | --- | --- | --- |
| `(17,5)` | CAVE=7 | `(17,6)` | FLOOR=0 | 2F -> 1FOutside Gold #4 |
| `(11,21)` | CAVE=7 | `(11,22)` | FLOOR=0 | 1FInside -> outside Gold #5 |
| `(29,21)` | CAVE=7 | `(29,22)` | FLOOR=0 | 1FInside -> outside Gold #6 |

All other destination objects remain stationary: 1FOutside three DOWN carpets `(3,33)/(17,33)/(37,33)` and three LADDER `(7,13)/(33,13)/(17,29)`, all 1FInside/B1F/2F ladders and 2F DOWN carpet. The existing Gold Warp numbers and object tables are unchanged.

On a new map, call the existing `IsPlayerStandingOnWarp` rearm path for exact Mt Mortar map identities using `JOHTO_DARK_CAVE`, paralleling Union Cave's working code. Do not open generic `JOHTO_DARK_CAVE` WarpTileIDs. The east ladder (33,13) may additionally be entered moving DOWN from FLOOR(33,12). Early Warp/collision dispatch is guarded by `wCurMap=$FC` and `wCurRegion=JOHTO` to avoid collisions with Kanto ID91-94.

## Static checks and device tests

- `python tools/johto_mortar_return_374q_audit.py --root .`
- `python -m pytest -q tools/tests/test_johto_mortar_return_374q.py` (includes direct mutations)
- Existing 374L/N/O/P audits and ASM labels/route length checks.
- On device: three return cave mouths move DOWN exactly once, DOWN carpets only exit on explicit downward collision, ladder landings remain still; repeat entry/exit twice and check Kanto old doors. No ROM compiled and no Commit/Push performed as part of the candidate.
