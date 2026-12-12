#!/usr/bin/env python3
"""Crystal Route27 family frozen resources and live activation review."""
from __future__ import annotations
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset

import argparse
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path
import re

from PIL import Image
try:
    from .johto_warp_field_entry_gate import active_ids, registered_routes
except ImportError:
    from johto_warp_field_entry_gate import active_ids, registered_routes
# This existing conversion routine checks pixel-exact round trips in the
# 96-tile overworld window. Reuse it without modifying historical contracts.
from johto_indoor_tiles_converter import strict_2bpp

ROOT = Path(__file__).resolve().parents[1]
STAGE = Path('data/johto_route27_stage')
MAPS = (
    ('NEW_BARK_TOWN', 'NewBarkTown', 0, 'johto', 10, 9, 0x05),
    ('ROUTE_27', 'Route27', 193, 'johto', 40, 9, 0x35),
    ('ROUTE_27_SANDSTORM_HOUSE', 'Route27SandstormHouse', 196, 'house', 4, 4, 0x00),
    ('TOHJO_FALLS', 'TohjoFalls', 205, 'cave', 15, 9, 0x09),
)
# Offline encoding only; this is not a runtime collision ABI.
ROLES = ('FLOOR', 'WALL', 'WATER', 'UP_WALL', 'LADDER', 'TALL_GRASS',
         'BUOY', 'HEADBUTT_TREE', 'HOP_DOWN', 'HOP_DOWN_LEFT', 'CAVE',
         'DOOR', 'WHIRLPOOL', 'WATERFALL', 'WARP_CARPET_DOWN', 'BOOKSHELF',
         'TOWN_MAP', 'WINDOW', 'TV', 'RADIO')
CONTRACT_SHA256 = 'b21653032c17bd38a4c4a081576b1b3b6af2519a99a747a896355124ef7d35f0'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def one(pattern, text):
    matches = re.findall(pattern, text, re.M)
    if len(matches) != 1:
        raise ValueError(f'expected one original definition: {pattern!r}')
    return matches[0]


