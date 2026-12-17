"""414P-001: isolated source-level checks for the actual TEST preview repair.
No VRAM, interrupt timing or linked ROM is emulated by these tests.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from ref414_species_storage_audit import CPU
from ref414_species_identity_audit import symbols
from test_ref414_native_runtime import full_palette_copy_source

K = (ROOT / 'engine/species_native_catalog_414k.asm').read_text()
L = (ROOT / 'engine/species_native_runtime_414l.asm').read_text()
P = (ROOT / 'engine/species_create_414p.asm').read_text()


def isolated(source, vals=None):
    # Use the existing source instruction interpreter, but only bind symbols
    # used by these routines. No unrelated roster/PC source is required.
    cpu = CPU.__new__(CPU)
    cpu.vals = vals or {}
    cpu.code, cpu.labels = [], {}
    scope = ''
    for line in source.splitlines():
        line = line.split(';', 1)[0].strip()
        if not line:
            continue
        if line.endswith('::'):
            scope = line[:-2]
            cpu.labels[scope] = len(cpu.code)
        elif re.fullmatch(r'\.\w+', line):
            cpu.labels[scope + line] = len(cpu.code)
        else:
            op, _, operands = line.partition(' ')
            cpu.code.append((scope, op, [s.strip() for s in operands.split(',')] if operands else []))
    return cpu


def test_preview_initializes_the_entire_page_word():
    entry = K.split('ShowStagedDexPreview414K::', 1)[1].split('\n.page', 1)[0]
    # Execute the actual entry up to its first render. Balance the saved AF
    # in this isolated harness, without pretending to execute graphics code.
    cpu = isolated('Entry::' + entry + '\n    pop af\n    ret\n', {'wSpriteFlipped': 0xD100})
    resolver = isolated('ResolveStagedPreviewPage414L::' + L.split('ResolveStagedPreviewPage414L::', 1)[1], symbols(ROOT))
    for dirty_d in range(256):
        out = cpu.run('Entry', de=(dirty_d << 8) | 0xA5, extra_mem={0xD100: 1})
        assert out[1] == 0
        page = resolver.run('ResolveStagedPreviewPage414L', de=out[1])
        assert page[1] == 0x101 and not page[3]
    for n in range(8):
        page = resolver.run('ResolveStagedPreviewPage414L', de=n)
        assert page[1] == 0x101 + ((n >> 1) & 1)
        assert page[6][1] == ((n >> 2) & 1) and not page[3]
    for n in range(8,12):
        page = resolver.run('ResolveStagedPreviewPage414L', de=n)
        assert page[1] == 209 and page[6][1] == ((n >> 1) & 1) and not page[3]
    for n in (12, 0x100, 0xFFFF):
        assert resolver.run('ResolveStagedPreviewPage414L', de=n)[3]


def palette_cpu():
    source = K.split('StagedSnubbullNativeRow414K::', 1)[0]
    source += '\nLoadStagedSpeciesPalette414L::' + L.split('LoadStagedSpeciesPalette414L::', 1)[1].split('ResolveStagedPreviewPage414L::', 1)[0]
    source += '\n' + full_palette_copy_source()
    vals = {'STAGED_SPECIES_COUNT_414J': 2, 'LOW(STAGED_SNUBBULL_414J)': 1, 'LOW(STAGED_GRANBULL_414J)': 2,
            'BANK(StagedSnubbullNativeRow414K)': 0x70, 'StagedSnubbullNativeRow414K': 0x5000,
            'StagedGranbullNativeRow414K': 0x5008, 'rSVBK': 0xFF70, 'rIE': 0xFFFF,
            'W2_BgPaletteData': 0xD000, 'W2_BgPaletteDataModified': 0xD704}
    cpu = isolated(source, symbols(ROOT) | vals)
    mem = {}
    for i in range(2):
        row = 0x5000 + i * 8
        ptr = 0x5100 + i * 16
        mem.update({row + 4: ptr & 255, row + 5: ptr >> 8})
        mem.update(enumerate(bytes(range(16*i, 16*i+16)), ptr))
    return cpu, mem


def test_palette_exact_bytes_and_interrupt_bank_restore():
    cpu, mem = palette_cpu()
    for species in (0x101, 0x102):
        for shiny in (0, 1):
            for bank in range(8):
                for ie in range(32):
                    trace = []
                    out = cpu.run('LoadStagedSpeciesPalette414L', de=species, a=shiny,
                                  extra_mem={**mem, 0xFF70: bank, 0xFFFF: ie}, write_trace=trace)
                    start = (species - 0x101)*16 + 8*shiny
                    expected = list(enumerate(range(start, start+8), 0xD000))
                    assert not out[3] and out[1] == species
                    assert trace == [(0xFFFF, 0), (0xFF70, 2)] + expected + [(0xD704, 1), (0xFF70, bank), (0xFFFF, ie)]


def test_palette_rejects_invalid_inputs_without_any_writes():
    cpu, mem = palette_cpu()
    for species in (0, 1, 0x100, 0x101, 0x102, 0x103, 0x201, 0xFFFF):
        for shiny in (0, 1, 2, 255):
            if species in (0x101, 0x102) and shiny < 2:
                continue
            trace = []
            out = cpu.run('LoadStagedSpeciesPalette414L', de=species, a=shiny,
                          extra_mem={**mem, 0xFF70: 5, 0xFFFF: 0x1F}, write_trace=trace)
            assert out[3] and not trace


def test_no_stack_access_between_palette_bank_switches():
    code = full_palette_copy_source()
    code = '\n'.join(x.split(';', 1)[0].strip() for x in code.splitlines())
    switched = code.split('ld [rSVBK],a', 1)[1].split('ld [rSVBK],a', 1)[0]
    assert not re.search(r'\b(?:push|pop|call|callba|ret|reti|rst)\b', switched)
    assert code.index('ld [rIE],a') < code.index('ld [rSVBK],a')
    assert code.rindex('ld [rIE],a') > code.rindex('ld [rSVBK],a')


def test_redraw_does_not_force_white_or_reload_on_cry():
    preview = K.split('RenderStagedDexPreview414K::', 1)[1].split('PrintStagedPreviewWord414K::', 1)[0]
    creation = P.split('RenderStagedCreationTest414P::', 1)[1].split('PrintStagedCreationMove414P::', 1)[0]
    assert 'call GBPalWhiteOut' not in preview and 'call GBPalWhiteOut' not in creation
    for body in (preview, creation):
        assert body.index('ld [H_AUTOBGTRANSFERENABLED],a') < body.index('call ClearScreen')
        assert 'ld a,1\n    ld [H_AUTOBGTRANSFERENABLED],a\n    call Delay3\n    jp GBPalNormal' in body
    cry = K.split('\n.cryDone\n', 1)[1].split('\n.exit\n', 1)[0]
    assert 'call StagedDexWaitRelease414K\n    jr .read' in cry
    assert 'pop de' not in cry  # .read consumes the retained page word
    assert 'jr .labels\n.badPic\n' in preview and 'Pic err@' in preview
