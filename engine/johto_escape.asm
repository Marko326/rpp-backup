; REF-374G ESCAPE-01: Dig/Escape Rope for the eight active Johto maps.
; Store the true outside source in SAVE-BACKED event bits, never infer it
; from last-heal or last-map ($FC is shared by all Johto maps).
; Two unused marker bits guard old saves; no new save/WRAM allocations.
; EVENT_916 = D84F bit6, EVENT_9B0 = D850 bit0, EVENT_9B9..9BF
; = D851 bits1..7. All were unreferenced placeholders before REF-374G.
;
; REF-374W Mount Mortar saved source: Route42 Gold warp #3/#4/#5.
; D84F bits 0 and 5 are independent validity marks; bits 3-4 carry a
; two-bit code (01 west, 10 center, 11 east). Four unused 374V event slots
; are reserved in place without growing event/SRAM/WRAM structures.
; REF-376M: D845 bits 2..6 were unused EVENT_802..806 placeholders.
; Origin 1..4 = Route41 NW/NE/SW/SE; two independent validity bits.
; Preserve bits 0,1,7; no new save bytes or story events.
DEF JOHTO_WHIRL_ESCAPE_BYTE EQU EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_A / 8
ASSERT (EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_A % 8) == 2
ASSERT EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_B == EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_A + 1
ASSERT EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_C == EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_A + 2
ASSERT EVENT_JOHTO_WHIRL_ESCAPE_MAGIC_A == EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_A + 3
ASSERT EVENT_JOHTO_WHIRL_ESCAPE_MAGIC_B == EVENT_JOHTO_WHIRL_ESCAPE_ORIGIN_A + 4

DEF JOHTO_MORTAR_ESCAPE_BYTE EQU EVENT_JOHTO_MORTAR_ESCAPE_MAGIC_A / 8
ASSERT (EVENT_JOHTO_MORTAR_ESCAPE_MAGIC_A % 8) == 0
ASSERT (EVENT_JOHTO_MORTAR_ESCAPE_WEST % 8) == 3
ASSERT (EVENT_JOHTO_MORTAR_ESCAPE_CENTER % 8) == 4
ASSERT (EVENT_JOHTO_MORTAR_ESCAPE_MAGIC_B % 8) == 5

; Union 3-bit values: 1=Route32, 2=Route33, 3=Ruins north, 4=Ruins south.
; Ilex 2-bit values: 1=Azalea-side gate, 2=Route34-side gate.
; Well/Tower have a single outdoor entrance each.
; REF-380C: existing unused event slots at D846 bits3..5, same save byte.
; Marker + exactly one origin bit; 00/11 origins fail closed.
DEF JOHTO_TOHJO_ESCAPE_BYTE EQU EVENT_JOHTO_TOHJO_ESCAPE_WEST / 8
ASSERT EVENT_JOHTO_TOHJO_ESCAPE_WEST % 8 == 3
ASSERT EVENT_JOHTO_TOHJO_ESCAPE_EAST == EVENT_JOHTO_TOHJO_ESCAPE_WEST + 1
ASSERT EVENT_JOHTO_TOHJO_ESCAPE_MAGIC == EVENT_JOHTO_TOHJO_ESCAPE_WEST + 2
; REF-383G: original outdoor -> gate source, including exact carpet lane.
; D84B bits 2/3 formerly unused EVENT_8EA/8EB; no additional save bytes.
DEF JOHTO_ILEX_ESCAPE_LANE_BYTE_383G EQU EVENT_JOHTO_ILEX_ESCAPE_LANE_383G / 8
ASSERT EVENT_JOHTO_ILEX_ESCAPE_LANE_383G % 8 == 2
ASSERT EVENT_JOHTO_ILEX_ESCAPE_VALID_383G == EVENT_JOHTO_ILEX_ESCAPE_LANE_383G + 1
SECTION "REF374G Johto Eight-Map Escape", ROMX
DEF JOHTO_ESCAPE_MAGIC_A_BYTE EQU EVENT_JOHTO_ESCAPE_MAGIC_A / 8
DEF JOHTO_ESCAPE_MAGIC_B_BYTE EQU EVENT_JOHTO_ESCAPE_MAGIC_B / 8
DEF JOHTO_ESCAPE_ORIGINS_BYTE EQU EVENT_JOHTO_ESCAPE_UNION_A / 8
ASSERT (EVENT_JOHTO_ESCAPE_MAGIC_A % 8) == 6
ASSERT (EVENT_JOHTO_ESCAPE_MAGIC_B % 8) == 0
ASSERT (EVENT_JOHTO_ESCAPE_UNION_A % 8) == 1
ASSERT (EVENT_JOHTO_ESCAPE_UNION_B % 8) == 2
ASSERT (EVENT_JOHTO_ESCAPE_UNION_C % 8) == 3
ASSERT (EVENT_JOHTO_ESCAPE_ILEX_A % 8) == 4
ASSERT (EVENT_JOHTO_ESCAPE_ILEX_B % 8) == 5
ASSERT (EVENT_JOHTO_ESCAPE_WELL % 8) == 6
ASSERT (EVENT_JOHTO_ESCAPE_TOWER % 8) == 7

