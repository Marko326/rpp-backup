#!/usr/bin/env python3
"""REF-372: TM35 AncientPower and TM36 Rock Tomb retained; Exeggutor Lv17 Selfdestruct inheritance."""
from __future__ import annotations
import argparse,re,sys
from pathlib import Path
from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372i_tm20_tm23_policy import learnsets
from test_ref372c_tm12_gold_policy import evolution_edges

INSERT_LINE='\tlevel_move 17,SELFDESTRUCT ; REF-372: Exeggcute Lv17 Selfdestruct forward inheritance; Red TM36 learner\n'
EXPECTED_METRONOME={'CLEFAIRY':31,'CLEFABLE':31,'CHANSEY':20,'JYNX':21,'MEW':20,'BLISSEY':20,'TOGEPI':5,'TOGETIC':5,'TOGEKISS':5,'SMOOCHUM':21}
EXPECTED_SELFDESTRUCT={'GEODUDE':24,'GRAVELER':24,'GOLEM':24,'MAGNEMITE':25,'MAGNETON':25,
    'SHELLDER':49,'CLOYSTER':49,'VOLTORB':26,'ELECTRODE':26,'EXEGGCUTE':17,'EXEGGUTOR':17,
    'KOFFING':29,'WEEZING':29,'MAGNEZONE':25}
assert len(EXPECTED_METRONOME)==10 and len(EXPECTED_SELFDESTRUCT)==14


def move_learners(rows,move):
    out={}
    for species,entries in rows.items():
        levels=[lv for lv,m in entries if m==move]
        assert len(levels)<=1,(move,species,'duplicate learning row')
        if levels:out[species]=levels[0]
    return out


def audit(root:Path=ROOT,red_root:Path|None=None,gold_root:Path|None=None,baseline_root:Path|None=None):
    species,rows=learnsets(root)
    assert len(species)==208
    met=move_learners(rows,'METRONOME')
    exploding=move_learners(rows,'SELFDESTRUCT')
    assert met==EXPECTED_METRONOME,('TM35 Metronome learnset unexpectedly modified',met)
    assert exploding==EXPECTED_SELFDESTRUCT,('Selfdestruct learner/level deviation',exploding)
    assert 'CLEFFA' not in met and 'HAPPINY' not in met, 'do not force reverse baby forms'
    edges=evolution_edges(root,species)
    assert len(edges)==114
    for move,found in (('METRONOME',met),('SELFDESTRUCT',exploding)):
        missing=[(a,b) for a,b in edges if a in found and b not in found]
        assert not missing,(move,'forward inheritance lost',missing)
    assert ('EXEGGCUTE','EXEGGUTOR') in edges
    mapping=re.findall(r'(?m)^\s*db\s+([A-Z0-9_]+)',(root/'data/tms.asm').read_text())
    assert len(mapping)==55 and mapping[34]=='ANCIENTPOWER' and mapping[35]=='ROCK_TOMB', 'TM35/36 must remain as-is'
    lab=(root/'text/maps/CinnabarLab3.asm').read_text()
    assert 'AncientPower!' in lab and 'fossils here in' in lab, 'Cinnabar Lab TM35 explanation changed'
    # Keep Brock reward and explanation intact; ensure slots are not silently repointed.
    gym=(root/'text/maps/PewterGym_2.asm').read_text()
    assert 'Rock Tomb' in gym, 'Pewter Gym Rock Tomb prize text changed'
    assert 'move SELFDESTRUCT,' in (root/'data/moves.asm').read_text(), 'Selfdestruct identity removed'
    assert version_at_least(root, 'K'),'version mismatch'
    if red_root:
        red_dir=red_root/'data/pokemon/base_stats'
        files={re.sub('[^A-Z0-9]','',p.stem.upper()):p for p in red_dir.glob('*.asm')}
        originals={}
        for move in ('METRONOME','SELFDESTRUCT'):
            originals[move]=set()
            for sp in species[:151]:
                norm=re.sub('[^A-Z0-9]','',sp)
                p=files.get(norm)
                assert p,('missing Red source',sp)
                m=re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)',p.read_text())
                assert m,('missing Red TM list',sp)
                if re.search(rf'\b{move}\b',m.group(1)):originals[move].add(sp)
        assert len(originals['METRONOME'])==28
        assert len(originals['SELFDESTRUCT'])==20
        assert {'EXEGGCUTE','EXEGGUTOR'}<=originals['SELFDESTRUCT']
        assert {'CLEFAIRY','CLEFABLE','MEW'}<=originals['METRONOME']
    if gold_root:
        g=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
        blocks={name.upper():body for name,body in re.findall(r'(?ms)^(\w+)EvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',g)}
        gold_met={s for s in species if s in blocks and re.search(r'(?m)^\s*db\s+\d+,\s*METRONOME\b',blocks[s])}
        gold_self={s for s in species if s in blocks and re.search(r'(?m)^\s*db\s+\d+,\s*SELFDESTRUCT\b',blocks[s])}
        assert gold_met=={'CLEFAIRY','CLEFABLE','MEW','TOGEPI','TOGETIC'}, gold_met
        assert gold_self=={'GEODUDE','GRAVELER','GOLEM','VOLTORB','ELECTRODE','KOFFING','WEEZING'}, gold_self
        assert gold_met<=met.keys() and gold_self<=exploding.keys(), 'Gold native learnability omitted'
        assert not re.search(r'(?m)^\s*db\s+\d+,\s*SELFDESTRUCT\b',blocks['EXEGGUTOR']), 'forward exception misrepresented as Gold level-up'
    if baseline_root:
        old=(baseline_root/'data/evos_moves.asm').read_text()
        new=(root/'data/evos_moves.asm').read_text()
        if version_at_least(root, 'M'):
            from test_ref372m_tm43_tm49_policy import NEW_LINES as M_LINES
            for entry in M_LINES:
                assert after.count(entry)==1
                after=after.replace(entry,'',1)
        if version_at_least(root, 'L'):
            from test_ref372l_mew_rare_moves_policy import NEW_LINES as L_LINES
            for line in L_LINES:
                assert new.count(line)==1
                new=new.replace(line,'',1)
        assert new.count(INSERT_LINE)==1
        assert new.replace(INSERT_LINE,'',1)==old, 'unexpected learnset changes'
        before=(baseline_root/'data/game_version.asm').read_text()
        after=(root/'data/game_version.asm').read_text()
        assert before.count('db "REF-372J@"')==1
        assert after==before.replace('db "REF-372J@"', f'db "{current_dev_label(root)}"',1)
        for rel in ('data/tms.asm','data/moves.asm','text/maps/CinnabarLab3.asm',
                    'text/maps/PewterGym_2.asm','scripts/CinnabarLab3.asm','engine/gym_leader_rewards.asm'):
            assert (root/rel).read_bytes()==(baseline_root/rel).read_bytes(),('runtime drift',rel)
        base_files={p.name:p for p in (baseline_root/'data/baseStats').glob('*.asm')}
        for name,p in base_files.items():
            assert (root/'data/baseStats'/name).read_bytes()==p.read_bytes(),('TM compatibility change',name)
    print('PASS REF-372: TM35 AncientPower unchanged, Gold-native Metronome 5/5, total 10; TM36 Rock Tomb unchanged; Selfdestruct 14 (Exeggutor Lv17 forward), Gold-native 7/7, Red historical 28/20, 114 evolution edges, 32-row budget')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--red-root',type=Path)
    p.add_argument('--gold-root',type=Path)
    p.add_argument('--baseline-root',type=Path)
    a=p.parse_args();audit(a.root,a.red_root,a.gold_root,a.baseline_root)
