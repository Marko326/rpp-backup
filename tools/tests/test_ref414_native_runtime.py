"""414L native header/palette adapters and twelve-page normal/shiny preview."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from ref414_species_metadata_audit import MetadataCPU

K = ROOT / 'engine/species_native_catalog_414k.asm'
L = ROOT / 'engine/species_native_runtime_414l.asm'
BATTLE = ROOT / 'engine/species_battle_runtime_414q.asm'


def full_palette_copy_source():
    return 'CopyBattlePalette414Q::' + BATTLE.read_text().split('CopyBattlePalette414Q::', 1)[1].split('UnknownBattlePalette414Q::', 1)[0]


DATA = ROOT / 'data/species_native_catalog_414k.asm'


def runtime_cpu():
    full_k = K.read_text()
    k = full_k.split('INCLUDE "data/species_native_catalog_414k.asm"', 1)[0]
    k = k.split('IF DEF(BATTLE_TEST_BUILD)', 1)[0]
    page_helper = 'StagedPreviewPageIdentity414K::' + full_k.split('StagedPreviewPageIdentity414K::', 1)[1].split('RenderStagedDexPreview414K::', 1)[0]
    l = L.read_text()
    stub = '''
FarCopyData::
.copy
    ld a,b
    or c
    ret z
    ld a,[hli]
    ld [de],a
    inc de
    dec bc
    jr .copy
'''
    cpu = MetadataCPU(ROOT, k + '\n' + page_helper + '\n' + l + '\n' + full_palette_copy_source() + '\n' + stub)
    cpu.vals.update({
        'STAGED_SPECIES_COUNT_414J': 2, 'LOW(STAGED_SNUBBULL_414J)': 1,
        'LOW(STAGED_GRANBULL_414J)': 2,
        'BANK(StagedSnubbullNativeRow414K)': 0x70,
        'StagedSnubbullNativeRow414K': 0x5000,
        'StagedGranbullNativeRow414K': 0x5008,
        'StagedLowNativeRows416B': 0x5010,
        'wMonHPicBank - wMonHeader': 27,
        'wMonHSpriteDim - wMonHeader': 10,
        'wMonHBackSprite - wMonHeader': 13,
        'wMonHPicBank + 1 - wMonHeader': 28,
        'wMonHeader': 0xD100,
        'W2_BgPaletteData': 0xD000,
        'W2_BgPaletteDataModified': 0xD704,
        'rSVBK': 0xFF70,
        'rIE': 0xFFFF,
    })
    return cpu


def put(mem, addr, data):
    mem.update({addr + i: b for i, b in enumerate(data)})


def make_catalog_memory():
    mem = {}
    expected = {}
    for i, name in enumerate(('Snubbull', 'Granbull')):
        row = 0x5000 + i * 8
        header = 0x5100 + i * 0x100
        dex = header + 0x40
        palette = header + 0x60
        moves = header + 0x80
        put(mem, row, b''.join(x.to_bytes(2, 'little') for x in (header, dex, palette, moves)))
        # Native 28-byte MonHeader-compatible record, legacy index sentinel 0.
        native = bytes([0, 60 + i * 30, 80 + i * 40, 50 + i * 25, 30 + i * 15,
                        40 + i * 20, 0, 0, 190 - i * 115, 63, 0x66,
                        0x00, 0x61, 0x00, 0x62, 0, 0, 0, 0, 0, 0, 0, 0,
                        4, 0, 0, 0, 0x72])
        assert len(native) == 28
        put(mem, header, native)
        normal = bytes(range(16 + i * 16, 24 + i * 16))
        shiny = bytes(range(80 + i * 16, 88 + i * 16))
        put(mem, palette, normal + shiny)
        expected[0x101 + i] = (native, normal, shiny)
    return mem, expected


def test_header_materializer_copies_exact_native_header_and_preserves_identity():
    cpu = runtime_cpu()
    mem, expected = make_catalog_memory()
    for identity in (0x101, 0x102):
        native, _, _ = expected[identity]
        out = cpu.run('MaterializeStagedSpeciesHeader414L', de=identity,
                      extra_mem=mem)
        assert out[3] is False
        assert out[1] == identity
        assert out[0] == 0xD100
        assert bytes(out[4].get(0xD100 + i, 0) for i in range(28)) == native
        assert out[4][0xD100] == 0  # never a legacy low-page species index
    for identity in (0, 1, 0x100, 0x103, 0x1FA, 0x201, 0xFFFF):
        out = cpu.run('MaterializeStagedSpeciesHeader414L', de=identity,
                      extra_mem=mem)
        assert out[3] is True
        assert out[0] == 0 and out[1] == identity


def test_palette_loader_selects_normal_and_shiny_and_restores_svbk():
    cpu = runtime_cpu()
    mem, expected = make_catalog_memory()
    for identity in (0x101, 0x102):
        _, normal, shiny = expected[identity]
        for selector, palette in ((0, normal), (1, shiny)):
            out = cpu.run('LoadStagedSpeciesPalette414L', de=identity,
                          a=selector, extra_mem={**mem, 0xFF70: 5, 0xFFFF: 0x1B})
            assert out[3] is False
            assert out[1] == identity
            assert bytes(out[4].get(0xD000 + i, 0) for i in range(8)) == palette
            assert out[4][0xD704] == 1
            assert out[4][0xFF70] == 5
            assert out[4][0xFFFF] == 0x1B
    for identity, selector in ((0x101, 2), (0x100, 0), (0x103, 1), (0x201, 0)):
        out = cpu.run('LoadStagedSpeciesPalette414L', de=identity,
                      a=selector, extra_mem={**mem, 0xFF70: 5, 0xD000: 0xAA, 0xFFFF: 0x1B})
        assert out[3] is True
        assert out[4][0xD000] == 0xAA
        assert out[4][0xFF70] == 5
        assert out[4][0xFFFF] == 0x1B


def test_twelve_preview_pages_resolve_species_facing_and_shiny_independently():
    cpu = runtime_cpu()
    expected = {
        0: (0x101, 0), 1: (0x101, 0),
        2: (0x102, 0), 3: (0x102, 0),
        4: (0x101, 1), 5: (0x101, 1),
        6: (0x102, 1), 7: (0x102, 1),
        8: (209, 0), 9: (209, 0), 10: (209, 1), 11: (209, 1),
    }
    for page, (identity, shiny) in expected.items():
        out = cpu.run('ResolveStagedPreviewPage414L', de=page)
        assert (out[1], out[6][1], out[3]) == (identity, shiny, False)
        legacy = cpu.run('StagedPreviewPageIdentity414K', de=page)
        assert legacy[1] == identity
    for page in (12, 255, 0x100, 0xFFFF):
        out = cpu.run('ResolveStagedPreviewPage414L', de=page)
        assert out[3] is True


def test_preview_is_test_only_and_keeps_high_species_out_of_legacy_consumers():
    code = K.read_text()
    runtime = L.read_text()
    main = (ROOT / 'main.asm').read_text()
    assert 'IF DEF(BATTLE_TEST_BUILD)' in code
    assert 'call ResolveStagedPreviewPage414L' in code
    assert 'call LoadStagedSpeciesPalette414L' in code
    assert 'call MaterializeStagedSpeciesHeader414L' in code
    assert 'cp 12' in code and 'ld e,11' in code
    assert 'Normal Front@' in code and 'Shiny Front@' in code
    assert 'FarCopyData' in runtime
    assert 'wMonHPicBank + 1 - wMonHeader' in runtime
    assert 'ld [wcf91]' not in runtime and 'ld [wd0b5]' not in runtime
    assert not re.search(r'\b(?:call|jp)\s+GetMonHeader\b', runtime)
    assert 'INCLUDE "engine/species_native_runtime_414l.asm"' in main
    # The high-page entries remain staged: no ordinary species roster/registration.
    for rel in ('constants/pokemon_constants.asm', 'constants/pokedex_constants.asm',
                'data/base_stats.asm'):
        assert 'STAGED_SNUBBULL' not in (ROOT / rel).read_text()


def test_native_images_and_palette_contract_unchanged():
    text = DATA.read_text()
    pictures = (ROOT / "data/species_native_pictures_416c.asm").read_text()
    for name in ('Snubbull', 'Granbull'):
        assert f'{name}Palette414K::' in text
        assert f'{name}Front414K:: INCBIN "pic/bmon/{name.lower()}.pic"' in pictures
        assert f'{name}Back414K:: INCBIN "pic/monback/{name.lower()}.pic"' in pictures
    assert len(re.findall(r'INCBIN "pic/(?:bmon|monback)/(?:snubbull|granbull)\.pic"', text + pictures)) == 6
