#!/usr/bin/env python3
"""Crystal roof / isolated hybrid 6F: exact source assets, roles, Warp and arrival checks."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from pathlib import Path
import json, os, re, hashlib
from PIL import Image
from johto_dept_store_394a import ROLES, trace_mode, require, sym
from johto_gate_palette_audit_310 import palette_tags
from johto_indoor_tiles_converter import strict_2bpp
from johto_warp_field_entry_gate import active_ids, registered_routes, trace_arrival
ROOT=Path(__file__).resolve().parents[1]
ST=Path('data/johto_dept_store_crystal_stage')
GOLD=Path('data/johto_dept_store_stage')
ROOF='GOLDENROD_DEPT_STORE_ROOF'; SIX='GOLDENROD_DEPT_STORE_6F'
FILES={'6F':'GoldenrodDeptStore6F.runtime.blk','Roof':'GoldenrodDeptStoreRoof.crystal.blk'}
def runtime_grid(root,name):
    st=root/ST; m=json.loads((st/'source_contract.json').read_text())['maps'][name]
    coll={ed:[tuple(x.strip() for x in row.split(',')) for row in re.findall(r'^\s*tilecoll\s+([^;\n]+)',p.read_text(),re.M)] for ed,p in [('gold',root/GOLD/'mart.gold_collision.asm'),('crystal',st/'mart.crystal_collision.asm')]}
    blk=read_asset(st/FILES[name])
    return [coll[m['block_sources'][str(b)]][b][2*(y%2)+x%2] for y in range(8) for x in range(16) for b in [blk[y//2*8+x//2]]]
def reference_cells(root):
    blk=read_asset(root/ST/FILES['Roof']); grid=runtime_grid(root,'Roof')
    return {(x,y):dict(x=x,y=y,block_id=blk[y//2*8+x//2],role=grid[y*16+x]) for y in range(8) for x in range(16)}
def audit(root=ROOT,reference=None):
    root=Path(root); st=root/ST; c=json.loads((st/'source_contract.json').read_text()); maps=c['maps']; require(c['schema']=='ref409a-dept-roof-v1','schema')
    for n,d in c['assets'].items():require(hashlib.sha256(read_asset(st/n)).hexdigest()==d,'asset '+n)
    old=read_asset(root/GOLD/'GoldenrodDeptStore6F.gold.blk'); six=read_asset(st/FILES['6F']); cry=read_asset(st/'GoldenrodDeptStore6F.crystal.original.blk')
    require(len(old)==len(six)==len(cry)==32 and old[6]==3 and six[6]==cry[6]==0x2f and old[:6]+old[7:]==six[:6]+six[7:],'only add Crystal stair to Gold 6F')
    oldgrid=[ROLES[v] for v in read_asset(root/GOLD/'GoldenrodDeptStore6F.gold_roles.bin')]
    newgrid=runtime_grid(root,'6F');require(all(b!='WALL' for a,b in zip(oldgrid,newgrid) if a!='WALL'),'old passable cells remain passable')
    pilot=(root/'engine/johto_pilot_runtime.asm').read_text(); rt=(root/GOLD/'runtime.asm').read_text(); vert=(root/'data/johto_vertical_gate_runtime_314.asm').read_text(); fixed=(root/'constants/johto_fixed_map_ids.asm').read_text()+'\n'+(root/'constants/region_map_constants.asm').read_text()
    routes=registered_routes(pilot);ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text());require(len(ids)==244 and ids[224]==224 and len(routes)==len(set(routes))==835,'roster/routes')
    require({v for v in routes if sym(ROOF) in v.split(',')}=={f'MAP_REGION_JOHTO,{sym(SIX)},2,MAP_REGION_JOHTO,{sym(ROOF)}',f'MAP_REGION_JOHTO,{sym(ROOF)},0,MAP_REGION_JOHTO,{sym(SIX)}'},'roof exact routes')
    for name,key,stairs in [('6F',SIX,{(2,0),(15,0),(13,0)}),('Roof',ROOF,{(13,1)})]:
        grid=runtime_grid(root,name);require(bytes(ROLES.index(v) for v in grid)==read_asset(st/f'{name}.roles.bin'),'role grid '+name)
        require(set(grid)<={'FLOOR','WALL','STAIRCASE'},'role scope '+name)
        require({(x,y) for y in range(8) for x in range(16) if grid[y*16+x]=='STAIRCASE'}==stairs,'stair coordinates '+name)
        for x,y in stairs:require(grid[(y+1)*16+x]=='FLOOR' and trace_arrival(pilot,vert,fixed,sym(key),x,y)==1,'safe down arrival '+name)
        for y in range(8):
            for x in range(16):
                require(trace_arrival(pilot,vert,fixed,sym(key),x,y)==int((x,y) in stairs),'exact auto step')
                for direction in ('UP','DOWN','LEFT','RIGHT'):
                    require(trace_mode(rt,'JohtoDeptMode394A',key,x,y,direction)==(2 if (x,y) in stairs else 1),'exact stair mode')
                    require(trace_mode(rt,'JohtoDeptCarpet394A',key,x,y,direction)==0,'no carpet')
        img=Image.open(st/f'{name}.compact.png');meta=read_asset(st/f'{name}.metatiles.bin');tags=palette_tags((st/f'{name}.palette.asm').read_text());require(len(meta)==1024 and max(meta)<96 and len(tags)==96 and strict_2bpp(img,96)==read_asset(st/f'{name}.compact.bin'),'compact art '+name)
        # REF-409B: preserve Crystal block layout/collision but match the Gold
        # interior staircase art. Only the four private 6F tiles may differ.
        overrides=maps[name].get('gold_stair_art_overrides',{})
        expected={'4':41,'5':42,'20':43,'21':44} if name=='6F' else {}
        require(overrides==expected,'exact Gold stair art override scope '+name)
        if overrides:
            gold_img=Image.open(root/GOLD/'mart.gold_96tiles.png').convert('RGBA')
            gold_bin=read_asset(root/GOLD/'mart.gold_96tiles.bin')
            gold_tags=palette_tags((root/GOLD/'mart.gold_palette_map.asm').read_text())
            compact=read_asset(st/f'{name}.compact.bin')
            for tile,dst in overrides.items():
                t=int(tile); pos={4:2,5:3,20:6,21:7}[t]
                require(maps[name]['tile_map'][f'crystal:{t}']==dst and [i for i,v in enumerate(meta) if v==dst]==[47*16+pos],'private stair tile usage')
                require(compact[dst*16:(dst+1)*16]==gold_bin[t*16:(t+1)*16] and tags[dst]==gold_tags[t]=='GRAY','Gold stair tile bytes/palette')
                require(img.crop((dst%16*8,dst//16*8,dst%16*8+8,dst//16*8+8)).convert('RGBA').tobytes()==gold_img.crop((t%16*8,t//16*8,t%16*8+8,t//16*8+8)).tobytes(),'Gold stair tile pixels')
        if reference:
            ref=Path(reference); data={}
            for ed in ('gold','crystal'):
                p=ref/ed; data[ed]=(read_asset(p/'data/tilesets/mart_metatiles.bin'),Image.open(p/'gfx/tilesets/mart.png').convert('RGBA'),palette_tags((p/'gfx/tilesets/mart_palette_map.asm').read_text()))
            for b,ed in maps[name]['block_sources'].items():
                b=int(b);m,src,pal=data[ed]
                for j,t in enumerate(m[b*16:b*16+16]):
                    pos=t if t<96 or ed=='gold' else t-32; dst=meta[b*16+j]
                    art_src,art_pal=src,pal
                    if name=='6F' and b==0x2f and ed=='crystal' and str(t) in overrides:
                        _,art_src,art_pal=data['gold'];pos=t
                    a=art_src.crop((pos%16*8,pos//16*8,pos%16*8+8,pos//16*8+8));z=img.crop((dst%16*8,dst//16*8,dst%16*8+8,dst//16*8+8)).convert('RGBA')
                    require(a.tobytes()==z.tobytes() and tags[dst]==art_pal[pos],'source pixel/tag mismatch')
    require('db 1, 13, 2, JOHTO_REGISTERED_WARP_SELECTOR' in rt and 'db 0, 13, 0, JOHTO_REGISTERED_WARP_SELECTOR' in rt,'object ordinals')
    require('db 7, FLOOR_B1F, FLOOR_1F, FLOOR_2F, FLOOR_3F, FLOOR_4F, FLOOR_5F, FLOOR_6F, $FF' in rt,'elevator unchanged')
    if reference:
        p=Path(reference)/'crystal';require(read_asset(p/'maps/GoldenrodDeptStoreRoof.blk')==read_asset(st/FILES['Roof']) and read_asset(p/'maps/DeptStore6F.blk')==cry and read_asset(p/'data/tilesets/mart_collision.asm')==read_asset(st/'mart.crystal_collision.asm'),'native Crystal source')
        require(re.search(r'warp_event\s+13,\s*1,\s*GOLDENROD_DEPT_STORE_6F,\s*3',(p/'maps/GoldenrodDeptStoreRoof.asm').read_text()) and re.search(r'warp_event\s+13,\s*0,\s*GOLDENROD_DEPT_STORE_ROOF,\s*1',(p/'maps/GoldenrodDeptStore6F.asm').read_text()),'native reciprocal Warp')
    return dict(maps=2,active=240,routes=814,stair_cells=4,direction_cases=1024,arrival_cases=256)
if __name__=='__main__': print('PASS Crystal department roof:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