; In: D=stable source ID, E=stable destination ID (Bankswitch destroys BC). Only real registered
; outdoor entries may update the appropriate group. Internal stairs preserve
; the exact entrance, including either of the two Ruins B1F side passages.
JohtoEscapeRememberOutdoorSource374G::
    ld a, e
    cp JOHTO_ILEX_AZALEA_GATE_LOCAL_ID
    jp z, .ilexOutdoorAzalea383G
    cp JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID
    jp z, .ilexOutdoorRoute34383G
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    jp z, JohtoVictoryEscapeRemember383E
    ld a, e
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, JohtoTohjoEscapeRemember380C
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr c, .otherTarget376M
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1
    jp c, JohtoWhirlEscapeRemember376M
.otherTarget376M
    ld a, e
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jp z, .mortar
    cp JOHTO_ILEX_FOREST_LOCAL_ID
    jp z, .ilex
    cp JOHTO_UNION_CAVE_1F_LOCAL_ID
    jp z, .union1
    cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
    jp z, .unionB1
    cp JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID
    jp z, .well
    cp JOHTO_BURNED_TOWER_1F_LOCAL_ID
    jp z, .tower
    ret
; Only the three real Route42 outdoor warps can set this saved origin.
; Ignore transfers between the four Mortar maps and do not overwrite the
; previous outdoor anchor on any internal CAVE/LADDER.
.mortar
    ld a, d
    cp JOHTO_ROUTE_42_LOCAL_ID
    ret nz
    ld a, [wWarpedFromWhichWarp]
    cp 2 ; Gold Route42 #3, west mouth
    jr z, .mortarWest
    cp 3 ; Gold Route42 #4, central mouth
    jr z, .mortarCenter
    cp 4 ; Gold Route42 #5, east mouth
    ret nz
    ld b, $18
    jr .mortarSave
.mortarWest
    ld b, $08
    jr .mortarSave
.mortarCenter
    ld b, $10
.mortarSave
    ld hl, wEventFlags + JOHTO_MORTAR_ESCAPE_BYTE
    ld a, [hl]
    and $c6 ; preserve only unrelated bits (1,2,6,7)
    or b
    or $21 ; both source-validity markers
    ld [hl], a
    ret
.ilex
    ; Once a real outdoor entry is recorded, indoor-to-indoor transfers
    ; must not overwrite the original Dig Warp (even via the opposite gate).
    ld a, [wEventFlags + JOHTO_ILEX_ESCAPE_LANE_BYTE_383G]
    bit 3, a
    ret nz
    ld a, d
    cp JOHTO_ILEX_AZALEA_GATE_LOCAL_ID
    jr z, .ilexAzalea
    cp JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID
    jr z, .ilexRoute34
    xor a
    jr .storeIlex
.ilexAzalea
    ld b, $10
    jr .storeIlexB
.ilexRoute34
    ld b, $20
.storeIlexB
    ld a, b
.storeIlex
    ld b, a
    ld hl, wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE
    ld a, [hl]
    and $cf
    or b
    ld [hl], a
    ld a, b
    jp .markIfValid
.union1
    ld a, d
    cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
    ret z ; the old exterior is authoritative on return stairs
    cp JOHTO_ROUTE_32_LOCAL_ID
    jr z, .unionRoute32
    cp JOHTO_ROUTE_33_LOCAL_ID
    jr z, .unionRoute33
    xor a
    jr .storeUnion
