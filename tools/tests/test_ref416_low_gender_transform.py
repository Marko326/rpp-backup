"""416L low native gender/Transform: actual source model, gates stay closed."""
from test_ref415_battle_consumers import model, GENDER, PDV, EDV, SDV, TURN, LOCATION, LOADED
from test_ref414_battle_identity import fixture, PAGES, PLAYER, ENEMY, MARK
from test_ref416_selected_native import widen_for_test
from test_ref416_low_creation import low_fixture
from test_ref415_live_read import box_fixture


def test_low_native_gender_all_dvs_both_sides_and_summary():
    for authorized in (False, True):
        cpu,data=model()
        if authorized: widen_for_test(cpu)
        base=data|fixture(pairs=((209,0),),player=209,enemy=209)|{LOCATION:0,LOADED:209}
        low_fixture(base)
        for combined in range(256):
            for side,dv in ((0,PDV),(1,EDV),(2,SDV)):
                m=base|{dv:combined&0xf0,dv+1:(combined&15)<<4,GENDER:209,TURN:1 if side==0 else 0}
                label='GetSummaryGender415G' if side==2 else 'GetBattleGender415G'
                trace=[];out=cpu.run(label,de=dv,extra_mem=m,write_trace=trace)
                expected=(2 if combined<32 else 1) if authorized else 0
                assert out[4][GENDER]==expected and trace==[(GENDER,expected)]
                assert 'GetMonGender' not in out[5]
        for ident in (210,249,250,255):
            for side,dv in ((0,PDV),(1,EDV)):
                m=base|{PLAYER:ident,ENEMY:ident,GENDER:ident}
                out=cpu.run('GetBattleGender415G',de=dv,extra_mem=m)
                assert out[4][GENDER]==0 and 'GetMonGender' not in out[5]
        for side,dv in ((0,PDV),(1,EDV)):
            m=base|{PAGES:0x10<<side,GENDER:209}
            assert cpu.run('GetBattleGender415G',de=dv,extra_mem=m)[4][GENDER]==0
        # Loaded native identity also works in the checked high-format box
        # and daycare. Ordinary old-format box remains closed.
        lady=cpu.vals['wDayCareInUse']
        for m in (base|{LOCATION:3,lady:1,lady+23:209},base|box_fixture(cpu,[(209,0),(1,16)],0,True)):
            out=cpu.run('GetSummaryGender415G',de=SDV,extra_mem=m|{GENDER:209})
            assert out[4][GENDER]==(2 if authorized else 0)
        for m in (base|box_fixture(cpu,[(209,0)],0,False),base|{LOCATION:1}):
            out=cpu.run('GetSummaryGender415G',de=SDV,extra_mem=m|{GENDER:209})
            assert out[4][GENDER]==0 and 'GetMonGender' not in out[5]


def test_low_native_transform_no_regional_lookup_and_original_bits_preserved():
    cpu,data=model()
    for pages in range(64):
        for player,enemy in ((209,209),(209,1),(1,209),(210,210)):
            m=data|fixture(pages=pages,player=player,enemy=enemy)
            out=cpu.run('CompareActiveBattleSpecies415G',extra_mem=m)
            same=bool(pages&0x30) or (bool(pages&1)==bool(pages&2) and player==enemy)
            assert out[6][0]==same
            assert 'RegionalFormGetBattleSlotFormIdentity' not in out[5]
            for target,ident in ((0,player),(1,enemy)):
                srcmask=0x11<<target; destmask=0x11<<(1-target)
                expected=(pages&~destmask)|(((pages&srcmask)>>target)<<(1-target))
                out=cpu.run('CopyTransformSpeciesPageAndForm414O',de=target,extra_mem=m)
                assert out[4][PAGES]==expected
                if pages&srcmask or ident>=209:
                    assert out[1]==0 and not out[3] and out[4][MARK]==0
                    assert 'RegionalFormGetBattleSlotFormIdentity' not in out[5]
                else:
                    assert out[1]==0x17f and out[3] and out[4][MARK]==8
