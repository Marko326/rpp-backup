#!/usr/bin/env python3
"""REF-372 TM11 negative injections; audit must reject each regression."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372f_tm11_bubblebeam_policy import audit
from ref372_policy_version import current_dev_label
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/pokedex_order.asm','data/tms.asm','data/game_version.asm',
       'data/evos_moves.asm','text/maps/CeruleanGym.asm','scripts/CeruleanGym.asm',
       'engine/gym_leader_rewards.asm','data/moves.asm','text/move_names.asm')

def deny(title,rel,before,after):
 with TemporaryDirectory(prefix='ref372f_fault_') as td:
  d=Path(td)
  for f in FILES:
   q=d/f;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/f,q)
  shutil.copytree(ROOT/'data/baseStats',d/'data/baseStats')
  q=d/rel;s=q.read_text();assert before in s,(title,rel,'missing source')
  q.write_text(s.replace(before,after,1))
  try:audit(d)
  except AssertionError:
   print('PASS caught:',title);return
  raise AssertionError('did not reject '+title)

def main():
 deny('lose original Cubone learner','data/baseStats/cubone.asm','tmlearn 9,10,11,12','tmlearn 9,10,12')
 deny('grant original Nidoran_F illegally','data/baseStats/nidoranf.asm','tmlearn 9,10,13,14,16','tmlearn 9,10,11,13,14,16')
 deny('grant newborn Cleffa illegally','data/baseStats/cleffa.asm','tmlearn 9,10,13,14,16','tmlearn 9,10,11,13,14,16')
 deny('lose later inherited Blissey','data/baseStats/blissey.asm','tmlearn 9,10,11','tmlearn 9,10')
 deny('grant newer Chinchou illegally','data/baseStats/chinchou.asm','tmlearn 9,10,12','tmlearn 9,10,11,12')
 deny('TM11 map slips back to Water Pulse','data/tms.asm','db BUBBLEBEAM  ; Misty Prize','db WATER_PULSE  ; Misty Prize')
 deny('Misty dialogue still says Water Pulse','text/maps/CeruleanGym.asm','line "BubbleBeam!"','line "Water Pulse!"')
 deny('TM11 gym gift removed','engine/gym_leader_rewards.asm','EVENT_GOT_TM11','EVENT_GOT_TM12')
 deny('TM12 Water Gun overwritten','data/tms.asm','db WATER_GUN    ; Mt Moon','db MUDDY_WATER ; Mt Moon')
 deny('Water Pulse learned by level-up removed','data/evos_moves.asm','level_move 25,WATER_PULSE','level_move 25,SPLASH')
 deny('version accidentally reset','data/game_version.asm',current_dev_label(ROOT),'REF-372E@')
 print('PASS 11 negative injections')
if __name__=='__main__':main()
