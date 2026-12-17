"""415D: real source instructions for native PC copies and live/saved sidecars.
No RGBDS link or hardware. High registration is overridden only in selected
CPU fixtures, never in the production source; stats calculation is stubbed in
native-copy tests and separately covered by the earlier header tests.
"""
from pathlib import Path
import re
from test_ref414_high_snapshot import make_cpu, run, get, BOX_HEADER
from test_ref415_box_persistence import fixture as snapshot_fixture, FLAGS, LIVE_FLAGS, RECORD, NATIVE, LIVE
from ref414_species_native_audit import memory, roster
from ref414_species_storage_audit import FLAG_PTR, pack
from test_ref414_live_transfer import cpu_model, fixture, PARTY, BOX, PFLAGS, BFLAGS, HEADER, TYPE, SLOT, SELECTED, REMOVE_BOX, NATIVE as NATIVE_CALL
from test_ref414_battle_identity import append_source

ROOT=Path(__file__).resolve().parents[2]


def sidecar(pairs):
    flags=bytes(f for _,f in pairs).ljust(20,b'\0')
    checksum=0xb7
    for v in flags: checksum^=v
    return flags+bytes([checksum,0xa8 if any(f&16 for f in flags) else 0xa7,0x52 if any(f&16 for f in flags) else 0x51])


def save_record(cpu,pairs):
    m,data,flags=snapshot_fixture(pairs,any(f&16 for _,f in pairs))
    begun=run(cpu,'BeginCurrentBoxSnapshot415B',m)[4]
    out=run(cpu,'SealCurrentBoxSnapshot415B',begun)
    assert not out[3]
    return out[4],data,flags


def test_live_mutation_does_not_modify_saved_high_record_and_restart_restores_it():
    cpu=make_cpu()
    pairs=[(1,3),(1,31),(208,15)]
    saved,native,flags=save_record(cpu,pairs)
    # Independent shadow is stale from a previous session. Continue replaces it.
    m=saved|memory(LIVE_FLAGS,bytes([255])*23)
    trace=[]
    restored=run(cpu,'RestoreLiveCurrentBoxFlags415D',m,write_trace=trace)
    assert not restored[3] and get(restored[4],LIVE_FLAGS,23)==flags
    assert all(LIVE_FLAGS<=addr<LIVE_FLAGS+23 for addr,_ in trace)
    # Actual withdrawal writer appends full 5-bit sidecar to native party.
    m=restored[4]|{cpu.vals['wWhichPokemon']:1,cpu.vals['wPartyCount']:2,
                    cpu.vals['wExtendedMoveFlagsScratch']:0,cpu.vals['wHaltAudio']:0}
    m|=memory(FLAG_PTR,bytes(6))
    out=run(cpu,'ExtendedPCWithdrawFlag',m)
    assert not out[3] and out[4][FLAG_PTR+1]==31
    # Native box removal already changed count; execute real removal writer.
    m=out[4]|{cpu.vals['wNumInBox']:2}
    trace=[];removed=run(cpu,'ExtendedPCRemoveBoxFlag',m,write_trace=trace)
    assert not removed[3] and get(removed[4],LIVE_FLAGS,23)==sidecar([(1,3),(208,15)])
    for ptr,n in ((FLAGS,23),(RECORD,44),(BOX_HEADER,4),(NATIVE,len(native))):
        assert get(removed[4],ptr,n)==get(saved,ptr,n)
        assert all(not ptr<=addr<ptr+n for addr,_ in trace)
    assert not run(cpu,'ValidateHighCurrentBox415B',removed[4])[3]
    # Power off without Save -> Continue reads the unchanged committed record.
    restarted=run(cpu,'RestoreLiveCurrentBoxFlags415D',removed[4])
    assert not restarted[3] and get(restarted[4],LIVE_FLAGS,23)==flags


