; REF-393B: input WRAM bank 0/1, return E=BG family or 0; preserve D.
; Bankswitch destroys BC and A on return, so E carries the result.
JohtoBGFamily393B::
    ld e, 0
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jp nz, .done
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jp nz, .done
    ld a, [wCurLocalMapID]
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jr nz, .checkIndoor393B
    ld a, JOHTO_DARK_CAVE ; Gold NITE colors, retain JOHTO tile assignments
    ld e, a
    jr .done
.checkIndoor393B
    ; Same graphics do not imply the same original map environment.
    cp JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_VIOLET_GYM_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_AZALEA_GYM_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_GOLDENROD_GYM_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_ECRUTEAK_GYM_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_CIANWOOD_GYM_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_OLIVINE_GYM_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_MAHOGANY_GYM_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID
    jp z, .indoor393B
    cp JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_FAST_SHIP_1F_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_FAST_SHIP_B1F_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID
    jr z, .indoor393B
    cp JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID
    jr z, .dungeon393B
    cp JOHTO_TIN_TOWER_ROOF_LOCAL_ID
    jp nz, .done
    ld e, JOHTO_PILOT ; outdoor DAY preview (time cycling remains deferred)
    jr .done
.indoor393B
    ld e, JOHTO_GATE ; exact Gold indoor BG slots 0-6
    jr .done
.dungeon393B
    ld e, JOHTO_ALPH_RUINS ; exact Gold dungeon DAY BG slots 0-6
.done
    ret
