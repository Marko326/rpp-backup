"""REF-407A: independently registered contest park, gated entry and safe outward routes.
Static-only; deliberately does not implement the contest state machine or compile ROM.
"""
from pathlib import Path
import os, re, json, hashlib
from johto_gold_door_audit import GoldCollisionIndex
from johto_warp_field_entry_gate import active_ids, registered_routes
from johto_surf_coverage_audit import read_active_maps
ROOT=Path(__file__).resolve().parents[1]
K='JOHTO_NATIONAL_PARK_BUG_CONTEST_LOCAL_ID'
P='JOHTO_NATIONAL_PARK_LOCAL_ID'
S='JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID'
E='JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID'
ROWS=((18,33,0),(19,33,0),(47,10,0),(47,11,0))
def require(ok, msg):
    if not ok: raise AssertionError(msg)
def audit(root=ROOT, reference=None, overrides=None):
    root=Path(root); overrides=overrides or {}
    def read(p):return overrides[p] if p in overrides else (root/p).read_text()
    c=json.loads(read('tools/johto_park_contest_407a_contract.json'))
    gold=Path(reference or os.environ.get('GOLD_SOURCE_ROOT',''))
    require((gold/'data/maps/blocks.asm').is_file(),'Gold reference required')
    for name,h in c['source_sha256'].items():require(hashlib.sha256((gold/name).read_bytes()).hexdigest()==h,'Gold source hash '+name)
    blocks=read('data/johto_park_runtime_286.asm'); src=read('data/johto_pilot_source_resources.asm'); desc=read('data/johto_header_descriptors.asm'); assets=read('data/johto_pilot_runtime_assets.asm'); pilot=read('engine/johto_pilot_runtime.asm')
    ids=active_ids(read('data/johto_stable_id_slots.asm')); require(ids.get(107)==223 and ids.get(103)==23 and set(ids)==set(range(240)) and set(ids.values())==set(range(240)),'all Gold and Crystal extension IDs independently active')
    require('NationalPark_Blocks:\nNationalParkBugContest_Blocks:\n\tINCBIN "maps/NationalPark.blk"' in (gold/'data/maps/blocks.asm').read_text(),'Gold shared block identity')
    layout=(gold/'maps/NationalPark.blk').read_bytes(); require(len(layout)==540 and all((root/f'maps/johto_pilot/NationalPark.{v}.blk').read_bytes()==layout for v in ('gold','runtime')),'540 exact shared blocks')
    g=GoldCollisionIndex(gold);cells=g.cells('NationalParkBugContest'); require(cells==g.cells('NationalPark') and len(cells)==2160,'identical Gold 40x54 collision')
    roles=(root/'maps/johto_pilot/NationalPark.roles.bin').read_bytes(); require(len(roles)==2160,'live shared role grid')
    walkable={'FLOOR','LONG_GRASS','TALL_GRASS','WARP_CARPET_RIGHT','WARP_CARPET_DOWN'}
    require(all(roles[y*40+x]==(0 if v['role'] in walkable else 1) for (x,y),v in cells.items()),'live shared collision matches Gold walk/solid mapping')
    require('dw JohtoParkContestRuntimeHeader\n    db BANK(JohtoParkContestRuntimeHeader)\n' in desc and re.findall(r'(?m)^\s*dw (\w+)$', desc.split('JohtoHeaderDescriptors::',1)[1].split('JohtoHeaderDescriptorsEnd::',1)[0])[223]=='JohtoParkContestRuntimeHeader','independent slot descriptor')
    require(f'db MAP_REGION_JOHTO, {K}, JOHTO_NATIONAL_PARK_WIDTH, JOHTO_NATIONAL_PARK_HEIGHT\n    dw JohtoParkGoldBlocks\n    db BANK(JohtoParkGoldBlocks)' in src,'shared source descriptor')
    require(f'JohtoParkContestDescriptor::\n    db {K}, JOHTO_PARK, JOHTO_NATIONAL_PARK_WIDTH, JOHTO_NATIONAL_PARK_HEIGHT\n    dw JohtoParkBlocks\n    db BANK(JohtoParkBlocks)' in assets and f'cp {K}\n    jp z, .parkContest407A' in assets and '.parkContest407A\n    ld hl, JohtoParkContestDescriptor\n    jp .valid' in assets,'independent runtime resource resolver')
    require('JohtoParkContestRuntimeHeader::\n    db JOHTO_PARK\n    db JOHTO_NATIONAL_PARK_HEIGHT, JOHTO_NATIONAL_PARK_WIDTH\n    dw JohtoParkBlocks\n    dw JohtoParkTextPointers\n    dw JohtoParkLocalScript\n    db 0\n    dw JohtoParkContestRuntimeObjects' in blocks,'shared runtime geometry, independent objects')
    obj=blocks.split('JohtoParkContestRuntimeObjects::',1)[1]; require(re.findall(r'^    db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR$',obj,re.M)==[tuple(map(str,row)) for row in ROWS] and 'db $00\n    db 4' in obj,'exact four return warp objects')
    src_warps=re.findall(r'warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',(gold/'maps/NationalParkBugContest.asm').read_text()); require(src_warps==[(str(x),str(y),E.removeprefix('JOHTO_').removesuffix('_LOCAL_ID') if i<2 else S.removeprefix('JOHTO_').removesuffix('_LOCAL_ID'),'1') for i,(y,x,_) in enumerate(ROWS)],'original exit ordinals')
    require(all(cells[x,y]['role']==('WARP_CARPET_RIGHT' if i<2 else 'WARP_CARPET_DOWN') for i,(y,x,_) in enumerate(ROWS)),'outward carpet roles')
    routes=registered_routes(pilot); expected={f'MAP_REGION_JOHTO,{K},{i},MAP_REGION_JOHTO,{E if i<2 else S}' for i in range(4)}
    require(len(routes)==len(set(routes))==814 and {x for x in routes if K in x.split(',')}==expected,'outward only; no unauthorized contest ingress')
    for gate,ordinals in ((E,(0,1)),(S,(0,1))):
        require(all(f'MAP_REGION_JOHTO,{gate},{i},MAP_REGION_JOHTO,{P}' in routes for i in ordinals),'normal gate routes retained')
    require('db 4, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR' in blocks and 'db 0, 3, 2, JOHTO_REGISTERED_WARP_SELECTOR' in blocks,'gate #1 arrival coordinates retained')
    for path,targets in [('engine/johto_pilot_runtime.asm',[('jp','.southClosedEdge',1),('jr','.newNorthSouthMap',5)]),('engine/johto_south_geometry.asm',[('jp','.NationalPark',1),('jp','.park',1)]),('engine/johto_south_portals.asm',[('jp','.park',2)]),('engine/johto_land_collision_gateway_272.asm',[('jr','.activeSouthMap',1)])]:
        for j,l,n in targets:require(read(path).count(f'cp {K}\n    {j} z, {l}\n    cp {P}\n    {j} z, {l}')==n,'shared physical dispatch '+path+' '+l)
    portal=read('engine/johto_south_portals.asm'); after=portal.split('JohtoSouthPortalAfterStep::',1)[1].split('JohtoSouthPortalCollisionExit::',1)[0]; body=after.split('\n.park\n',1)[1].split('\n.parkSouthGate\n',1)[0]
    require(body=='''    ld a, [wPlayerDirection]
    cp PLAYER_DIR_RIGHT
    jr nz, .parkSouth
    ld a, [wXCoord]
    cp 33
    ret nz
    ld a, [wYCoord]
    cp 18
    jp z, .carpet
    cp 19
    jp z, .carpet
    ret
.parkSouth
    cp PLAYER_DIR_DOWN
    ret nz
    ld a, [wYCoord]
    cp 47
    ret nz
    ld a, [wXCoord]
    cp 10
    jp z, .carpet
    cp 11
    jp z, .carpet
    ret''','only exact outward direction and position')
    require('johto_map_profile 1, 18, MUSIC_SAFARI_ZONE, 0 ; slot223 contest park' in pilot and 'db MUSIC_GBP_GSC_BUG_CATCHING_CONTEST ; slot223' in read('engine/menu/options_menu.asm'),'distinct contest music and park landmark')
    require(f'cp {K}\n\tjp z, .johtoPark' in read('engine/overworld/map_name_sign.asm') and 'db 18 ; slot223 contest park shares landmark' in read('engine/fly_town_map_helpers.asm'),'park sign and shared landmark')
    require(c['original_entry']['days']==['TUESDAY','THURSDAY','SATURDAY'] and c['original_entry']['daily_flag']=='ENGINE_DAILY_BUG_CONTEST' and c['original_entry']['timer']=='ENGINE_BUG_CONTEST_TIMER','original entry requirements documented')
    # Guard both Gold scripts: a physical gate crossing is not contest enrollment.
    for gate,pos in (('Route35NationalParkGate','10, 47'),('Route36NationalParkGate','33, 18')):
        script=(gold/f'maps/{gate}.asm').read_text();require(all(x in script for x in ('TUESDAY','THURSDAY','SATURDAY','checkflag ENGINE_DAILY_BUG_CONTEST','yesorno','special ContestDropOffMons','setflag ENGINE_BUG_CONTEST_TIMER','special GiveParkBalls',f'warp NATIONAL_PARK_BUG_CONTEST, {pos}')),'Gold entry contract '+gate)
    return dict(maps=1,blocks=540,roles=2160,return_routes=4,ingress=0,registered_gold=222)
if __name__=='__main__':print('PASS',audit())
