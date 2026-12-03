"""Active Victory Road source contract, not a ROM execution test."""
from pathlib import Path
import sys, os, json, re
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_victory_road_383b_runtime import audit, STAGE
from johto_warp_field_entry_gate import active_ids, registered_routes

def test_active_victory_road():
    assert audit(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))==16
    assert active_ids((ROOT/'data/johto_stable_id_slots.asm').read_text())[206]==92
    for path, token in [('data/johto_header_descriptors.asm','dw JohtoVictoryRoadRuntimeHeader383B'),('data/johto_pilot_source_resources.asm','dw JohtoVictoryRoadOriginal383C'),('data/johto_pilot_runtime_assets.asm','dw JohtoVictoryRoadBlocks383B'),('engine/johto_pilot_runtime.asm','jp z, JohtoVictoryRoadModeGateway383C'),('engine/johto_land_collision_gateway_272.asm','callab JohtoVictoryRoadLand383C'),('engine/overworld/ledges.asm','JohtoVictoryRoadGoldHops383C::'),('data/johto_burned_tower/REF348_b1f_runtime.asm','cp JOHTO_VICTORY_ROAD_LOCAL_ID'),('home/rom0_relief_349.asm','callab JohtoVictoryRoadBike383C')]:
        assert token in (ROOT/path).read_text(),path
    routes=registered_routes((ROOT/'engine/johto_pilot_runtime.asm').read_text())
    assert len(routes)==312
    assert all(r.split(',')[3]=='MAP_REGION_JOHTO' for r in routes if 'JOHTO_VICTORY_ROAD_LOCAL_ID' in r.split(','))

def test_reachable_cave_can_return_south():
    # Model directed moves + source-only automatic warps; no ROM/CPU claim.
    m=(ROOT/STAGE/'VictoryRoad.runtime_move_masks.bin').read_bytes()
    ws=json.loads((ROOT/STAGE/'REF383A_source_contract.json').read_text())['editions']['gold']['warps']
    warps={w['y']*20+w['x']:ws[w['ordinal']-1]['y']*20+ws[w['ordinal']-1]['x'] for w in ws[1:8]}
    start=67*20+9
    graph={}
    for i,mask in enumerate(m):
        edges=[]
        for d,dx,dy in [(1,1,0),(2,-1,0),(4,0,1),(8,0,-1)]:
            n=1 if mask&d else 2 if mask&(d<<4) else 0
            if not n:continue
            x,y=i%20+dx*n,i//20+dy*n
            assert 0<=x<20 and 0<=y<72
            j=y*20+x;edges.append(warps.get(j,j))
        graph[i]=edges
    def reachable(g):
        seen={start}; todo=[start]
        while todo:
            for j in g[todo.pop()]:
                if j not in seen:seen.add(j);todo.append(j)
        return seen
    rev={i:[] for i in graph}
    for i,edges in graph.items():
        for j in edges:rev[j].append(i)
    assert reachable(graph)<=reachable(rev)


def check_victory_escape_outdoor(source):
    branch = source.split('\n.victory383C\n', 1)[1].split('\n.dragon379B\n', 1)[0]
    instructions = [line.split(';', 1)[0].strip() for line in branch.splitlines()]
    assert [line for line in instructions if line] == [
        'ld a, [wEventFlags + EVENT_JOHTO_VICTORY_ESCAPE_NORTH_A / 8]', 'and $c0', 'cp $80', 'jr z, .victoryNorthRight383F', 'cp $c0', 'jr nz, .victorySouth383E', 'ld hl, .victoryNorthData383E', 'jr .victoryNorthLand383F', '.victoryNorthRight383F', 'ld hl, .victoryNorthRightData383F', '.victoryNorthLand383F', 'ld a, JOHTO_ROUTE_23_LOCAL_ID', 'jp .land', '.victorySouth383E', 'ld a, JOHTO_ROUTE_26_LOCAL_ID', 'ld hl, .victoryData383C', 'jp .land']
    data = source.split('\n.victoryData383C\n', 1)[1].split('\n.dragonData379B\n', 1)[0]
    assert re.fullmatch(r'\s*FLYWARP_DATA 10, 6, 7\s*\.victoryNorthData383E\s*FLYWARP_DATA 10, 13, 9\s*\.victoryNorthRightData383F\s*FLYWARP_DATA 10, 13, 10\s*', data)


def test_victory_escape_outdoor_landing():
    source = (ROOT/'engine/johto_escape_374g.asm').read_text()
    check_victory_escape_outdoor(source)
    assert 'cp JOHTO_VICTORY_ROAD_LOCAL_ID\n    jp z, .victory383C' in source
    route = ROOT/'data/johto_route26_stage'
    contract = json.loads((route/'REF381A_crystal_contract.json').read_text())
    roles = contract['role_encoding']
    grid = (route/'Route26.crystal_roles.bin').read_bytes()
    assert len(grid) == 20*108
    assert roles[grid[5*20+7]] == 'DOOR'
    assert roles[grid[6*20+7]] == 'FLOOR'
    original = (route/'Route26.crystal.blk').read_bytes()
    runtime = (route/'Route26.runtime.blk').read_bytes()
    for y in (5, 6):
        i = (y//2)*10+7//2
        assert original[i] == runtime[i]
    header = (route/'REF381D_connections.asm').read_text()
    assert 'JohtoRoute26ConnectedHeader381D::\n    db JOHTO_PILOT\n    db 54, 10' in header
    assert 'db 5, 7, 2, JOHTO_REGISTERED_WARP_SELECTOR' in header
    assert not re.search(r'^\s*db 6, 7,', header.split('JohtoRoute26ConnectedObjects381D::',1)[1].split('ASSERT',1)[0], re.M)


@pytest.mark.parametrize('old,new', [
    ('ld a, JOHTO_ROUTE_26_LOCAL_ID\n    ld hl, .victoryData383C', 'ld a, JOHTO_VICTORY_ROAD_GATE_LOCAL_ID\n    ld hl, .victoryData383C'),
    ('FLYWARP_DATA 10, 6, 7', 'FLYWARP_DATA 10, 5, 7'),
    ('FLYWARP_DATA 10, 6, 7', 'FLYWARP_DATA 10, 1, 9'),
])
def test_reject_victory_escape_wrong_landing(old,new):
    source = (ROOT/'engine/johto_escape_374g.asm').read_text()
    assert old in source
    with pytest.raises(AssertionError):
        check_victory_escape_outdoor(source.replace(old,new,1))
