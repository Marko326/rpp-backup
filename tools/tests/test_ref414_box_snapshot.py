"""Internal PC snapshot bridge tests: execute relevant assembly, not MBC or ROM."""
import binascii
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_native_audit import NativeCPU, roster, memory, CODE
from ref414_species_storage_audit import pack, RECORD_PTR, ROSTER_PTR
from test_ref414_party_snapshot import get

FLAGS=0x3000
HEADER=0x3100
TABLE=0x5000
BOX_HEADERS=0x5100
LIVE_BOX=0x8000
CURRENT=0xc020
NATIVE_LEN=1122
MAGIC=b'\xe4\x42'


def make_cpu():
    pc=(ROOT/'engine/battle/extended_pc_flags.asm').read_text()
    validator=pc[pc.index('ValidateExtendedStoredBox:'):pc.index('; Bank 1 current box flags')].replace('ValidateExtendedStoredBox:', 'ValidateExtendedStoredBox::',1)
    bridge=(ROOT/'engine/species_party_save_414e.asm').read_text()
    box=(ROOT/'engine/species_box_save_414f.asm').read_text()
    box='\n'.join(line for line in box.splitlines() if not line.startswith('StoredBoxSnapshotPointerTable414F:') and not line.strip().startswith('dw '))
    code='\n'.join([(ROOT/CODE).read_text(),bridge,box,validator])
    code='\n'.join(line for line in code.splitlines() if not line.startswith('DEF '))
    cpu=NativeCPU(ROOT,code)
    cpu.vals.update({'wBoxDataEnd - wBoxDataStart':NATIVE_LEN,'SPECIES_RECORD_BYTES':44,
        'SPECIES_RECORD_CURRENT_BOX':1,'SPECIES_RECORD_FIRST_STORED':2,
        'BOX_SNAPSHOT_MAGIC0':0xe4,'BOX_SNAPSHOT_MAGIC1':0x42,
        'EXT_BOX_MAGIC_0':0xa7,'EXT_BOX_MAGIC_1':0x51,'EXT_BOX_SEED':0xb7,
        'sExtendedCurrentBoxMoveFlags':FLAGS,'sLiveCurrentBoxMoveFlags415D':FLAGS+0x40,'sSpeciesCurrentBoxRecord414B':RECORD_PTR,
        'sSpeciesCurrentBoxHeader414F':HEADER,'sCurBoxData':ROSTER_PTR,
        'wCurrentBoxNum':CURRENT,'NUM_BOXES':12,'NUM_BOXES / 2':6,
        'StoredBoxSnapshotPointerTable414F':TABLE,'sSpeciesStoredBoxHeadersBank2_414F':BOX_HEADERS,
        'wBoxDataStart':LIVE_BOX,'wNumInBox':CURRENT+1,'wExtendedBattleMoveFlags':CURRENT+2})
    return cpu


def base(pairs):
    data=roster(1,pairs)+bytes((i*17)&255 for i in range(440))
    assert len(data)==NATIVE_LEN
    flags=bytes(f for _,f in pairs).ljust(20,b'\x00')
    check=0xb7
    for f in flags: check^=f
    legacy=flags+bytes([check,0xa7,0x51])
    m=memory(ROSTER_PTR,data)|memory(FLAGS,legacy)|memory(HEADER,bytes(4))|memory(RECORD_PTR,bytes(44))
    return m,data,flags


def run(cpu,entry,m,**kw):
    return cpu.run(entry,extra_mem=m,max_steps=180000,**kw)


def test_current_box_crc_and_header_last():
    cpu=make_cpu()
    for pairs in ([],[(1,0)],[(208,15),(1,11)],[(i+1,i%16) for i in range(20)]):
        m,data,flags=base(pairs); trace=[]
        out=run(cpu,'SealCurrentBoxSnapshot414F',m,write_trace=trace)[4]
        record=pack(1,pairs)
        assert get(out,RECORD_PTR,44)==record
        assert get(out,HEADER,4)==MAGIC+binascii.crc_hqx(data+record,0xffff).to_bytes(2,'little')
        assert trace[0]==(HEADER,0) and trace[-1]==(HEADER,0xe4)
        trace=[]
        assert not run(cpu,'ValidateCurrentBoxSnapshot414F',out,write_trace=trace)[3]
        assert not trace # Continue must not write legacy data.


def test_box_rejects_corrupt_native_inactive_or_unregistered_flags():
    cpu=make_cpu();m,_,_=base([(1,11),(208,15)])
    valid=run(cpu,'SealCurrentBoxSnapshot414F',m)[4]
    for addr in (ROSTER_PTR+22,ROSTER_PTR+NATIVE_LEN-1,RECORD_PTR+3,HEADER+2,FLAGS,FLAGS+20,FLAGS+21):
        changed=valid.copy();changed[addr]^=1
        assert run(cpu,'ValidateCurrentBoxSnapshot414F',changed)[3],hex(addr)
    for pairs in ([(1,16)],[(249,0)],[(1,32)]):
        changed,_,_=base(pairs)
        assert run(cpu,'SealCurrentBoxSnapshot414F',changed)[4][HEADER]==0
    # Legacy inactive flags are left alone, but prevent optional snapshot use.
    changed=m.copy();changed[FLAGS+19]=3;changed[FLAGS+20]^=3
    result=run(cpu,'SealCurrentBoxSnapshot414F',changed)[4]
    assert result[HEADER]==0 and result[FLAGS+19]==3
    # Legacy flags can be changed by an old ROM with the same native bytes.
    changed=valid.copy();changed[FLAGS]=4;changed[FLAGS+20]^=11^4
    assert run(cpu,'ValidateCurrentBoxSnapshot414F',changed)[3]