.unionRoute32
    ld a, $02
    jr .storeUnion
.unionRoute33
    ld a, $04
    jr .storeUnion
.unionB1
    ld a, d
    cp JOHTO_UNION_CAVE_1F_LOCAL_ID
    ret z
    cp JOHTO_UNION_CAVE_B2F_LOCAL_ID
    ret z
    cp JOHTO_RUINS_OF_ALPH_LOCAL_ID
    jr nz, .clearUnion
    ld a, [wWarpedFromWhichWarp]
    cp 3 ; Ruins outside north cave (6,19)
    jr z, .unionRuinsNorth
    cp 4 ; Ruins outside south cave (6,27)
    jr nz, .clearUnion
    ld a, $08
    jr .storeUnion
.unionRuinsNorth
    ld a, $06
    jr .storeUnion
.clearUnion
    xor a
.storeUnion
    ld b, a
    ld hl, wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE
    ld a, [hl]
    and $f1
    or b
    ld [hl], a
    ld a, b
    jp .markIfValid
.well
    ld a, d
    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID
    ret z
    cp JOHTO_AZALEA_TOWN_LOCAL_ID
    jr z, .wellAzalea
    xor a
    jr .storeWell
.wellAzalea
    ld a, $40
.storeWell
    ld b, a
    ld hl, wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE
    ld a, [hl]
    and $bf
    or b
    ld [hl], a
    ld a, b
    jr .markIfValid
.tower
    ld a, d
    cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID
    ret z
    cp JOHTO_ECRUTEAK_CITY_LOCAL_ID
    jr z, .towerEcruteak
    xor a
    jr .storeTower
.towerEcruteak
    ld a, $80
.storeTower
    ld b, a
    ld hl, wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE
    ld a, [hl]
    and $7f
    or b
    ld [hl], a
    ld a, b
.markIfValid
    and a
    ret z
    ld hl, wEventFlags + JOHTO_ESCAPE_MAGIC_A_BYTE
    set 6, [hl]
    ld hl, wEventFlags + JOHTO_ESCAPE_MAGIC_B_BYTE
    set 0, [hl]
    ret

; Real registered exterior source warps #0/#1 in the RPP compact tables.
.ilexOutdoorAzalea383G
    ld a, d
    cp JOHTO_AZALEA_TOWN_LOCAL_ID
    ret nz
    ld b, $10
    jr .ilexOutdoorSave383G
.ilexOutdoorRoute34383G
    ld a, d
    cp JOHTO_ROUTE_34_LOCAL_ID
    ret nz
    ld b, $20
.ilexOutdoorSave383G
    ld a, [wWarpedFromWhichWarp]
    cp 2
    ret nc
    add a, a
    add a, a
    or $08
    ld c, a
    ld hl, wEventFlags + JOHTO_ILEX_ESCAPE_LANE_BYTE_383G
    ld a, [hl]
    and $f3
    or c
    ld [hl], a
    jp .storeIlexB

; Carry set iff this is one of the eight supported active Johto maps.
JohtoEscapeIsTarget374G::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz, .deny
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz, .deny
    ld a, [wCurLocalMapID]
    cp JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID
    jr c, .notRocket391A
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID + 1
    jp c, .allow
.notRocket391A
    cp JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    jr c, .notHiddenAlph412C
    cp JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID + 1
    jp c, .allow
.notHiddenAlph412C
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jr c, .notAlph390A
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID + 1
    jp c, .allow
.notAlph390A
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    jr c, .notLighthouse389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID + 1
    jp c, .allow
.notLighthouse389A
    cp JOHTO_TIN_TOWER_1F_LOCAL_ID
    jr c, .notTin388A
    cp JOHTO_TIN_TOWER_9F_LOCAL_ID + 1
    jp c, .allow
.notTin388A
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    jp z, .allow
    cp JOHTO_SPROUT_TOWER_2F_LOCAL_ID
    jp z, .allow
    cp JOHTO_SPROUT_TOWER_3F_LOCAL_ID
    jp z, .allow
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jr c, .notSilver385C
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1
    jp c, .allow
