"""PNG-source compatibility for frozen byte-level atlas contracts.
Historical .bin keys are logical hashes of the 96-tile stream, not files.
Only explicitly registered graphics are converted; all other resources stay raw.
"""
from pathlib import Path
from PIL import Image
try:
    from .johto_png_codec import strict_2bpp
except ImportError:
    from johto_png_codec import strict_2bpp

ATLAS_SOURCES = {
    'data/johto_alph_crystal_preflight/PuzzleStates.compact.bin': 'data/johto_alph_crystal_preflight/PuzzleStates.compact.png',
    'data/johto_alph_crystal_runtime/AerodactylWordRoom.compact.bin': 'data/johto_alph_crystal_runtime/AerodactylWordRoom.compact.png',
    'data/johto_alph_crystal_runtime/HoOhWordRoom.compact.bin': 'data/johto_alph_crystal_runtime/HoOhWordRoom.compact.png',
    'data/johto_alph_crystal_runtime/ItemRoom.compact.bin': 'data/johto_alph_crystal_runtime/ItemRoom.compact.png',
    'data/johto_alph_crystal_runtime/KabutoWordRoom.compact.bin': 'data/johto_alph_crystal_runtime/KabutoWordRoom.compact.png',
    'data/johto_alph_crystal_runtime/OmanyteWordRoom.compact.bin': 'data/johto_alph_crystal_runtime/OmanyteWordRoom.compact.png',
    'data/johto_alph_crystal_runtime/PuzzleStates.compact.bin': 'data/johto_alph_crystal_runtime/PuzzleStates.compact.png',
    'data/johto_alph_crystal_stage/candidate/AerodactylWordRoom.compact.bin': 'data/johto_alph_crystal_stage/candidate/AerodactylWordRoom.compact.png',
    'data/johto_alph_crystal_stage/candidate/HoOhWordRoom.compact.bin': 'data/johto_alph_crystal_stage/candidate/HoOhWordRoom.compact.png',
    'data/johto_alph_crystal_stage/candidate/ItemRoom.compact.bin': 'data/johto_alph_crystal_stage/candidate/ItemRoom.compact.png',
    'data/johto_alph_crystal_stage/candidate/KabutoWordRoom.compact.bin': 'data/johto_alph_crystal_stage/candidate/KabutoWordRoom.compact.png',
    'data/johto_alph_crystal_stage/candidate/OmanyteWordRoom.compact.bin': 'data/johto_alph_crystal_stage/candidate/OmanyteWordRoom.compact.png',
    'data/johto_alph_stage/facility.gold_96tiles.bin': 'data/johto_alph_stage/facility.gold_96tiles.png',
    'data/johto_alph_stage/ruins_of_alph.gold_96tiles.bin': 'data/johto_alph_stage/ruins_of_alph.gold_96tiles.png',
    'data/johto_battle_tower_stage/runtime/Lobby.gfx.bin': 'data/johto_battle_tower_stage/runtime/Lobby.gfx.png',
    'data/johto_battle_tower_stage/runtime/Outside.gfx.bin': 'data/johto_battle_tower_stage/runtime/Outside.gfx.png',
    'data/johto_dept_store_crystal_stage/6F.compact.bin': 'data/johto_dept_store_crystal_stage/6F.compact.png',
    'data/johto_dept_store_crystal_stage/Roof.compact.bin': 'data/johto_dept_store_crystal_stage/Roof.compact.png',
    'data/johto_dept_store_stage/mart.gold_96tiles.bin': 'data/johto_dept_store_stage/mart.gold_96tiles.png',
    'data/johto_fast_ship_stage/port.gold_96tiles.bin': 'data/johto_fast_ship_stage/port.gold_96tiles.png',
    'data/johto_goldenrod_city_stage/game_corner.gold_96tiles.bin': 'data/johto_goldenrod_city_stage/game_corner.gold_96tiles.png',
    'data/johto_goldenrod_city_stage/train_station.gold_96tiles.bin': 'data/johto_goldenrod_city_stage/train_station.gold_96tiles.png',
    'data/johto_goldenrod_underground_stage/elite_four_room.gold_96tiles.bin': 'data/johto_goldenrod_underground_stage/elite_four_room.gold_96tiles.png',
    'data/johto_goldenrod_underground_stage/gate.gold_96tiles.bin': 'data/johto_goldenrod_underground_stage/gate.gold_96tiles.png',
    'data/johto_goldenrod_underground_stage/underground.gold_96tiles.bin': 'data/johto_goldenrod_underground_stage/underground.gold_96tiles.png',
    'data/johto_indigo_plateau_stage/pokecenter.gold_96tiles.bin': 'data/johto_indigo_plateau_stage/pokecenter.gold_96tiles.png',
    'data/johto_league_stage/champions_room.crystal_96tiles.bin': 'data/johto_league_stage/champions_room.crystal_96tiles.png',
    'data/johto_league_stage/champions_room.gold_96tiles.bin': 'data/johto_league_stage/champions_room.gold_96tiles.png',
    'data/johto_league_stage/elite_four_room.crystal_96tiles.bin': 'data/johto_league_stage/elite_four_room.crystal_96tiles.png',
    'data/johto_league_stage/elite_four_room.gold_96tiles.bin': 'data/johto_league_stage/elite_four_room.gold_96tiles.png',
    'data/johto_league_stage/ice_path.crystal_96tiles.bin': 'data/johto_league_stage/ice_path.crystal_96tiles.png',
    'data/johto_league_stage/ice_path.gold_96tiles.bin': 'data/johto_league_stage/ice_path.gold_96tiles.png',
    'data/johto_lighthouse_stage/lighthouse.gold_96tiles.bin': 'data/johto_lighthouse_stage/lighthouse.gold_96tiles.png',
    'data/johto_new_bark_stage/house.gold_96tiles.bin': 'data/johto_new_bark_stage/house.gold_96tiles.png',
    'data/johto_new_bark_stage/lab.gold_96tiles.bin': 'data/johto_new_bark_stage/lab.gold_96tiles.png',
    'data/johto_new_bark_stage/players_house.gold_96tiles.bin': 'data/johto_new_bark_stage/players_house.gold_96tiles.png',
    'data/johto_new_bark_stage/players_room.gold_96tiles.bin': 'data/johto_new_bark_stage/players_room.gold_96tiles.png',
    'data/johto_radio_stage/radio_tower.gold_96tiles.bin': 'data/johto_radio_stage/radio_tower.gold_96tiles.png',
    'data/johto_rocket_stage/facility.gold_96tiles.bin': 'data/johto_rocket_stage/facility.gold_96tiles.png',
    'data/johto_rocket_stage/traditional_house.gold_96tiles.bin': 'data/johto_rocket_stage/traditional_house.gold_96tiles.png',
    'data/johto_rocket_stage/underground.gold_96tiles.bin': 'data/johto_rocket_stage/underground.gold_96tiles.png',
    'data/johto_silver_cave_stage/cave.gold_96tiles.bin': 'data/johto_silver_cave_stage/cave.gold_96tiles.png',
    'data/johto_silver_cave_stage/house.gold_96tiles.bin': 'data/johto_silver_cave_stage/house.gold_96tiles.png',
    'data/johto_sprout_tower_stage/tower.gold_96tiles.bin': 'data/johto_sprout_tower_stage/tower.gold_96tiles.png',
    'data/johto_tin_tower_stage/traditional_house.gold_96tiles.bin': 'data/johto_tin_tower_stage/traditional_house.gold_96tiles.png',
    'data/johto_wills_room_stage/elite_four_room.crystal_96tiles.bin': 'data/johto_wills_room_stage/elite_four_room.crystal_96tiles.png',
    'data/johto_wills_room_stage/elite_four_room.gold_96tiles.bin': 'data/johto_wills_room_stage/elite_four_room.gold_96tiles.png',
    'gfx/tilesets/johto_dragon_shrine.bin': 'gfx/tilesets/johto_dragon_shrine.png',
    'gfx/tilesets/johto_dragons_den_crystal.bin': 'gfx/tilesets/johto_dragons_den_crystal.png',
    'gfx/tilesets/johto_ice_path_gold_96tiles.bin': 'gfx/tilesets/johto_ice_path_gold_96tiles.png',
    'gfx/tilesets/johto_route23.bin': 'gfx/tilesets/johto_route23.png',
    'gfx/tilesets/johto_route27_house.bin': 'gfx/tilesets/johto_route27_house.png',
    'gfx/tilesets/johto_tohjo_falls.bin': 'gfx/tilesets/johto_tohjo_falls.png',
    'data/johto_pokecenter_2f_stage/gate.gold.2bpp': 'data/johto_pokecenter_2f_stage/gate.gold.png',
    'data/johto_pokecenter_2f_stage/pokecenter.gold.2bpp': 'data/johto_indigo_plateau_stage/pokecenter.gold_96tiles.png',
}

