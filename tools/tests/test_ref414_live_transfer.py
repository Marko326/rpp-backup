"""Execute live 414N preflight source with flat SRAM/WRAM fixtures.
No MBC, hardware, native mon copy, or actual BCD arithmetic emulation.
"""
from pathlib import Path
import re
from test_ref414_prepared_transfer import make_cpu
from ref414_species_native_audit import roster, memory

ROOT = Path(__file__).resolve().parents[2]
PARTY, BOX, LADY = 0xd100, 0xd500, 0xd800
PFLAGS, BFLAGS, HEADER = 0xc100, 0xa100, 0xa200
TYPE, SLOT, SELECTED = 0xc200, 0xc201, 0xc202
AUDIO, ENABLE, MODE, BANK = 0xc203, 0xc204, 0xc205, 0xc206
MONEY, COST, GROWTH = 0xc210, 0xff9f, 0xc215
NATIVE, CHARGED, NATIVE_FAIL, RELEASED, REMOVE_BOX = range(0xc220,0xc225)
PREFLIGHT = 'PreflightNativeMoveMon414N'


def cpu_model():
    cpu = make_cpu()
    cpu.vals.update({'wPartyCount':PARTY,'wNumInBox':BOX,'wDayCareInUse':LADY,
        'wExtendedPartyMoveFlags':PFLAGS,'sExtendedCurrentBoxMoveFlags':BFLAGS+0x40,'sLiveCurrentBoxMoveFlags415D':BFLAGS,
        'sLiveCurrentBoxChecksum415D':BFLAGS+20,'sLiveCurrentBoxMagic0415D':BFLAGS+21,'sLiveCurrentBoxMagic1415D':BFLAGS+22,
        'sExtendedCurrentBoxChecksum':BFLAGS+20,'sExtendedCurrentBoxMagic0':BFLAGS+21,
        'sExtendedCurrentBoxMagic1':BFLAGS+22,'sSpeciesCurrentBoxHeader414F':HEADER,
        'wMoveMonType':TYPE,'wWhichPokemon':SLOT,'wcf91':SELECTED,
        'wHaltAudio':AUDIO,'MBC1SRamEnable':ENABLE,'MBC1SRamBankingMode':MODE,'MBC1SRamBank':BANK,
        'SRAM_ENABLE':10,'EXT_BOX_MAGIC_0':0xa7,'EXT_BOX_MAGIC_1':0x51,'EXT_BOX_SEED':0xb7,
        'HIGH_SNAPSHOT_MAGIC0_414M':0xe5,'HIGH_SNAPSHOT_PENDING_414M':0xe6,'HIGH_SNAPSHOT_MAGIC1_414M':0x4d,
        'PARTY_TO_BOX':1,'DAYCARE_TO_PARTY':2,'PARTY_TO_DAYCARE':3,
        'hMoney':COST,'wPlayerMoney':MONEY,'wDayCareNumLevelsGrown':GROWTH,
        'nativeCalled':NATIVE,'chargeCalled':CHARGED,'nativeFail':NATIVE_FAIL,
        'releasedCalled':RELEASED,'wRemoveMonFromBox':REMOVE_BOX})
    pc = (ROOT/'engine/battle/extended_pc_flags.asm').read_text()
    bank = pc[pc.index('ExtendedPCEnableBank1:'):pc.index('; Bank 1 enabled. Validate')]
    validate = pc[pc.index('ValidateExtendedStoredBox:'):pc.index('; Bank 1 current box flags ->')]
    high = (ROOT/'engine/species_high_snapshot_414m.asm').read_text()
    header = high[high.index('IsHighSpeciesHeader414M::'):high.index('; Bank 1 selected; called by actual Continue')]
    live = (ROOT/'engine/species_live_transfer_414n.asm').read_text()
    # Native stub deliberately destroys hMoney to model scratch aliases. The
    # predef stub captures the address and value given to actual SubBCD.
    stubs = '''
_MoveMon::
    ld a,1
    ld [nativeCalled],a
    ld a,[nativeFail]
    and a
    jr nz,.bad
    xor a
    ld [hMoney],a
    ld [hMoney + 1],a
    ld [hMoney + 2],a
    ret
.bad
    scf
    ret
MoveMon::
    jp MoveMonChecked414N
RemovePokemon::
    ld a,1
    ld [releasedCalled],a
    ret
SubBCDPredef::
    ld a,[hl]
    ld [chargeCalled],a
    ret
'''
    high_box = (ROOT/'engine/species_box_persistence_415b.asm').read_text()
    detect = high_box.split('IsHighBoxSidecar415B::',1)[1].split('; HL=flag block.',1)[0]
    current = high_box.split('IsHighCurrentBox415B::',1)[1].split('; Called in bank 1',1)[0]
    validate_high = high_box.split('ValidateHighBoxSidecar415B::',1)[1].split('; HL=record, BC=flags.',1)[0]
    live_preflight = high_box.split('PreflightLiveCurrentBox415B::',1)[1].split('; Preserve the existing ordinary low path.',1)[0]
    write415d=(ROOT/'engine/species_live_write_415d.asm').read_text()
    cpu.vals.update(HIGH_BOX_MAGIC0_415B=0xa8,HIGH_BOX_MAGIC1_415B=0x52)
    live415c = (ROOT/'engine/species_live_read_415c.asm').read_text()
    lady=(ROOT/'engine/species_daycare_415k.asm').read_text().split('; Do not accept',1)[0]
    src = lady+'\n'+bank+validate+header+live+live415c+stubs+'\nIsHighBoxSidecar415B::'+detect+'\nIsHighCurrentBox415B::'+current+'\nValidateHighBoxSidecar415B::'+validate_high+'\nPreflightLiveCurrentBox415B::'+live_preflight+'\n'+write415d
    src = re.sub(r'^(\w+):$',r'\1::',src,flags=re.M).replace('jpba _MoveMon','jp _MoveMon').replace('predef SubBCDPredef','call SubBCDPredef')
    scope = ''
    for line in src.splitlines():
        line = line.split(';',1)[0].strip()
        if not line or line.startswith('ASSERT '): continue
        if line.endswith('::'):
            scope=line[:-2];cpu.labels[scope]=len(cpu.code);continue
        if re.fullmatch(r'\.\w+',line):
            cpu.labels[scope+line]=len(cpu.code);continue
        op,*args=line.split(None,1)
        cpu.code.append((scope,op,[v.strip() for v in args[0].split(',')] if args else []))
    return cpu


