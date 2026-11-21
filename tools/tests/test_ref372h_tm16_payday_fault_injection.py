#!/usr/bin/env python3
"""REF-372: catch false Pay Day learners, dropped inheritance, and TM regressions."""
from pathlib import Path
from ref372_policy_version import current_dev_label
from tempfile import TemporaryDirectory
import shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372h_tm16_payday_policy import audit
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/pokedex_order.asm','data/evos_moves.asm','data/tms.asm','data/moves.asm','data/game_version.asm')

def reject(label,rel,before,after):
    with TemporaryDirectory(prefix='ref372h_fault_') as d:
        root=Path(d)
        for name in FILES:
            dst=root/name;dst.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(ROOT/name,dst)
        p=root/rel
        old=p.read_text();assert before in old,(label,'fixture missing')
        p.write_text(old.replace(before,after,1))
        try:audit(root)
        except AssertionError:
            print('PASS blocked:',label)
            return
        raise AssertionError('regression was accepted: '+label)

def main():
    reject('Persian missing inheritance','data/evos_moves.asm','\tlevel_move 30,PAY_DAY ; REF-372: MEOWTH forward inheritance; Gold Persian learns Pay Day\n','')
    reject('Persian wrong level','data/evos_moves.asm','level_move 30,PAY_DAY ; REF-372','level_move 32,PAY_DAY ; REF-372')
    reject('Meowth loses source','data/evos_moves.asm','level_move 30,PAY_DAY\n','level_move 30,SLASH\n')
    reject('Zigzagoon loses move','data/evos_moves.asm','level_move 19,PAY_DAY ; Covet','level_move 19,SHADOW_BALL ; Covet')
    reject('duplicate Persian move','data/evos_moves.asm','level_move 32,POWER_GEM','level_move 32,PAY_DAY')
    reject('TM02 overwritten','data/tms.asm','db DRAGON_CLAW  ; Rocket Hideout','db RAZOR_WIND  ; Rocket Hideout')
    reject('TM16 overwritten','data/tms.asm','db IRON_TAIL    ; Route 12','db PAY_DAY      ; Route 12')
    reject('TM21 overwritten','data/tms.asm','db GIGA_DRAIN   ; Erika Prize','db MEGA_DRAIN   ; Erika Prize')
    reject('TM01 overwritten','data/tms.asm','db MEGA_PUNCH   ; Safari Zone','db DYNAMICPUNCH ; Safari Zone')
    reject('version regressed','data/game_version.asm',current_dev_label(ROOT),'REF-372G@')
    print('PASS REF-372: 10 negative injections blocked')

if __name__=='__main__':main()
