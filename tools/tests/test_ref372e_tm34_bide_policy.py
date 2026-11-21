#!/usr/bin/env python3
"""REF-372: preserve Headbutt TM34; minimally restore Gold Bide and RPP Bide evolution.

  python tools/tests/test_ref372e_tm34_bide_policy.py
  python tools/tests/test_ref372e_tm34_bide_policy.py --red-root /path/to/pokered --gold-root /path/to/pokegold
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import sys

from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import load_species, evolution_edges, species_stats, RED_TM12, NEW_TM12
from test_ref372d_whirlwind_levelup_policy import WHIRLWIND_LEVELS

OLD_BIDE=set('DEWGONG GOLDEEN HITMONLEE KINGLER KRABBY MACHAMP MACHOKE MACHOP MAGIKARP SEAKING SEEL TANGELA TANGROWTH TAUROS TORKOAL ZIGZAGOON'.split())
NEW_BIDE={'MILTANK':26,'GYARADOS':30,'LINOONE':29}
RED_BIDE_EXCLUDED=set('CATERPIE METAPOD WEEDLE KAKUNA MAGIKARP DITTO'.split())
assert len(OLD_BIDE)==16

def parse(root:Path):
 species=load_species(root)
 text=(root/'data/evos_moves.asm').read_text()
 blocks=re.findall(r'(?m)^Mon(\d{3})_EvosMoves:\s*\n(.*?)(?=^Mon\d{3}_EvosMoves:|\Z)',text,re.S)
 assert len(blocks)==208
 actual_bide={};actual_whirl={}
 for i,(num,body) in enumerate(blocks):
  assert int(num)==i+1
  rows=[(int(level),move) for level,move in re.findall(r'(?m)^\s*level_move\s+(\d+),\s*([A-Z0-9_]+)',body)]
  assert [level for level,move in rows]==sorted(level for level,move in rows),(species[i],'unsorted levels')
  assert len(rows)+2<=32,(species[i],len(rows),'move relearner capacity')
  for name,where in (('BIDE',actual_bide),('WHIRLWIND',actual_whirl)):
   hits=[level for level,move in rows if move==name]
   assert len(hits)<=1,(species[i],name,'duplicate')
   if hits:where[species[i]]=hits[0]
 return species,actual_bide,actual_whirl,blocks

def validate_red(red_root:Path,species:list[str]):
 norm=lambda x:re.sub('[^A-Z0-9]','',x.upper())
 src={norm(p.stem):p for p in (red_root/'data/pokemon/base_stats').glob('*.asm')}
 found=set()
 for name in species[:151]:
  p=src.get(norm(name));assert p,name
  m=re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)',p.read_text());assert m,name
  if re.search(r'\bBIDE\b',m.group(1)):found.add(name)
 assert found==set(species[:151])-RED_BIDE_EXCLUDED,(len(found),sorted(found^set(species[:151])-RED_BIDE_EXCLUDED))
 assert len(found)==145
 print('PASS Red TM34 BIDE is 145/151 (source, not automatic level-up permission)')

def validate_gold(gold_root:Path):
 src=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
 m=re.search(r'(?ms)^MiltankEvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',src)
 assert m and re.search(r'(?m)^\s*db\s+26,\s*BIDE\b',m.group(1)), 'Gold Miltank level 26 Bide'
 tm=(gold_root/'constants/item_constants.asm').read_text()
 tms=re.findall(r'(?m)^\s*add_tm\s+(\w+)',tm)
 assert tms[33]=='SWAGGER','Gold TM34 must not be mistaken for Bide'
 print('PASS Gold 1.01: Miltank level 26 BIDE, TM34 SWAGGER')

def audit(root:Path,red_root:Path|None=None,gold_root:Path|None=None):
 species,bide,whirl,blocks=parse(root)
 assert set(bide)==OLD_BIDE|set(NEW_BIDE),('Bide unexpected/missing',sorted(set(bide)^ (OLD_BIDE|set(NEW_BIDE))))
 for name,lv in NEW_BIDE.items():assert bide.get(name)==lv,(name,'level must match reference or inherited source')
 assert len(bide)==19
 # Do not perturb existing Whirlwind levels or rebuild the large Gen-I TM34 into upgrade learning.
 assert whirl==WHIRLWIND_LEVELS,('Whirlwind drift',sorted(set(whirl)^set(WHIRLWIND_LEVELS)))
 for name in ('PIDGEY','PIDGEOTTO','PIDGEOT'):
  idx=species.index(name)
  body=blocks[idx][1]
  assert 'RAGE' not in body,(name,'leftover RAGE line/comment')
  assert re.search(r'(?m)^\s*level_move\s+17,WHIRLWIND\s*$',body),(name,'level 17 Whirlwind')
 edges=evolution_edges(root,species)
 illegal=sorted((a,b) for a,b in edges if a in bide and b not in bide)
 assert not illegal,('Bide forward evolution violations',illegal)
 assert len(edges)==114
 allow={k for k,v in species_stats(root,species).items() if v}
 assert allow==RED_TM12|NEW_TM12 and len(allow)==65,('TM12 learnability drift')
 machines=[]
 for line in (root/'data/tms.asm').read_text().splitlines():
  m=re.match(r'^\s*db\s+([A-Z0-9_]+)',line)
  if m:machines.append(m.group(1))
 assert len(machines)>=34 and machines[3]=='STEEL_WING' and machines[11]=='WATER_GUN' and machines[33]=='HEADBUTT',('TM04/TM12/TM34 map changed')
 assert 'TM_34' in (root/'data/mapObjects/MtMoon3.asm').read_text()
 assert 'TM_34' in (root/'data/martInventories/celadon_2.asm').read_text()
 for piece in ('TryHeadbutt','HEADBUTT','UseHeadbuttOW2'):
  assert piece in (root/'engine/overworld/field_moves.asm').read_text(),piece
 assert version_at_least(root, 'E')
 if red_root:validate_red(red_root,species)
 if gold_root:validate_gold(gold_root)
 print('PASS REF-372: Bide 19/208 (16 existing + 3 targeted); Whirlwind 23/208; TM12 65/208; Pidgey family Rage absent; 114 distinct evolution edges forward legal; TM04/TM34/headbutt field unchanged; move relearner capacity valid')

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=ROOT)
 ap.add_argument('--red-root',type=Path);ap.add_argument('--gold-root',type=Path)
 opt=ap.parse_args();audit(opt.root,opt.red_root,opt.gold_root)
