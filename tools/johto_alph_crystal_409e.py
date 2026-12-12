#!/usr/bin/env python3
"""REF-409E offline Crystal Alph candidates. No active IDs, hooks, or ROM registration.

The shared two-bank Crystal atlas is compacted by exact (pixels, palette tag).
Existing Gold art wins, without changing any of the existing Gold runtime assets.
All source Warp events are recorded, not activated. Run with --reference to
re-read the verified original Gold/Crystal source trees.
"""
from __future__ import annotations
try:
    from tools.johto_png_assets import read_asset, write_asset, source_path
except ImportError:
    from johto_png_assets import read_asset, write_asset, source_path

import argparse
from collections import Counter, deque
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re

from PIL import Image
from johto_gate_palette_audit_310 import palette_tags, color_bands
from johto_indoor_tiles_converter import strict_2bpp
from johto_warp_field_entry_gate import active_ids, registered_routes

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_alph_crystal_stage')
GOLD_STAGE = Path('data/johto_alph_stage')
FAMILIES = (('Kabuto', 'KABUTO', 'kabuto'), ('Omanyte', 'OMANYTE', 'omanyte'),
            ('Aerodactyl', 'AERODACTYL', 'aerodactyl'), ('HoOh', 'HO_OH', 'ho_oh'))
LAYOUTS = [('ItemRoom', 'ruins_of_alph', 4, 5)] + [
    (name + 'WordRoom', key + '_word_room', 10, h)
    for (name, _, key), h in zip(FAMILIES, (7, 8, 7, 12))]
ROLE_NAMES = ('FLOOR', 'WALL', 'PIT', 'WARP_CARPET_DOWN')  # offline only
BASE_PREFIX = 'RUINS_OF_ALPH_'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def json_bytes(data):
    return (json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True) + '\n').encode()


def tile(im, i):
    x, y = i % 16 * 8, i // 16 * 8
    return im.crop((x, y, x + 8, y + 8)).tobytes()


def png(im):
    out = BytesIO()
    im.save(out, format='PNG')
    return out.getvalue()


def src_slot(i):
    require(0 <= i < 96 or 128 <= i < 224, f'unsupported Crystal tile ${i:02x}')
    return i if i < 96 else i - 32


def collisions(data):
    rows = [tuple(v.strip() for v in s.split(',')) for s in
            re.findall(r'^\s*tilecoll\s+([^;\n]+)', data.decode(), re.M)]
    require(len(rows) == 64 and all(len(r) == 4 for r in rows), 'collision table size')
    return rows


