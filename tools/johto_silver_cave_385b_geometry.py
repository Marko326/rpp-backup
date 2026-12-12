#!/usr/bin/env python3
"""Native Gold geometry reference; runtime authorization separately audited."""
try:
    from tools.johto_png_assets import read_asset, write_asset
except ImportError:
    from johto_png_assets import read_asset, write_asset
from pathlib import Path
import argparse, json, os
from collections import Counter, deque
from johto_silver_cave_385a_stage import audit as source_audit, STAGE, ROOT
from johto_route27_380a_stage import strict_2bpp
from PIL import Image

DIRECTIONS=((1,1,0,'RIGHT'),(2,-1,0,'LEFT'),(4,0,1,'DOWN'),(8,0,-1,'UP'))
HOPS={'HOP_DOWN':4,'HOP_LEFT':2,'HOP_RIGHT':1,'HOP_DOWN_LEFT':6,'HOP_DOWN_RIGHT':5}
GROUND={'FLOOR','UP_WALL','TALL_GRASS','WARP_CARPET_DOWN','DOOR','CAVE'}|set(HOPS)
# Deliberately exclude the two trees and closed center staircase from ordinary walking.
# Water and waterfall are separate decisions, NOT permission to use Surf/Waterfall.

def derive(root, c):
    stage=root/STAGE; g=c['editions']['gold']; maps=g['maps']; roles=c['role_encoding']; files={}; record={}
    for key,m in maps.items():
        name=m['name']; w,h=(2*v for v in m['size']); raw=read_asset(stage/f'{name}.gold_roles.bin')
        assert len(raw)==w*h
        r=[roles[i] for i in raw]; land=bytearray(w*h); surf=bytearray(w*h); falls=bytearray(w*h); jumps=[]
        warps={(v['x'],v['y']):v for v in m['warps'] if v['target']!='POKECENTER_2F'}
        def at(x,y): return r[y*w+x] if 0<=x<w and 0<=y<h else 'WALL'
        for y in range(h):
            for x in range(w):
                src=at(x,y); i=y*w+x
                if src not in GROUND|{'WATER','WATERFALL'}: continue
                for bit,dx,dy,d in DIRECTIONS:
                    tx,ty=x+dx,y+dy; dst=at(tx,ty)
                    if key=='ROUTE_28' and tx==-1:
                        row=g['seam_rows'][y]; dst=row['outside_role']
                    elif key=='SILVER_CAVE_OUTSIDE' and tx==w and 18<=y<36:
                        dst=g['seam_rows'][y-18]['route28_role']
                    if src=='UP_WALL' and bit==8 or dst=='UP_WALL' and bit==4: continue
                    # Native ledge role describes takeoff; hop over a WALL, not onto it.
                    if HOPS.get(src,0)&bit:
                        if dst=='WALL' and at(x+2*dx,y+2*dy) in GROUND-{'DOOR','CAVE','WARP_CARPET_DOWN'}:
                            jumps.append([x,y,bit,x+2*dx,y+2*dy])
                        continue
                    if dst in HOPS and HOPS[dst]&{1:2,2:1,4:8,8:4}[bit]: continue
                    if dst in ('DOOR','CAVE') and ((tx,ty) not in warps or bit!=8): continue
                    if dst=='WATERFALL' or src=='WATERFALL':
                        if bit in (4,8) and src in ('WATER','WATERFALL') and dst in ('WATER','WATERFALL'): falls[i]|=bit
                        continue
                    if dst=='WATER': surf[i]|=bit; continue
                    if dst in GROUND: land[i]|=bit
        files[f'{name}.385b_land.bin']=bytes(land); files[f'{name}.385b_surf.bin']=bytes(surf);files[f'{name}.385b_waterfall.bin']=bytes(falls)
        record[key]={'size_cells':[w,h],'native_role_counts':dict(sorted(Counter(r).items())),
                     'land_directions':sum(i.bit_count() for i in land),'surf_directions':sum(i.bit_count() for i in surf),
                     'waterfall_directions':sum(i.bit_count() for i in falls),'hops':jumps,
                     'cut_tree_cells':[[i%w,i//w] for i,v in enumerate(r) if v=='CUT_TREE'],
                     'warps':m['warps']}
    with Image.open(stage/'house.gold_96tiles.png') as im: files['house.gold_96tiles.bin']=strict_2bpp(im,96)
    files['REF385B_geometry.json']=(json.dumps({'status':'NATIVE_GEOMETRY_REFERENCE','maps':record,'direct_connections':g['candidate_strips'],'gate_west':g['gate_west']},indent=2,ensure_ascii=False)+'\n').encode()
    return files,record

def audit(root=ROOT, reference=None):
    root=Path(root); c=source_audit(root,reference); files,rec=derive(root,c)
    for name,expected in files.items():
        if read_asset(root/STAGE/name)!=expected:raise ValueError('385B candidate geometry mismatch: '+name)
    return rec

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--reference-root',default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));p.add_argument('--generate',action='store_true');a=p.parse_args()
    if a.generate:
        c=source_audit(a.root,a.reference_root);files,rec=derive(a.root,c)
        for n,b in files.items():write_asset(a.root/STAGE/n, b)
    rec=audit(a.root,a.reference_root)
    print('PASS: 8 frozen native geometry tables; land/Surf/Waterfall masks, exact ledge and Cut locations.')
    for k,r in rec.items():print(k,r['land_directions'],r['surf_directions'],r['waterfall_directions'],len(r['hops']),r['cut_tree_cells'])
if __name__=='__main__':main()