.notSilver385C
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    jp z, .allow
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, .allow
    cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
    jp z, .allow
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jp z, .allow
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr c, .otherTarget376M
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1
    jp c, .allow
.otherTarget376M
    ld a, [wCurLocalMapID]
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .allow
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jr z, .allow
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jr z, .allow
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jr z, .allow
    cp JOHTO_ILEX_FOREST_LOCAL_ID
    jr z, .allow
    cp JOHTO_UNION_CAVE_1F_LOCAL_ID
    jr z, .allow
    cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
    jr z, .allow
    cp JOHTO_UNION_CAVE_B2F_LOCAL_ID
    jr z, .allow
    cp JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID
    jr z, .allow
    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID
    jr z, .allow
    cp JOHTO_BURNED_TOWER_1F_LOCAL_ID
    jr z, .allow
    cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID
    jp nz, .deny
.allow
    scf
    ret
.deny
    and a
    ret

; Both independent magic bits and a valid origin from the matching group
; are required. Zero/invalid old-save bits fail closed and do not use items.
JohtoEscapeAllowed374G::
    call JohtoEscapeIsTarget374G
    jp nc, .deny
    ; Mortar has independent markers and a 2-bit Route42 origin.
    ld a, [wCurLocalMapID]
    cp JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID
    jr c, .notRocket391A
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID + 1
    jp c, .allow
.notRocket391A
    cp JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    jr c, .notHiddenAlph412C
    cp JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID + 1
    jp c, .allow
.notHiddenAlph412C
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jr c, .notAlph390A
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID + 1
    jp c, .allow
.notAlph390A
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    jr c, .notLighthouse389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID + 1
    jp c, .allow
.notLighthouse389A
    cp JOHTO_TIN_TOWER_1F_LOCAL_ID
    jr c, .notTin388A
    cp JOHTO_TIN_TOWER_9F_LOCAL_ID + 1
    jp c, .allow
.notTin388A
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    jp z, .allow
    cp JOHTO_SPROUT_TOWER_2F_LOCAL_ID
    jp z, .allow
    cp JOHTO_SPROUT_TOWER_3F_LOCAL_ID
    jp z, .allow
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jr c, .notSilver385C
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1
    jp c, .allow
.notSilver385C
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    jp z, .allow
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, JohtoTohjoEscapeAllowed380C
    cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
    jp z, .allow
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jp z, .allow
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr c, .otherTarget376M
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1
    jp c, JohtoWhirlEscapeAllowed376M
.otherTarget376M
    ld a, [wCurLocalMapID]
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jp z, .mortar
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jp z, .mortar
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jp z, .mortar
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jp z, .mortar
    ld a, [wEventFlags + JOHTO_ESCAPE_MAGIC_A_BYTE]
    bit 6, a
    jp z, .deny
    ld a, [wEventFlags + JOHTO_ESCAPE_MAGIC_B_BYTE]
    bit 0, a
    jp z, .deny
    ld a, [wCurLocalMapID]
    cp JOHTO_ILEX_FOREST_LOCAL_ID
    jr z, .ilex
    cp JOHTO_UNION_CAVE_1F_LOCAL_ID
    jr z, .union
    cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
    jr z, .union
    cp JOHTO_UNION_CAVE_B2F_LOCAL_ID
    jr z, .union
    cp JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID
    jr z, .well
    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID
    jr z, .well
    ld a, [wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE]
    and $80
    jp z, .deny
    jr .allow
; Mortar uses a distinct pair of guard bits and one of three Route42 codes.
.mortar
    ld a, [wEventFlags + JOHTO_MORTAR_ESCAPE_BYTE]
    and $39
    cp $29
    jr z, .allow
    cp $31
    jr z, .allow
    cp $39
    jp nz, .deny
    jr .allow
.well
    ld a, [wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE]
    and $40
    jp z, .deny
    jr .allow
.union
    ld a, [wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE]
    and $0e
    jp z, .deny
    cp $0a ; any code outside 1..4 is invalid
    jp nc, .deny
    jr .allow
.ilex
    ld a, [wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE]
    and $30
    cp $10
    jr z, .allow
    cp $20
    jp nz, .deny
.allow
    scf
    ret
.deny
    and a
    ret

