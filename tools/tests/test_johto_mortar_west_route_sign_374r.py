"""REF-374R: no duplicate gate sign; allow a popup on physical cave map change."""
from tools.rpp_version import replace_active_db
from pathlib import Path
import sys
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_mortar_west_route_sign_374r_audit import verify


def test_source_and_gold_west_route():
    assert len(verify(ROOT)) >= 20


@pytest.mark.parametrize('path,old,new', [
    ('engine/overworld/map_name_sign.asm',
     'ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE',
     'ld b, MAP_NAME_SIGN_MORTAR_INSIDE'),
    ('engine/overworld/map_name_sign.asm',
     'ld b, MAP_NAME_SIGN_MORTAR_INSIDE',
     'ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE'),
    ('engine/overworld/map_name_sign.asm',
     'cp JOHTO_RUNTIME_MAP_HANDLE\n\tjr nz, .legacyIdentityKey',
     'cp ROUTE_1\n\tjr nz, .legacyIdentityKey'),
    ('engine/overworld/map_name_sign.asm',
     'cp MAP_REGION_JOHTO\n\tjr nz, .legacyIdentityKey',
     'cp MAP_REGION_KANTO\n\tjr nz, .legacyIdentityKey'),
    ('data/johto_mount_mortar_stage/mount_mortar_1f_inside_runtime.asm',
     'db 47, 11, 4, JOHTO_REGISTERED_WARP_SELECTOR',
     'db 48, 11, 4, JOHTO_REGISTERED_WARP_SELECTOR'),
    ('data/game_version.asm','db "REF-376@"','db "REF-BAD@"'),
])
def test_mutation_caught(path,old,new):
    source=(ROOT/path).read_text()
    # The release and its next development candidate share this geometry contract.
    assert path == 'data/game_version.asm' or old in source
    with pytest.raises(AssertionError):
        verify(ROOT,{path:(replace_active_db(source, new) if path == 'data/game_version.asm' else source.replace(old,new,1)).encode()})


def test_real_gold_role_corruption_caught():
    path='data/johto_mount_mortar_stage/MountMortar1FInside.gold_roles.bin'
    blob=bytearray((ROOT/path).read_bytes())
    assert blob[46*40+11]==0
    blob[46*40+11]=1
    with pytest.raises(AssertionError):verify(ROOT,{path:bytes(blob)})


