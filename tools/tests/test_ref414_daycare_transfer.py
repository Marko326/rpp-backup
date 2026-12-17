"""414G source execution, not RGBDS or Game Boy/MBC emulation.

The stock PP ROM table is replaced with a deterministic six-byte fixture;
FarCopyData's SRAM/ROM selection is not simulated, but its buffer overwrite is.
"""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_native_audit import NativeCPU, memory
from ref414_species_storage_audit import FLAG_PTR, WHICH_PTR

DAY=0xd400
COUNT=0xd100
MOVES=0xd108+8
STATE=0xc040
CTX=0xcf00
SCRATCH=0xc042
PC_FLAGS=0x3000
BOXCOUNT=0xc043
BANKMODE=0xc044
BANKSEL=0xc045
ENABLE=0xc046
AUDIO=0xc047
BOXHEAD=0xc048
PP_OFFSET=21
MOVE_TABLE=0x5000


def make_cpu():
    source=(ROOT/'engine/species_daycare_414g.asm').read_text()
    pc=(ROOT/'engine/battle/extended_pc_flags.asm').read_text()
    pc=pc[pc.index('ExtendedPCEnableBank1:'):pc.index('; Current box index')]
    # Parser expects exported global labels; these same-bank routines have ':' labels.
    import re
    pc=re.sub(r'^(\w+):$',r'\1::',pc,flags=re.M)
    copy=(ROOT/'home/copy.asm').read_text().split('\nCopyData::',1)[1].split('\n.fast\n',1)[1].split('\n\n',1)[0]
    fill=(ROOT/'home.asm').read_text().split('FillMemory::',1)[1].split('\n\n',1)[0]
    # Equivalent fixed-table helper + copy; no ROM banking is modeled.
    helpers='''
AddNTimes::
    and a
    ret z
.loop
    add hl,bc
    dec a
    jr nz,.loop
    ret
FarCopyData::
    jp CopyData
'''
    high=(ROOT/'engine/species_high_snapshot_414m.asm').read_text()
    high=high.split('IsHighSpeciesHeader414M::',1)[1].split('; Bank 1 selected;',1)[0]
    box=(ROOT/'engine/species_box_persistence_415b.asm').read_text()
    detect=box.split('IsHighBoxSidecar415B::',1)[1].split('; HL=flag block.',1)[0]
    current=box.split('IsHighCurrentBox415B::',1)[1].split('; Called in bank 1',1)[0]
    close=box.split('CloseBoxPersistence415B::',1)[1].split('SpeciesBoxPersistenceEnd415B::',1)[0]
    source += '\nValidateHighBoxSidecar415B::'+box.split('ValidateHighBoxSidecar415B::',1)[1].split('; HL=record, BC=flags.',1)[0]+'\n'+(ROOT/'engine/species_live_write_415d.asm').read_text()
    source += '\nIsHighSpeciesHeader414M::'+high+'\nIsHighBoxSidecar415B::'+detect+'\nIsHighCurrentBox415B::'+current+'\nCloseBoxPersistence415B::'+close
    cpu=NativeCPU(ROOT,source+'\n'+pc+'\n'+helpers+'\nCopyData::\n'+'.fast\n'+copy+'\nFillMemory::'+fill)
    cpu.vals.update({'NUM_MOVES':4,'PARTY_TO_DAYCARE':3,'DAYCARE_TO_PARTY':2,'PARTY_TO_BOX':1,
        'wDayCareInUse':DAY,'wMoveMonType':STATE,'wPartyCount':COUNT,'wPartyMon1Moves':MOVES,
        'wLearningMovesFromDayCare':CTX,'wExtendedMoveFlagsScratch':SCRATCH,'wBuffer':CTX,
        'wPartyMon1PP - wPartyMon1Moves':PP_OFFSET,'wPartyMon1PP - wPartyMon1Moves - 3':PP_OFFSET-3,
        'Moves':MOVE_TABLE,'MoveEnd - Moves':6,'BANK(Moves)':1,
        'wNumInBox':BOXCOUNT,'wHaltAudio':AUDIO,'MBC1SRamBankingMode':BANKMODE,'MBC1SRamBank':BANKSEL,
        'MBC1SRamEnable':ENABLE,'SRAM_ENABLE':10,'sSpeciesCurrentBoxHeader414F':BOXHEAD,
        'sExtendedCurrentBoxMoveFlags':PC_FLAGS+0x80,'sExtendedCurrentBoxChecksum':PC_FLAGS+0x80+20,
        'sLiveCurrentBoxMoveFlags415D':PC_FLAGS,'sLiveCurrentBoxChecksum415D':PC_FLAGS+20,
        'sLiveCurrentBoxMagic0415D':PC_FLAGS+21,'sLiveCurrentBoxMagic1415D':PC_FLAGS+22,
        'sExtendedCurrentBoxMagic0':PC_FLAGS+0x80+21,'sExtendedCurrentBoxMagic1':PC_FLAGS+0x80+22,
        'HIGH_BOX_MAGIC0_415B':0xa8,'HIGH_BOX_MAGIC1_415B':0x52,
        'HIGH_SNAPSHOT_MAGIC0_414M':0xe5,'HIGH_SNAPSHOT_PENDING_414M':0xe6,'HIGH_SNAPSHOT_MAGIC1_414M':0x4d,
        'EXT_BOX_MAGIC_0':0xa7,'EXT_BOX_MAGIC_1':0x51,'EXT_BOX_SEED':0xb7})
    return cpu


