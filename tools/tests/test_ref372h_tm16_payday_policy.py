#!/usr/bin/env python3
"""REF-372: keep TM02 Dragon Claw and TM16 Iron Tail; fix Persian Pay Day level-up."""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import load_species, evolution_edges
from test_ref372g_tm01_megapunch_policy import tm_layout
from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
EXPECTED={'MEOWTH':30,'PERSIAN':30,'ZIGZAGOON':19,'LINOONE':19}

def learning(root):
    species=load_species(root)
    source=(root/'data/evos_moves.asm').read_text()
    blocks=re.findall(r'(?m)^Mon(\d{3})_EvosMoves:\s*\n(.*?)(?=^Mon\d{3}_EvosMoves:|\Z)',source,re.S)
    assert len(species)==len(blocks)==208
    found={}
    for i,(index,body) in enumerate(blocks):
        assert int(index)==i+1
        matches=[(int(a),b) for a,b in re.findall(r'(?m)^\s*level_move\s+(\d+),([A-Z0-9_]+)',body)]
        assert [a for a,b in matches]==sorted(a for a,b in matches),(species[i],'unsorted levels')
        assert len(matches)+2 <= 32,(species[i],'relearner capacity')
        payday=[a for a,b in matches if b=='PAY_DAY']
        assert len(payday)<=1,(species[i],'duplicate Pay Day')
        if payday: found[species[i]]=payday[0]
    return species,found

def audit(root=ROOT,red_root=None,gold_root=None,baseline_root=None):
    species,found=learning(root)
    assert found==EXPECTED,('Pay Day level-up mismatch',found,EXPECTED)
    edges=evolution_edges(root,species)
    assert len(edges)==114
    assert not [(a,b) for a,b in edges if a in found and b not in found], 'Pay Day forward evolution violation'
    assert ('MEOWTH','PERSIAN') in edges
    assert ('ZIGZAGOON','LINOONE') in edges
    tm=(root/'data/tms.asm').read_text()
    mapping=re.findall(r'(?m)^\s*db\s+([A-Z0-9_]+)',tm)
    assert len(mapping)==55
    assert (mapping[0],mapping[1],mapping[10],mapping[11],mapping[15],mapping[20],mapping[33]) == (
        'MEGA_PUNCH','DRAGON_CLAW','BUBBLEBEAM','WATER_GUN','IRON_TAIL','GIGA_DRAIN','HEADBUTT')
    assert 'move PAY_DAY,' in (root/'data/moves.asm').read_text()
    assert version_at_least(root, 'H')
    if red_root:
        red_dir=red_root/'data/pokemon/base_stats'
        found_red=set()
        for n in species[:151]:
            p=next((p for p in red_dir.glob('*.asm') if re.sub('[^A-Z0-9]','',p.stem.upper()) == re.sub('[^A-Z0-9]','',n)),None)
            assert p,n
            t=p.read_text()
            m=re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)',t)
            assert m,n
            if re.search(r'\bPAY_DAY\b',m.group(1)):found_red.add(n)
        assert len(found_red)==18 and {'MEOWTH','PERSIAN'} <= found_red,('Red TM16 source',found_red)
    if gold_root:
        t=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
        for name in ('Meowth','Persian'):
            m=re.search(rf'(?ms)^{name}EvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',t)
            assert m and re.search(r'(?m)^\s*db 20, PAY_DAY\b',m.group(1)),(name,'Gold 20 Pay Day')
    if baseline_root:
        original=(baseline_root/'data/evos_moves.asm').read_text()
        updated=(root/'data/evos_moves.asm').read_text()
        if version_at_least(root, 'K'):
            from test_ref372k_tm35_tm36_policy import INSERT_LINE as K_LINE
            assert updated.count(K_LINE)==1
            updated=updated.replace(K_LINE,'',1)
        line='\tlevel_move 30,PAY_DAY ; REF-372: MEOWTH forward inheritance; Gold Persian learns Pay Day\n'
        assert updated.count(line)==1
        updated=updated.replace(line,'',1)
        if version_at_least(root, 'M'):
            from test_ref372m_tm43_tm49_policy import NEW_LINES as M_LINES
            for entry in M_LINES:
                assert updated.count(entry)==1
                updated=updated.replace(entry,'',1)
        if version_at_least(root, 'L'):
            from test_ref372l_mew_rare_moves_policy import NEW_LINES as L_LINES
            for L_LINE in L_LINES:
                assert updated.count(L_LINE)==1
                updated=updated.replace(L_LINE,'',1)
        if version_at_least(root, 'I'):
            from test_ref372i_tm20_tm23_policy import INSERTS
            for sp,extra in INSERTS:
                assert updated.count(extra)==1,(sp,'missing REF-372I addition')
                updated=updated.replace(extra,'',1)
        if version_at_least(root, 'J'):
            from test_ref372j_tm30_teleport_policy import INSERT_LINE
            assert updated.count(INSERT_LINE)==2
            updated=updated.replace(INSERT_LINE,'',2)
        assert updated==original, 'unexpected learnset mutations'
        assert tm==(baseline_root/'data/tms.asm').read_text(), 'machine list changed'
        assert tm_layout(root,species)==tm_layout(baseline_root,species), 'TM compatibility modified'
        assert (root/'data/moves.asm').read_bytes()==(baseline_root/'data/moves.asm').read_bytes(), 'combat move identity changed'
    print('PASS REF-372: TM02 Dragon Claw, TM16 Iron Tail retained; Pay Day: Meowth 30 / Persian 30 / Zigzagoon 19 / Linoone 19; 114 evolution edges; no TM drift')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--red-root',type=Path)
    p.add_argument('--gold-root',type=Path)
    p.add_argument('--baseline-root',type=Path)
    a=p.parse_args()
    audit(a.root,a.red_root,a.gold_root,a.baseline_root)