def fixture(op=0, party=((1,3),(208,15)), box=((1,12),), slot=0, lady=(1,5), valid=True):
    p,b=tuple(party),tuple(box)
    flags=bytes([f for _,f in b]+[0]*(20-len(b)))
    check=0xb7
    for f in flags:check^=f
    m=memory(PARTY,roster(0,p))|memory(BOX,roster(1,b))
    m |= memory(PFLAGS,bytes([f for _,f in p]+[0]*(6-len(p))))
    m |= memory(BFLAGS,flags+bytes([check,0xa7 if valid else 0,0x51]))
    m |= memory(HEADER,b'\0'*4)|memory(BFLAGS+0x40,flags+bytes([check,0xa7 if valid else 0,0x51]))
    if lady:
        low,f=lady
        m.update({LADY:1|((f&15)<<4)|((f&16)>>1),LADY+23:low})
    else:m.update({LADY:0,LADY+23:0})
    src=b if op==0 else p
    m.update({TYPE:op,SLOT:slot,SELECTED:src[slot][0] if slot<len(src) else 0,
        AUDIO:7,ENABLE:0,MODE:0,BANK:0,NATIVE:0,CHARGED:0,NATIVE_FAIL:0,RELEASED:0,REMOVE_BOX:0,GROWTH:4,
        COST:0,COST+1:5,COST+2:0x25})
    return m


def run(cpu,m,entry=PREFLIGHT):
    trace=[]
    result=cpu.run(entry,extra_mem=m,write_trace=trace,max_steps=10000)
    return result,trace


def assert_check(cpu,m,ok):
    result,trace=run(cpu,m)
    assert result[3] is not ok
    # Preflight may temporarily write bank control/audio registers only.
    assert all(addr in (AUDIO,ENABLE,MODE,BANK) for addr,_ in trace)
    assert result[4][AUDIO]==m[AUDIO]
    assert result[4][ENABLE]==result[4][MODE]==0


def test_all_live_transfer_directions_and_low_move_masks():
    cpu=cpu_model()
    for mask in range(16):
        for slot in range(6):
            p=[(1,mask)]*6
            assert_check(cpu,fixture(1,p,(),slot),True)
            assert_check(cpu,fixture(3,p,(),slot,lady=None),True)
        for slot in range(20):
            assert_check(cpu,fixture(0,((2,0),),[(1,mask)]*20,slot),True)
        assert_check(cpu,fixture(2,lady=(208,mask)),True)
    # Missing and corrupt low-page legacy masks retain the zero-mask fallback.
    assert_check(cpu,fixture(0,valid=False),True)
    m=fixture(0);m[BFLAGS+20]^=1;assert_check(cpu,m,True)
    assert_check(cpu,fixture(1,box=(),valid=False),True)