def extract_crystal_maps(crystal, specifications, role_encoding, *, edition="crystal"):
    """Shared original-map reader; preserve the historical Crystal output by default.

    Gold mode resolves actual tileset aliases and connection directives.
    """
    if edition not in ("gold", "crystal"):
        raise ValueError("unsupported source edition")
    crystal = Path(crystal)
    if not (crystal / 'data/maps/maps.asm').is_file():
        crystal = crystal / 'pokecrystal-master'
    attrs = (crystal / 'data/maps/attributes.asm').read_text()
    profiles = (crystal / 'data/maps/maps.asm').read_text()
    dims = (crystal / 'constants/map_constants.asm').read_text()
    blocks = (crystal / 'data/maps/blocks.asm').read_text()
    assets, maps, grids, atlases = {}, {}, {}, {}
    for sym, name, ident, tileset, w, h, border in specifications:
        dim = one(rf'^\s*map_const\s+{sym},\s*(\d+),\s*(\d+)', dims)
        if tuple(map(int, dim)) != (w, h):
            raise ValueError(f'{name}: original dimensions')
        if edition == 'gold':
            border_hex = one(rf'^\s*map_attributes\s+{name},\s*{sym},\s*\$([0-9a-fA-F]+)\s*$', attrs)
            section = re.split(r'^\s*map_attributes\s+', attrs.split(f'map_attributes {name}, {sym},', 1)[1], maxsplit=1, flags=re.M)[0]
            directions = re.findall(r'^\s*connection\s+(north|south|west|east),', section, re.M)
            attr = (border_hex, ' | '.join(d.upper() for d in directions) or '0')
        else:
            attr = one(rf'^\s*map_attributes\s+{name},\s*{sym},\s*\$([0-9a-fA-F]+),\s*([^\n;]+)', attrs)
        if int(attr[0], 16) != border:
            raise ValueError(f'{name}: original border')
        profile = one(rf'^\s*map\s+{name},\s*([^\n;]+)', profiles)
        if profile.split(',')[0].strip() != 'TILESET_' + tileset.upper():
            raise ValueError(f'{name}: original tileset')
        # Original block labels can be consecutive aliases (House1.blk).
        source = one(rf'^{name}_Blocks:\s*\n(?:\w+_Blocks:\s*\n)*\s*INCBIN\s+"([^"]+)"', blocks)
        b = read_asset(crystal / source)
        coll_path = f'data/tilesets/{tileset}_collision.asm'
        meta_path = f'data/tilesets/{tileset}_metatiles.bin'
        palette_path = f'gfx/tilesets/{tileset}_palette_map.asm'
        if edition == 'gold':
            from johto_gold_tileset_semantics import resolve_tileset_resources, _resolve_after_label
            resolved = resolve_tileset_resources(crystal, 'TILESET_' + tileset.upper())
            coll_path, meta_path = resolved['collision'], resolved['metatiles']
            palette_path = _resolve_after_label((crystal/'gfx/tileset_palette_maps.asm').read_text(), resolved['symbol'] + 'PalMap', 'INCLUDE')
        rows = [tuple(p.strip() for p in r.split(',')) for r in re.findall(r'^\s*tilecoll\s+([^;\n]+)', (crystal/coll_path).read_text(), re.M)]
        meta = read_asset(crystal / meta_path)
        if len(b) != w*h or any(len(r)!=4 for r in rows):
            raise ValueError(f'{name}: layout or collision dimensions')
        if not all(v < len(rows) and v*16+16 <= len(meta) for v in set(b)|{border}):
            raise ValueError(f'{name}: missing metatile or collision')
        grid = [rows[b[y//2*w+x//2]][y%2*2+x%2] for y in range(2*h) for x in range(2*w)]
        # Unnamed source values on the border are retained in border_roles;
        # every in-map role must have an explicit offline encoding.
        roles = bytes(role_encoding.index(v) for v in grid)
        grids[sym] = grid
        def role(x,y):
            return grid[y*2*w+x] if 0 <= x < 2*w and 0 <= y < 2*h else 'OUTSIDE'
        warps = []
        for x,y,target,ordinal in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)', (crystal/f'maps/{name}.asm').read_text(), re.M):
            x,y,ordinal = int(x),int(y),int(ordinal)
            warps.append(dict(x=x,y=y,target=target,target_ordinal=ordinal,role=role(x,y)))
        used_tiles = sorted({tile for block in set(b)|{border} for tile in meta[block*16:block*16+16]})
        if max(used_tiles) >= 96:
            raise ValueError(f'{name}: exceeds 96-tile window')
        assets[f'{name}.{edition}.blk'] = b
        assets[f'{name}.{edition}_roles.bin'] = roles
        maps[sym] = dict(name=name,id=ident,source=source,size=[w,h],tileset=tileset,border=border,
                         border_roles=rows[border],connections=attr[1].strip(),profile=profile.strip(),
                         counts=dict(Counter(grid)),used_tiles=used_tiles,warps=warps)
        if tileset not in atlases:
            with Image.open(crystal / f'gfx/tilesets/{tileset}.png') as im:
                if im.width != 128 or im.height < 48:
                    raise ValueError(f'{name}: invalid atlas dimensions')
                crop = im.crop((0,0,128,48)).convert('RGBA')
                image_bytes = io.BytesIO()
                crop.save(image_bytes, format='PNG')
                # Audit exact pixel conversion, but do not add ignored generated .2bpp files.
                encoded = strict_2bpp(crop, 96)
            assets[f'{tileset}.{edition}_96tiles.png'] = image_bytes.getvalue()
            assets[f'{tileset}.{edition}_metatiles.bin'] = meta
            assets[f'{tileset}.{edition}_palette_map.asm'] = read_asset(crystal/palette_path)
            assets[f'{tileset}.{edition}_collision.asm'] = read_asset(crystal/coll_path)
            atlases[tileset] = dict(window_tiles=96,encoded_2bpp_sha256=sha(encoded))
    return maps, grids, atlases, assets, attrs


def snapshot(crystal):
    """Preserve the REF-380 frozen output byte-for-byte."""
    maps, grids, atlases, assets, attrs = extract_crystal_maps(crystal, MAPS, ROLES)
    route = maps['ROUTE_27']
    assert route['connections'] == 'WEST | EAST'
    assert one(r'^\s*connection east, Route27, ROUTE_27, (-?\d+)\s*$', attrs) == '0'
    assert one(r'^\s*connection west, NewBarkTown, NEW_BARK_TOWN, (-?\d+)\s*$', attrs) == '0'
    assert one(r'^\s*connection east, Route26, ROUTE_26, (-?\d+)\s*$', attrs) == '-45'
    seam = [y for y in range(18) if grids['NEW_BARK_TOWN'][20*y+19] == grids['ROUTE_27'][80*y] == 'WATER']
    assert seam == [6,7,8,9], seam
    # House's two adjacent carpets intentionally return to the same door.
    links = {sym: rec['warps'] for sym, rec in maps.items() if sym != 'NEW_BARK_TOWN'}
    assert sum(map(len, links.values())) == 7
    for sym, warps in links.items():
        for i, warp in enumerate(warps, 1):
            back = links[warp['target']][warp['target_ordinal']-1]
            assert back['target'] == sym
            assert back['target_ordinal'] == i or (sym == 'ROUTE_27_SANDSTORM_HOUSE' and i == 2 and back['target_ordinal'] == 1)
    return dict(stage='REF-380A_INACTIVE_RESOURCES', role_encoding=list(ROLES), maps=maps,
                atlases=atlases, seam_water_rows=seam, route26_connection_offset=-45,
                assets={p:sha(b) for p,b in sorted(assets.items())}), assets


def contract_bytes(contract):
    return (json.dumps(contract, ensure_ascii=False, indent=2, sort_keys=True)+'\n').encode()


def audit(root, crystal=None):
    stage = root / STAGE
    raw = read_asset(stage/'REF380A_crystal_contract.json')
    if sha(raw) != CONTRACT_SHA256:
        raise ValueError('frozen Crystal source contract changed')
    contract = json.loads(raw)
    for name,digest in contract['assets'].items():
        if sha(read_asset(stage/name)) != digest:
            raise ValueError(f'staged resource changed: {name}')
    if crystal:
        original, assets = snapshot(crystal)
        if contract_bytes(original) != raw:
            raise ValueError('independent Crystal source differs from frozen contract')
        for name,b in assets.items():
            if b != read_asset(stage/name):
                raise ValueError(f'independent Crystal asset differs: {name}')
    ids = active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    if any(ids.get(i)!=slot for i,slot in [(193,85),(196,86),(205,87)]):
        raise ValueError('Route27 family active roster mismatch')
    routes = registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())
    expected = [f'MAP_REGION_JOHTO,JOHTO_{sym}_LOCAL_ID,{i},MAP_REGION_JOHTO,JOHTO_{warp["target"]}_LOCAL_ID'
                for sym, rec in contract['maps'].items() if sym != 'NEW_BARK_TOWN'
                for i,warp in enumerate(rec['warps'])]
    family = [row for row in routes if re.search(r'JOHTO_(?:ROUTE_27(?:_SANDSTORM_HOUSE)?|TOHJO_FALLS)_LOCAL_ID',row)]
    if len(set(routes)) != len(routes) or sorted(family) != sorted(expected):
        raise ValueError('Route27 family Warp registration mismatch')
    header = (root/'data/johto_pilot_map_headers.asm').read_text().split('JohtoPilotNewBarkRuntimeHeader::',1)[1].split('JohtoPilotNewBarkRuntimeHeaderEnd::',1)[0]
    if not re.search(r'^\s*db WEST \| EAST\s*$', header, re.M):
        raise ValueError('New Bark east edge registration mismatch')
    src = (root/'data/johto_pilot_source_resources.asm').read_text()
    moved = ('PUSHS\nSECTION "Johto Mt Mortar inner original source", ROMX, BANK[$54]\n'
             'JohtoMtMortarInsideSourceGoldBlocks374N::\n'
             '    INCBIN "data/johto_mount_mortar_stage/MountMortar1FInside.gold.blk"\n'
             'ASSERT @ - JohtoMtMortarInsideSourceGoldBlocks374N == 20 * 27\n'
             'ASSERT BANK(JohtoMtMortarInsideSourceGoldBlocks374N) == $54\nPOPS')
    if moved not in src or len(read_asset(root/'data/johto_mount_mortar_stage/MountMortar1FInside.gold.blk')) != 540:
        raise ValueError('immutable Mt Mortar source relocation lost or changed size')
    if not re.search(r'dw JohtoMtMortarInsideSourceGoldBlocks374N\s+db BANK\(JohtoMtMortarInsideSourceGoldBlocks374N\)', src):
        raise ValueError('relocated source descriptor lost bank-aware pointer')
    return contract


def audit_runtime(root, contract):
    """Executable-format 380B resources; no claim of global activation or link."""
    stage = root / STAGE
    def check(ok, reason):
        if not ok:
            raise ValueError(reason)
    def palette(path):
        rows = re.findall(r'^\s*tilepal 0, ([^\n;]+)', path.read_text(), re.M)
        return [v.strip() for row in rows for v in row.split(',')]
    # Validate every used 8x8 tile and metatile, including border and original
    # New Bark mirror. Preserve the existing 145-block prefix byte-for-byte.
    original = read_asset(stage/'Route27.crystal.blk')
    runtime = read_asset(stage/'Route27.runtime.blk')
    check(runtime == bytes(0x91 if v == 6 else v for v in original), 'Route27 runtime block remap')
    outdoor = strict_2bpp(Image.open(root/'gfx/tilesets/johto.png'), 96)
    source = strict_2bpp(Image.open(stage/'johto.crystal_96tiles.png'), 96)
    original_blocks = read_asset(stage/'johto.crystal_metatiles.bin')
    current_blocks = read_asset(root/'gfx/blocksets/johto.bst')
    source_pals = palette(stage/'johto.crystal_palette_map.asm')
    runtime_pals = palette(root/'color/tilesets/johto.asm')
    assets = (root/'data/johto_pilot_runtime_assets.asm').read_text()
    added = assets.split('JohtoPilotRoute27OriginalLadderBlock380B::', 1)[1].split('JohtoPilot_BlockEnd380B::', 1)[0]
    added_bytes = bytes(int(x,16) for x in re.findall(r'\$([0-9A-Fa-f]{2})',added))
    check(added_bytes == original_blocks[6*16:7*16], 'wrong appended Crystal ladder block')
    check('JohtoPilot_BlockEnd - JohtoPilot_Block == 145 * 16' in assets and
          'JohtoPilot_BlockEnd380B - JohtoPilot_Block == 146 * 16' in assets, 'shared blockset prefix/length')
    for key in ('NEW_BARK_TOWN','ROUTE_27'):
        m = contract['maps'][key]
        src_blocks = read_asset(stage/f'{m["name"]}.crystal.blk')
        if key == 'NEW_BARK_TOWN':
            check(read_asset(root/'maps/johto_pilot/NewBarkTown.runtime.blk')==src_blocks, 'New Bark mirror mismatch')
        for v in set(src_blocks)|{m['border']}:
            art = added_bytes if key=='ROUTE_27' and v==6 else current_blocks[v*16:v*16+16]
            check(art==original_blocks[v*16:v*16+16], f'{key} metatile {v} visual mismatch')
        for t in m['used_tiles']:
            check(outdoor[t*16:t*16+16]==source[t*16:t*16+16] and runtime_pals[t]==source_pals[t], f'{key} tile {t} pixel/palette mismatch')
    for src, name in (('house','johto_route27_house'), ('cave','johto_tohjo_falls')):
        atlas = strict_2bpp(Image.open(root/f'gfx/tilesets/{name}.png'),96)
        check(sha(atlas)==contract['atlases'][src]['encoded_2bpp_sha256'], f'{name} original image mismatch')
        check(read_asset(root/f'gfx/tilesets/{name}.bin')==atlas, f'{name} encoded image mismatch')
        check(read_asset(root/f'gfx/blocksets/{name}.bst')==read_asset(stage/f'{src}.crystal_metatiles.bin'),f'{name} metatile mismatch')
        check(palette(root/f'color/tilesets/{name}.asm')==palette(stage/f'{src}.crystal_palette_map.asm'), f'{name} tile palette mismatch')
    asm = (stage/'REF380B_runtime.asm').read_text()
    expected = [('ROUTE_27','JohtoRoute27RuntimeObjects380B'),
                ('ROUTE_27_SANDSTORM_HOUSE','JohtoRoute27HouseRuntimeObjects380B'),
                ('TOHJO_FALLS','JohtoTohjoFallsRuntimeObjects380B')]
    for key,label in expected:
        m = contract['maps'][key]
        section = asm.split(label+'::',1)[1].split('::',1)[0]
        lines=[line.partition(';')[0].strip() for line in section.splitlines() if line.strip().startswith('db ')]
        check(int(lines[0][3:].replace('$','0x'),0)==m['border'],f'{label} border')
        check(int(lines[1][3:])==len(m['warps']),f'{label} Warp count')
        for line,warp in zip(lines[2:2+len(m['warps'])],m['warps']):
            check(line==f'db {warp["y"]}, {warp["x"]}, {warp["target_ordinal"]-1}, JOHTO_REGISTERED_WARP_SELECTOR',f'{label} Warp ordinal/coordinate')
        check(lines[2+len(m['warps']):]==['db 0','db 0'],f'{label} unexpected event')
    main=(root/'main.asm').read_text()
    check('SECTION "Johto Crystal Route27 family 380B", ROMX, BANK[$54]\nINCLUDE "data/johto_route27_stage/REF380B_runtime.asm"\nINCLUDE "data/johto_route27_stage/REF380B_roles.asm"' in main,'runtime section not linked')
    for filename, terminal in [('data/tileset_headers.asm','(JOHTO_CENTER_LINK_ROOM + 1) * 12'),('color/data/map_palette_assignments.asm','(JOHTO_HALL_OF_FAME + 1) * $60'),('color/data/map_palette_sets.asm','(JOHTO_CENTER_LINK_ROOM + 1) * 8'),('data/warp_tile_ids.asm','(JOHTO_CENTER_LINK_ROOM + 1) * 2')]:
        check(terminal in (root/filename).read_text(),f'{filename} tileset cardinality')
    headers=(root/'data/johto_header_descriptors.asm').read_text()
    for label in ('JohtoRoute27ConnectedHeader381D','JohtoTohjoFallsRuntimeHeader380B','JohtoRoute27HouseRuntimeHeader380B'):
        check(headers.count('dw '+label+'\n')==1,'missing/duplicate runtime header registration: '+label)
    check('db WEST ; Route26 east boundary intentionally closed' in asm,'Route26 prematurely open')
    src=(root/'data/johto_pilot_source_resources.asm').read_text()
    for row in ('JOHTO_NEW_BARK_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID',
                'JOHTO_ROUTE_27_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_NEW_BARK_LOCAL_ID'):
        check(src.count(row)==1,'missing/duplicate source seam: '+row)
    return len(original), runtime.count(0x91)

def audit_dispatch(root):
    """Check the actual shared-engine call sites for the active family."""
    hooks = {
        'engine/johto_land_collision_gateway_272.asm': ('callab JohtoRoute27FamilyLandDecision380B', 'callab HandleLedges'),
        'engine/johto_violet_field_skills.asm': ('callab JohtoRoute27FamilySurfDecision380B', 'callab JohtoRoute27FamilyWaterAhead380B'),
        'engine/johto_pilot_runtime.asm': tuple('callab '+name for name in ('JohtoRoute27FamilyArrivalStep380B','JohtoRoute27FamilyDoorBefore380B','JohtoRoute27FamilyWarpMode380C','JohtoRoute27FamilyCarpetExit380B','JohtoRoute27FamilyEdge380C')),
        'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm': ('callab JohtoTohjoFallsWaterfallTarget380B','callab JohtoTohjoFallsWaterfallCurrent380C'),
        'engine/overworld/johto_whirlpool_376a.asm': ('callab JohtoRoute27FamilyRoleAhead380B', 'db 66, 14'),
        'home/rom0_relief_349.asm': ('callab JohtoRoute27FamilyBike380C',),
        'color/vblank.asm': ('cp JOHTO_TOHJO_FALLS_LOCAL_ID', 'cp JOHTO_ROUTE_27_LOCAL_ID'),
        'engine/johto_escape_374g.asm': ('jp z, JohtoTohjoEscapeRemember380C','jp z, JohtoTohjoEscapeAllowed380C','FLYWARP_DATA 40, 6, 26','FLYWARP_DATA 40, 6, 36'),
        'main.asm': ('INCLUDE "data/johto_route27_stage/REF380C_dispatch.asm"',),
        'home/overworld.asm': ('callab JohtoStaticCaveSurfMount380E',),
        'engine/menu/summary_return_helpers.asm': ('callab JohtoStaticCaveSurfMount380E',),
        'engine/items/items.asm': ('callab JohtoRoute27ManualShore380E', 'jr c, .verifyDarkCaveShore374L'),
    }
    for path,tokens in hooks.items():
        text=(root/path).read_text()
        for token in tokens:
            if token not in text:
                raise ValueError(f'380C shared dispatch missing: {path}: {token}')
    def hops(path, label):
        body=(root/path).read_text().split(label+'::',1)[1].split('db $ff',1)[0]
        return re.findall(r'db\s+(\d+)\s*,\s*(\d+)\s*,\s*(PLAYER_DIR_\w+)',body)
    if hops(STAGE/'REF380B_roles.asm','JohtoRoute27GoldHops380B') != hops('engine/overworld/ledges.asm','JohtoRoute27GoldHops380C'):
        raise ValueError('380C ledge bank-local copy differs from frozen takeoff list')
    roles=read_asset(root/STAGE/'Route27.crystal_roles.bin')
    if any(roles[6*80+x]!=0 for x in (26,36)):
        raise ValueError('Tohjo escape landing not FLOOR')


def crystal_cells(root, name):
    stage=root/STAGE
    raw=read_asset(stage/'REF380A_crystal_contract.json')
    if sha(raw)!=CONTRACT_SHA256: raise ValueError('Crystal contract drift')
    contract=json.loads(raw)
    rec=next(v for v in contract['maps'].values() if v['name']==name)
    w,h=rec['size']; p=name+'.crystal.blk'; q=name+'.crystal_roles.bin'
    blocks,roles=read_asset(stage/p),read_asset(stage/q)
    if len(blocks)!=w*h or len(roles)!=w*h*4 or any(sha(read_asset(stage/x))!=contract['assets'][x] for x in (p,q)):
        raise ValueError(name+' Crystal role/layout drift')
    return {(x,y):dict(x=x,y=y,block_id=blocks[y//2*w+x//2],role=ROLES[roles[y*2*w+x]]) for y in range(h*2) for x in range(w*2)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--crystal-root', type=Path, default=os.environ.get('CRYSTAL_SOURCE_ROOT'))
    a = p.parse_args()
    try:
        contract = audit(a.root, a.crystal_root)
        audit_runtime(a.root, contract)
        audit_dispatch(a.root)
    except (AssertionError, OSError, ValueError) as exc:
        p.exit(1, f'[FAIL] {exc}\n')
    print(f'[PASS] 3 registered Crystal maps + linked runtime art/headers + New Bark reference, {len(contract["assets"])} verified assets; 7 original directed Warps, 4 seam rows; $42 source relocation; independent Crystal comparison: {bool(a.crystal_root)}')


if __name__ == '__main__':
    main()
