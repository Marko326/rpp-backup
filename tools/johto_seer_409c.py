#!/usr/bin/env python3
"""Crystal Seer house: localized layout, existing Gold graphics, exact routes."""
import hashlib,json,os,re
from pathlib import Path
from johto_gyms_396a import require,objects
from johto_png_assets import read_asset
from johto_warp_field_entry_gate import active_ids,registered_routes,trace_arrival
from johto_ecruteak_402a import ROLES
from johto_west_sea_runtime_gate_299 import _mask_roles
ROOT=Path(__file__).resolve().parents[1]
ST=Path('data/johto_cianwood_stage')
CITY='JOHTO_CIANWOOD_CITY_LOCAL_ID'; HOUSE='JOHTO_POKE_SEERS_HOUSE_LOCAL_ID'
BASE=Path('maps/johto_pilot/CianwoodCity')
SHARED=Path('data/johto_silver_cave_stage')
def sha(b): return hashlib.sha256(b).hexdigest()
def coll(p): return [tuple(x.strip() for x in row.split(',')) for row in re.findall(r'^\s*tilecoll\s+([^;\n]+)',p.read_text(),re.M)]
def reference_cells(root):
    blk=(root/ST/'PokeSeersHouse.crystal.blk').read_bytes(); c=coll(root/SHARED/'house.gold_collision.asm')
    return {(x,y):dict(x=x,y=y,block_id=blk[y//2*4+x//2],role=c[blk[y//2*4+x//2]][2*(y%2)+x%2]) for y in range(8) for x in range(8)}
def audit(root=ROOT,reference=None):
    root=Path(root); c=json.loads((root/ST/'seer409c_contract.json').read_text()); require(c['schema']=='ref409c-seer-gold-priority-v1','schema')
    for p,h in c['asset_hashes'].items(): require(sha(read_asset(root/p))==h,'asset '+p)
    old=(root/BASE.with_suffix('.gold.blk')).read_bytes(); new=(root/BASE.with_suffix('.runtime.blk')).read_bytes(); roles=(root/BASE.with_suffix('.roles.bin')).read_bytes()
    changes=[dict(x=i%15,y=i//15,gold=a,crystal=b) for i,(a,b) in enumerate(zip(old,new)) if a!=b]
    require(len(old)==len(new)==405 and len(changes)==8 and changes==c['city_changed_blocks'],'localized eight blocks')
    require(len(roles)==1620 and roles.count(2)==519 and roles[17*30+5]==1 and roles[18*30+5]==0 and roles[17*30+9]==0,'water/entry/rock')
    oldroles=_mask_roles((root/BASE.with_suffix('.mature_blocked_mask.bin')).read_bytes(),(root/BASE.with_suffix('.mature_water_mask.bin')).read_bytes(),30,54)
    affected={(2*v['x']+dx,2*v['y']+dy) for v in changes for dx in (0,1) for dy in (0,1)}
    require(all((a==2)==(b==2) and (a==b or (i%30,i//30) in affected) for i,(a,b) in enumerate(zip(oldroles,roles))),'all water and unaffected roles unchanged')
    require([[i%30,i//30] for i,(a,b) in enumerate(zip(oldroles,roles)) if a==0 and b==1]==c['previously_passable_now_blocked'],'exact old-save position warning')
    cells=reference_cells(root); grid=bytes(ROLES.index(v['role']) for v in cells.values()); require(grid==(root/ST/'PokeSeersHouse.gold_roles.bin').read_bytes(),'Gold collision grid')
    require({(x,y) for (x,y),v in cells.items() if v['role']=='WARP_CARPET_DOWN'}=={(2,7),(3,7)},'exact exit carpets')
    require(all(cells[x,6]['role']=='FLOOR' for x in (2,3)),'interior entry floor')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text(); west=(root/'data/johto_west_runtime_297.asm').read_text(); vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text(); fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text()
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text()); rr=registered_routes(pilot); require(len(ids)==244 and ids[225]==225 and len(rr)==len(set(rr))==835,'roster/routes')
    require({v for v in rr if HOUSE in v.split(',')}=={f'MAP_REGION_JOHTO,{a},{i},MAP_REGION_JOHTO,{b}' for a,i,b in [(CITY,6,HOUSE),(HOUSE,0,CITY),(HOUSE,1,CITY)]},'exact house routes')
    rt=(root/ST/'runtime.asm').read_text(); sea=(root/'data/johto_west_sea_runtime_299.asm').read_text()
    require(objects(sea,'JohtoCianwoodRuntimeObjects')==[(43,23,0),(43,8,0),(41,17,0),(47,15,0),(31,9,0),(37,15,0),(17,5,0)],'old doors unchanged; append house')
    require(objects(rt,'JohtoPokeSeersHouseRuntimeObjects')==[(7,2,6),(7,3,6)] and 'JohtoPokeSeersHouseRuntimeHeader::\n    db JOHTO_SILVER_HOUSE' in rt,'Gold house header/objects')
    require(trace_arrival(pilot,vert,fixed,CITY,5,17,west=west)==1 and trace_arrival(pilot,vert,fixed,CITY,5,18,west=west)==0 and all(trace_arrival(pilot,vert,fixed,HOUSE,x,7)==0 for x in (2,3)),'arrival modes')
    for p,t in [('engine/johto_pilot_runtime.asm','JohtoNewBarkEdgeGateway397A'),('engine/johto_pilot_runtime.asm','JohtoNewBarkModeGateway397A'),('engine/johto_pilot_runtime.asm','JohtoNewBarkCarpetGateway397A'),('engine/johto_land_collision_gateway_272.asm','.newBark397A')]:require(f'cp {HOUSE}\n    jp z, {t}' in (root/p).read_text(),'live dispatch '+t)
    if reference:
        ref=Path(reference); g=ref/'gold'; cr=ref/'crystal'; cg=coll(g/'data/tilesets/johto_collision.asm'); cc=coll(cr/'data/tilesets/johto_collision.asm'); gm=(g/'data/tilesets/johto_metatiles.bin').read_bytes(); cm=(cr/'data/tilesets/johto_metatiles.bin').read_bytes(); cry=(cr/'maps/CianwoodCity.blk').read_bytes(); live=(root/'gfx/blocksets/johto.bst').read_bytes()
        require(old==(g/'maps/CianwoodCity.blk').read_bytes() and sha(cry)==c['reference_sha256']['crystal_city'],'original city sources')
        for ch in changes:
            x,y,b=ch['x'],ch['y'],ch['crystal']; require(cry[y*15+x]==b and cg[b]==cc[b] and gm[16*b:16*b+16]==cm[16*b:16*b+16]==live[16*b:16*b+16],'shared Gold/Crystal metatile')
            for q,v in enumerate(cg[b]): require(roles[(y*2+q//2)*30+x*2+q%2]==(0 if v=='FLOOR' else 2 if v=='WATER' else 1),'local collision')
        require((g/'maps/House1.blk').read_bytes()==(cr/'maps/House1.blk').read_bytes()==(root/ST/'PokeSeersHouse.crystal.blk').read_bytes(),'shared house layout')
        require(re.search(r'warp_event\s+5,\s*17,\s*POKE_SEERS_HOUSE,\s*1', (cr/'maps/CianwoodCity.asm').read_text()),'Crystal exterior warp')
    return dict(active=240,routes=814,city_blocks=8,water_cells=519,old_passable_now_blocked=len(c['previously_passable_now_blocked']),house_cells=64,source_checked=bool(reference))
if __name__=='__main__':print('PASS Crystal Seer:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
