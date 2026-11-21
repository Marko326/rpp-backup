#!/usr/bin/env python3
"""REF-372: retain TM20/23; restore Gold Primeape Rage and all 12 Red TM23 Dragon Rage level-up avenues."""
from __future__ import annotations
import argparse,re,sys
from pathlib import Path
from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import load_species,evolution_edges

GEN1_DRAGON_RAGE=set('CHARMANDER CHARMELEON CHARIZARD GROWLITHE ARCANINE GYARADOS LAPRAS AERODACTYL DRATINI DRAGONAIR DRAGONITE MEW'.split())
EXPECTED_DRAGON_RAGE={'CHARMANDER':19,'CHARMELEON':21,'CHARIZARD':21,'GROWLITHE':27,'ARCANINE':27,'GYARADOS':36,'LAPRAS':1,'AERODACTYL':1,'DRATINI':15,'DRAGONAIR':15,'DRAGONITE':15,'MEW':25}
EXPECTED_RAGE={'BEEDRILL':14,'DODUO':9,'DODRIO':9,'ONIX':13,'CUBONE':23,'MAROWAK':23,'HITMONLEE':1,'HITMONCHAN':1,'KANGASKHAN':22,'PINSIR':18,'TAUROS':5,'SNORLAX':17,'STEELIX':10,'HITMONTOP':1,'MUNCHLAX':17,'PRIMEAPE':28}
assert len(GEN1_DRAGON_RAGE)==12 and len(EXPECTED_DRAGON_RAGE)==12 and len(EXPECTED_RAGE)==16

INSERTS=(
 ('PRIMEAPE','\tlevel_move 28,RAGE ; REF-372: Gold Primeape Lv28 Rage; evolve from Mankey at Lv28\n'),
 ('GROWLITHE','\tlevel_move 27,DRAGON_RAGE ; REF-372: Red TM23 original learner\n'),
 ('ARCANINE','\tlevel_move 27,DRAGON_RAGE ; REF-372: Red TM23 original learner; Growlithe inherits forward\n'),
 ('MEW','\tlevel_move 25,DRAGON_RAGE ; REF-372: Red TM23 original learner\n'),
)

def learnsets(root:Path):
    species=load_species(root)
    source=(root/'data/evos_moves.asm').read_text()
    blocks=re.findall(r'(?m)^Mon(\d{3})_EvosMoves:\s*\n(.*?)(?=^Mon\d{3}_EvosMoves:|\Z)',source,re.S)
    assert len(blocks)==len(species)==208
    answer={}
    for i,(index,body) in enumerate(blocks):
        assert int(index)==i+1,(index,i)
        rows=[(int(a),b) for a,b in re.findall(r'(?m)^\s*level_move\s+(\d+),\s*([A-Z0-9_]+)',body)]
        assert len(rows)+2<=32,(species[i],'relearner 32-entry bound',len(rows))
        assert [v[0] for v in rows]==sorted(v[0] for v in rows),(species[i],'unordered learnset')
        assert len(rows)==len(set(rows)),(species[i],'duplicate identical level/move')
        answer[species[i]]=rows
    return species,answer

