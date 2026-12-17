"""REF-415A: source-level real party save-hook models, no MBC/ROM emulation.
Native copy is staged by the fixture at the same point as actual SaveSAV2.
"""
import binascii
from pathlib import Path
from test_ref414_high_snapshot import (
    make_cpu, run, get, PARTY_HEADER, BOX_HEADER, DAY_HEADER, LEGACY, MAGIC0,
    MAGIC1, CHECKSUM, LIVE_NATIVE, LEARNING, STATUS, ACTIVE, RECORD_PTR, ROSTER_PTR,
)
from ref414_species_storage_audit import FLAG_PTR, pack
from ref414_species_native_audit import memory, roster

ROOT=Path(__file__).resolve().parents[2]
BEGIN='InvalidatePartySpeciesSnapshot414E'
FLAGS='SavePartyMoveFlags415A'
SEAL='CommitPartySnapshot415A'
VALIDATE='ValidateHighPartySnapshot415A'
RESTORE='RestorePartySnapshot415A'
HIGH_RESTORE='RestoreValidatedHighPartyFlags415A'
GUARD='RejectHighSpeciesMainSave414M'


def fixture(pairs, unused=0):
    native=roster(0,pairs)+bytes(range(132))
    assert len(native)==404
    side=bytes(f for _,f in pairs).ljust(6,bytes([unused]))
    return (memory(LIVE_NATIVE,native)|memory(ROSTER_PTR,native)|memory(FLAG_PTR,side)|
        memory(PARTY_HEADER,bytes(12))|memory(RECORD_PTR,bytes(44))|
        memory(LEGACY,bytes(9))|{LEARNING:7,STATUS:8,ACTIVE:9}, bytes(native),side)


def save(cpu, m):
    trace=[]
    m=run(cpu,BEGIN,m,write_trace=trace)[4]
    # The existing SaveSAV2 copies the entire native party block here.
    m=run(cpu,FLAGS,m,write_trace=trace)[4]
    out=run(cpu,SEAL,m,write_trace=trace)
    return out,trace


def test_high_party_actual_hooks_preserve_full_identity_and_crc():
    cpu=make_cpu()
    for slot in range(6):
        for low in (1,2):
            pairs=[(1,11),(2,3),(208,15),(1,0),(2,8),(1,7)]
            pairs[slot]=(low,16|(slot+low))
            m,native,side=fixture(pairs)
            out,trace=save(cpu,m); saved=out[4]
            record=pack(0,pairs)
            assert not out[3]
            assert get(saved,RECORD_PTR,44)==record
            assert get(saved,PARTY_HEADER,4)==b'\xe5\x4d'+binascii.crc_hqx(native+record,0xffff).to_bytes(2,'little')
            assert get(saved,LEGACY,6)==bytes(v&15 for v in side)
            assert (saved[MAGIC0],saved[MAGIC1])==(0xd5,0x6a)
            assert trace[:2]==[(PARTY_HEADER+1,0x4d),(PARTY_HEADER,0xe6)]
            assert trace[-1]==(PARTY_HEADER,0xe5)
            assert not run(cpu,VALIDATE,saved)[3]
            # Validate and restore codec separately; actual gate remains shut.
            changed=saved|memory(FLAG_PTR,b'\xaa'*6)
            restored=run(cpu,HIGH_RESTORE,changed)[4]
            assert get(restored,FLAG_PTR,6)==side
            assert (restored[LEARNING],restored[STATUS],restored[ACTIVE])==(0,0,0)
            for label in (GUARD,RESTORE,'AuthorizeHighPartyLoad415A'):
                writes=[]; bad=run(cpu,label,changed,write_trace=writes)
                assert bad[3] and not writes
            assert get(saved,ROSTER_PTR,404)==native


def test_legacy_save_is_byte_identical_and_unused_high_bit_not_published():
    cpu=make_cpu()
    for pairs in ([],[(1,0)],[(152,11),(208,15)],[(i+1,i) for i in range(6)]):
        m,native,side=fixture(pairs)
        legacy=run(cpu,'SaveLegacyPartyMoveFlags414E',m)[4]
        legacy=run(cpu,'CommitPartySpeciesSnapshot414E',legacy)[4]
        out,_=save(cpu,m); saved=out[4]
        assert saved==legacy
        assert not run(cpu,GUARD,saved)[3]
        restored=run(cpu,RESTORE,saved|memory(FLAG_PTR,b'\xff'*6))
        assert not restored[3] and get(restored[4],FLAG_PTR,6)==side
    m,_,_=fixture([(1,0)],unused=16)
    out,_=save(cpu,m)
    assert not run(cpu,GUARD,out[4])[3]
    assert not run(cpu,'IsHighPartySave415A',out[4])[3]


