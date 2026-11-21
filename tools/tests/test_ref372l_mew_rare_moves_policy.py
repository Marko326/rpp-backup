#!/usr/bin/env python3
"""REF-372: restore Mew's Red TM37/41 historical eligibility via level-up, retaining present TM machines."""
from __future__ import annotations
import argparse,re,sys
from pathlib import Path
from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372i_tm20_tm23_policy import learnsets
from test_ref372c_tm12_gold_policy import evolution_edges

NEW_LINES=(
    '\tlevel_move 41,EGG_BOMB ; REF-372: Red TM37 Egg Bomb historical Mew access via level-up\n',
    '\tlevel_move 45,SOFTBOILED ; REF-372: Red TM41 Softboiled historical Mew access via level-up\n',
)
EGG_BOMB={'VOLTORB':39,'ELECTRODE':44,'EXEGGCUTE':31,'EXEGGUTOR':31,
    'WEEZING':43,'CHANSEY':44,'BLISSEY':44,'MEW':41}
SOFTBOILED={'CHANSEY':16,'BLISSEY':16,'TOGEPI':29,'TOGETIC':29,
    'TOGEKISS':29,'MILTANK':11,'MEW':45}
# Audit-only: original Red machine access, not a request to reassign TM43/49.
RED_EGG={'EXEGGCUTE','EXEGGUTOR','CHANSEY','MEW'}
RED_SOFT={'CHANSEY','MEW'}
RED_SKY=set('PIDGEY PIDGEOTTO PIDGEOT SPEAROW FEAROW DODUO DODRIO AERODACTYL ARTICUNO ZAPDOS MOLTRES MEW'.split())
RED_TRI=set('CLEFAIRY CLEFABLE JIGGLYPUFF WIGGLYTUFF ABRA KADABRA ALAKAZAM SLOWPOKE SLOWBRO DODUO DODRIO SHELLDER CLOYSTER DROWZEE HYPNO CHANSEY STARYU STARMIE PORYGON MEWTWO MEW'.split())
SKY_CURRENT={'ZAPDOS','MOLTRES','LUGIA','TOGEKISS','HO_OH'}
TRI_CURRENT={'CLEFAIRY','CLEFABLE','DUGTRIO','ALAKAZAM','MAGNETON','DODUO',
    'DODRIO','CLOYSTER','STARMIE','PORYGON','PORYGON2','PORYGONZ','MAGNEZONE'}

def levels(rows, move):
    out={}
    for species,r in rows.items():
        found=[lv for lv,m in r if m==move]
        assert len(found)<=1 or move=='TRI_ATTACK',(species,move,'unapproved duplicate')
        if found:out[species]=found[0]
    return out

