"""REF-371 merged CLEAN: Gold Union Cave B1F Strength boulder, no items.

Run in isolation. This is a static/source check, not ROM or device validation.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
CAVE = ROOT / 'data/johto_union_cave_runtime.asm'


def b1f_objects():
    text = CAVE.read_text()
    return text.split('JohtoUnionCaveB1FRuntimeObjects::', 1)[1].split('JohtoUnionCaveB2FRuntimeBlocks::', 1)[0]


def test_union_cave_b1f_has_exact_gold_strength_stone():
    obj = b1f_objects()
    assert re.search(r'(?m)^\s*db 1\s*; Gold Union Cave B1F', obj)
    assert re.findall(r'(?m)^\s*object\s+SPRITE_BOULDER,', obj) == ['    object SPRITE_BOULDER,']
    assert 'object SPRITE_BOULDER, 7, 10, STAY, BOULDER_MOVEMENT_BYTE_2, $1' in obj
    assert not re.search(r'object\s+SPRITE_BALL', obj)


def test_union_cave_stairs_and_ruins_warps_untouched():
    obj = b1f_objects()
    assert 'db 5 ; Ruins ordinal0/1' in obj
    rows = re.findall(r'(?m)^\s*db\s+(\d+),\s*(\d+),\s*(\d+),\s*JOHTO_REGISTERED_WARP_SELECTOR', obj)
    assert rows == [('3', '3', '3'), ('11', '3', '4'), ('19', '7', '2'), ('33', '3', '3'), ('31', '17', '0')]


def test_uses_existing_rpp_strength_engine():
    source = (ROOT / 'engine/overworld/push_boulder.asm').read_text()
    assert 'cp BOULDER_MOVEMENT_BYTE_2' in source
    assert 'predef CheckForCollisionWhenPushingBoulder' in source
    assert 'callab BeginJohtoGoldStrengthDust369L' in source
    handler = (ROOT / 'engine/overworld/field_moves.asm').read_text()
    assert 'HandleBoulderInteraction::' in handler
    assert 'cp BOULDER_MOVEMENT_BYTE_2' in handler
