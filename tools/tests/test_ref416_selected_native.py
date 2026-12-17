"""416F: low native consumer routing, not gameplay admission or a linked ROM."""
from test_ref415_items import model as item_model, fixture as item_fixture, MARK, HEADER, MACHINE, MOVE, TEMP
from test_ref415_relearn import setup, run as relearn_run, LIST
from test_ref416_low_creation import low_fixture
from test_ref415_party_summary import model as summary_model, run, LOCATION, LOADED
from test_ref414_battle_identity import fixture as party_fixture
from test_ref415_live_read import box_fixture
from test_ref414_native_runtime import put, runtime_cpu


def widen_for_test(cpu):
    # Test only: simulate the future registration/storage policy. Actual
    # production gates remain closed; native row existence is independent.
    for label in ('ResolveStorageSpeciesIdentity414M','ResolveRegisteredSpeciesIdentity414A'):
        cpu.labels[label]=cpu.labels['DecodeCandidateSpeciesIdentity414A']


def test_low_native_item_and_relearn_consumer_with_simulated_registration():
    for authorize in (False,True):
        cpu=item_model()
        if authorize: widen_for_test(cpu)
        for slot in range(6):
            for mask in (0,15):
                m=item_fixture(slot,209,mask);low_fixture(m)
                out=cpu.run('LoadRegisteredPartyHeader415M',de=0x1234,extra_mem=m)
                assert out[3]==(not authorize) and out[1]==0x1234 and out[4][MARK]==0
                if authorize:
                    assert bytes(out[4][HEADER+j] for j in range(28))==bytes(m[0x5300+j] for j in range(28))
                else:
                    assert out[4][HEADER]==255
                # Header fixture has no tutor flags; TM8 bit7 is present.
                assert cpu.run('CanLearnTM',extra_mem=m|{MACHINE:8})[2]==(128 if authorize else 0)
                assert cpu.run('CanLearnTutor',extra_mem=m|{MOVE:17})[4][TEMP]==0
                for level in (1,16,100):
                    m,_=setup(slot,209,mask,level,moves=(0,0,0,0));rows=low_fixture(m)
                    out=relearn_run(cpu,m);wanted=list(dict.fromkeys(move for lv,move in rows if lv<=level)) if authorize else []
                    assert out[3] and out[4][MARK]==0 and out[4][LIST]==len(wanted)
                    assert [out[4][LIST+i+1] for i in range(len(wanted)+1)]==wanted+[255]


def test_low_loaded_header_no_legacy_fallback_in_party_daycare_or_box():
    for authorize in (False,True):
        cpu,data=summary_model()
        if authorize: widen_for_test(cpu)
        lady=cpu.vals['wDayCareInUse']
        p=data|party_fixture(pairs=((209,0),))|{LOCATION:0,LOADED:209}
        low_fixture(p)
        for m in (p,p|{LOCATION:3,lady:1,lady+23:209},p|box_fixture(cpu,[(209,0),(1,16)],0,True)):
            out=run(cpu,m,'LoadSelectedMonHeader415C',de=0x1234)
            assert out[3]==(not authorize) and out[1]==0x1234 and out[4][MARK]==0
            assert bytes(out[4][HEADER+i] for i in range(28))==(bytes(m[0x5300+i] for i in range(28)) if authorize else bytes(28))
        # Old optional box path is not yet a low-native storage reader.
        out=run(cpu,p|box_fixture(cpu,[(209,0)],0,False),'LoadSelectedMonHeader415C')
        assert out[3] and out[4][MARK]==0
        assert out[4][cpu.vals['wHaltAudio']]==7


def test_missing_or_out_of_bank_native_pointer_fails_before_dereference():
    cpu=runtime_cpu();m={};low_fixture(m)
    for ptr in (0,0x3fff,0x8000,0xffff):
        for field in range(4):
            bad=m.copy();put(bad,0x5010+field*2,ptr.to_bytes(2,'little'))
            out=cpu.run('ResolveStagedNativeCatalog414K',a=field,de=209,extra_mem=bad)
            assert (out[0],out[1],out[3])==(0,0,True)
    # Header with a nonzero legacy index cannot be classified as native.
    for ident in (209,210,0,256,512):
        bad=m|{0x5300:1}
        out=cpu.run('ClassifySelectedSpecies416F',hl=ident,extra_mem=bad)
        assert out[3] and out[0]==0
