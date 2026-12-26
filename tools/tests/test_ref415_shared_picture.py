"""415S: reuse resolved picture upload; source model, not CGB emulation."""
from pathlib import Path
from test_ref414_battle_identity import append_source
from test_ref415_wild_enemy import model, fixture, PIC, DIM, DEST, PICBANK

ROOT=Path(__file__).resolve().parents[2]


def test_shared_loader_preserves_dimensions_over_stock_decompression():
    cpu=model(True)
    # Decompression consumes the bank and pointer, but can trash all pairs.
    append_source(cpu,'''UncompressSpriteData::
    ld [picbank],a
    ld bc,$aaaa
    ld de,$bbbb
    ld hl,$cccc
    xor a
    ret
''')
    mem,_=fixture()
    for ptr in (0x4000,0x6155,0x7fff):
        for dim in (0x55,0x66,0x77):
            for bank in (0x34,0x70):
                trace=[]
                out=cpu.run('LoadResolvedNativePicture415S',hl=ptr,de=(dim<<8)|bank,extra_mem=mem,write_trace=trace)
                assert trace==[(PIC,ptr&255),(PIC+1,ptr>>8),(PICBANK,bank),(DIM,dim),(DEST,0),(DEST+1,0x90)]


def test_all_four_call_sites_share_upload_but_keep_their_own_screen_policy():
    paths={
        'species_native_catalog':'RenderStagedDexPreview414K',
        'species_battle_runtime':'RedrawCurrentEnemyBattlePic414Q',
        'species_wild_enemy':'LoadInitialWildFront415F',
        'species_capture_dex':'ShowHighCaptureDex415H',
    }
    for path,entry in paths.items():
        src=(ROOT/'engine'/f'{path}.asm').read_text()
        assert src.count('ASSERT BANK(LoadResolvedNativePicture415S) == BANK('+entry+')')==(1 if path=='species_native_catalog' else 0)
        assert src.count(('jp' if path=='species_wild_enemy' else 'call')+' LoadResolvedNativePicture415S')==1
        assert src.count('call UncompressSpriteData')==(1 if path=='species_native_catalog' else 0)
        if path=='species_battle_runtime':
            assert 'callba PrepareBattleNativeRedraw416U' in src
        elif path=='species_wild_enemy':
            assert 'callba ResolveBattleNativeFront416U' in src
        else:
            assert 'call StagedSpeciesFrontLocation414K' in src
    native=(ROOT/'engine/species_native_catalog.asm').read_text()
    for entry in paths.values():
        assert 'ASSERT BANK(LoadResolvedNativePicture415S) == BANK('+entry+')' in native
    assert 'call StagedSpeciesBackLocation414K' in native
    assert 'coord hl,1,2' in native
    assert 'coord hl,12,0' in (ROOT/'engine/species_battle_runtime.asm').read_text()
    assert 'coord hl,1,1' in (ROOT/'engine/species_capture_dex.asm').read_text()
