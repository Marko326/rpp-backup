#!/usr/bin/env python3
"""REF-372 fault injection; prove move, learning, inheritance and machine regressions fail."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372m_tm43_tm49_policy import audit,NEW_LINES
from ref372_policy_version import current_dev_label
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/pokedex_order.asm','data/evos_moves.asm','data/tms.asm','data/moves.asm','data/game_version.asm')

def reject(label:str, rel:str, before:str, after:str):
    with TemporaryDirectory(prefix='ref372m_bad_') as temp:
        root=Path(temp)
        for name in FILES:
            destination=root/name
            destination.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/name,destination)
        target=root/rel
        text=target.read_text()
        assert before in text,(label,'missing fixture')
        target.write_text(text.replace(before,after,1))
        try: audit(root)
        except AssertionError:
            print('PASS reject',label)
            return
        raise AssertionError('NOT rejected: '+label)

def main():
    for label,line in [('Sky Attack',NEW_LINES[0]),('Tri Attack',NEW_LINES[1])]:
        reject('missing '+label,'data/evos_moves.asm',line,'')
        reject('duplicate '+label,'data/evos_moves.asm',line,line+line)
    reject('wrong Sky Attack level','data/evos_moves.asm',NEW_LINES[0],NEW_LINES[0].replace('65,SKY_ATTACK','66,SKY_ATTACK'))
    reject('wrong Tri Attack level','data/evos_moves.asm',NEW_LINES[1],NEW_LINES[1].replace('75,TRI_ATTACK','76,TRI_ATTACK'))
    reject('unapproved Sky Attack learner','data/evos_moves.asm','level_move 55,WHIRLWIND ; REF-372','level_move 55,SKY_ATTACK ; REF-372')
    reject('unapproved Tri Attack learner','data/evos_moves.asm','level_move 55,WHIRLWIND ; REF-372','level_move 55,TRI_ATTACK ; REF-372')
    reject('TM43 replaced','data/tms.asm','db DARK_PULSE','db SKY_ATTACK')
    reject('TM49 replaced','data/tms.asm','db DAZZLINGLEAM','db TRI_ATTACK')
    reject('existing Zapdos Sky Attack removed','data/evos_moves.asm','level_move 78,SKY_ATTACK','level_move 78,THUNDER')
    reject('existing Dodrio Tri Attack removed','data/evos_moves.asm','level_move 22,TRI_ATTACK','level_move 22,PECK')
    reject('version rollback','data/game_version.asm',current_dev_label(ROOT),'REF-372L@')
    print('PASS REF-372 13 injected regressions rejected')

if __name__=='__main__':main()