def test_promotion_and_last_high_demotion_publish_only_after_native_copy():
    cpu=make_cpu()
    for before,after in (([(1,4)],[(1,4),(1,31)]), ([(1,31)],[]), ([(1,31),(208,15)],[(208,15)]), ([(2,18)],[(1,27),(2,18)])):
        saved,old_native,old_flags=save_record(cpu,before)
        new_native=roster(1,after)+bytes(i%256 for i in range(440))
        new_flags=sidecar(after)
        live=saved|memory(LIVE,new_native)|memory(LIVE_FLAGS,new_flags)
        trace=[]
        begun=run(cpu,'BeginLiveCurrentBoxSnapshot415D',live,write_trace=trace)
        assert get(begun[4],BOX_HEADER,2)==b'\xe6\x4d'
        assert get(begun[4],FLAGS,23)==old_flags
        assert get(begun[4],NATIVE,len(old_native))==old_native
        assert run(cpu,'IsHighCurrentBox415B',begun[4])[3]
        # CopyData is the actual stock non-VRAM copy, not a Python sidecar rewrite.
        copied=run(cpu,'CopyData',begun[4],hl=LIVE,de=NATIVE,b=len(new_native)>>8,c=len(new_native)&255)[4]
        trace=[];published=run(cpu,'PublishLiveCurrentBoxSnapshot415D',copied,write_trace=trace)
        assert not published[3] and get(published[4],FLAGS,23)==new_flags
        assert get(published[4],RECORD,44)==pack(1,after)
        assert get(published[4],NATIVE,len(new_native))==new_native
        high=any(f&16 for _,f in after)
        assert run(cpu,'IsHighCurrentBox415B',published[4])[3]==high
        check='ValidateHighCurrentBox415B' if high else 'ValidateCurrentBoxSnapshot414F'
        assert not run(cpu,check,published[4])[3]
        # Saved-sidecar copy is complete before committing the final header.
        assert max(i for i,(addr,_) in enumerate(trace) if FLAGS<=addr<FLAGS+23)<max(i for i,(addr,_) in enumerate(trace) if addr==BOX_HEADER)
        assert get(run(cpu,'RestoreLiveCurrentBoxFlags415D',published[4])[4],LIVE_FLAGS,23)==new_flags


def test_old_save_missing_optional_flags_zeroes_only_shadow_and_new_game_isolated():
    cpu=make_cpu();saved,_,_=save_record(cpu,[(1,4)])
    for invalid in (bytes(23),bytes([255])*23,sidecar([(1,4)])[:20]+b'\x00\xa7\x51'):
        # No high header; only recognized old signature plus raw high bit
        # would deliberately fail closed rather than count as missing.
        m=saved|memory(FLAGS,invalid)|memory(BOX_HEADER,bytes(4))
        trace=[];out=run(cpu,'RestoreLiveCurrentBoxFlags415D',m,write_trace=trace)
        assert not out[3] and get(out[4],LIVE_FLAGS,23)==sidecar([])
        assert get(out[4],FLAGS,23)==invalid
        assert all(LIVE_FLAGS<=addr<LIVE_FLAGS+23 for addr,_ in trace)
    # New game does not rewrite a still-existing previous save's identities.
    m=saved|memory(LIVE_FLAGS,sidecar([(1,31)]))|{cpu.vals['wHaltAudio']:0}
    out=run(cpu,'ResetExtendedCurrentBoxFlags',m)[4]
    assert get(out,LIVE_FLAGS,23)==sidecar([])
    assert get(out,FLAGS,23)==get(saved,FLAGS,23) and get(out,BOX_HEADER,4)==get(saved,BOX_HEADER,4)


def test_all_five_bit_writers_and_front_insertion_preserve_high_neighbors():
    cpu=make_cpu()
    for flag in range(32):
        for slot in (0,1,9,19):
            pairs=[(1,0)]*slot
            m=memory(LIVE_FLAGS,sidecar(pairs))|memory(FLAGS,sidecar([(2,31)]))|memory(BOX_HEADER,b'\xe5\x4d\x00\x00')
            m|=memory(FLAG_PTR,bytes([flag,0,0,0,0,0]))
            m|={cpu.vals['wWhichPokemon']:0,cpu.vals['wNumInBox']:slot+1,cpu.vals['wHaltAudio']:0,cpu.vals['wExtendedMoveFlagsScratch']:0}
            out=run(cpu,'ExtendedPCDepositFlag',m)
            assert not out[3] and get(out[4],LIVE_FLAGS,23)==sidecar(pairs+[(1,flag)])
            assert get(out[4],FLAGS,23)==get(m,FLAGS,23) and get(out[4],BOX_HEADER,4)==get(m,BOX_HEADER,4)
            m=out[4]|{cpu.vals['wWhichPokemon']:slot,cpu.vals['wPartyCount']:2}
            out=run(cpu,'ExtendedPCWithdrawFlag',m)
            assert not out[3] and out[4][FLAG_PTR+1]==flag
            m=out[4]|{cpu.vals['wNumInBox']:slot}
            out=run(cpu,'ExtendedPCRemoveBoxFlag',m)
            assert not out[3] and get(out[4],LIVE_FLAGS,23)==sidecar(pairs)
    cpu.vals['wExtendedBattleMoveFlags']=0xc410
    for flag in range(16):
        pairs=[(1,31),(2,18),(208,4)]
        m=memory(LIVE_FLAGS,sidecar(pairs))|{cpu.vals['wNumInBox']:4,0xc410:flag<<4,cpu.vals['wHaltAudio']:0}
        out=run(cpu,'RecordNewFrontBoxSidecar414F',m)
        assert get(out[4],LIVE_FLAGS,23)==sidecar([(1,flag)]+pairs)


