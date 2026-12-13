"""Execute 414G's native-bound optional Lady snapshot; not ROM/MBC emulation."""
import binascii
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_native_audit import NativeCPU, memory, CODE
from ref414_species_storage_audit import RECORD_PTR, pack
from test_ref414_party_snapshot import get
STATE=0x2000
LIVE=0xc040
HEADER=0x3000
MON=STATE+23
LENGTH=56
MAGIC=b'\xe4\x43'


def make_cpu():
    codec=(ROOT/'engine/species_daycare_414g.asm').read_text()
    # The pure decoder/reader has no bank-switch or save-side dependencies.
    codec=codec[codec.index('DecodePackedDayCareSidecar414G::'):codec.index('; DE must be')]
    bridge=(ROOT/'engine/species_daycare_save_414g.asm').read_text()
    crc=(ROOT/'engine/species_party_save_414e.asm').read_text().split('UpdateSpeciesSnapshotCRC414E::',1)[1].split('; Bind all native',1)[0]
    source=(ROOT/CODE).read_text()+'\n'+codec+'\n'+bridge+'\nUpdateSpeciesSnapshotCRC414E::'+crc
    source='\n'.join(l for l in source.splitlines() if not l.startswith('DEF '))
    cpu=NativeCPU(ROOT,source)
    cpu.vals.update({'sMainData + (wDayCareInUse - wMainDataStart)':STATE,
        'sMainData + (wDayCareMon - wMainDataStart)':MON,
        'wDayCareMon2Name - wDayCareInUse':LENGTH,'sSpeciesDayCareRecord414B':RECORD_PTR,
        'sSpeciesDayCareHeader414G':HEADER,'SPECIES_RECORD_BYTES':44,
        'DAYCARE_SNAPSHOT_MAGIC0':0xe4,'DAYCARE_SNAPSHOT_MAGIC1':0x43,
        'wDayCareInUse':LIVE,'wDayCareMonSpecies':LIVE+1})
    return cpu


def run(cpu,name,m,**kwargs):return cpu.run(name,extra_mem=m,max_steps=30000,**kwargs)


def fixture(state,low):
    native=bytearray((i*13+7)&255 for i in range(LENGTH));native[0]=state;native[23]=low
    return memory(STATE,native)|memory(HEADER,bytes(4))|memory(RECORD_PTR,bytes(44))|{LIVE:state,LIVE+1:low},bytes(native)


def test_packed_state_candidate_decode_and_low_alias_protection():
    cpu=make_cpu()
    for state in range(256):
        expected=((state>>4)|((state&8)<<1)) if state&1 else 0
        assert run(cpu,'DecodePackedDayCareSidecar414G',{},a=state)[-1][1]==expected
        for low in (1,208,249,250,255,0):
            m,_=fixture(state,low)
            h,_,c,bad,*_=run(cpu,'ReadLiveDayCareSpecies414G',m)
            valid=bool(state&1 and 1<=low<=249)
            assert (h,c,bad)==((low+(256 if state&8 else 0),expected,False) if valid else (0,0,True))


def test_saved_native_binding_and_header_last():
    cpu=make_cpu()
    for state in (0,1,0xf1,0x21,0x07):
        m,native=fixture(state,208);trace=[]
        out=run(cpu,'SealDayCareSnapshot414G',m,write_trace=trace)[4]
        record=pack(14,[(208,state>>4)] if state&1 else [])
        assert get(out,RECORD_PTR,44)==record
        assert get(out,HEADER,4)==MAGIC+binascii.crc_hqx(native+record,0xffff).to_bytes(2,'little')
        assert trace[0]==(HEADER,0) and trace[-1]==(HEADER,0xe4)
        assert not run(cpu,'ValidateDayCareSnapshot414G',out)[3]
        restored=run(cpu,'LoadDayCareSnapshot414G',out)[4]
        assert restored[LIVE]==state
        for addr in (STATE,STATE+LENGTH-1,RECORD_PTR+3,HEADER+2,HEADER):
            corrupt=out.copy();corrupt[addr]^=1
            assert run(cpu,'ValidateDayCareSnapshot414G',corrupt)[3]
            assert run(cpu,'LoadDayCareSnapshot414G',corrupt)[4][LIVE]==state
    for state,low in ((9,1),(0xf9,1),(1,0),(1,209),(1,249),(1,255)):
        m,_=fixture(state,low)
        m[HEADER]=0xe4
        assert run(cpu,'SealDayCareSnapshot414G',m)[4][HEADER]==0


def test_save_hooks_and_high_page_guard_order():
    source=(ROOT/'engine/save.asm').read_text()
    load=source.split('LoadSAV0:',1)[1].split('LoadSAV1:',1)[0]
    assert load.index('and $09\n\tcp $09\n\tjp z,SAVBadCheckSum')<load.index('ld de, wMainDataStart')<load.index('callba LoadDayCareAndResetDex414H')
    save=source.split('SaveSAVtoSRAM0:',1)[1].split('SaveSAVtoSRAM1:',1)[0]
    assert save.index('ld [sSpeciesDayCareHeader414G],a')<save.index('ld de, sMainData')<save.index('ld [sMainDataCheckSum], a')<save.index('callba SealDayCareSnapshot414G')
    assert 'sSpeciesCurrentBoxHeader414F:: ds 4\nsSpeciesDayCareHeader414G:: ds 4' in (ROOT/'sram.asm').read_text()
