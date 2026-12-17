"""415L: actual source instructions; bank switching, legacy menu and LearnMove
are not simulated. Only the test model redirects the closed registration gate.
"""
from pathlib import Path
from test_ref414_battle_identity import cpu_model, append_source, fixture, PARTY, FLAGS, SLOT, MARK
from test_ref414_creation import fixture as native_fixture
from ref414_species_native_audit import memory
ROOT = Path(__file__).resolve().parents[2]
LIST, MASK, LEVEL = 0xc500, 0xc550, 0xc551


def model(authorize=False):
    cpu = cpu_model()
    cpu.vals.update({'wPartyMon1Moves': PARTY+8+8, 'wPartyMon1Level': PARTY+8+33,
        'wRelearnableMoves':LIST, 'wExtendedMoveFlagsScratch':MASK, 'wBuffer':LEVEL,
        'NUM_MOVES':4, 'MOVE_RELEARNER_MAX_MOVES':32, 'EXT_MOVE_SLOT_ESCAPE':255})
    append_source(cpu, '''AddNTimes::
    and a
    ret z
.loop
    add hl,bc
    dec a
    jr nz,.loop
    ret
RegionalFormPrepareRelearnableMoveList::
    ld a,77
    ld [marker],a
    and a
    ret
''')
    append_source(cpu,(ROOT/'engine/species_relearn_415l.asm').read_text())
    # Bankswitch does NOT preserve A/BC/HL inputs. Inject that clobber
    # around the real shared body instead of trusting the flat callba model.
    shared=(ROOT/'engine/relearn_common.asm').read_text().replace(
        'AppendOrdinaryRelearnCandidate415Q::','SharedCandidateBody415Q::')
    append_source(cpu,shared)
    append_source(cpu,'''AppendOrdinaryRelearnCandidate415Q::
    ld a,$a5
    ld bc,$1234
    ld hl,$7654
    call SharedCandidateBody415Q
    ld a,$34
    ld bc,$34b0
    ret
''')
    if authorize:
        cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['ResolveStorageSpeciesIdentity414M']
    return cpu


def setup(slot,low,mask,level=100,moves=(1,2,3,4)):
    pairs=[(1,0)]*6;pairs[slot]=(low,mask)
    m=fixture(pairs=pairs,slot=slot)
    cat,sets=native_fixture();m.update(cat)
    m.update(memory(LIST,bytes([0x99])*35));m.update(memory(PARTY+16+44*slot,moves))
    m[PARTY+41+44*slot]=level
    return m,sets[low-1] if low in (1,2) else []


def run(cpu,m):
    return cpu.run('PrepareIdentityRelearnList415L',extra_mem=m,max_steps=20000)


def test_registration_boundary_and_legacy_dispatch():
    for authorize in (False,True):
        cpu=model(authorize)
        for slot in range(6):
            for low,flag in ((1,0),(2,15),(1,16),(2,31),(3,16),(1,32),(1,255),(209,0)):
                m,_=setup(slot,low,flag)
                out=run(cpu,m);r=out[4]
                if flag<16 and 1<=low<=208:
                    assert not out[3] and r[MARK]==77 and r[LIST]==0x99
                elif authorize and low in (1,2) and 16<=flag<32:
                    assert out[3] and r[LIST]>0 and r[MARK]==0
                else:
                    assert out[3] and r[LIST]==0 and r[LIST+1]==255 and r[MARK]==0
                assert r[FLAGS+slot]==flag
            m,_=setup(slot,1,16);m[PARTY+8+44*slot]=2
            out=run(cpu,m);assert out[3] and out[4][LIST]==0
        m,_=setup(0,1,0);m[SLOT]=6
        out=run(cpu,m);assert out[3] and out[4][LIST]==0


def test_both_native_learnsets_all_levels_and_move_flags():
    cpu=model(True)
    for low in (1,2):
        for mask in range(16):
            for level in (1,4,12,13,19,26,28,34,38,43,51,100):
                _,rows=setup(0,low,16|mask)
                moves=tuple(move for _,move in rows[:4]);slot=mask%6
                m,rows=setup(slot,low,16|mask,level,moves)
                expected=list(dict.fromkeys(move for lv,move in rows if lv<=level and not any(k==move and not(mask&(1<<i)) for i,k in enumerate(moves))))
                trace=[];out=cpu.run('PrepareIdentityRelearnList415L',extra_mem=m,write_trace=trace,max_steps=20000)
                assert out[3] and out[4][LIST]==len(expected)
                assert [out[4][LIST+i+1] for i in range(len(expected)+1)]==expected+[255]
                assert all(addr in (MASK,LEVEL) or LIST<=addr<=LIST+33 for addr,_ in trace)


def test_duplicate_unsupported_and_capacity_bound():
    cpu=model(True);m,_=setup(0,1,31,100)
    # Override catalog pointer to a synthetic, sorted longer learnset.
    cat=cpu.vals['StagedSnubbullNativeRow414K'];ptr=0x6800
    m.update(memory(cat+6,ptr.to_bytes(2,'little')))
    rows=[(1,0),(1,255),(1,256+5),(1,5),(1,5)]+[(1,i) for i in range(6,50)]
    m.update(memory(ptr,b''.join(bytes([lv])+move.to_bytes(2,'little') for lv,move in rows)+b'\0'))
    out=run(cpu,m);r=out[4]
    assert out[3] and r[LIST]==32
    assert [r[LIST+i] for i in range(1,34)]==list(range(5,37))+[255]
    assert r[LIST+34]==0x99


def test_real_entry_clears_ordinals_and_does_not_fall_through():
    s=(ROOT/'engine/evos_moves.asm').read_text().split('PrepareRelearnableMoveList:',1)[1]
    assert s.index('ld hl, wExtendedNPCListMoveOrdinals')<s.index('callba PrepareIdentityRelearnList415L')
    assert 'callba PrepareIdentityRelearnList415L\n\tret c' in s
    assert 'INCLUDE "engine/species_relearn_415l.asm"' in (ROOT/'main.asm').read_text()
