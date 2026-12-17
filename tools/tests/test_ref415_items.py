"""415M selected identity, stat-item gate and teaching flags. Real source
instructions; bank switching, legacy header and UI/stat math are not simulated.
"""
from test_ref415_relearn import model as base_model, setup, ROOT, PARTY, FLAGS, SLOT, MARK
from test_ref414_battle_identity import append_source, HEADER
from ref414_species_native_audit import memory
import re

LOW, LOW2, LV, MACHINE, MOVE, TEMP = range(0xc570,0xc576)
TUTOR_TABLE=0x6900


def model(authorize=False):
    cpu=base_model(authorize)
    cpu.vals.update({'wd0b5':LOW,'wd11e':LOW2,'wCurEnemyLVL':LV,
        'MAX_LEVEL':100,'wSelectedMachineIndex':MACHINE,'wMoveNum':MOVE,
        'wTempMoveID':TEMP,'wMonHLearnset':HEADER+20,'wMonHMoves':HEADER+15,
        'MoveTutorMoves':TUTOR_TABLE,'FLAG_TEST':2})
    # Regional header carry means a form, NOT failure. Check the selected slot
    # reaches the original resolver, and synthesize distinct stock eligibility.
    append_source(cpu,'''RegionalFormLoadPartyMonHeader::
    ld a,[wWhichPokemon]
    inc a
    ld [marker],a
    ld hl,wMonHMoves
    ld b,12
    xor a
.clear
    ld [hli],a
    dec b
    jr nz,.clear
    ld a,$80
    ld [wMonHLearnset],a
    ld a,1
    ld [wMonHMoves],a
    scf
    ret
''')
    append_source(cpu,(ROOT/'engine/species_items_415m.asm').read_text())
    t=(ROOT/'engine/items/tms.asm').read_text()
    body=t[t.index('CanLearnTM:'):t.index('; converts TM/HM')]+t[t.index('CanLearnTutor:'):t.index('; converts Move Tutor')]
    body=re.sub(r'^(\w+):$',r'\1::',body,flags=re.M).replace('predef_jump FlagActionPredef','jp FlagAction').replace('predef FlagActionPredef','call FlagAction')
    append_source(cpu,body)
    f=(ROOT/'engine/flag_action.asm').read_text().split('FlagAction:',1)[1]
    append_source(cpu,'FlagAction::'+f)
    return cpu


def fixture(slot,low,flag,level=23):
    m,_=setup(slot,low,flag,level=level)
    m.update({LOW:0xaa,LOW2:0xbb,LV:0xcc,MACHINE:8,MOVE:17,TEMP:0xff})
    m.update(memory(HEADER,bytes([255])*28))
    m.update(memory(TUTOR_TABLE,bytes([17,18]+[0]*30)))
    # Force distinct teaching masks on both synthetic high headers.
    for i in range(2):
        h=0x5100+0x100*i
        m.update(memory(h+15,bytes(12)))
        m[h+15]=1 if i==0 else 2
        m[h+20]=0x80 if i==0 else 0x40
    return m


def test_registered_header_abi_and_no_low_alias():
    for auth in (False,True):
        cpu=model(auth)
        for slot in range(6):
            for low,flag in ((1,0),(208,15),(1,16),(2,31),(3,16),(1,32),(209,0)):
                m=fixture(slot,low,flag);out=cpu.run('LoadRegisteredPartyHeader415M',de=0x1234,extra_mem=m);r=out[4]
                valid=flag<16 and low<=208 or auth and flag in (16,31) and low in (1,2)
                assert out[1]==0x1234 and out[3]==(not valid)
                if not valid: assert r[MARK]==0 and r[HEADER]==255
                elif flag<16: assert r[MARK]==slot+1 and r[LOW]==low
                else:
                    assert r[MARK]==0 and r[HEADER]==0 and r[LOW]==low
                    h=0x5100+(low-1)*0x100
                    assert bytes(r[HEADER+j] for j in range(28))==bytes(m[h+j] for j in range(28))


def test_vitamin_target_preserves_bag_slot_and_fails_before_mutation():
    for auth in (False,True):
        cpu=model(auth)
        for slot in range(6):
            for low,flag in ((1,0),(208,15),(1,16),(2,31),(3,16),(1,32)):
                for level in (0,1,23,100,101,255):
                    m=fixture(slot,low,flag,level);m[SLOT]=19;trace=[]
                    out=cpu.run('PrepareVitaminTarget415M',de=slot*256+0x28,extra_mem=m,write_trace=trace);r=out[4]
                    valid=(flag<16 or auth and low in (1,2) and flag<32) and 1<=level<=100
                    assert out[3]==(not valid) and out[1]==slot*256+0x28 and r[SLOT]==19
                    assert r[LV]==(level if valid else 0xcc) and r[LOW2]==(low if valid else 0xbb)
                    assert not any(PARTY<=addr<PARTY+272 or FLAGS<=addr<FLAGS+6 for addr,_ in trace)
        for slot in (6,255):
            m=fixture(0,1,0);m[SLOT]=19
            out=cpu.run('PrepareVitaminTarget415M',de=slot*256+0x28,extra_mem=m)
            assert out[3] and out[4][SLOT]==19


def test_corrupt_identity_or_header_rejected():
    cpu=model(True);m=fixture(2,1,16)
    for bad in (m|{PARTY+8+2*44:2},m|{PARTY:7},m|{PARTY+7:0},m|{0x5100:1}):
        out=cpu.run('LoadRegisteredPartyHeader415M',extra_mem=bad)
        assert out[3] and out[4][HEADER]==255 and out[4][MARK]==0


def test_real_teaching_entry_flags_bounds_and_far_tutor_result():
    cpu=model(True)
    for slot in range(6):
        for low,flag in ((1,0),(1,16),(2,16),(3,16),(1,32)):
            m=fixture(slot,low,flag)
            for machine in (0,7,8,55,56,255):
                out=cpu.run('CanLearnTM',extra_mem=m|{MACHINE:machine})
                # synthetic stock and high1 set bit7; high2 sets bit6.
                expected=128 if (flag,low) in ((0,1),(16,1)) and machine==8 else 64 if (flag,low)==(16,2) and machine==7 else 0
                assert out[2]==expected
            for move in (0,17,18,19,255):
                out=cpu.run('CanLearnTutor',extra_mem=m|{MOVE:move})
                expected=1 if (flag,low) in ((0,1),(16,1)) and move==17 else 2 if (flag,low)==(16,2) and move==18 else 0
                assert out[2]==expected and out[4][TEMP]==expected
    # Closed production gate rejects high-page even with all-ones stale header.
    cpu=model();m=fixture(0,1,16)
    assert cpu.run('CanLearnTM',extra_mem=m)[2]==0
    assert cpu.run('CanLearnTutor',extra_mem=m)[4][TEMP]==0


def test_live_item_failure_branch_precedes_all_mutations_and_deduction():
    s=(ROOT/'engine/items/items.asm').read_text().split('.useVitamin\n\t;',1)[1]
    assert 'push hl\n\tcallba PrepareVitaminTarget415M\n\tpop hl\n\tjp c,.healingItemNoEffect' in s
    assert s.index('jp c,.healingItemNoEffect')<s.index('ld [hl],a')<s.index('call RemoveUsedItem')
    full=(ROOT/'engine/items/items.asm').read_text()
    assert '.healingItemNoEffect\n\tcall ItemUseNoEffect' in full
    assert 'ItemUseFailed:\n\txor a\n\tld [wActionResultOrTookBattleTurn],a' in full
    assert 'INCLUDE "engine/species_items_415m.asm"' in (ROOT/'main.asm').read_text()
