"""416H: execute battle header routes with simulated future authorization.
Source instruction model only, not linked ROM or full battle simulation.
"""
from test_ref414_battle_identity import cpu_model, fixture, PLAYER, ENEMY, HEADER, MARK, PAGES
from test_ref416_low_creation import low_fixture


def test_low_native_battle_header_uses_registration_and_no_legacy_alias():
    for authorize in (False, True):
        cpu=cpu_model()
        if authorize:
            cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
        for fn,byte,invalid in [('LoadPlayerBattleHeader414O',PLAYER,16),('LoadCurrentEnemyBattleHeader414O',ENEMY,32),('LoadStoredEnemyBattleHeader414O',ENEMY,32)]:
            for species,pages in ((209,0),(210,0),(209,invalid),(250,0)):
                m=fixture(pages=pages)|{byte:species,HEADER:0xaa,0x4114:0,0x4115:0}
                low_fixture(m)
                out=cpu.run(fn,de=0x1234,extra_mem=m)
                success=authorize and species==209 and pages==0
                assert out[1]==0x1234 and out[3]==(not success) and out[4][MARK]==0
                assert out[4][HEADER]==(0 if success else 0xaa)
                if success:
                    assert bytes(out[4][HEADER+i] for i in range(28))==bytes(m[0x5300+i] for i in range(28))


def test_selected_party_stat_and_exp_use_stored_identity_not_active_page():
    for authorize in (False,True):
        cpu=cpu_model()
        if authorize:
            cpu.labels['ResolveStorageSpeciesIdentity414M']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
            cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
        for slot in range(6):
            for species in (209,210):
                for mask in (0,15):
                    pairs=[(1,0)]*6; pairs[slot]=(species,mask)
                    m=fixture(pairs=pairs,slot=slot,pages=0x3f,player=1)|{HEADER:0xaa,0x4114:0,0x4115:0}
                    low_fixture(m)
                    for fn in ('LoadSelectedPartySpeciesHeader414O','CalcSelectedPartyLevel414O'):
                        out=cpu.run(fn,de=0x1234,extra_mem=m)
                        success=authorize and species==209
                        assert out[3]==(not success)
                        assert out[4][MARK]==(18 if success and fn.startswith('Calc') else 0)
                        assert out[4][HEADER]==(0 if success else 0xaa)
                        if success:
                            assert bytes(out[4][HEADER+i] for i in range(28))==bytes(m[0x5300+i] for i in range(28))


# 416S: test all compiled candidate directory IDs using independent synthetic
# ROM addresses. The actual registration policy stays unchanged; only the
# model can temporarily substitute its bounded identity decoder.
def candidate_headers():
    import json
    from pathlib import Path
    root=Path(__file__).resolve().parents[2]
    rows=json.loads((root/'data/species_import_416n.json').read_text())['species']
    mem={}; expected={}
    for i,row in enumerate(rows):
        ident=row['identity']
        adr=0x6800+i*28
        # A twenty-byte directory row, with the sixth pointer being header.
        raw=ident.to_bytes(2,'little')+bytes(10)+adr.to_bytes(2,'little')+bytes(6)
        mem.update(enumerate(raw,0x4100+i*20))
        header=bytes([0,*row['candidate_rpp_five_stats'],0,0,45,64,0x55,
                      0,0x40,0,0x41,0,0,0,0,3,0,0,0,0,0,0,0,0x75])
        assert len(header)==28
        mem.update(enumerate(header,adr))
        expected[ident]=(adr,header)
    return mem,expected


def test_active_header_route_all_candidates_gate_and_native_samples():
    data,expected=candidate_headers()
    samples={209:0x5300,257:0x5100,258:0x5200}
    cases=0
    for authorize in (False,True):
        cpu=cpu_model()
        if authorize:
            cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
        for fn,byte,page,invalid in (
                ('LoadPlayerBattleHeader414O',PLAYER,1,16),
                ('LoadCurrentEnemyBattleHeader414O',ENEMY,2,32),
                ('LoadStoredEnemyBattleHeader414O',ENEMY,2,32)):
            for ident in expected:
                for broken in (False,True):
                    m=fixture(pages=(page if ident>=256 else 0)|(invalid if broken else 0))|data
                    low_fixture(m)
                    m[byte]=ident&255;m[HEADER]=0xaa
                    trace=[]
                    out=cpu.run(fn,de=0x1234,extra_mem=m,write_trace=trace)
                    good=not broken and (authorize or ident in (257,258))
                    cases+=1
                    assert out[1]==0x1234 and out[3]==(not good)
                    if good:
                        want=bytes(m[samples[ident]+i] for i in range(28)) if ident in samples else expected[ident][1]
                        assert bytes(out[4][HEADER+i] for i in range(28))==want
                        assert trace==list(enumerate(want,HEADER))
                    else:
                        assert out[4][HEADER]==0xaa and not trace
    assert cases==780


