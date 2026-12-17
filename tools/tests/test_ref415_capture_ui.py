"""415H source-model validation; UI and ROM-bank switching require device validation."""
from test_ref415_capture import model, fixture, ROOT, NICK, CAPTURED, BOX_NICKS, BOX, BFLAGS, EXTRA, PARTY, FLAGS, NICKS, BANK, AUDIO, ENABLE, MODE
from test_ref414_battle_identity import append_source
from ref414_species_native_audit import memory


def ui_model(authorize=True):
    cpu=model(authorize)
    source=(ROOT/'engine/species_capture_ui_415h.asm').read_text()
    append_source(cpu,source[source.index('RestoreHighCaptureDefaultName415H::'):source.index('HighCaptureCaughtText415H:')].replace('"@"','$50'))
    return cpu


def test_first_owned_flag_and_destination_survive_capture():
    cpu=ui_model()
    for identity in (1,2):
        for n in range(7):
            m=fixture([(1,0)]*n,[(1,0)],identity)
            bit=249+identity-209
            for previous in (0,1<<(bit%8)):
                out=cpu.run('CommitHighCapture415E',extra_mem=m|{EXTRA+bit//8:previous})
                assert out[3] and not out[6][0]
                assert out[1]==(previous<<8)|(n==6)
                assert out[4][EXTRA+bit//8] & (1<<(bit%8))


def test_nickname_only_changes_exact_appended_slot_and_pads():
    cpu=ui_model()
    raw=b'\x81\x82\x50'+b'\xa5'*8
    for n in range(7):
        for identity in (1,2):
            for boxn in ((0,1,19) if n==6 else (1,)):
                m=fixture([(identity,0)]*n,[(identity,0)]*boxn,identity)
                acquired=cpu.run('CommitHighCapture415E',extra_mem=m)
                assert acquired[3] and not acquired[6][0]
                m=acquired[4]|memory(NICK,raw)
                trace=[]
                out=cpu.run('WriteCapturedNickname415H',de=int(n==6),extra_mem=m,write_trace=trace)
                assert not out[3]
                target=(BOX_NICKS+11*boxn) if n==6 else (NICKS+11*n)
                assert bytes(out[4][target+j] for j in range(11))==raw[:3].ljust(11,b'\x50')
                changed=[a for a,_ in trace if NICKS<=a<NICKS+66 or BOX_NICKS<=a<BOX_NICKS+220]
                assert changed==list(range(target,target+11))
                assert all(out[4][a]==m[a] for a in range(BFLAGS,BFLAGS+23))
                assert (out[4][AUDIO],out[4][ENABLE],out[4][MODE])==(7,0,0)


def test_nickname_rejects_low_alias_and_invalid_destination_without_nick_writes():
    cpu=ui_model()
    for n in (0,5,6):
        m=cpu.run('CommitHighCapture415E',extra_mem=fixture([(1,0)]*n,[(1,0)]))[4]
        m|=memory(NICK,b'\x80\x50'+b'\x50'*9)
        domain=int(n==6)
        invalid=[m|{CAPTURED:2},m|{BANK:2},m|memory(NICK,b'\x50'*11),m|memory(NICK,b'\x80'*11)]
        invalid.append(m|{BFLAGS+1:0} if domain else m|{FLAGS+n:0})
        for bad, dest in [(x,domain) for x in invalid]+[(m,2),(m,1-domain)]:
            trace=[];out=cpu.run('WriteCapturedNickname415H',de=dest,extra_mem=bad,write_trace=trace)
            assert out[3]
            assert not any(NICKS<=a<NICKS+66 or BOX_NICKS<=a<BOX_NICKS+220 for a,_ in trace)


def test_ui_dispatch_restores_item_index_and_skips_legacy_icon():
    source=(ROOT/'engine/species_capture_ui_415h.asm').read_text()
    naming=(ROOT/'engine/menu/naming_screen.asm').read_text()
    assert 'ld a,[wWhichPokemon]\n    push af' in source
    assert 'ld [wWhichPokemon],a\n    ; Reuse' in source
    assert 'ld a,d\n    and a\n    jr nz,.nickname' in source
    assert 'ld a,e\n    and a\n    jr z,.finish' in source
    assert source.count('TX_RAM wEnemyMonNick')==3
    assert 'cp NAME_HIGH_CAPTURE_SCREEN\n\tjr z,.skipLegacyIconLoad' in naming
    assert 'cp NAME_HIGH_CAPTURE_SCREEN\n\tjr z,.noLegacyIcon' in naming
    assert 'cp NAME_HIGH_CAPTURE_SCREEN\n\tjr z, .highNickname' in source
    assert 'ld de,wEnemyMonNick\n.nicknameName' in source


def test_native_dex_metrics_and_pages_are_resolved_by_full_identity():
    from test_ref414_native_runtime import runtime_cpu, make_catalog_memory, put
    cpu=runtime_cpu()
    src=(ROOT/'engine/species_capture_dex_415h.asm').read_text()
    append_source(cpu,src[:src.index('ShowHighCaptureDex415H::')].replace('"@"','$50'))
    mem,_=make_catalog_memory()
    for i,cat in enumerate((b'\x80'*5,b'\x81'*10)):
        dex=0x5140+0x100*i
        pages=(0x6100+i*0x200,0x6200+i*0x200)
        put(mem,dex,cat+b'\x50'+bytes((2+i,0,170,0))+b''.join(p.to_bytes(2,'little') for p in pages))
        out=cpu.run('NativeCaptureDexMetrics415H',de=0x101+i,extra_mem=mem)
        assert not out[3] and out[0]==dex+len(cat)+1
        for page,p in enumerate(pages):
            out=cpu.run('NativeCaptureDexPage415H',de=0x101+i,a=page,extra_mem=mem)
            assert not out[3] and out[1]==p
    for identity in (1,2,0x100,0x103,0x201):
        assert cpu.run('NativeCaptureDexPage415H',de=identity,a=0,extra_mem=mem)[3]
    assert cpu.run('NativeCaptureDexPage415H',de=0x101,a=2,extra_mem=mem)[3]
    assert cpu.run('NativeCaptureDexMetrics415H',de=0x101,extra_mem=mem|{0x5140:0x50})[3]
    assert cpu.run('NativeCaptureDexMetrics415H',de=0x101,extra_mem=mem|{0x5140+j:0x80 for j in range(11)})[3]
    for bad in (0x3fff,0x8000):
        assert cpu.run('NativeCaptureDexPage415H',de=0x101,a=0,extra_mem=mem|{0x514a:bad&255,0x514b:bad>>8})[3]


def test_native_dex_production_wiring_and_cleanup():
    src=(ROOT/'engine/species_capture_dex_415h.asm').read_text()
    ui=(ROOT/'engine/species_capture_ui_415h.asm').read_text()
    assert 'call ShowHighCaptureDex415H\n.nickname' in ui
    assert src.count('call NativeCaptureDexPage415H')==3
    assert 'call LocateSpeciesNationalNumber414S' in src
    assert 'call StagedSpeciesFrontLocation414K' in src
    assert 'call LoadStagedSpeciesPalette414L' in src
    assert 'call PlayHighBattleCry414P' in src
    assert 'jpba PokedexData_EndSession' in src
    assert 'callba SetPal_PokedexFrame415H' in src
    assert 'IF DEF(BATTLE_TEST_BUILD)' not in src
