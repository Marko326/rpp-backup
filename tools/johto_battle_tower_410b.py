#!/usr/bin/env python3
"""Exact, offline 8-row Battle Tower atlas and localized Route40 gate plan.

No runtime activation. Each phase uses only the existing 96 tile slots. Changing
phases requires a future map-specific VRAM/palette owner and scroll/reload tests.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from io import BytesIO
import json
import os
import re
from pathlib import Path
from PIL import Image
from johto_battle_tower_410a import ROOT, LIVE, audit as audit410a, coll, role, require, digest, dump, tile, src_slot, day_rgb, palette_tags, strict_2bpp

REPORT = Path('docs/REF410B_BATTLE_TOWER_ATLAS.json')
SPAN, LIMIT = 8, 96
GUARDS = (*LIVE, Path('home.asm'), Path('color/wram.asm'), Path('color/loadpalettes.asm'), Path('color/refreshmaps.asm'), Path('vram.asm'), Path('engine/overworld/map_name_sign.asm'), Path('gfx/tilesets/johto_olivine_roofs.png'))

def allocate(rows, border_ids, span=SPAN):
    """Interval coloring; each source tile owns a slot throughout all views
    that can contain it. Use conservative first/last row even for gaps."""
    require(span>=2, 'span')
    occurrences=defaultdict(list)
    for y,row in enumerate(rows):
        for t in row | border_ids:
            occurrences[t].append(y)
    intervals={t:(min(ys)-span+1,max(ys)) for t,ys in occurrences.items()}
    # The border is present even when a guard window is wholly outside the map.
    intervals.update({t:(-span+1,len(rows)-1) for t in border_ids})
    slots=[]; mapping={}
    for t,(start,end) in sorted(intervals.items(), key=lambda item:(item[1][0],item[0])):
        free=[i for i,s in enumerate(slots) if s[-1][2]<start]
        if free: i=min(free,key=lambda i:(slots[i][-1][2],i))
        else: i=len(slots); slots.append([])
        slots[i].append((t,start,end)); mapping[t]=i
    require(len(slots)<=LIMIT,'atlas exceeds 96 slots')
    # Fill inactive slots with the nearest previous pattern (or first pattern
    # if not used yet), so no needless changes at interval ends.
    phases=[]
    for q in range(-span+1,len(rows)):
        state=[]
        for s in slots:
            state.append(next((t for t,start,end in reversed(s) if start<=q),s[0][0]))
        state+= [None]*(LIMIT-len(state))
        if not phases or phases[-1]['tiles']!=state:
            phases.append({'start':q,'end':q,'tiles':state})
        else: phases[-1]['end']=q
    return mapping,phases,intervals


def window(rows, border, q, span=SPAN):
    return set(border).union(*(rows[y] for y in range(max(0,q),min(len(rows),q+span))))


def phase_at(phases,q):
    return next(p for p in phases if p['start']<=q<=p['end'])


def prove(rows,border,mapping,phases,span=SPAN):
    """Every full-width 8-row guarded view round-trips. Adjacent phases only
    overwrite slots outside their common 7 rows; the actual 5-row backup and
    one-step old/new views must be placed inside that common guard by runtime."""
    require(all(len(p['tiles'])==LIMIT for p in phases),'phase width')
    counts=[]; transitions=[]
    for q in range(-span+1,len(rows)):
        state=phase_at(phases,q)['tiles']; used=window(rows,border,q,span)
        require(all(state[mapping[t]]==t for t in used),'view mismatch')
        require(len({mapping[t] for t in used})==len(used),'slot alias')
        counts.append(len(used))
        if q==-span+1: continue
        before=phase_at(phases,q-1)['tiles']
        common=window(rows,border,q,span-1)
        changed=[i for i,(a,b) in enumerate(zip(before,state)) if a!=b]
        require(not set(changed)&{mapping[t] for t in common},'visible slot overwrite')
        if changed:
            transitions.append({'guard_start':q,'slots':changed,'bytes':16*len(changed)})
    return max(counts),transitions


def atlas(ref,ed,ts):
    image=Image.open(ref/ed/f'gfx/tilesets/{ts}.png').convert('RGBA')
    tags=palette_tags((ref/ed/f'gfx/tilesets/{ts}_palette_map.asm').read_text())
    require(len(tags)==image.width*image.height//64,'palette size')
    return [(tile(image,i),tag) for i,tag in enumerate(tags)]


def route_plan(root,ref):
    g=(ref/'gold/maps/Route40.blk').read_bytes(); c=(ref/'crystal/maps/Route40.blk').read_bytes()
    gm=(ref/'gold/data/tilesets/johto_metatiles.bin').read_bytes(); cm=(ref/'crystal/data/tilesets/johto_metatiles.bin').read_bytes()
    gc=coll((ref/'gold/data/tilesets/johto_collision.asm').read_text()); cc=coll((ref/'crystal/data/tilesets/johto_collision.asm').read_text())
    ga=atlas(ref,'gold','johto'); ca=atlas(ref,'crystal','johto')
    require(len(g)==len(c)==180,'Route40 dimensions')
    # Use the original Crystal gate and its immediate tree/fence apron, NOT the
    # redesigned shoreline. Preserve the entire east/south connection edges.
    b=bytes(v if 3<=i%10<=7 and i//10<3 else g[i] for i,v in enumerate(c))
    changes=[]
    for i,(a,d) in enumerate(zip(g,b)):
        if a==d: continue
        require(gm[d*16:d*16+16]==cm[d*16:d*16+16] and gc[d]==cc[d] and all(ga[t]==ca[t] for t in gm[d*16:d*16+16]),'Gold block not exact')
        changes.append({'x':i%10,'y':i//10,'gold':a,'crystal':d})
    require(len(changes)==13,'localized block count')
    old={(x,y):role(g,10,x,y,gc) for y in range(36) for x in range(20)}
    new={(x,y):role(b,10,x,y,gc) for y in range(36) for x in range(20)}
    water={k for k,v in old.items() if v=='WATER'}
    require(len(water)==466 and water=={k for k,v in new.items() if v=='WATER'},'water coordinates changed')
    require(all(old[k]==new[k] for k in old if k[0] in (0,19) or k[1]==35),'connection edge changed')
    rocks={(12,8),(11,7),(13,6)}
    require(all(old[k]==new[k]=='FLOOR' for k in rocks),'rock positions changed')
    require(new[9,5]=='DOOR' and new[9,6]=='FLOOR','gate approach')
    def component(grid, origin):
        allowed={k for k,v in grid.items() if v=='FLOOR'}-rocks
        require(origin in allowed,'approach origin')
        seen={origin}; todo=[origin]
        while todo:
            x,y=todo.pop()
            for k in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if k in allowed-seen: seen.add(k);todo.append(k)
        return seen
    reach=component(new,(9,6)); old_reach=component(old,(9,6))
    east=[y for y in (2,4,5,6,7) if (19,y) in reach]
    require(east==[4,5,6,7] and east==[y for y in (2,4,5,6,7) if (19,y) in old_reach],'east approach')
    lost=[list(k) for k in old if old[k]=='FLOOR' and new[k]!='FLOOR']
    require(len(lost)==20,'old save blocked count')
    return {'changes':changes,'water_cells':len(water),'rocks':sorted(map(list,rocks)),'door':[9,5],'approach':[9,6],'reachable_east_lanes':east,'old_floor_now_blocked':lost,'candidate_sha256':digest(b)},b


def build(root,ref):
    root,ref=Path(root),Path(ref)
    audit410a(root,ref)  # revalidate complete source hashes and old live scope
    outside='battle_tower_outside'
    a=atlas(ref,'crystal',outside); gold={}
    for ts in ('johto','johto_modern'):
        for i,k in enumerate(atlas(ref,'gold',ts)): gold.setdefault(k,(ts,i,k))
    m=(ref/'crystal/data/tilesets/battle_tower_outside_metatiles.bin').read_bytes()
    b=(ref/'crystal/maps/BattleTowerOutside.blk').read_bytes()
    cs=coll((ref/'crystal/data/tilesets/battle_tower_outside_collision.asm').read_text())
    require(len(b)==140,'outdoor dimensions')
    blocks=set(b)|{5}
    ids=lambda bs:{t for k in bs for t in m[k*16:k*16+16]}
    rows=[ids(set(b[y*10:y*10+10])) for y in range(14)]; border=ids({5})
    mapping,phases,intervals=allocate(rows,border)
    max_window,transitions=prove(rows,border,mapping,phases)
    require(len(mapping)==121 and max(mapping.values())+1==89 and max_window==89 and len(phases)==5,'expected exact plan')
    # Reuse verified exact Gold art where available. Unique source artwork
    # stays Crystal, not a nearest-pixel substitution. Semantic review pending.
    chosen={}; provenance={}
    for t in mapping:
        k=a[src_slot(t)]
        if k in gold:
            ts,i,art=gold[k]; chosen[t]=art; provenance[str(t)]=f'Gold/{ts}/${i:02x}'
        else: chosen[t]=k; provenance[str(t)]=f'Crystal/{outside}/${t:02x}'
        require(chosen[t]==k,'Gold art/tag mismatch')
    # The standard gate roof is dynamically overlaid in the existing Gold
    # Route40 runtime. Do not mistake the unpatched Gold atlas for its final art.
    exact_gold_matches=sum(v.startswith('Gold/') for v in provenance.values())
    roof=Image.open(root/'gfx/tilesets/johto_olivine_roofs.png').convert('RGBA')
    ref_roof=Image.open(ref/'gold/gfx/tilesets/roofs/olivine.png').convert('RGBA')
    require(roof.size==ref_roof.size==(24,24) and roof.tobytes()==ref_roof.tobytes(),'Gold local roof art')
    roof_ids=set(range(0x0a,0x13))
    gate_blocks={0x18,0x2e,0x2f}
    require(roof_ids<=ids(gate_blocks) and not roof_ids&ids(blocks-gate_blocks),'roof must be gate-only')
    for t in roof_ids:
        i=t-0x0a; x,y=i%3*8,i//3*8
        chosen[t]=(roof.crop((x,y,x+8,y+8)).tobytes(),'ROOF')
        provenance[str(t)]=f'Gold/roofs/olivine/${i:02x}'
    roof_text=(root/'color/loadpalettes.asm').read_text().split('JohtoCianwoodRoofPalette299:',1)[1].split('JohtoRoute42RoofPalette300:',1)[0]
    roof_rgb=[list(map(int,v)) for v in re.findall(r'RGB\s+(\d+),\s*(\d+),\s*(\d+)',roof_text)]
    require(roof_rgb==[[27,31,27],[15,10,31],[7,5,15],[7,7,7]],'Gold local roof RGB')
    rgb=day_rgb((ref/'gold/gfx/tilesets/bg_tiles.pal').read_bytes())
    crgb=day_rgb((ref/'crystal/gfx/tilesets/bg_tiles.pal').read_bytes())
    require(all(rgb[tag]==crgb[tag] for _,tag in chosen.values()),'base outdoor RGB differs')
    # One existing ROOF palette is shared with the tower facade. Candidate
    # uses the Gold local purple throughout; no additional text palette slot.
    rgb['ROOF']=roof_rgb
    meta=bytearray(len(m))
    for k in blocks: meta[k*16:k*16+16]=bytes(mapping[t] for t in m[k*16:k*16+16])
    out={'BattleTowerOutside.blk':b,'outside.metatiles.bin':bytes(meta), 'outside.collision.json':dump({str(k):cs[k] for k in sorted(blocks)}),'outside.gold_day_rgb.json':dump(rgb)}
    for i,p in enumerate(phases):
        im=Image.new('RGBA',(128,48),(255,255,255,255)); tags=[]
        for j,t in enumerate(p['tiles']):
            if t is None: tags.append('GRAY');continue
            art,tag=chosen[t];im.paste(Image.frombytes('RGBA',(8,8),art),(j%16*8,j//16*8));tags.append(tag)
        out[f'outside.phase{i}.2bpp.bin']=strict_2bpp(im,96)
        out[f'outside.phase{i}.palette.asm']=(''.join('    tilepal 0, '+', '.join(tags[k:k+8])+'\n' for k in range(0,96,8))).encode()
        # Explicitly round-trip the remapped metatiles throughout each guard.
        for q in range(p['start'],p['end']+1):
            for y in range(max(0,q),min(14,q+SPAN)):
                for k in set(b[y*10:y*10+10])|{5}:
                    require(all(p['tiles'][meta[k*16+j]]==t and (t in roof_ids or chosen[t]==a[src_slot(t)]) for j,t in enumerate(m[k*16:k*16+16])),'art/label roundtrip')
    route,rb=route_plan(root,ref);out['Route40.localized.blk']=rb
    report={'schema':'ref410b-battle-tower-guarded-atlas-v1','status':'OFFLINE_NOT_RUNTIME','live_sha256':{str(p):digest((root/p).read_bytes()) for p in GUARDS},'source_keys':len(mapping),'slots':max(mapping.values())+1,'guard_rows':SPAN,'max_window_keys':max_window,'mapping':{str(t):i for t,i in mapping.items()},'row_tiles':[sorted(v) for v in rows],'border_tiles':sorted(border),'phases':phases,'transitions':transitions,'exact_gold_matches':exact_gold_matches,'gold_local_roof_tiles':sorted(roof_ids),'gold_local_roof_rgb':roof_rgb,'roof_palette_policy':'Gold Route40 local ROOF palette also colors Crystal tower facade; candidate, review appearance before runtime','provenance':provenance,'route40':route,'output_sha256':{k:digest(v) for k,v in out.items()},'runtime_requirements':['map-specific guard coordinate and phase selection on load/Continue/menu return','VRAM tile and WRAM2 palette-slot writes synchronized with LCD/VBlank before view changes; no new ROM0 hotpath without measured budget','confirm actual BG ring, scrolling and palette ownership; no global extension','semantic same-material Gold review, tower facade Gold-ROOF appearance and animation review','register IDs, headers, collision, warps and closed service doors only after runtime proof']}
    return report,out


def audit(root=ROOT,reference=None):
    root=Path(root);report=json.loads((root/REPORT).read_text())
    require(report['status']=='OFFLINE_NOT_RUNTIME','status')
    require(report['live_sha256']=={str(p):digest((root/p).read_bytes()) for p in GUARDS},'live scope changed')
    require((report['source_keys'],report['slots'],report['guard_rows'],len(report['phases']))==(121,89,8,5),'capacity contract')
    rows=[set(v) for v in report['row_tiles']]; border=set(report['border_tiles'])
    mapping,phases,_=allocate(rows,border)
    require(report['mapping']=={str(t):i for t,i in mapping.items()} and phases==report['phases'],'atlas schedule changed')
    max_window,transitions=prove(rows,border,mapping,phases)
    require(max_window==report['max_window_keys'] and transitions==report['transitions'],'transition proof changed')
    require(len(report['route40']['changes'])==13 and report['route40']['water_cells']==466,'route contract')
    if reference:
        r,_=build(root,reference);require(r==report,'reference replay mismatch')
    return {'slots':89,'phases':5,'transitions':len(report['transitions']),'route_changes':13,'reference_replayed':bool(reference),'active':240,'warps':814}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',type=Path,default=ROOT);p.add_argument('--reference',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));p.add_argument('--prepare',action='store_true');p.add_argument('--export',type=Path)
    a=p.parse_args()
    if a.prepare or a.export:
        require(a.reference,'reference required');r,out=build(a.project,a.reference)
        if a.prepare:(a.project/REPORT).write_bytes(dump(r))
        if a.export:
            dest=a.export.resolve();require(not dest.is_relative_to(a.project.resolve()),'export outside repository');dest.mkdir(parents=True,exist_ok=True)
            for n,v in out.items():(dest/n).write_bytes(v)
    print('PASS guarded atlas offline:',audit(a.project,a.reference))

if __name__=='__main__':main()
