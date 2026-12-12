#!/usr/bin/env python3
"""REF-413A offline Gold Center 2F contract. No runtime activation.

Build candidate assets from original Gold, or audit committed candidates with
optional independent Gold reference. Never assume shared .blk means shared ID.
"""
from __future__ import annotations
try:
    from tools.johto_png_assets import read_asset, write_asset
except ImportError:
    from johto_png_assets import read_asset, write_asset
import argparse
from collections import deque
import json
import os
from pathlib import Path
import re
from PIL import Image
from johto_gold_sources import gold_block_sources
from johto_indoor_common import gold_dimensions, sha
from johto_indoor_tiles_converter import strict_2bpp
from johto_gate_palette_audit_310 import palette_tags
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_pokecenter_2f_stage')
ROLES = ('WALL','FLOOR','COUNTER','PC','DOOR','LADDER','WARP_CARPET_DOWN')
MAPS = {'Pokecenter2F': ('POKECENTER_2F','pokecenter',240,8,4),
        'TradeCenter': ('TRADE_CENTER','gate',241,5,4),
        'Colosseum': ('COLOSSEUM','gate',242,5,4),
        'TimeCapsule': ('TIME_CAPSULE','gate',243,5,4)}
PARENTS = {'OlivinePokecenter1F':30, 'CianwoodPokecenter1F':42,
           'MahoganyPokecenter1F':77,'BlackthornPokecenter1F':85,
           'Route32Pokecenter1F':106,'CherrygrovePokecenter1F':123,
           'VioletPokecenter1F':133,'AzaleaPokecenter1F':135,
           'GoldenrodPokecenter1F':146,'EcruteakPokecenter1F':160,
           'SilverCavePokecenter1F':199,'IndigoPlateauPokecenter1F':215}
EXPECTED_WARPS = {'Pokecenter2F':[(0,7,'POKECENTER_2F',-1),(5,0,'TRADE_CENTER',1),
                   (9,0,'COLOSSEUM',1),(13,2,'TIME_CAPSULE',1)],
                  'TradeCenter':[(4,7,'POKECENTER_2F',2),(5,7,'POKECENTER_2F',2)],
                  'Colosseum':[(4,7,'POKECENTER_2F',3),(5,7,'POKECENTER_2F',3)],
                  'TimeCapsule':[(4,7,'POKECENTER_2F',4),(5,7,'POKECENTER_2F',4)]}

def require(ok, message):
    if not ok: raise ValueError(message)


