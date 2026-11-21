#!/usr/bin/env python3
"""REF-372 negative fault injection for preserved TM35/36 and Selfdestruct inheritance."""
from __future__ import annotations
from pathlib import Path
from ref372_policy_version import current_dev_label
from tempfile import TemporaryDirectory
import shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372k_tm35_tm36_policy import audit,INSERT_LINE
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/pokedex_order.asm','data/evos_moves.asm','data/tms.asm','data/moves.asm',
       'data/game_version.asm','text/maps/CinnabarLab3.asm','text/maps/PewterGym_2.asm')

def reject(label:str,rel:str,before:str,after:str):
    with TemporaryDirectory(prefix='ref372k_bad_') as tmp:
        root=Path(tmp)
        for name in FILES:
            dest=root/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,dest)
        dest=root/rel;s=dest.read_text()
        assert before in s,(label,'fixture missing')
        dest.write_text(s.replace(before,after,1))
        try:
            audit(root)
        except AssertionError:
            print('PASS rejected:',label)
            return
        raise AssertionError('NOT rejected: '+label)

def main():
    reject('Exeggutor missing Selfdestruct','data/evos_moves.asm',INSERT_LINE,'')
    reject('Exeggutor wrong level','data/evos_moves.asm',INSERT_LINE,INSERT_LINE.replace('17,SELFDESTRUCT','21,SELFDESTRUCT'))
    reject('Duplicate Selfdestruct','data/evos_moves.asm',INSERT_LINE,INSERT_LINE+INSERT_LINE)
    reject('Exeggcute loses source','data/evos_moves.asm','level_move 17,SELFDESTRUCT ; Bullet Seed now starts at level 1','level_move 17,ROCK_TOMB ; Bullet Seed now starts at level 1')
    reject('Unapproved Selfdestruct learner','data/evos_moves.asm','level_move 55,WHIRLWIND ; REF-372','level_move 55,SELFDESTRUCT ; REF-372')
    reject('Gold Metronome family missing','data/evos_moves.asm','level_move 5,METRONOME','level_move 5,ROCK_TOMB')
    reject('Baby reverse Metronome forced','data/evos_moves.asm','level_move 7,SING','level_move 7,METRONOME')
    reject('TM35 wrongly reverted','data/tms.asm','db ANCIENTPOWER','db METRONOME')
    reject('TM36 wrongly reverted','data/tms.asm','db ROCK_TOMB','db SELFDESTRUCT')
    reject('Lab TM35 explanation desynchronized','text/maps/CinnabarLab3.asm','AncientPower!','Metronome!')
    reject('Gym reward explanation desynchronized','text/maps/PewterGym_2.asm','Rock Tomb','Selfdestruct')
    reject('Version rollback','data/game_version.asm',current_dev_label(ROOT),'REF-372J@')
    print('PASS REF-372: 12 targeted faults rejected')

if __name__=='__main__':main()
