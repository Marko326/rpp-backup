from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_native_audit import NativeCPU,audit,roster,memory,output,BUILD,MATCH,READ,PARTY,SIDECAR_PTR,PARTY_PTR,CODE
from ref414_species_storage_audit import pack

class SpeciesNative414D(unittest.TestCase):
    def test_native_source_model(self):
        self.assertGreater(sum(audit(ROOT).values()),4000)
    def test_same_low_different_high_roundtrip(self):
        cpu=NativeCPU(ROOT); pairs=[(1,11),(1,27)]
        native=roster(0,pairs)
        result=cpu.run(BUILD,a=0,b=SIDECAR_PTR>>8,c=SIDECAR_PTR&255,record=bytes(44),roster=native,extra_mem=memory(SIDECAR_PTR,b'\x0b\x1b'))
        self.assertFalse(result[3]); self.assertEqual(output(result),pack(0,pairs))
        for slot,want in ((0,1),(1,257)):
            result=cpu.run(READ,a=0,c=slot,record=pack(0,pairs),roster=native)
            self.assertEqual((result[0],result[3]),(want,False))
    def test_detect_native_struct_mismatch_even_with_valid_crc(self):
        cpu=NativeCPU(ROOT); native=roster(1,[(1,16)])
        native[22]=2
        result=cpu.run(READ,a=1,c=0,record=pack(1,[(1,16)]),roster=native)
        self.assertEqual((result[0],result[2],result[3]),(0,0,True))
    def test_injected_missing_struct_check_is_observable(self):
        src=(ROOT/CODE).read_text().replace('    jr nz, .bad\n    inc hl\n    inc hl','    jr nz, .good\n    inc hl\n    inc hl',1)
        cpu=NativeCPU(ROOT,src); native=roster(0,[(1,16)]);native[8]=2
        self.assertFalse(cpu.run(MATCH,a=0,record=pack(0,[(1,16)]),roster=native)[3])
