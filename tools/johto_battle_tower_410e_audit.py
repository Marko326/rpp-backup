#!/usr/bin/env python3
"""REF-410 physical Route40/animation contract; distinguish recorded hashes from source replay."""
from pathlib import Path
import argparse, hashlib, json, os, re
ROOT=Path(__file__).resolve().parents[1]

def need(ok,msg):
    if not ok: raise AssertionError(msg)

def digest(data): return hashlib.sha256(data).hexdigest()

def audit(root=ROOT,reference=None):
    root=Path(root); ref=Path(reference) if reference else None
    live=(root/'maps/johto_pilot/Route40.runtime.blk').read_bytes()
    roles=(root/'maps/johto_pilot/Route40.roles.bin').read_bytes()
    gold=(root/'maps/johto_pilot/Route40.gold.blk').read_bytes()
    pre=json.loads((root/'docs/REF410A_BATTLE_TOWER_PREFLIGHT.json').read_text())
    manifest=json.loads((root/'data/johto_battle_tower_stage/runtime/manifest.json').read_text())
    need(len(live)==len(gold)==180 and len(roles)==720,'Route40 dimensions')
    need(digest(live)==pre['reference_sha256']['crystal/maps/Route40.blk'],'Crystal recorded layout SHA256')
    need(digest(gold)==pre['reference_sha256']['gold/maps/Route40.blk'],'Gold recorded layout SHA256')
    need(digest(roles)==manifest['assets']['Route40.roles.bin'],'Route40 role SHA256')
    changed=[(i,a,b) for i,(a,b) in enumerate(zip(gold,live)) if a!=b]
    need(len(changed)==34,'34 changed metatiles')
    need(set(roles)=={0,1,2} and roles.count(2)==430 and roles.count(0)==146,'Crystal Route40 role counts')
    src=(root/'data/johto_west_sea_runtime_299.asm').read_text()
    section=src.split('JohtoRoute40RuntimeObjects::',1)[1].split('JohtoRoute41RuntimeObjects::',1)[0]
    rocks=[(int(x),int(y)) for x,y in re.findall(r'object SPRITE_SMASHABLE_ROCK,\s*(\d+),\s*(\d+),',section)]
    need(rocks==[(7,11),(6,9),(7,8)] and all(roles[20*y+x]==0 for x,y in rocks),'Crystal rock coordinates/roles')
    need('db 10, 14, 1' in section and 'db 5, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR' in section,'Crystal sign/door coordinates')
    need(roles[5*20+9]==1 and roles[6*20+9]==0,'door/approach roles')
    vblank=(root/'color/vblank.asm').read_text()
    guard=vblank.split('\n.worldAnimation382A\n',1)[1].split('call JohtoMtMortarAnimateCaveWater374M',1)[0]
    guard='\n'.join(line.split(';',1)[0].strip() for line in guard.splitlines() if line.split(';',1)[0].strip())
    need(guard.startswith('ld a, [wCurMapTileset]\ncp JOHTO_BATTLE_TOWER_OUTSIDE\njr z, .afterSea376D'),'tower animation guard')
    if ref:
        need(gold==(ref/'gold/maps/Route40.blk').read_bytes() and live==(ref/'crystal/maps/Route40.blk').read_bytes(),'reference layout bytes')
        gm=(ref/'gold/data/tilesets/johto_metatiles.bin').read_bytes(); cm=(ref/'crystal/data/tilesets/johto_metatiles.bin').read_bytes()
        from johto_battle_tower_410a import coll
        from johto_battle_tower_410b import atlas
        gc=coll((ref/'gold/data/tilesets/johto_collision.asm').read_text()); cc=coll((ref/'crystal/data/tilesets/johto_collision.asm').read_text())
        ga=atlas(ref,'gold','johto'); ca=atlas(ref,'crystal','johto')
        for i,g,c in changed:
            need(gm[c*16:c*16+16]==cm[c*16:c*16+16],'metatile definition differs '+str(i))
            need(gc[c]==cc[c],'collision differs '+str(i))
            need(all(t<96 and ga[t]==ca[t] for t in gm[c*16:c*16+16]),'Gold art/palette tag differs '+str(i))
        def role_at(blk,x,y,collision):
            return collision[blk[(y//2)*10+x//2]][2*(y%2)+x%2]
        expected=bytes(0 if v=='FLOOR' else 2 if v=='WATER' else 1 for y in range(36) for x in range(20) for v in [role_at(live,x,y,cc)])
        need(roles==expected,'full runtime role grid differs')
        for x,y in [(x,35) for x in range(20)]+[(19,y) for y in range(36)]:
            need(role_at(gold,x,y,gc)==role_at(live,x,y,cc),'east/south connection seam changed')
        source=(ref/'crystal/maps/Route40.asm').read_text()
        original=[(int(x),int(y)) for x,y in re.findall(r'^\s*object_event\s+(\d+),\s*(\d+),\s*SPRITE_ROCK,\s*SPRITEMOVEDATA_SMASHABLE_ROCK\b',source,re.M)]
        need(original==rocks,'original Crystal rock objects')
    return {'status':'PASS_STATIC_REFERENCE' if ref else 'PASS_STATIC_RECORDED_HASHES','reference_replayed':bool(ref),'route40_metatiles':180,'changed_vs_gold':len(changed),'water_cells':430,'rocks':rocks,'animation_guard':'tileset-specific'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--project',type=Path,default=ROOT);p.add_argument('--reference',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));a=p.parse_args();print(json.dumps(audit(a.project,a.reference),indent=2))
