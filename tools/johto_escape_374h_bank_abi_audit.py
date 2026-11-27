#!/usr/bin/env python3
"""REF-374H: verify the ROMX farcall input ABI that broke ESCAPE-01 on device.

Only source/structural checks: this is NOT a CPU emulator or a ROM build.
"""
from __future__ import annotations
from pathlib import Path
import argparse
import re

SOURCES = {
    'JOHTO_ILEX_AZALEA_GATE_LOCAL_ID': 'JOHTO_ILEX_FOREST_LOCAL_ID',
    'JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID': 'JOHTO_ILEX_FOREST_LOCAL_ID',
    'JOHTO_ROUTE_32_LOCAL_ID': 'JOHTO_UNION_CAVE_1F_LOCAL_ID',
    'JOHTO_ROUTE_33_LOCAL_ID': 'JOHTO_UNION_CAVE_1F_LOCAL_ID',
    'JOHTO_RUINS_OF_ALPH_LOCAL_ID': 'JOHTO_UNION_CAVE_B1F_LOCAL_ID',
    'JOHTO_AZALEA_TOWN_LOCAL_ID': 'JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID',
    'JOHTO_ECRUTEAK_CITY_LOCAL_ID': 'JOHTO_BURNED_TOWER_1F_LOCAL_ID',
}

def audit(root: Path) -> list[str]:
    get = lambda name: (root / name).read_text()
    errors=[]
    test=lambda cond,why: errors.append(why) if not cond else None
    runner=get('engine/johto_pilot_runtime.asm')
    helper=get('engine/johto_escape_374g.asm')
    macros=get('macros/asm_macros.asm')
    bankswitch=get('home.asm')
    item=get('engine/items/items.asm')
    version=get('data/game_version.asm')
    test(any(f'db "{v}"' in version for v in ('REF-374H@', 'REF-374I@', 'REF-374J@', 'REF-374L@', 'REF-374M@', 'REF-374N@', 'REF-374O@', 'REF-374P@', 'REF-374U@', 'REF-374V@', 'REF-374W@', 'REF-374X@', 'REF-374Y@', 'REF-374Z@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376E@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')), 'incorrect current development version')
    # Show the old regression *must* be caught: the shared farcall trampoline
    # destroys BC when it stores its own return address. DE survives.
    macro = macros.split('callab: MACRO',1)[-1].split('ENDM',1)[0]
    trampoline = re.split(r'(?m)^Bankswitch::\s*$', bankswitch, maxsplit=1)[-1].split('; displays yes/no choice',1)[0]
    test('ld b, BANK(' + chr(92) + '1)' in macro and re.search(r'(?m)^\s*rst \$18(?:\s|$)',macro) is not None, 'callab implementation changed')
    test('ld bc,.Return' in trampoline and 'jp hl' in trampoline, 'farcall BC-clobber contract changed')
    test(not re.search(r'(?m)^\s*(?:ld|pop|inc|dec|add|adc|sbc|sub|xor|or|and|swap|sla|sra|srl|rr|rl|rrc|rlc)\s+d(?:\s|,)',trampoline), 'farcall is no longer DE-safe')
    call = runner.split('.toJohto\n',1)[-1].split('; PAL241:',1)[0]
    pattern=r'push hl\s+push bc\s+push de\s+ld d, c\s+ld e, \[hl\]\s+callab JohtoEscapeRememberOutdoorSource374G\s+pop de\s+pop bc\s+pop hl'
    test(re.search(pattern,call) is not None, 'wrong source/target register ABI or unbalanced DE/BC/HL saves')
    func=helper.split('JohtoEscapeRememberOutdoorSource374G::',1)[-1].split('JohtoEscapeIsTarget374G::',1)[0]
    test('In: D=stable source ID, E=stable destination ID' in helper, 'source-register contract documentation missing')
    test(func.count('ld a, d') == 6 and 'ld a, c' not in func, 'source resolver reads the Bankswitch-clobbered C')
    test('ld a, e' in func, 'destination is no longer read from preserved E')
    test('callab JohtoEscapeAllowed374G' in item and 'ItemUseEscapeRope:' in item and
         'call CanUseEscapeRope' in item, 'Escape Rope and Dig no longer share gate')
    for source, dest in SOURCES.items():
        test(f'cp {source}' in func and f'cp {dest}' in func, f'missing registered source pair: {source}')
    # no duplicate global map ID table, only explicit entrance-source matching.
    return errors

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root', type=Path, default=Path('.'))
    args=p.parse_args()
    errors=audit(args.root)
    for err in errors: print('FAIL',err)
    if errors: raise SystemExit(1)
    print('PASS REF-374H: Bankswitch clobbers BC; saved D/E entrance ID, restore DE/BC/HL; 7 source groups; shared Dig/Rope gate')
