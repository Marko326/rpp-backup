"""Run the save bridge's assembly instructions; no ROM/MBC emulation."""
import binascii
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_native_audit import NativeCPU, roster, memory, CODE
from ref414_species_storage_audit import RECORD_PTR, ROSTER_PTR, FLAG_PTR, pack
HEADER=0x3008
LEGACY=0x3000
NATIVE_LEN=404
MAGIC=b'\xe4\x41'
COMMIT='CommitPartySpeciesSnapshot414E'
CHECK='ValidatePartySpeciesSnapshot414E'
CRC='UpdateSpeciesSnapshotCRC414E'
LOAD='LoadPartySpeciesSnapshot414E'


def make_cpu():
    native=(ROOT/CODE).read_text()
    bridge=(ROOT/'engine/species_party_save_414e.asm').read_text()
    old=(ROOT/'engine/battle/extended_party_flags.asm').read_text()
    old='\n'.join(l for l in old.splitlines() if ' EQU ' not in l)
    bridge='\n'.join(l for l in bridge.splitlines() if not l.startswith('DEF '))
    # All destinations in this bridge are WRAM, so the real CopyData fast path applies.
    copy='\n.fast\n'+(ROOT/'home/copy.asm').read_text().split('\nCopyData::',1)[1].split('\n.fast\n',1)[1].split('\n\n',1)[0]
    fill=(ROOT/'home.asm').read_text().split('FillMemory::',1)[1].split('\n\n',1)[0]
    cpu=NativeCPU(ROOT,native+'\n'+bridge+'\n'+old+'\nCopyData::'+copy+'\nFillMemory::'+fill)
    cpu.vals.update({'sPartyData':ROSTER_PTR,'sSpeciesPartyRecord414B':RECORD_PTR,
                     'sSpeciesIdentityHeader414B':HEADER,'sExtendedPartyMoveFlags':LEGACY,
                     'wPartyDataEnd - wPartyDataStart':NATIVE_LEN,'SPECIES_RECORD_BYTES':44,
                     'PARTY_SNAPSHOT_MAGIC0':0xe4,'PARTY_SNAPSHOT_MAGIC1':0x41,
                     'EXT_PARTY_MAGIC_0':0xd3,'EXT_PARTY_MAGIC_1':0x69,'EXT_PARTY_CHECK_SEED':0xb7,
                     'sExtendedPartyFlagsMagic0':0x3100,'sExtendedPartyFlagsMagic1':0x3101,
                     'sExtendedPartyFlagsChecksum':0x3102,'wExtendedLearningMoveOrdinal':0xc020,
                     'wExtendedStatusMoveFlags':0xc021,'wExtendedActiveMoveOrdinal':0xc022})
    return cpu


def base(pairs):
    data=roster(0,pairs)+bytes(range(132))
    assert len(data)==NATIVE_LEN
    flags=bytes(f for _,f in pairs).ljust(6,b'\x00')
    checksum=0xb7
    for f in flags: checksum^=f
    m=memory(ROSTER_PTR,data)|memory(FLAG_PTR,flags)|memory(LEGACY,flags)|memory(HEADER,b'\x00'*4)|memory(RECORD_PTR,bytes(44))
    m.update({0x3100:0xd3,0x3101:0x69,0x3102:checksum})
    return m,data,flags


def run(cpu,label,m,**kw):
    return cpu.run(label,extra_mem=m,max_steps=60000,**kw)


def get(m,addr,n):return bytes(m[addr+i] for i in range(n))


def test_crc_and_live_save_restore():
    cpu=make_cpu()
    for pairs in ([],[(1,0)],[(1,11),(208,15)],[(i+1,i) for i in range(6)]):
        m,data,flags=base(pairs)
        out=run(cpu,COMMIT,m)[4]
        assert get(out,RECORD_PTR,44)==pack(0,pairs)
        assert get(out,HEADER,4)==MAGIC+binascii.crc_hqx(data+pack(0,pairs),0xffff).to_bytes(2,'little')
        assert not run(cpu,CHECK,out)[3]
        out.update(memory(FLAG_PTR,b'\x77'*6))
        loaded=run(cpu,LOAD,out)[4]
        assert get(loaded,FLAG_PTR,6)==flags


def test_native_binding_stale_legacy_high_bit_and_corruption():
    cpu=make_cpu()
    m,data,flags=base([(1,11),(1,3)])
    valid=run(cpu,COMMIT,m)[4]
    for addr in (ROSTER_PTR+100,ROSTER_PTR+403,RECORD_PTR+3,HEADER+2,FLAG_PTR,HEADER):
        changed=valid.copy(); changed[addr]^=1
        assert run(cpu,CHECK,changed)[3],hex(addr)
    # Even a candidate with a syntactically valid high identity cannot commit.
    for f in (16,31,32,128,255):
        changed=m.copy();changed[FLAG_PTR]=f
        assert run(cpu,COMMIT,changed)[4][HEADER]==0
    # Old ROM can resave the exact same native data but change its move sidecar.
    changed=valid.copy(); changed[LEGACY]=4;changed[0x3102]=0xb7^4^3
    loaded=run(cpu,LOAD,changed)[4]
    assert loaded[FLAG_PTR]==4
    # Existing legacy invalid-magic fallback still initializes zero flags.
    changed=valid.copy();changed[0x3100]=0
    assert get(run(cpu,LOAD,changed)[4],FLAG_PTR,6)==bytes(6)


def test_commit_marker_last_and_interrupted_snapshot_writes():
    cpu=make_cpu();m,_,_=base([(1,11),(2,3)])
    trace=[];out=run(cpu,COMMIT,m,write_trace=trace)[4]
    assert trace[0]==(HEADER,0) and trace[-1]==(HEADER,0xe4)
    partial=m.copy()
    for addr,value in trace[:-1]:
        partial[addr]=value
        assert partial[HEADER]==0
    assert run(cpu,CHECK,partial)[3]
    partial[trace[-1][0]]=trace[-1][1]
    assert not run(cpu,CHECK,partial)[3]
    assert get(partial,HEADER,4)==get(out,HEADER,4)
    save=(ROOT/'engine/save.asm').read_text().split('SaveSAVtoSRAM2:',1)[1].split('\nSaveSAVtoSRAM:',1)[0]
    assert save.index('callba InvalidatePartySpeciesSnapshot414E')<save.index('ld hl, wPartyDataStart')
    assert save.index('ld [sMainDataCheckSum], a')<save.index('call SealPartySpeciesSnapshot414E')
    assert 'call LoadExtendedPartyFlagsFromSRAM' in (ROOT/'engine/save.asm').read_text()
