from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from ref414_species_identity_audit import audit, SourceCPU, symbols, CODE, DECODE, ENCODE, RESOLVE, hl


class SpeciesIdentity414A(unittest.TestCase):
    def test_all_codec_inputs_and_closed_runtime(self):
        counts, consumers = audit(ROOT)
        self.assertEqual(sum(counts.values()), 263552)
        self.assertGreater(len(consumers), 50)

    def test_missing_high_bit_is_detected(self):
        s = (ROOT / CODE).read_text().replace('    inc h\n', '    ld h, 0\n', 1)
        r, carry = SourceCPU(s, symbols(ROOT)).run(DECODE, a=1, c=16)
        self.assertFalse(carry)
        self.assertNotEqual(hl(r), 0x101)

    def test_gate_rejects_high_and_unregistered(self):
        cpu = SourceCPU((ROOT / CODE).read_text(), symbols(ROOT))
        for a, c in ((1, 16), (209, 0), (249, 0), (250, 0), (255, 16), (0, 16)):
            r, carry = cpu.run(RESOLVE, a=a, c=c)
            self.assertTrue(carry)
            self.assertEqual(hl(r), 0)

    def test_encode_preserves_move_bits_and_invalid_flags(self):
        cpu = SourceCPU((ROOT / CODE).read_text(), symbols(ROOT))
        r, carry = cpu.run(ENCODE, hl=0x101, c=0x0b)
        self.assertFalse(carry)
        self.assertEqual((r['a'], r['c']), (1, 0x1b))
        r, carry = cpu.run(ENCODE, hl=0x101, c=0x80)
        self.assertTrue(carry)
        self.assertEqual(r['c'], 0x80)