def native_model(allow_high=False):
    cpu=cpu_model()
    pc=(ROOT/'engine/battle/extended_pc_flags.asm').read_text()
    pc=pc[pc.index('ExtendedPCEnableBank1:'):pc.index('; Current box index')]
    pc=re.sub(r'^(\w+):$',r'\1::',pc,flags=re.M)
    native=(ROOT/'engine/add_mon.asm').read_text().split('_MoveMon:',1)[1]
    native='_MoveMon::'+native
    day=(ROOT/'engine/species_daycare_414g.asm').read_text().split('DecodePackedDayCareSidecar414G::',1)[0]
    home=(ROOT/'home.asm').read_text()
    skip=home.split('SkipFixedLengthTextEntries::',1)[1].split('; Compare strings',1)[0]
    fill=home.split('FillMemory::',1)[1].split('\n\n',1)[0]
    until=home.split('CopyDataUntil::',1)[1].split('\n\n',1)[0]
    copy=(ROOT/'home/copy.asm').read_text().split('\nCopyData::',1)[1].split('\n.fast\n',1)[1].split('\n\n',1)[0]
    remove=(ROOT/'engine/remove_pokemon.asm').read_text().replace('_RemovePokemon:','_RemovePokemon::',1)
    append_source(cpu,pc+'\n'+day+'\n'+native+'\n'+remove+'\nSkipFixedLengthTextEntries::'+skip+'\nFillMemory::'+fill+'\nCopyDataUntil::'+until+'\nCopyData::\n.fast\n'+copy+'''
LoadMonData::
    ret
CalcLevelFromExperienceWithHeader414O::
    ld d,23
    ret
CalcStats::
    ret
''')
    cpu.vals.update({'wPartyMons':PARTY+8,'wBoxMons':BOX+22,'wPartyMonOT':PARTY+8+6*44,
        'wPartyMonNicks':PARTY+8+6*44+6*11,'wPokedexOwned':PARTY+8+6*44+12*11,
        'wBoxMonOT':BOX+22+20*33,'wBoxMonNicks':BOX+22+20*33+20*11,
        'wBoxMonNicksEnd':BOX+22+20*33+40*11,'wExtendedMoveFlagsScratch':0xc400,
        'wDayCareMon':0xe017,'wDayCareMonOT':0xe000,'wDayCareMonName':0xe00b,'wMonDataLocation':0xc401,'wCurEnemyLVL':0xc402,'NAME_LENGTH':11})
    if allow_high:
        # TEST MODEL ONLY: verify future routing by changing the resolver
        # entry pointer. The production gate is asserted closed separately.
        cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['ResolveStorageSpeciesIdentity414M']
    return cpu


def native_fixture(pairs,domain):
    cap,stride=(6,44) if domain==0 else (20,33)
    data=bytearray(roster(domain,pairs))
    for i,(low,_) in enumerate(pairs):
        start=cap+2+i*stride
        data[start:start+stride]=bytes([low]+[(11*i+j)%250 for j in range(1,stride)])
    return bytes(data)+bytes((i+33*domain)%250 for i in range(2*cap*11))


