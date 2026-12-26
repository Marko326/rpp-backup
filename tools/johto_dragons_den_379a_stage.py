#!/usr/bin/env python3
"""Gold 1.01 Dragon's Den physical resource and R2 runtime activation gate."""
from __future__ import annotations
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset

import argparse
import os
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

try:
    from .johto_gold_tileset_semantics import collision_rows, resolve_tileset_resources
    from .johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects, trace_arrival
    from .rpp_version import version_at_least
except ImportError:
    from johto_gold_tileset_semantics import collision_rows, resolve_tileset_resources
    from johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects, trace_arrival
    from rpp_version import version_at_least

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_dragons_den_stage')
CONTRACT = STAGE / 'REF379A_gold_contract.json'
# Offline role encoding ONLY. Values 13/14 are not a new runtime ABI.
ROLES = ('FLOOR', 'WALL', 'WATER', 'UP_WALL', 'HOP_DOWN', 'HOP_LEFT',
         'WARP_CARPET_DOWN', 'CAVE', 'LADDER', 'WATERFALL', 'HOP_RIGHT',
         'HOP_DOWN_LEFT', 'HOP_DOWN_RIGHT', 'BUOY', 'WHIRLPOOL', 'DOOR')
MAPS = (
    ('DRAGONS_DEN_1F', 'DragonsDen1F', 100, 'TILESET_CAVE', 5, 9, 0x09),
    ('DRAGONS_DEN_B1F', 'DragonsDenB1F', 101, 'TILESET_JOHTO', 20, 18, 0x71),
)
CONTRACT_SHA256 = '7ed9764c6f7f9d09804cda41765edb412e0e3dd691bedf283a5c0dcd7f965946'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def gold_snapshot(gold):
    """Read original dimensions, block data, roles, profiles and warp ordinals."""
    dims = (gold / 'constants/map_constants.asm').read_text()
    attrs = (gold / 'data/maps/attributes.asm').read_text()
    profiles = (gold / 'data/maps/maps.asm').read_text()
    assets = {}
    atlases = {}
    records = {}

    def read_map(sym, name, ident, tileset, w, h, border):
        if not re.search(rf'^\s*map_const\s+{sym},\s*{w},\s*{h}\b', dims, re.M):
            raise ValueError(f'{name}: original dimensions differ')
        if not re.search(rf'^\s*map_attributes\s+{name},\s*{sym},\s*\${border:02x}\b', attrs, re.M | re.I):
            raise ValueError(f'{name}: original border differs')
        b = read_asset(gold / 'maps' / f'{name}.blk')
        table = collision_rows(gold, tileset)
        if len(b) != w*h or any(v >= len(table) for v in b):
            raise ValueError(f'{name}: invalid original block data')
        grid = [table[b[y//2*w+x//2]][y%2*2+x%2] for y in range(2*h) for x in range(2*w)]
        def role(x, y):
            return grid[y*2*w+x] if 0 <= x < 2*w and 0 <= y < 2*h else 'OUTSIDE'
        warps = []
        source = (gold / 'maps' / f'{name}.asm').read_text()
        for x, y, target, ordinal in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*([A-Z_0-9]+),\s*(\d+)', source, re.M):
            x, y, ordinal = int(x), int(y), int(ordinal)
            if role(x, y) == 'OUTSIDE' or ordinal < 1:
                raise ValueError(f'{name}: invalid Warp')
            warps.append(dict(x=x, y=y, target=target, target_gold_ordinal=ordinal,
                              source_role=role(x, y),
                              neighbors={d: role(x+dx, y+dy) for d, dx, dy in
                                         [('north',0,-1),('south',0,1),('west',-1,0),('east',1,0)]}))
        atlas_path = resolve_tileset_resources(gold, tileset)['metatiles']
        atlases[tileset] = dict(source=atlas_path, sha256=sha(read_asset(gold / atlas_path)))
        result = dict(id=ident, name=name, tileset=tileset, size_blocks=[w,h],
                      size_cells=[2*w,2*h], border=border, border_roles=list(table[border]),
                      blocks_sha256=sha(b), role_counts=dict(Counter(grid)), warps=warps)
        if sym.startswith('DRAGONS_DEN'):
            if not re.search(rf'^\s*map\s+{name},\s*{tileset},\s*CAVE,\s*LANDMARK_DRAGONS_DEN,\s*MUSIC_DRAGONS_DEN,\s*TRUE,\s*PALETTE_NITE,', profiles, re.M):
                raise ValueError(f'{name}: original environment/profile differs')
            roles = bytes(ROLES.index(v) for v in grid)
            result['roles_sha256'] = sha(roles)
            assets[STAGE / (name + '.gold.blk')] = b
            assets[STAGE / (name + '.gold_roles.bin')] = roles
        records[sym] = result

    for row in MAPS:
        read_map(*row)
    read_map('BLACKTHORN_CITY', 'BlackthornCity', 71, 'TILESET_JOHTO', 20, 18, 0x71)
    # Only the Dragon's Den entrance belongs to this stage; other town warps
    # remain in the original list so Gold ordinal #8 cannot shift unnoticed.
    links = [(sym, i, a) for sym, rec in records.items() for i, a in enumerate(rec['warps'], 1)
             if sym != 'BLACKTHORN_CITY' or a['target'] == 'DRAGONS_DEN_1F']
    if len(links) != 6:
        raise ValueError('expected six directed Dragon\'s Den Warps')
    for sym, ordinal, a in links:
        back = records[a['target']]['warps'][a['target_gold_ordinal']-1]
        if (back['target'], back['target_gold_ordinal']) != (sym, ordinal):
            raise ValueError(f'{sym} #{ordinal}: nonreciprocal Gold Warp')
    return dict(stage='REF-379A_INACTIVE_PHYSICAL_RESOURCES', role_encoding=list(ROLES),
                environment='CAVE', palette='PALETTE_NITE', music='MUSIC_DRAGONS_DEN',
                landmark='LANDMARK_DRAGONS_DEN', atlases=atlases, maps=records), assets


CRYSTAL_CONTRACT = STAGE / 'REF379C_crystal_contract.json'
CRYSTAL_SHA256 = '71f858087a4d9d720057621375ac0a229465e497e9325e9adbe4bf72e02991a6'
CRYSTAL_ROLES = ROLES + ('HEADBUTT_TREE',)


def crystal_cells(root, name):
    raw = read_asset(root / CRYSTAL_CONTRACT)
    if sha(raw) != CRYSTAL_SHA256:
        raise ValueError('Crystal contract drift')
    contract = json.loads(raw)
    rec = contract['maps'][name]
    w, h = rec['width'], rec['height']
    p = STAGE / (name + '.crystal.blk')
    q = STAGE / (name + '.crystal_roles.bin')
    layout, roles = read_asset(root/p), read_asset(root/q)
    if (len(layout) != w*h or len(roles) != w*h*4 or
        sha(layout) != contract['assets'][str(p)] or sha(roles) != contract['assets'][str(q)]):
        raise ValueError(name+' Crystal role/layout drift')
    return {(x,y): dict(x=x,y=y,block_id=layout[y//2*w+x//2],role=CRYSTAL_ROLES[roles[y*2*w+x]])
            for y in range(2*h) for x in range(2*w)}


def audit(root, gold=None, overrides=None):
    """Check frozen Gold data and stage-specific runtime activation contracts."""
    overrides = overrides or {}
    errors = []
    def read(path):
        path = str(path)
        if path in overrides:
            value = overrides[path]
            return value.encode() if isinstance(value, str) else value
        return read_asset(root / path)
    def ck(ok, message):
        if not ok:
            errors.append(message)
    try:
        raw = read(CONTRACT)
        ck(sha(raw) == CONTRACT_SHA256, 'frozen Dragon Den Gold contract drift')
        c = json.loads(raw)
        ck(c['role_encoding'] == list(ROLES), 'offline role encoding drift')
        for sym, name, ident, tileset, w, h, border in MAPS:
            rec = c['maps'][sym]
            b = read(STAGE / (name+'.gold.blk'))
            roles = read(STAGE / (name+'.gold_roles.bin'))
            ck(len(b) == w*h and sha(b) == rec['blocks_sha256'], name+' original blocks drift')
            ck(len(roles) == 4*w*h and sha(roles) == rec['roles_sha256'] and all(v < len(ROLES) for v in roles), name+' original roles drift')
            ck(rec['id'] == ident and rec['tileset'] == tileset and rec['border'] == border, name+' identity drift')
        ck(sha(read('gfx/blocksets/johto_burned_tower_b1f.bst')) == c['atlases']['TILESET_CAVE']['sha256'], 'existing CAVE atlas differs from Gold')
        ck(sha(read('gfx/blocksets/johto_dark_cave_violet_gold.bst')) == c['atlases']['TILESET_CAVE']['sha256'], 'live Dragon Den CAVE atlas differs from Gold')
        ck(sha(read('maps/johto_pilot/BlackthornCity.runtime.blk')) == c['maps']['BLACKTHORN_CITY']['blocks_sha256'], 'Blackthorn runtime blocks drift')
        fixed = read('constants/johto_fixed_map_ids.asm').decode()
        slots = active_ids(read('data/johto_stable_id_slots.asm').decode())
        live = version_at_least(read('data/game_version.asm').decode(), 'REF-379B')
        crystal = version_at_least(read('data/game_version.asm').decode(), 'REF-379C')
        if crystal:
            raw = read(CRYSTAL_CONTRACT)
            ck(sha(raw) == CRYSTAL_SHA256, 'Crystal contract drift')
            cc = json.loads(raw)
            for path, digest in cc['assets'].items():
                ck(sha(read(path)) == digest, path+' Crystal asset drift')
            ck(slots.get(222)==84, 'Dragon Shrine active slot')
            crystal_root = os.environ.get('CRYSTAL_SOURCE_ROOT')
            if crystal_root:
                original = Path(crystal_root)
                for name, rec in cc['maps'].items():
                    ts=rec['tileset']
                    ck(read(STAGE/(name+'.crystal.blk')) == read_asset(original/'maps'/f'{name}.blk'), name+' independent Crystal layout')
                    for path, key in [(f'data/tilesets/{ts}_metatiles.bin','original_metatiles_sha256'),(f'data/tilesets/{ts}_collision.asm','original_collision_sha256'),(f'gfx/tilesets/{ts}.png','original_png_sha256'),(f'gfx/tilesets/{ts}_palette_map.asm','original_palette_sha256')]:
                        ck(sha(read_asset(original/path))==rec[key], name+' independent Crystal '+key)
                    atlas=read_asset(original/f'data/tilesets/{ts}_metatiles.bin')
                    output='johto_dragons_den_crystal' if name=='DragonsDenB1F' else 'johto_dragon_shrine'
                    compact=read('gfx/blocksets/'+output+'.bst')
                    ck(all(compact[i*16:i*16+16]==bytes(rec['tile_map'][str(t)] for t in atlas[i*16:i*16+16]) for i in rec['used_blocks']), name+' independent metatile mapping')
                    table=[tuple(v.strip() for v in line.split(',')) for line in re.findall(r'\btilecoll\s+([^;\n]+)', (original/f'data/tilesets/{ts}_collision.asm').read_text())]
                    layout=read_asset(original/'maps'/f'{name}.blk');w,h=rec['width'],rec['height']
                    roles=bytes(CRYSTAL_ROLES.index(table[layout[y//2*w+x//2]][y%2*2+x%2]) for y in range(h*2) for x in range(w*2))
                    ck(roles==read(STAGE/(name+'.crystal_roles.bin')),name+' independent Crystal collision')
                    from PIL import Image
                    from io import BytesIO
                    try:
                        from .johto_indoor_tiles_converter import strict_2bpp
                    except ImportError:
                        from johto_indoor_tiles_converter import strict_2bpp
                    source_img=Image.open(original/f'gfx/tilesets/{ts}.png').convert('RGBA')
                    target_img=Image.open(BytesIO(read('gfx/tilesets/'+output+'.png'))).convert('RGBA')
                    for src,dst in rec['tile_map'].items():
                        src=int(src); pos=src if src<96 else src-32
                        x,y=pos%16*8,pos//16*8;dx,dy=dst%16*8,dst//16*8
                        ck(source_img.crop((x,y,x+8,y+8)).tobytes()==target_img.crop((dx,dy,dx+8,dy+8)).tobytes(),name+' Crystal tile '+str(src))
                    ck(strict_2bpp(target_img,96)==read('gfx/tilesets/'+output+'.bin'),name+' linked 2bpp art')
                    original_warps=[list(m) for m in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',(original/'maps'/f'{name}.asm').read_text(),re.M)]
                    ck(original_warps==rec['warps'],name+' independent Crystal warp ordinals')
        for sym, _, ident, *_ in MAPS:
            ck(re.search(rf'^DEF JOHTO_{sym}_LOCAL_ID EQU {ident}\b', fixed, re.M) is not None, sym+' stable ID drift')
            ck(slots.get(ident) == ident-18 if live else ident not in slots, sym+(' missing active slot' if live else ' must remain inactive in resource stage'))
        routes = registered_routes(read('engine/johto_pilot_runtime.asm').decode())
        if not live:
            ck(not any('DRAGONS_DEN' in row for row in routes), 'Dragon Den routes must remain inactive')
        town = warp_objects(read('data/johto_blackthorn_runtime.asm').decode(), 'JohtoBlackthornRuntimeObjects')
        if not live:
            ck(not any((x,y) == (20,1) for x,y,_ in town), 'Blackthorn north entrance must remain closed')
        else:
            one='JOHTO_DRAGONS_DEN_1F_LOCAL_ID'
            deep='JOHTO_DRAGONS_DEN_B1F_LOCAL_ID'
            city='JOHTO_BLACKTHORN_CITY_LOCAL_ID'
            expected=((city,2,one),(one,0,city),(one,1,one),(one,2,deep),(one,3,one),(deep,0,one))
            shrine='JOHTO_DRAGON_SHRINE_LOCAL_ID'
            if crystal:
                expected += ((deep,1,shrine),(shrine,0,deep),(shrine,1,deep))
            actual=[r for r in routes if 'DRAGONS_DEN' in r]
            ck(sorted(actual)==sorted(f'MAP_REGION_JOHTO,{s},{i},MAP_REGION_JOHTO,{t}' for s,i,t in expected), 'Dragon Den exact directed routes')
            ck(town[2:3]==[(20,1,0)], 'Blackthorn exact entrance ordinal')
            tables={city:town}
            for sym,name,ident,tileset,w,h,border in MAPS:
                runtime_file = {
                    'DragonsDen1F': 'dragons_den_1f_runtime.asm',
                    'DragonsDenB1F': 'dragons_den_b1f_runtime.asm',
                }[name]
                path=STAGE/runtime_file
                src=read(path).decode()
                label='Johto'+name
                objects=warp_objects(src,label+'RuntimeObjects379B')
                tables['JOHTO_'+sym+'_LOCAL_ID']=objects
                expected_objects=[(x['x'],x['y'],2 if x['target']=='BLACKTHORN_CITY' else x['target_gold_ordinal']-1) for x in c['maps'][sym]['warps']]
                if crystal and name=='DragonsDenB1F':
                    expected_objects.append((19,29,0))
                ck(objects==expected_objects, name+' exact object Warp rows')
                ck(f'db {h}, {w}' in src and f'db ${border:02X}' in src and 'db 0 ; no NPCs/events' in src and 'db 0 ; no signs/items' in src, name+' header and empty event layer')
                suffix='crystal' if crystal and name=='DragonsDenB1F' else 'gold'
                ck(f'INCBIN "{STAGE}/{name}.{suffix}.blk"' in src, name+' live original blocks')
            if crystal:
                src=read(STAGE/'dragon_shrine_runtime.asm').decode()
                tables[shrine]=warp_objects(src,'JohtoDragonShrineRuntimeObjects379C')
                ck(tables[shrine]==[(4,9,1),(5,9,1)], 'Crystal shrine exit carpets')
                ck('db 5, 5' in src and 'db $00' in src and 'db 0 ; no NPCs/events' in src and 'db 0 ; no signs/items' in src, 'Crystal shrine empty physical header')
            pilot=read('engine/johto_pilot_runtime.asm').decode()
            vertical=read('data/johto_vertical_gate_runtime.asm').decode()
            symbols=fixed+read('constants/region_map_constants.asm').decode()
            for source,i,dest in expected:
                sx,sy,target=tables[source][i]
                x,y,back=tables[dest][target]
                ck(back==(0 if crystal and source==shrine and i==1 else i), f'{source}/{i} reciprocal ordinal')
                ck(trace_arrival(pilot,vertical,symbols,dest,x,y)==(1 if dest in (city,deep) else 0), f'{source}/{i} exact arrival step')
            for dest,x,y in ((city,20,2),(deep,20,4),(one,3,3),(one,5,13)):
                ck(trace_arrival(pilot,vertical,symbols,dest,x,y)==0, f'{dest} adjacent / ladder stationary')
            role=read('engine/johto_dragons_den.asm').decode()
            if crystal:
                ck('DragonShrine.crystal_roles.bin' in role and 'DragonsDenB1F.crystal_roles.bin' in role and 'cp 15 ; Crystal DOOR' in role, 'Crystal runtime role dispatch')
                ck('JOHTO_DRAGON_SHRINE_LOCAL_ID' in read('engine/johto_land_collision_gateway.asm').decode(), 'Crystal shrine land collision dispatch')
            hooks={
                'engine/johto_land_collision_gateway.asm':['callab JohtoDragonsDenLandDecision379B'],
                'engine/johto_violet_field_skills.asm':['callab JohtoDragonsDenSurfDecision379B','callab JohtoDragonsDenWaterAhead379B'],
                'home/rom0_relief.asm':['callab JohtoDragonsDenBike379B'],
                'engine/overworld/johto_whirlpool.asm':['db 10, 20','callab JohtoDragonsDenReverseRole379B'],
                'engine/johto_ice_path_slide.asm':['cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID','callab JohtoWhirlpoolResume376D'],
                'color/loadpalettes.asm':['callab JohtoBGFamily393B'],
                'color/johto_bg_family.asm':['cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID','ld a, JOHTO_DARK_CAVE ; Gold NITE'],
                'color/vblank.asm':['cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID'],
                'engine/johto_escape.asm':['FLYWARP_DATA JOHTO_BLACKTHORN_CITY_WIDTH, 2, 20'],
            }
            for path,required in hooks.items():
                ck(all(token in read(path).decode() for token in required), path+' missing Dragon Den live hook')
            ck('cp 14' in role and 'cp $36' in role and 'ld e, 2' in role and 'cp 36' in role and 'cp 18' in role, 'Dragon Den water/whirlpool / finite role reader')
            ck('cp JOHTO_DRAGONS_DEN_1F_LOCAL_ID' in pilot and 'jp z, JohtoDragonsDenDownCarpet379B' in pilot and 'jp z, JohtoDragonsDenWarpMode379B' in pilot, 'Dragon Den exact warp mode dispatch')

        ck(version_at_least(read('data/game_version.asm').decode(), 'REF-379A'), 'minimum REF-379A')
        if gold is not None:
            want, assets = gold_snapshot(gold)
            ck(c == want, 'manifest differs from independent Gold original')
            # The shared outdoor atlas has extra RPP blocks; every actual
            # Dragon Den block must still match the corresponding Gold ID.
            atlas = read('gfx/blocksets/johto.bst')
            original = read_asset(gold / 'data/tilesets/johto_metatiles.bin')
            used = set(read(STAGE / 'DragonsDenB1F.gold.blk')) | {0x71, 0x36}
            ck(all(atlas[i*16:i*16+16] == original[i*16:i*16+16] for i in used), 'live Dragon Den JOHTO atlas differs on used blocks')
            for p, value in assets.items():
                ck(read(p) == value, str(p)+' differs from independent Gold original')
    except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        errors.append(str(exc))
    return errors


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--gold-root', type=Path)
    args = p.parse_args()
    errors = audit(args.root, args.gold_root)
    for error in errors:
        print('FAIL:', error)
    if not errors:
        print('PASS: Dragon Den Gold/Crystal physical resources / directed Warp rows / source hooks (not ROM execution)')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