def test_all_active_map_sign_policies_registered():
    # A new active cave map must be present in the existing fail-closed
    # landmark contract, not only in the new local Mt Mortar audit.
    import json
    from johto_map_name_sign_audit import audit
    result=audit(ROOT)
    assert result['status']=='PASS_STATIC_ONLY', result['errors']
    contract=json.loads((ROOT/'tools/johto_map_name_sign_contracts.json').read_text())
    assert len(contract['active_maps'])==244
    assert [row['id'] for row in contract['active_maps'][70:140]]==[
        'JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
        'JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID',
        'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',
        'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_NW_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_NE_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_SW_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_SE_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID',
        'JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID',
        'JOHTO_DRAGONS_DEN_1F_LOCAL_ID',
        'JOHTO_DRAGONS_DEN_B1F_LOCAL_ID',
        'JOHTO_DRAGON_SHRINE_LOCAL_ID',
        'JOHTO_ROUTE_27_LOCAL_ID',
        'JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID',
        'JOHTO_TOHJO_FALLS_LOCAL_ID',
        'JOHTO_ROUTE_26_LOCAL_ID',
        'JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID',
        'JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID',
        'JOHTO_VICTORY_ROAD_GATE_LOCAL_ID',
        'JOHTO_VICTORY_ROAD_LOCAL_ID',
        'JOHTO_ROUTE_23_LOCAL_ID',
        'JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID',
        'JOHTO_WILLS_ROOM_LOCAL_ID',
        'JOHTO_KOGAS_ROOM_LOCAL_ID',
        'JOHTO_BRUNOS_ROOM_LOCAL_ID',
        'JOHTO_KARENS_ROOM_LOCAL_ID',
        'JOHTO_LANCES_ROOM_LOCAL_ID',
        'JOHTO_HALL_OF_FAME_LOCAL_ID',
        'JOHTO_ROUTE_28_LOCAL_ID',
        'JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID',
        'JOHTO_SILVER_CAVE_POKECENTER_1F_LOCAL_ID',
        'JOHTO_ROUTE_28_STEEL_WING_HOUSE_LOCAL_ID',
        'JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID',
        'JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID',
        'JOHTO_SILVER_CAVE_ROOM_3_LOCAL_ID',
        'JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID',
        'JOHTO_SPROUT_TOWER_1F_LOCAL_ID',
        'JOHTO_SPROUT_TOWER_2F_LOCAL_ID',
        'JOHTO_SPROUT_TOWER_3F_LOCAL_ID',
        'JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID',
        'JOHTO_ECRUTEAK_TIN_TOWER_BACK_ENTRANCE_LOCAL_ID',
    ] + [f'JOHTO_TIN_TOWER_{i}F_LOCAL_ID' for i in range(1,10)] + ['JOHTO_TIN_TOWER_ROOF_LOCAL_ID'] + [f'JOHTO_OLIVINE_LIGHTHOUSE_{i}F_LOCAL_ID' for i in range(1,7)] + [f'JOHTO_RUINS_OF_ALPH_{k}_LOCAL_ID' for k in ('RESEARCH_CENTER','KABUTO_CHAMBER','OMANYTE_CHAMBER','AERODACTYL_CHAMBER','HO_OH_CHAMBER','INNER_CHAMBER')] + ['JOHTO_MAHOGANY_MART_1F_LOCAL_ID'] + [f'JOHTO_TEAM_ROCKET_BASE_B{i}F_LOCAL_ID' for i in range(1,4)]
    assert [row['id'] for row in contract['active_maps'][140:224]] == [
        'JOHTO_RADIO_TOWER_1F_LOCAL_ID', 'JOHTO_RADIO_TOWER_2F_LOCAL_ID',
        'JOHTO_RADIO_TOWER_3F_LOCAL_ID', 'JOHTO_RADIO_TOWER_4F_LOCAL_ID',
        'JOHTO_RADIO_TOWER_5F_LOCAL_ID', 'JOHTO_GOLDENROD_UNDERGROUND_LOCAL_ID',
        'JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID',
        'JOHTO_GOLDENROD_DEPT_STORE_B1F_LOCAL_ID', 'JOHTO_GOLDENROD_UNDERGROUND_WAREHOUSE_LOCAL_ID',
        'JOHTO_GOLDENROD_DEPT_STORE_1F_LOCAL_ID', 'JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID',
        'JOHTO_GOLDENROD_DEPT_STORE_3F_LOCAL_ID', 'JOHTO_GOLDENROD_DEPT_STORE_4F_LOCAL_ID',
        'JOHTO_GOLDENROD_DEPT_STORE_5F_LOCAL_ID', 'JOHTO_GOLDENROD_DEPT_STORE_6F_LOCAL_ID',
        'JOHTO_GOLDENROD_DEPT_STORE_ELEVATOR_LOCAL_ID', 'JOHTO_OLIVINE_PORT_LOCAL_ID',
        'JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID', 'JOHTO_VERMILION_PORT_LOCAL_ID',
        'JOHTO_FAST_SHIP_1F_LOCAL_ID', 'JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID',
        'JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID', 'JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID',
        'JOHTO_FAST_SHIP_B1F_LOCAL_ID', 'JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID',
        'JOHTO_VIOLET_GYM_LOCAL_ID', 'JOHTO_AZALEA_GYM_LOCAL_ID', 'JOHTO_GOLDENROD_GYM_LOCAL_ID',
        'JOHTO_ECRUTEAK_GYM_LOCAL_ID', 'JOHTO_CIANWOOD_GYM_LOCAL_ID', 'JOHTO_OLIVINE_GYM_LOCAL_ID',
        'JOHTO_MAHOGANY_GYM_LOCAL_ID', 'JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID',
        'JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID', 'JOHTO_ELMS_LAB_LOCAL_ID',
        'JOHTO_PLAYERS_HOUSE_1F_LOCAL_ID', 'JOHTO_PLAYERS_HOUSE_2F_LOCAL_ID',
        'JOHTO_PLAYERS_NEIGHBORS_HOUSE_LOCAL_ID', 'JOHTO_ELMS_HOUSE_LOCAL_ID',
        'JOHTO_CHERRYGROVE_MART_LOCAL_ID', 'JOHTO_CHERRYGROVE_GYM_SPEECH_HOUSE_LOCAL_ID',
        'JOHTO_CHERRYGROVE_EVOLUTION_SPEECH_HOUSE_LOCAL_ID', 'JOHTO_ROUTE_30_BERRY_HOUSE_LOCAL_ID',
        'JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID', 'JOHTO_VIOLET_MART_LOCAL_ID',
        'JOHTO_EARLS_POKEMON_ACADEMY_LOCAL_ID', 'JOHTO_VIOLET_NICKNAME_SPEECH_HOUSE_LOCAL_ID',
        'JOHTO_VIOLET_KYLES_HOUSE_LOCAL_ID', 'JOHTO_CHARCOAL_KILN_LOCAL_ID',
        'JOHTO_AZALEA_MART_LOCAL_ID', 'JOHTO_KURTS_HOUSE_LOCAL_ID',
        'JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID', 'JOHTO_GOLDENROD_HAPPINESS_RATER_LOCAL_ID',
        'JOHTO_BILLS_FAMILYS_HOUSE_LOCAL_ID', 'JOHTO_GOLDENROD_MAGNET_TRAIN_STATION_LOCAL_ID',
        'JOHTO_GOLDENROD_FLOWER_SHOP_LOCAL_ID', 'JOHTO_GOLDENROD_PP_SPEECH_HOUSE_LOCAL_ID',
        'JOHTO_GOLDENROD_NAME_RATER_LOCAL_ID', 'JOHTO_GOLDENROD_GAME_CORNER_LOCAL_ID',
        'JOHTO_DAY_CARE_LOCAL_ID', 'JOHTO_ECRUTEAK_LUGIA_SPEECH_HOUSE_LOCAL_ID',
        'JOHTO_DANCE_THEATER_LOCAL_ID', 'JOHTO_ECRUTEAK_MART_LOCAL_ID',
        'JOHTO_ECRUTEAK_ITEMFINDER_HOUSE_LOCAL_ID', 'JOHTO_OLIVINE_TIMS_HOUSE_LOCAL_ID',
        'JOHTO_OLIVINE_HOUSE_BETA_LOCAL_ID', 'JOHTO_OLIVINE_PUNISHMENT_SPEECH_HOUSE_LOCAL_ID',
        'JOHTO_OLIVINE_GOOD_ROD_HOUSE_LOCAL_ID', 'JOHTO_OLIVINE_CAFE_LOCAL_ID',
        'JOHTO_OLIVINE_MART_LOCAL_ID', 'JOHTO_ROUTE_39_BARN_LOCAL_ID',
        'JOHTO_ROUTE_39_FARMHOUSE_LOCAL_ID', 'JOHTO_MANIAS_HOUSE_LOCAL_ID',
        'JOHTO_CIANWOOD_PHARMACY_LOCAL_ID', 'JOHTO_CIANWOOD_PHOTO_STUDIO_LOCAL_ID',
        'JOHTO_CIANWOOD_LUGIA_SPEECH_HOUSE_LOCAL_ID',
        'JOHTO_MAHOGANY_RED_GYARADOS_SPEECH_HOUSE_LOCAL_ID',
        'JOHTO_LAKE_OF_RAGE_HIDDEN_POWER_HOUSE_LOCAL_ID', 'JOHTO_LAKE_OF_RAGE_MAGIKARP_HOUSE_LOCAL_ID',
        'JOHTO_BLACKTHORN_DRAGON_SPEECH_HOUSE_LOCAL_ID', 'JOHTO_BLACKTHORN_EMYS_HOUSE_LOCAL_ID',
        'JOHTO_BLACKTHORN_MART_LOCAL_ID', 'JOHTO_MOVE_DELETERS_HOUSE_LOCAL_ID',
        'JOHTO_NATIONAL_PARK_BUG_CONTEST_LOCAL_ID',
    ]
