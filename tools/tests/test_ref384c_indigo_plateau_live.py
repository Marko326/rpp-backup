"""REF-384C: live integration, source-only; no device/CPU execution claim."""
from pathlib import Path
import sys, os
import pytest
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'tools'))
from johto_indigo_plateau_384b_runtime import audit, LOBBY, ROUTE, STAGE, NAME
from johto_warp_field_entry_gate import active_ids, registered_routes
from johto_surf_coverage_audit import read_active_maps
from johto_route26_381b_runtime import body, instructions


def check_route_policy(text):
    assert body(text,'JohtoRoute23Mode383E') == instructions('''ld e, 1
    ld a, [wYCoord]
    cp 5
    ret nz
    ld a, [wXCoord]
    cp 9
    jr z, .door
    cp 10
    ret nz
    .door
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret nz
    ld e, 2
    ret''')
    assert body(text,'JohtoRoute23Arrival383E') == instructions('''ld e, 0
    ld a, [wYCoord]
    cp 5
    ret nz
    ld a, [wXCoord]
    cp 9
    jr z, .door
    cp 10
    ret nz
    .door
    ld e, D_DOWN
    ret''')
    assert 'INCBIN "data/johto_indigo_plateau_stage/Route23.lobby_candidate_move_masks.bin"' in text


def test_live_lobby():
    assert audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))==117
    ids=active_ids((ROOT/'data/johto_stable_id_slots.asm').read_text());assert len(ids)==112 and ids[215]==94
    assert read_active_maps(ROOT)[94]['map']=='IndigoPlateauPokecenter1F'
    pilot=(ROOT/'engine/johto_pilot_runtime.asm').read_text();routes=registered_routes(pilot)
    assert len(routes)==342
    assert {v for v in routes if LOBBY in v.split(',') and 'JOHTO_WILLS_ROOM_LOCAL_ID' not in v.split(',')}=={f'MAP_REGION_JOHTO,{src},{i},MAP_REGION_JOHTO,{dst}' for src,dst in ((LOBBY,ROUTE),(ROUTE,LOBBY)) for i in (0,1)}
    for name,helper in [('JohtoPilotIsClosedOutdoorEdge','JohtoIndigoPlateauEdgeGateway384C'),('JohtoPilotGateDoorWarpMatched','JohtoIndigoPlateauModeGateway384C'),('JohtoPilotGateExteriorCollisionAllowed','JohtoIndigoPlateauCarpetGateway384C'),('JohtoPilotGateCollisionExitAllowed','JohtoIndigoPlateauCarpetGateway384C')]:
        assert f'cp {LOBBY}\n    jp z, {helper}' in pilot.split(name+'::',1)[1]
    assert f'cp {LOBBY}\n    ret z\n    cp {ROUTE}\n    jp z, JohtoRoute23ArrivalGateway383E' in pilot
    assert 'johto_map_profile 0, 45, MUSIC_INDIGO_PLATEAU, 0 ; slot94' in pilot
    assert 'JohtoIndigoPlateauModeGateway384C::\n    ld e, 1\n    ld a, [wYCoord]\n    cp 3' in pilot
    assert f'cp {LOBBY}\n    ret z\n    cp {ROUTE}\n    ret z' in pilot
    for path,token in [('data/johto_header_descriptors.asm','dw JohtoIndigoPlateauRuntimeHeader384B'),('data/johto_pilot_source_resources.asm','dw JohtoIndigoPlateauBlocks384B'),('data/johto_pilot_runtime_assets.asm','dw JohtoIndigoPlateauBlocks384B'),('engine/johto_land_collision_gateway_272.asm','callab JohtoIndigoPlateauLandState384C'),('data/tileset_headers.asm','tileset JohtoIndigoPlateauMetatiles384B, JohtoIndigoPlateauGFX384B'),('engine/overworld/clear_variables.asm','cp JOHTO_INDIGO_PLATEAU\n    jr z, .resetLeague384H'),('engine/fly_town_map_helpers.asm','db 45 ; slot94 Indigo Plateau'),('engine/johto_violet_field_skills.asm','cp JOHTO_INDIGO_PLATEAU\n    jp z, .shore')]:
        assert token in (ROOT/path).read_text(),path
    assert 'db MUSIC_GBP_GSC_INDIGO_PLATEAU ; slot94 Indigo Plateau lobby' in (ROOT/'engine/menu/options_menu.asm').read_text()
    assert 'INCLUDE "data/johto_indigo_plateau_stage/pokecenter.gold_palette_map.asm"' in (ROOT/'color/data/map_palette_assignments.asm').read_text()
    check_route_policy((ROOT/'data/johto_route23_stage/REF383E_runtime.asm').read_text())
    # Closed stairs are real original object ordinals but have neither a live
    # route nor a permitted movement edge. Both lanes remain individually usable.
    m=(ROOT/STAGE/(NAME+'.runtime_move_masks.bin')).read_bytes()
    for x,y in ((0,13),(14,3)):assert m[y*18+x]==0
    for x in (5,6):assert m[13*18+x]&8 and not m[13*18+x]&4
    route=(ROOT/STAGE/'Route23.lobby_candidate_move_masks.bin').read_bytes()
    for x in (9,10):assert route[5*20+x]==4 and route[6*20+x]&8
    assert (ROOT/'data/bike_riding_tilesets.asm').read_text().find('JOHTO_INDIGO_PLATEAU')==-1


@pytest.mark.parametrize('old,new',[('cp PLAYER_DIR_UP','cp PLAYER_DIR_DOWN'),('ld e, D_DOWN','ld e, D_UP'),('cp 9\n    jr z, .door','cp 8\n    jr z, .door'),('Route23.lobby_candidate_move_masks.bin','Route23.move_masks.bin')])
def test_route_policy_rejects_faults(old,new):
    t=(ROOT/'data/johto_route23_stage/REF383E_runtime.asm').read_text();assert old in t
    # Replace in exact mode section for direction (land contains another UP check).
    if old=='cp PLAYER_DIR_UP':
        start=t.index('JohtoRoute23Mode383E::');t=t[:start]+t[start:].replace(old,new,1)
    else:t=t.replace(old,new,1)
    with pytest.raises(AssertionError):check_route_policy(t)
