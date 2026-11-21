#!/usr/bin/env python3
"""REF-372 TM01 negative-injection gate; each deliberate regression must be rejected."""
from pathlib import Path
from ref372_policy_version import current_dev_label
from tempfile import TemporaryDirectory
import shutil
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_ref372g_tm01_megapunch_policy import audit

ROOT = Path(__file__).resolve().parents[2]
FILES = ('data/pokedex_order.asm', 'data/evos_moves.asm', 'data/tms.asm',
         'data/moves.asm', 'data/game_version.asm',
         'text/maps/SilphCo2F.asm', 'engine/menu/item_descriptions.asm')


def must_reject(name, rel, old, new):
    with TemporaryDirectory(prefix='ref372g_fault_') as td:
        root = Path(td)
        for f in FILES:
            p = root / f
            p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / f, p)
        shutil.copytree(ROOT / 'data/baseStats', root / 'data/baseStats')
        p = root / rel
        s = p.read_text()
        assert old in s, ('test fixture drifted', name, rel, old)
        p.write_text(s.replace(old, new, 1))
        try:
            audit(root)
        except AssertionError:
            print('PASS caught:', name)
            return
        raise AssertionError('gate failed to catch: ' + name)


def main():
    must_reject('lose Gen I original Charmander', 'data/baseStats/charmander.asm',
                'tmlearn 1,', 'tmlearn ',)
    must_reject('illegal Gen I Sandshrew', 'data/baseStats/sandshrew.asm',
                'tmlearn 3,', 'tmlearn 1,3,')
    must_reject('reverse-inherit baby Cleffa', 'data/baseStats/cleffa.asm',
                'tmlearn 5,6,8', 'tmlearn 1,5,6,8')
    must_reject('lose Blissey inherited licence', 'data/baseStats/blissey.asm',
                'tmlearn 1,5,', 'tmlearn 5,')
    must_reject('illegal alternate evolution Slowking', 'data/baseStats/slowking.asm',
                'tmlearn 5,6,8', 'tmlearn 1,5,6,8')
    must_reject('TM01 slips to DynamicPunch', 'data/tms.asm',
                'db MEGA_PUNCH   ; Safari Zone', 'db DYNAMICPUNCH ; Safari Zone')
    must_reject('TM11 BubbleBeam overwritten', 'data/tms.asm',
                'db BUBBLEBEAM  ; Misty Prize', 'db WATER_PULSE  ; Misty Prize')
    must_reject('TM21 Giga Drain overwritten', 'data/tms.asm',
                'db GIGA_DRAIN   ; Erika Prize', 'db MEGA_DRAIN   ; Erika Prize')
    must_reject('Silph text still says DynamicPunch', 'text/maps/SilphCo2F.asm',
                'line "Mega Punch!"', 'line "DynamicPunch!"')
    must_reject('version rollback', 'data/game_version.asm',
                f'db "{current_dev_label(ROOT)}"', 'db "REF-372F@"')
    print('PASS REF-372: 10 injected regressions rejected')


if __name__ == '__main__':
    main()