def audit(root:Path=ROOT,red_root:Path|None=None,gold_root:Path|None=None,baseline_root:Path|None=None):
    species,rows=learnsets(root)
    assert len(species)==208
    assert levels(rows,'EGG_BOMB')==EGG_BOMB,'Egg Bomb learners/levels changed'
    assert levels(rows,'SOFTBOILED')==SOFTBOILED,'Softboiled learners/levels changed'
    assert set(levels(rows,'SKY_ATTACK'))==(SKY_CURRENT | ({'MEW'} if version_at_least(root,'M') else set())),'TM43 analysis subjects changed'
    assert set(levels(rows,'TRI_ATTACK'))==(TRI_CURRENT | ({'MEW'} if version_at_least(root,'M') else set())),'TM49 analysis subjects changed'
    assert len([m for lv,m in rows['MEW']]) + 2 <= 32,'Mew level-up/rememberer budget exceeded'
    assert len([lv for lv,m in rows['MEW'] if m=='EGG_BOMB'])==1
    assert len([lv for lv,m in rows['MEW'] if m=='SOFTBOILED'])==1
    evolutions=evolution_edges(root,species)
    assert len(evolutions)==114
    for move,expected in (('EGG_BOMB',EGG_BOMB),('SOFTBOILED',SOFTBOILED)):
        missing=[(a,b) for a,b in evolutions if a in expected and b not in expected]
        assert not missing,(move,'broken forward inheritance',missing)
    slots=re.findall(r'(?m)^\s*db\s+([A-Z0-9_]+)',(root/'data/tms.asm').read_text())
    assert len(slots)==55
    assert (slots[36],slots[40],slots[42],slots[48])==('FLAMETHROWER','AERIAL_ACE','DARK_PULSE','DAZZLINGLEAM'), 'TM37, 41, 43, 49 mapping drift'
    moves=(root/'data/moves.asm').read_text()
    for m in ('EGG_BOMB','SOFTBOILED','SKY_ATTACK','TRI_ATTACK'):
        assert re.search(rf'(?m)^\s*move\s+{m},',moves),'move identity lost: '+m
    assert version_at_least(root, 'L'),'version mismatch'
    if red_root:
        files={re.sub('[^A-Z0-9]','',p.stem.upper()):p for p in (red_root/'data/pokemon/base_stats').glob('*.asm')}
        for move,reference in (('EGG_BOMB',RED_EGG),('SOFTBOILED',RED_SOFT),('SKY_ATTACK',RED_SKY),('TRI_ATTACK',RED_TRI)):
            original=set()
            for name in species[:151]:
                p=files.get(re.sub('[^A-Z0-9]','',name));assert p,('missing Red species',name)
                m=re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)',p.read_text());assert m,name
                if re.search(r'\b'+move+r'\b',m.group(1)):original.add(name)
            assert original==reference,(move,'Red original compatibility source changed',original^reference)
    if gold_root:
        src=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
        blocks={name.upper():body for name,body in re.findall(r'(?ms)^(\w+)EvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',src)}
        for m,expected in [('EGG_BOMB',{'EXEGGUTOR','CHANSEY','BLISSEY'}),('SOFTBOILED',{'CHANSEY','BLISSEY'}),('SKY_ATTACK',{'MOLTRES'}),('TRI_ATTACK',{'DODUO','DODRIO','PORYGON','PORYGON2'})]:
            actual={sp for sp in species if sp in blocks and re.search(rf'(?m)^\s*db\s+\d+,\s*{m}\b',blocks[sp])}
            assert actual==expected,(m,'Gold level-up source changed',actual^expected)
        assert not re.search(r'(?m)^\s*db\s+\d+,\s*(EGG_BOMB|SOFTBOILED)\b',blocks['MEW']),'Red TM to level-up conversion is local, not Gold native'
    if baseline_root:
        before=(baseline_root/'data/evos_moves.asm').read_text()
        after=(root/'data/evos_moves.asm').read_text()
        for l in NEW_LINES:
            assert after.count(l)==1,('insertion missing/duplicated',l)
            after=after.replace(l,'',1)
        if version_at_least(root, 'M'):
            from test_ref372m_tm43_tm49_policy import NEW_LINES as M_LINES
            for entry in M_LINES:
                assert after.count(entry)==1
                after=after.replace(entry,'',1)
        assert after==before,'unrelated level-up edits made'
        oldver=(baseline_root/'data/game_version.asm').read_text()
        assert oldver.count('db "REF-372K@"')==1
        assert (root/'data/game_version.asm').read_text()==oldver.replace('db "REF-372K@"',f'db "{current_dev_label(root)}"',1),'version modification drift'
        for rel in ('data/tms.asm','data/moves.asm','engine/menu/start_sub_menus.asm',
                    'text/maps/CinnabarLab3.asm','text/maps/PewterGym_2.asm','scripts/CinnabarLab3.asm'):
            assert (root/rel).read_bytes()==(baseline_root/rel).read_bytes(),('runtime drift',rel)
        for p in (baseline_root/'data/baseStats').glob('*.asm'):
            assert (root/'data/baseStats'/p.name).read_bytes()==p.read_bytes(),('TM compatibility changed',p.name)
    print('PASS REF-372 cumulative: Mew Egg Bomb Lv41 and Softboiled Lv45 retained; TM37/41/43/49 identities unchanged; Sky/Tri learners =', len(levels(rows,'SKY_ATTACK')), len(levels(rows,'TRI_ATTACK')), '; Red + Gold grounded, 114 evolution edges')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--red-root',type=Path);ap.add_argument('--gold-root',type=Path);ap.add_argument('--baseline-root',type=Path)
    a=ap.parse_args();audit(a.root,a.red_root,a.gold_root,a.baseline_root)
