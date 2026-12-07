#!/usr/bin/env python3
"""REF-410A: reproducible, offline Crystal Battle Tower feasibility and compact indoor atlas.
No live IDs, Warp, palettes or map changes. Output candidates are NOT runtime assets.
"""
from __future__ import annotations
import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from PIL import Image
from johto_alph_crystal_409e import src_slot, tile, event_rows, day_rgb
from johto_gate_palette_audit_310 import palette_tags
from johto_indoor_tiles_converter import strict_2bpp
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT=Path(__file__).resolve().parents[1]
REPORT=Path('docs/REF410A_BATTLE_TOWER_PREFLIGHT.json')
MAPS=(('Route40','ROUTE_40','johto','Route40',10,18,0x35),
      ('Route40BattleTowerGate','ROUTE_40_BATTLE_TOWER_GATE','gate','NorthSouthGate',5,4,0),
      ('BattleTowerOutside','BATTLE_TOWER_OUTSIDE','battle_tower_outside','BattleTowerOutside',10,14,5),
      ('BattleTower1F','BATTLE_TOWER_1F','battle_tower_inside','BattleTower1F',8,5,0),
      ('BattleTowerElevator','BATTLE_TOWER_ELEVATOR','battle_tower_inside','BattleTowerElevator',2,2,0),
      ('BattleTowerHallway','BATTLE_TOWER_HALLWAY','battle_tower_inside','BattleTowerHallway',11,2,0),
      ('BattleTowerBattleRoom','BATTLE_TOWER_BATTLE_ROOM','battle_tower_inside','BattleTowerBattleRoom',4,4,0))
INDOOR_NAMES=tuple(r[0] for r in MAPS if r[2]=='battle_tower_inside')
LIVE=(Path('maps/johto_pilot/Route40.runtime.blk'),Path('maps/johto_pilot/Route40.roles.bin'),Path('data/johto_west_sea_runtime_299.asm'),Path('data/johto_west_runtime_297.asm'),Path('engine/johto_pilot_runtime.asm'),Path('constants/johto_fixed_map_ids.asm'),Path('data/johto_stable_id_slots.asm'),Path('home/overworld.asm'),Path('color/data/map_palette_assignments.asm'),Path('data/tileset_headers.asm'))

def require(ok,msg):
    if not ok: raise ValueError(msg)

def digest(data): return sha256(data).hexdigest()
def dump(obj): return (json.dumps(obj,indent=2,ensure_ascii=False,sort_keys=True)+'\n').encode()

def coll(text):
    rows=[tuple(v.strip() for v in s.split(',')) for s in re.findall(r'^\s*tilecoll\s+([^;\n]+)',text,re.M)]
    require(rows and all(len(x)==4 for x in rows),'collision rows')
    return rows