def warps(text):
    return [(int(x),int(y),target,int(i)) for x,y,target,i in re.findall(
        r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(-?\d+)',text,re.M)]


def collisions(text):
    return [tuple(v.strip() for v in row.split(',')) for row in re.findall(
        r'^\s*tilecoll\s+([^;\n]+)',text,re.M)]


def grid(layout, w, h, collision):
    require(len(layout)==w*h,'layout size')
    return [collision[layout[y//2*w+x//2]][2*(y%2)+x%2]
            for y in range(2*h) for x in range(2*w)]


def neighbors(x,y,w,h):
    return [(a,b) for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
            if 0<=a<w and 0<=b<h]


def connected(roles,w,h,start,allowed):
    require(roles[start[1]*w+start[0]] in allowed,'bad landing')
    seen={start}; pending=deque([start])
    while pending:
        for a,b in neighbors(*pending.popleft(),w,h):
            if (a,b) not in seen and roles[b*w+a] in allowed:
                seen.add((a,b)); pending.append((a,b))
    return seen


def source_candidate(gold):
    gold=Path(gold)
    aliases=gold_block_sources(gold)
    assets={}; contract={'schema':'ref413a-gold-center-2f-offline-v1','runtime_active':False,
        'maps':{},'parents':{},'tilesets':{},'source_sha256':{}}
    def read(path):
        raw=read_asset(gold/path); contract['source_sha256'][str(path)]=sha(raw); return raw
    for path in ('constants/map_constants.asm','data/maps/blocks.asm','data/maps/maps.asm','data/maps/attributes.asm'):
        read(path)
    for ts in ('pokecenter','gate'):
        gfx=f'gfx/tilesets/{ts}.png'; read(gfx)
        image=Image.open(gold/gfx)
        require(image.size==(128,48),'96-slot Gold source atlas')
        art=strict_2bpp(image,96)
        meta=read(f'data/tilesets/{ts}_metatiles.bin')
        coll=read(f'data/tilesets/{ts}_collision.asm')
        pal=read(f'gfx/tilesets/{ts}_palette_map.asm')
        require(len(meta)==1024 and len(palette_tags(pal.decode()))==96,'source atlas shape')
        assets.update({f'{ts}.gold.2bpp':art,f'{ts}.gold.metatiles.bin':meta,
                       f'{ts}.gold.collision.asm':coll,f'{ts}.gold.palette.asm':pal})
        contract['tilesets'][ts]={'slots':96,'used_tiles':[]}
    for name,(symbol,ts,stable,w,h) in MAPS.items():
        require(gold_dimensions(gold,name)==(w,h),name+' dimensions')
        require(re.search(r'^\s*map '+name+r', TILESET_'+ts.upper()+r', INDOOR,', (gold/'data/maps/maps.asm').read_text(),re.M),name+' native tileset/environment')
        require(re.search(r'^\s*map_attributes '+name+r', '+symbol+r', \$00\s*$', (gold/'data/maps/attributes.asm').read_text(),re.M),name+' native border')
        path=aliases[name]; layout=read(path)
        events=warps(read(f'maps/{name}.asm').decode())
        require(events==EXPECTED_WARPS[name],name+' original Warp order')
        roles=grid(layout,w,h,collisions(assets[f'{ts}.gold.collision.asm'].decode()))
        require(set(roles)<=set(ROLES),name+' unexpected terrain')
        assets[f'{name}.gold.blk']=layout
        assets[f'{name}.gold.roles.bin']=bytes(ROLES.index(r) for r in roles)
        meta=assets[f'{ts}.gold.metatiles.bin']; used=sorted({v for b in set(layout)|{0} for v in meta[b*16:(b+1)*16]})
        require(used and max(used)<96,name+' VRAM window')
        contract['tilesets'][ts]['used_tiles']=sorted(set(contract['tilesets'][ts]['used_tiles'])|set(used))
        contract['maps'][name]={'symbol':symbol,'candidate_id':stable,'tileset':ts,'width':w,'height':h,
            'border':0,'source_layout':path,'used_tiles':used,'warps':[list(v) for v in events]}
    for name,stable in PARENTS.items():
        events=warps(read(f'maps/{name}.asm').decode())
        stairs=[(i,x,y,d) for i,(x,y,t,d) in enumerate(events) if t=='POKECENTER_2F']
        require(len(stairs)==1,name+' source stair count')
        i,x,y,d=stairs[0]; w,h=gold_dimensions(gold,name)
        layout=read(aliases[name]); roles=grid(layout,w,h,collisions(assets['pokecenter.gold.collision.asm'].decode()))
        require((i,x,y,d)==(2,0,2*h-1,1) and roles[y*2*w+x]=='LADDER',name+' original stair')
        landing=(x,y-1)
        require(roles[landing[1]*2*w+landing[0]]=='FLOOR' and roles[y*2*w+x+1]=='FLOOR',name+' safe ladder entry/exit floors')
        contract['parents'][name]={'stable_id':stable,'source_layout':aliases[name],'width':w,'height':h,
            'source_ordinal':i,'stair':[x,y],'proposed_arrival':list(landing),'original_warps':[list(v) for v in events]}
    contract['asset_sha256']={name:sha(raw) for name,raw in sorted(assets.items())}
    return contract,assets


def check_geometry(contract,assets):
    require(contract['runtime_active'] is False,'candidate must remain inactive')
    require(set(contract['maps'])==set(MAPS) and set(contract['parents'])==set(PARENTS),'roster')
    require(contract['maps']['TradeCenter']['source_layout']==contract['maps']['TimeCapsule']['source_layout'],'shared original layout')
    require(assets['TradeCenter.gold.blk']==assets['TimeCapsule.gold.blk'],'shared room geometry')
    counts={}
    for name,(symbol,ts,stable,w,h) in MAPS.items():
        m=contract['maps'][name]
        require((m['symbol'],m['tileset'],m['candidate_id'],m['width'],m['height'],m['border'])==(symbol,ts,stable,w,h,0),name+' descriptor')
        require([tuple(v) for v in m['warps']]==EXPECTED_WARPS[name],name+' Warp order')
        roles=grid(assets[f'{name}.gold.blk'],w,h,collisions(assets[f'{ts}.gold.collision.asm'].decode()))
        require(bytes(ROLES.index(r) for r in roles)==assets[f'{name}.gold.roles.bin'],name+' role grid')
        meta=assets[f'{ts}.gold.metatiles.bin']; used=sorted({v for b in set(assets[f'{name}.gold.blk'])|{0} for v in meta[b*16:(b+1)*16]})
        require(m['used_tiles']==used and max(used)<96,name+' used tiles')
        w*=2;h*=2
        triggers={(x,y):roles[y*w+x] for x,y,_,_ in EXPECTED_WARPS[name]}
        expected={(0,7):'LADDER',(5,0):'DOOR',(9,0):'DOOR',(13,2):'DOOR'} if name=='Pokecenter2F' else {(4,7):'WARP_CARPET_DOWN',(5,7):'WARP_CARPET_DOWN'}
        require(triggers==expected,name+' warp terrain')
        require({(x,y) for y in range(h) for x in range(w) if roles[y*w+x] in ('DOOR','LADDER','WARP_CARPET_DOWN')}==set(expected),name+' no extra triggers')
        # Closed service doors: all their approach tiles are reachable from the stairs.
        # Gold native floor graph; this is not runtime collision/automatic movement.
        start=(0,6) if name=='Pokecenter2F' else (4,6)
        seen=connected(roles,w,h,start,{'FLOOR'})
        require(all((x,y+1 if v=='DOOR' else y-1) in seen for (x,y),v in expected.items()),name+' reachable return/approaches')
        counts[name]=len(seen)
    for ts in ('pokecenter','gate'):
        require(contract['tilesets'][ts]['slots']==96 and len(assets[f'{ts}.gold.2bpp'])==1536,'atlas length')
        union=sorted({v for name,m in contract['maps'].items() if m['tileset']==ts for v in m['used_tiles']})
        require(contract['tilesets'][ts]['used_tiles']==union,'atlas union')
    for n,stable in PARENTS.items():
        p=contract['parents'][n]
        y=13 if n=='IndigoPlateauPokecenter1F' else 7
        require(p['stable_id']==stable and p['source_ordinal']==2 and p['stair']==[0,y] and p['proposed_arrival']==[0,y-1],n+' parent return')
        require(tuple(p['original_warps'][2])==(0,y,'POKECENTER_2F',1),n+' parent Warp identity')
    return counts


def audit(root=ROOT,reference=None):
    root=Path(root); stage=root/STAGE
    contract=json.loads((stage/'source_contract.json').read_text())
    require(contract['schema']=='ref413a-gold-center-2f-offline-v1','schema')
    expected_files={f'{ts}.gold.{ext}' for ts in ('pokecenter','gate') for ext in ('2bpp','metatiles.bin','collision.asm','palette.asm')}
    expected_files|={f'{name}.gold.{ext}' for name in MAPS for ext in ('blk','roles.bin')}
    require(set(contract['asset_sha256'])==expected_files,'asset roster')
    assets={name:read_asset(stage/name) for name in expected_files}
    require(all(sha(raw)==contract['asset_sha256'][name] for name,raw in assets.items()),'asset checksum')
    counts=check_geometry(contract,assets)
    # Already registered Gold-native atlas is identical, so 2F need not consume another tileset.
    old=root/'data/johto_indigo_plateau_stage'
    for a,b in [('2bpp','96tiles.bin'),('metatiles.bin','metatiles.bin'),('collision.asm','collision.asm'),('palette.asm','palette_map.asm')]:
        require(assets[f'pokecenter.gold.{a}']==read_asset(old/f'pokecenter.gold_{b}'),'existing native center atlas '+a)
    # Exact 412 roster/route freeze: staging cannot silently activate a map.
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    routes=registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    require((len(ids),len(routes)) in ((240,814),(244,835)) and all(i in ids for i in PARENTS.values()),'baseline roster')
    require({m['candidate_id'] for m in contract['maps'].values()} & set(ids) == (set(range(240,244)) if len(ids)==244 else set()),'activation roster')
    # Existing shared 1F source layouts and exceptional league/silver layouts.
    require(read_asset(root/'maps/johto_pilot/CherrygrovePokecenter1F.gold.blk')==read_asset(root/'data/johto_silver_cave_stage/SilverCavePokecenter1F.gold.blk'),'shared 1F original layout')
    for name, parent in contract['parents'].items():
        rel='data/johto_indigo_plateau_stage/IndigoPlateauPokecenter1F.gold.blk' if name.startswith('IndigoPlateau') else 'maps/johto_pilot/'+name+'.gold.blk' if not name.startswith('SilverCave') else 'data/johto_silver_cave_stage/SilverCavePokecenter1F.gold.blk'
        original=read_asset(root/rel)
        w,h=parent['width'],parent['height']
        roles=grid(original,w,h,collisions(assets['pokecenter.gold.collision.asm'].decode()))
        x,y=parent['stair']; require(roles[y*2*w+x]=='LADDER' and roles[(y-1)*2*w+x]=='FLOOR',name+' current native 1F stair')
        require(sha(original)==contract['source_sha256'][parent['source_layout']],name+' exact existing source map')
    # Source paths must not have been included in assembler input.
    require((str(STAGE) in (root/'main.asm').read_text()) == (len(ids)==244), 'stage linkage mismatch')
    if reference:
        expected,source=source_candidate(reference)
        require(contract==expected and assets==source,'independent Gold reference mismatch')
    return {'candidate_maps':4,'source_parent_stairs':12,'source_warp_events':10,'native_floor_reachability':counts,
            'atlas_used_slots':{k:len(v['used_tiles']) for k,v in contract['tilesets'].items()},'active_maps':len(ids),'registered_routes':len(routes),'reference_checked':bool(reference)}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--reference',default=os.environ.get('RPP_GOLD_ROOT') or os.environ.get('GOLD_SOURCE_ROOT'))
    p.add_argument('--build',action='store_true',help='generate offline candidates from original Gold')
    args=p.parse_args()
    if args.build:
        require(args.reference,'--reference required for build')
        contract,assets=source_candidate(args.reference)
        stage=ROOT/STAGE; stage.mkdir(parents=True,exist_ok=True)
        for n,raw in assets.items():
            if n == "pokecenter.gold.2bpp":
                require(read_asset(stage/n)==raw,"shared center PNG differs")
            elif n == "gate.gold.2bpp":
                (stage/"gate.gold.png").write_bytes((Path(args.reference)/"gfx/tilesets/gate.png").read_bytes())
            else: write_asset(stage/n, raw)
        (stage/'source_contract.json').write_text(json.dumps(contract,indent=2,sort_keys=True)+'\n')
    print('PASS',json.dumps(audit(ROOT,args.reference),ensure_ascii=False))
