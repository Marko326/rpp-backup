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
                m=fixture(pages=pages)|{byte:species,HEADER:0xaa}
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
        for slot in range(6):
            for species in (209,210):
                for mask in (0,15):
                    pairs=[(1,0)]*6; pairs[slot]=(species,mask)
                    m=fixture(pairs=pairs,slot=slot,pages=0x3f,player=1)|{HEADER:0xaa}
                    low_fixture(m)
                    for fn in ('LoadSelectedPartySpeciesHeader414O','CalcSelectedPartyLevel414O'):
                        out=cpu.run(fn,de=0x1234,extra_mem=m)
                        success=authorize and species==209
                        assert out[3]==(not success)
                        assert out[4][MARK]==(18 if success and fn.startswith('Calc') else 0)
                        assert out[4][HEADER]==(0 if success else 0xaa)
                        if success:
                            assert bytes(out[4][HEADER+i] for i in range(28))==bytes(m[0x5300+i] for i in range(28))