def test_candidate_header_corruption_extent_and_sample_no_fallback():
    cpu=cpu_model()
    cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
    data,expected=candidate_headers()
    m=fixture()|data;low_fixture(m);m[HEADER]=0xaa
    ident=210
    row=0x4100+20
    for pointer in (0,0x3fff,0x7fe5,0x7fff,0x8000,0xffff):
        bad=m|dict(enumerate(pointer.to_bytes(2,'little'),row+12))
        trace=[]
        out=cpu.run('MaterializeBattleNativeHeader416S',de=ident,extra_mem=bad,write_trace=trace)
        assert out[1]==ident and out[3] and not trace
    adr,header=expected[ident]
    edge=m|dict(enumerate((0x7fe4).to_bytes(2,'little'),row+12))|dict(enumerate(header,0x7fe4))
    out=cpu.run('MaterializeBattleNativeHeader416S',de=ident,extra_mem=edge)
    assert not out[3] and bytes(out[4][HEADER+i] for i in range(28))==header
    for bad_id,bad in ((ident,m|{row:0}),(ident,m|{adr:1}),
                       (257,m|{0x5100:1}),(209,m|{0x5010:0,0x5011:0})):
        trace=[]
        out=cpu.run('MaterializeBattleNativeHeader416S',de=bad_id,extra_mem=bad,write_trace=trace)
        assert out[1]==bad_id and out[3] and not trace
    for ident in (0,1,208,250,255,256,281,0x200,0x2d1,0xffff):
        trace=[]
        out=cpu.run('MaterializeBattleNativeHeader416S',de=ident,extra_mem=m,write_trace=trace)
        assert out[1]==ident and out[3] and not trace


def test_closed_gate_negative_bypass_injection_is_observable():
    data,expected=candidate_headers()
    ident=259
    m=fixture()|data|{HEADER:0xaa}
    cpu=cpu_model()
    trace=[]
    out=cpu.run('MaterializeBattleNativeHeader416S',de=ident,extra_mem=m,write_trace=trace)
    assert out[3] and out[4][HEADER]==0xaa and not trace
    # Temporarily remove only the mandatory carry check in the model's
    # candidate branch. This deliberately broken route must expose a write.
    start=cpu.labels['ClassifyBattleNativeData416U.registered']
    scope,op,args=cpu.code[start+1]
    assert (op,args)==('ret',['c'])
    cpu.code[start+1]=(scope,'ld',['a','a'])
    trace=[]
    out=cpu.run('MaterializeBattleNativeHeader416S',de=ident,extra_mem=m,write_trace=trace)
    assert not out[3] and trace==list(enumerate(expected[ident][1],HEADER))


def test_selected_routes_all_candidates_independent_gates_and_six_slots():
    from test_ref414_battle_identity import PARTY
    data,expected=candidate_headers()
    samples={209:0x5300,257:0x5100,258:0x5200}
    cases=0
    for storage in (False,True):
        for registered in (False,True):
            cpu=cpu_model()
            if storage:
                cpu.labels['ResolveStorageSpeciesIdentity414M']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
            if registered:
                cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
            for ident in expected:
                for slot in range(6):
                    pairs=[(1,0)]*6
                    pairs[slot]=(ident&255,(16 if ident>=256 else 0)|(15 if slot&1 else 0))
                    m=fixture(pairs=pairs,slot=slot,pages=0x3f,player=99)|data|{HEADER:0xaa}
                    low_fixture(m)
                    for fn in ('LoadSelectedPartySpeciesHeader414O','CalcSelectedPartyLevel414O'):
                        trace=[]
                        out=cpu.run(fn,de=0x1234,extra_mem=m,write_trace=trace)
                        good=ident in (257,258) or storage and registered
                        cases+=1
                        assert out[1]==0x1234 and out[3]==(not good)
                        if good:
                            want=bytes(m[samples[ident]+i] for i in range(28)) if ident in samples else expected[ident][1]
                            assert bytes(out[4][HEADER+i] for i in range(28))==want
                            assert trace==list(enumerate(want,HEADER))+([(MARK,18)] if fn.startswith('Calc') else [])
                        else:
                            assert out[4][HEADER]==0xaa and not trace
                        # A mismatched roster list/native byte fails even
                        # when both policy gates are simulated as open.
                        trace=[]
                        bad=m|{PARTY+8+44*slot:0}
                        out=cpu.run(fn,de=0x1234,extra_mem=bad,write_trace=trace)
                        assert out[1]==0x1234 and out[3] and not trace
    assert cases==3120


def test_selected_candidate_corrupt_header_no_level_calculation():
    cpu=cpu_model()
    for gate in ('ResolveStorageSpeciesIdentity414M','ResolveRegisteredSpeciesIdentity414A'):
        cpu.labels[gate]=cpu.labels['DecodeCandidateSpeciesIdentity414A']
    data,expected=candidate_headers()
    for ident in (210,259):
        m=fixture(pairs=((ident&255,16 if ident>=256 else 0),))|data|{HEADER:0xaa}
        adr,_=expected[ident]
        for fn in ('LoadSelectedPartySpeciesHeader414O','CalcSelectedPartyLevel414O'):
            trace=[]
            out=cpu.run(fn,de=0x1234,extra_mem=m|{adr:1},write_trace=trace)
            assert out[1]==0x1234 and out[3] and out[4][MARK]==0 and not trace


def test_selected_legacy_dispatch_all_208_and_invalid_slots():
    cpu=cpu_model()
    for ident in range(1,209):
        m=fixture(pairs=((ident,15),),slot=0,pages=0x3f,player=99)|{HEADER:0xaa}
        for fn,marker in (('LoadSelectedPartySpeciesHeader414O',16),('CalcSelectedPartyLevel414O',17)):
            trace=[]
            out=cpu.run(fn,de=0x1234,extra_mem=m,write_trace=trace)
            assert out[1]==0x1234 and not out[3] and trace==[(MARK,marker)]
            assert out[4][HEADER]==0xaa
    for pairs,slot in ((((1,0),),6),(((0,0),),0),(((1,32),),0)):
        m=fixture(pairs=pairs,slot=slot)|{HEADER:0xaa}
        for fn in ('LoadSelectedPartySpeciesHeader414O','CalcSelectedPartyLevel414O'):
            trace=[]
            out=cpu.run(fn,de=0x1234,extra_mem=m,write_trace=trace)
            assert out[1]==0x1234 and out[3] and not trace
