from pathlib import Path
import sys
import unittest
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'tools'))
from ref414_species_storage_audit import CPU, audit, pack, seal, VALID, MATCH, READ

class SpeciesStorage414B(unittest.TestCase):
    def test_record_and_shift_source_model(self):
        counts=audit(ROOT)
        self.assertEqual(sum(counts.values()),8519)
    def test_high_bit_and_legacy_identity_are_distinct(self):
        cpu=CPU(ROOT); record=pack(0,[(1,0x0b),(1,0x1b)])
        for i,want in ((0,1),(1,257)):
            h,_,c,bad,*_=cpu.run(READ,a=0,c=i,record=record)
            self.assertFalse(bad); self.assertEqual(h,want); self.assertEqual(c,0x0b|(i<<4))
    def test_resealed_wrong_roster_is_rejected(self):
        cpu=CPU(ROOT); record=pack(1,[(2,16)])
        self.assertFalse(cpu.run(VALID,a=1,record=record)[3])
        self.assertTrue(cpu.run(MATCH,a=1,record=record,roster=bytes([1,1,255]))[3])
    def test_corrupt_high_flag_never_returns_alias(self):
        cpu=CPU(ROOT); record=bytearray(pack(0,[(1,16)]));record[3]^=16
        h,_,_,bad,*_=cpu.run(READ,a=0,c=0,record=record)
        self.assertTrue(bad);self.assertEqual(h,0)
