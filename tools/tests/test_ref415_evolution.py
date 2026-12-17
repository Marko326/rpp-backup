"""Actual native evolution commit source; stock stat math is an ABI stub."""
from test_ref415_capture import model, fixture, ROOT, PARTY, FLAGS, NICKS, EXTRA, BANK, LINK, NAMES
from test_ref414_creation import MON, LEVEL
from test_ref414_battle_identity import append_source
from ref414_species_native_audit import memory

SLOT, FORCE, LOCATION = 0xc630, 0xc631, 0xc632

def evolution_model(authorize=False):
    cpu=model(authorize)
    cpu.vals.update({'wWhichPokemon':SLOT,'wForceEvolution':FORCE,'wMonDataLocation':LOCATION,
                     'wPartyMon1Level - wPartyMon1':33, 'wPartyMon1MaxHP - wPartyMon1':34})
    src=(ROOT/'engine/species_evolution_415i.asm').read_text()
    append_source(cpu,src[src.index('SelectedEvolutionSidecar415I::'):src.index('HighEvolutionQuestion415I:')].replace('"@"','$50'))
    return cpu

def mon(slot=1,lv=23,low=1,flag=31,custom=False,hp=8,maxhp=20):
    pairs=[(1,0)]*6;pairs[slot]=(low,flag)
    m=fixture(pairs);m.update({SLOT:slot,FORCE:0,LOCATION:0})
    addr=PARTY+8+slot*44
    rec=bytearray(range(44));rec[0]=low;rec[1:3]=hp.to_bytes(2,'big');rec[33]=lv;rec[34:36]=maxhp.to_bytes(2,'big')
    m.update(memory(addr,rec));m.update(memory(NICKS+slot*11,(b'\x81\x50' if custom else NAMES[0]).ljust(11,b'\x50')))
    return m,addr

def test_high_evolution_gate_and_no_low_alias():
    for auth in (False,True):
        cpu=evolution_model(auth)
        for slot in range(6):
            for low,flag,lv in ((1,16,22),(2,16,23),(1,0,23),(1,32,23),(1,16,0),(1,16,101)):
                m,addr=mon(slot,lv,low,flag);trace=[]
                assert cpu.run('CommitHighEvolution415I',extra_mem=m,write_trace=trace)[3]
                assert not trace
            m,_=mon(slot);trace=[]
            out=cpu.run('PrepareHighEvolution415I',extra_mem=m,write_trace=trace)
            assert out[3]==(not auth)
            if auth:assert out[0:2]==(0x101,0x102)
            assert not trace

