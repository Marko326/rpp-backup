#!/usr/bin/env python3
"""REF-372 Whirlwind level-up grant policy: Gen-I TM04 source, Gen-II egg/level evidence.

    python tools/tests/test_ref372d_whirlwind_levelup_policy.py
    python tools/tests/test_ref372d_whirlwind_levelup_policy.py --red-root /path/to/pokered --gold-root /path/to/pokegold

Whirlwind is NOT mapped to a machine here: RPP TM04 remains Steel Wing.
The cross-generation methods are deliberately not conflated: first-generation
TM04 access is a user-required level-up conversion; newer source methods are
curated exceptions, and level choices are RPP-specific, not claimed official.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import sys

from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import load_species,evolution_edges,RED_TM12,NEW_TM12,species_stats

GEN1_TM04=set('BUTTERFREE PIDGEY PIDGEOTTO PIDGEOT SPEAROW FEAROW ZUBAT GOLBAT VENOMOTH FARFETCHD DODUO DODRIO AERODACTYL ARTICUNO ZAPDOS MOLTRES MEW'.split())
GEN2_AND_FORWARD=set('LUGIA HO_OH MURKROW SKARMORY CROBAT HONCHKROW'.split())
WHIRLWIND_LEVELS={
 'BUTTERFREE':29, 'PIDGEY':17,'PIDGEOTTO':17,'PIDGEOT':17,
 'SPEAROW':21,'FEAROW':25,'ZUBAT':18,'GOLBAT':18,'VENOMOTH':31,
 'FARFETCHD':27,'DODUO':25,'DODRIO':25,'AERODACTYL':41,
 'ARTICUNO':60,'ZAPDOS':60,'MOLTRES':60,'MEW':55,
 'LUGIA':1,'HO_OH':1,'MURKROW':30,'SKARMORY':30,
 'CROBAT':18,'HONCHKROW':30,
}
assert len(GEN1_TM04)==17 and len(GEN2_AND_FORWARD)==6
assert set(WHIRLWIND_LEVELS)==GEN1_TM04|GEN2_AND_FORWARD

def validate_red_tm04(red_root:Path, original:set[str]):
 d=red_root/'data/pokemon/base_stats'
 files={re.sub('[^a-z0-9]','',p.stem.lower()):p for p in d.glob('*.asm')}
 found=set()
 for species in original:
  p=files.get(re.sub('[^a-z0-9]','',species.lower()))
  assert p,species
  m=re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)',p.read_text())
  assert m,species
  if re.search(r'\bWHIRLWIND\b',m.group(1)):found.add(species)
 assert found==GEN1_TM04,('Gen I US Red original TM04 learners drifted',sorted(found^GEN1_TM04))
 print('PASS original US Red TM04 -> 17 Gen I species')

def validate_gold_whirlwind(gold_root:Path):
 evos=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
 d=dict((m.group(1).upper(),m.group(2)) for m in re.finditer(r'(?m)^(\w+)EvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',evos,re.M|re.S))
 assert len(d)==251
 assert 'WHIRLWIND' in d['LUGIA'] and 'WHIRLWIND' in d['HOOH']
 assert re.search(r'\bdb\s+77,\s*WHIRLWIND\b',d['LUGIA'])
 assert re.search(r'\bdb\s+77,\s*WHIRLWIND\b',d['HOOH'])
 eggs=(gold_root/'data/pokemon/egg_moves.asm').read_text()
 for pokemon in ('MURKROW','SKARMORY','ZUBAT','AERODACTYL'):
  name={'MURKROW':'Murkrow','SKARMORY':'Skarmory','ZUBAT':'Zubat','AERODACTYL':'Aerodactyl'}[pokemon]
  m=re.search(r'(?ms)^'+name+r'EggMoves:\s*\n(.*?)(?=^\w+EggMoves:|\Z)',eggs)

  assert m and 'WHIRLWIND' in m.group(1),pokemon
 print('PASS Gold original: Lugia/Ho-Oh level 77, Murkrow/Skarmory/Zubat/Aerodactyl egg move')

def audit(root:Path,red_root:Path|None=None,gold_root:Path|None=None):
 species=load_species(root); first=set(species[:151]); new=set(species[151:]);assert len(first)==151 and len(new)==57
 blocks=re.findall(r'Mon(\d{3})_EvosMoves:\s*\n(.*?)(?=\nMon\d{3}_EvosMoves:|\Z)',(root/'data/evos_moves.asm').read_text(),re.S)
 assert len(blocks)==208
 actual={}
 for idx,(num,body) in enumerate(blocks):
  assert int(num)==idx+1
  rows=[(int(m.group(1)),m.group(2)) for m in re.finditer(r'(?m)^\s*level_move\s+(\d+)\s*,\s*([A-Z0-9_]+)',body)]
  assert len(rows)+2<=32,(species[idx],len(rows),'move relearner 32-row budget')
  assert [r[0] for r in rows]==sorted(r[0] for r in rows),('unsorted learnset',species[idx])
  levels=[level for level,move in rows if move=='WHIRLWIND']
  assert len(levels)<=1,(species[idx],'duplicate Whirlwind')
  if levels:actual[species[idx]]=levels[0]
 assert actual==WHIRLWIND_LEVELS,('Whirlwind incorrect/missing/extra',sorted(set(WHIRLWIND_LEVELS)-set(actual)),sorted(set(actual)-set(WHIRLWIND_LEVELS)),[(k,v) for k,v in actual.items() if k in WHIRLWIND_LEVELS and WHIRLWIND_LEVELS[k]!=v])
 assert len(set(actual)&first)==17 and len(set(actual)&new)==6 and len(actual)==23
 assert 'db STEEL_WING   ; Route 4' in (root/'data/tms.asm').read_text(),'TM04 must remain Steel Wing'
 assert 'db WATER_GUN    ; Mt Moon' in (root/'data/tms.asm').read_text(),'TM12 must remain Water Gun'
 assert version_at_least(root, 'D')
 # 121 evolution declarations with 114 unique edges: upper stages still level-up eligible.
 edges=evolution_edges(root,species)
 illegal=sorted((a,b) for a,b in edges if a in actual and b not in actual)
 assert not illegal,('forward evolution inheritance',illegal)
 # Important denials: deliberately exclude later TM-only Dragonite and some non-Gen-I species.
 for sp in ('DRAGONITE','SNORLAX','MUNCHLAX','TOGETIC','TOGEKISS','LATIAS','LATIOS'):
  assert sp not in actual,sp
 # Existing Water Gun compatibility must remain exactly REF-372C.
 compat=species_stats(root,species)
 allowed={k for k,v in compat.items() if v}
 assert allowed==RED_TM12|NEW_TM12 and len(allowed)==65
 if red_root: validate_red_tm04(red_root,first)
 if gold_root: validate_gold_whirlwind(gold_root)
 print(f'PASS REF-372: 17 Gen I TM04 -> level-up; 6 reviewed later species; 23/208 total; 121 evolution declarations ({len(edges)} unique edges), 0 inheritance violations; Steel Wing TM04 / Water Gun TM12 unchanged; 32-slot budgets valid')

if __name__=='__main__':
 ap=argparse.ArgumentParser(); ap.add_argument('--root',type=Path,default=ROOT);ap.add_argument('--red-root',type=Path);ap.add_argument('--gold-root',type=Path)
 a=ap.parse_args();audit(a.root,a.red_root,a.gold_root)
