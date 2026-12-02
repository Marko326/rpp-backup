"""REF-383L: Gold/Crystal native static map icon and browse anchor contract."""
from pathlib import Path
import hashlib
import os
import re
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
TILEMAP = 'gfx/tilemaps/johto_map.kmp'
# Exactly two original tile cells change. All other bytes must match REF-383G.
ORIGINAL_SHA = '2a0340f37b718b2987eda8e149aee544cfff5521e58eb8a86508d757a619c12f'
OLD, NEW = 8*20+18, 2*20+18


def anchors():
    s = (ROOT/'engine/johto_pilot_town_map_browse.asm').read_text()
    return [(int(y), int(x)) for y,x in re.findall(
        r'^\s*db\s+(\d+),\s*(\d+)[^\n]*\n\s*dw\s+\w+',
        s.split('JohtoBrowseEntries:',1)[1].split('JohtoBrowseEntriesEnd:',1)[0], re.M)]


def check_art(b, points):
    assert len(b) == 360 and len(points) == 51
    assert points[44] == (36,156)
    y,x = points[44]
    assert ((y-16)//8)*20+(x-8)//8 == NEW
    assert b[NEW] == 0x0d and b[OLD] == 0x14
    old = bytearray(b)
    old[NEW], old[OLD] = 0x14, 0x0d
    assert hashlib.sha256(old).hexdigest() == ORIGINAL_SHA
    assert points[45] == (60,156) and points[45][0] == points[39][0]
    assert points[44][1] == 156 and points[44][0] < points[40][0] and points[44][1] > points[40][1]
    assert all(points[i][1] == 156 for i in (44,45,46,47,48,50))
    assert [points[i][0] for i in range(45,51)] == [60,72,84,100,108,116]
    assert points[50] == (points[0][0], points[0][1]+8)
    assert points[49] == (points[0][0]-8, (points[0][1]+points[50][1])//2)
    assert len(set(points)) == len(points)


def test_native_art_and_unchanged_remainder():
    check_art((ROOT/TILEMAP).read_bytes(), anchors())
    assert hashlib.sha256((ROOT/'gfx/town_map_johto.png').read_bytes()).hexdigest() == '7b12995d0f4c7957b002137ed40a61cc0cb6be725715ff462ff0b4697e4b7728'


def test_reject_stale_silver_marker_and_extra_art():
    b = bytearray((ROOT/TILEMAP).read_bytes()); pts = anchors()
    for cell,bad in [(NEW,0x14),(OLD,0x0d),(4*20+18,0x0c),(6*20+18,0x1a),(9*20+18,0x0c),(11*20+18,0x0c)]:
        wrong = b.copy(); wrong[cell] = bad
        with pytest.raises(AssertionError): check_art(wrong,pts)
    wrong = pts.copy(); wrong[44] = (84,156)
    with pytest.raises(AssertionError): check_art(b,wrong)
    wrong = pts.copy(); wrong[44] = (36,148)
    with pytest.raises(AssertionError): check_art(b,wrong)
    wrong = pts.copy(); wrong[45] = (76,156)
    with pytest.raises(AssertionError): check_art(b,wrong)
    wrong = pts.copy(); wrong[50] = (100,156)
    with pytest.raises(AssertionError): check_art(b,wrong)
    wrong = pts.copy(); wrong[49] = (108,156)
    with pytest.raises(AssertionError): check_art(b,wrong)


def test_reference_icon_types():
    ref = os.environ.get('RPP_MAP_REFERENCE_ROOT')
    gold = os.environ.get('GOLD_SOURCE_ROOT')
    if not ref and not gold: pytest.skip('independent Gold/Crystal source unavailable')
    roots = [Path(ref)/e for e in ('gold','crystal')] if ref else [Path(gold)]
    for root in roots:
        j = (root/'gfx/pokegear/johto.bin').read_bytes()
        k = (root/'gfx/pokegear/kanto.bin').read_bytes()
        assert j[8*20+18] == 0x0d # Silver Cave
        for x,y,tile in [(28,36,0x0c),(28,44,0x1a),(28,52,0x0c),
                         (28,92,0x1a),(20,100,0x1a),(12,100,0x0c)]:
            assert k[(y//8)*20+x//8] == tile
        refimg = Image.open(root/'gfx/pokegear/town_map.png').convert('L')
        img = Image.open(ROOT/'gfx/town_map_johto.png').convert('L')
        for tile in (0x0c,0x0d,0x1a):
            x,y = tile%16*8,tile//16*8
            assert img.crop((x,y,x+8,y+8)).tobytes() == refimg.crop((x,y,x+8,y+8)).tobytes()