def test_publish_exact_slot_preserve_data_and_mark_high_dex():
    cpu=evolution_model(True)
    for slot in range(6):
        for custom in (False,True):
            for hp,maxhp,expected in ((0,20,0),(8,20,11),(1,100,1),(20,20,23)):
                m,addr=mon(slot,custom=custom,hp=hp,maxhp=maxhp)
                out=cpu.run('CommitHighEvolution415I',extra_mem=m);r=out[4]
                assert not out[3]
                assert (r[addr],r[PARTY+1+slot],r[FLAGS+slot])==(2,2,31)
                assert bytes(r[addr+j] for j in (1,2))==expected.to_bytes(2,'big')
                for j in [3,4,*range(8,34)]:assert r[addr+j]==m[addr+j]
                for j in range(6*44):
                    if not slot*44<=j<(slot+1)*44: assert r[PARTY+8+j]==m[PARTY+8+j]
                assert bytes(r[NICKS+slot*11+j] for j in range(11))==(b'\x81\x50' if custom else NAMES[1]).ljust(11,b'\x50')
                bit=249+2-209
                assert r[EXTRA+bit//8]==r[EXTRA+37+bit//8]==1<<(bit%8)

def test_reject_context_and_bad_hp_without_persistent_writes():
    cpu=evolution_model(True);m,addr=mon()
    for bad in (m|{BANK:2},m|{LINK:1},m|{FORCE:1},m|{addr+2:21},m|{addr+34:0,addr+35:0},m|{PARTY+2:2}):
        trace=[];out=cpu.run('CommitHighEvolution415I',extra_mem=bad,write_trace=trace)
        assert out[3]
        assert not any(PARTY<=a<PARTY+272 or FLAGS<=a<FLAGS+6 or NICKS<=a<NICKS+66 or EXTRA<=a<EXTRA+74 for a,_ in trace)

def test_stone_guard_all_sidecar_values():
    cpu=evolution_model(True)
    for flag in range(256):
        m,_=mon(flag=flag)
        out=cpu.run('RejectHighStoneEvolution415I',extra_mem=m)
        assert out[3]==bool(flag&0xf0) and out[1]&255==0

def test_live_hooks_precede_legacy_parser_and_learn_after_commit():
    ev=(ROOT/'engine/evos_moves.asm').read_text()
    src=(ROOT/'engine/species_evolution_415i.asm').read_text()
    assert ev.index('callba TryHighPartyEvolution415I')<ev.index('call LegacyEvoPointer414H')
    assert 'callba TryHighPartyEvolution415I\n\tjp c, Evolution_PartyMonLoop' in ev
    assert src.index('call CommitConfirmedHighEvolution415O')<src.index('call TryLearnSelectedPartyLevelMove414Q')
    assert 'callba RejectHighStoneEvolution415I\n\tret c' in (ROOT/'engine/evolution_stone_ui.asm').read_text()
    assert 'callba PrepareVitaminTarget415M' in (ROOT/'engine/items/items.asm').read_text()


def test_confirm_cancel_and_learn_only_after_success():
    cpu=evolution_model(True)
    choice,occurred,item,ui,learnt=0xc633,0xc634,0xc635,0xc636,0xc637
    cpu.vals.update({'wCurrentMenuItem':choice,'wEvolutionOccurred':occurred,'wcf91':item,
                     'uiChoice':ui,'learnt':learnt,'HighEvolutionQuestion415I':0x5c00,
                     'HighEvolutionSuccess415I':0x5c10})
    src=(ROOT/'engine/species_evolution_415i.asm').read_text()
    append_source(cpu,src[:src.index('SelectedEvolutionSidecar415I::')])
    # Deliberate UI clobber of selected slot and item scratch; check restore.
    append_source(cpu,'''SaveScreenTilesToBuffer1::
    ret
LoadScreenTilesFromBuffer1::
    ret
PrintText::
    ld a,0
    ld [wWhichPokemon],a
    ld [wcf91],a
    ret
Func_35f4::
    ld a,[uiChoice]
    ld [wCurrentMenuItem],a
    ret
TryLearnSelectedPartyLevelMove414Q::
    call HighEvolutionPartyPointer415I
    ld a,[hl]
    ld [learnt],a
    ret
''')
    for decision in (0,1):
        for slot in range(6):
            m,addr=mon(slot);m.update({ui:decision,occurred:0,item:0x28,learnt:0})
            out=cpu.run('TryHighPartyEvolution415I',extra_mem=m);r=out[4]
            assert out[3] and r[SLOT]==slot and r[item]==0x28
            assert r[addr]==(1 if decision else 2)
            assert r[occurred]==int(not decision)
            assert r[learnt]==(0 if decision else 2)
    m,addr=mon(1,flag=0);m.update({ui:0,occurred:0,item:0x28,learnt:0})
    out=cpu.run('TryHighPartyEvolution415I',extra_mem=m)
    assert not out[3] and out[4][addr]==1 and out[4][learnt]==0


def test_prepare_rejects_corrupt_hp_before_confirmation():
    cpu=evolution_model(True)
    for slot in range(6):
        for hp,maxhp in ((0,0),(1,0),(256,255),(255,256),(0,256),(256,256),(257,256),(9,8)):
            m,_=mon(slot,hp=hp,maxhp=maxhp);trace=[]
            out=cpu.run('PrepareHighEvolution415I',extra_mem=m,write_trace=trace)
            assert out[3]==(maxhp==0 or hp>maxhp)
            assert not trace


def test_confirmation_revalidates_both_full_identities():
    cpu=evolution_model(True)
    for slot in range(6):
        m,addr=mon(slot)
        for source,target in ((1,0x102),(0x102,0x102),(0x101,2),(0x101,0x101),(0x101,0x103),(0x101,0x102)):
            trace=[]
            out=cpu.run('CommitConfirmedHighEvolution415O',hl=source,de=target,extra_mem=m,write_trace=trace)
            good=(source,target)==(0x101,0x102)
            assert out[3]!=good
            assert out[4][addr]==(2 if good else 1)
            if not good: assert not trace