def audit(root:Path=ROOT, red_root:Path|None=None, gold_root:Path|None=None, baseline_root:Path|None=None):
    species,rows=learnsets(root)
    learned={move:{s:levels[0] for s,ls in rows.items() if (levels:=[level for level,m in ls if m==move]) and len(levels)==1} for move in ('RAGE','DRAGON_RAGE')}
    for move in ('RAGE','DRAGON_RAGE'):
        assert all(sum(m==move for level,m in ls)<=1 for ls in rows.values()),(move,'duplicate learner')
    assert learned['RAGE']==EXPECTED_RAGE,('RAGE learner/level mismatch',learned['RAGE'])
    assert learned['DRAGON_RAGE']==EXPECTED_DRAGON_RAGE,('DRAGON_RAGE learner/level mismatch',learned['DRAGON_RAGE'])
    assert set(learned['DRAGON_RAGE'])==GEN1_DRAGON_RAGE,('original Red TM23 learner missing/extra')
    edges=evolution_edges(root,species); assert len(edges)==114
    for move in ('RAGE','DRAGON_RAGE'):
        invalid=sorted((a,b) for a,b in edges if a in learned[move] and b not in learned[move])
        assert not invalid,(move,'forward evolution lost',invalid)
    assert ('MANKEY','PRIMEAPE') in edges and ('GROWLITHE','ARCANINE') in edges
    assert 'MANKEY' not in learned['RAGE'], 'Gold Primeape access must not force reverse Mankey access'
    src=(root/'data/tms.asm').read_text();slots=re.findall(r'(?m)^\s*db\s+([A-Z0-9_]+)',src)
    assert len(slots)==55 and slots[19]=='METAL_CLAW' and slots[22]=='DRAGONBREATH',('TM20/23 overwritten',slots[19],slots[22])
    assert (slots[0],slots[1],slots[10],slots[11],slots[15],slots[20],slots[33])==('MEGA_PUNCH','DRAGON_CLAW','BUBBLEBEAM','WATER_GUN','IRON_TAIL','GIGA_DRAIN','HEADBUTT')
    moves=(root/'data/moves.asm').read_text()
    for move in ('RAGE','DRAGON_RAGE'):
        assert re.search(rf'(?m)^\s*move\s+{move},',moves),('move identity missing',move)
    assert version_at_least(root, 'I')
    if red_root:
        dir=red_root/'data/pokemon/base_stats'
        files={re.sub('[^A-Z0-9]','',p.stem.upper()):p for p in dir.glob('*.asm')}
        found={}
        for move in ('RAGE','DRAGON_RAGE'):
            found[move]=set()
            for s in species[:151]:
                p=files.get(re.sub('[^A-Z0-9]','',s))
                assert p,s
                m=re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)',p.read_text())
                assert m,s
                if re.search(r'\b'+move+r'\b',m.group(1)):found[move].add(s)
        assert len(found['RAGE'])==145
        assert found['DRAGON_RAGE']==GEN1_DRAGON_RAGE
    if gold_root:
        g=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
        m=re.search(r'(?ms)^PrimeapeEvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',g)
        assert m and re.search(r'(?m)^\s*db 28, RAGE\b',m.group(1))
    if baseline_root:
        old=(baseline_root/'data/evos_moves.asm').read_text()
        current=(root/'data/evos_moves.asm').read_text()
        if version_at_least(root, 'K'):
            from test_ref372k_tm35_tm36_policy import INSERT_LINE as K_LINE
            assert current.count(K_LINE)==1
            current=current.replace(K_LINE,'',1)
        if version_at_least(root, 'M'):
            from test_ref372m_tm43_tm49_policy import NEW_LINES as M_LINES
            for entry in M_LINES:
                assert current.count(entry)==1
                current=current.replace(entry,'',1)
        if version_at_least(root, 'L'):
            from test_ref372l_mew_rare_moves_policy import NEW_LINES as L_LINES
            for L_LINE in L_LINES:
                assert current.count(L_LINE)==1
                current=current.replace(L_LINE,'',1)
        for sp,line in INSERTS:
            assert current.count(line)==1,(sp,'missing insertion')
            current=current.replace(line,'',1)
        if version_at_least(root, 'J'):
            from test_ref372j_tm30_teleport_policy import INSERT_LINE
            assert current.count(INSERT_LINE)==2
            current=current.replace(INSERT_LINE,'',2)
        assert current==old, 'Learnset includes unrelated edits'
        for rel in ('data/tms.asm','data/moves.asm','text/maps/CeruleanGym.asm'):
            assert (root/rel).read_bytes()==(baseline_root/rel).read_bytes(),('unexpected file modified',rel)
        for sp in species:
            def get_tm(path):
                f={re.sub('[^A-Z0-9]','',p.stem.upper()):p for p in (path/'data/baseStats').glob('*.asm')}
                return f[re.sub('[^A-Z0-9]','',sp)].read_bytes()
            assert get_tm(root)==get_tm(baseline_root),('TM learnability shifted',sp)
    print('PASS REF-372 TM20 Metal Claw & TM23 DragonBreath retained; Gold Primeape Rage Lv28; original 12 Red TM23 Dragon Rage available by level; 114 evolution edges and 32-row budgets checked')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--red-root',type=Path);p.add_argument('--gold-root',type=Path);p.add_argument('--baseline-root',type=Path)
    a=p.parse_args();audit(a.root,a.red_root,a.gold_root,a.baseline_root)
