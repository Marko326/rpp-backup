"""415C source-instruction tests, no actual MBC, RGBDS link or gameplay."""
from pathlib import Path
from test_ref414_live_transfer import (cpu_model, fixture, run, assert_check,
    PARTY, BOX, BFLAGS, PFLAGS, TYPE, SLOT, SELECTED, HEADER, RELEASED,
    REMOVE_BOX, AUDIO, ENABLE, MODE, BANK)
from test_ref415_party_summary import model, run as summary_run, IDENT, LOCATION, LOADED
from test_ref414_battle_identity import fixture as party_fixture, HEADER as MON_HEADER, MARK
from test_ref414_native_runtime import make_catalog_memory
from test_ref414_national_dex import DEST
from ref414_species_native_audit import memory, roster

ROOT=Path(__file__).resolve().parents[2]

def test_legacy_preflight_rejects_corrupt_nonselected_members():
    cpu=cpu_model()
    for op in (0,1,2,3):
        m=fixture(op,party=((1,0),(208,15)),box=((1,0),(2,15)),lady=None if op==3 else (1,0))
        assert_check(cpu,m,True)
        for address,value in ((PARTY+8+44,1),(PFLAGS+1,16),(PFLAGS+1,32)):
            assert_check(cpu,m|{address:value},False)
        if op in (0,1):
            assert_check(cpu,m|{BOX+22+33:1},False)


def test_release_preflight_checks_before_removal_even_full_party():
    cpu=cpu_model()
    for old_type in (0,1,2,3,255):
        m=fixture(0,party=((1,0),)*6,box=((1,0),(208,15)),slot=1)
        m[TYPE]=old_type
        result,trace=run(cpu,m,'TryReleaseCurrentBoxMon415C')
        assert not result[3] and result[4][RELEASED]==result[4][REMOVE_BOX]==1
        assert result[4][TYPE]==old_type and result[4][AUDIO]==m[AUDIO]
        assert result[4][ENABLE]==result[4][MODE]==0
        for bad in ({SLOT:2},{SELECTED:2},{BOX+22:2},
                    {BFLAGS:16},{BFLAGS+21:0xa8,BFLAGS+22:0x52}):
            result,trace=run(cpu,m|bad,'TryReleaseCurrentBoxMon415C')
            assert result[3] and result[4][RELEASED]==result[4][REMOVE_BOX]==0
            assert result[4][TYPE]==old_type and result[4][AUDIO]==m[AUDIO]
            assert not any(addr in (RELEASED,REMOVE_BOX) for addr,_ in trace)


def box_fixture(cpu, pairs, slot=0, high=True):
    vals=cpu.vals
    data=bytes(f for _,f in pairs).ljust(20,b'\0'); check=0xb7
    for f in data: check^=f
    flags=data+bytes([check,0xa8 if high else 0xa7,0x52 if high else 0x51])
    return (memory(vals['wNumInBox'],roster(1,pairs))|memory(vals['sLiveCurrentBoxMoveFlags415D'],flags)|
        memory(vals['sSpeciesCurrentBoxHeader414F'],bytes([0xe6,0x4d,0,0]) if high else bytes(4))|
        {vals['wWhichPokemon']:slot,vals['wHaltAudio']:7,vals['MBC1SRamEnable']:0,
         vals['MBC1SRamBankingMode']:0,vals['MBC1SRamBank']:0,LOCATION:2,LOADED:pairs[slot][0],
         IDENT:pairs[slot][0]})


def test_actual_loaded_header_resolves_party_and_box_high_without_low_alias():
    cpu,data=model(); _,native=make_catalog_memory()
    for low in (1,2):
        for mask in range(16):
            p=data|party_fixture(pairs=((low,0),(low,16|mask)),slot=1)|{LOCATION:0,LOADED:low}
            for loc in (p,p|box_fixture(cpu,[(low,0),(low,16|mask)],1)):
                trace=[]
                out=summary_run(cpu,loc,'LoadSelectedMonHeader415C',de=0x1234,write_trace=trace)
                assert not out[3] and out[1]==0x1234 and out[4][MARK]==0
                assert bytes(out[4][MON_HEADER+i] for i in range(28))==native[256+low][0]
                if loc[LOCATION]==2:
                    vals=cpu.vals
                    assert out[4][vals['wHaltAudio']]==7
                    assert out[4][vals['MBC1SRamEnable']]==out[4][vals['MBC1SRamBankingMode']]==0
                    assert all(addr<vals['sLiveCurrentBoxMoveFlags415D'] or addr>=vals['sLiveCurrentBoxMoveFlags415D']+23 for addr,_ in trace)
                bad=summary_run(cpu,loc|{LOADED:3},'LoadSelectedMonHeader415C')
                assert bad[3] and bad[4][MARK]==0
                assert bytes(bad[4][MON_HEADER+i] for i in range(28))==bytes(28)