def roles(blocks, cols, rows, collision):
    require(len(blocks) == cols * rows, 'map dimensions')
    return [collision[blocks[y // 2 * cols + x // 2]][(y % 2) * 2 + x % 2]
            for y in range(rows * 2) for x in range(cols * 2)]


def day_rgb(data):
    day = data.decode().split('; day\n', 1)[1].split('; nite\n', 1)[0]
    result = {}
    for values, name in re.findall(r'^\s*RGB\s+([\d, ]+)\s*;\s*(\w+)', day, re.M):
        rgb = list(map(int, values.split(',')))
        require(len(rgb) == 12 and all(0 <= v <= 31 for v in rgb), 'DAY RGB source')
        result[name.upper()] = [rgb[i:i+3] for i in range(0, 12, 3)]
    require(len(result) == 8, 'DAY palette count')
    return result


def event_rows(text):
    return [{'x': int(x), 'y': int(y), 'target': dest, 'target_ordinal': int(o)}
            for x, y, dest, o in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)', text, re.M)]


def collect(reference):
    """Extract original, named inputs from the verified reference pack."""
    gold, crystal = Path(reference) / 'gold', Path(reference) / 'crystal'
    src = {'source/crystal_atlas.png': read_asset(crystal/'gfx/tilesets/ruins_of_alph.png'),
           'source/gold_day.pal': read_asset(gold/'gfx/tilesets/bg_tiles.pal'),
           'source/crystal_day.pal': read_asset(crystal/'gfx/tilesets/bg_tiles.pal')}
    atlas = Image.open(BytesIO(src['source/crystal_atlas.png'])).convert('RGBA')
    require(atlas.size == (128, 96), 'Crystal two-bank atlas')
    gfx_source = (crystal/'gfx/tilesets.asm').read_text()
    require(re.search(r'TilesetRuinsOfAlphGFX::\s*TilesetBetaWordRoomGFX::\s*TilesetHoOhWordRoomGFX::\s*TilesetKabutoWordRoomGFX::\s*TilesetOmanyteWordRoomGFX::\s*TilesetAerodactylWordRoomGFX::\s*INCBIN "gfx/tilesets/ruins_of_alph.2bpp.lz"', gfx_source), 'shared original atlas')
    # Actual source uses the same collision table for all Word Rooms.
    shared_coll = collisions(read_asset(crystal/'data/tilesets/beta_word_room_collision.asm'))
    for layout, key, w, h in LAYOUTS:
        src[f'source/{layout}.blk'] = read_asset(crystal/f'maps/RuinsOfAlph{layout}.blk')
        src[f'source/{layout}.metatiles.bin'] = read_asset(crystal/f'data/tilesets/{key}_metatiles.bin')
        src[f'source/{layout}.collision.asm'] = read_asset(crystal/f'data/tilesets/{key}_collision.asm')
        src[f'source/{layout}.palette.asm'] = read_asset(crystal/f'gfx/tilesets/{key}_palette_map.asm')
        require(Image.open(crystal/f'gfx/tilesets/{key}.png').convert('RGBA').tobytes() == atlas.tobytes(), 'shared atlas ' + layout)
        require(len(src[f'source/{layout}.blk']) == w*h, 'source layout size')
        if layout != 'ItemRoom':
            require(collisions(src[f'source/{layout}.collision.asm']) == shared_coll, 'shared Word collision ' + layout)
    src['source/PuzzleChamber.blk'] = read_asset(crystal/'maps/RuinsOfAlphPuzzleChamber.blk')
    dims = (crystal/'constants/map_constants.asm').read_text()
    headers = (crystal/'data/maps/maps.asm').read_text()
    attrs = (crystal/'data/maps/attributes.asm').read_text()
    blocks = (crystal/'data/maps/blocks.asm').read_text()
    records = {}
    for name, sym, key in FAMILIES:
        for kind, h in [('ItemRoom', 5), ('WordRoom', next(row[3] for row in LAYOUTS if row[0] == name+'WordRoom'))]:
            mapname = 'RuinsOfAlph'+name+kind
            symbol = BASE_PREFIX+sym+('_ITEM_ROOM' if kind=='ItemRoom' else '_WORD_ROOM')
            layout = kind if kind == 'ItemRoom' else name+kind
            w = 4 if kind == 'ItemRoom' else 10
            require(re.search(rf'^\s*map_const\s+{symbol},\s*{w},\s*{h}\b', dims, re.M), 'original map dimensions '+mapname)
            tileset = 'RUINS_OF_ALPH' if kind == 'ItemRoom' else key.upper()+'_WORD_ROOM'
            require(re.search(rf'^\s*map\s+{mapname},\s*TILESET_{tileset},\s*DUNGEON,\s*LANDMARK_RUINS_OF_ALPH,\s*MUSIC_UNION_CAVE,\s*TRUE,\s*PALETTE_DAY,', headers, re.M), 'original map header '+mapname)
            require(re.search(rf'^\s*map_attributes\s+{mapname},\s*{symbol},\s*\$00,\s*0\b', attrs, re.M), 'original map border/connections '+mapname)
            require(re.search(rf'^{mapname}_Blocks:\s*\n(?:\w+_Blocks:\s*\n)*\s*INCBIN "maps/RuinsOfAlph{layout}\.blk"', blocks, re.M), 'original map block alias '+mapname)
            records[symbol] = {'name': mapname, 'layout': layout, 'width_blocks': w, 'height_blocks': h,
                               'warps': event_rows((crystal/f'maps/{mapname}.asm').read_text())}
        chamber = 'RuinsOfAlph'+name+'Chamber'
        text = (crystal/f'maps/{chamber}.asm').read_text()
        require('changeblock 4, 0, $2e ; closed wall' in text and 'changeblock 4, 0, $30 ; open wall' in text, 'original wall states '+chamber)
        records[BASE_PREFIX+sym+'_CHAMBER'] = {'name': chamber, 'warps': event_rows(text), 'closed_block': 0x2e, 'open_block': 0x30}
    records[BASE_PREFIX+'INNER_CHAMBER'] = {'name': 'RuinsOfAlphInnerChamber', 'warps': event_rows((crystal/'maps/RuinsOfAlphInnerChamber.asm').read_text())}
    src['source/events.json'] = json_bytes(records)
    return src


def candidates(root, sources, layouts=LAYOUTS, role_names=ROLE_NAMES):
    """Build deterministic compact assets; preserve Gold by exact pixel + palette match."""
    gold = root/GOLD_STAGE
    gi = Image.open(gold/'ruins_of_alph.gold_96tiles.png').convert('RGBA')
    ci = Image.open(BytesIO(sources['source/crystal_atlas.png'])).convert('RGBA')
    gp = palette_tags((gold/'ruins_of_alph.gold_palette_map.asm').read_text())
    require(gi.size==(128,48) and len(gp)==96 and ci.size==(128,96), 'source atlas sizes')
    gold_rgb = day_rgb(sources['source/gold_day.pal'])
    crystal_rgb = day_rgb(sources['source/crystal_day.pal'])
    # The existing RPP dungeon DAY family must use the actual Gold RGB5 values.
    live_pal = color_bands((root/'color/data/map_palettes.asm').read_text())
    for tag, name in [('GRAY','OUTDOOR_GRAY'), ('BROWN','OUTDOOR_BROWN'),
                      ('YELLOW','OUTDOOR_YELLOW'), ('WATER','JOHTO_GOLD_DUNGEON_DAY_WATER')]:
        require(live_pal[name] == [tuple(v) for v in gold_rgb[tag]], 'RPP Gold DAY RGB drift '+tag)
    gpix = [tile(gi, i) for i in range(96)]
    cpix = [tile(ci, i) for i in range(192)]
    # Freeze every existing active Gold tile. Different-index pixel aliases are
    # allowed only with matching palette, not guessed from numeric IDs.
    gm = read_asset(gold/'ruins_of_alph.gold_metatiles.bin')
    live_blocks = {0}
    for name, _, _ in FAMILIES:
        live_blocks.update(read_asset(gold/f'RuinsOfAlph{name}Chamber.runtime.blk'))
        live_blocks.update(read_asset(gold/f'RuinsOfAlph{name}Chamber.gold.blk'))
    live_blocks.update(read_asset(gold/'RuinsOfAlphInnerChamber.gold.blk'))
    active_tiles = {i for b in live_blocks for i in gm[b*16:b*16+16]}
    crystal_common_tags = palette_tags(sources['source/ItemRoom.palette.asm'].decode())
    require(all(gpix[i]==cpix[i] and gp[i]==crystal_common_tags[i] for i in active_tiles), 'existing Gold art/palette drift')
    gold_keys = {}
    for i in range(96):
        gold_keys.setdefault((gpix[i], gp[i]), i)
    result, reviews = {}, {}
    for layout, _, w, h in layouts:
        pre = f'source/{layout}'
        b, m = sources[pre+'.blk'], sources[pre+'.metatiles.bin']
        coll = collisions(sources[pre+'.collision.asm'])
        tags = palette_tags(sources[pre+'.palette.asm'].decode())
        require(len(tags)==192 and len(m)==1024, 'Crystal atlas metadata '+layout)
        used_blocks = set(b)|{0}
        used = sorted({t for v in used_blocks for t in m[v*16:v*16+16]})
        keys, mapping, origin, packed = {}, {}, {}, []
        for t in used:
            s = src_slot(t)
            p = tags[s]
            require(p in gold_rgb and gold_rgb[p] == crystal_rgb[p], 'common DAY RGB mismatch '+p)
            k = (cpix[s], p)
            if k not in keys:
                keys[k] = len(packed)
                g = gold_keys.get(k)
                if g is not None:
                    packed.append((gpix[g], gp[g]))
                    origin[str(keys[k])] = {'edition':'gold', 'source_tile':g, 'palette':p}
                else:
                    # No identical Gold picture + tag. There must not even be
                    # an exact Gold picture with a different tag in this batch.
                    require(cpix[s] not in gpix, 'Gold picture with a different palette needs explicit review')
                    packed.append(k)
                    origin[str(keys[k])] = {'edition':'crystal', 'source_tile':t, 'palette':p}
            mapping[str(t)] = keys[k]
        require(len(packed)<=96, 'compact 96-tile limit '+layout)
        atlas = Image.new('RGBA',(128,48),(0,0,0,255))
        dest_tags = ['GRAY']*96
        for i,(pixels,p) in enumerate(packed):
            atlas.paste(Image.frombytes('RGBA',(8,8),pixels),(i%16*8,i//16*8));dest_tags[i]=p
        # Unused metatiles fail closed in this offline candidate (never loaded).
        meta = bytearray(1024)
        for v in used_blocks:
            meta[v*16:v*16+16] = bytes(mapping[str(t)] for t in m[v*16:v*16+16])
        grid = roles(b,w,h,coll)
        require(set(grid)<=set(role_names), 'unreviewed collision roles '+layout)
        for v in used_blocks:
            for j,t in enumerate(m[v*16:v*16+16]):
                d=meta[v*16+j]; s=src_slot(t)
                require(tile(atlas,d)==cpix[s] and dest_tags[d]==tags[s], 'pixel/tag roundtrip '+layout)
        output = f'candidate/{layout}'
        result[output+'.blk']=b
        result[output+'.compact.png']=png(atlas)
        result[output+'.compact.bin']=strict_2bpp(atlas,96)
        result[output+'.metatiles.bin']=bytes(meta)
        result[output+'.palette.asm']=(''.join('    tilepal 0, '+', '.join(dest_tags[i:i+8])+'\n' for i in range(0,96,8))).encode()
        result[output+'.roles.bin']=bytes(role_names.index(v) for v in grid)
        reviews[layout]={'width_blocks':w,'height_blocks':h,'used_source_tiles':len(used),'compact_tiles':len(packed),'gold_slots':sum(v['edition']=='gold' for v in origin.values()), 'crystal_slots':sum(v['edition']=='crystal' for v in origin.values()),'tile_remap':mapping,'slot_sources':origin,'collision_counts':dict(Counter(grid))}
    return result, reviews, sorted(active_tiles), gold_rgb


def plan(root, sources, reviews):
    records = json.loads(sources['source/events.json'])
    new = {k:v for k,v in records.items() if 'layout' in v}
    require(len(new)==8,'eight new map records')
    routes = []
    # The original one-based ordinals are intentionally NOT translated to live RPP indices.
    for key, r in records.items():
        for i, v in enumerate(r['warps'], 1):
            if key not in new and v['target'] not in new:
                continue
            dest = records[v['target']]['warps'][v['target_ordinal']-1]
            if key in new:
                lay=r['layout']; b=sources[f'source/{lay}.blk']; cl=collisions(sources[f'source/{lay}.collision.asm']); w,h=r['width_blocks'],r['height_blocks']; x,y=v['x'],v['y']
                require(0<=x<w*2 and 0<=y<h*2,'source warp bounds')
                role=cl[b[y//2*w+x//2]][2*(y%2)+x%2]
            else:
                require(i==5 and (v['x'],v['y'])==(4,0),'hidden wall warp')
                role='CONDITIONAL_HIDDEN_WALL'
            routes.append({'from':key,'source_ordinal':i,'x':v['x'],'y':v['y'],'role':role,'target':v['target'],'target_ordinal':v['target_ordinal'],'target_xy':[dest['x'],dest['y']],'status':'STAGED_NOT_REGISTERED'})
    require(len(routes)==32,'four families x eight original event records')
    require(Counter(r['role'] for r in routes)==Counter({'CONDITIONAL_HIDDEN_WALL':4,'WARP_CARPET_DOWN':8,'PIT':12,'FLOOR':8}),'route role distribution')
    # Check four actual destinations in the currently used Gold inner chamber.
    current = read_asset(root/GOLD_STAGE/'RuinsOfAlphInnerChamber.gold_roles.bin')
    from johto_alph_390a import ROLES
    landings = [r for r in routes if r['target']==BASE_PREFIX+'INNER_CHAMBER']
    require(len(landings)==4 and all(ROLES[current[y*20+x]]=='FLOOR' for x,y in (r['target_xy'] for r in landings)), 'Gold inner-chamber landing floor')
    # Coordinate reachability is an offline geometry check, not emulation.
    # FLOOR Warp records in the text rooms are arrival markers pending review,
    # not proof of a reverse walkable Warp into a pit.
    for k, row in new.items():
        layout=row['layout']; w=row['width_blocks']*2; h=row['height_blocks']*2
        grid=roles(sources[f'source/{layout}.blk'],w//2,h//2,collisions(sources[f'source/{layout}.collision.asm']))
        walk={(x,y) for y in range(h) for x in range(w) if grid[y*w+x]!='WALL'}
        points={(v['x'],v['y']) for v in row['warps']}
        seen={next(iter(points))}; q=deque(seen)
        while q:
            x,y=q.popleft()
            for v in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if v in walk and v not in seen:
                    seen.add(v); q.append(v)
        require(points<=seen, 'disconnected original event points '+k)
    return routes


def build_contract(root,sources):
    outputs,reviews,active_tiles,colors=candidates(root,sources)
    routeplan=plan(root,sources,reviews)
    old=read_asset(root/GOLD_STAGE/'RuinsOfAlphKabutoChamber.gold.blk')
    native=sources['source/PuzzleChamber.blk']
    require(len(old)==len(native)==20 and [(i,a,b) for i,(a,b) in enumerate(zip(old,native)) if a!=b]==[(1,6,0x2d),(2,7,0x30)], 'original puzzle chamber layout difference')
    pc=collisions(sources['source/ItemRoom.collision.asm'])
    require(pc[0x2e]==('WALL','WALL','FLOOR','FLOOR') and pc[0x30]==('CAVE','WALL','FLOOR','FLOOR'),'closed/open wall collision')
    files={**sources,**outputs}
    contract={'schema':'ref409e-alph-crystal-offline-v1','status':'STAGED_NOT_REGISTERED','new_maps':8,'unique_layouts':5,'routes':routeplan,'layouts':reviews,'existing_gold_tiles_verified':active_tiles,'gold_day_rgb':colors,'offline_role_encoding':ROLE_NAMES,'existing_puzzle_room_changes_pending':{'gold_to_crystal_block_changes':[[1,6,45],[2,7,48]],'closed_wall_block':46,'open_wall_block':48,'hidden_entry_xy':[4,0],'status':'NO_LIVE_CHANGE'},'assets':{k:digest(v) for k,v in sorted(files.items())}}
    return files, contract


def audit(root=ROOT, reference=None):
    root=Path(root); stage=root/STAGE
    contract=json.loads((stage/'contract.json').read_text())
    expected_paths = {source_path(stage/k).relative_to(stage).as_posix() for k in contract['assets']} | {'contract.json'}
    actual_paths = {p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file()}
    require(actual_paths == expected_paths, 'unexpected or missing offline stage files: ' + str(sorted(actual_paths ^ expected_paths)))
    sources={k:read_asset(stage/k) for k in contract['assets'] if k.startswith('source/')}
    if reference:
        require(sources==collect(reference),'verified original reference snapshot drift')
        for name in ('ruins_of_alph.gold_96tiles.png','ruins_of_alph.gold_palette_map.asm','ruins_of_alph.gold_metatiles.bin'):
            p=root/GOLD_STAGE/name; g=Path(reference)/'gold'
            if name.endswith('.png'):
                require(Image.open(p).convert('RGBA').tobytes()==Image.open(g/'gfx/tilesets/ruins_of_alph.png').convert('RGBA').tobytes(),'Gold atlas original')
            else:
                q=g/('gfx/tilesets/ruins_of_alph_palette_map.asm' if 'palette' in name else 'data/tilesets/ruins_of_alph_metatiles.bin')
                require(read_asset(p)==read_asset(q),'Gold original '+name)
    files,expected=build_contract(root,sources)
    require(json.loads(json_bytes(expected))==contract,'offline contract mismatch')
    for k,v in files.items():
        require(read_asset(stage/k)==v,'staged asset mismatch '+k)
    # Verify the live hidden routes against the staged source contract.
    fixed=(root/'constants/johto_fixed_map_ids.asm').read_text(); pilot=(root/'engine/johto_pilot_runtime.asm').read_text()
    ids=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    rr=registered_routes(pilot)
    require(set(ids)==set(range(244)) and all(ids[i]==i for i in range(232,240)) and len(rr)==len(set(rr))==835,'live roster/routes changed')
    for name in json.loads(sources['source/events.json']):
        if name.endswith(('_ITEM_ROOM','_WORD_ROOM')):
            symbol='JOHTO_'+name+'_LOCAL_ID'
            require(symbol in fixed and any(symbol in route.split(',') for route in rr),'unreviewed hidden-room Warp '+name)
    for folder in ('data','engine','color','home','maps','scripts'):
        for path in (root/folder).rglob('*.asm'):
            if stage in path.parents: continue
            require(str(STAGE) not in path.read_text(errors='replace'),'staged resource referenced by live ASM '+str(path.relative_to(root)))
    require(str(STAGE) not in (root/'main.asm').read_text(),'stage linked into main')
    from johto_alph_390a import audit as audit_gold
    audit_gold(root, reference)
    return {k:{f:v[f] for f in ('used_source_tiles','compact_tiles','gold_slots','crystal_slots')} for k,v in contract['layouts'].items()}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project',type=Path,default=ROOT)
    p.add_argument('--reference',type=Path,default=os.environ.get('RPP_MAP_REFERENCE_ROOT'),
                   help='verified reference root (or RPP_MAP_REFERENCE_ROOT)')
    p.add_argument('--prepare',action='store_true',help='generate offline candidate files from verified reference')
    a=p.parse_args()
    if a.prepare:
        require(a.reference is not None,'--prepare requires --reference')
        files,contract=build_contract(a.project,collect(a.reference))
        files['contract.json']=json_bytes(contract)
        for k,v in files.items():
            path=a.project/STAGE/k;path.parent.mkdir(parents=True,exist_ok=True);write_asset(path, v)
    print('PASS offline Alph candidates:',audit(a.project,a.reference))


if __name__=='__main__': main()
