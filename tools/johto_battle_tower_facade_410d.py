#!/usr/bin/env python3
"""Reproducible 96-slot architectural simplification, not nearest-tile merging.
Gold local roof and DAY water; preserve all non-facade art and metatile IDs.
"""
try:
    from tools.johto_png_assets import read_asset, write_asset
except ImportError:
    from johto_png_assets import read_asset, write_asset
from pathlib import Path
import argparse, json, re
from PIL import Image, ImageDraw
from johto_battle_tower_410b import atlas, src_slot, day_rgb, strict_2bpp
from johto_battle_tower_410a import digest
ROOT=Path(__file__).resolve().parents[1]
ST=Path('data/johto_battle_tower_stage/runtime')
ROOF_RGB=[[27,31,27],[15,10,31],[7,5,15],[7,7,7]]

def build(root, ref):
    root,ref=Path(root),Path(ref)
    ts='battle_tower_outside'; b=read_asset(ref/'crystal/maps/BattleTowerOutside.blk'); m=read_asset(ref/f'crystal/data/tilesets/{ts}_metatiles.bin')
    a=atlas(ref,'crystal',ts); used=set(b)|{5}; ids={t for k in used for t in m[k*16:k*16+16]}; chosen={t:a[src_slot(t)] for t in ids}
    roof=Image.open(root/'gfx/tilesets/johto_olivine_roofs.png').convert('RGBA')
    for t in range(0x0a,0x13):
        i=t-0x0a; x,y=i%3*8,i//3*8; chosen[t]=(roof.crop((x,y,x+8,y+8)).tobytes(),'ROOF')
    original=[[m[b[y//4*10+x//4]*16+(y%4)*4+x%4] for x in range(40)] for y in range(56)]
    g=[row[:] for row in original]; original_art=chosen.copy()
    # Keep the two complete five-tile-wide blue window banks. Replace the red
    # outer columns with continuous flat walls; simplify the upper cap in
    # complete horizontal bands. No arbitrary pixel-distance substitution.
    for y in range(2,16):
        g[y][8:10]=[0x80]*2; g[y][26:28]=[0x8c]*2
    for x0,x1 in [(8,15),(21,28)]:
        g[0][x0:x1]=[0xc0]+[0xc1]*(x1-x0-2)+[0xc6]
        for y in (1,2,3):g[y][x0:x1]=[0x80]+[0xcd]*(x1-x0-2)+[0x8c]
    # Compact the whole original two-row purple window motif into one row,
    # preserving its left/right edges, then repeat the complete motif.
    for top,bot in [(0x83,0x93),(0x84,0x94),(0x8b,0x9c)]:
        p=Image.new('RGBA',(8,16));p.paste(Image.frombytes('RGBA',(8,8),chosen[top][0]),(0,0));p.paste(Image.frombytes('RGBA',(8,8),chosen[bot][0]),(0,8))
        chosen[top]=(p.resize((8,8),Image.Resampling.NEAREST).tobytes(),'ROOF')
    for y in range(16):g[y][15:21]=[0x83,0x84,0x84,0x84,0x84,0x8b]
    assert g[16][15:21]==[0xa1,0xa2,0xa3,0xa4,0xa2,0xa5]
    g[16][16:20]=[0xa2]*4
    # Each repeated source metatile must retain one unambiguous 4x4 pattern.
    patterns={5:tuple(m[80:96])}
    for y in range(14):
        for x in range(10):
            k=b[y*10+x]; p=tuple(g[y*4+j][x*4+i] for j in range(4) for i in range(4))
            assert patterns.setdefault(k,p)==p, ('inconsistent metatile',k,x,y)
    reps=sorted({t for p in patterns.values() for t in p}); assert len(reps)==96 and len({chosen[t] for t in reps})==96
    idx={t:i for i,t in enumerate(reps)}; image=Image.new('RGBA',(128,48));tags=[]
    for i,t in enumerate(reps):
        image.paste(Image.frombytes('RGBA',(8,8),chosen[t][0]),(i%16*8,i//16*8));tags.append(chosen[t][1])
    meta=bytearray(1024)
    for k,p in patterns.items():meta[k*16:k*16+16]=bytes(idx[t] for t in p)
    assets={'Outside.gfx.bin':strict_2bpp(image,96),'Outside.meta.bin':bytes(meta),'Outside.palette.asm':''.join('    tilepal 0, '+', '.join(tags[i:i+8])+'\n' for i in range(0,96,8)).encode()}
    changed=[(x,y) for y in range(56) for x in range(40) if original_art[original[y][x]]!=chosen[g[y][x]]]
    assert all((y<16 and 8<=x<28) or (y==16 and 16<=x<20) for x,y in changed)
    assert all(original_art[original[y][x]]==chosen[g[y][x]] for y in range(4,16) for x in list(range(10,15))+list(range(21,26)))
    report={'policy':'architectural_bands_410d','slots':96,'original_slots':len(ids),'changed_tile_positions':len(changed),'changed_metatile_ids':sorted(k for k,p in patterns.items() if any(original_art[t]!=chosen[u] for t,u in zip(m[k*16:k*16+16],p))),'gold_water_rgb':day_rgb(read_asset(ref/'gold/gfx/tilesets/bg_tiles.pal'))['WATER'],'gold_roof_rgb':ROOF_RGB,'assets':{n:digest(v) for n,v in assets.items()}}
    return assets,report

def palette_rows(root):
    text=(Path(root)/'color/data/map_palette_sets.asm').read_text(); lines=[re.sub(r';.*','',x).strip() for x in text.splitlines()]; rows=[x[3:].split(',') for x in lines if x.startswith('db ')]; values=[v.strip() for row in rows for v in row]; return values[71*8:73*8]

def audit(root=ROOT,ref=None):
    root=Path(root); manifest=json.loads((root/ST/'manifest.json').read_text()); report=manifest['facade_410d']; assert report['policy']=='architectural_bands_410d' and report['slots']==96
    for n,h in report['assets'].items():assert digest(read_asset(root/ST/n))==h, n
    rows=palette_rows(root); assert rows==['OUTDOOR_GRAY','OUTDOOR_RED','OUTDOOR_GREEN','JOHTO_GOLD_DUNGEON_DAY_WATER','OUTDOOR_YELLOW','OUTDOOR_BROWN','OUTDOOR_ROOF','CRYS_TEXTBOX','INDOOR_GRAY','INDOOR_RED','JOHTO_GATE_GOLD_GREEN','INDOOR_BLUE','INDOOR_YELLOW','JOHTO_GATE_GOLD_BROWN','INDOOR_LIGHT_BLUE','CRYS_TEXTBOX'],rows
    text=(root/'color/data/map_palettes.asm').read_text(); section=text.split('; 0x2b:')[1].split('; 0x2c:')[0]; actual=[list(map(int,m)) for m in re.findall(r'RGB\s+(\d+),(\d+),(\d+)',section)]; assert actual==report['gold_water_rgb']
    if ref:
        assets,expected=build(root,ref); assert report==expected; assert all(read_asset(root/ST/n)==v for n,v in assets.items())
        # Gold/Crystal indoor colors are identical; existing lobby slots match Gold.
        for ed in ['gold','crystal']:
            data=(Path(ref)/ed/'gfx/tilesets/bg_tiles.pal').read_text().split('; indoor')[1].split('; overworld water')[0]
            colors=[list(map(int,re.findall(r'\d+',line.split(';')[0]))) for line in data.splitlines() if 'RGB' in line]
            for i,name in enumerate(rows[8:15]):
                constants=(root/'color/data/map_palettes.asm').read_text(); seg=re.search(r'; 0x[0-9a-f]+: '+name+r'\b(.*?)(?=; 0x|\Z)',constants,re.S).group(1)
                rgb=[int(x) for t in re.findall(r'RGB\s+(\d+),(\d+),(\d+)',seg) for x in t]; assert rgb==colors[i],(ed,name,rgb,colors[i])
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--project',type=Path,default=ROOT);p.add_argument('--reference',type=Path);p.add_argument('--write',action='store_true');a=p.parse_args()
    if a.write:
        assets,report=build(a.project,a.reference); st=a.project/ST; manifest=json.loads((st/'manifest.json').read_text()); manifest.pop('outside_facade_merges',None);manifest['facade_410d']=report
        for n,v in assets.items():write_asset(st/n, v);manifest['assets'][n]=digest(v)
        (st/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(audit(a.project,a.reference),indent=2))
