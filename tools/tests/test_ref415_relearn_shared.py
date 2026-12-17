"""415Q: real three parsers and shared candidate policy; ROM bank switching,
descriptor/pointer selection and menu interaction are not hardware-emulated.
"""
from test_ref415_relearn import model, setup, ROOT, PARTY, FLAGS, SLOT, LIST, MASK, LEVEL
from test_ref414_battle_identity import append_source
from ref414_species_native_audit import memory

LEGACY, REGIONAL, ORDINALS, EXT, LEARNING = 0x6400,0x6500,0xc600,0x6600,0xc640


def all_readers():
    cpu=model(True)
    cpu.vals.update({'wPartyMon1Species':PARTY+8,'wPartySpecies':PARTY+1,
        'wPartyMon1CatchRate - wPartyMon1Species':7,
        'wExtendedNPCListMoveOrdinals':ORDINALS,'ExtendedLevelUpSources':EXT,
        'wExtendedLearningMoveOrdinal':LEARNING})
    regional=(ROOT/'engine/regional_forms.asm').read_text()
    regional=regional.split('RegionalFormPrepareRelearnableMoveList:',1)[1].split('; FORM-5.62.20:',1)[0]
    append_source(cpu,'RegionalFormPrepareRelearnableMoveList::'+regional)
    legacy=(ROOT/'engine/evos_moves.asm').read_text()
    append_source(cpu,'ReadPackedLevelMove::'+legacy.split('ReadPackedLevelMove:',1)[1].split('LearnMoveFromLevelUp:',1)[0])
    append_source(cpu,'PrepareRelearnableMoveList::'+legacy.split('PrepareRelearnableMoveList:',1)[1].split('; A=legacy species',1)[0])
    ext=(ROOT/'engine/extended_level_up_sources.asm').read_text().split('AppendExtendedLevelUpRelearnMoves::',1)[1]
    append_source(cpu,'AppendExtendedLevelUpRelearnMoves::'+ext)
    fill=(ROOT/'home.asm').read_text().split('FillMemory::',1)[1].split('\n\n',1)[0]
    append_source(cpu,'FillMemory::'+fill)
    # Only source-location resolution is stubbed. For the regional descriptor
    # marker, the actual parser/level loop is executed once selected.
    append_source(cpu,'''RegionalFormFindBySpeciesMarker::
    ld a,e
    cp $fe
    jr nz,.notFound
    scf
    ret
.notFound
    and a
    ret
RegionalFormGetLearnsetPointer::
    ld hl,$6500
    ret
LegacyEvoPointer414H::
    ld hl,$6400
    and a
    ret
''')
    return cpu


def packed(rows):
    """Encode stock packed pairs, including full-byte escaped deltas."""
    out=bytearray([0]); prev=0
    for i in range(0,len(rows),2):
        level,move=rows[i];d1=level-prev
        second=rows[i+1] if i+1<len(rows) else (level,0)
        d2=second[0]-level
        out.extend((move,(min(15,d1)<<4)|min(15,d2)))
        if d1>=15: out.append(d1)
        out.append(second[1])
        if second[1]==0: return out
        if d2>=15: out.append(d2)
        prev=second[0]
    out.append(0)
    return out


def fixture_for(cpu,mode,slot,mask,level,rows,moves,extrows=()):
    high=mode=='native'
    m,_=setup(slot,1,mask|(16 if high else 0),level,moves)
    m[PARTY+8+slot*44+7]=0xfe if mode=='regional' else 0
    m.update(memory(LEGACY,packed(rows)))
    m.update(memory(REGIONAL,bytes(v for row in rows for v in row)+b'\0'))
    cat=cpu.vals['StagedSnubbullNativeRow414K']
    m.update(memory(cat+6,(0x6800).to_bytes(2,'little')))
    m.update(memory(0x6800,b''.join(bytes([lv])+move.to_bytes(2,'little') for lv,move in rows)+b'\0'))
    m.update(memory(EXT,bytes(v for row in extrows for v in row)+b'\xff'))
    m.update(memory(ORDINALS,bytes([0x99])*32)); m[ORDINALS+32]=0x5a
    return m


def run_list(cpu,m):
    trace=[]
    out=cpu.run('PrepareRelearnableMoveList',extra_mem=m,write_trace=trace,max_steps=30000)
    r=out[4]; n=r[LIST]
    assert 0<=n<=32 and r[LIST+n+1]==255 and r[LIST+34]==0x99 and r[ORDINALS+32]==0x5a
    assert all(addr in (MASK,LEVEL,LEARNING) or LIST<=addr<=LIST+33 or ORDINALS<=addr<ORDINALS+32 for addr,_ in trace)
    return [r[LIST+i+1] for i in range(n)],[r[ORDINALS+i] for i in range(n)],out