def get(m,addr,n):return bytes(m[addr+i] for i in range(n))


def run(cpu,entry,m,**kwargs):
    return cpu.run(entry,extra_mem=m,max_steps=12000,**kwargs)


def fixture(mask=0, moves=(1,2,3,4), count=4, chosen=0, operation=3, box_count=3):
    # Effect byte intentionally 0: copying a move row must not clear daycare context.
    pp_rows=bytes(v for i in range(1,256) for v in (0,1,2,3,4,5+i%35))
    slot=MOVES+44*(count-1)
    flags=bytearray(range(6));flags[count-1]=mask
    box=bytes(i%16 for i in range(box_count)).ljust(20,b"\0")
    check=0xb7
    for f in box:check^=f
    m=memory(MOVE_TABLE,pp_rows)|memory(FLAG_PTR,flags)|memory(slot,bytes(moves))|memory(slot+PP_OFFSET,b'\x15\x16\x17\x18')|memory(PC_FLAGS,box+bytes([check,0xa7,0x51]))
    m.update({DAY:1,COUNT:count,WHICH_PTR:chosen,STATE:operation,CTX:1,SCRATCH:1,BOXCOUNT:box_count,AUDIO:0,BANKMODE:0,BANKSEL:0,ENABLE:0,BOXHEAD:0})
    return m,slot


def test_all_daycare_masks_round_trip_and_legacy():
    cpu=make_cpu()
    for mask in range(16):
        for chosen in range(6):
            m,_=fixture(count=6,chosen=chosen)
            m[FLAG_PTR+chosen]=mask
            deposited=run(cpu,'FinishNativeMoveMon414G',m)[4]
            assert deposited[DAY]==0x01|(mask<<4)
            # Saved main byte is copied verbatim by native save/load (checked separately).
            assert run(cpu,'ReadDayCareMoveMask414G',deposited)[-1][1]==mask
            deposited[STATE]=2
            deposited[FLAG_PTR+5]=0xf
            returned=run(cpu,'FinishNativeMoveMon414G',deposited)[4]
            assert returned[DAY]==0
            assert returned[FLAG_PTR+5]==mask
            assert get(returned,FLAG_PTR,5)==get(deposited,FLAG_PTR,5)
    for old in (0,1,2,4,8,0xf0):
        m,_=fixture();m[DAY]=old
        assert run(cpu,'ReadDayCareMoveMask414G',m)[-1][1]==0


def reference(moves,pp,mask,target,daycare):
    if any(v==target and (not daycare or not mask>>i&1) for i,v in enumerate(moves)):
        return bytes(moves),bytes(pp),mask
    moves=list(moves);pp=list(pp)
    if 0 in moves:
        i=moves.index(0)
    else:
        i=3;moves=moves[1:]+[0]
        if daycare:pp=pp[1:]+[0];mask>>=1
    moves[i]=target
    if daycare:pp[i]=5+target%35;mask&=~(1<<i)
    return bytes(moves),bytes(pp),mask


def test_ordinary_and_daycare_learners_all_masks():
    cpu=make_cpu()
    patterns=[(0,0,0,0),(1,0,0,0),(1,2,0,0),(1,2,3,0),(1,2,3,4),(1,1,2,2),(1,0,3,4),(5,6,7,8)]
    for daycare in (0,1):
        for mask in range(16):
            for moves in patterns:
                for target in (1,2,3,4,5,8,17):
                    m,slot=fixture(mask,moves)
                    m[CTX]=daycare;m[SCRATCH]=target
                    got=run(cpu,'ApplyGeneratedLegacyMove414G',m,de=slot)
                    out=got[4];expect=reference(moves,b'\x15\x16\x17\x18',mask,target,daycare)
                    assert (get(out,slot,4),get(out,slot+PP_OFFSET,4),out[FLAG_PTR+3])==expect,(daycare,mask,moves,target)
                    assert got[1]==slot and out[CTX]==daycare


