from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_metadata_audit import audit, MetadataCPU, CODE, TO, BACK, BIT, LOC

def test_metadata_exhaustive():
    c=audit(ROOT)
    assert sum(c.values())==201204

def test_high_identity_never_aliases_low():
    cpu=MetadataCPU(ROOT)
    assert cpu.run(TO,hl=0x101)[0]==250
    assert cpu.run(TO,hl=1)[0]==1
    assert cpu.run(LOC,hl=0x101,a=0)[3]
    assert not cpu.run(LOC,hl=1,a=0)[3]

def test_ordinal_boundary_and_dex_bits():
    cpu=MetadataCPU(ROOT)
    assert cpu.run(BACK,hl=250)[0]==0x101
    assert cpu.run(BACK,hl=498)[0]==0x1f9
    assert cpu.run(BACK,hl=499)[3]
    assert cpu.run(BIT,hl=0x118)[:4:2]==(34,1) # planned ordinal 273
    assert cpu.run(BIT,hl=0x1f9)[:4:2]==(62,2)

def test_bad_high_guard_mutation():
    s=(ROOT/CODE).read_text().replace('    jr nz,.invalid\n    ld a,l\n    and a\n    jr z,.invalid\n    cp SPECIES_IDENTITY_LEGACY_COUNT + 1','    nop\n    ld a,l\n    and a\n    jr z,.invalid\n    cp SPECIES_IDENTITY_LEGACY_COUNT + 1')
    # Replacing guard with a valid no-effect instruction models the bug.
    s=s.replace('    nop\n','    ld a,a\n')
    assert s!=(ROOT/CODE).read_text()
    assert not MetadataCPU(ROOT,s).run(LOC,hl=0x101,a=0)[3]
