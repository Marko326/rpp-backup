#!/usr/bin/env python3
"""REF-372 targeted negative regression tests: 10 deliberate invalid changes must be rejected."""
from pathlib import Path
from ref372_policy_version import current_dev_label
from tempfile import TemporaryDirectory
import shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372i_tm20_tm23_policy import audit
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/pokedex_order.asm','data/evos_moves.asm','data/tms.asm','data/moves.asm','data/game_version.asm')

def reject(label,rel,before,after):
    with TemporaryDirectory(prefix='ref372i_fault_') as d:
        root=Path(d)
        for name in FILES:
            dst=root/name; dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,dst)
        p=root/rel;source=p.read_text()
        assert before in source,(label,'fixture absent')
        p.write_text(source.replace(before,after,1))
        try:audit(root)
        except AssertionError:
            print('PASS blocked:',label)
            return
        raise AssertionError('failed to reject: '+label)

def main():
    reject('Primeape missing Rage','data/evos_moves.asm','\tlevel_move 28,RAGE ; REF-372','\tlevel_move 28,LEER ; REF-372')
    reject('Primeape Rage wrong level','data/evos_moves.asm','level_move 28,RAGE ; REF-372','level_move 27,RAGE ; REF-372')
    reject('Reverse inheritance to Mankey','data/evos_moves.asm','level_move 29,FEINT_ATTACK ; Punishment → new move','level_move 29,RAGE ; Punishment → new move')
    reject('Growlithe missing Dragon Rage','data/evos_moves.asm','level_move 27,DRAGON_RAGE ; REF-372: Red TM23 original learner\n','level_move 27,LEER ; REF-372: Red TM23 original learner\n')
    reject('Arcanine missing forward Dragon Rage','data/evos_moves.asm','level_move 27,DRAGON_RAGE ; REF-372: Red TM23 original learner; Growlithe inherits forward','level_move 27,LEER ; REF-372: Red TM23 original learner; Growlithe inherits forward')
    reject('Mew missing Dragon Rage','data/evos_moves.asm','level_move 25,DRAGON_RAGE ; REF-372: Red TM23 original learner','level_move 25,LEER ; REF-372: Red TM23 original learner')
    reject('Unapproved Gen I Dragon Rage species','data/evos_moves.asm','level_move 19,MEGA_PUNCH ; Swagger → RBY TM Move','level_move 19,DRAGON_RAGE ; Swagger → RBY TM Move')
    reject('TM20 replaced with Rage','data/tms.asm','db METAL_CLAW   ; Route 15','db RAGE         ; Route 15')
    reject('TM23 replaced with Dragon Rage','data/tms.asm','db DRAGONBREATH ; Victory Road','db DRAGON_RAGE ; Victory Road')
    reject('version backtracked','data/game_version.asm',current_dev_label(ROOT),'REF-372H@')
    print('PASS REF-372: 10 negative injected regressions rejected')
if __name__=='__main__':main()
