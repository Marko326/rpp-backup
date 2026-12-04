#!/usr/bin/env python3
"""Read-only migration audit for the current stable-ID Johto pilot project.

This is intentionally separate from the legacy NPC-5.62.243 runtime auditors:
the current project uses data/johto_pilot_map_headers.asm, dense active slots,
shared runtime handle $FC, and registered Warp selector $FB. It validates the
current pilot source contracts without editing files, compiling ROMs, or
claiming phone/gameplay acceptance.

Usage:
  python tools/johto_pilot_migration_audit.py --project .
  python tools/johto_pilot_migration_audit.py --project . --gold-root /path/to/pokegold-master
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from johto_gold_compat import PROFILES, resolve_gold_root
try:
    from johto_gate_music_bike_audit import audit as audit_gate_music_bike
except ImportError:
    from tools.johto_gate_music_bike_audit import audit as audit_gate_music_bike
try:
    from johto_map_name_sign_audit import audit as audit_map_sign
except ImportError:
    from tools.johto_map_name_sign_audit import audit as audit_map_sign
try:
    from johto_rom0_space_preflight import inspect as inspect_rom0_space
except ImportError:
    from tools.johto_rom0_space_preflight import inspect as inspect_rom0_space
try:
    from johto_union_cave_portal_audit import audit as audit_union_cave_portal
except ImportError:
    from tools.johto_union_cave_portal_audit import audit as audit_union_cave_portal
try:
    from tileset_index_preflight_267 import audit as audit_tileset_index
except ImportError:
    from tools.tileset_index_preflight_267 import audit as audit_tileset_index
try:
    from johto_rom0_roof_preflight_270 import audit as audit_rom0_roof
except ImportError:
    from tools.johto_rom0_roof_preflight_270 import audit as audit_rom0_roof
try:
    from johto_south_mature_preflight_271 import audit as audit_south_mature
except ImportError:
    from tools.johto_south_mature_preflight_271 import audit as audit_south_mature
try:
    from johto_ledge_state_preflight_274 import audit as audit_ledge_state
except ImportError:
    from tools.johto_ledge_state_preflight_274 import audit as audit_ledge_state
try:
    from johto_mature_reuse_275_audit import audit as audit_mature_reuse_275
except ImportError:
    from tools.johto_mature_reuse_275_audit import audit as audit_mature_reuse_275
try:
    from johto_route34_goldenrod_audit_278 import audit as audit_route34_goldenrod
except ImportError:
    from tools.johto_route34_goldenrod_audit_278 import audit as audit_route34_goldenrod
try:
    from johto_fly_visit_audit_280 import audit as audit_fly_visit_280
except ImportError:
    from tools.johto_fly_visit_audit_280 import audit as audit_fly_visit_280
try:
    from johto_route35_runtime_audit_283 import audit as audit_route35_runtime_283
except ImportError:
    from tools.johto_route35_runtime_audit_283 import audit as audit_route35_runtime_283
try:
    from johto_park_activation_audit_286 import audit as audit_park_286
except ImportError:
    from tools.johto_park_activation_audit_286 import audit as audit_park_286
try:
    from johto_map_script_bank_audit_287 import audit as audit_script_bank_287
except ImportError:
    from tools.johto_map_script_bank_audit_287 import audit as audit_script_bank_287
try:
    from johto_park_runtime_regression_audit_288 import audit as audit_park_288
except ImportError:
    from tools.johto_park_runtime_regression_audit_288 import audit as audit_park_288
try:
    from johto_route36_seam_audit_289 import audit as audit_route36_seam_289
except ImportError:
    from tools.johto_route36_seam_audit_289 import audit as audit_route36_seam_289
try:
    from johto_active_seam_coverage_gate_291 import audit as audit_seam_coverage_291
except ImportError:
    from tools.johto_active_seam_coverage_gate_291 import audit as audit_seam_coverage_291
try:
    from johto_next_corridor_source_gate_293 import audit as audit_next_corridor_293
except ImportError:
    from tools.johto_next_corridor_source_gate_293 import audit as audit_next_corridor_293
try:
    from johto_gatehouse_onboarding_312 import audit as audit_future_gatehouses_312
except ImportError:
    from tools.johto_gatehouse_onboarding_312 import audit as audit_future_gatehouses_312
try:
    from johto_vertical_gate_runtime_314 import audit as audit_vertical_gate_runtime_314
except ImportError:
    from tools.johto_vertical_gate_runtime_314 import audit as audit_vertical_gate_runtime_314
try:
    from johto_gatehouse_behavior_audit import audit as audit_gatehouse_behavior_329
except ImportError:
    from tools.johto_gatehouse_behavior_audit import audit as audit_gatehouse_behavior_329
try:
    from johto_south_chain_328_audit import audit as audit_current_south_chain
except ImportError:
    from tools.johto_south_chain_328_audit import audit as audit_current_south_chain
try:
    from johto_town_map_menu_audit_332 import audit as audit_town_map_menu_332
except ImportError:
    from tools.johto_town_map_menu_audit_332 import audit as audit_town_map_menu_332

from typing import Iterable
try:
    from johto_lake_of_rage_321_audit import audit as audit_current_lake
except ImportError:
    from tools.johto_lake_of_rage_321_audit import audit as audit_current_lake

try:
    from johto_table_assert_preflight import inspect as inspect_johto_table_asserts
except ImportError:
    from tools.johto_table_assert_preflight import inspect as inspect_johto_table_asserts

try:
    from johto_gold_door_audit import GoldCollisionIndex, inspect as inspect_gold
    from johto_gold_connection_reference import check_frozen_gold_source
except ImportError:  # Support import through unittest discovery from project root.
    from tools.johto_gold_door_audit import GoldCollisionIndex, inspect as inspect_gold
    from tools.johto_gold_connection_reference import check_frozen_gold_source


EXPECTED_ACTIVE_IDS = [0, 1, 2, 3, 4, 125, 5, 6, 7, 102, 20, 19, 16, 8, 9, 10, 11, 12, 13, 14, 15, 18, 17, 103, 104, 105, 21, 22, 23, 24, 25, 26, 27, 28, 29, 62, 63, 64, 65, 67, 66, 68, 69, 71, 72, 73, 74, 123, 106, 135, 133, 146, 160, 30, 42, 77, 85, 114, 115, 184, 185, 177, 178, 190, 99]
EXPECTED_CONNECTIONS = {
    (16, "NORTH", 21), (21, "SOUTH", 16),
    (21, "NORTH", 22), (22, "SOUTH", 21),
    (22, "WEST", 24), (24, "EAST", 22),
    (24, "WEST", 25), (25, "EAST", 24),
    (25, "SOUTH", 26), (26, "NORTH", 25),
    (0, "WEST", 1), (1, "EAST", 0),
    (1, "WEST", 2), (2, "EAST", 1),
    (2, "NORTH", 3), (3, "SOUTH", 2),
    (3, "NORTH", 4), (4, "SOUTH", 3),
    (4, "WEST", 5), (5, "EAST", 4),
    (5, "SOUTH", 7), (7, "NORTH", 5),
    (9, "WEST", 10), (10, "EAST", 9),
    (14, "NORTH", 15), (15, "SOUTH", 14),
    (17, "NORTH", 16), (16, "SOUTH", 17),
    (16, "EAST", 5), (5, "WEST", 16),
    (26, "WEST", 27), (27, "EAST", 26),
    (27, "SOUTH", 28), (28, "NORTH", 27),
    (28, "WEST", 29), (29, "EAST", 28),
    (22, "EAST", 63), (63, "WEST", 22),
    (63, "EAST", 64), (64, "WEST", 63),
    (67, "NORTH", 68), (68, "SOUTH", 67),
    (64, "EAST", 69), (69, "WEST", 64),
    (69, "EAST", 71), (71, "WEST", 69),
    (71, "SOUTH", 72), (72, "NORTH", 71),
    (72, "WEST", 73), (73, "EAST", 72),
    (73, "SOUTH", 1), (1, "NORTH", 73),
}
MAP_LAYOUTS = {
    "NewBarkTown": (10, 9),
    "Route29": (30, 9),
    "CherrygroveCity": (20, 9),
    "Route30": (10, 27),
    "Route31": (20, 9),
    "GuideGentsHouse": (4, 4),
    "VioletCity": (20, 18),
    "Route31VioletGate": (5, 4),
    "Route32": (10, 45),
    "Route32RuinsOfAlphGate": (5, 4),
    "RuinsOfAlphOutside": (10, 18),
    "Route36RuinsOfAlphGate": (5, 4),
    "Route36": (30, 9),
    "UnionCave1F": (10, 18),
    "Route33": (10, 9),
    "AzaleaTown": (20, 9),
    "IlexForestAzaleaGate": (5, 4),
    "IlexForest": (15, 27),
    "Route34IlexForestGate": (5, 4),
    "Route34": (10, 27),
    "GoldenrodCity": (20, 18),
    "Route35GoldenrodGate": (5, 4),
    "Route35": (10, 18),
    "NationalPark": (20, 27),
    "Route35NationalParkGate": (4, 4),
    "Route36NationalParkGate": (5, 4),
    "Route37": (10, 9),
    "EcruteakCity": (20, 18),
    "Route38EcruteakGate": (5, 4),
    "Route38": (20, 9),
    "Route39": (10, 18),
    "OlivineCity": (20, 18),
    "Route40": (10, 18),
    "Route41": (25, 27),
    "CianwoodCity": (15, 27),
    "Route42EcruteakGate": (5, 4),
    "Route42": (30, 9),
    "MahoganyTown": (10, 9),
    "Route43MahoganyGate": (5, 4),
    "Route43": (10, 27),
    "Route43Gate": (5, 4),
    "LakeOfRage": (20, 18),
    "Route44": (30, 9),
    "BlackthornCity": (20, 18),
    "Route45": (10, 45),
    "Route46": (10, 18),
    "Route29Route46Gate": (5, 4),
    "CherrygrovePokecenter1F": (5, 4),
    "Route32Pokecenter1F": (5, 4),
    "AzaleaPokecenter1F": (5, 4),
    "VioletPokecenter1F": (5, 4),
    "GoldenrodPokecenter1F": (5, 4),
    "EcruteakPokecenter1F": (5, 4),
    "OlivinePokecenter1F": (5, 4),
    "CianwoodPokecenter1F": (5, 4),
    "MahoganyPokecenter1F": (5, 4),
    "BlackthornPokecenter1F": (5, 4),
    "UnionCaveB1F": (10, 18),
    "UnionCaveB2F": (10, 18),
    "SlowpokeWellB1F": (10, 9),
    "SlowpokeWellB2F": (10, 9),
    "BurnedTower1F": (10, 9),
    "BurnedTowerB1F": (10, 9),
    "DarkCaveVioletEntrance": (20, 18),
    "DarkCaveBlackthornEntrance": (15, 18),
}
GOLD_SOURCE_MAPS = {
    "Route32Pokecenter1F": "Route32Pokecenter1F",
    "AzaleaPokecenter1F": "AzaleaPokecenter1F",
    "VioletPokecenter1F": "VioletPokecenter1F",
    "GoldenrodPokecenter1F": "GoldenrodPokecenter1F",
    "EcruteakPokecenter1F": "EcruteakPokecenter1F",
    "OlivinePokecenter1F": "OlivinePokecenter1F",
    "CianwoodPokecenter1F": "CianwoodPokecenter1F",
    "MahoganyPokecenter1F": "MahoganyPokecenter1F",
    "BlackthornPokecenter1F": "BlackthornPokecenter1F",
    "Route37": "Route37",
    "EcruteakCity": "EcruteakCity",
    "NewBarkTown": "NewBarkTown",
    "Route29": "Route29",
    "CherrygroveCity": "CherrygroveCity",
    "Route30": "Route30",
    "Route31": "Route31",
    "GuideGentsHouse": "GuideGentsHouse",
    "VioletCity": "VioletCity",
    "Route31VioletGate": "Route31VioletGate",
    "Route32": "Route32",
    "Route32RuinsOfAlphGate": "Route32RuinsOfAlphGate",
    "RuinsOfAlphOutside": "RuinsOfAlphOutside",
    "Route36RuinsOfAlphGate": "Route36RuinsOfAlphGate",
    "Route36": "Route36",
    "UnionCave1F": "UnionCave1F",
    "Route33": "Route33",
    "AzaleaTown": "AzaleaTown",
    "IlexForestAzaleaGate": "IlexForestAzaleaGate",
    "IlexForest": "IlexForest",
    "Route34IlexForestGate": "Route34IlexForestGate",
    "Route34": "Route34",
    "GoldenrodCity": "GoldenrodCity",
    "Route35GoldenrodGate": "Route35GoldenrodGate",
    "Route35": "Route35",
    "Route38EcruteakGate": "Route38EcruteakGate",
    "Route38": "Route38",
    "Route39": "Route39",
    "OlivineCity": "OlivineCity",
    "Route40": "Route40",
    "Route41": "Route41",
    "CianwoodCity": "CianwoodCity",
    "Route42EcruteakGate": "Route42EcruteakGate",
    "Route42": "Route42",
    "MahoganyTown": "MahoganyTown",
    "Route43MahoganyGate": "Route43MahoganyGate",
    "Route43": "Route43",
    "Route43Gate": "Route43Gate",
    "LakeOfRage": "LakeOfRage",
    "Route44": "Route44",
    "BlackthornCity": "BlackthornCity",
    "Route45": "Route45",
    "Route46": "Route46",
    "Route29Route46Gate": "Route29Route46Gate",
    "CherrygrovePokecenter1F": "CherrygrovePokecenter1F",
}


def _read(root: Path, relative: str) -> str:
    path = root / relative
    if not path.is_file():
        raise FileNotFoundError(f"required source file missing: {relative}")
    return path.read_text(encoding="utf-8")


def _section(source: str, start: str, end: str) -> str:
    def positions(label: str) -> list[tuple[int, int]]:
        pattern = re.compile(r"(?m)^" + re.escape(label) + r"::?\s*$")
        # The optional second colon allows both common RGBDS label styles.
        return [(match.start(), match.end()) for match in pattern.finditer(source)]
    start_pos, end_pos = positions(start), positions(end)
    if len(start_pos) != 1 or len(end_pos) != 1 or start_pos[0][1] >= end_pos[0][0]:
        raise ValueError(f"missing/duplicate ASM section labels: {start}, {end}")
    return source[start_pos[0][1]:end_pos[0][0]]


def _equates(root: Path) -> dict[str, int]:
    result: dict[str, int] = {}
    for relative in ("constants/region_map_constants.asm", "constants/johto_fixed_map_ids.asm"):
        text = _read(root, relative)
        for name, value in re.findall(r"(?m)^\s*DEF\s+([A-Za-z_][A-Za-z_0-9]*)\s+EQU\s+(\$[0-9a-fA-F]+|\d+)\b", text):
            result[name] = int(value[1:], 16) if value.startswith("$") else int(value)
    return result


def _check(errors: list[str], checks: list[dict], name: str, condition: bool, detail: str) -> None:
    checks.append({"check": name, "status": "PASS" if condition else "FAIL", "detail": detail})
    if not condition:
        errors.append(f"{name}: {detail}")


def _parse_connection_rows(source: str, start: str, end: str, ids: dict[str, int]) -> set[tuple[int, str, int]]:
    body = _section(source, start, end)
    rows: set[tuple[int, str, int]] = set()
    for raw in body.splitlines():
        code = raw.split(";", 1)[0].strip()
        if not code:
            continue
        match = re.fullmatch(r"db\s+MAP_REGION_JOHTO\s*,\s*(JOHTO_[A-Z0-9_]+)\s*,\s*(WEST|EAST|NORTH|SOUTH)\s*,\s*MAP_REGION_JOHTO\s*,\s*(JOHTO_[A-Z0-9_]+)", code)
        if not match:
            raise ValueError(f"unrecognized source connection row: {code}")
        src_symbol, direction, dst_symbol = match.groups()
        if src_symbol not in ids or dst_symbol not in ids:
            raise ValueError(f"unknown stable-ID symbol in connection: {code}")
        row = (ids[src_symbol], direction, ids[dst_symbol])
        if row in rows:
            raise ValueError(f"duplicate source connection: {row}")
        rows.add(row)
    return rows


def _parse_runtime_warp_rows(source: str) -> list[tuple[str, ...]]:
    body = _section(source, "JohtoRegisteredWarpRoutes", "JohtoRegisteredWarpRoutesEnd")
    rows = []
    for raw in body.splitlines():
        code = raw.split(";", 1)[0].strip()
        if not code:
            continue
        match = re.fullmatch(r"db\s+(MAP_REGION_(?:JOHTO|KANTO))\s*,\s*(JOHTO_[A-Z0-9_]+|[A-Z0-9_]+)\s*,\s*(\d+)\s*,\s*(MAP_REGION_(?:JOHTO|KANTO))\s*,\s*(JOHTO_[A-Z0-9_]+|[A-Z0-9_]+)", code)
        if not match:
            raise ValueError(f"unrecognized registered Warp row: {code}")
        rows.append(match.groups())
    return rows


def _render_block_map(blocks: bytes, blockset: bytes, tileset_png: Path, width: int, height: int) -> bytes:
    """Render a block map to RGBA bytes without assuming equal block IDs.

    Gold and RPP can use different metatile indices while still rendering the
    exact same room. Each block is 4x4 8x8 tiles (16 bytes).
    """
    try:
        from PIL import Image
    except ImportError as exc:
        raise ValueError("Pillow is required for Gold/RPP pixel comparison") from exc
    if len(blocks) != width * height:
        raise ValueError(f"block map size mismatch: {len(blocks)} != {width * height}")
    if len(blockset) % 16:
        raise ValueError(f"blockset length is not a multiple of 16: {len(blockset)}")
    with Image.open(tileset_png) as source:
        tiles = source.convert("RGBA")
    if tiles.width % 8 or tiles.height % 8:
        raise ValueError(f"tileset PNG dimensions are not multiples of 8: {tiles.size}")
    tiles_per_row = tiles.width // 8
    tile_count = tiles_per_row * (tiles.height // 8)
    block_count = len(blockset) // 16
    canvas = Image.new("RGBA", (width * 32, height * 32), (0, 0, 0, 0))
    for by in range(height):
        for bx in range(width):
            block_id = blocks[by * width + bx]
            if block_id >= block_count:
                raise ValueError(f"block ID {block_id} exceeds blockset ({block_count} blocks)")
            metatile = blockset[block_id * 16:(block_id + 1) * 16]
            for ty in range(4):
                for tx in range(4):
                    tile_id = metatile[ty * 4 + tx]
                    if tile_id >= tile_count:
                        raise ValueError(f"tile ID {tile_id} exceeds tileset ({tile_count} tiles)")
                    left = (tile_id % tiles_per_row) * 8
                    top = (tile_id // tiles_per_row) * 8
                    crop = tiles.crop((left, top, left + 8, top + 8))
                    canvas.paste(crop, (bx * 32 + tx * 8, by * 32 + ty * 8))
    return canvas.tobytes()


def _audit_gold_source(project: Path, gold: Path, errors: list[str], checks: list[dict]) -> dict:
    result: dict = {"status": "NOT_RUN", "errors": [], "door_roles": {}}
    try:
        gold_report = inspect_gold(gold)
        gold_errors = list(gold_report.get("errors", []))
        _check(errors, checks, "gold_reference_inventory", not gold_errors,
               f"Gold inventory: {gold_report.get('stats', {}).get('registered_maps', 0)} maps; "
               f"{gold_report.get('stats', {}).get('warp_events', 0)} Warp events; "
               f"errors={len(gold_errors)}")
        errors.extend(f"gold_reference: {error}" for error in gold_errors)
        result.update(status="PASS" if not gold_errors else "FAIL",
                      stats=gold_report.get("stats", {}), errors=gold_errors)

        index = GoldCollisionIndex(gold)
        expected_roles = {
            ("CherrygroveCity", 25, 9): "DOOR",
            ("GuideGentsHouse", 2, 7): "WARP_CARPET_DOWN",
            ("GuideGentsHouse", 3, 7): "WARP_CARPET_DOWN",
        }
        actual_roles = {}
        for (map_name, x, y), expected in expected_roles.items():
            actual = index.role_at(map_name, x, y)
            actual_roles[f"{map_name}({x},{y})"] = actual
            _check(errors, checks, f"gold_door_semantics_{map_name}_{x}_{y}", actual == expected,
                   f"expected {expected}, got {actual}")
        result["door_roles"] = actual_roles

        comparisons = []
        for current_name, gold_name in GOLD_SOURCE_MAPS.items():
            block_file = index.block_files.get(gold_name)
            if not block_file:
                _check(errors, checks, f"gold_source_layout_{current_name}", False,
                       f"Gold blocks.asm does not resolve {gold_name}")
                continue
            gold_bytes = (gold / "maps" / block_file).read_bytes()
            if current_name == "GuideGentsHouse":
                # This project's .reference.blk is the prior RPP branch's compact
                # block-ID layout, not Gold's raw House1.blk. Gold door semantics
                # are checked above; byte identity is checked against --reference-root.
                runtime_source = project / "maps/johto_pilot/GuideGentsHouse.reference.blk"
                comparisons.append({"map": current_name, "gold_layout": block_file,
                                    "bytes": len(gold_bytes), "byte_identical": False,
                                    "expected_remap": True,
                                    "note": "RPP compact block IDs differ from Gold raw IDs; compare against --reference-root"})
                _check(errors, checks, f"gold_source_layout_{current_name}",
                       runtime_source.is_file() and runtime_source.stat().st_size == len(gold_bytes),
                       f"Gold source {block_file} has {len(gold_bytes)} cells; RPP reference must preserve the same 4x4 geometry, not raw block IDs")
            else:
                runtime_source = project / f"maps/johto_pilot/{current_name}.gold.blk"
                equal = runtime_source.is_file() and runtime_source.read_bytes() == gold_bytes
                comparisons.append({"map": current_name, "gold_layout": block_file,
                                    "bytes": len(gold_bytes), "byte_identical": equal})
                _check(errors, checks, f"gold_source_layout_{current_name}", equal,
                       f"source block layout {block_file}; bytes={len(gold_bytes)}; exact_match={equal}")
        result["source_layout_comparisons"] = comparisons

        # Compare the final 4x4 room render, not raw .blk bytes: the old RPP
        # reference and Gold House1 use different metatile IDs by design.
        try:
            gold_room = (gold / "maps" / index.block_files["GuideGentsHouse"]).read_bytes()
            gold_pixels = _render_block_map(
                gold_room, (gold / "data/tilesets/house_metatiles.bin").read_bytes(),
                gold / "gfx/tilesets/house.png", 4, 4)
            rpp_room = (project / "maps/johto_pilot/GuideGentsHouse.runtime.blk").read_bytes()
            rpp_pixels = _render_block_map(
                rpp_room, (project / "gfx/blocksets/johto_house.bst").read_bytes(),
                project / "gfx/tilesets/johto_house.png", 4, 4)
            different_pixels = sum(gold_pixels[i:i+4] != rpp_pixels[i:i+4]
                                   for i in range(0, min(len(gold_pixels), len(rpp_pixels)), 4))
            same_pixels = len(gold_pixels) == len(rpp_pixels) and different_pixels == 0
            _check(errors, checks, "gold_house_visual_equivalence", same_pixels,
                   f"rendered 128x128 RGBA pixels differ at {different_pixels} pixels; raw block IDs may differ")
            result["house_visual_comparison"] = {"status": "PASS" if same_pixels else "FAIL",
                                                  "width": 128, "height": 128,
                                                  "different_pixels": different_pixels,
                                                  "gold_block_ids_equal_rpp": gold_room == rpp_room}
        except (OSError, KeyError, ValueError) as exc:
            _check(errors, checks, "gold_house_visual_equivalence", False, str(exc))
            result["house_visual_comparison"] = {"status": "FAIL", "errors": [str(exc)]}

        seams = check_frozen_gold_source(gold)
        expected_seams = {
            ("Route30", "north"): ("Route31", -10),
            ("Route31", "south"): ("Route30", 10),
            ("CherrygroveCity", "north"): ("Route30", 5),
            ("Route30", "south"): ("CherrygroveCity", -5),
        }
        for key, expected in expected_seams.items():
            actual = seams.get(key)
            _check(errors, checks, f"gold_seam_{key[0]}_{key[1]}", actual == expected,
                   f"expected {expected}, got {actual}")
        result["gold_seams"] = {f"{key[0]}:{key[1]}": list(value) for key, value in expected_seams.items()}
    except (OSError, ValueError, KeyError) as exc:
        result.update(status="FAIL", errors=[str(exc)])
        errors.append(f"gold_reference: {exc}")
        checks.append({"check": "gold_reference", "status": "FAIL", "detail": str(exc)})
    return result


def check_johto_gate_name_sign(source: str) -> bool:
    """Reject a Kanto-$FC lookup or a visible popup in the Johto gate.

    This is intentionally an ASM shape check, not a gameplay emulator.
    """
    try:
        sign = source.split("UpdateMapNameSign::", 1)[1]
        neutral = sign.split(".IsNeutralMap\n", 1)[1].split(".NeutralMapList\n", 1)[0]
        resolve = sign.split(".ResolvePhysicalLandmark\n", 1)[1].split(".ResolveKnownFloor\n", 1)[0]
        # The first occurrence of .ResolvePhysicalLandmark can be a 'call'
        # rather than the actual standalone label. Use line anchors below.
        resolve = re.search(r"(?ms)^\.ResolvePhysicalLandmark\s*$\n(.*?)(?=^\.ResolveKnownFloor\s*$)", sign).group(1)
        copy_name = re.search(r"(?ms)^\.CopyMapNameToBuffer\s*$\n(.*?)(?=^\.copyLocalName\s*$)", sign).group(1)
    except (IndexError, AttributeError):
        return False
    neutral_ok = re.search(
        r"(?s)ld a, \[wCurMap\]\s*cp JOHTO_RUNTIME_MAP_HANDLE\s*jr nz, \.legacyNeutralMap"
        r".*?ld a, \[wCurRegion\]\s*cp MAP_REGION_JOHTO\s*jr nz, \.legacyNeutralMap"
        r".*?ld a, \[wCurLocalMapID\]\s*cp JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID\s*ret z",
        neutral) is not None
    resolve_ok = (re.search(
        r"(?s)ld a, \[wCurMap\]\s*cp JOHTO_RUNTIME_MAP_HANDLE\s*j[pr] nz, \.resolveLegacyLandmark"
        r".*?ld a, \[wCurRegion\]\s*cp MAP_REGION_JOHTO\s*j[pr] nz, \.resolveLegacyLandmark",
        resolve) is not None and
        "cp JOHTO_VIOLET_CITY_LOCAL_ID" in resolve and
        "ld hl, .JohtoVioletName" in resolve and
        "cp JOHTO_ROUTE_32_LOCAL_ID" in resolve and
        "ld hl, .JohtoRoute32Name" in resolve and
        "ld b, 0" in resolve and "ret" in resolve)
    copy_ok = ("cp JOHTO_RUNTIME_MAP_HANDLE" in copy_name and
               "cp MAP_REGION_JOHTO" in copy_name and
               "jp z, .copyLocalName" in copy_name and
               "ld a, BANK(MapNames)" in copy_name)
    names_ok = all(re.search(r"(?m)^\.Johto" + name + r"Name:.*db \"[^\"]+@\"", sign)
                   for name in ("NewBark", "Route29", "Cherrygrove", "Route30", "Route31", "Violet", "Route32"))
    return bool(neutral_ok and resolve_ok and copy_ok and names_ok)


def town_map_legend_issues(landmarks, defined_names):
    """Return overflow labels and duplicate (Y,X) browse anchors."""
    overflow = []
    for _, _, label in landmarks:
        value = defined_names.get(label, "")
        lines = value.removesuffix("@").split("_")
        if len(lines) > 2 or any(not line or len(line) > 11 for line in lines):
            overflow.append(label)
    coords = [(y, x) for y, x, _ in landmarks]
    duplicates = sorted({point for point in coords if coords.count(point) > 1})
    return overflow, duplicates


def audit_town_map_tables(project: Path, errors: list[str], checks: list[dict]) -> None:
    """Current Town Map contract, also used by the historical migration audit."""
    # A new active slot must be reflected in *all* Town Map tables, not only
    # headers, music, and runtime profiles. This was missed for Route32 in 245
    # and rgbasm later failed both length ASSERTs before linking a ROM.
    try:
        constants = _equates(project)
        active_count = constants.get("NUM_JOHTO_ACTIVE_MAPS")
        runtime = _read(project, "engine/johto_pilot_runtime.asm")
        fly = _read(project, "engine/fly_town_map_helpers.asm")
        browse = _read(project, "engine/johto_pilot_town_map_browse.asm")
        map_names = _read(project, "text/map_names.asm")

        def parse_map_pairs(source: str, first: str, last: str) -> list[tuple[int, int, str]]:
            body = _section(source, first, last)
            lines = [line.split(";", 1)[0].strip() for line in body.splitlines()]
            lines = [line for line in lines if line]
            if len(lines) % 2:
                raise ValueError(f"{first}: uneven db/dw table rows")
            rows = []
            for position in range(0, len(lines), 2):
                xy = re.fullmatch(r"db\s+(\d+)\s*,\s*(\d+)", lines[position])
                name = re.fullmatch(r"dw\s+([A-Za-z_][A-Za-z_0-9]*)", lines[position + 1])
                if not xy or not name:
                    raise ValueError(f"{first}: bad map entry near row {position // 2}: {lines[position:position+2]}")
                rows.append((int(xy.group(1)), int(xy.group(2)), name.group(1)))
            return rows

        displayed = parse_map_pairs(fly, "JohtoPilotTownMapEntries", "JohtoPilotTownMapEntriesEnd")
        landmarks = parse_map_pairs(browse, "JohtoBrowseEntries", "JohtoBrowseEntriesEnd")
        browse_index_body = _section(fly, "JohtoPilotTownMapBrowseIndexBySlot", "JohtoPilotTownMapBrowseIndexBySlotEnd")
        browse_indices = []
        for line in browse_index_body.splitlines():
            code = line.split(";", 1)[0].strip()
            if not code:
                continue
            if not code.startswith("db "):
                raise ValueError(f"browse index: non-db row: {code}")
            browse_indices.extend(int(token.strip(), 0) for token in code[3:].split(","))

        profiles = _section(runtime, "JohtoPilotMapProfiles", "JohtoPilotMapProfilesEnd")
        profile_indices = []
        for line in profiles.splitlines():
            code = line.split(";", 1)[0].strip()
            if not code:
                continue
            match = re.fullmatch(r"johto_map_profile\s+[01]\s*,\s*(\d+)\s*,\s*[^,]+\s*,\s*[^,]+", code)
            if not match:
                raise ValueError(f"unexpected johto_map_profile row: {code}")
            profile_indices.append(int(match.group(1)))

        # Copy of all names used by the two tables, including expansion-bank
        # labels. Compare the actual name bytes and coordinates, not only count.
        defined_names = {}
        for source in (map_names, fly, browse):
            for label, value in re.findall(
                r'(?m)^([A-Za-z_][A-Za-z_0-9]*)::?\s*\n?\s*db\s+"([^"]*)"', source
            ):
                defined_names[label] = value
        good = (active_count is not None and len(displayed) == active_count and
                len(browse_indices) == active_count and len(profile_indices) == active_count and
                len(landmarks) == constants.get("JOHTO_TOWNMAP_LANDMARK_COUNT", 45))
        mismatches = []
        for slot, (coord_y, coord_x, name) in enumerate(displayed):
            if slot >= len(profile_indices) or slot >= len(browse_indices):
                good = False
                mismatches.append(slot)
                continue
            landmark = browse_indices[slot]
            if not (0 <= landmark < len(landmarks)) or landmark != profile_indices[slot]:
                good = False
                mismatches.append(slot)
                continue
            expected_y, expected_x, expected_name = landmarks[landmark]
            # REF-379 deliberately gives Crystal Dragon Shrine its own physical
            # name but uses Gold Dragon's Den as the public geographic landmark.
            # Only this exact slot/index/name pair is exempt from name equality.
            shrine_alias = (slot == 84 and landmark == 40 and
                            name == "JohtoPilotDragonShrineName" and
                            expected_name == "JohtoBrowseDragonsDenName" and
                            defined_names.get(name) == "Dragon Shrine@" and
                            defined_names.get(expected_name) == "Dragon's_Den@")
            # REF-395A: ship/legacy Kanto transit has no independent Johto
            # geographic browse landmark. Exact reviewed aliases only.
            transit_alias = (landmark == 26 and expected_name == "JohtoOlivineName" and (
                (slot in (158, 164) and name == "JohtoPilotVermilionPort395AName" and defined_names.get(name) == "Vermilion Port@") or
                (159 <= slot <= 163 and name == "JohtoPilotAqua395AName" and defined_names.get(name) == "S.S. Aqua@")))
            same_name = (name in defined_names and expected_name in defined_names and
                         defined_names[name].replace("_", " ") == defined_names[expected_name].replace("_", " "))
            if (coord_y, coord_x) != (expected_y, expected_x) or not (same_name or shrine_alias or transit_alias):
                good = False
                mismatches.append(slot)
        _check(errors, checks, "active_slot_town_map_tables", good,
               f"active={active_count}, town entries={len(displayed)}, browse indices={len(browse_indices)}, "
               f"profiles={len(profile_indices)}, landmarks={len(landmarks)}, mismatched slots={mismatches}; "
               "each slot must match geographic landmark, coordinates, and name (exact reviewed Shrine/ship transit aliases only)")
        # A safe buffer is not enough: the actual legend is only 11 columns x 2 rows.
        # Preserve the original close-but-distinct Gold landmarks; reject exact duplicate anchors.
        overflow, duplicates = town_map_legend_issues(landmarks, defined_names)
        _check(errors, checks, "johto_town_map_legend_dimensions", not overflow,
               f"11 columns x 2 rows; overflowing/empty landmarks={overflow}")
        _check(errors, checks, "johto_town_map_unique_anchors", not duplicates,
               f"duplicate browse anchors (Y,X)={duplicates}")
        # Town Map's Johto loader must preserve the shared 30-byte wBuffer
        # (wram.asm) even for a malformed pointer/string.  At most 29 visible
        # characters may be copied before the guaranteed in-bounds '@'.
        # Keep the separate static check on the actual landmark literals:
        # truncating a shipping name would otherwise be a hidden regression.
        browse_loader = _section(browse, "LoadJohtoBrowseEntry", "GetCurrentMapNameForSaveScreen")
        invalid_names = [label for _, _, label in landmarks
                         if label not in defined_names or
                         not defined_names[label].endswith("@") or
                         defined_names[label].count("@") != 1 or
                         len(defined_names[label]) > 30]
        # Strip comments, not instructions: assembly annotations may be inserted
        # between instructions without changing the safety contract.
        browse_loader_instructions = re.sub(r"(?m);[^\n]*$", "", browse_loader)
        bounded_copy = re.search(
            r'(?s)ld de, wBuffer\s+push bc\s+ld b, 29\s+'
            r'\.copyName\s+ld a, \[hli\]\s+cp "@"\s+'
            r'jr z, \.terminateName\s+ld \[de\], a\s+inc de\s+'
            r'dec b\s+jr nz, \.copyName\s+'
            r'\.terminateName\s+ld a, "@"\s+ld \[de\], a\s+'
            r'pop bc\s+pop de\s+ret\b',
            browse_loader_instructions,
        )
        name_copy_safe = not invalid_names and bool(bounded_copy)
        _check(errors, checks, "johto_town_map_name_buffer_capacity", name_copy_safe,
               f"wBuffer capacity=30 bytes including '@'; bad landmarks={invalid_names}; "
               "LoadJohtoBrowseEntry must cap visible data at 29 bytes, "
               "terminate inside wBuffer, and preserve BC/DE")
    except (ValueError, OSError) as exc:
        _check(errors, checks, "active_slot_town_map_tables", False, str(exc))

def audit_project(project: Path, gold_root: Path | None = None, reference_root: Path | None = None,
                  gold_profile: str = "auto") -> dict:
    project = Path(project).resolve()
    if gold_root is not None:
        try:
            gold_root = resolve_gold_root(gold_root, gold_profile)
        except (ValueError, OSError) as exc:
            return {"schema": "johto-pilot-migration-audit-v1", "status": "FAIL",
                    "errors": [f"Gold source compatibility: {exc}"], "checks": [], "metrics": {},
                    "runtime_verified": False, "rom_built": False, "phone_accepted": False}
    errors: list[str] = []
    checks: list[dict] = []
    metrics: dict = {}
    try:
        constants = _equates(project)
        region = _read(project, "constants/region_map_constants.asm")
        headers = _read(project, "data/johto_header_descriptors.asm")
        runtime_assets = _read(project, "data/johto_pilot_runtime_assets.asm")
        source_resources = _read(project, "data/johto_pilot_source_resources.asm")
        map_headers = _read(project, "data/johto_pilot_map_headers.asm")
        runtime = _read(project, "engine/johto_pilot_runtime.asm")
        warp_tiles = _read(project, "data/warp_tile_ids.asm")
        house = _read(project, "data/johto_indoor_house.asm")
        overworld = _read(project, "home/overworld.asm")
        home = _read(project, "home.asm")
        doors = _read(project, "engine/overworld/doors.asm")
        movement = _read(project, "engine/overworld/npc_movement.asm")
        map_sign = _read(project, "engine/overworld/map_name_sign.asm")
    except (OSError, ValueError) as exc:
        return {"schema": "johto-pilot-migration-audit-v1", "status": "FAIL",
                "errors": [str(exc)], "checks": [], "metrics": {},
                "runtime_verified": False, "rom_built": False, "phone_accepted": False}

    _check(errors, checks, "johto_gate_neutral_map_sign",
           check_johto_gate_name_sign(map_sign),
           "Johto stable ID6 must be neutral, and native city/route names must not use Kanto $FC MapNames")

    # Cross-check every active stable ID against popup and Save/Town Map names.
    sign_report = audit_map_sign(project)
    for item in sign_report["checks"]:
        _check(errors, checks, "johto_map_sign_" + item["check"],
               item["status"] == "PASS", item["detail"])

    # FIX-280: Fly was covered by broad map tables, not by the live saved
    # visit/unlock/landing guard. Apply the independent Gold-backed audit to
    # real builds, while keeping older partial source fixtures runnable.
    if (project/'engine/johto_pilot_fly_map.asm').is_file():
        fly_report = audit_fly_visit_280(project, Path(gold_root) if gold_root else None)
        for item in fly_report['checks']:
            _check(errors, checks, 'johto_fly_visit_' + item['check'],
                   item['status'] == 'PASS', item['detail'])
    active_count = constants.get("NUM_JOHTO_ACTIVE_MAPS")

    # RGBDS ASSERT on table *byte lengths* is independent of literal slot-count
    # ASSERTs.  New slot 13 once had 13 music db rows for 14 active maps and
    # passed all previous map/movement checks, but rgbasm refused main_red.o.
    # Reuse the separately runnable fail-closed preflight (no ROM build).
    table_issues, table_rows, table_expected = inspect_johto_table_asserts(project)
    _check(errors, checks, "active_map_rgbds_table_lengths",
           not table_issues and table_expected == active_count and len(table_rows) >= 3,
           f"NUM_JOHTO_ACTIVE_MAPS={table_expected}, checked={len(table_rows)}, "
           f"tables={[name for _file, name, _got, _expected in table_rows]}, "
           f"issues={table_issues}")
    # FIX-267: physically execute arithmetic offsets for all tileset IDs.
    # Gold asset hashes and RGBDS table lengths alone missed ID32 wraparound.
    # Legacy isolated test fixtures intentionally do not contain the full engine.
    # Require the 16-bit indexing audit whenever the real tileset and palette
    # loader source files are both present; never bypass it in complete builds.
    tileset_sources = (project / 'engine/overworld/tileset_header.asm',
                       project / 'color/loadpalettes.asm')
    if any(p.is_file() for p in tileset_sources):
        index_report = (audit_tileset_index(project) if all(p.is_file() for p in tileset_sources)
                        else {'status': 'FAIL', 'checks': {'missing_loader_source': False}})
        _check(errors, checks, 'johto_tileset_header_and_palette_16bit_index',
               index_report['status'] == 'PASS_STATIC_ONLY' and all(index_report['checks'].values()),
               f"checks={index_report['checks']}")
    # FIX-270: enforce the roof hooks' ROM0 byte budget as part of the
    # central audit, not just an isolated unit test. In partial legacy test
    # fixtures the independent roof source may be intentionally absent.
    if (project/'engine/johto_south_roofs_269.asm').is_file():
        roof_issues = audit_rom0_roof(project)
        _check(errors, checks, 'johto_rom0_roof_farcall_reuse_270',
               not roof_issues, f'roof issues={roof_issues}; ROM0 saves 12 bytes vs .269')
    if (project/'engine/johto_south_geometry.asm').is_file() and \
       (project/'tools/johto_south_mature_preflight_271.py').is_file():
        mature_issues = audit_south_mature(project)
        _check(errors, checks, 'johto_south_npc243_mature_movement_contract_271',
               not mature_issues, f'mature source-branch comparison: {mature_issues}')
    # FIX-275: legacy NPC-243 Ilex land/Cut/palette + safe shoreline and
    # Azalea external border are one atomic mature runtime contract.
    # Optional only for intentionally partial legacy migration test fixtures.
    if (project/'engine/johto_ilex_mature_runtime_275.asm').is_file():
        reuse_issues = audit_mature_reuse_275(project)
        _check(errors, checks, 'johto_ilex_mature_runtime_shore_border_275',
               not reuse_issues, f'mature reuse + negative conditions: {reuse_issues}')
    # TOOL-278: a staged Gold pair alone does not prove the ACTIVE RPP seam
    # remains traversable or that either ROMX connection header is correct.
    # Skip only in purpose-built legacy fixtures without these maps.
    if (project/'data/johto_south_runtime.asm').is_file():
        pair_report = audit_route34_goldenrod(project, Path(gold_root) if gold_root else None)
        for item in pair_report['checks']:
            _check(errors, checks, 'johto_route34_goldenrod_' + item['check'],
                   item['status'] == 'PASS', 'Route34/Goldenrod active seam and land-path contract')
        if pair_report['errors'] and not pair_report['checks']:
            _check(errors, checks, 'johto_route34_goldenrod_source_loaded', False,
                   str(pair_report['errors']))
    # MAP-283: a Gold staging pass is not enough: enforce actual Route35
    # ROMX resources, source identity, directional carpets, Cut and Surf.
    if (project/'data/johto_north_runtime_283.asm').is_file():
        north = audit_route35_runtime_283(project, Path(gold_root) if gold_root else None)
        for item in north['checks']:
            _check(errors, checks, 'johto_route35_live_' + item['check'],
                   item['status']=='PASS', item['detail'])
        if north['errors'] and not north['checks']:
            _check(errors, checks, 'johto_route35_live_source_available', False,
                   str(north['errors']))
    # MAP-286: Park + two gates require their Gold source, actual ROMX warp
    # destination ordinals, collidable directional entrances, music and bike.
    if (project/'data/johto_park_runtime_286.asm').is_file():
        park_report=audit_park_286(project,Path(gold_root) if gold_root else None)
        for item in park_report['checks']:
            _check(errors,checks,'johto_park_live_'+item['check'],
                   item['status']=='PASS','Park/Route35/Route36 gate executable-source contract')
        if park_report['errors'] and not park_report['checks']:
            _check(errors,checks,'johto_park_live_sources_loaded',False,str(park_report['errors']))
    # FIX-288: exercise live collision edge gate, mature Park passability and
    # tall-grass sprite-priority contracts (not just source-block equality).
    park_regression = audit_park_288(project, Path(reference_root) if reference_root else None)
    for item in park_regression['checks']:
        _check(errors, checks, 'johto_park288_' + item['check'],
               item['status']=='PASS', 'Park border, warp, mask and LONG_GRASS')
    # FIX-289: actual Route35/Route36/Violet direct connection is not
    # verified just because the Gold adjacency source lists it. The strips
    # must be in the CURRENT map ROM bank, and collision exits exact.
    r36_seams = audit_route36_seam_289(project, Path(gold_root) if gold_root else None,
                                     Path(reference_root) if reference_root else None)
    for item in r36_seams['checks']:
        _check(errors, checks, 'johto_route36_seam289_' + item['check'],
               item['status']=='PASS', 'Route36 south/east bank+edge+Gold collision contract')
    if r36_seams['errors'] and not r36_seams['checks']:
        _check(errors, checks, 'johto_route36_seam289_source_loaded', False,
               str(r36_seams['errors']))
    # TOOL-291: fail closed if a new live seam is registered without its own
    # visual-coverage review. This is a coverage gate, NOT an emulator or an
    # automatic proof that any particular Gold corner is rendered correctly.
    if (project/'data/johto_north_runtime_283.asm').is_file() and (project/'data/johto_ruins_north_runtime.asm').is_file():
        coverage = audit_seam_coverage_291(project, EXPECTED_ACTIVE_IDS, MAP_LAYOUTS)
        for item in coverage['checks']:
            _check(errors, checks, 'johto_active_seam_coverage291_' + item['check'],
                   item['status'] == 'PASS', item.get('detail', ''))
        if coverage['errors'] and not coverage['checks']:
            _check(errors, checks, 'johto_active_seam_coverage291_source_loaded', False,
                   str(coverage['errors']))
    # MAP-293: source-only four-map corridor must remain immutable and inactive.
    # Do not mistake a source candidate for an approved runtime connection.
    if (project / 'data/johto_next_corridor_293_manifest.json').is_file():
        source293 = audit_next_corridor_293(project, Path(gold_root) if gold_root else None)
        for item in source293['checks']:
            _check(errors, checks, 'johto_source293_' + item['check'],
                   item['status'] == 'PASS', item.get('detail', ''))
        if source293['errors'] and not source293['checks']:
            _check(errors, checks, 'johto_source293_loaded', False, str(source293['errors']))
    # MAP-294: independent runtime (not source-only) fail-closed corridor contract.
    try:
        from johto_corridor_runtime_gate_294 import audit as audit_corridor_294
    except ImportError:
        from tools.johto_corridor_runtime_gate_294 import audit as audit_corridor_294
    c294 = audit_corridor_294(project, Path(gold_root) if gold_root else None)
    for item in c294['checks']:
        _check(errors, checks, 'johto_corridor294_'+item['check'],
               item['status']=='PASS','Route37/Ecruteak executable corridor contract')
    # FIX-287: RunMapScript uses map bank + direct jp hl, not a farcall.
    # A map header that points to a script in another ROMX bank will crash.
    script_bank_report = audit_script_bank_287(project)
    for item in script_bank_report['checks']:
        _check(errors, checks, 'johto_active_script_bank_' + item['check'],
               item['status'] == 'PASS', item.get('detail', ''))
    # DEV-334: no new center/old-save/Heal+Warp hazard can bypass the
    # everyday migration gate. This is required even without Gold root.
    try:
        from johto_pokecenter_334_audit import audit as audit_center_334
    except ImportError:
        from tools.johto_pokecenter_334_audit import audit as audit_center_334
    # DEV-335: additional pixel/collision equivalence and success-only heal proof.
    try:
        from johto_pokecenter_335_audit import audit as audit_center_335
    except ImportError:
        from tools.johto_pokecenter_335_audit import audit as audit_center_335
    center335 = audit_center_335(project)
    for item in center335['checks']:
        _check(errors, checks, 'johto_center335_' + item['check'], item['status'] == 'PASS',
               'NPC-243 Gold pixels, equivalent collision and nurse success-only writer')
    if center335['errors'] and not center335['checks']:
        _check(errors, checks, 'johto_center335_load', False, '; '.join(center335['errors']))
    center334 = audit_center_334(project)
    for item in center334['checks']:
        _check(errors, checks, 'johto_center334_' + item['check'],
               item['status'] == 'PASS', 'shared center and Kanto heal isolation')
    if center334['errors'] and not center334['checks']:
        _check(errors, checks, 'johto_center334_load', False, '; '.join(center334['errors']))
    # DEV-336: run the real counter-talking, finite-room, and carpet Warp
    # source gate on every migration audit, even without Gold reference.
    try:
        from johto_pokecenter_336_audit import audit as audit_center_336
    except ImportError:
        from tools.johto_pokecenter_336_audit import audit as audit_center_336
    center336 = audit_center_336(project)
    for item in center336['checks']:
        _check(errors, checks, 'johto_center336_' + item['check'], item['status'] == 'PASS',
               'Gold 5x4 nurse counter and DOWN-only dual carpet with ID37 pointer')
    if center336['errors'] and not center336['checks']:
        _check(errors, checks, 'johto_center336_load', False, '; '.join(center336['errors']))
    # DEV-337: Gold healing machine asset/OAM, post-heal persistent stamp,
    # and no-outdoor-work indoor fastpath; static-only, not a frame profiler.
    try:
        from johto_pokecenter_337_audit import audit as audit_center_337
    except ImportError:
        from tools.johto_pokecenter_337_audit import audit as audit_center_337
    center337 = audit_center_337(project)
    for item in center337['checks']:
        _check(errors, checks, 'johto_center337_' + item['check'], item['status'] == 'PASS',
               'Gold OAM/2-tile machine, successful center treatment stamp, indoor fastpath')
    if center337['errors'] and not center337['checks']:
        _check(errors, checks, 'johto_center337_load', False, '; '.join(center337['errors']))
    # REF-336: exact four new Gold city-center doors, slot mapping,
    # independent heal/return targets and no new Fly destinations.
    try:
        from johto_batch_centers_336_audit import audit as audit_batch_centers_336
    except ImportError:
        from tools.johto_batch_centers_336_audit import audit as audit_batch_centers_336
    batch336 = audit_batch_centers_336(project, Path(gold_root) if gold_root else None)
    for item in batch336['checks']:
        _check(errors, checks, 'johto_batch336_' + item['check'],
               item['status'] == 'PASS', 'Gold-source four-city center batch, no added Fly stops')
    if batch336['errors'] and not batch336['checks']:
        _check(errors, checks, 'johto_batch336_loaded', False, '; '.join(batch336['errors']))
    # REF-338: verify Blackthorn City door and target warp ID 0 separately
    # from source ordinal 0; cross-check real Gold exit carp, heal and Fly.
    try:
        from johto_blackthorn_center_338_audit import audit as audit_blackthorn_338
    except ImportError:
        from tools.johto_blackthorn_center_338_audit import audit as audit_blackthorn_338
    thorn338 = audit_blackthorn_338(project, Path(gold_root) if gold_root else None)
    for item in thorn338['checks']:
        _check(errors, checks, 'johto_blackthorn338_' + item['check'],
               item['status'] == 'PASS', 'REF-338 Blackthorn exact Gold center and Warp arrival contract')
    if thorn338['errors'] and not thorn338['checks']:
        _check(errors, checks, 'johto_blackthorn338_loaded', False, '; '.join(thorn338['errors']))
    # REF-333 Route32 roadside Pokecenter: fail closed on entry/exit, Gold
    # layout, successful heal ID and no standalone Fly stop.
    try:
        from johto_route32_center_333_audit import audit as audit_route32_center_333
    except ImportError:
        from tools.johto_route32_center_333_audit import audit as audit_route32_center_333
    center333 = audit_route32_center_333(project, Path(gold_root) if gold_root else None)
    for item in center333['checks']:
        _check(errors, checks, 'johto_route32_center333_' + item['check'],
               item['status'] == 'PASS', 'Route32 center: Gold doorway, shared room, Nurse, Fly isolation')
    if center333['errors'] and not center333['checks']:
        _check(errors, checks, 'johto_route32_center333_load', False, '; '.join(center333['errors']))
    # REF-334 Azalea Center: independent real-Gold door/exit/source audit.
    # This must pass alongside the previous 2 center checks, not replace them.
    try:
        from johto_azalea_center_334_audit import audit as audit_azalea_center_334
    except ImportError:
        from tools.johto_azalea_center_334_audit import audit as audit_azalea_center_334
    azalea_report = audit_azalea_center_334(project, Path(gold_root) if gold_root else None)
    for item in azalea_report['checks']:
        _check(errors, checks, 'johto_azalea_center334_' + item['check'],
               item['status'] == 'PASS', 'Azalea Gold doorway, restricted open approach, two carpet exits, healer, Fly guard')
    if azalea_report['errors'] and not azalea_report['checks']:
        _check(errors, checks, 'johto_azalea_center334_load', False,
               '; '.join(azalea_report['errors']))
    # REF-335: two Gold centers plus preservation of already live Goldenrod gates.
    try:
        from johto_violet_goldenrod_centers_335_audit import audit as audit_centers335
    except ImportError:
        from tools.johto_violet_goldenrod_centers_335_audit import audit as audit_centers335
    centers335 = audit_centers335(project, Path(gold_root) if gold_root else None)
    for item in centers335['checks']:
        _check(errors, checks, 'johto_violet_goldenrod_centers335_' + item['check'],
               item['status'] == 'PASS', 'Violet/Goldenrod Gold centers + both existing gates preserved')
    if centers335['errors'] and not centers335['checks']:
        _check(errors, checks, 'johto_violet_goldenrod_centers335_load', False,
               '; '.join(centers335['errors']))
    # REF-319: This is part of the active baseline, not an optional command
    # a developer might forget to run after editing movement branches.
    if (project / 'data/johto_lake_of_rage_321.asm').is_file():
        lake_report = audit_current_lake(project)
        for item in lake_report['checks']:
            _check(errors, checks, 'johto_lake_319_' + item['name'],
                   item['passed'], item.get('detail', ''))

    # DEV-324 Route44: enforce the exact dry two-way seam and sealed future edges.
    if (project / 'data/johto_route44_runtime_324.asm').is_file():
        try:
            from johto_route44_324_audit import audit as audit_route44_324
        except ImportError:
            from tools.johto_route44_324_audit import audit as audit_route44_324
        r44 = audit_route44_324(project, gold_root=gold_root)
        for item in r44['checks']:
            _check(errors, checks, 'johto_route44_324_' + item['name'],
                   item['passed'], 'source-level geometry/seam and no-plot contract')

    if (project / 'data/johto_blackthorn_runtime_326.asm').is_file():
        try:
            from johto_blackthorn_326_audit import audit as audit_blackthorn_326
        except ImportError:
            from tools.johto_blackthorn_326_audit import audit as audit_blackthorn_326
        report = audit_blackthorn_326(project, gold_root)
        for item in report['checks']:
            _check(errors, checks, 'johto_blackthorn_326_' + item['name'], item['passed'], '')

    # REF-323: unconditional border and cross-map roof-color visual guard.
    if (project / 'data/johto_blackthorn_runtime_326.asm').is_file():
        try:
            from johto_east_visual_border_palette_327 import audit as audit_visual_327
        except ImportError:
            from tools.johto_east_visual_border_palette_327 import audit as audit_visual_327
        visual327 = audit_visual_327(project, gold_root)
        for item in visual327['checks']:
            _check(errors, checks, 'johto_visual_327_' + item['name'],
                   item['passed'], 'active Gold map border and inherited roof palette')

    if gold_root is not None:
        try:
            from johto_historic_visual_seam_guard_318 import audit as audit_visual_history
        except ImportError:
            from tools.johto_historic_visual_seam_guard_318 import audit as audit_visual_history
        history = audit_visual_history(project, Path(gold_root))
        for item in history['checks']:
            _check(errors, checks, 'johto_historic_visual_' + item['name'], item['passed'], 'independent Gold visual reference')

    # DEV-328: compare source Gold blocks, south gate carpet ordinals,
    # Route29 northern viewport, blocked boundary and direct route seams.
    # Live release audit must not rely on developers manually running this.
    if (project / 'data/johto_south_chain_runtime_328.asm').is_file():
        south_report = audit_current_south_chain(project, Path(gold_root) if gold_root else None)
        for item in south_report['checks']:
            _check(errors, checks, 'johto_south328_' + item['check'],
                   item['status'] == 'PASS', item.get('detail', ''))
    # FIX-274: collision bypass must end with the actual scripted-input
    # session, not the old stale input counter after a ledge animation.
    if (project/'tools/johto_ledge_state_preflight_274.py').is_file():
        ledge_issues = audit_ledge_state(project)
        _check(errors, checks, 'johto_ledge_simulation_finalizer_274',
               not ledge_issues, f'input lifecycle / ROM0 gate: {ledge_issues}')
    rom0_report = inspect_rom0_space(project)
    _check(errors, checks, "rom0_surf_bank_budget_and_abi",
           rom0_report['status'] == 'PASS_STATIC_ONLY',
           f"metrics={rom0_report['metrics']}, issues={rom0_report['issues']}; "
           "old MAP advisory only; requires new rgblink + MAP")
    # UNION-263: independently check cave arrival, collision-only return,
    # and cycling against the old reference and Gold collision roles.
    cave_portal = audit_union_cave_portal(project, Path(gold_root) if gold_root else None)
    for item in cave_portal['checks']:
        _check(errors, checks, 'johto_union_cave_' + item['check'],
               item['status'] == 'PASS', item['detail'])
    if cave_portal['errors'] and not cave_portal['checks']:
        _check(errors, checks, 'johto_union_cave_audit_loaded', False,
               str(cave_portal['errors']))
    music_bike = audit_gate_music_bike(project, Path(gold_root) if gold_root else None)
    for item in music_bike['checks']:
        _check(errors, checks, 'johto_gate_music_bike_' + item['check'],
               item['status'] == 'PASS', item['detail'])

    # DEV-329: a registered Warp table is not enough. With the supplied Gold
    # source, force the complete active-gatehouse inventory, collision backend,
    # carpet walkability and Warp/arrival audit into the main acceptance path.
    # Without Gold, the unconditional vertical profile audit below still
    # enforces the Route29 door and Route46 lane-switch thresholds.
    if gold_root is not None:
        try:
            gatehouse_behavior = audit_gatehouse_behavior_329(project, Path(gold_root))
            _check(errors, checks, 'johto_active_gatehouse_gold_collision_warp_contract_329',
                   gatehouse_behavior.get('status') == 'PASS_REFERENCE_ONLY',
                   f"gatehouses={gatehouse_behavior.get('carpet_movement_audit', {}).get('gatehouses_checked')}, "
                   f"carpets={gatehouse_behavior.get('carpet_movement_audit', {}).get('carpets_checked')}, "
                   f"arrival={gatehouse_behavior.get('arrival_audit_status')}, "
                   f"errors={gatehouse_behavior.get('errors', [])[:8]}")
        except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            _check(errors, checks, 'johto_active_gatehouse_gold_collision_warp_contract_329', False, str(exc))

    # DEV-314: the active vertical gate uses one shared, table-driven ASM
    # threshold/arrival/bounds implementation; future compatible gates add rows.
    vertical_gate_runtime = audit_vertical_gate_runtime_314(project)
    for item in vertical_gate_runtime['checks']:
        _check(errors, checks, 'johto_vertical_gate_314_' + item['check'],
               item['status'] == 'PASS', item.get('detail', ''))
    if vertical_gate_runtime['errors'] and not vertical_gate_runtime['checks']:
        _check(errors, checks, 'johto_vertical_gate_314_loaded', False,
               str(vertical_gate_runtime['errors']))

    # DEV-312: planned future gatehouses are checked without activating them.
    # The Route43 pair must reuse the already-shared Gate_Coll path and keep
    # its Gold Warp/event contracts explicit before any runtime registration.
    if (active_count or 0) < 40 and gold_root is not None and (project / 'tools/johto_gatehouse_future_profiles_312.json').is_file():
        future_gates = audit_future_gatehouses_312(project, Path(gold_root))
        for item in future_gates['checks']:
            _check(errors, checks, 'johto_future_gatehouse_312_' + item['check'],
                   item['status'] == 'PASS', item['detail'])
        if future_gates['status'] != 'PASS_STATIC_ONLY' and not future_gates['checks']:
            _check(errors, checks, 'johto_future_gatehouse_312_loaded', False,
                   str(future_gates.get('errors', [])))

    _check(errors, checks, "active_map_count", active_count == len(EXPECTED_ACTIVE_IDS),
           f"expected {len(EXPECTED_ACTIVE_IDS)} active slots {EXPECTED_ACTIVE_IDS}, got {active_count}")

    # Source-level preflight for literal RGBDS ASSERT expressions.  These are
    # evaluated by rgbasm even when every map/warp asset is otherwise correct.
    # In P6-GATE-001, the 8-slot constant was correct but a stale == 6 in
    # johto_stable_id_slots.asm aborted main_red.o before the linker ran.
    # This check deliberately scans *ASM* files, not generated archives or
    # historical patches; it never invokes the assembler or modifies source.
    count_asserts = []
    for rel_dir in ("constants", "data", "engine", "home"):
        for asm_path in sorted((project / rel_dir).rglob("*.asm")):
            for lineno, line in enumerate(asm_path.read_text(encoding="utf-8").splitlines(), 1):
                code = line.split(";", 1)[0]
                match = re.match(r"^\s*ASSERT\s+NUM_JOHTO_ACTIVE_MAPS\s*==\s*(\$[0-9A-Fa-f]+|\d+)\s*$", code, re.I)
                if match:
                    token = match.group(1)
                    value = int(token[1:], 16) if token.startswith("$") else int(token)
                    count_asserts.append((str(asm_path.relative_to(project)), lineno, value))
    # The stable-slot router assertion is a mandatory contract; merely
    # deleting it must not allow the audit to return PASS.
    slot_file_asserts = [row for row in count_asserts if row[0] == "data/johto_stable_id_slots.asm"]
    _check(errors, checks, "rgbds_literal_active_count_asserts",
           len(slot_file_asserts) == 1 and len(count_asserts) >= 2 and
           active_count is not None and all(value == active_count for _, _, value in count_asserts),
           f"NUM_JOHTO_ACTIVE_MAPS={active_count}; literal ASM ASSERTs={count_asserts}; "
           "stable-slot-router equality must be present")
    audit_town_map_tables(project, errors, checks)

    # DEV-332: constrain all three Town Map menu entry paths at their current
    # verified-policy boundary (ordinary map, Fly, and Kanto-only Nest).  This
    # does not select new START/LEFT/RIGHT/Nest behavior on the user's behalf.
    menu_report = audit_town_map_menu_332(project)
    for item in menu_report["checks"]:
        _check(errors, checks, "town_map_menu_332_" + item["check"],
               item["status"] == "PASS", item["detail"])

    # FIX-298: ordinary Johto Town Map opening must not dereference the HL name
    # pointer returned by the banked special-entry loader after Bankswitch has
    # restored the Town Map bank.  That old path copied unrelated ROM bytes
    # through CopyTownMapDisplayName until a random @, corrupting WRAM and
    # causing garbled legends / crashes on exit.  Johto must branch before the
    # Kanto DrawPlayerOrBirdSprite path, copy the browse name in its own bank,
    # and draw only the returned coordinates in the Town Map bank.
    try:
        town = _read(project, "engine/town_map.asm")
        display_start = town.index("DisplayTownMap:")
        loop_start = town.index("\n.townMapLoop\n", display_start)
        initial = town[display_start:loop_start]
        johto_start = initial.index("\n.drawJohtoInitialMarker\n")
        johto_end = initial.index("\n.initialMarkerReady\n", johto_start)
        johto_initial = initial[johto_start:johto_end]
        johto_marker = _section(town, "DrawJohtoPilotFlyPlayerMarker", "DrawJohtoPilotFlyCursor")
        branch_pos = initial.find("jr nz, .drawJohtoInitialMarker")
        kanto_lookup_pos = initial.find("callab GetFlyTownMapPlayerMap")
        safe = (branch_pos >= 0 and kanto_lookup_pos >= 0 and branch_pos < kanto_lookup_pos and
                "callab JohtoPilotGetTownMapLandmark" in johto_initial and
                "callab LoadJohtoBrowseEntry" in johto_initial and
                "call DrawJohtoPilotFlyPlayerMarker" in johto_initial and
                "ld de, wBuffer" in johto_initial and
                "DrawPlayerOrBirdSprite" not in johto_initial and
                "CopyTownMapDisplayName" not in johto_initial and
                "CopyTownMapDisplayName" not in johto_marker)
        _check(errors, checks, "johto_town_map_cross_bank_initial_marker", safe,
               "Johto DisplayTownMap must branch before Kanto's DrawPlayerOrBirdSprite, "
               "copy its label via LoadJohtoBrowseEntry->wBuffer, and draw coordinates "
               "without dereferencing a cross-bank HL name pointer")
    except (ValueError, OSError) as exc:
        _check(errors, checks, "johto_town_map_cross_bank_initial_marker", False, str(exc))

    header_body = _section(headers, "JohtoHeaderDescriptors", "JohtoHeaderDescriptorsEnd")
    header_rows = re.findall(r"(?m)^\s*dw\s+(\w+RuntimeHeader)\s*$", header_body)
    header_banks = re.findall(r"(?m)^\s*db\s+BANK\((\w+RuntimeHeader)\)\s*$", header_body)
    _check(errors, checks, "header_descriptor_cardinality",
           len(header_rows) == len(EXPECTED_ACTIVE_IDS) and len(header_banks) == len(EXPECTED_ACTIVE_IDS) and header_rows == header_banks,
           f"header pointers={len(header_rows)}, bank rows={len(header_banks)}, paired={header_rows == header_banks}")

    id_symbols = {name: value for name, value in constants.items() if name.startswith("JOHTO_") and name.endswith("_LOCAL_ID")}
    expected_id_symbols = ["JOHTO_NEW_BARK_LOCAL_ID", "JOHTO_ROUTE_29_LOCAL_ID",
                           "JOHTO_CHERRYGROVE_LOCAL_ID", "JOHTO_ROUTE_30_LOCAL_ID",
                           "JOHTO_ROUTE_31_LOCAL_ID", "JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID",
                           "JOHTO_VIOLET_CITY_LOCAL_ID", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID", "JOHTO_ROUTE_32_LOCAL_ID",
                           "JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID", "JOHTO_RUINS_OF_ALPH_LOCAL_ID",
                           "JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID", "JOHTO_ROUTE_36_LOCAL_ID",
                           "JOHTO_UNION_CAVE_1F_LOCAL_ID", "JOHTO_ROUTE_33_LOCAL_ID",
                           "JOHTO_AZALEA_TOWN_LOCAL_ID", "JOHTO_ILEX_AZALEA_GATE_LOCAL_ID",
                           "JOHTO_ILEX_FOREST_LOCAL_ID", "JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID",
                           "JOHTO_ROUTE_34_LOCAL_ID", "JOHTO_GOLDENROD_CITY_LOCAL_ID",
                           "JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID", "JOHTO_ROUTE_35_LOCAL_ID",
                           "JOHTO_NATIONAL_PARK_LOCAL_ID", "JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID",
                           "JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID",
                           "JOHTO_ROUTE_37_LOCAL_ID", "JOHTO_ECRUTEAK_CITY_LOCAL_ID",
                           "JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID", "JOHTO_ROUTE_38_LOCAL_ID",
                           "JOHTO_ROUTE_39_LOCAL_ID", "JOHTO_OLIVINE_CITY_LOCAL_ID",
                           "JOHTO_ROUTE_40_LOCAL_ID", "JOHTO_ROUTE_41_LOCAL_ID",
                           "JOHTO_CIANWOOD_CITY_LOCAL_ID",
                           "JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID", "JOHTO_ROUTE_42_LOCAL_ID",
                           "JOHTO_MAHOGANY_TOWN_LOCAL_ID", "JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID",
                           "JOHTO_ROUTE_43_LOCAL_ID", "JOHTO_ROUTE_43_GATE_LOCAL_ID",
                           "JOHTO_LAKE_OF_RAGE_LOCAL_ID", "JOHTO_ROUTE_44_LOCAL_ID", "JOHTO_BLACKTHORN_CITY_LOCAL_ID",
                           "JOHTO_ROUTE_45_LOCAL_ID", "JOHTO_ROUTE_46_LOCAL_ID", "JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID",
                           "JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID", "JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID", "JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID", "JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID", "JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID", "JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID", "JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID", "JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID", "JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID", "JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID", "JOHTO_UNION_CAVE_B1F_LOCAL_ID", "JOHTO_UNION_CAVE_B2F_LOCAL_ID", "JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID", "JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID", "JOHTO_BURNED_TOWER_1F_LOCAL_ID", "JOHTO_BURNED_TOWER_B1F_LOCAL_ID", "JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID", "JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID"]
    descriptor_body = _section(runtime_assets, "JohtoPilotRuntimeResourceDescriptors", "JohtoPilotRuntimeResourceDescriptorsEnd")
    descriptor_ids = []
    for symbol in re.findall(r"(?m)^\s*db\s+(JOHTO_[A-Z0-9_]+_LOCAL_ID)\s*,", descriptor_body):
        if symbol not in id_symbols:
            errors.append(f"runtime descriptor uses unknown ID symbol: {symbol}")
        else:
            descriptor_ids.append((symbol, id_symbols[symbol]))
    _check(errors, checks, "runtime_descriptor_ids",
           [symbol for symbol, _ in descriptor_ids] == expected_id_symbols and
           [value for _, value in descriptor_ids] == EXPECTED_ACTIVE_IDS,
           f"runtime descriptor stable IDs={descriptor_ids}")

    source_body = _section(source_resources, "JohtoPilotSourceRecords", "JohtoPilotSourceRecordsEnd")
    source_ids = re.findall(r"(?m)^\s*db\s+MAP_REGION_JOHTO\s*,\s*(JOHTO_[A-Z0-9_]+_LOCAL_ID)\s*,", source_body)
    _check(errors, checks, "source_descriptor_ids",
           source_ids == expected_id_symbols,
           f"source descriptor IDs={source_ids}")

    # Check stable ID -> compact slot table, including sparse ID 125.
    slots = _read(project, "data/johto_stable_id_slots.asm")
    slot_body = _section(slots, "JohtoStableIDToActiveSlot", "JohtoStableIDToActiveSlotEnd")
    slot_values = []
    for raw in slot_body.splitlines():
        code = raw.split(";", 1)[0].strip()
        if not code:
            continue
        if not code.startswith("db "):
            errors.append(f"stable slot table contains non-data line: {code}")
            continue
        for value in code[3:].split(","):
            token = value.strip()
            if token == "JOHTO_INVALID_ACTIVE_SLOT":
                slot_values.append(255)
            elif token in id_symbols:
                slot_values.append(id_symbols[token])
            elif token.isdecimal():
                slot_values.append(int(token))
            else:
                errors.append(f"stable slot table contains unrecognized byte: {token}")
    expected_slots = [255] * 256
    expected_slots[0:5] = [0, 1, 2, 3, 4]
    expected_slots[125] = 5
    expected_slots[5:8] = [6, 7, 8]
    expected_slots[102] = 9
    expected_slots[20] = 10
    expected_slots[19] = 11
    expected_slots[16] = 12
    expected_slots[8] = 13
    expected_slots[9] = 14
    expected_slots[10:16] = [15, 16, 17, 18, 19, 20]
    expected_slots[17] = 22
    expected_slots[18] = 21
    expected_slots[103:106] = [23, 24, 25]
    expected_slots[21:23] = [26, 27]
    expected_slots[23:27] = [28, 29, 30, 31]
    expected_slots[27:30] = [32, 33, 34]
    expected_slots[62:65] = [35, 36, 37]
    expected_slots[65] = 38
    expected_slots[67] = 39
    expected_slots[66] = 40
    expected_slots[68] = 41
    expected_slots[69] = 42
    expected_slots[71] = 43
    expected_slots[72] = 44
    expected_slots[73] = 45
    expected_slots[74] = 46
    expected_slots[123] = 47
    expected_slots[106] = 48
    expected_slots[135] = 49
    expected_slots[133] = 50
    expected_slots[146] = 51
    expected_slots[160] = 52
    expected_slots[30] = 53
    expected_slots[42] = 54
    expected_slots[77] = 55
    expected_slots[85] = 56
    # REF-348: appended dungeon floors, preserving all previous stable ID -> slot bytes.
    for stable_id, slot in ((114, 57), (115, 58), (184, 59),
                            (185, 60), (177, 61), (178, 62)):
        expected_slots[stable_id] = slot
    expected_slots[190] = 63
    expected_slots[99] = 64  # REF-365 Dark Cave Blackthorn same-floor area
    _check(errors, checks, "stable_id_sparse_router",
           len(slot_values) == 256 and slot_values == expected_slots,
           f"stable ID table bytes={len(slot_values)}; active mapping={{0:0,1:1,2:2,3:3,4:4,125:5,5:6,6:7,7:8,102:9,20:10,19:11,16:12,8:13,9:14}}; all others must be inactive")

    # Source adjacency table is 5 bytes per row and must be reciprocal.
    try:
        connection_rows = _parse_connection_rows(source_resources, "JohtoPilotSourceConnections", "JohtoPilotSourceConnectionsEnd", id_symbols)
        _check(errors, checks, "source_connection_topology", connection_rows == EXPECTED_CONNECTIONS,
               f"expected {len(EXPECTED_CONNECTIONS)} reciprocal edges; found {len(connection_rows)}")
        _check(errors, checks, "source_connection_cardinality_assert",
               "JOHTO_PILOT_SOURCE_CONNECTION_COUNT * JOHTO_PILOT_CONNECTION_BYTES" in source_resources and
               "JOHTO_PILOT_CONNECTION_BYTES EQU 5" in source_resources,
               "source connection table must assert 5-byte records")
    except ValueError as exc:
        connection_rows = set()
        errors.append(f"source_connection_topology: {exc}")
        checks.append({"check": "source_connection_topology", "status": "FAIL", "detail": str(exc)})

    # Check the runtime header fields for the narrow Route30/31 seam and the
    # two-lane Cherrygrove/Route30 opening. Exact assertions catch the historical
    # missing first byte / 33-byte Header regression before the user builds ROM.
    try:
        route30 = _section(map_headers, "JohtoPilotRoute30RuntimeHeader", "JohtoPilotRoute30RuntimeHeaderEnd")
        route31 = _section(map_headers, "JohtoPilotRoute31RuntimeHeader", "JohtoPilotRoute31RuntimeHeaderEnd")
        cherry = _section(map_headers, "JohtoPilotCherrygroveRuntimeHeader", "JohtoPilotCherrygroveRuntimeHeaderEnd")
        _check(errors, checks, "route30_connection_header",
               "db NORTH | SOUTH" in route30 and route30.count("db JOHTO_RUNTIME_MAP_HANDLE") == 2 and
               "db JOHTO_ROUTE_30_WIDTH ; exactly ten columns" in route30 and
               "db JOHTO_ROUTE_31_WIDTH ; source row stride = twenty blocks" in route30 and
               "db 20 ; Route30 X -> Route31 X + 20 tiles" in route30 and
               "db 10 ; Route30 x=3 -> Cherrygrove x=8" in route30 and
               "ASSERT JohtoPilotRoute30RuntimeHeaderEnd - JohtoPilotRoute30RuntimeHeader == 34" in map_headers,
               "Route30 needs two 11-byte records, 10-column overlap, offsets +20/+10 tiles and 34-byte ASSERT")
        _check(errors, checks, "route31_connection_header",
               "db SOUTH | WEST" in route31 and route31.count("db JOHTO_RUNTIME_MAP_HANDLE") == 2 and
               "db JOHTO_ROUTE_30_WIDTH ; exactly ten columns for the overlapping strip" in route31 and
               "db -20 ; Route31 X -> Route30 X - 20 tiles" in route31 and
               "dw JohtoPilotVioletRuntimeBlocks + JOHTO_VIOLET_CITY_WIDTH * 9 + JOHTO_VIOLET_CITY_WIDTH - 3" in route31 and
               "db JOHTO_ROUTE_31_HEIGHT" in route31 and
               "db 18" in route31 and
               "ASSERT JohtoPilotRoute31RuntimeHeaderEnd - JohtoPilotRoute31RuntimeHeader == 34" in map_headers,
               "Route31 SOUTH + WEST preview must both be present, with +18-tile Gold Y offset and 34-byte ASSERT")
        new_bark = _section(map_headers, "JohtoPilotNewBarkRuntimeHeader", "JohtoPilotNewBarkRuntimeHeaderEnd")
        route29 = _section(map_headers, "JohtoPilotRoute29RuntimeHeader", "JohtoPilotRoute29RuntimeHeaderEnd")
        _check(errors, checks, "new_bark_route29_header",
               "db WEST" in new_bark and "db JOHTO_RUNTIME_MAP_HANDLE" in new_bark and
               "dw JohtoPilotRoute29RuntimeBlocks" in new_bark and
               "ASSERT JohtoPilotNewBarkRuntimeHeaderEnd - JohtoPilotNewBarkRuntimeHeader == 23" in map_headers,
               "New Bark WEST must target Route29 through one 11-byte record")
        _check(errors, checks, "route29_bidirectional_header",
               "db NORTH | WEST | EAST" in route29 and route29.count("db JOHTO_RUNTIME_MAP_HANDLE") == 3 and
               "dw JohtoPilotCherrygroveRuntimeBlocks" in route29 and
               "dw JohtoPilotNewBarkRuntimeBlocks" in route29 and
               "ASSERT JohtoPilotRoute29RuntimeHeaderEnd - JohtoPilotRoute29RuntimeHeader == 45" in map_headers and
               "dw JohtoRoute46Route29NorthMirror + JOHTO_ROUTE_46_WIDTH * (JOHTO_ROUTE_46_HEIGHT - 3)" in route29,
               "Route29 WEST/EAST must preserve both reciprocal connections and 34-byte header")
        _check(errors, checks, "cherrygrove_route30_header",
               "db NORTH | EAST" in cherry and cherry.count("db JOHTO_RUNTIME_MAP_HANDLE") == 2 and
               "dw JohtoPilotRoute30RuntimeBlocks" in cherry and
               "dw JohtoPilotRoute29RuntimeBlocks" in cherry and "db -10" in cherry and
               "ASSERT JohtoPilotCherrygroveRuntimeHeaderEnd - JohtoPilotCherrygroveRuntimeHeader == 34" in map_headers,
               "Cherrygrove NORTH must target Route30; EAST must still target Route29")
    except ValueError as exc:
        errors.append(f"runtime_connection_headers: {exc}")
        checks.append({"check": "runtime_connection_headers", "status": "FAIL", "detail": str(exc)})

    # Source/runtime layouts are fixed-size. Runtime maps may have reviewed
    # block-ID substitutions, so only dimensions are asserted here.
    layout_metrics = {}
    for name, (width, height) in MAP_LAYOUTS.items():
        variants = ("reference", "runtime") if name == "GuideGentsHouse" else ("gold", "runtime")
        for variant in variants:
            # DEV-335: source Gold and compact runtime are both 5x4; runtime
            # block IDs are reindexed against the dedicated NPC-243 tileset.
            path = project / f"maps/johto_pilot/{name}.{variant}.blk"
            expected_bytes = width * height
            actual_bytes = path.stat().st_size if path.is_file() else -1
            ok = actual_bytes == expected_bytes
            _check(errors, checks, f"layout_size_{name}_{variant}", ok,
                   f"{path.relative_to(project)} has {actual_bytes} bytes; expected {expected_bytes} ({width}x{height})")
            layout_metrics[f"{name}.{variant}"] = {"bytes": actual_bytes, "expected": expected_bytes}

    # Registered Warp table must be fail-closed and exactly bidirectional for
    # the only currently enabled house. It must not silently open other houses.
    try:
        warp_rows = _parse_runtime_warp_rows(runtime)
        expected_warps = [
            ("MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_GUIDE_GENTS_HOUSE_LOCAL_ID", "1", "MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_LOCAL_ID"),
            # DEV-334: Gold Pokecenter exterior + two distinct shared-room exits.
            ("MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_LOCAL_ID", "1", "MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_POKECENTER_1F_LOCAL_ID", "1", "MAP_REGION_JOHTO", "JOHTO_CHERRYGROVE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE_31_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE_31_LOCAL_ID", "1", "MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_VIOLET_CITY_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_VIOLET_CITY_LOCAL_ID", "1", "MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_VIOLET_CITY_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID", "1", "MAP_REGION_JOHTO", "JOHTO_VIOLET_CITY_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID", "2", "MAP_REGION_JOHTO", "JOHTO_ROUTE_31_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE31_VIOLET_GATE_LOCAL_ID", "3", "MAP_REGION_JOHTO", "JOHTO_ROUTE_31_LOCAL_ID"),
        ]
        # Only reviewed southern Gold corridor pairs are enabled. Ruins north
        # gate, cave, puzzle rooms and Route36 remain fail-closed.
        for source, ordinal, target in (
            ("JOHTO_ROUTE_32_LOCAL_ID", 0, "JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_32_LOCAL_ID", 1, "JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID", 0, "JOHTO_RUINS_OF_ALPH_LOCAL_ID"),
            ("JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID", 1, "JOHTO_RUINS_OF_ALPH_LOCAL_ID"),
            ("JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID", 2, "JOHTO_ROUTE_32_LOCAL_ID"),
            ("JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID", 3, "JOHTO_ROUTE_32_LOCAL_ID"),
            ("JOHTO_RUINS_OF_ALPH_LOCAL_ID", 0, "JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID"),
            ("JOHTO_RUINS_OF_ALPH_LOCAL_ID", 1, "JOHTO_ROUTE_32_RUINS_OF_ALPH_GATE_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal), "MAP_REGION_JOHTO", target))
        # Northern Gold corridor (the original southern ordinals are unchanged).
        for source, ordinal, target in (
            ("JOHTO_RUINS_OF_ALPH_LOCAL_ID", 2, "JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID", 0, "JOHTO_ROUTE_36_LOCAL_ID"),
            ("JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID", 1, "JOHTO_ROUTE_36_LOCAL_ID"),
            ("JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID", 2, "JOHTO_RUINS_OF_ALPH_LOCAL_ID"),
            ("JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID", 3, "JOHTO_RUINS_OF_ALPH_LOCAL_ID"),
            ("JOHTO_ROUTE_36_LOCAL_ID", 0, "JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_36_LOCAL_ID", 1, "JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal), "MAP_REGION_JOHTO", target))
        # Union Cave 1F north/south activated, but B1F/B2F stay sealed.
        expected_warps.extend((
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE_32_LOCAL_ID", "2", "MAP_REGION_JOHTO", "JOHTO_UNION_CAVE_1F_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_UNION_CAVE_1F_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_ROUTE_32_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_UNION_CAVE_1F_LOCAL_ID", "1", "MAP_REGION_JOHTO", "JOHTO_ROUTE_33_LOCAL_ID"),
            ("MAP_REGION_JOHTO", "JOHTO_ROUTE_33_LOCAL_ID", "0", "MAP_REGION_JOHTO", "JOHTO_UNION_CAVE_1F_LOCAL_ID"),
        ))
        # MAP-268: exact Gold-approved South door and gate directions.
        # Unregistered houses and underground levels must remain absent.
        for source, ordinal, target in (
            ("JOHTO_AZALEA_TOWN_LOCAL_ID",0,"JOHTO_ILEX_AZALEA_GATE_LOCAL_ID"),
            ("JOHTO_AZALEA_TOWN_LOCAL_ID",1,"JOHTO_ILEX_AZALEA_GATE_LOCAL_ID"),
            ("JOHTO_ILEX_AZALEA_GATE_LOCAL_ID",0,"JOHTO_ILEX_FOREST_LOCAL_ID"),
            ("JOHTO_ILEX_AZALEA_GATE_LOCAL_ID",1,"JOHTO_ILEX_FOREST_LOCAL_ID"),
            ("JOHTO_ILEX_AZALEA_GATE_LOCAL_ID",2,"JOHTO_AZALEA_TOWN_LOCAL_ID"),
            ("JOHTO_ILEX_AZALEA_GATE_LOCAL_ID",3,"JOHTO_AZALEA_TOWN_LOCAL_ID"),
            ("JOHTO_ILEX_FOREST_LOCAL_ID",0,"JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID"),
            ("JOHTO_ILEX_FOREST_LOCAL_ID",1,"JOHTO_ILEX_AZALEA_GATE_LOCAL_ID"),
            ("JOHTO_ILEX_FOREST_LOCAL_ID",2,"JOHTO_ILEX_AZALEA_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID",0,"JOHTO_ROUTE_34_LOCAL_ID"),
            ("JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID",1,"JOHTO_ROUTE_34_LOCAL_ID"),
            ("JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID",2,"JOHTO_ILEX_FOREST_LOCAL_ID"),
            ("JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID",3,"JOHTO_ILEX_FOREST_LOCAL_ID"),
            ("JOHTO_ROUTE_34_LOCAL_ID",0,"JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_34_LOCAL_ID",1,"JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID"),
            ("JOHTO_GOLDENROD_CITY_LOCAL_ID",0,"JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID",0,"JOHTO_ROUTE_35_LOCAL_ID"),
            ("JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID",1,"JOHTO_ROUTE_35_LOCAL_ID"),
            ("JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID",2,"JOHTO_GOLDENROD_CITY_LOCAL_ID"),
            ("JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID",3,"JOHTO_GOLDENROD_CITY_LOCAL_ID"),
            ("JOHTO_ROUTE_35_LOCAL_ID",0,"JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_35_LOCAL_ID",1,"JOHTO_ROUTE35_GOLDENROD_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_35_LOCAL_ID",2,"JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_36_LOCAL_ID",2,"JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_36_LOCAL_ID",3,"JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID"),
            ("JOHTO_NATIONAL_PARK_LOCAL_ID",0,"JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID"),
            ("JOHTO_NATIONAL_PARK_LOCAL_ID",1,"JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID"),
            ("JOHTO_NATIONAL_PARK_LOCAL_ID",2,"JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID"),
            ("JOHTO_NATIONAL_PARK_LOCAL_ID",3,"JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID",0,"JOHTO_NATIONAL_PARK_LOCAL_ID"),
            ("JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID",1,"JOHTO_NATIONAL_PARK_LOCAL_ID"),
            ("JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID",2,"JOHTO_ROUTE_35_LOCAL_ID"),
            ("JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID",3,"JOHTO_ROUTE_35_LOCAL_ID"),
            ("JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID",0,"JOHTO_NATIONAL_PARK_LOCAL_ID"),
            ("JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID",1,"JOHTO_NATIONAL_PARK_LOCAL_ID"),
            ("JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID",2,"JOHTO_ROUTE_36_LOCAL_ID"),
            ("JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID",3,"JOHTO_ROUTE_36_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal), "MAP_REGION_JOHTO", target))
        # MAP-297 west corridor: Ecruteak <-> gate <-> Route38.
        for source, ordinal, target in (
            ("JOHTO_ECRUTEAK_CITY_LOCAL_ID",0,"JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID"),
            ("JOHTO_ECRUTEAK_CITY_LOCAL_ID",1,"JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID",0,"JOHTO_ROUTE_38_LOCAL_ID"),
            ("JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID",1,"JOHTO_ROUTE_38_LOCAL_ID"),
            ("JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID",2,"JOHTO_ECRUTEAK_CITY_LOCAL_ID"),
            ("JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID",3,"JOHTO_ECRUTEAK_CITY_LOCAL_ID"),
            ("JOHTO_ROUTE_38_LOCAL_ID",0,"JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_38_LOCAL_ID",1,"JOHTO_ROUTE_38_ECRUTEAK_GATE_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal), "MAP_REGION_JOHTO", target))
        # MAP-300 east corridor: Ecruteak <-> east gate <-> Route42.
        for source, ordinal, target in (
            ("JOHTO_ECRUTEAK_CITY_LOCAL_ID",2,"JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID"),
            ("JOHTO_ECRUTEAK_CITY_LOCAL_ID",3,"JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID",0,"JOHTO_ECRUTEAK_CITY_LOCAL_ID"),
            ("JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID",1,"JOHTO_ECRUTEAK_CITY_LOCAL_ID"),
            ("JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID",2,"JOHTO_ROUTE_42_LOCAL_ID"),
            ("JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID",3,"JOHTO_ROUTE_42_LOCAL_ID"),
            ("JOHTO_ROUTE_42_LOCAL_ID",0,"JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_42_LOCAL_ID",1,"JOHTO_ROUTE_42_ECRUTEAK_GATE_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal), "MAP_REGION_JOHTO", target))
        for source, ordinal, target in (
            ("JOHTO_MAHOGANY_TOWN_LOCAL_ID",0,"JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID",0,"JOHTO_MAHOGANY_TOWN_LOCAL_ID"),
            ("JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID",1,"JOHTO_MAHOGANY_TOWN_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal), "MAP_REGION_JOHTO", target))
        # REF-319: keep a strict, explicit approval baseline. Do not permit
        # arbitrary extra routes merely because they happen to be reciprocal.
        # A newly reviewed milestone must extend the table and its tests.
        for source, ordinal, target in (
            ("JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID",2,"JOHTO_ROUTE_43_LOCAL_ID"),
            ("JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID",3,"JOHTO_ROUTE_43_LOCAL_ID"),
            ("JOHTO_ROUTE_43_LOCAL_ID",0,"JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_43_LOCAL_ID",1,"JOHTO_ROUTE_43_MAHOGANY_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_43_LOCAL_ID",2,"JOHTO_ROUTE_43_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_43_LOCAL_ID",3,"JOHTO_ROUTE_43_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_43_LOCAL_ID",4,"JOHTO_ROUTE_43_GATE_LOCAL_ID"),
            ("JOHTO_ROUTE_43_GATE_LOCAL_ID",0,"JOHTO_ROUTE_43_LOCAL_ID"),
            ("JOHTO_ROUTE_43_GATE_LOCAL_ID",1,"JOHTO_ROUTE_43_LOCAL_ID"),
            ("JOHTO_ROUTE_43_GATE_LOCAL_ID",2,"JOHTO_ROUTE_43_LOCAL_ID"),
            ("JOHTO_ROUTE_43_GATE_LOCAL_ID",3,"JOHTO_ROUTE_43_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal),
                                   "MAP_REGION_JOHTO", target))
        for source, ordinal, target in (
            ('JOHTO_ROUTE_29_LOCAL_ID',0,'JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID'),
            ('JOHTO_ROUTE_46_LOCAL_ID',0,'JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID'),
            ('JOHTO_ROUTE_46_LOCAL_ID',1,'JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID'),
            ('JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID',0,'JOHTO_ROUTE_46_LOCAL_ID'),
            ('JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID',1,'JOHTO_ROUTE_46_LOCAL_ID'),
            ('JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID',2,'JOHTO_ROUTE_29_LOCAL_ID'),
            ('JOHTO_ROUTE_29_ROUTE_46_GATE_LOCAL_ID',3,'JOHTO_ROUTE_29_LOCAL_ID'),
        ):
            expected_warps.append(('MAP_REGION_JOHTO',source,str(ordinal),'MAP_REGION_JOHTO',target))
        # REF-333: 32号道路的无独立Fly中心，入口及两块出口独立注册。
        for source, ordinal, target in (
            ('JOHTO_ROUTE_32_LOCAL_ID',3,'JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID',0,'JOHTO_ROUTE_32_LOCAL_ID'),
            ('JOHTO_ROUTE_32_POKECENTER_1F_LOCAL_ID',1,'JOHTO_ROUTE_32_LOCAL_ID'),
        ):
            expected_warps.append(('MAP_REGION_JOHTO',source,str(ordinal),'MAP_REGION_JOHTO',target))
        # REF-334: Azalea Town Gold center, preserving town gate ordinals 0/1.
        for source, ordinal, target in (
            ('JOHTO_AZALEA_TOWN_LOCAL_ID',2,'JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID',0,'JOHTO_AZALEA_TOWN_LOCAL_ID'),
            ('JOHTO_AZALEA_POKECENTER_1F_LOCAL_ID',1,'JOHTO_AZALEA_TOWN_LOCAL_ID'),
        ):
            expected_warps.append(('MAP_REGION_JOHTO',source,str(ordinal),'MAP_REGION_JOHTO',target))
        # REF-335: newly activated Violet + Goldenrod centers; keep earlier 113 ordinals fixed.
        for source, ordinal, target in (
            ('JOHTO_VIOLET_CITY_LOCAL_ID',2,'JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID',0,'JOHTO_VIOLET_CITY_LOCAL_ID'),
            ('JOHTO_VIOLET_POKECENTER_1F_LOCAL_ID',1,'JOHTO_VIOLET_CITY_LOCAL_ID'),
            ('JOHTO_GOLDENROD_CITY_LOCAL_ID',1,'JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID',0,'JOHTO_GOLDENROD_CITY_LOCAL_ID'),
            ('JOHTO_GOLDENROD_POKECENTER_1F_LOCAL_ID',1,'JOHTO_GOLDENROD_CITY_LOCAL_ID'),
        ):
            expected_warps.append(('MAP_REGION_JOHTO',source,str(ordinal),'MAP_REGION_JOHTO',target))
        # REF-336: four new Gold-approved city centers, preserving original 119 rows and ordinals.
        for source, ordinal, target in (
            ('JOHTO_ECRUTEAK_CITY_LOCAL_ID',4,'JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID',0,'JOHTO_ECRUTEAK_CITY_LOCAL_ID'),
            ('JOHTO_ECRUTEAK_POKECENTER_1F_LOCAL_ID',1,'JOHTO_ECRUTEAK_CITY_LOCAL_ID'),
            ('JOHTO_OLIVINE_CITY_LOCAL_ID',0,'JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID',0,'JOHTO_OLIVINE_CITY_LOCAL_ID'),
            ('JOHTO_OLIVINE_POKECENTER_1F_LOCAL_ID',1,'JOHTO_OLIVINE_CITY_LOCAL_ID'),
            ('JOHTO_CIANWOOD_CITY_LOCAL_ID',0,'JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID',0,'JOHTO_CIANWOOD_CITY_LOCAL_ID'),
            ('JOHTO_CIANWOOD_POKECENTER_1F_LOCAL_ID',1,'JOHTO_CIANWOOD_CITY_LOCAL_ID'),
            ('JOHTO_MAHOGANY_TOWN_LOCAL_ID',1,'JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID',0,'JOHTO_MAHOGANY_TOWN_LOCAL_ID'),
            ('JOHTO_MAHOGANY_POKECENTER_1F_LOCAL_ID',1,'JOHTO_MAHOGANY_TOWN_LOCAL_ID'),
            ('JOHTO_BLACKTHORN_CITY_LOCAL_ID',0,'JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID'),
            ('JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID',0,'JOHTO_BLACKTHORN_CITY_LOCAL_ID'),
            ('JOHTO_BLACKTHORN_POKECENTER_1F_LOCAL_ID',1,'JOHTO_BLACKTHORN_CITY_LOCAL_ID'),
        ):
            expected_warps.append(('MAP_REGION_JOHTO',source,str(ordinal),'MAP_REGION_JOHTO',target))
        # REF-341..348: only these independently reviewed dungeon and Tower
        # routes may extend the original ordered 134-row contract. Arrival-only
        # Burned Tower B1F ordinals 0..4 intentionally MUST NOT be sources.
        for source, ordinal, target in (
            ("JOHTO_UNION_CAVE_1F_LOCAL_ID", 2, "JOHTO_UNION_CAVE_B1F_LOCAL_ID"),
            ("JOHTO_UNION_CAVE_1F_LOCAL_ID", 3, "JOHTO_UNION_CAVE_B1F_LOCAL_ID"),
            ("JOHTO_UNION_CAVE_B1F_LOCAL_ID", 2, "JOHTO_UNION_CAVE_1F_LOCAL_ID"),
            ("JOHTO_UNION_CAVE_B1F_LOCAL_ID", 3, "JOHTO_UNION_CAVE_1F_LOCAL_ID"),
            ("JOHTO_UNION_CAVE_B1F_LOCAL_ID", 4, "JOHTO_UNION_CAVE_B2F_LOCAL_ID"),
            ("JOHTO_UNION_CAVE_B2F_LOCAL_ID", 0, "JOHTO_UNION_CAVE_B1F_LOCAL_ID"),
            ("JOHTO_AZALEA_TOWN_LOCAL_ID", 3, "JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID"),
            ("JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID", 0, "JOHTO_AZALEA_TOWN_LOCAL_ID"),
            ("JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID", 1, "JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID"),
            ("JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID", 0, "JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID"),
            ("JOHTO_ECRUTEAK_CITY_LOCAL_ID", 5, "JOHTO_BURNED_TOWER_1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 0, "JOHTO_ECRUTEAK_CITY_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 1, "JOHTO_ECRUTEAK_CITY_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 2, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 3, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 4, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 5, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 6, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 7, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 8, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 9, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 10, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 11, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 12, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_1F_LOCAL_ID", 13, "JOHTO_BURNED_TOWER_B1F_LOCAL_ID"),
            ("JOHTO_BURNED_TOWER_B1F_LOCAL_ID", 5, "JOHTO_BURNED_TOWER_1F_LOCAL_ID"),
        ):
            expected_warps.append(("MAP_REGION_JOHTO", source, str(ordinal),
                                   "MAP_REGION_JOHTO", target))
        # REF-365: Gold Dark Cave two same-floor regions and all three road mouths.
        expected_warps.extend((
            ('MAP_REGION_JOHTO','JOHTO_ROUTE_31_LOCAL_ID','2','MAP_REGION_JOHTO','JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID'),
            ('MAP_REGION_JOHTO','JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID','0','MAP_REGION_JOHTO','JOHTO_ROUTE_31_LOCAL_ID'),
            ('MAP_REGION_JOHTO','JOHTO_ROUTE_46_LOCAL_ID','2','MAP_REGION_JOHTO','JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID'),
            ('MAP_REGION_JOHTO','JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID','2','MAP_REGION_JOHTO','JOHTO_ROUTE_46_LOCAL_ID'),
            ('MAP_REGION_JOHTO','JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID','1','MAP_REGION_JOHTO','JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID'),
            ('MAP_REGION_JOHTO','JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID','1','MAP_REGION_JOHTO','JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID'),
            ('MAP_REGION_JOHTO','JOHTO_ROUTE_45_LOCAL_ID','0','MAP_REGION_JOHTO','JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID'),
            ('MAP_REGION_JOHTO','JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID','0','MAP_REGION_JOHTO','JOHTO_ROUTE_45_LOCAL_ID'),
        ))
        _check(errors, checks, "registered_warp_routes", warp_rows == expected_warps,
               f"expected {len(expected_warps)} approved routes, got {len(warp_rows)}; "
               f"missing={sorted(set(expected_warps)-set(warp_rows))}; "
               f"extra={sorted(set(warp_rows)-set(expected_warps))}")
        # Each registered source ordinal is unique; the graph is bidirectional
        # at the map level, even where Gold uses different carpet counts.
        keys = [(r[0], r[1], r[2]) for r in warp_rows]
        pairs = {(r[0], r[1], r[3], r[4]) for r in warp_rows}
        _check(errors, checks, "registered_warp_unique_ordinals", len(keys)==len(set(keys)),
               "two runtime rows must not use the same source map + ordinal")
        _check(errors, checks, "registered_warp_bidirectional_pairs",
               all((to_reg, to_map, from_reg, from_map) in pairs
                   for from_reg, from_map, to_reg, to_map in pairs),
               "all approved pairs must have a reverse path")
    except ValueError as exc:
        errors.append(f"registered_warp_routes: {exc}")
        checks.append({"check": "registered_warp_routes", "status": "FAIL", "detail": str(exc)})

    city_objects = _section(map_headers, "JohtoPilotCherrygroveRuntimeObjects", "JohtoPilotRoute30TextPointers")
    house_objects = _section(house, "JohtoGuideGentsHouseRuntimeObjects", "JohtoGuideGentsHouseRuntimeObjectsEnd") if "JohtoGuideGentsHouseRuntimeObjectsEnd::" in house else house.split("JohtoGuideGentsHouseRuntimeObjects::", 1)[1]
    _check(errors, checks, "door_object_coordinates",
           re.search(r"(?m)^\s*db\s+9\s*,\s*25\s*,\s*0\s*,\s*JOHTO_REGISTERED_WARP_SELECTOR", city_objects) is not None and
           len(re.findall(r"(?m)^\s*db\s+7\s*,\s*[23]\s*,\s*0\s*,\s*JOHTO_REGISTERED_WARP_SELECTOR", house_objects)) == 2,
           "one outdoor entry at (Y9,X25), two indoor exits at (Y7,X2/3)")

    outdoor_warp_tiles = _section(warp_tiles, "JohtoPilotWarpTileIDs", "JohtoHouseWarpTileIDs")
    indoor_warp_tiles = _section(warp_tiles, "JohtoHouseWarpTileIDs", "JohtoGateWarpTileIDs") if "JohtoGateWarpTileIDs:" in warp_tiles else warp_tiles.split("JohtoHouseWarpTileIDs:", 1)[1]
    indoor_db_rows = []
    for raw in indoor_warp_tiles.splitlines():
        code = raw.split(";", 1)[0].strip()
        if code.startswith("db "):
            indoor_db_rows.append([part.strip().upper() for part in code[3:].split(",")])
    _check(errors, checks, "door_tile_trigger_classes",
           re.search(r"(?m)^\s*db\s+\$06\s*,\s*\$39\s*,\s*\$FF\s*$", outdoor_warp_tiles) is not None and
           indoor_db_rows == [["$FF"]],
           f"outdoor $06/$39 are step-on candidates; indoor DOWN carpet $12 must not be in step-on Warp list (indoor rows={indoor_db_rows})")

    # First east/west gate: each face has two lanes; four direction-only
    # registered carpets, not a generic STEP_ON warp or an outdoor seam.
    gate_source = _read(project, "data/johto_gate_runtime.asm")
    gate_obj = gate_source.split("JohtoPilotVioletGateRuntimeObjects::", 1)[1]
    city_obj = map_headers.split("JohtoPilotVioletRuntimeObjects::", 1)[1]
    route31_obj = map_headers.split("JohtoPilotRoute31RuntimeObjects::", 1)[1].split("JohtoPilotVioletRuntimeHeader::", 1)[0]
    required_gate_rows = ["db 4, 0, 0, JOHTO_REGISTERED_WARP_SELECTOR",
                          "db 5, 0, 1, JOHTO_REGISTERED_WARP_SELECTOR",
                          "db 4, 9, 0, JOHTO_REGISTERED_WARP_SELECTOR",
                          "db 5, 9, 1, JOHTO_REGISTERED_WARP_SELECTOR"]
    _check(errors, checks, "route31_violet_gate_lanes",
           all(row in gate_obj for row in required_gate_rows) and
           "db 6, 4, 2, JOHTO_REGISTERED_WARP_SELECTOR" in route31_obj and
           "db 7, 4, 3, JOHTO_REGISTERED_WARP_SELECTOR" in route31_obj and
           "db 24, 39, 0, JOHTO_REGISTERED_WARP_SELECTOR" in city_obj and
           "db 25, 39, 1, JOHTO_REGISTERED_WARP_SELECTOR" in city_obj,
           "Route31 6/7,4 <-> gate 4/5,9 and Violet 24/25,39 <-> gate 4/5,0")
    _check(errors, checks, "route31_violet_gate_direction",
           "JohtoPilotGateDoorApproachAllowed" in overworld and
           "JohtoPilotGateDoorWarpMatched" in overworld and
           "cp JOHTO_GATE" in overworld and
           "JohtoPilotGateDoorApproachAllowed::" in runtime and
           "JohtoPilotGateDoorWarpMatched::" in runtime and
           "cp PLAYER_DIR_LEFT" in runtime and "cp PLAYER_DIR_RIGHT" in runtime and
           ".gateLeft" in runtime and ".violetEast" in runtime and
           "db $FF" in warp_tiles.split("JohtoGateWarpTileIDs:", 1)[1],
           "exterior directional matched warp, gate edge collision, no STEP_ON carpet")

    _check(errors, checks, "rom0_collision_tables",
           "JohtoPilot_Coll:: INCBIN \"gfx/tilesets/johto.tilecoll\"" in home and
           "JohtoHouse_Coll:: INCBIN \"gfx/tilesets/johto_house.tilecoll\"" in home and
           "ASSERT BANK(JohtoPilot_Coll) == 0" in runtime_assets and
           "ASSERT BANK(JohtoHouse_Coll) == 0" in _read(project, "data/johto_indoor_house.asm"),
           "both live collision lists must remain in ROM0 for unbanked collision readers")
    try:
        outdoor_coll = (project / "gfx/tilesets/johto.tilecoll").read_bytes()
        indoor_coll = (project / "gfx/tilesets/johto_house.tilecoll").read_bytes()
        _check(errors, checks, "collision_list_contents",
               len(outdoor_coll) == 8 and outdoor_coll[-1] == 0xFF and 0x37 in outdoor_coll[:-1] and
               len(indoor_coll) == 4 and indoor_coll[-1] == 0xFF,
               f"outdoor collision list={outdoor_coll.hex()}; indoor list={indoor_coll.hex()}")
    except OSError as exc:
        errors.append(f"collision_list_contents: {exc}")

    # Runtime entrance control flow and departure auto-step are separately
    # checked; neither is inferred from coordinates or graphics alone.
    try:
        collision_entry = overworld.split("CollisionCheckOnLand::", 1)[1].split("\n.collision\n", 1)[0]
        # FIX-277: CollisionCheckOnLand now delegates to ROMX. Verify the
        # actual call and its E=0 pass semantics, then independently verify the
        # exact Cherrygrove/Y10/X25/UP guard *in the delegated function*.
        # Do not require obsolete inlined ROM0 instructions or accept merely
        # a reference to the banked function somewhere in the project.
        banked_land = _read(project, "engine/johto_land_collision_gateway_272.asm")
        cherry_guard = banked_land.split("JohtoOverworldSouthLandDecision::", 1)[1].split(".southMaps", 1)[0] if "JohtoOverworldSouthLandDecision::" in banked_land else ""
        # The branch reference .southMaps also occurs in conditional jumps;
        # grab through the actual local label (not the first branch operand).
        if "JohtoOverworldSouthLandDecision::" in banked_land:
            cherry_guard = banked_land.split("JohtoOverworldSouthLandDecision::", 1)[1].split("\n.southMaps\n", 1)[0]
        gate_entry_ok = re.search(
            r"ld a, \[wCurMap\]\s*cp JOHTO_RUNTIME_MAP_HANDLE\s*jr nz, \.ordinaryGateApproach"
            r"\s*callab JohtoPilotGateDoorApproachAllowed\s*ld a, e\s*and a\s*jp nz, \.noCollision",
            collision_entry) is not None
        land_entry_ok = re.search(
            r"ld a, \[wCurMap\]\s*cp JOHTO_RUNTIME_MAP_HANDLE\s*jr nz, \.nonRoute33Tiles"
            r"\s*callab JohtoOverworldSouthLandDecision\s*ld a, e",
            collision_entry) is not None
        # Strip comments before checking the exact assembly decision path.
        cherry_guard = "\n".join(line.split(";", 1)[0].strip()
                                 for line in cherry_guard.splitlines()
                                 if line.split(";", 1)[0].strip())
        cherry_ok = (all(t in cherry_guard for t in (
            'cp JOHTO_CHERRYGROVE_LOCAL_ID', 'cp PLAYER_DIR_UP',
            'cp 25', 'cp 10', 'cp 29', 'cp 4', '.cherryGuideApproach', 'ld e, 0'))
            and cherry_guard.count('ld e, 0') >= 2)
        _check(errors, checks, "door_approach_collision_guard",
               gate_entry_ok and land_entry_ok and cherry_ok,
               "ROM0 must call registered gate and banked land decisions with E result; "
               "ROMX Cherrygrove exception only allows Johto/Y10/X25/UP")
        warp_loop = overworld.split("CheckWarpsNoCollisionLoop::", 1)[1].split("CheckWarpsCollision::", 1)[0]
        door_code = runtime.split('JohtoPilotGateDoorWarpMatched::',1)[1].split('JohtoPilotGateCollisionExitAllowed::',1)[0]
        center_branch = door_code.split('.cherrygroveGoldDoor',1)[-1]
        _check(errors, checks, "door_step_on_warp_guard",
               all(token in warp_loop for token in (
                   'callab JohtoPilotGateDoorWarpMatched', 'cp 2',
                   '.northGoldStepOnDoor', 'jp WarpFound1',
                   'callba IsPlayerStandingOnDoorTileOrWarpTile')) and
               all(token in door_code for token in (
                   'cp JOHTO_CHERRYGROVE_LOCAL_ID', 'jp z, .cherrygroveGoldDoor',
                   '.cherrygroveGoldDoor', 'cp PLAYER_DIR_UP',
                   'cp 9', 'cp 25', 'cp 3', 'cp 29',
                   '.allowCherry', 'ld e, 2')),
               "registered, precise Cherrygrove doors route via E=2/ WarpFound1 on UP step")
        _check(errors, checks, "indoor_carpet_direction_guard",
               "cp JOHTO_HOUSE" in warp_loop and "jr z,CheckWarpsNoCollisionRetry2" in warp_loop and
               "CheckWarpsCollision::" in overworld,
               "indoor carpets are not STEP_ON warps; DOWN collision uses collision-Warp path")
        enter_map = overworld.split("EnterMap::", 1)[1].split("OverworldLoop::", 1)[0]
        _check(errors, checks, "indoor_arrival_warp_rearm",
               all(token in enter_map for token in ("cp JOHTO_HOUSE", "res 2,[hl]", "callba IsPlayerStandingOnWarp")),
               "entering/saving on the indoor carpet re-arms its standing-Warp state")
        warp_found = overworld.split("WarpFound2::", 1)[1].split("ContinueCheckWarpsNoCollisionLoop::", 1)[0]
        _check(errors, checks, "departure_requests_door_step",
               "set 0,[hl]" in warp_found and "jp EnterMap" in warp_found,
               "WarpFound2 sets the original engine's step-out flag before entering target map")
        movement_body = home.split("RunNPCMovementScript::", 1)[1].split("EndNPCMovementScript::", 1)[0]
        stepout_body = movement.split("PlayerStepOutFromDoor:", 1)[1].split("_EndNPCMovementScript:", 1)[0]
        _check(errors, checks, "departure_auto_step_down",
               "bit 0, [hl]" in movement_body and "jpba PlayerStepOutFromDoor" in movement_body and
               "call IsPlayerStandingOnDoorTile" in stepout_body and "ld a, D_DOWN" in stepout_body and
               "call StartSimulatingJoypadStates" in stepout_body,
               "outdoor door tile $39 reuses RPP PlayerStepOutFromDoor to simulate DOWN once")
        # P6-GATE-004: Independent Gold/old-RPP gate contract, not the
        # incorrect GATE-003 forced-step "static green" assertions.
        gate_arrival = runtime.split("JohtoPilotGateArrivalStep::", 1)[1].split(
            "JohtoPilotGateDoorApproachAllowed::", 1)[0] if "JohtoPilotGateArrivalStep::" in runtime else ""
        gate_exit = runtime.split("JohtoPilotGateExteriorCollisionAllowed::", 1)[1].split(
            "JohtoPilotGateCollisionExitAllowed::", 1)[0] if "JohtoPilotGateExteriorCollisionAllowed::" in runtime else ""
        extra = overworld.split("ExtraWarpCheck::", 1)[1].split("MapEntryAfterBattle::", 1)[0]
        _check(errors, checks, "gate_arrival_none_on_direction_carpet",
               ("callab JohtoPilotGateArrivalStep" in stepout_body and
                stepout_body.index("callab JohtoPilotGateArrivalStep") < stepout_body.index("call IsPlayerStandingOnDoorTile") and
                "cp JOHTO_ROUTE36_RUINS_GATE_LOCAL_ID" in gate_arrival and
                "cp JOHTO_RUINS_OF_ALPH_LOCAL_ID" in gate_arrival and
                "ld e, 0" in gate_arrival and "ld e, D_DOWN" in gate_arrival and
                ".gateTop" in gate_arrival and "cp 5" in gate_arrival and
                "cp JOHTO_GATE\n\tjr z,.armJohtoCarpetArrival" in enter_map and
                "cp JOHTO_UNION_CAVE\n\tjr nz,.noJohtoCarpetArrival" in enter_map and
                "callba IsPlayerStandingOnWarp" in enter_map),
               "North-side Gold DOOR arrives with one DOWN step; all directional carpets stay in place")
        _check(errors, checks, "gate_exterior_collision_only",
               ("jp CheckWarpsNoCollisionRetry2\n.northGoldStepOnDoor" in warp_loop and
                "callab JohtoPilotGateExteriorCollisionAllowed" in extra and
                "scf\n    ret" in extra and
                ".route31" in gate_exit and "cp 4" in gate_exit and
                "cp 6" in gate_exit and "cp 7" in gate_exit and
                "cp 39" in gate_exit and "cp 24" in gate_exit and
                "cp 25" in gate_exit and "cp PLAYER_DIR_LEFT" in gate_exit and
                "cp PLAYER_DIR_RIGHT" in gate_exit),
               "outside paired Gold carpets must arm on step-on, then warp only on exact outward collision")
        _check(errors, checks, "gate_border_preview_pair",
               ("dw JohtoPilotVioletRuntimeBlocks + JOHTO_VIOLET_CITY_WIDTH * 9 + JOHTO_VIOLET_CITY_WIDTH - 3" in route31 and
                "db SOUTH | WEST | EAST" in _section(map_headers, "JohtoPilotVioletRuntimeHeader", "JohtoPilotVioletRuntimeHeaderEnd") and
                "dw JohtoPilotRoute31RuntimeBlocks" in _section(map_headers, "JohtoPilotVioletRuntimeHeader", "JohtoPilotVioletRuntimeHeaderEnd") and
                "db -18" in _section(map_headers, "JohtoPilotVioletRuntimeHeader", "JohtoPilotVioletRuntimeHeaderEnd") and
                "ASSERT JohtoPilotVioletRuntimeHeaderEnd - JohtoPilotVioletRuntimeHeader == 45" in map_headers),
               "Violet/Route31 shared-border preview must use Gold +/-9-block alignment without opening a free seam")
        # Validate tilepal and independent Gold RGB, not just PNG/BLK bytes.
        palette_assign = _read(project, "color/data/map_palette_assignments.asm")
        palette_sets = _read(project, "color/data/map_palette_sets.asm")
        palette_consts = _read(project, "color/data/map_palette_constants.asm")
        palettes = _read(project, "color/data/map_palettes.asm")
        gate_tilepal = _read(project, "color/tilesets/johto_gate.asm")
        _check(errors, checks, "gate_palette_and_gold_colors",
               ("INCLUDE \"color/tilesets/johto_gate.asm\"" in palette_assign and
                "(JOHTO_DARK_CAVE + 1) * $60" in palette_assign and
                "INCLUDE \"color/tilesets/johto_union_cave.asm\"" in palette_assign and
                "JOHTO_GATE_GOLD_GREEN" in palette_sets and
                "JOHTO_GATE_GOLD_BROWN" in palette_sets and
                "(JOHTO_DARK_CAVE + 1) * 8" in palette_sets and
                "const JOHTO_GATE_GOLD_GREEN ; 28" in palette_consts and
                "const JOHTO_GATE_GOLD_BROWN ; 29" in palette_consts and
                "RGB 18,24,9" in palettes and "RGB 15,20,1" in palettes and
                "RGB 26,24,17" in palettes and "RGB 21,17,7" in palettes and
                len(re.findall(r"(?m)^\s*tilepal\s", gate_tilepal)) == 12),
               "dedicated old-RPP 96-tile gate palette assignment and Gold RGB constants must be loaded")
        door_tile_body = _section(doors, "DoorTileIDPointers", "OverworldDoorTileIDs")
        door_tile_list = doors.split("JohtoPilotDoorTileIDs:", 1)[1] if "JohtoPilotDoorTileIDs:" in doors else ""
        _check(errors, checks, "outdoor_door_tile_registration",
               "dbw JOHTO_PILOT,  JohtoPilotDoorTileIDs" in door_tile_body and
               re.search(r"(?m)^\s*db\s+\$39\s*,\s*\$00\s*$", door_tile_list) is not None,
               "the returned outdoor lower-left door tile $39 is recognized by the existing Kanto/RPP door step-out path")
    except (IndexError, ValueError) as exc:
        errors.append(f"door_control_flow: {exc}")
        checks.append({"check": "door_control_flow", "status": "FAIL", "detail": str(exc)})

    reference_result = {"status": "NOT_RUN", "errors": []}
    if reference_root is not None:
        reference_root = Path(reference_root).resolve()
        try:
            current_ref = (project / "maps/johto_pilot/GuideGentsHouse.reference.blk").read_bytes()
            prior_ref_path = reference_root / "maps/JohtoGuideGentsHouse.blk"
            prior_ref = prior_ref_path.read_bytes()
            identical = current_ref == prior_ref
            _check(errors, checks, "rpp_reference_house_layout", identical,
                   f"current GuideGentsHouse.reference.blk vs NPC reference maps/JohtoGuideGentsHouse.blk: exact_match={identical}")
            reference_result = {"status": "PASS" if identical else "FAIL",
                                "path": str(prior_ref_path), "bytes": len(prior_ref), "byte_identical": identical}
        except OSError as exc:
            _check(errors, checks, "rpp_reference_house_layout", False, str(exc))
            reference_result = {"status": "FAIL", "errors": [str(exc)]}
    metrics["layout_sizes"] = layout_metrics
    metrics["source_connection_count"] = len(connection_rows)
    metrics["registered_warp_count"] = len(warp_rows) if "warp_rows" in locals() else 0
    gold_result = None
    if gold_root is not None:
        gold_result = _audit_gold_source(project, Path(gold_root).resolve(), errors, checks)
        # REF-342 handoff hardening: before future cave batches, independently
        # inventory Gold dungeon warp/collision/palette/border semantics. This
        # prevents Union-Cave-specific assumptions from becoming a converter
        # default (Dark Cave aliases cave collision files, Ice Path uses PIT/ICE,
        # PALETTE_DARK needs Flash-aware handling, and borders are not uniform).
        try:
            from johto_dungeon_batch_preflight import inspect as inspect_dungeon_batch
            dungeon = inspect_dungeon_batch(Path(gold_root).resolve())
            _check(errors, checks, 'gold_johto_dungeon_batch_semantics_preflight',
                   dungeon['status'] == 'PASS',
                   'groups=%s errors=%s' % (len(dungeon.get('groups', [])), dungeon.get('errors', [])))
            metrics['dungeon_batch_groups'] = len(dungeon.get('groups', []))
        except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            _check(errors, checks, 'gold_johto_dungeon_batch_semantics_preflight', False, str(exc))
        # FIX-295: Gold WATER registration does NOT establish live Surf.
        # Require both A/item entry paths and the movement/disembark branch
        # for every active JOHTO_PILOT map with a Gold spatial role grid.
        try:
            from johto_live_surf_entry_audit_295 import audit as audit_live_surf_295
            surf_live = audit_live_surf_295(project, Path(gold_root).resolve())
            _check(errors, checks, 'live_gold_water_surf_entry_movement_shore_295',
                   surf_live['status'] == 'PASS_STATIC_ONLY',
                   'maps=%s errors=%s' %
                   (surf_live.get('role_backed_pilot_water_maps'), surf_live.get('errors')))
        except (OSError, ValueError, KeyError, IndexError) as exc:
            _check(errors, checks, 'live_gold_water_surf_entry_movement_shore_295', False, str(exc))
        # MAP-294: block release when an ACTIVE Gold map's Surf/Cut/ledge
        # implementation is missing. Previously this was only run by separate
        # environment-dependent tests and the main audit could falsely pass.
        try:
            from johto_field_move_coverage_audit import audit as audit_all_active_field_moves
            fields = audit_all_active_field_moves(project, Path(gold_root).resolve())
            _check(errors, checks, 'all_active_gold_surf_cut_and_hops_294',
                   fields['status'] == 'PASS',
                   'active=%s totals=%s errors=%s' %
                   (len(fields.get('rows',[])),fields.get('totals'),fields.get('errors',[])))
        except (OSError, ValueError, KeyError) as exc:
            _check(errors, checks, 'all_active_gold_surf_cut_and_hops_294', False, str(exc))
    # TOOL-296 is unconditional: source-only builds and ordinary CI must
    # reject *new active maps* or unknown WATER before Gold-only audits run.
    # A Gold root, when supplied, adds independent source-coordinate checks.
    try:
        from johto_surf_build_gate_296 import audit as audit_surf_build_296
        surf_gate = audit_surf_build_296(project, Path(gold_root).resolve() if gold_root else None)
        _check(errors, checks, 'all_active_surf_build_gate_296',
               surf_gate['status'] == 'PASS_STATIC_ONLY',
               'active=%s water=%s errors=%s' %
               (surf_gate.get('active_maps'),surf_gate.get('water_maps'),surf_gate.get('errors')))
    except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        _check(errors, checks, 'all_active_surf_build_gate_296', False, str(exc))
    # MAP-299 mature-reference gate is part of the full reference-backed review.
    # Ordinary source-only CI still runs the structural/Surf checks above and does
    # not pretend it can prove byte identity to an unavailable external reference.
    if (project/'data/johto_west_sea_runtime_299.asm').is_file() and gold_root and reference_root:
        try:
            from johto_west_sea_runtime_gate_299 import audit as audit_west_sea_299
            west299 = audit_west_sea_299(project, Path(gold_root).resolve(),
                                         Path(reference_root).resolve(), run_fault_tests=False)
            _check(errors, checks, 'west_sea_runtime_299_reference_contract',
                   west299['status'] == 'PASS_STATIC_ONLY',
                   'Route40/Route41/Cianwood errors=%s' % west299.get('errors', []))
        except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            _check(errors, checks, 'west_sea_runtime_299_reference_contract', False, str(exc))
    if (project/'data/johto_east_runtime_300.asm').is_file() and gold_root:
        # The MAP-300 gate needs the historical stage-77 reference.  When the
        # caller supplied the final mature project, fall back to structural/Gold
        # checks here; the dedicated gate is run explicitly in delivery review.
        _check(errors, checks, 'east_runtime_300_present',
               'SECTION "Johto East Runtime 300", ROMX, BANK[$53]' in _read(project,'main.asm'),
               'east runtime must stay isolated in Bank $53')
    status = "PASS_STATIC_ONLY" if not errors else "FAIL"
    return {
        "schema": "johto-pilot-migration-audit-v1",
        "project": str(project),
        "gold_root": str(Path(gold_root).resolve()) if gold_root else None,
        "status": status,
        "errors": errors,
        "checks": checks,
        "metrics": metrics,
        "warnings": rom0_report.get("warnings", []),
        "gold_reference": gold_result,
        "rpp_reference": reference_result,
        "runtime_verified": False,
        "rom_built": False,
        "phone_accepted": False,
        "warning": "Static source checks only. This report never means ROM build, MAP space validation, or phone/gameplay acceptance passed.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--gold-root", type=Path, default=None,
                        help="optional user-provided pret/MUS Gold source tree")
    parser.add_argument("--gold-profile", choices=PROFILES, default="auto")
    parser.add_argument("--reference-root", type=Path, default=None,
                        help="optional NPC-5.62.243 RPP reference source tree")
    parser.add_argument("--json-out", type=Path, default=None)
    parser.add_argument("--town-map-only", action="store_true", help="run current Town Map table and legend contracts without historical migration checks")
    args = parser.parse_args()
    if args.town_map_only:
        errors, checks = [], []
        audit_town_map_tables(args.project, errors, checks)
        report = {"status": "FAIL" if errors else "PASS_STATIC_ONLY", "errors": errors, "checks": checks}
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return int(bool(errors))
    report = audit_project(args.project, args.gold_root, args.reference_root, args.gold_profile)
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(payload + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "errors": report["errors"],
                      "warnings": report.get("warnings", []),
                      "check_count": len(report["checks"]),
                      "passed": sum(x["status"] == "PASS" for x in report["checks"]),
                      "failed": sum(x["status"] == "FAIL" for x in report["checks"]),
                      "gold_reference": report["gold_reference"] and report["gold_reference"]["status"]},
                     ensure_ascii=False, indent=2))
    return 0 if report["status"] == "PASS_STATIC_ONLY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