def role(blk,w,x,y,rows): return rows[blk[y//2*w+x//2]][2*(y%2)+x%2]

def inspect(root,ref):
    root,ref=Path(root),Path(ref); hashes={}
    def read(ed,path):
        p=f'{ed}/{path}'; data=(ref/p).read_bytes(); hashes[p]=digest(data); return data
    def atlas(ed,ts):
        from io import BytesIO
        im=Image.open(BytesIO(read(ed,f'gfx/tilesets/{ts}.png'))).convert('RGBA')
        tags=palette_tags(read(ed,f'gfx/tilesets/{ts}_palette_map.asm').decode())
        require(im.width==128 and im.height in (48,96) and len(tags)==im.width*im.height//64,'atlas/palette length '+ts)
        return [(tile(im,i),tags[i]) for i in range(len(tags))]
    def meta(ed,ts):
        d=read(ed,f'data/tilesets/{ts}_metatiles.bin');require(len(d)%16==0,'metatile stride');return d
    def collision(ed,ts):return coll(read(ed,f'data/tilesets/{ts}_collision.asm').decode())
    gold_sets={n:atlas('gold',n) for n in ('johto','johto_modern','gate','mart','facility','house','champions_room','radio_tower')}
    arts={n:atlas('crystal',n) for n in ('johto','gate','battle_tower_outside','battle_tower_inside')}
    metas={n:meta('crystal',n) for n in arts}; cs={n:collision('crystal',n) for n in arts}
    dims=read('crystal','constants/map_constants.asm').decode();attrs=read('crystal','data/maps/attributes.asm').decode();blocks=read('crystal','data/maps/blocks.asm').decode()
    headers=read('crystal','data/maps/maps.asm').decode()
    records={}; all_indoor_blocks=set(); actual={}
    for name,sym,ts,source,w,h,border in MAPS:
        require(re.search(rf'^\s*map_const\s+{sym},\s*{w},\s*{h}\b',dims,re.M),'dimension '+name)
        require(re.search(rf'^\s*map_attributes\s+{name},\s*{sym},\s*\${border:02x}\b',attrs,re.M|re.I),'border '+name)
        require(re.search(rf'^\s*map\s+{name},\s*TILESET_{ts.upper()}\b',headers,re.M),'tileset '+name)
        require(re.search(rf'^{name}_Blocks:\s*\n(?:\w+_Blocks:\s*\n)*\s*INCBIN "maps/{source}\.blk"',blocks,re.M),'block alias '+name)
        blk=read('crystal',f'maps/{source}.blk'); require(len(blk)==w*h,'layout length '+name)
        actual[name]=blk; used=set(blk)|{border}; m=metas[ts]; a=arts[ts]
        require(all(b*16+16<=len(m) and b<len(cs[ts]) for b in used),'block bounds '+name)
        tids=sorted({t for b in used for t in m[16*b:16*b+16]}); keys={a[src_slot(t)] for t in tids}
        gnames=('johto','johto_modern') if ts in ('johto','battle_tower_outside') else ('gate',) if ts=='gate' else ('mart','facility','house','gate','champions_room','radio_tower')
        gold_keys={k for n in gnames for k in gold_sets[n]}; gold_pixels={k[0] for k in gold_keys}
        events=event_rows(read('crystal',f'maps/{name}.asm').decode())
        for e in events:
            x,y=e['x'],e['y'];require(0<=x<2*w and 0<=y<2*h,'warp bounds '+name)
            e['role']=role(blk,w,x,y,cs[ts])
        records[sym]={'name':name,'width':w,'height':h,'tileset':ts,'border':border,'blocks':len(used),'source_tile_count':len(tids),'exact_keys':len(keys),'exact_gold_pixel_tag_matches':len(keys&gold_keys),'same_pixels_other_tag':sum(k not in gold_keys and k[0] in gold_pixels for k in keys),'no_exact_gold_pixels':sum(k[0] not in gold_pixels for k in keys),'roles':dict(Counter(v for b in blk for v in cs[ts][b])),'warps':events}
        if name in INDOOR_NAMES:all_indoor_blocks.update(used)
    routes=[]
    for sym,row in records.items():
        for i,e in enumerate(row['warps'],1):
            require(e['target'] in records,'unknown target')
            dst=records[e['target']]['warps'];o=e['target_ordinal'];require(1<=o<=len(dst),'destination ordinal')
            d=dst[o-1]; routes.append({'from':sym,'ordinal':i,**e,'destination_xy':[d['x'],d['y']],'destination_role':d['role'],'reciprocal_event':d['target']==sym and d['target_ordinal']==i})
    require(len(routes)==22,'original route count')
    gblk=read('gold','maps/Route40.blk'); cblk=actual['Route40']; require(gblk==(root/'maps/johto_pilot/Route40.gold.blk').read_bytes(),'frozen Route40 Gold reference mismatch')
    gc=collision('gold','johto');gm=meta('gold','johto');ca=arts['johto'];ga=gold_sets['johto'];cc=cs['johto'];cm=metas['johto']
    changes=[]
    for i,(a,b) in enumerate(zip(gblk,cblk)):
        if a==b:continue
        exact=gm[16*b:16*b+16]==cm[16*b:16*b+16] and gc[b]==cc[b] and all(t<96 and ga[t]==ca[t] for t in cm[16*b:16*b+16])
        changes.append({'x':i%10,'y':i//10,'gold':a,'crystal':b,'target_gold_art_collision_equal':exact})
    require(len(changes)==34 and all(r['target_gold_art_collision_equal'] for r in changes),'Route40 changed Gold-compatible blocks')
    old=[role(gblk,10,x,y,gc) for y in range(36) for x in range(20)];new=[role(cblk,10,x,y,cc) for y in range(36) for x in range(20)]
    lost=[[i%20,i//20] for i,(a,b) in enumerate(zip(old,new)) if a in ('FLOOR','WATER') and a!=b]
    def rocks(ed):
        return [[int(x),int(y)] for x,y in re.findall(r'^\s*object_event\s+(\d+),\s*(\d+),\s*SPRITE_ROCK,\s*SPRITEMOVEDATA_SMASHABLE_ROCK\b',read(ed,'maps/Route40.asm').decode(),re.M)]
    old_rocks,new_rocks=rocks('gold'),rocks('crystal');require(len(old_rocks)==len(new_rocks)==3,'Route40 rock count')
    gate=actual['Route40BattleTowerGate'];require(gate==read('gold','maps/NorthSouthGate.blk'),'Gold gate layout')
    gg,ggm=collision('gold','gate'),meta('gold','gate')
    require(all(gg[b]==cs['gate'][b] and ggm[16*b:16*b+16]==metas['gate'][16*b:16*b+16] and all(t<96 and gold_sets['gate'][t]==arts['gate'][t] for t in ggm[16*b:16*b+16]) for b in set(gate)|{0}),'Gold gate art and collision')
    # Exact source representation, NOT semantic Gold-priority approval. All four
    # rooms share one compact atlas; preserve original indices for used blocks.
    a=arts['battle_tower_inside']; m=metas['battle_tower_inside']; key_to_slot={}; remap={}; packed=[]; compact=bytearray(len(m))
    for b in sorted(all_indoor_blocks):
        for pos,t in enumerate(m[b*16:b*16+16]):
            k=a[src_slot(t)]
            if k not in key_to_slot:key_to_slot[k]=len(packed);packed.append(k)
            slot=key_to_slot[k];compact[b*16+pos]=slot;remap[str(t)]=slot
    require(len(packed)==87,'indoor exact key count')
    for b in all_indoor_blocks:
        require(all(packed[compact[b*16+j]]==a[src_slot(t)] for j,t in enumerate(m[b*16:b*16+16])),'compact roundtrip')
    img=Image.new('RGBA',(128,48),(255,255,255,255)); tags=[]
    for i,(pixels,tag) in enumerate(packed):img.paste(Image.frombytes('RGBA',(8,8),pixels),(i%16*8,i//16*8));tags.append(tag)
    tags+=['GRAY']*(96-len(tags)); binary=strict_2bpp(img,96)
    pal=(''.join('    tilepal 0, '+', '.join(tags[i:i+8])+'\n' for i in range(0,96,8))).encode()
    output={'inside.compact.bin':binary,'inside.metatiles.bin':bytes(compact),'inside.palette.asm':pal}
    for name in INDOOR_NAMES:output[name+'.blk']=actual[name]
    gold_rgb=day_rgb(read('gold','gfx/tilesets/bg_tiles.pal'));crystal_rgb=day_rgb(read('crystal','gfx/tilesets/bg_tiles.pal'))
    custom=read('crystal','gfx/tilesets/battle_tower_inside.pal').decode(); custom_rgb={}
    for chunk in re.split(r'^; ',custom,flags=re.M)[1:]:
        label=chunk.splitlines()[0];custom_rgb[label]=[list(map(int,v)) for v in re.findall(r'RGB\s+(\d+),\s*(\d+),\s*(\d+)',chunk)]
    require(len(custom_rgb)==8 and all(len(v)==4 for v in custom_rgb.values()),'Crystal indoor RGB')
    result={'schema':'ref410a-battle-tower-offline-v1','status':'BLOCKED_NO_LIVE_ACTIVATION','reference_sha256':hashes,'live_sha256':{str(p):digest((root/p).read_bytes()) for p in LIVE},'maps':records,'original_routes':routes,'route40':{'changes':changes,'old_floor':old.count('FLOOR'),'new_floor':new.count('FLOOR'),'old_water':old.count('WATER'),'new_water':new.count('WATER'),'old_floor_or_water_role_changed':lost,'old_rock_xy':old_rocks,'crystal_rock_xy':new_rocks,'status':'NO_LIVE_CHANGE'},'palette':{'gold_day_rgb':gold_rgb,'crystal_day_rgb':crystal_rgb,'crystal_tower_inside_rgb':custom_rgb,'semantic_gold_priority':'PENDING: pixel/tag matches are candidates, not proof of same material; preserve Gold shared objects and review tower-specific palette'},'indoor':{'shared_keys':len(packed),'tile_remap':remap,'asset_sha256':{k:digest(v) for k,v in output.items()},'status':'EXACT_CRYSTAL_OFFLINE_ONLY'},'outdoor':{'keys':records['BATTLE_TOWER_OUTSIDE']['exact_keys'],'window':96,'status':'BLOCKED'},'gate':'Gold NorthSouthGate shared layout; not registered'}
    return result,output,img

def audit(root=ROOT,reference=None):
    root=Path(root); stored=json.loads((root/REPORT).read_text());require(stored['status']=='BLOCKED_NO_LIVE_ACTIVATION','stage status')
    require(stored['live_sha256']=={str(p):digest((root/p).read_bytes()) for p in LIVE},'live scope changed')
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());rr=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text());require(len(ids)==232 and len(rr)==len(set(rr))==790,'active roster/routes')
    require(stored['outdoor']['keys']==121 and stored['outdoor']['window']==96 and stored['indoor']['shared_keys']==87 and len(stored['original_routes'])==22,'capacity/route report')
    if reference:
        report,_,_=inspect(root,reference);require(report==stored,'reference replay mismatch')
    return {'active':232,'routes':790,'outside_keys':121,'inside_keys':87,'reference_replayed':bool(reference)}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=Path,default=ROOT);p.add_argument('--reference',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));p.add_argument('--prepare',action='store_true');p.add_argument('--export',type=Path,help='outside repository: exact Crystal compact indoor candidate')
    a=p.parse_args()
    if a.prepare or a.export:
        require(a.reference,'reference required');report,output,img=inspect(a.project,a.reference)
        if a.prepare:(a.project/REPORT).write_bytes(dump(report))
        if a.export:
            dest=a.export.resolve();require(not dest.is_relative_to(a.project.resolve()),'candidate export must be outside project');dest.mkdir(parents=True,exist_ok=True)
            for n,b in output.items():(dest/n).write_bytes(b)
            img.save(dest/'inside.compact.png')
    print('PASS Battle Tower offline preflight:',audit(a.project,a.reference))

if __name__=='__main__':main()
