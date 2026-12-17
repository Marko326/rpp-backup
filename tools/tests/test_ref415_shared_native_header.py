"""415U: shared native header/scratch adapters; source model, not RGBDS."""
from test_ref414_native_runtime import runtime_cpu, make_catalog_memory
from test_ref414_creation import model, fixture, MON, HEADER, LEVEL
from test_ref414_battle_identity import append_source
from test_ref415_capture import model as capture_model, fixture as capture_fixture
from test_ref415_wild_enemy import model as wild_model, fixture as wild_fixture
from test_ref415_evolution import evolution_model, mon


def test_validated_native_header_preserves_full_identity_and_is_read_only():
    cpu = runtime_cpu()
    mem, _ = make_catalog_memory()
    for identity in (0, 1, 0x100, 0x101, 0x102, 0x103, 0x1ff, 0x201, 0xffff):
        for sentinel in (0, 1, 0xff):
            data = mem | {0x5100: sentinel, 0x5200: sentinel}
            valid = identity in (0x101, 0x102) and sentinel == 0
            trace = []
            out = cpu.run('ValidateNativeHeader415U', de=identity, extra_mem=data, write_trace=trace)
            assert out[1] == identity and out[3] == (not valid) and not trace
            raw = cpu.run('ResolveValidNativeHeader415U', de=identity, extra_mem=data, write_trace=trace)
            assert raw[3] == (not valid) and not trace
            if valid:
                assert (raw[0], raw[1]) == (0x5100 + (identity-0x101)*0x100, 0x70)


def test_bad_native_header_rejected_before_capture_wild_or_evolution_publication():
    capture = capture_model(True)
    wild = wild_model(True)
    evolution = evolution_model(True)
    for identity in (1, 2):
        addr = 0x5100 + (identity-1)*0x100
        good = capture_fixture(identity=identity)
        assert not capture.run('PreflightHighBall415E', extra_mem=good)[3]
        for sentinel in (1, 0xff):
            trace = []
            bad = good | {addr: sentinel}
            assert capture.run('PreflightHighBall415E', extra_mem=bad, write_trace=trace)[3]
            assert not trace
            result = capture.run('CommitHighCapture415E', extra_mem=bad, write_trace=trace)
            assert result[3] and result[6][0] and not trace
            w, _ = wild_fixture()
            assert wild.run('ValidateHighWildTarget415F', de=0x100+identity, extra_mem=w|{addr:sentinel})[3]
    # The first row evolves to the second row; the target header must be valid.
    m, _ = mon()
    trace = []
    assert evolution.run('PrepareHighEvolution415I', extra_mem=m|{0x5200:1}, write_trace=trace)[3]
    assert not trace


def test_scratch_adapters_match_prior_copy_and_stat_abi_for_both_effort_policies():
    cpu = model()
    mem, _ = fixture()
    # Distinctive values prove only the three header bytes are copied.
    mem |= {HEADER+6: 7, HEADER+7: 8, HEADER+8: 9, LEVEL: 37}
    append_source(cpu, '''PreviousCopy::
    ld hl,wMonHTypes
    ld de,wLoadedMonType
    ld bc,3
    call CopyData
    ret
PreviousStats::
    ld hl,wLoadedMonHPExp - 1
    ld de,wLoadedMonMaxHP
    call CalcStats
    ret
''')
    a,b = [],[]
    expect = cpu.run('PreviousCopy', extra_mem=mem, write_trace=a)
    actual = cpu.run('CopyLoadedHeaderTypes415U', extra_mem=mem, write_trace=b)
    assert expect[:5] == actual[:5] and a == b
    assert b == [(MON+5,7),(MON+6,8),(MON+7,9)]
    # Replace only the stock math stub with an ABI probe: B/HL/DE must arrive
    # unchanged from the old sequence. Arithmetic itself is not emulated.
    cpu.vals['probe'] = 0xc700
    append_source(cpu, '''CalcStats::
    ld a,b
    ld [probe],a
    ld a,h
    ld [probe + 1],a
    ld a,l
    ld [probe + 2],a
    ld a,d
    ld [probe + 3],a
    ld a,e
    ld [probe + 4],a
    ret
''')
    for effort in (0,1):
        a,b=[],[]
        expect=cpu.run('PreviousStats',b=effort,extra_mem=mem,write_trace=a)
        actual=cpu.run('CalcLoadedMonStats415U',b=effort,extra_mem=mem,write_trace=b)
        assert actual[:5]==expect[:5] and a==b
        assert bytes(actual[4][0xc700+i] for i in range(5)) == bytes([effort,(MON+16)>>8,(MON+16)&255,(MON+34)>>8,(MON+34)&255])