; Entered from the current active map via Dig/Escape Rope. Must be called
; only on special-warp path after eligibility; also independently checks it.
; Original CAVE/DOOR: one tile DOWN; directional carpets: exact saved Warp.
JohtoEscapeApply374G::
    call JohtoEscapeAllowed374G
    jp nc, SoftReset
    ld a, [wCurLocalMapID]
    cp JOHTO_TEAM_ROCKET_BASE_B1F_LOCAL_ID
    jr c, .notRocket391A
    cp JOHTO_TEAM_ROCKET_BASE_B3F_LOCAL_ID + 1
    jp c, .rocket391A
.notRocket391A
    cp JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    jr c, .notHiddenAlph412C
    cp JOHTO_RUINS_OF_ALPH_HO_OH_WORD_ROOM_LOCAL_ID + 1
    jp c, .alphHidden412C
.notHiddenAlph412C
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jr c, .notAlph390A
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID + 1
    jp c, .alph390A
.notAlph390A
    cp JOHTO_OLIVINE_LIGHTHOUSE_1F_LOCAL_ID
    jr c, .notLighthouse389A
    cp JOHTO_OLIVINE_LIGHTHOUSE_6F_LOCAL_ID + 1
    jp c, .lighthouse389A
.notLighthouse389A
    cp JOHTO_TIN_TOWER_1F_LOCAL_ID
    jr c, .notTin388A
    cp JOHTO_TIN_TOWER_9F_LOCAL_ID + 1
    jp c, .tin388A
.notTin388A
    cp JOHTO_SPROUT_TOWER_1F_LOCAL_ID
    jp z, .sprout387A
    cp JOHTO_SPROUT_TOWER_2F_LOCAL_ID
    jp z, .sprout387A
    cp JOHTO_SPROUT_TOWER_3F_LOCAL_ID
    jp z, .sprout387A
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jr c, .notSilver385C
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1
    jp c, .silver385C
.notSilver385C
    cp JOHTO_VICTORY_ROAD_LOCAL_ID
    jp z, .victory383C
    cp JOHTO_TOHJO_FALLS_LOCAL_ID
    jp z, .tohjo380C
    cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID
    jp z, .dragon379B
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jp z, .dragon379B
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr c, .otherTarget376M
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1
    jp c, .whirl376M
.otherTarget376M
    ld a, [wCurLocalMapID]
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jp z, .mortar
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jp z, .mortar
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jp z, .mortar
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jp z, .mortar
    cp JOHTO_ILEX_FOREST_LOCAL_ID
    jp z, .ilex
    cp JOHTO_UNION_CAVE_1F_LOCAL_ID
    jr z, .union
    cp JOHTO_UNION_CAVE_B1F_LOCAL_ID
    jr z, .union
    cp JOHTO_UNION_CAVE_B2F_LOCAL_ID
    jr z, .union
    cp JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID
    jr z, .well
    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID
    jr z, .well
    ld a, JOHTO_ECRUTEAK_CITY_LOCAL_ID
    ld hl, .ecruteakData
    jp .land
; Escape to Route42 directly below the original cave mouth.
.mortar
    ld a, [wEventFlags + JOHTO_MORTAR_ESCAPE_BYTE]
    and $18
    cp $08
    jr z, .mortarWest
    cp $10
    jr z, .mortarCenter
    cp $18
    jp nz, SoftReset
    ld a, JOHTO_ROUTE_42_LOCAL_ID
    ld hl, .mortarEastData
    jp .land
.mortarWest
    ld a, JOHTO_ROUTE_42_LOCAL_ID
    ld hl, .mortarWestData
    jp .land
.mortarCenter
    ld a, JOHTO_ROUTE_42_LOCAL_ID
    ld hl, .mortarCenterData
    jp .land
.well
    ld a, JOHTO_AZALEA_TOWN_LOCAL_ID
    ld hl, .azaleaWellData
    jp .land
.union
    ld a, [wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE]
    and $0e
    cp $02
    jr z, .route32
    cp $04
    jr z, .route33
    cp $06
    jr z, .ruinsNorth
    ld a, JOHTO_RUINS_OF_ALPH_LOCAL_ID
    ld hl, .ruinsSouthData
    jp .land
.route32
    ld a, JOHTO_ROUTE_32_LOCAL_ID
    ld hl, .route32Data
    jp .land
