"""415B source instruction model, not a linked ROM or hardware test."""
import binascii
from test_ref414_high_snapshot import make_cpu, run, get, BOX_HEADER
from ref414_species_native_audit import memory, roster
from ref414_species_storage_audit import pack, FLAG_PTR
from test_ref415_party_persistence import fixture as party_fixture

FLAGS=0x3600
LIVE_FLAGS=0x3650
RECORD=0x3700
NATIVE=0x3800
LIVE=0x8000

def fixture(pairs, high=True):
    data=roster(1,pairs)+bytes(i%256 for i in range(440))
    side=bytes(f for _,f in pairs).ljust(20,b'\x00')
    checksum=0xb7
    for f in side: checksum ^= f
    flags=side+bytes([checksum,0xa8 if high else 0xa7,0x52 if high else 0x51])
    return memory(NATIVE,data)|memory(LIVE,data)|memory(FLAGS,flags)|memory(LIVE_FLAGS,flags)|memory(RECORD,bytes(44))|memory(BOX_HEADER,bytes(4)),data,flags


def test_high_current_box_save_validate_and_registration_gate():
    cpu=make_cpu()
    for slot in (0,1,9,19):
        pairs=[(208,i%16) for i in range(20)]
        pairs[slot]=(1+(slot%2),16|(slot%16))
        m,data,flags=fixture(pairs);trace=[]
        pending=run(cpu,'BeginCurrentBoxSnapshot415B',m,write_trace=trace)[4]
        assert get(pending,BOX_HEADER,2)==b'\xe6\x4d'
        assert trace==[(BOX_HEADER+1,0x4d),(BOX_HEADER,0xe6)]
        result=run(cpu,'SealCurrentBoxSnapshot415B',pending,write_trace=trace)
        assert not result[3]
        saved=result[4]; record=pack(1,pairs)
        assert get(saved,RECORD,44)==record
        assert get(saved,FLAGS,23)==flags
        assert get(saved,NATIVE,1122)==data
        assert get(saved,BOX_HEADER,4)==b'\xe5\x4d'+binascii.crc_hqx(data+record,0xffff).to_bytes(2,'little')
        assert trace[-1]==(BOX_HEADER,0xe5)
        assert not run(cpu,'ValidateHighCurrentBox415B',saved)[3]
        writes=[]
        assert run(cpu,'AuthorizeHighCurrentBox415B',saved,write_trace=writes)[3]
        assert not writes


def test_corrupted_high_box_no_legacy_fallback_or_erase():
    cpu=make_cpu();m,_,_=fixture([(1,19),(208,3)])
    m=run(cpu,'BeginCurrentBoxSnapshot415B',m)[4]
    saved=run(cpu,'SealCurrentBoxSnapshot415B',m)[4]
    for addr in (BOX_HEADER,BOX_HEADER+1,BOX_HEADER+2,FLAGS,FLAGS+1,FLAGS+19,FLAGS+20,FLAGS+21,FLAGS+22,RECORD+3,NATIVE+1121):
        damaged=saved.copy();damaged[addr]^=1;writes=[]
        assert run(cpu,'IsHighCurrentBox415B',damaged)[3]
        assert run(cpu,'ValidateHighCurrentBox415B',damaged,write_trace=writes)[3]
        assert not writes
    # Legacy magic carrying the species bit is also unsafe, not a low mask.
    legacy,_,_=fixture([(1,19)],False)
    assert run(cpu,'IsHighCurrentBox415B',legacy)[3]
    assert run(cpu,'EnsureExtendedCurrentBoxFlags',legacy)[3]


def test_ordinary_low_box_optional_snapshot_unchanged():
    cpu=make_cpu()
    for pairs in ([],[(1,7)],[(208,15),(1,0)]):
        m,_,_=fixture(pairs,False)
        old=run(cpu,'SealCurrentBoxSnapshot414F',m)[4]
        new=run(cpu,'SealCurrentBoxSnapshot415B',m)
        assert not new[3] and new[4]==old
        assert not run(cpu,'PreflightLiveCurrentBox415B',m)[3]
    m,_,_=fixture([(1,0)],False)
    m[FLAGS+20]^=1
    assert not run(cpu,'SealCurrentBoxSnapshot415B',m)[3]


