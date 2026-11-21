#!/usr/bin/env python3
"""REF-372: verify the targeted policy really rejects 10 independent defects."""
from pathlib import Path
from ref372_policy_version import current_dev_label
from tempfile import TemporaryDirectory
import shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372j_tm30_teleport_policy import audit,INSERT_LINE
ROOT=Path(__file__).resolve().parents[2]
FILES=('data/pokedex_order.asm','data/evos_moves.asm','data/tms.asm','data/moves.asm','data/game_version.asm','engine/menu/start_sub_menus.asm')
def reject(label,relative,before,after):
    with TemporaryDirectory(prefix='ref372j_bad_') as d:
        root=Path(d)
        for name in FILES:
            dest=root/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,dest)
        path=root/relative;original=path.read_text()
        assert before in original,(label,'fixture absent')
        path.write_text(original.replace(before,after,1))
        try:audit(root)
        except AssertionError:
            print('PASS rejected',label)
            return
        raise AssertionError('not rejected: '+label)

def main():
    reject('Porygon2 missing Teleport','data/evos_moves.asm',INSERT_LINE,'',)
    # Dropping first identical J insertion from the file is Porygon2; PorygonZ is a distinct later block.
    src=(ROOT/'data/evos_moves.asm').read_text();assert src.count(INSERT_LINE)==2
    second=src.index(INSERT_LINE,src.index(INSERT_LINE)+len(INSERT_LINE))
    second_block=src.index('Mon172_EvosMoves:')
    assert second>second_block
    reject('PorygonZ missing Teleport','data/evos_moves.asm',INSERT_LINE+'\tlevel_move 1,AMNESIA ; Nasty Plot → similar move ; evolution move', '\tlevel_move 1,AMNESIA ; Nasty Plot → similar move ; evolution move')
    reject('Porygon2 Teleport changed to lvl5','data/evos_moves.asm',INSERT_LINE,'\tlevel_move 5,TELEPORT ; REF-372: inherit Porygon level-1 Teleport on forward evolution\n')
    reject('Porygon source removed','data/evos_moves.asm','level_move 1,TELEPORT ; Sharpen → RBY TM move','level_move 1,SHARPEN ; Sharpen → RBY TM move')
    reject('Abra source removed','data/evos_moves.asm','level_move 1,TELEPORT\n','level_move 1,CONFUSION\n')
    reject('Unapproved Teleport on another species','data/evos_moves.asm','level_move 14,RAGE','level_move 14,TELEPORT')
    reject('TM30 replaced with Teleport','data/tms.asm','db SHADOW_BALL  ; Route 9','db TELEPORT     ; Route 9')
    reject('Teleport field selection removed','engine/menu/start_sub_menus.asm','.teleport\n','.telepurt\n')
    reject('Teleport identity altered','data/moves.asm','TELEPORT,     SWITCH_AND_TELEPORT_EFFECT','TELEPORT,     NO_ADDITIONAL_EFFECT')
    reject('Version rollback','data/game_version.asm',current_dev_label(ROOT),'REF-372I@')
    print('PASS REF-372: 10 targeted negative tests')
if __name__=='__main__':main()
