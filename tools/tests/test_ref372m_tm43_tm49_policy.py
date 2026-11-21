#!/usr/bin/env python3
"""REF-372: restore Mew's Red TM43/49 historical access via level-up.

TM43 Dark Pulse/TM49 Dazzling Gleam remain unchanged.  The Red TM learner
lists are used as historical evidence, *not* an instruction to bulk convert
machine access into level-up acquisition.
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import evolution_edges
from test_ref372i_tm20_tm23_policy import learnsets
from test_ref372l_mew_rare_moves_policy import (
    RED_SKY, RED_TRI, SKY_CURRENT, TRI_CURRENT, levels,
)
from ref372_policy_version import require_version

NEW_LINES = (
    '\tlevel_move 65,SKY_ATTACK ; REF-372: Mew Red TM43 historical access; local level-up adaptation\n',
    '\tlevel_move 75,TRI_ATTACK ; REF-372: Mew Red TM49 historical access; local level-up adaptation\n',
)
EXPECTED_SKY = SKY_CURRENT | {'MEW'}
EXPECTED_TRI = TRI_CURRENT | {'MEW'}


def red_original(red_root: Path, pokemon: list[str], move: str) -> set[str]:
    files = {re.sub('[^A-Z0-9]', '', p.stem.upper()): p
             for p in (red_root/'data/pokemon/base_stats').glob('*.asm')}
    answer = set()
    for name in pokemon[:151]:
        p = files.get(re.sub('[^A-Z0-9]', '', name))
        assert p, ('missing original Red file', name)
        block = re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)', p.read_text())
        assert block, name
        if re.search(r'\b'+move+r'\b', block.group(1)):
            answer.add(name)
    return answer


def audit(root: Path=ROOT, red_root: Path|None=None,
          gold_root: Path|None=None, baseline_root: Path|None=None):
    names, rows = learnsets(root)
    assert len(names)==208
    require_version(root, 'M')
    sky = levels(rows, 'SKY_ATTACK')
    tri = levels(rows, 'TRI_ATTACK')
    assert set(sky)==EXPECTED_SKY, ('Sky Attack learners changed', set(sky)^EXPECTED_SKY)
    assert set(tri)==EXPECTED_TRI, ('Tri Attack learners changed', set(tri)^EXPECTED_TRI)
    assert (sky['MEW'],tri['MEW'])==(65,75),'Mew historical moves wrong levels'
    assert all(sum(m=='SKY_ATTACK' for _,m in items)<=1 for items in rows.values())
    # Existing Tri Attack data may contain duplicate rows; don't silently rewrite them here.
    assert sum(m=='TRI_ATTACK' for _,m in rows['MEW'])==1
    assert len(rows['MEW'])+2<=32,'Mew reminder/level-up capacity exceeded'
    edges = evolution_edges(root, names)
    assert len(edges)==114
    for move,available in [('SKY_ATTACK', sky), ('TRI_ATTACK',tri)]:
        broken=[(a,b) for a,b in edges if a in available and b not in available]
        assert not broken,(move,'forward evolution lost',broken)
    slots = re.findall(r'(?m)^\s*db\s+([A-Z0-9_]+)', (root/'data/tms.asm').read_text())
    assert len(slots)==55
    assert (slots[42],slots[48])==('DARK_PULSE','DAZZLINGLEAM'), 'TM43/49 machine replaced'
    source=(root/'data/moves.asm').read_text()
    for m in ('SKY_ATTACK','TRI_ATTACK'):
        assert re.search(rf'(?m)^\s*move\s+{m},', source),'move identity missing: '+m
    if red_root:
        assert red_original(red_root,names,'SKY_ATTACK')==RED_SKY, 'Red TM43 historical list changed'
        assert red_original(red_root,names,'TRI_ATTACK')==RED_TRI, 'Red TM49 historical list changed'
        assert 'MEW' in RED_SKY and 'MEW' in RED_TRI
    if gold_root:
        src=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
        blocks=dict(re.findall(r'(?ms)^(\w+)EvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',src))
        assert not re.search(r'(?m)^\s*db\s+\d+,\s*(SKY_ATTACK|TRI_ATTACK)\b',blocks['Mew']),'Mew learning levels are local, not native Gold'
        for s in ['Doduo','Dodrio','Porygon','Porygon2']:
            assert re.search(r'(?m)^\s*db\s+\d+,\s*TRI_ATTACK\b',blocks[s]), ('Gold Tri Attack level-up',s)
        assert re.search(r'(?m)^\s*db\s+\d+,\s*SKY_ATTACK\b',blocks['Moltres'])
    if baseline_root:
        old=(baseline_root/'data/evos_moves.asm').read_text()
        now=(root/'data/evos_moves.asm').read_text()
        for line in NEW_LINES:
            assert now.count(line)==1,('missing or duplicated approved insertion',line)
            now=now.replace(line,'',1)
        assert now==old,'unexpected other move change'
        old_v=(baseline_root/'data/game_version.asm').read_text()
        new_v=(root/'data/game_version.asm').read_text()
        assert old_v.count('db "REF-372L@"')==1
        assert new_v==old_v.replace('db "REF-372L@"','db "REF-372M@"',1),'version drift'
        for rel in ('data/tms.asm','data/moves.asm','engine/menu/start_sub_menus.asm'):
            assert (root/rel).read_bytes()==(baseline_root/rel).read_bytes(),('runtime drift',rel)
        old_files={p.name:p for p in (baseline_root/'data/baseStats').glob('*.asm')}
        new_files={p.name:p for p in (root/'data/baseStats').glob('*.asm')}
        assert old_files.keys()==new_files.keys()
        for name in old_files:
            assert old_files[name].read_bytes()==new_files[name].read_bytes(),('TM learnability changed',name)
    print('PASS REF-372: TM43/49 unchanged, Sky Attack 6/Tri Attack 14 level-up learners, Mew Lv65/75, 114 evolution edges, 32-row capacity, historical Red/Gold sourcing')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--red-root',type=Path)
    p.add_argument('--gold-root',type=Path)
    p.add_argument('--baseline-root',type=Path)
    args=p.parse_args()
    audit(args.root,args.red_root,args.gold_root,args.baseline_root)
