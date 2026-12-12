WarpTileIDPointers:
	dw OverworldWarpTileIDs
	dw RedsHouse1WarpTileIDs
	dw MartWarpTileIDs
	dw ForestWarpTileIDs
	dw RedsHouse2WarpTileIDs
	dw OakTSWarpTileIDs
	dw PokecenterWarpTileIDs
	dw GymWarpTileIDs
	dw HouseWarpTileIDs
	dw ForestGateWarpTileIDs
	dw MuseumWarpTileIDs
	dw UndergroundWarpTileIDs
	dw GateWarpTileIDs
	dw ShipWarpTileIDs
	dw ShipPortWarpTileIDs
	dw CemeteryWarpTileIDs
	dw InteriorWarpTileIDs
	dw CavernWarpTileIDs
	dw LobbyWarpTileIDs
	dw MansionWarpTileIDs
	dw LabWarpTileIDs
	dw ClubWarpTileIDs
	dw FacilityWarpTileIDs
	dw PlateauWarpTileIDs
	dw ForestWarpTileIDs
	dw FerryWarpTileIDs
	dw CavernWarpTileIDs
	dw MuseumWarpTileIDs
	dw JohtoPilotWarpTileIDs ; $1c/28: native Johto outdoor tileset
	dw JohtoHouseWarpTileIDs ; $1d/29: dedicated Gold house interior
	dw JohtoGateWarpTileIDs ; $1e/30: EastWestGate directional edge carpet only
	dw JohtoUnionCaveWarpTileIDs ; $1f/31: exact cave entry/exit only
    dw JohtoModernWarpTileIDs ; ID32, previously missing
    dw JohtoSouthForestWarpTileIDs
    dw JohtoSouthGateWarpTileIDs
    dw JohtoParkWarpTileIDs
    dw JohtoParkGateWarpTileIDs
    dw JohtoPokecenterWarpTileIDs ; ID37: Gold bottom carpets are collision-only
    dw JohtoBurnedTower1FWarpTileIDs ; ID38: Gold bottom carpets require DOWN
    dw JohtoBurnedTowerB1FWarpTileIDs ; ID39: only the registered ladder is immediate
	dw JohtoDarkCaveWarpTileIDs ; ID40: DOWN collision carpet only, never STEP_ON
	dw JohtoIcePathWarpTileIDs ; ID41: DOWN collision carpets, not STEP_ON
	dw JohtoDarkCaveWarpTileIDs ; ID42: coordinate-checked cave/door
	dw JohtoHouseWarpTileIDs ; ID43: exact DOWN collision carpets
    dw JohtoDarkCaveWarpTileIDs ; ID44: Tohjo Falls, coordinate-qualified carpets
    dw JohtoHouseWarpTileIDs ; ID45: Route27 house, coordinate-qualified carpets
    dw JohtoRoute23WarpTileIDs383E
    dw JohtoRoute23WarpTileIDs383E ; exact lobby carpet policy
    dw JohtoRoute23WarpTileIDs383E ; exact spatial Warp policy
    dw JohtoRoute23WarpTileIDs383E ; exact spatial Warp policy
    dw JohtoRoute23WarpTileIDs383E ; exact spatial Warp policy
	dw JohtoHouseWarpTileIDs ; Silver house
	dw JohtoDarkCaveWarpTileIDs ; Silver cave NITE
	dw JohtoDarkCaveWarpTileIDs ; Silver cave DAY
    dw JohtoHouseWarpTileIDs ; TOWER: exact ladder and carpet coordinates
    dw JohtoHouseWarpTileIDs ; traditional house: exact registered carpets
    dw JohtoHouseWarpTileIDs ; Lighthouse: native coordinate-only warp
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_FACILITY
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_RUINS
    dw JohtoHouseWarpTileIDs ; JOHTO_ROCKET_UNDERGROUND
    dw JohtoHouseWarpTileIDs ; JOHTO_RADIO_TOWER
    dw JohtoHouseWarpTileIDs ; JOHTO_GOLDENROD_UNDERGROUND_GATE
    dw JohtoHouseWarpTileIDs ; JOHTO_DEPT_STORE
    dw JohtoHouseWarpTileIDs ; JOHTO_PORT
    dw JohtoHouseWarpTileIDs ; JOHTO_NEW_BARK_LAB
    dw JohtoHouseWarpTileIDs ; JOHTO_PLAYERS_HOUSE
    dw JohtoHouseWarpTileIDs ; JOHTO_PLAYERS_ROOM
    dw JohtoHouseWarpTileIDs ; JOHTO_MAGNET_STATION
    dw JohtoHouseWarpTileIDs ; JOHTO_GAME_CORNER
    dw JohtoHouseWarpTileIDs ; JOHTO_DEPT_6F_409A
    dw JohtoHouseWarpTileIDs ; JOHTO_DEPT_ROOF_409A
    dw JohtoHouseWarpTileIDs ; JOHTO_BATTLE_TOWER_OUTSIDE
    dw JohtoHouseWarpTileIDs ; JOHTO_BATTLE_TOWER_LOBBY
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_ITEM_ROOM
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_KABUTO_WORD_ROOM
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_OMANYTE_WORD_ROOM
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_AERODACTYL_WORD_ROOM
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_HO_OH_WORD_ROOM
    dw JohtoHouseWarpTileIDs ; JOHTO_ALPH_PUZZLE_ROOM
    dw JohtoHouseWarpTileIDs ; JOHTO_CENTER_LINK_ROOM