_BY_BASENAME = {}
for logical, source in ATLAS_SOURCES.items():
    parts=Path(logical).parts
    _BY_BASENAME.setdefault(parts[-1], []).append((parts, source))

def source_path(path):
    path=Path(path)
    for parts,source in _BY_BASENAME.get(path.name, ()):
        if path.parts[-len(parts):]==parts:
            base=path
            for _ in parts: base=base.parent
            return base/source
    return path

def read_asset(path):
    path=Path(path); source=source_path(path)
    if source==path: return path.read_bytes()
    with Image.open(source) as image:
        if image.format!='PNG' or image.size!=(128,48): raise ValueError('96-slot PNG source drift: '+str(source))
        return strict_2bpp(image,96)

def write_asset(path,raw):
    """Legacy stage generators and negative tests write PNG, never graphics .bin."""
    path=Path(path); source=source_path(path)
    if source==path: return path.write_bytes(raw)
    if len(raw)!=1536: raise ValueError('96-slot atlas length')
    if source.is_file() and read_asset(path)==raw: return len(raw)
    image=Image.new('L',(128,48)); pixels=image.load()
    for t in range(96):
        for y in range(8):
            lo,hi=raw[16*t+2*y:16*t+2*y+2]
            for x in range(8):
                bit=7-x; pixels[(t%16)*8+x,(t//16)*8+y]=255-85*(((lo>>bit)&1)|(((hi>>bit)&1)<<1))
    source.parent.mkdir(parents=True,exist_ok=True); image.save(source)
    if read_asset(path)!=raw: raise ValueError('PNG roundtrip mismatch')
    return len(raw)

def runtime_path(path):
    path=Path(path); source=source_path(path)
    return source.with_suffix('.2bpp') if source!=path else path