def test_live_save_preflight_retains_gate_and_is_read_only():
    cpu=make_cpu()
    for pairs in ([(1,16)],[(2,31),(208,3)],[(1,32)]):
        m,_,_=party_fixture(pairs);writes=[]
        assert run(cpu,'PreflightLiveHighParty415B',m,write_trace=writes)[3]
        assert not writes
    for pairs in ([],[(1,0)],[(208,15)]):
        m,_,_=party_fixture(pairs)
        assert not run(cpu,'PreflightLiveHighParty415B',m)[3]
    for pairs in ([(1,16)],[(208,3),(2,31)]):
        m,_,_=fixture(pairs);writes=[]
        assert run(cpu,'PreflightLiveCurrentBox415B',m,write_trace=writes)[3]
        assert not writes


def test_all_twelve_stored_box_domains_validate_before_native_copy():
    cpu=make_cpu()
    table,headers=0x5000,0x3400
    cpu.vals['StoredBoxSnapshotPointerTable414F']=table
    ptrs=[(0x1000+i*44,0x8000+i*1122,0x6000+i*23) for i in range(6)]
    pointers=bytes(v for rec,native,flags in ptrs for addr in (native,flags,rec) for v in (addr&255,addr>>8))
    pairs=[(1,31),(208,15)]
    _,data,flags=fixture(pairs)
    for index in range(12):
        rec,native,sidecar=ptrs[index%6]
        header=headers+4*(index%6)
        m=memory(table,pointers)|memory(headers,bytes(24))|memory(rec,bytes(44))|memory(native,data)|memory(sidecar,flags)
        # Empty other slots' sidecars; the guard scans both header and sidecar.
        for _,_,flag in ptrs:
            if flag!=sidecar: m.update(memory(flag,bytes(23)))
        m=run(cpu,'BeginHighSpeciesSnapshot414M',m,hl=header)[4]
        built=run(cpu,'BuildHighBoxSnapshot415B',m,a=index+2,hl=rec,de=native,b=sidecar>>8,c=sidecar&255)
        assert not built[3] and get(built[4],rec,44)==pack(index+2,pairs)
        saved=run(cpu,'SealHighSpeciesSnapshot414M',built[4],hl=header,de=built[1])[4]
        assert run(cpu,'IsHighStoredBoxAt415B',saved,a=index)[3]
        for current in (index,index|128):
            writes=[]
            assert run(cpu,'CheckStoredBankForSwitch415B',saved|{0xc100:current},a=index//6*6,write_trace=writes)[3]
            assert not writes
        damaged=saved.copy();damaged[native+1121]^=1
        assert run(cpu,'AuthorizeStoredBoxAt415B',damaged,a=index)[3]
    # Ordinary initialized/empty banks do not acquire the high format.
    low=memory(table,pointers)|memory(headers,bytes(24))
    for _,_,sidecar in ptrs: low.update(memory(sidecar,bytes(23)))
    for bank_start in (0,6):
        assert not run(cpu,'CheckStoredBankForSwitch415B',low|{0xc100:128},a=bank_start)[3]


def test_real_entrypoints_validate_before_destructive_copy_and_save():
    from pathlib import Path
    root=Path(__file__).resolve().parents[2]
    save=(root/'engine/save.asm').read_text()
    block=save.split('SaveSAVtoSRAM:',1)[1].split('SAVCheckSum:',1)[0]
    assert block.index('callba PreflightSave415B')<block.index('call SaveSAVtoSRAM0')
    assert 'ret c' in block.split('call SaveSAVtoSRAM0')[0]
    block=save.split('ChangeBox::',1)[1].split('WhenYouChangeBoxText:',1)[0]
    assert block.index('callba RejectHighSpeciesStoredBoxes414M')<block.index('call z, EmptyAllSRAMBoxes')<block.index('call CopyBoxToOrFromSRAM')
    assert block.index('call SaveExtendedCurrentBoxToStoredBox')<block.index('ret c',block.index('call SaveExtendedCurrentBoxToStoredBox'))<block.index('ld [wCurrentBoxNum], a')
    pc=(root/'engine/battle/extended_pc_flags.asm').read_text()
    for label in ('ExtendedPCDepositFlag','ExtendedPCWithdrawFlag','ExtendedPCRemoveBoxFlag'):
        body=pc.split(label+'::',1)[1].split('\n\n',1)[0]
        assert 'call PrepareLiveBoxMutation415D\n\tjp c, CloseBoxPersistence415B' in body