def test_box_summary_uses_national_number_and_native_growth_or_legacy():
    cpu,data=model(); _,native=make_catalog_memory()
    for low in (1,2):
        pairs=[(low,0),(low,31)]
        common=data|party_fixture()
        m=common|box_fixture(cpu,pairs,1)
        out=summary_run(cpu,m,'PrintSummaryNationalNumber415A',de=DEST)
        ptr=out[1];assert (out[4][ptr]<<8|out[4][ptr+1])==208+low
        out=summary_run(cpu,m,'LoadSummaryExperienceHeader415A')
        assert not out[3] and bytes(out[4][MON_HEADER+i] for i in range(28))==native[256+low][0]
        # Selected low alias in a valid high box stays on the legacy path.
        m=common|box_fixture(cpu,pairs,0)
        out=summary_run(cpu,m,'LoadSummaryExperienceHeader415A')
        assert not out[3] and out[4][MARK]==77
        # Bad high-format checksum cannot silently load legacy species.
        m=common|box_fixture(cpu,pairs,1)
        m[cpu.vals['sLiveCurrentBoxChecksum415D']]^=1
        assert summary_run(cpu,m,'LoadSummaryExperienceHeader415A')[3]
        m=common|box_fixture(cpu,[(low,7)],0,False)
        out=summary_run(cpu,m,'LoadSummaryExperienceHeader415A')
        assert not out[3] and out[4][MARK]==77


def test_box_move_mask_preserves_only_move_bits_and_bad_high_rejects():
    cpu,data=model(); cpu.vals['wExtendedStatusMoveFlags']=0xc401
    for mask in range(16):
        common=data|party_fixture()
        for pairs,slot,high in (([(1,0),(1,16|mask)],1,True), ([(2,mask),(1,16)],0,True), ([(1,mask)],0,False)):
            m=common|box_fixture(cpu,pairs,slot,high)|{0xc401:255}
            trace=[]
            out=summary_run(cpu,m,'ReadExtendedCurrentBoxStatusMask',write_trace=trace)
            assert out[4][0xc401]==mask
            assert not any(cpu.vals['sLiveCurrentBoxMoveFlags415D']<=addr<cpu.vals['sLiveCurrentBoxMoveFlags415D']+23 for addr,_ in trace)
            if high:
                m[cpu.vals['sLiveCurrentBoxChecksum415D']]^=1
                assert summary_run(cpu,m,'ReadExtendedCurrentBoxStatusMask')[4][0xc401]==0


def test_daycare_loaded_header_uses_packed_species_bit_but_not_new_registration():
    cpu,data=model(); _,native=make_catalog_memory()
    lady=cpu.vals['wDayCareInUse']
    for low in (1,2):
        for mask in range(16):
            m=data|party_fixture()|{LOCATION:3,LOADED:low,lady:9|(mask<<4),lady+23:low}
            out=summary_run(cpu,m,'LoadSelectedMonHeader415C')
            assert not out[3] and bytes(out[4][MON_HEADER+i] for i in range(28))==native[256+low][0]
            assert summary_run(cpu,m|{lady:8|(mask<<4)},'LoadSelectedMonHeader415C')[3]
            out=summary_run(cpu,m|{lady:1|(mask<<4)},'LoadSelectedMonHeader415C')
            assert out[4][MARK]==77


def test_runtime_wiring_and_gate_still_closed():
    load=(ROOT/'engine/load_mon_data.asm').read_text()
    assert load.index('call CopyData')<load.index('callba LoadSelectedMonHeader415C')
    move=(ROOT/'engine/add_mon.asm').read_text().split('_MoveMon:',1)[1]
    assert move.index('call LoadMonData')<move.index('callba CalcLevelFromExperienceWithHeader414O')<move.index('call CalcStats')
    assert 'callba CalcLevelFromExperience\n' not in move
    pc=(ROOT/'engine/menu/bills_pc.asm').read_text().split('BillsPCRelease:',1)[1].split('BillsPCChangeBox:',1)[0]
    assert 'callba TryReleaseCurrentBoxMon415C\n\tjr c, .loop' in pc
    assert 'call RemovePokemon' not in pc
    gate=(ROOT/'engine/species_identity_414a.asm').read_text().split('ResolveRegisteredSpeciesIdentity414A::',1)[1]
    assert 'ld a, h\n    and a\n    jr nz, .invalid' in gate
    assert 'INCLUDE "engine/species_live_read_415c.asm"' in (ROOT/'main.asm').read_text()