def stored_memory(index):
    # Each of the two stored banks has the same address layout, different bank.
    ptrs=[(0x1000+i*44,0x2000+i*NATIVE_LEN,0x4000+i*23) for i in range(6)]
    record,native,flags=ptrs[index%6]
    pairs=[(1,11),(208,15)]
    _,data,sidecar=base(pairs)
    table=bytes(v for rec,mon,flg in ptrs for addr in (mon,flg,rec) for v in (addr&255,addr>>8))
    m=memory(TABLE,table)|memory(record,bytes(44))|memory(native,data)|memory(flags,sidecar)|memory(BOX_HEADERS,bytes(24))|{CURRENT:index|128}
    # Use separated memory for live box; its native bytes equal the stored copy.
    m.update(memory(LIVE_BOX,data))
    return m,record,native,flags,data,pairs


def test_all_stored_box_domains_and_consume_after_copy():
    cpu=make_cpu()
    for i in range(12):
        m,rec,native,flags,data,pairs=stored_memory(i)
        header=BOX_HEADERS+4*(i%6)
        out=run(cpu,'SealStoredBoxSnapshot414F',m)[4]
        record=pack(2+i,pairs)
        assert get(out,rec,44)==record
        assert get(out,header,4)==MAGIC+binascii.crc_hqx(data+record,0xffff).to_bytes(2,'little')
        # Native source has been marked empty by CopyBoxToOrFromSRAM.
        out[native]=0;out[native+1]=255
        h,_,_,bad,consumed,*_=run(cpu,'ReadStoredBoxSnapshot414F',out)
        assert not bad and h==rec+3 and consumed[header]==0
        assert [consumed[h+2*j] for j in range(20)]==[11,15]+[0]*18
        for addr in (LIVE_BOX+NATIVE_LEN-1,flags,rec+3,header+2):
            corrupted=out.copy();corrupted[addr]^=1
            result=run(cpu,'ReadStoredBoxSnapshot414F',corrupted)
            assert result[3] and result[4][header]==0
        assert run(cpu,'ReadStoredBoxSnapshot414F',consumed)[3]


def test_hook_order_and_legacy_authority():
    save=(ROOT/'engine/save.asm').read_text()
    pc=(ROOT/'engine/battle/extended_pc_flags.asm').read_text()
    block=save.split('SaveSAVtoSRAM1:',1)[1].split('SaveSAVtoSRAM2:',1)[0]
    assert 'jpba SaveCurrentBoxNative415B' in block
    live=(ROOT/'engine/species_box_persistence_415b.asm').read_text().split('SaveCurrentBoxNative415B::',1)[1].split('IsHighStoredBoxAt415B::',1)[0]
    assert live.index('call BeginLiveCurrentBoxSnapshot415D')<live.index('ld de,sCurBoxData')<live.index('call PublishLiveCurrentBoxSnapshot415D')
    block=save.split('CopyBoxToOrFromSRAM:',1)[1].split('DisplayChangeBoxMenu:',1)[0]
    assert block.index('bit 6, h')<block.index('call InvalidateStoredBoxSnapshotHook414F')<block.index('call CopyData')
    block=pc.split('LoadExtendedStoredBoxToCurrentBox414F::',1)[1].split('ReadExtendedCurrentBoxStatusMask::',1)[0]
    assert block.index('call ValidateExtendedStoredBox')<block.index('call ReadStoredBoxSnapshot414F')<block.index('jr c, .legacy')
    assert '.copySnapshot' in block and '.legacy' in block and '.zero' in block
    assert 'jp FinalizeLiveBoxFlags415D' in pc.split('FinalizeExtendedCurrentBoxFlags:',1)[1].split('ResetExtendedCurrentBoxFlags::',1)[0]
    assert 'sSpeciesCurrentBoxHeader414F' not in pc


def test_capture_or_gift_front_insert_moves_every_identity_slot():
    cpu=make_cpu()
    for count in range(1,21):
        for mask in range(16):
            flags=bytes((i+3)%16 for i in range(20))
            m=memory(FLAGS+0x40,flags)|{CURRENT+1:count,CURRENT+2:(mask<<4)|7}
            out=run(cpu,'ShiftNewFrontBoxSidecar414F',m)[4]
            assert get(out,FLAGS+0x40,20)==bytes([mask])+flags[:count-1]+bytes(20-count)
    for count in (0,21,255):
        flags=bytes(range(20));m=memory(FLAGS+0x40,flags)|{CURRENT+1:count}
        out=run(cpu,'ShiftNewFrontBoxSidecar414F',m)[4]
        assert get(out,FLAGS+0x40,20)==flags
    sender=(ROOT/'engine/species_box_front_414f.asm').read_text()
    assert 'jp RecordNewFrontBoxSidecar414F' in sender
    assert 'SendNewMonToBox:\n\tjpba SendNewMonToBox414F' in (ROOT/'engine/items/items.asm').read_text()
    assert (ROOT/'engine/give_pokemon.asm').read_text().count('callab SendNewMonToBox')==1
    assert (ROOT/'engine/items/items.asm').read_text().count('call SendNewMonToBox')==1