def test_all_three_parsers_level_and_identity_policy():
    cpu=all_readers(); rows=[(1,5),(1,6),(5,5),(5,7),(7,8),(30,9),(60,10)]
    moves=(5,6,7,8)
    for mode in ('ordinary','regional','native'):
        for mask in range(16):
            for level in (1,4,5,7,29,30,60,100):
                slot=mask%6
                m=fixture_for(cpu,mode,slot,mask,level,rows,moves)
                got,ordinals,out=run_list(cpu,m)
                expected=[move for lv,move in rows if lv<=level and not any(k==move and not(mask&(1<<i)) for i,k in enumerate(moves))]
                if mode=='native': expected=list(dict.fromkeys(expected))
                assert got==expected and ordinals==[0]*len(expected),(mode,mask,level,got,expected)
                assert out[4][FLAGS+slot]==mask|(16 if mode=='native' else 0)
                assert ('AppendOrdinaryRelearnCandidate415Q' in out[5]) == any(lv<=level for lv,_ in rows)


def test_capacity_and_legacy_true_extended_append():
    cpu=all_readers(); rows=[(1,i) for i in range(5,46)]
    for mode in ('ordinary','regional','native'):
        m=fixture_for(cpu,mode,5,15,100,rows,(1,2,3,4),[(1,1,5)])
        got,ords,_=run_list(cpu,m)
        assert got==list(range(5,37)) and ords==[0]*32
    rows=[(1,5),(2,6),(2,5)]
    m=fixture_for(cpu,'ordinary',0,1,100,rows,(7,8,9,10),[(1,1,7),(1,2,5),(2,1,9),(1,101,10)])
    got,ords,_=run_list(cpu,m)
    assert got==[5,6,5,5] and ords==[0,0,0,5]
    for mode in ('regional','native'):
        m=fixture_for(cpu,mode,0,1,100,rows,(7,8,9,10),[(1,1,5)])
        got,ords,_=run_list(cpu,m)
        assert got==([5,6,5] if mode=='regional' else [5,6]) and ords==[0]*len(got)


def test_shared_policy_rejects_reserved_moves_and_full_list_without_writes():
    cpu=all_readers();m=fixture_for(cpu,'native',0,15,100,[(1,5)],(1,2,3,4))
    m[MASK]=31
    for count,move in ((0,0),(0,255),(32,5),(255,5)):
        m[LIST]=count;trace=[]
        cpu.run('AppendOrdinaryRelearnCandidate415Q',de=(move<<8)|1,extra_mem=m,write_trace=trace)
        assert not trace


def test_real_call_sites_and_bank_contract():
    main=(ROOT/'main.asm').read_text(); common=(ROOT/'engine/relearn_common.asm').read_text()
    block=main.split('SECTION "bank34",ROMX,BANK[$34]',1)[1].split('\nSECTION ',1)[0]
    assert 'INCLUDE "engine/relearn_common.asm"' in block
    assert 'ASSERT BANK(AppendOrdinaryRelearnCandidate415Q) == BANK(RegionalFormPrepareRelearnableMoveList)' in common
    for path,call in [('engine/evos_moves.asm','callba'),('engine/regional_forms.asm','call'),('engine/species_relearn_415l.asm','callba')]:
        src=(ROOT/path).read_text()
        assert src.count(call+' AppendOrdinaryRelearnCandidate415Q')==1
    assert 'jpba FinishOrdinaryRelearnList415Q' in (ROOT/'engine/species_relearn_415l.asm').read_text()
    assert 'jp FinishOrdinaryRelearnList415Q' in (ROOT/'engine/regional_forms.asm').read_text()


def test_fault_injection_catches_inverted_known_move_identity():
    cpu=all_readers()
    m=fixture_for(cpu,'ordinary',0,0,100,[(1,5)],(5,2,3,4))
    assert run_list(cpu,m)[0]==[]
    # Invert only the ordinary-vs-extended identity guard in the shared body.
    # The ordinary path would now present a move the Pokémon already knows.
    targets=[i for i,(scope,op,args) in enumerate(cpu.code)
             if scope=='SharedCandidateBody415Q' and op=='ret' and args==['z']
             and cpu.code[i-1][1:] == ('bit',['0','d'])]
    assert len(targets)==1
    i=targets[0];scope,op,args=cpu.code[i];cpu.code[i]=(scope,op,['nz'])
    assert run_list(cpu,m)[0]==[5]