def test_high_page_and_invalid_selected_id_never_reach_native_copy():
    cpu=cpu_model()
    cases=[fixture(1,party=((1,16),(2,0))),fixture(3,party=((1,31),(2,0)),lady=None),
        fixture(0,box=((1,16),)),fixture(2,lady=(1,16)),fixture(0,box=((3,16),)),
        fixture(3,lady=(1,0)),fixture(1,party=((1,0),)),fixture(255)]
    for op in (0,1):
        m=fixture(op);m.update({BFLAGS+21:0xa8,BFLAGS+22:0x52});cases.append(m)
    for m in cases:
        assert_check(cpu,m,False)
        out,trace=run(cpu,m,'MoveMonChecked414N')
        assert out[3] and out[4][NATIVE]==0 and not any(a==NATIVE for a,_ in trace)
    for op in (0,1):
        m=fixture(op);m[SELECTED]=2;assert_check(cpu,m,False)
    m=fixture(1);m[PFLAGS]=0x20;assert_check(cpu,m,False)


def test_capacity_bounds_and_corrupt_roster_no_data_writes():
    cpu=cpu_model()
    for op in (0,1,2,3):
        m=fixture(op,lady=None if op==3 else (1,0))
        if op in (0,2):
            assert_check(cpu,m|{PARTY:255},False)
            assert_check(cpu,fixture(op,party=[(1,0)]*6),False)
        if op in (1,3):
            assert_check(cpu,m|{PARTY+8:2},False)
            assert_check(cpu,m|{PARTY+1:255},False)
            assert_check(cpu,m|{SLOT:255},False)
        if op==0:
            assert_check(cpu,m|{BOX+22:2},False)
            assert_check(cpu,m|{BOX+2:0},False)
            assert_check(cpu,m|{SLOT:255},False)
        if op==1:
            assert_check(cpu,fixture(op,box=[(1,0)]*20),False)
            assert_check(cpu,m|{BOX+2:0},False)
    assert_check(cpu,fixture(2,lady=None),False)


def test_money_transaction_only_after_success_and_cost_restored():
    cpu=cpu_model()
    for failure in (False,True):
        m=fixture(2);m[NATIVE_FAIL]=int(failure)
        out,trace=run(cpu,m,'MoveDayCareToPartyAndCharge414N')
        assert out[3] is failure
        assert out[4][NATIVE]==1
        assert out[4][CHARGED]==(0 if failure else 0x25)
        assert out[4][GROWTH]==(4 if failure else 0)
        assert [out[4][COST+i] for i in range(3)]==[0,5,0x25]
        if not failure:
            assert trace.index((NATIVE,1))<trace.index((CHARGED,0x25))
    m=fixture(2,lady=(1,16));out,trace=run(cpu,m,'MoveDayCareToPartyAndCharge414N')
    assert out[3] and out[4][NATIVE]==out[4][CHARGED]==0


def test_actual_caller_guards_and_bank_contract():
    home=(ROOT/'home.asm').read_text().split('\nMoveMon::',1)[1].split('\n; skips',1)[0]
    assert 'BANK(MoveMonChecked414N)' in home and 'call MoveMonChecked414N' in home
    pc=(ROOT/'engine/menu/bills_pc.asm').read_text()
    for label in ('BillsPCDeposit','BillsPCWithdraw'):
        section=pc.split('\n'+label+':',1)[1]
        copy=section.index('call MoveMon');fail=section.index('jr c, '+label,copy)
        assert copy<fail<section.index('call RemovePokemon',copy)
    day=(ROOT/'scripts/Daycarem.asm').read_text()
    deposit=day.split('.daycareInUse\n',1)[0]
    assert 'ld [wDayCareInUse], a' not in deposit
    assert day.index('call MoveMon')<day.index('jp c, .done',day.index('call MoveMon'))<day.index('call RemovePokemon')
    assert day.index('callba CheckRegisteredDayCare415K')<day.index('call LoadMonData')
    assert day.index('callba MoveDayCareToPartyAndCharge414N')<day.index('call PlaySoundWaitForCurrent')
    assert 'INCLUDE "engine/species_live_transfer_414n.asm"' in (ROOT/'main.asm').read_text()
