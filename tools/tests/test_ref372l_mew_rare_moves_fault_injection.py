#!/usr/bin/env python3
"""REF-372: mutation tests for Mew, other rare-move learners, and next TM mapping."""
from pathlib import Path
from ref372_policy_version import current_dev_label
from tempfile import TemporaryDirectory
import shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372l_mew_rare_moves_policy import audit,NEW_LINES
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/evos_moves.asm','data/tms.asm','data/moves.asm','data/game_version.asm','data/pokedex_order.asm')

def reject(name,rel,old,new):
    with TemporaryDirectory(prefix='ref372l_bad_') as tmp:
        root=Path(tmp)
        for f in FILES:
            dest=root/f;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/f,dest)
        p=root/rel;s=p.read_text();assert old in s,(name,'bad fixture');p.write_text(s.replace(old,new,1))
        try:audit(root)
        except AssertionError:
            print('PASS rejected:',name);return
        raise AssertionError('NOT rejected: '+name)

def main():
    for i,m in enumerate(('EGG_BOMB','SOFTBOILED')):
        l=NEW_LINES[i]
        reject('Mew missing '+m,'data/evos_moves.asm',l,'')
        reject('Mew wrong level '+m,'data/evos_moves.asm',l,l.replace(('41' if i==0 else '45'),('42' if i==0 else '46'),1))
        reject('Mew duplicate '+m,'data/evos_moves.asm',l,l+l)
    reject('unapproved Pokemon Egg Bomb','data/evos_moves.asm','level_move 55,WHIRLWIND ; REF-372','level_move 55,EGG_BOMB ; REF-372')
    reject('unapproved Pokemon Softboiled','data/evos_moves.asm','level_move 55,WHIRLWIND ; REF-372','level_move 55,SOFTBOILED ; REF-372')
    reject('Chansey loses Softboiled','data/evos_moves.asm','level_move 16,SOFTBOILED','level_move 16,ABSORB')
    reject('TM37 replaced','data/tms.asm','db FLAMETHROWER','db EGG_BOMB')
    reject('TM41 replaced','data/tms.asm','db AERIAL_ACE','db SOFTBOILED')
    reject('TM43 replaced','data/tms.asm','db DARK_PULSE','db SKY_ATTACK')
    reject('TM49 replaced','data/tms.asm','db DAZZLINGLEAM','db TRI_ATTACK')
    reject('version rollback','data/game_version.asm',current_dev_label(ROOT),'REF-372K@')
    print('PASS REF-372 14 injected faults rejected')
if __name__=='__main__':main()