WarpTileIDPointersEnd:
ASSERT WarpTileIDPointersEnd - WarpTileIDPointers == (JOHTO_CENTER_LINK_ROOM + 1) * 2
OverworldWarpTileIDs:
	db 27,88,$FF
ForestGateWarpTileIDs:
GateWarpTileIDs:
	db 22,26,28,59,$FF
RedsHouse1WarpTileIDs:
RedsHouse2WarpTileIDs:
	db 26,28,$FF
MartWarpTileIDs:
	db 80,82,86,$FF
PokecenterWarpTileIDs:
	db 87,94,$FF
ForestWarpTileIDs:
	db 90,92,58,$FF
OakTSWarpTileIDs:
	db 2,$FF
GymWarpTileIDs:
	db 74,$FF
HouseWarpTileIDs:
	db 62,$FF
ShipWarpTileIDs:
	db 55,57,30,74,$FF
InteriorWarpTileIDs:
	db 21,85,4,$FF
CavernWarpTileIDs:
	db 24,26,34,52,56,$FF
LobbyWarpTileIDs:
	db 26,56,$FF
MansionWarpTileIDs:
	db 26,28,83,$FF
LabWarpTileIDs:
	db 52,$FF
FacilityWarpTileIDs:
	db 67,88,32,27,19,$FF
CemeteryWarpTileIDs:
	db 27,19,$FF
UndergroundWarpTileIDs:
	db 19,$FF
PlateauWarpTileIDs:
	db 27,59,$FF
ShipPortWarpTileIDs:
ClubWarpTileIDs:
	db $FF
FerryWarpTileIDs:
	db 16,48,$FF
MuseumWarpTileIDs:
	db $16,$1E,$FF

; Johto pilot only: original Gold New Bark ferry boarding pad ($06).
; Do not register walkable scenery tiles as generic warps.
JohtoPilotWarpTileIDs:
    ; $39 is the lower-left tile of the original Gold Cherrygrove house
    ; doorway (9,25). Only a registered warp coordinate can trigger it.
    db $06,$39,$FF
JohtoHouseWarpTileIDs:
    ; Gold WARP_CARPET_DOWN ($12) is a standable *collision-only* exit.
    ; Do not list it as STEP_ON: standing/moving sideways on y7 must not warp.
    ; CheckWarpsCollision + facing DOWN at the bottom edge handle both lanes.
    db $FF

JohtoGateWarpTileIDs:
    ; Gold LEFT/RIGHT edge carpets: only direction + collision may exit.
    db $FF

; Union Cave uses coordinate- and facing-verified Gold entrance only.
; No generic walkable tile may be used to trigger an arbitrary cave Warp.
JohtoUnionCaveWarpTileIDs:
    ; Gold stair subtiles only. Carpets ($00) MUST stay collision-only.
    ; Nonmatching cells still require a registered warp object coordinate.
    db $0e, $0f, $10, $11, $16, $17, $18, $19, $20, $21, $22, $23, $24, $25, $26, $27, $ff

INCLUDE "data/johto_south_warp_tile_ids.asm"

; Park and park-gate Warps are coordinate/facing-qualified, not generic STEP_ON.
JohtoParkWarpTileIDs: db $ff
JohtoParkGateWarpTileIDs: db $ff
; No Gold center tile is STEP_ON. Registered carpets exit only on a
; blocked DOWN move from (3/4,7), guarded by the Johto warp collision hook.
JohtoPokecenterWarpTileIDs: db $ff
JohtoBurnedTower1FWarpTileIDs: db $ff
JohtoBurnedTowerB1FWarpTileIDs: db $ff

JohtoDarkCaveWarpTileIDs: db $ff

JohtoIcePathWarpTileIDs: db $ff ; use exact directional registered warp collision

JohtoRoute23WarpTileIDs383E:
    db $ff ; exact native coordinate policy owns both carpets
