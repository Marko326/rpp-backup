"""416D: preview navigation, name/cry and shared variable-length Dex page path."""
from test_ref414_preview_repair import isolated, K
from test_ref414_native_runtime import runtime_cpu, put
from test_ref414_battle_identity import append_source
from test_ref414_staged_catalog_window import parse_catalog
from test_ref414_national_dex import model, run
from test_ref414_native_catalog import ROOT


def test_preview_wrap_and_creation_entry():
    left=K.split('    dec e\n    ld a,e\n    cp $ff',1)[1].split('.right',1)[0]
    left='Entry::\n    dec e\n    ld a,e\n    cp $ff'+left+'.page\n    ret\n'
    right='Entry::'+K.split('.right\n    inc e',1)[1].split('.create',1)[0]
    right=right.replace('Entry::','Entry::\n    inc e',1)+'.page\n    ret\n'
    for page in range(12):
        assert isolated(left).run('Entry',de=page)[1]==(page-1)%12
        assert isolated(right).run('Entry',de=page)[1]==(page+1)%12
    assert '.create\n    ; All preview identities can build a scratch record; no roster writes.\n    push de\n    call ShowStagedCreationTest414P' in K
    assert '.help2: db "A:Cry SEL:Mon B:End@"' in K
    assert '.helpLow' not in K
    cpu=runtime_cpu()
    append_source(cpu,'''TestBC::
    call StagedPreviewPageIdentity414K
    ld h,b
    ld l,c
    ret
''')
    for page in range(12):
        out=cpu.run('TestBC',de=page,b=0x88,c=0xaa)
        assert out[0]==0x88aa and not out[3]


def test_low_name_national_number_and_variable_dex_category():
    vals,mem,charmap=parse_catalog()
    assert bytes(mem[vals['StagedChikoritaName416D']+i] for i in range(10))==bytes(charmap[x] for x in 'Chikorita@')
    cpu,mem=model()
    for identity,national in ((209,152),(257,209),(258,210)):
        out=run(cpu,mem,'SpeciesToNationalDex414S',de=identity)
        assert out[0]==national and not out[3]
    cpu=runtime_cpu();mem={}
    src=(ROOT/'engine/species_capture_dex_415h.asm').read_text()
    append_source(cpu,src[:src.index('ShowHighCaptureDex415H::')].replace('"@"','$50'))
    put(mem,0x5010,b'\x00\x53\x00\x54\x00\x55\x00\x56')
    for category in ('Leaf','Fairy','ABCDEFGHIJ'):
        put(mem,0x5400,bytes(charmap[x] for x in category+'@')+b'\x02\x0b\x8d\x00\x00\x61\x00\x62')
        for page,ptr in ((0,0x6100),(1,0x6200)):
            out=cpu.run('NativeCaptureDexPage415H',de=209,a=page,extra_mem=mem)
            assert out[1]==ptr and not out[3]
    assert 'call NativeCaptureDexPage415H' in K
    assert 'call SpeciesToNationalDex414S' in K
