"""Mutation tests for ESCAPE-01 source / gate / save / landing safety."""
from pathlib import Path
import shutil
import tempfile
import unittest
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_escape_374g_audit import audit
ROOT=Path(__file__).resolve().parents[2]

class TestEscape374G(unittest.TestCase):
    def test_current(self):self.assertEqual(audit(ROOT),[])
    def test_eight_negative_mutations(self):
        replacements=[
            ('engine/fly_town_map_helpers.asm','jp nc, SoftReset','jr nc, .ordinaryFly365'),
            ('engine/items/items.asm','callab JohtoEscapeAllowed374G','callab JohtoEscapeIsTarget374G'),
            ('engine/johto_escape_374g.asm','bit 6, a','bit 5, a'),
            ('engine/johto_escape_374g.asm','and $f1','and $00'),
            ('engine/johto_escape_374g.asm','cp 4 ; Ruins outside south','cp 5 ; Ruins outside south'),
            ('engine/johto_escape_374g.asm','FLYWARP_DATA JOHTO_ROUTE_32_WIDTH, 80, 6','FLYWARP_DATA JOHTO_ROUTE_32_WIDTH, 79, 6'),
            ('engine/johto_escape_374g.asm','cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID\n    jr nz, .deny','cp JOHTO_BURNED_TOWER_1F_LOCAL_ID\n    jr nz, .deny'),
            ('engine/johto_pilot_runtime.asm','callab JohtoEscapeRememberOutdoorSource374G','callab JohtoEscapeAllowed374G'),
            ('engine/johto_escape_374g.asm','cp $20\n    jp nz, .deny','cp $30\n    jp nz, .deny'),
            ('engine/johto_escape_374g.asm','ret z ; the old exterior is authoritative on return stairs','nop ; mutated source overwrite'),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            t=Path(tmp)
            for rel,_,_ in replacements:
                p=t/rel;p.parent.mkdir(parents=True,exist_ok=True)
                if not p.exists():shutil.copy2(ROOT/rel,p)
            # Use source files from the real root for all other files. The
            # audit consumes a finite list, so symlink needed source paths.
            needed=('main.asm','data/game_version.asm','constants/event_constants.asm',
                    'engine/johto_pilot_runtime.asm','engine/johto_escape_374g.asm',
                    'engine/fly_town_map_helpers.asm','engine/items/items.asm')
            for rel in needed:
                p=t/rel;p.parent.mkdir(parents=True,exist_ok=True)
                if not p.exists():p.symlink_to(ROOT/rel)
            (t/'maps').symlink_to(ROOT/'maps')
            for rel,old,new in replacements:
                p=t/rel
                s=p.read_text()
                self.assertIn(old,s,rel)
                p.write_text(s.replace(old,new,1))
                self.assertTrue(audit(t),f'negative mutation was not rejected: {rel} {old}')
                p.write_text(s)

if __name__=='__main__':unittest.main()
