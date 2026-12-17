"""415W: shared stock detail frame, full-width adjacent Seen navigation.
The source model does not execute the LCD or bank trampoline.
"""
from test_ref415_national_status import fixture, check
from test_ref414_battle_identity import ROOT


def test_adjacent_seen_full_identity_and_order():
    for mode in ('closed', 'samples', 'all'):
        _, _, rows = fixture(mode)
        seen = set(rows[::17]) | {rows[-1], 257, 258}
        owned = set(rows) - seen
        cpu, mem, rows = fixture(mode, seen, owned)
        for n in sorted(set(range(0,len(rows),11)) | {len(rows)-1} | {i for i in (207,208,248,249,254,255,256) if i<len(rows)}):
            for suffix, candidates in [('Previous', reversed(rows[:n])), ('Next', rows[n+1:])]:
                expected = next((s for s in candidates if s in seen), 0)
                out, _ = check(cpu, mem, 'RegisteredNationalDex'+suffix+'Seen415W', de=rows[n])
                assert (out[0],out[3]) == (expected,not bool(expected))
                assert out[5].count('NextRegisteredNationalSpecies415P') <= len(rows)+1
        for bad in {0, 256, 511, 65535, 280, 257, 209} - set(rows):
            for suffix in ('Previous','Next'):
                out,_ = check(cpu,mem,'RegisteredNationalDex'+suffix+'Seen415W',de=bad)
                assert (out[0],out[3]) == (0,True)


def test_adjacent_seen_does_not_use_owned_or_unregistered_bits():
    for mode in ('closed','samples','all'):
        _,_,rows=fixture(mode)
        cpu,mem,_=fixture(mode,{257,258}-set(rows),rows)
        for identity in (rows[0], rows[len(rows)//2], rows[-1]):
            for suffix in ('Previous','Next'):
                out,_=check(cpu,mem,'RegisteredNationalDex'+suffix+'Seen415W',de=identity)
                assert (out[0],out[3])==(0,True)


def test_stock_and_native_detail_share_frame_without_species_lookup():
    menu=(ROOT/'engine/menu/pokedex.asm').read_text()
    high=(ROOT/'engine/species_capture_dex_415h.asm').read_text()
    frame=menu.split('DrawPokedexDataFrame415W::',1)[1].split('HeightWeightText:',1)[0]
    assert menu.count('call DrawPokedexDataFrame415W')==1
    assert high.count('callba DrawPokedexDataFrame415W')==1
    assert 'DrawHighCaptureDexFrame415H' not in high and 'DrawHighCaptureDexLine415H' not in high
    assert frame.count('call DrawTileLine')==4
    assert frame.count('call PlaceString')==1 and frame.count('jp PlaceString')==1
    assert 'ld de,HeightWeightText' in frame and 'ld de,PokedexDataDividerLine' in frame
    assert 'wd11e' not in frame and 'GetMonName' not in frame and frame.strip().endswith('jp PlaceString')
    assert 'call DrawPokedexDataFrame415W\n\n\tcall GetMonName' in menu
    assert 'callba DrawPokedexDataFrame415W\n\n    call ReadNativeDexViewIdentity415X' in high
