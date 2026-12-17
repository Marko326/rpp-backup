"""416I: real source name/cry dispatch with audio/legacy calls stubbed.
Future registration is simulated only inside the test; no ROM is built.
"""
from test_ref414_creation import display_fixture
from test_ref414_battle_identity import append_source, ROOT, PLAYER, ENEMY, PAGES
from test_ref414_staged_catalog_window import parse_catalog


def model(authorize):
    cpu,mem=display_fixture()
    vals,raw,chars=parse_catalog()
    for name,n in [('StagedChikoritaName416D',10),('StagedChikoritaCry416D',6)]:
        ptr=vals[name]
        cpu.vals[name]=ptr
        mem.update({ptr+i:raw[ptr+i] for i in range(n)})
    cpu.vals['H_WHOSETURN']=0xc616
    src=(ROOT/'engine/species_battle_consumers_415g.asm').read_text().split('PlayActingBattleCry415G::',1)[1].split('SpeciesBattleConsumersEnd415G::',1)[0]
    append_source(cpu,'PlayActingBattleCry415G::'+src.replace('ldh ','ld '))
    if authorize:
        cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
    return cpu,mem,chars


def test_low_original_enemy_name_gate_and_no_current_page_alias():
    for authorize in (False,True):
        cpu,mem,chars=model(authorize)
        for species in (209,210,249,250,255):
            for pages in (0,2,32,34,8,40):
                m=mem|{0xc133:species,ENEMY:1,PAGES:pages}
                out=cpu.run('GetEnemyBattleName414P',extra_mem=m)[4]
                name='Chikorita' if authorize and species==209 and pages in (0,2) else 'Unknown'
                expected=[chars[c] for c in name]+[0x50]*(11-len(name))
                assert [out[0xcd6d+j] for j in range(11)]==expected
                assert out[0xc141]==0


def test_low_battle_cry_routes_and_stale_sendout_scratch():
    for authorize in (False,True):
        cpu,mem,_=model(authorize)
        for entry,byte,invalid,turn in [('PlayPlayerFaintedCry414P',PLAYER,16,0),('PlayPlayerSendOutCry414P',PLAYER,16,0),('PlayEnemyEntryCry414P',0xc133,32,1),('PlayActingBattleCry415G',PLAYER,16,0),('PlayActingBattleCry415G',ENEMY,32,1)]:
            for species in (209,210,249,250,255):
                for pages in (0,invalid):
                    m=mem|{byte:species,PAGES:pages,0xc616:turn,0xcf91:2}
                    trace=[]
                    out=cpu.run(entry,extra_mem=m,write_trace=trace)[4]
                    ok=authorize and species==209 and not pages
                    assert out[0xc140]==(0x31 if ok else 0)
                    assert out[0xc142]==int(ok)
                    if ok:
                        assert bytes(out[j] for j in (0xc130,0xc131,0xc134,0xc135))==b'\xf0\xff\xb0\x00'
                    else:
                        assert not trace
        # Legacy send-out keeps the old scratch identity but never indexes
        # a native scratch value when the copied active record is legacy.
        for scratch,expected in ((2,2),(209,0)):
            out=cpu.run('PlayPlayerSendOutCry414P',extra_mem=mem|{PLAYER:1,0xcf91:scratch})[4]
            assert out[0xc140]==expected
