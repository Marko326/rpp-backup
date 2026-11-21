#!/usr/bin/env python3
"""REF-372 HM05 Flash / TM50 Substitute policy (new-game layout only).

Run: python tools/tests/test_ref372n_hm05_tm50_policy.py
     python tools/tests/test_ref372n_hm05_tm50_policy.py --faults

Red TM50 / HM05 is authoritative for the initial 151 species. For later
species, Gold HM05 FLASH is explicit eligibility, plus unilateral forward
evolution inheritance. Red TM50 SUBSTITUTE is inherited forward only;
Gold TM50 is a different move and must not be copied as Substitute.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re
from ref372_policy_version import version_at_least, current_dev_label

ROOT = Path(__file__).resolve().parents[2]
FLASH_RED = set('''ABRA ALAKAZAM CHANSEY CLEFABLE CLEFAIRY DROWZEE ELECTABUZZ ELECTRODE HYPNO JIGGLYPUFF JOLTEON KADABRA MAGNEMITE MAGNETON MEW MEWTWO MR_MIME PIKACHU PORYGON RAICHU SLOWBRO SLOWPOKE STARMIE STARYU VOLTORB WIGGLYTUFF ZAPDOS'''.split())
SUBSTITUTE_RED_EXCLUDED = set('CATERPIE DITTO KAKUNA MAGIKARP METAPOD WEEDLE'.split())
GOLD_NEW_FLASH = set('''BELLOSSOM BLISSEY CHINCHOU CLEFFA ELEKID ESPEON HO_OH IGGLYBUFF LANTURN MISDREAVUS PICHU PORYGON2 SLOWKING TOGEPI TOGETIC UMBREON'''.split())


def read(root: Path, rel: str, overrides: dict[str,str] | None):
    if overrides and rel in overrides:
        return overrides[rel]
    return (root / rel).read_text()


def expected(root: Path, overrides: dict[str,str] | None = None):
    s = read(root, 'data/pokedex_order.asm', overrides)
    mons = re.findall(r'(?m)^\s*pokedex_order_override\s+([A-Z0-9_]+),',s)
    assert len(mons)==208 and len(set(mons))==208
    red = set(mons[:151]); added=set(mons[151:])
    assert len(FLASH_RED)==27 and len(SUBSTITUTE_RED_EXCLUDED)==6 and len(GOLD_NEW_FLASH)==16
    assert FLASH_RED <= red and SUBSTITUTE_RED_EXCLUDED <= red and GOLD_NEW_FLASH <= added
    blocks = re.findall(r'(?ms)^Mon(\d+)_EvosMoves:\s*\n(.*?)(?=^Mon\d+_EvosMoves:|\Z)',read(root,'data/evos_moves.asm',overrides))
    assert len(blocks)==208
    edges=set(); declarations=0
    for i,(n,body) in enumerate(blocks):
        assert int(n)==i+1
        for line in body.split(';Learnset')[0].splitlines():
            if 'EV_' not in line:continue
            m=re.search(r'EV_\w+\s*,.*?,\s*([A-Z_0-9]+)(?:\s*;.*)?$',line)
            assert m and m[1] in mons,(n,line)
            edges.add((mons[i],m[1]));declarations+=1
    assert declarations==121 and len(edges)==114
    def close(initial):
        group=set(initial)
        while True:
            delta={b for a,b in edges if a in group and b not in group}
            if not delta: return group
            group |= delta
    flash=close(FLASH_RED | GOLD_NEW_FLASH)
    substitute=close(red-SUBSTITUTE_RED_EXCLUDED)
    assert len(flash)==48 and len(substitute)==166
    assert flash & red==FLASH_RED and substitute & red==red-SUBSTITUTE_RED_EXCLUDED
    return mons, flash, substitute, edges


def audit(root: Path, overrides: dict[str,str] | None = None):
    mons, flash,substitute, edges=expected(root, overrides)
    files={re.sub(r"[^a-z0-9]", "", p.stem.lower()):p.name for p in (root/"data/baseStats").glob("*.asm")}
    flags={}
    for sp in mons:
        stem=sp.lower().replace('_','')
        assert stem in files, sp
        path=f'data/baseStats/{files[stem]}'
        s=read(root,path,overrides)
        lines=[l for l in s.splitlines() if l.lstrip().startswith('tmlearn ')]
        assert len(lines)==7,(sp,len(lines))
        last=set(map(int,re.findall(r'\b\d+\b',lines[-1].split(';')[0])))-{0}
        assert all(49 <= x <= 56 for x in last),sp
        flags[sp]=(50 in last,55 in last)
        assert (50 in last)==(sp in substitute),f'TM50 Substitute violation: {sp}'
        assert (55 in last)==(sp in flash),f'HM05 Flash violation: {sp}'
    assert sum(a for a,b in flags.values())==166
    assert sum(b for a,b in flags.values())==48
    for a,b in edges:
        assert not flags[a][0] or flags[b][0],f'TM50 forward inheritance lost: {a} -> {b}'
        assert not flags[a][1] or flags[b][1],f'HM05 forward inheritance lost: {a} -> {b}'
    tms=[m.group(1) for m in re.finditer(r'(?m)^\s*db\s+([A-Z_0-9]+)\s*;',read(root,'data/tms.asm',overrides))]
    assert len(tms)==55 and tms[49]=='SUBSTITUTE' and tms[54]=='FLASH',('TM mapping',tms[49],tms[54])
    aide=read(root,'scripts/Route2Gate.asm',overrides)
    assert 'ld a, HM_05 ;' in aide
    assert 'ld a, TM_50 ;' not in aide
    assert 'CheckEvent EVENT_GOT_HM05' in aide and 'SetEvent EVENT_GOT_HM05' in aide
    assert 'The HM Flash' in read(root,'text/maps/Route2Gate.asm',overrides)
    assert 'Get a Flash HM' in read(root,'text/maps/OaksLab.asm',overrides)
    # HM deletion guard must include FLASH rather than former DIVE.
    bills=read(root,'engine/menu/bills_pc.asm',overrides)
    hms=bills.split('HMMoveArray:',1)[1].split('DisplayDepositWithdrawMenu:',1)[0]
    assert '\tdb FLASH\n' in hms and '\tdb DIVE\n' not in hms
    # This PC/Daycare protection does NOT prohibit replacement via learn_move.asm.
    assert 'callab KnowsHMMove' in read(root,'scripts/Daycarem.asm',overrides)
    learner=read(root,'engine/learn_move.asm',overrides)
    assert 'HM moves are no longer protected from replacement' in learner
    assert version_at_least(root,'N')
    assert len(re.findall(r'(?m)^\s*db\s+"REF-372(?:[N-Z])?@"', read(root,'data/game_version.asm',overrides))) == 1
    print('PASS REF-372: TM50 Substitute 166/208 (Red 145), HM05 Flash 48/208 (Red 27); route aide and field/HM protections')


def faults(root:Path):
    mutations={
       'TM50 wrong move':('data/tms.asm', 'db SUBSTITUTE   ; TM50','db FLASH        ; TM50'),
       'HM05 wrong move':('data/tms.asm', 'db FLASH        ; HM05','db DIVE         ; HM05'),
       'aide still gives TM50':('scripts/Route2Gate.asm','ld a, HM_05 ;','ld a, TM_50 ;'),
       'wrong flash reward description':('text/maps/Route2Gate.asm','The HM Flash','The TM Flash'),
       'wrong Oaks text':('text/maps/OaksLab.asm','Get a Flash HM','Get a Flash TM'),
       'Mew loses Substitute':('data/baseStats/mew.asm','49,50,51,52,53,54,55,56','49,51,52,53,54,55,56'),
       'Pikachu loses Flash':('data/baseStats/pikachu.asm','50,54,55','50,54'),
       'Ditto incorrectly learns Substitute':('data/baseStats/ditto.asm','tmlearn 0\ndb BANK(DittoPicFront)','tmlearn 50\ndb BANK(DittoPicFront)'),
       'Chinchou loses Gold Flash':('data/baseStats/chinchou.asm','49,53,55','49,53'),
       'HM deletion guard still Dive':('engine/menu/bills_pc.asm','db FLASH\n\tdb -1','db DIVE\n\tdb -1'),
       'wrong version':('data/game_version.asm',current_dev_label(root),'REF-372M@'),
    }
    passed=0
    for label,(p,old,new) in mutations.items():
        s=(root/p).read_text()
        if old not in s:
            print('SKIP faulty test anchor',label,p,old)
            continue
        bad=s.replace(old,new,1)
        try: audit(root,{p:bad})
        except AssertionError:passed+=1
        else:raise AssertionError(f'Fault went undetected: {label}')
    assert passed==len(mutations),(passed,len(mutations))
    print('PASS negative fault injections',passed)

if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--faults',action='store_true')
    a=ap.parse_args()
    assert version_at_least(a.root,'N')
    audit(a.root)
    if a.faults:faults(a.root)