def test_high_pending_and_corrupt_signatures_never_fall_back_to_legacy():
    cpu=make_cpu();m,_,_=fixture([(1,0),(1,31),(2,16)])
    pending=run(cpu,BEGIN,m)[4]
    assert get(pending,PARTY_HEADER,2)==b'\xe6\x4d'
    assert run(cpu,GUARD,pending)[3]
    out,_=save(cpu,m); saved=out[4]
    # Either marker is enough to fail closed; no valid low interpretation.
    for addr in (PARTY_HEADER,PARTY_HEADER+1,PARTY_HEADER+2,MAGIC0,MAGIC1,CHECKSUM,LEGACY+1,RECORD_PTR+3,ROSTER_PTR+403):
        bad=saved.copy(); bad[addr]^=1
        assert run(cpu,'IsHighPartySave415A',bad)[3]
        for label in (VALIDATE,RESTORE,GUARD,HIGH_RESTORE):
            writes=[];result=run(cpu,label,bad,write_trace=writes)
            assert result[3] and not writes,(addr,label)
    # Legacy-style checksum adjusted to match the modified nibble is still invalid.
    bad=saved.copy();bad[LEGACY+1]^=1;bad[CHECKSUM]^=1
    assert run(cpu,VALIDATE,bad)[3]
    # A high-party snapshot cannot be accepted with just a low-page signature.
    bad=saved|{MAGIC0:0xd3,MAGIC1:0x69}
    assert run(cpu,GUARD,bad)[3]


def test_invalid_active_high_input_does_not_seal_and_inactive_flags_clear_on_restore():
    cpu=make_cpu()
    for pairs in ([(3,16)],[(1,32)],[(1,0),(2,255)],[(209,0),(1,16)]):
        m,_,_=fixture(pairs);out,_=save(cpu,m)
        assert out[3] and out[4][PARTY_HEADER]==0xe6
        assert run(cpu,GUARD,out[4])[3]
    m,_,_=fixture([(1,31),(2,3)],unused=7)
    out,_=save(cpu,m)
    restored=run(cpu,HIGH_RESTORE,out[4]|memory(FLAG_PTR,b'\xff'*6))
    assert not restored[3] and get(restored[4],FLAG_PTR,6)==bytes([31,3,0,0,0,0])


def test_wiring_and_native_layout_no_high_admission():
    src=(ROOT/'engine/save.asm').read_text()
    section=src.split('SaveSAVtoSRAM2:',1)[1].split('SaveSAVtoSRAM:',1)[0]
    assert section.index('callba InvalidatePartySpeciesSnapshot414E')<section.index('ld hl, wPartyDataStart')<section.index('call SaveExtendedPartyFlagsToSRAM')<section.index('call SealPartySpeciesSnapshot414E')
    section=src.split('LoadSAV2:',1)[1].split('SAVBadCheckSum:',1)[0]
    assert section.index('callba RejectHighSpeciesMainSave414M')<section.index('ld de, wPartyDataStart')<section.index('call LoadExtendedPartyFlagsFromSRAM')<section.index('jr c,SAVBadCheckSum')
    hooks=(ROOT/'engine/species_party_save_hooks_414e.asm').read_text()
    assert 'jpba SavePartyMoveFlags415A' in hooks
    guard=(ROOT/'engine/species_high_snapshot_414m.asm').read_text()
    assert 'call IsHighPartySave415A\n    jr nc,.box\n    call AuthorizeHighPartyLoad415A\n    ret c' in guard
    code=(ROOT/'engine/species_party_persistence_415a.asm').read_text()
    assert 'call ResolveRegisteredSpeciesIdentity414A' in code
    assert 'call AuthorizeHighPartyLoad415A\n    ret c\n    jp RestoreValidatedHighPartyFlags415A' in code
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()
