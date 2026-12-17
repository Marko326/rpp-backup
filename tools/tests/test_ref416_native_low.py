"""416B: actual first low-page catalog record; full planned rows are synthetic."""
from io import BytesIO
from pathlib import Path
import json, shutil, subprocess
from PIL import Image
import pytest
from test_ref414_native_catalog import CODE, DATA, ROOT, planar2bpp, transpose
from test_ref414_native_runtime import runtime_cpu, put
from ref414_species_metadata_audit import MetadataCPU
from ref414_species_identity_audit import SourceCPU, symbols, RESOLVE


def test_full_planned_catalog_offsets_and_no_aliases():
    source=CODE.read_text().split('StagedSnubbullNativeRow414K::',1)[0]
    cpu=MetadataCPU(ROOT,source)
    cpu.vals.update({'LOW(STAGED_SNUBBULL_414J)':1,'STAGED_SPECIES_COUNT_414J':24,
        'SPECIES_IDENTITY_NATIVE_LOW_COUNT':41,'BANK(StagedSnubbullNativeRow414K)':0x70,
        'StagedSnubbullNativeRow414K':0x5000,'StagedLowNativeRows416B':0x5200})
    mem={}; expected={}
    for base,start,count in ((0x5200,209,41),(0x5000,257,24)):
        for row in range(count):
            for field in range(4):
                pointer=0x6000+((start+row)*4+field)*2
                put(mem,base+row*8+field*2,pointer.to_bytes(2,'little'))
                expected[start+row,field]=pointer
    for identity in list(range(512))+[512,0x2d1,0xffff]:
        for field in range(4):
            trace=[]
            out=cpu.run('ResolveStagedNativeCatalog414K',de=identity,a=field,extra_mem=mem,write_trace=trace)
            pointer=expected.get((identity,field))
            assert (out[0],out[1],out[3])==((pointer,0x70,False) if pointer else (0,0,True))
            assert not trace
    # Reintroduce the old 8-bit offset bug; row 33 now aliases row 1.
    broken=MetadataCPU(ROOT,source.replace('    rl d\n',''))
    broken.vals.update(cpu.vals)
    assert broken.run('ResolveStagedNativeCatalog414K',de=241,a=0,extra_mem=mem)[0]==expected[209,0]
    assert expected[241,0]!=expected[209,0]


def test_actual_low_record_and_picture_bank_independence():
    cpu=runtime_cpu()
    mem={}; header=0x5300
    put(mem,0x5010,b''.join(v.to_bytes(2,'little') for v in (header,0x5400,0x5500,0x5600)))
    record=bytes([0,45,49,65,45,65,22,22,45,64,0x55,0x34,0x41,0x78,0x42,0,0,0,0,3,0xa4,0x82,0x32,0x80,3,8,0x46,0x72])
    put(mem,header,record)
    out=cpu.run('MaterializeStagedSpeciesHeader414L',de=209,extra_mem=mem)
    assert not out[3] and out[1]==209
    assert bytes(out[4][0xd100+i] for i in range(28))==record
    for entry,ptr,dim in (('StagedSpeciesFrontLocation414K',0x4134,0x55),('StagedSpeciesBackLocation414K',0x4278,0x66)):
        trace=[]; out=cpu.run(entry,de=209,extra_mem=mem,write_trace=trace)
        assert (out[0],out[1],out[3])==(ptr,dim*256+0x72,False) and not trace
        assert cpu.run(entry,de=210,extra_mem=mem)[3]
    vals=symbols(ROOT);gate=SourceCPU((ROOT/'engine/species_identity_414a.asm').read_text(),vals)
    assert vals['SPECIES_IDENTITY_NATIVE_LOW_COUNT']==1
    assert gate.run(RESOLVE,a=209,c=0)[1] # catalog hit does not register species
    plan=json.loads((ROOT/'tools/ref414c_johto_species_plan.json').read_text())
    assert any(x['species']=='CHIKORITA' and x['identity']==209 for x in plan['johto'])
    assert 'db 45,49,65,45,65, GRASS,GRASS,45,64' in DATA.read_text()
    assert 'db BANK(StagedChikoritaFront416B)' in DATA.read_text()
    assert 'SECTION "Staged Native Pictures 416B", ROMX, BANK[$72]' in (ROOT/'main.asm').read_text()


def test_low_sample_picture_compression_roundtrip(tmp_path):
    cc=shutil.which('cc')
    if not cc: pytest.skip('C compiler absent')
    exe=tmp_path/'pkmncompress'
    subprocess.run([cc,'-O2',str(ROOT/'tools/pkmncompress.c'),'-o',str(exe)],check=True)
    decoder=(ROOT/'tools/pic.py').read_text().replace('from pokemontools import gfx','')
    ns={'__name__':'pic_decoder_test'};exec(compile(decoder,'pic.py','exec'),ns)
    for folder,tiles in (('bmon',5),('monback',6)):
        im=Image.open(ROOT/f'pic/{folder}/chikorita.png')
        assert im.mode=='L' and im.size==(tiles*8,tiles*8)
        assert set(im.tobytes())=={0,85,170,255}
        raw=planar2bpp(im); a=tmp_path/'sprite.2bpp';b=tmp_path/'sprite.pic';a.write_bytes(raw)
        subprocess.run([str(exe),str(a),str(b)],check=True)
        packed=b.read_bytes();assert packed[0]==tiles*17 and len(packed)<=0x310
        assert bytes(ns['decompress'](BytesIO(packed)))==transpose(raw,tiles,tiles)
        print(folder,len(packed))
