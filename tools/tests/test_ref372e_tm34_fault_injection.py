#!/usr/bin/env python3
"""Isolated mutation tests for REF-372E Bide/headbutt/relearner policy.

Each negative case must cause the audit to fail with an AssertionError.
"""
from __future__ import annotations
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372e_tm34_bide_policy import audit

from ref372_policy_version import current_dev_label
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/evos_moves.asm','data/pokedex_order.asm','data/tms.asm',
       'data/game_version.asm','data/mapObjects/MtMoon3.asm',
       'data/martInventories/celadon_2.asm','engine/overworld/field_moves.asm')


def deny(name,relative,old,new):
 with TemporaryDirectory(prefix='ref372e_fault_') as tmp:
  root=Path(tmp)
  for file in FILES:
   f=root/file;f.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/file,f)
  # Link unchanged baseStats for the TM12 consistency check.
  (root/'data/baseStats').symlink_to(ROOT/'data/baseStats',target_is_directory=True)
  f=root/relative
  s=f.read_text();assert old in s,(name,'fault substring missing')
  f.write_text(s.replace(old,new,1))
  try:audit(root)
  except AssertionError:return print('PASS injected fault rejected:',name)
  raise AssertionError(f'audit did not reject fault: {name}')


def main():
 ev='data/evos_moves.asm'
 deny('Pidgey level-17 Whirlwind replaced with Rage',ev,'level_move 17,WHIRLWIND','level_move 17,RAGE')
 deny('Pidgey Rage comment reintroduced',ev,'level_move 17,WHIRLWIND','level_move 17,WHIRLWIND ; was RAGE')
 deny('Miltank loses Gold-source Bide',ev,'level_move 26,BIDE ; REF-372: Gold 1.01 lv26','level_move 26,PROTECT ; REF-372: Gold 1.01 lv26')
 deny('Gyarados loses Magikarp inherited Bide',ev,'level_move 30,BIDE ; REF-372: MAGIKARP','level_move 30,PROTECT ; REF-372: MAGIKARP')
 deny('Linoone loses Zigzagoon inherited Bide',ev,'level_move 29,BIDE ; REF-372: ZIGZAGOON','level_move 29,PROTECT ; REF-372: ZIGZAGOON')
 deny('Unreviewed species given Bide',ev,'level_move 1,SPLASH','level_move 1,BIDE')
 deny('TM34 overwritten with Bide','data/tms.asm','db HEADBUTT     ; Mt Moon, Celadon Dept','db BIDE     ; Mt Moon, Celadon Dept')
 deny('TM12 Water Gun lost','data/tms.asm','db WATER_GUN    ; Mt Moon','db MUDDY_WATER    ; Mt Moon')
 deny('Moon TM34 item removed','data/mapObjects/MtMoon3.asm','TM_34','TM_33')
 deny('Celadon TM34 stock removed','data/martInventories/celadon_2.asm','db TM_34','db TM_33')
 deny('Headbutt field invocation removed','engine/overworld/field_moves.asm','UseHeadbuttOW2','NoHeadbuttOW2')
 deny('Regression test expected version','data/game_version.asm',f'db "{current_dev_label(ROOT)}"','db "REF-372D@"')
 print('PASS all 12 REF-372 injected failures rejected')

if __name__=='__main__':main()