def test_real_native_move_mon_copy_and_remove_same_low_different_page():
    cpu=native_model(True)
    for flag in (0,15,16,31):
        for op,slot in ((0,0),(0,19),(1,0),(1,5)):
            party=[(1,0)]*(2 if op==0 else 6)
            box=[(1,0)]*(20 if op==0 else 3)
            src=box if op==0 else party
            src[slot]=(1,flag)
            m=fixture(op,party=party,box=box,slot=slot)
            m|=memory(PARTY,native_fixture(party,0))|memory(BOX,native_fixture(box,1))|memory(BFLAGS,sidecar(box))
            m[cpu.vals['wExtendedMoveFlagsScratch']]=0
            m[cpu.vals['wDayCareMon']]=0
            before=m.copy()
            out=cpu.run('MoveMonChecked414N',extra_mem=m,max_steps=30000)
            assert not out[3],(flag,op,slot)
            data=out[4]
            srcbase,dstbase=(BOX,PARTY) if op==0 else (PARTY,BOX)
            srcoff,dstoff=(22,8) if op==0 else (8,22)
            srcstride,dststride=(33,44) if op==0 else (44,33)
            old_count=before[dstbase];dst=dstbase+dstoff+old_count*dststride
            source=srcbase+srcoff+slot*srcstride
            assert data[dstbase]==old_count+1 and data[dstbase+old_count+1]==1 and data[dstbase+old_count+2]==255
            expected=bytearray(get(before,source,33))
            if op==1: expected[3]=before[source+33]
            assert get(data,dst,33)==bytes(expected)
            for srcname,dstname in (('wBoxMonOT','wPartyMonOT'),('wBoxMonNicks','wPartyMonNicks')) if op==0 else (('wPartyMonOT','wBoxMonOT'),('wPartyMonNicks','wBoxMonNicks')):
                assert get(data,cpu.vals[dstname]+old_count*11,11)==get(before,cpu.vals[srcname]+slot*11,11)
            assert data[PFLAGS+old_count if op==0 else BFLAGS+old_count]==flag
            assert data[srcbase]==before[srcbase] # caller has not removed source yet
            # Native removal and its shared sidecar shift are executed separately
            # because the historical CPU runner intentionally stubs their calls.
            data[REMOVE_BOX]=int(op==0)
            removed=cpu.run('_RemovePokemon',extra_mem=data,max_steps=30000)[4]
            shifted=cpu.run('ExtendedPCRemoveBoxFlag' if op==0 else 'ExtendedPCRemovePartyFlag',extra_mem=removed,max_steps=30000)[4]
            assert shifted[srcbase]==before[srcbase]-1
            expected_pairs=src[:slot]+src[slot+1:]
            ptr=BFLAGS if op==0 else PFLAGS
            assert get(shifted,ptr,len(expected_pairs))==bytes(f for _,f in expected_pairs)
            assert get(shifted,ptr+(len(expected_pairs)),1)==b'\0'


def test_production_gate_and_corrupt_live_high_reject_before_native_copy():
    cpu=native_model(False)
    for op in (0,1):
        party=[(1,0),(1,31)] if op==1 else [(1,0)]
        box=[(1,31)] if op==0 else []
        m=fixture(op,party=party,box=box,slot=1 if op==1 else 0)
        m|=memory(PARTY,native_fixture(party,0))|memory(BOX,native_fixture(box,1))|memory(BFLAGS,sidecar(box))
        trace=[];out=cpu.run('MoveMonChecked414N',extra_mem=m,write_trace=trace)
        assert out[3] and out[4][NATIVE_CALL]==0
        assert out[4][PARTY]==m[PARTY] and out[4][BOX]==m[BOX]
    cpu=native_model(True)
    m=fixture(0,party=[(1,0)],box=[(1,31)])|memory(BFLAGS,sidecar([(1,31)]))
    for ptr in (BFLAGS+20,BFLAGS+21,BFLAGS+22):
        bad=m|{ptr:m[ptr]^1};trace=[]
        out=cpu.run('MoveMonChecked414N',extra_mem=bad,write_trace=trace)
        assert out[3] and out[4][PARTY]==m[PARTY] and out[4][BOX]==m[BOX]
        assert not any(BFLAGS<=addr<BFLAGS+23 for addr,_ in trace)


def test_live_and_saved_routes_wired_without_moving_old_addresses():
    sram=(ROOT/'sram.asm').read_text()
    assert sram.index('sSpeciesDexBits414I::')<sram.index('sLiveCurrentBoxMoveFlags415D::')<sram.index('SECTION "Saved Boxes 1"')
    pc=(ROOT/'engine/battle/extended_pc_flags.asm').read_text()
    assert 'sExtendedCurrentBoxMoveFlags' not in pc and 'sSpeciesCurrentBoxHeader414F' not in pc
    load=(ROOT/'engine/species_high_snapshot_414m.asm').read_text().split('LoadSAV1HighGuard414M::',1)[1].split('SAVCheckSumForLoad414M::',1)[0]
    assert load.index('call RejectHighSpeciesMainSave414M')<load.index('call CopyData')<load.index('call RestoreLiveCurrentBoxFlags415D')
    save=(ROOT/'engine/species_box_persistence_415b.asm').read_text().split('SaveCurrentBoxNative415B::',1)[1].split('IsHighStoredBoxAt415B::',1)[0]
    assert save.index('call BeginLiveCurrentBoxSnapshot415D')<save.index('call CopyData')<save.index('ld [sMainDataCheckSum],a')<save.index('call PublishLiveCurrentBoxSnapshot415D')
    assert 'jpba BeginLiveCurrentBoxSnapshot415D' in (ROOT/'engine/species_box_save_hooks_414f.asm').read_text()
    assert 'jr nz, .invalid' in (ROOT/'engine/species_identity_414a.asm').read_text().split('ResolveRegisteredSpeciesIdentity414A::',1)[1]
