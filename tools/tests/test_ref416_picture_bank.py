"""416C: payload relocation contract, not a linked-ROM bank test."""
import re
from test_ref414_native_catalog import ROOT, DATA
from test_ref414_native_runtime import runtime_cpu, make_catalog_memory


def check_layout(main, data, pictures, home):
    include='INCLUDE "data/species_native_pictures_samples.asm"'
    assert main.count(include)==1
    assert re.search(r'SECTION "Staged Native Pictures 416B", ROMX, BANK\[\$72\]\s*'+re.escape(include),main)
    assert 'SECTION "Species Identity Codec 414A", ROMX, BANK[$70]' in main
    for name,suffix in [('Snubbull','414K'),('Granbull','414K'),('Chikorita','416B')]:
        stem='Staged'+name
        for facing,folder in [('Front','bmon'),('Back','monback')]:
            label=stem+facing+suffix
            assert label+'::' not in data
            assert pictures.count(f'{label}:: INCBIN "pic/{folder}/{name.lower()}.pic"')==1
        assert f'db BANK({stem}Front{suffix})' in data
        assert f'ASSERT BANK({stem}Front{suffix}) == BANK({stem}Back{suffix})' in pictures
    assert 'ASSERT BANK(StagedSnubbullFront414K) == BANK(StagedGranbullFront414K)' in pictures
    assert 'ASSERT BANK(StagedSnubbullFront414K) == BANK(StagedChikoritaFront416B)' in pictures
    assert 'cp BANK(StagedSnubbullFront414K)' in home
    assert home.index('cp BANK(StagedSnubbullFront414K)')<home.index('ld a, [wcf91]')


def test_relocated_payload_layout_and_negative_cases():
    import pytest
    main=(ROOT/'main.asm').read_text(); data=DATA.read_text()
    pictures=(ROOT/'data/species_native_pictures_samples.asm').read_text()
    home=(ROOT/'home.asm').read_text().split('UncompressMonSprite::',1)[1].split('LoadMonFrontSprite::',1)[0]
    check_layout(main,data,pictures,home)
    with pytest.raises(AssertionError): check_layout(main.replace('BANK[$72]','BANK[$70]'),data,pictures,home)
    with pytest.raises(AssertionError): check_layout(main,data,pictures,home.replace('cp BANK(StagedSnubbullFront414K)','cp $70'))
    with pytest.raises(AssertionError): check_layout(main,data,pictures.replace('StagedGranbullBack414K:: INCBIN','StagedGranbullBack414K:: ; INCBIN'),home)


def test_relocated_high_page_pictures_keep_catalog_bank_and_header_bank_distinct():
    cpu=runtime_cpu(); mem,expected=make_catalog_memory()
    for identity,(header,_,_) in expected.items():
        assert header[-1]==0x72
        result=cpu.run('StagedSpeciesNativeHeaderLocation414K',de=identity,extra_mem=mem)
        assert not result[3] and result[1]==0x70
        for facing,offset in [('Front',11),('Back',13)]:
            result=cpu.run('StagedSpecies'+facing+'Location414K',de=identity,extra_mem=mem)
            assert not result[3] and result[1]==0x6672
            assert result[0]==int.from_bytes(header[offset:offset+2],'little')
