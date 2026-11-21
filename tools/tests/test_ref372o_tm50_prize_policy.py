#!/usr/bin/env python3
"""REF-372: restore TM50 Substitute as Celadon Game Corner third prize.

Run: python tools/tests/test_ref372o_tm50_prize_policy.py --root . --faults
Optional upstream: --red-root /path/to/pokered-master
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re
from ref372_policy_version import require_version

ROOT = Path(__file__).resolve().parents[2]


def audit(root: Path, red_root: Path | None = None, overrides: dict[str, str] | None = None):
    def source(rel: str) -> str:
        return (overrides or {}).get(rel, (root / rel).read_text())

    require_version(root, 'O')
    entries = source('data/prizes.asm')
    tm_part = entries.split('PrizeMenuTMsEntries:', 1)[1].split('PrizeMenuTMsCost:', 1)[0]
    price_part = entries.split('PrizeMenuTMsCost:', 1)[1]
    tm_items = re.findall(r'(?m)^\s*db\s+(TM_\d+)\s*$', tm_part)
    prices = [int(x) for x in re.findall(r'(?m)^\s*coins\s+(\d+)\s*$', price_part)]
    assert tm_items == ['TM_13', 'TM_24', 'TM_50'], ('prize item order', tm_items)
    assert prices == [3300, 3300, 7700], ('prize costs', prices)
    assert 'db TM_37' not in tm_part, 'TM37 should be replaced only in Game Corner'
    assert source('data/mart_inventories.asm').count('CeladonMart2Clerk2Text::') == 1
    mart = source('data/mart_inventories.asm').split('CeladonMart2Clerk2Text::', 1)[1].split('; Celadon Dept. Store 4F', 1)[0]
    assert re.search(r'\bTM_37\b', mart), 'TM37 Flamethrower must remain purchasable at Celadon Dept Store 2F'
    menu = source('engine/menu/prize_menu.asm')
    assert 'cp 3 ; "NO,THANKS" choice' in menu
    assert 'ld bc,6' in menu, '3 prices x 2 bytes contract'
    assert all(f'ld a,[wPrize{n}]' in menu for n in range(1, 4))
    assert 'ld a,[wPrize4]' not in menu
    slots = re.findall(r'(?m)^\s*db\s+([A-Z_0-9]+)\s*;', source('data/tms.asm'))
    assert len(slots) == 55 and slots[49] == 'SUBSTITUTE' and slots[54] == 'FLASH'
    assert 'ld a, HM_05 ;' in source('scripts/Route2Gate.asm')
    if red_root:
        red = (red_root / 'data/events/prizes.asm').read_text()
        rp = red.split('PrizeMenuTMsEntries:', 1)[1].split('PrizeMenuTMsCost:', 1)[0]
        rc = red.split('PrizeMenuTMsCost:', 1)[1]
        assert re.findall(r'(?m)^\s*db\s+(TM_[A-Z_]+)', rp) == ['TM_DRAGON_RAGE', 'TM_HYPER_BEAM', 'TM_SUBSTITUTE']
        assert [int(x) for x in re.findall(r'(?m)^\s*bcd2\s+(\d+)', rc)] == [3300, 5500, 7700]
    print('PASS REF-372: Game Corner TM13/TM24/TM50 at 3300/3300/7700, Dept Store TM37 retained; HM05 Flash unchanged')


def fault_injections(root: Path):
    changes = [
        ('wrong third prize', 'data/prizes.asm', '\tdb TM_50\n', '\tdb TM_37\n'),
        ('wrong third price', 'data/prizes.asm', '\tcoins 7700\n', '\tcoins 3300\n'),
        ('first prize changed', 'data/prizes.asm', '\tdb TM_13\n', '\tdb TM_23\n'),
        ('second prize changed', 'data/prizes.asm', '\tdb TM_24\n', '\tdb TM_15\n'),
        ('first price changed', 'data/prizes.asm', '\tcoins 3300\n', '\tcoins 5500\n'),
        ('store Flamethrower removed', 'data/mart_inventories.asm', 'TM_07, TM_37, TM_01', 'TM_07, TM_38, TM_01'),
        ('TM50 replaced Flash', 'data/tms.asm', 'db SUBSTITUTE   ; TM50', 'db FLASH        ; TM50'),
        ('HM05 replaced Dive', 'data/tms.asm', 'db FLASH        ; HM05', 'db DIVE         ; HM05'),
        ('Aide gives TM50', 'scripts/Route2Gate.asm', 'ld a, HM_05 ;', 'ld a, TM_50 ;'),
    ]
    for label, path, old, new in changes:
        source=(root/path).read_text()
        assert source.count(old)>=1, ('unavailable test anchor', label, old)
        try:
            audit(root,overrides={path:source.replace(old,new,1)})
        except AssertionError: continue
        raise AssertionError('Failure was not detected: '+label)
    print('PASS REF-372 fault injections',len(changes))


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--red-root',type=Path)
    parser.add_argument('--faults',action='store_true')
    args=parser.parse_args()
    audit(args.root,args.red_root)
    if args.faults: fault_injections(args.root)