.route33
    ld a, JOHTO_ROUTE_33_LOCAL_ID
    ld hl, .route33Data
    jp .land
.ruinsNorth
    ld a, JOHTO_RUINS_OF_ALPH_LOCAL_ID
    ld hl, .ruinsNorthData
    jp .land
.ilex
    ld a, [wEventFlags + JOHTO_ESCAPE_ORIGINS_BYTE]
    and $30
    cp $10
    jr z, .azaleaGate
    ld a, JOHTO_ROUTE_34_LOCAL_ID
    ld hl, .route34Data
    jr .ilexLane383G
.azaleaGate
    ld a, JOHTO_AZALEA_TOWN_LOCAL_ID
    ld hl, .azaleaIlexData
.ilexLane383G
    ld b, a
    ld a, [wEventFlags + JOHTO_ILEX_ESCAPE_LANE_BYTE_383G]
    and $0c
    cp $0c ; exact second lane; old saves default to primary
    jr nz, .ilexLand383G
    ld de, 6
    add hl, de
.ilexLand383G
    ld a, b
    jp .land
.tohjo380C
    ld a, [wEventFlags + JOHTO_TOHJO_ESCAPE_BYTE]
    and $38
    cp $28
    jr z, .tohjoWest380C
    cp $30
    jp nz, SoftReset
    ld hl, .tohjoEastData380C
    jr .tohjoLand380C
.tohjoWest380C
    ld hl, .tohjoWestData380C
.tohjoLand380C
    ld a, JOHTO_ROUTE_27_LOCAL_ID
    jp .land
.rocket391A
    ld hl, .rocketData391A
    ld a, JOHTO_MAHOGANY_TOWN_LOCAL_ID
    jp .land

.alphHidden412C
    sub JOHTO_RUINS_OF_ALPH_KABUTO_ITEM_ROOM_LOCAL_ID
    srl a
    add JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
.alph390A
    ld hl, .alphData109390A
    cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID
    jr z, .alphLand390A
    ld hl, .alphData110390A
    cp JOHTO_RUINS_OF_ALPH_OMANYTE_CHAMBER_LOCAL_ID
    jr z, .alphLand390A
    ld hl, .alphData111390A
    cp JOHTO_RUINS_OF_ALPH_AERODACTYL_CHAMBER_LOCAL_ID
    jr z, .alphLand390A
    ld hl, .alphData112390A
    cp JOHTO_RUINS_OF_ALPH_HO_OH_CHAMBER_LOCAL_ID
    jr z, .alphLand390A
    ld hl, .alphData113390A
    cp JOHTO_RUINS_OF_ALPH_INNER_CHAMBER_LOCAL_ID
    jr z, .alphLand390A
    jp SoftReset
.alphLand390A
    ld a, JOHTO_RUINS_OF_ALPH_LOCAL_ID
    jp .land

.lighthouse389A
    ld a, JOHTO_OLIVINE_CITY_LOCAL_ID
    ld hl, .lighthouseData389A
    jp .land
.tin388A
    ld a, JOHTO_ECRUTEAK_CITY_LOCAL_ID
    ld hl, .tinData388A
    jp .land
.sprout387A
    ld a, JOHTO_VIOLET_CITY_LOCAL_ID
    ld hl, .sproutData387A
    jp .land
.silver385C
    ld a, JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    ld hl, .silverData385C
    jp .land