def test_repeated_learning_does_not_lose_context_and_bad_pointer_no_write():
    cpu=make_cpu();m,slot=fixture(0xf,(1,2,3,4))
    moves,pp,mask=get(m,slot,4),get(m,slot+PP_OFFSET,4),15
    for move in (1,6,7,8,9,9):
        m[SCRATCH]=move
        m=run(cpu,'ApplyGeneratedLegacyMove414G',m,de=slot)[4]
        moves,pp,mask=reference(moves,pp,mask,move,True)
        assert (get(m,slot,4),get(m,slot+PP_OFFSET,4),m[FLAG_PTR+3],m[CTX])==(moves,pp,mask,1)
    for bad_slot in (slot-44,slot+1):
        trace=[]
        run(cpu,'ApplyGeneratedLegacyMove414G',m,de=bad_slot,write_trace=trace)
        assert not trace
    m[FLAG_PTR+3]=0x20 # reserved bit is invalid
    trace=[];run(cpu,'ApplyGeneratedLegacyMove414G',m,de=slot,write_trace=trace)
    assert not trace


def test_common_move_and_box_remove_dispatch():
    cpu=make_cpu()
    # Actual PC deposit, withdraw, and removal helpers (flat SRAM fixture).
    for slot in range(6):
        m,_=fixture(chosen=slot,operation=1)
        out=run(cpu,'FinishNativeMoveMon414G',m)[4]
        assert out[PC_FLAGS+2]==m[FLAG_PTR+slot]
    for slot in range(20):
        m,_=fixture(operation=0,chosen=slot,box_count=20)
        out=run(cpu,'FinishNativeMoveMon414G',m)[4]
        assert out[FLAG_PTR+3]==m[PC_FLAGS+slot]
        m[WHICH_PTR]=slot
        m[BOXCOUNT]=19 # post-native removal
        out=run(cpu,'ExtendedPCRemoveBoxFlag',m)[4]
        old=get(m,PC_FLAGS,20)
        assert get(out,PC_FLAGS,20)==old[:slot]+old[slot+1:]+b'\0'
    # Native callers do not invoke sidecar updates again, and failure returns
    # before the shared successful completion hook.
    pc=(ROOT/'engine/menu/bills_pc.asm').read_text()
    for name in ('ExtendedPCDepositFlag','ExtendedPCWithdrawFlag','ExtendedPCRemoveBoxFlag'):
        assert name not in pc
    native=(ROOT/'engine/add_mon.asm').read_text().split('_MoveMon:',1)[1]
    assert native.index('.boxFull\n\tscf\n\tret')<native.index('callba FinishNativeMoveMon414G')
    assert native.count('callba FinishNativeMoveMon414G')==1
    remove=(ROOT/'engine/species_storage_414b.asm').read_text()
    assert remove.count('call ExtendedPCRemoveBoxFlag')==1


def test_save_and_script_source_contract():
    save=(ROOT/'engine/save.asm').read_text()
    assert 'ld hl, wMainDataStart\n\tld de, sMainData' in save
    assert 'ld hl, sMainData\n\tld de, wMainDataStart' in save
    wram=(ROOT/'wram.asm').read_text()
    assert wram.index('wMainDataStart::')<wram.index('wDayCareInUse::')<wram.index('wMainDataEnd::')
    script=(ROOT/'scripts/Daycarem.asm').read_text()
    assert 'ld [wDayCareInUse], a' not in script.split('.enoughMoney\n',1)[1]
    assert '.regionalMovesReady\n\txor a\n\tld [wLearningMovesFromDayCare], a' in script
    for path in ('engine/evos_moves.asm','engine/regional_forms.asm'):
        assert (ROOT/path).read_text().count('callba ApplyGeneratedLegacyMove414G')==1
    for path in ('scripts/Daycarem.asm','scripts/DayCareManScript.asm','engine/overworld/daycare_exp.asm'):
        assert 'ld a, [wDayCareInUse]\n\trrca' in (ROOT/path).read_text()

    assert 'jpba MarkLegacyDayCareEgg415K' in (ROOT/'engine/overworld/berrytree.asm').read_text()
