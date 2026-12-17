"""415R: common native palette selector/copier, not a CGB hardware test."""
from test_ref414_native_runtime import runtime_cpu, make_catalog_memory, ROOT
from test_ref414_battle_runtime import runtime_model, memory, PAL, MOD, IE, SVBK


def test_native_palette_pointer_shared_and_invalid_has_no_writes():
    cpu=runtime_cpu(); mem,_=make_catalog_memory()
    for identity in (0,1,0x100,0x101,0x102,0x103,0x201,0xffff):
        for shiny in (0,1,2,255):
            trace=[]
            out=cpu.run('ResolveStagedSpeciesPalette415R',de=identity,a=shiny,extra_mem=mem,write_trace=trace)
            valid=identity in (0x101,0x102) and shiny<2
            assert out[3]==(not valid) and not trace
            if valid: assert out[0]==0x5160+(identity-0x101)*0x100+8*shiny


def test_preview_and_battle_use_same_pointer_and_palette_copy():
    preview=runtime_cpu();battle=runtime_model()
    mem,_=make_catalog_memory()
    for low in (1,2):
        for shiny in (0,1):
            for bank in (0,1,2,7):
                for ie in (0,31):
                    p=preview.run('LoadStagedSpeciesPalette414L',de=0x100+low,a=shiny,
                                  extra_mem=mem|{SVBK:bank,IE:ie})
                    assert not p[3] and p[1]==0x100+low
                    expected=bytes(p[4][PAL+j] for j in range(8))
                    for side in (0,1):
                        m=memory(4<<side,low,low,bank,ie)
                        m.update(mem)
                        # Synthetic catalog and actual roster/sidecar coexist.
                        fn='LoadBattleShinyPokemonPalette414Q' if shiny else 'LoadBattlePokemonPalette414Q'
                        b=battle.run(fn,de=0x3400|side,extra_mem=m)
                        assert bytes(b[4][PAL+8*side+j] for j in range(8))==expected
                        assert bytes(b[4][PAL+8*(1-side)+j] for j in range(8))==b'\xa5'*8
                        assert (b[4][MOD],b[4][SVBK],b[4][IE])==(1,bank,ie)


def test_shared_wiring_and_regional_format_kept_separate():
    n=(ROOT/'engine/species_native_runtime_414l.asm').read_text()
    b=(ROOT/'engine/species_battle_runtime_414q.asm').read_text()
    r=(ROOT/'engine/regional_forms.asm').read_text()
    assert n.count('call ResolveStagedSpeciesPalette415R')==1
    assert b.count('call ResolveStagedSpeciesPalette415R')==1
    assert 'call CopyBattlePalette414Q' in n
    assert 'ld [rSVBK],a' not in n
    assert 'ASSERT BANK(LoadStagedSpeciesPalette414L) == BANK(CopyBattlePalette414Q)' in n
    assert 'RegionalFormCopyPaletteFromHL:' in r
    assert 'ld c,4\n.copyMiddle' in r
