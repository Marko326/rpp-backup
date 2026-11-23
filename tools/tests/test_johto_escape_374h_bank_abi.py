"""Catch the exact REF-374G regression and bad farcall parameter fixes."""
from pathlib import Path
import shutil
import tempfile
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_escape_374h_bank_abi_audit import audit
ROOT=Path(__file__).resolve().parents[2]

class TestEscape374H(unittest.TestCase):
    def test_current_abi(self):
        self.assertEqual(audit(ROOT), [])

    def test_old_ref374g_is_rejected(self):
        # Reconstruct the old register bug in a portable source-only fixture.
        needed = ('engine/johto_pilot_runtime.asm','engine/johto_escape_374g.asm',
                  'macros/asm_macros.asm','home.asm','engine/items/items.asm','data/game_version.asm')
        with tempfile.TemporaryDirectory() as t:
            r=Path(t)
            for name in needed:
                target=r/name;target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT/name,target)
            caller=r/'engine/johto_pilot_runtime.asm'
            code=caller.read_text().replace('push de\n    ld d, c\n    ld e, [hl]','ld e, [hl]',1).replace('callab JohtoEscapeRememberOutdoorSource374G\n    pop de','callab JohtoEscapeRememberOutdoorSource374G',1)
            caller.write_text(code)
            helper=r/'engine/johto_escape_374g.asm'
            code=helper.read_text(); a=code.index('JohtoEscapeRememberOutdoorSource374G::');b=code.index('JohtoEscapeIsTarget374G::')
            code=code[:a]+code[a:b].replace('ld a, d','ld a, c')+code[b:]
            helper.write_text(code)
            failures=audit(r)
            self.assertTrue(any('wrong source/target register' in f for f in failures))
            self.assertTrue(any('clobbered C' in f for f in failures))

    def test_eight_abi_regressions(self):
        replacements = [
          ('engine/johto_pilot_runtime.asm','ld d, c\n    ld e, [hl]', 'ld d, b\n    ld e, [hl]'),
          ('engine/johto_pilot_runtime.asm','push de\n    ld d, c', 'push bc\n    ld d, c'),
          ('engine/johto_pilot_runtime.asm','callab JohtoEscapeRememberOutdoorSource374G\n    pop de', 'callab JohtoEscapeRememberOutdoorSource374G\n    pop bc'),
          ('engine/johto_pilot_runtime.asm','ld d, c\n    ld e, [hl]', 'ld d, c\n    ld e, c'),
          ('engine/johto_escape_374g.asm','ld a, d\n    cp JOHTO_ILEX_AZALEA_GATE_LOCAL_ID','ld a, c\n    cp JOHTO_ILEX_AZALEA_GATE_LOCAL_ID'),
          ('engine/johto_escape_374g.asm','ld a, d\n    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID','ld a, c\n    cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID'),
          ('macros/asm_macros.asm','rst $18 ; rst $18 jumps to Bankswitch in home.asm','rst $28 ; invalid farcall mock'),
          ('home.asm','ld bc,.Return','ld de,.Return'),
        ]
        required = {'engine/johto_pilot_runtime.asm','engine/johto_escape_374g.asm',
                    'macros/asm_macros.asm','home.asm','engine/items/items.asm','data/game_version.asm'}
        with tempfile.TemporaryDirectory() as t:
            r=Path(t)
            for name in required:
                p=r/name;p.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(ROOT/name,p)
            for name,before,after in replacements:
                f=r/name;s=f.read_text()
                self.assertIn(before,s,name)
                if name == 'macros/asm_macros.asm':
                    # callba has the same rst instruction and appears first.
                    head, marker, body = s.partition('callab: MACRO')
                    self.assertIn(before, body)
                    changed = head + marker + body.replace(before,after,1)
                else:
                    changed = s.replace(before,after,1)
                f.write_text(changed)
                self.assertTrue(audit(r),f'mutation escaped audit: {name}: {before}')
                f.write_text(s)

if __name__=='__main__':unittest.main()