.victory383C
    ; Existing saves (zero signature) and southern entry return to Route26.
    ld a, [wEventFlags + EVENT_JOHTO_VICTORY_ESCAPE_NORTH_A / 8]
    and $c0
    cp $80 ; REF-383F: Route23 right mouth (#4)
    jr z, .victoryNorthRight383F
    cp $c0 ; REF-383E-compatible Route23 left mouth (#3)
    jr nz, .victorySouth383E
    ld hl, .victoryNorthData383E
    jr .victoryNorthLand383F
.victoryNorthRight383F
    ld hl, .victoryNorthRightData383F
.victoryNorthLand383F
    ld a, JOHTO_ROUTE_23_LOCAL_ID
    jp .land
.victorySouth383E
    ld a, JOHTO_ROUTE_26_LOCAL_ID
    ld hl, .victoryData383C
    jp .land
.dragon379B
    ld a, JOHTO_BLACKTHORN_CITY_LOCAL_ID
    ld hl, .dragonData379B
    jp .land
.land
    ld [wCurLocalMapID], a
    ld a, JOHTO_RUNTIME_MAP_HANDLE
    ld [wCurMap], a
    ld [wDestinationMap], a
    ld a, MAP_REGION_JOHTO
    ld [wCurRegion], a
    ld de, wCurrentTileBlockMapViewPointer
    ld c, 6
.copy
    ld a, [hli]
    ld [de], a
    inc de
    dec c
    jr nz, .copy
    ret
; Verified Route42 Gold CAVE mouths (10,5), (28,9), (46,7).
; Stand one tile south on FLOOR, not on the cave mouth itself.
.tohjoWestData380C
    FLYWARP_DATA 40, 6, 26
.tohjoEastData380C
    FLYWARP_DATA 40, 6, 36
.rocketData391A
    FLYWARP_DATA JOHTO_MAHOGANY_TOWN_WIDTH, 8, 11

.alphData109390A
    FLYWARP_DATA JOHTO_RUINS_OF_ALPH_WIDTH, 8, 14

.alphData110390A
    FLYWARP_DATA JOHTO_RUINS_OF_ALPH_WIDTH, 30, 2

.alphData111390A
    FLYWARP_DATA JOHTO_RUINS_OF_ALPH_WIDTH, 34, 16

.alphData112390A
    FLYWARP_DATA JOHTO_RUINS_OF_ALPH_WIDTH, 18, 3

.alphData113390A
    FLYWARP_DATA JOHTO_RUINS_OF_ALPH_WIDTH, 14, 10

.lighthouseData389A
    FLYWARP_DATA JOHTO_OLIVINE_CITY_WIDTH, 28, 29
.tinData388A
    FLYWARP_DATA JOHTO_ECRUTEAK_WIDTH, 8, 37
.sproutData387A
    FLYWARP_DATA JOHTO_VIOLET_CITY_WIDTH, 6, 23
.silverData385C
    FLYWARP_DATA 20, 12, 18
.victoryData383C
    FLYWARP_DATA 10, 6, 7
.victoryNorthData383E
    FLYWARP_DATA 10, 13, 9
.victoryNorthRightData383F
    FLYWARP_DATA 10, 13, 10
.dragonData379B
    FLYWARP_DATA JOHTO_BLACKTHORN_CITY_WIDTH, 2, 20
.mortarWestData
    FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 6, 10
.mortarCenterData
    FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 10, 28
.mortarEastData
    FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 8, 46
.route32Data
    FLYWARP_DATA JOHTO_ROUTE_32_WIDTH, 80, 6
.route33Data
    FLYWARP_DATA JOHTO_ROUTE_33_WIDTH, 10, 11
.ruinsNorthData
    FLYWARP_DATA JOHTO_RUINS_OF_ALPH_WIDTH, 20, 6
.ruinsSouthData
    FLYWARP_DATA JOHTO_RUINS_OF_ALPH_WIDTH, 28, 6
.azaleaIlexData
    FLYWARP_DATA JOHTO_SOUTH_AZALEATOWN_WIDTH, 10, 2
    FLYWARP_DATA JOHTO_SOUTH_AZALEATOWN_WIDTH, 11, 2
.route34Data
    FLYWARP_DATA JOHTO_SOUTH_ROUTE34_WIDTH, 37, 13
    FLYWARP_DATA JOHTO_SOUTH_ROUTE34_WIDTH, 37, 14
.azaleaWellData
    FLYWARP_DATA JOHTO_SOUTH_AZALEATOWN_WIDTH, 8, 31
.ecruteakData
    FLYWARP_DATA JOHTO_ECRUTEAK_WIDTH, 6, 5

.whirl376M
    ld a, [wEventFlags + JOHTO_WHIRL_ESCAPE_BYTE]
    and $1c
    ; Code is 4, 8, 12 or 16; map to index 0..3, each table row 6 bytes.
    rrca
    rrca
    dec a
    ld l, a
    ld h, 0
    add hl, hl
    ld d, h
    ld e, l
    add hl, hl
    add hl, de
    ld de, .whirlLandings376M
    add hl, de
    ld a, JOHTO_ROUTE_41_LOCAL_ID
    jp .land
.whirlLandings376M
    FLYWARP_DATA JOHTO_ROUTE_41_WIDTH, 18, 12
    FLYWARP_DATA JOHTO_ROUTE_41_WIDTH, 20, 36
    FLYWARP_DATA JOHTO_ROUTE_41_WIDTH, 38, 12
    FLYWARP_DATA JOHTO_ROUTE_41_WIDTH, 46, 36

; Only a real Route41 outdoor entry may write the saved anchor.
; Internal stairs/caves leave it intact even after Save/Continue.
JohtoWhirlEscapeRemember376M::
    ld a, d
    cp JOHTO_ROUTE_41_LOCAL_ID
    ret nz
    ld a, [wWarpedFromWhichWarp]
    cp 4
    jr nc, .invalid
    ld c, a
    ld b, 0
    ld hl, .targets
    add hl, bc
    ld a, [hl]
    cp e
    jr nz, .invalid
    ld a, c
    inc a
    add a, a
    add a, a
    or $60
    jr .save
.invalid
    xor a
.save
    ld b, a
    ld hl, wEventFlags + JOHTO_WHIRL_ESCAPE_BYTE
    ld a, [hl]
    and $83
    or b
    ld [hl], a
    ret
.targets
    db JOHTO_WHIRL_ISLAND_NW_LOCAL_ID, JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    db JOHTO_WHIRL_ISLAND_SW_LOCAL_ID, JOHTO_WHIRL_ISLAND_SE_LOCAL_ID

; Called only after stable map/region check. Both marker bits and one of
; four valid origins required; older saves must leave and reenter once.
JohtoWhirlEscapeAllowed376M::
    ld a, [wEventFlags + JOHTO_WHIRL_ESCAPE_BYTE]
    and $7c
    cp $64
    jr c, .deny
    cp $74
    jr nc, .deny
    scf
    ret
.deny
    and a
    ret

; REF-380C: Route27's actual source Warp #2 / #3. Source D, target E
; supplied by the registered Warp resolver. Clear an invalid/stale origin,
; and preserve every unrelated event bit in D846.
JohtoTohjoEscapeRemember380C::
    ld b, 0
    ld a, d
    cp JOHTO_ROUTE_27_LOCAL_ID
    jr nz, .store
    ld a, [wWarpedFromWhichWarp]
    cp 1
    jr z, .west
    cp 2
    jr nz, .store
    ld b, $30
    jr .store
.west
    ld b, $28
.store
    ld hl, wEventFlags + JOHTO_TOHJO_ESCAPE_BYTE
    ld a, [hl]
    and $c7
    or b
    ld [hl], a
    ret

JohtoTohjoEscapeAllowed380C::
    ld a, [wEventFlags + JOHTO_TOHJO_ESCAPE_BYTE]
    and $38
    cp $28
    jr z, .allow
    cp $30
    jr nz, .deny
.allow
    scf
    ret
.deny
    and a
    ret

; REF-383F: save exact Route23 lane, not just north/south.
; $00 south (legacy default), $c0 north-left (compatible with 383E),
; $80 north-right, $40 invalid -> south. Internal ladders/pit preserve source.
ASSERT EVENT_JOHTO_VICTORY_ESCAPE_NORTH_A % 8 == 6
ASSERT EVENT_JOHTO_VICTORY_ESCAPE_NORTH_B == EVENT_JOHTO_VICTORY_ESCAPE_NORTH_A + 1
JohtoVictoryEscapeRemember383E::
    ld a, d
    cp JOHTO_ROUTE_23_LOCAL_ID
    jr z, .north
    cp JOHTO_VICTORY_ROAD_GATE_LOCAL_ID
    ret nz
    ld a, [wWarpedFromWhichWarp]
    cp 4
    jr z, .south
    cp 5
    ret nz
.south
    ld b, 0
    jr .save
.north
    ld a, [wWarpedFromWhichWarp]
    cp 2
    jr z, .northLeft383F
    cp 3
    ret nz
    ld b, $80
    jr .save
.northLeft383F
    ld b, $c0
.save
    ld hl, wEventFlags + EVENT_JOHTO_VICTORY_ESCAPE_NORTH_A / 8
    ld a, [hl]
    and $3f
    or b
    ld [hl], a
    ret
