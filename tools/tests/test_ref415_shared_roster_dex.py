"""415T: shared live address adapters and acquired Dex pair, source-model only."""
from pathlib import Path
from test_ref414_live_transfer import cpu_model, fixture, PARTY, BOX, PFLAGS, BFLAGS
from test_ref414_dex_metadata_live import make_cpu, mem, EXTRA, IE, SVBK
from test_ref414_battle_identity import append_source

ROOT = Path(__file__).resolve().parents[2]


def test_live_roster_adapters_equal_generic_reader_and_never_write():
    cpu = cpu_model()
    for domain, label, native, flags, capacity in (
        (0, 'ReadPreparedPartySpecies415T', PARTY, PFLAGS, 6),
        (1, 'ReadPreparedLiveBoxSpecies415T', BOX, BFLAGS, 20),
    ):
        pairs = tuple((1, 16 | i % 16) if i % 3 == 0 else (208, i % 16) for i in range(capacity))
        for count in (0, 1, capacity):
            m = fixture(party=pairs[:count] if domain == 0 else ((1, 0),),
                        box=pairs[:count] if domain == 1 else ((1, 0),))
            for slot in (*range(capacity+1), 255):
                for corrupt in ({}, {flags+min(slot, capacity-1): 0x20}, {native: capacity+1}, {native+1: 0}):
                    data = m | corrupt
                    expected_trace, actual_trace = [], []
                    expected = cpu.run('ReadPreparedRosterSpecies414N', a=slot,b=domain,de=native,hl=flags,extra_mem=data,write_trace=expected_trace)
                    actual = cpu.run(label,a=slot,b=0xff,de=0x1234,hl=0x4567,extra_mem=data,write_trace=actual_trace)
                    assert actual[:4] == expected[:4]
                    assert actual[6] == expected[6]
                    assert not actual_trace and not expected_trace


def test_shared_dex_pair_preserves_old_order_and_banks():
    cpu = make_cpu()
    # Execute the previous two calls as a source-model oracle, not a second runtime routine.
    append_source(cpu, '''PreviousDexPair::
    push hl
    ld b,0
    ld c,FLAG_SET
    call CandidateExtraSpeciesDexAction414H
    pop hl
    ld b,1
    ld c,FLAG_SET
    call CandidateExtraSpeciesDexAction414H
    ret
''')
    for identity in (1,208,209,249,250,256,257,258,280,505,506,511):
        for value in (0,0x55,0xff):
            m = mem(EXTRA-1,76,value) | {IE:0x1f,SVBK:1}
            before, after = [], []
            expected = cpu.run('PreviousDexPair',hl=identity,extra_mem=m,write_trace=before)
            actual = cpu.run('MarkCandidateOwnedSeen415T',hl=identity,extra_mem=m,write_trace=after)
            assert expected[:5] == actual[:5]
            assert before == after
            assert actual[4][IE] == m[IE] and actual[4][SVBK] == m[SVBK]


def test_consumers_keep_domain_validation_and_single_shared_adapter():
    root = ROOT/'engine'
    sources = {p.name:p.read_text() for p in root.glob('species*.asm')}
    assert sum(s.count('call ReadPreparedPartySpecies415T')+s.count('jp ReadPreparedPartySpecies415T') for s in sources.values()) == 11
    assert sum(s.count('call ReadPreparedLiveBoxSpecies415T') for s in sources.values()) == 5
    assert sum(s.count('call MarkCandidateOwnedSeen415T') for s in sources.values()) == 2
    assert 'call CheckRegisteredPartyRoster415D\n    ret c\n    ld a,[wWhichPokemon]\n    call ReadPreparedPartySpecies415T' in sources['species_evolution_415i.asm']
    assert 'call ValidateHighBoxSidecar415B\n    ret c' in sources['species_live_read_415c.asm']
    assert 'call PreflightLiveCurrentBox415B\n    jr c,.close' in sources['species_capture_ui_415h.asm']
