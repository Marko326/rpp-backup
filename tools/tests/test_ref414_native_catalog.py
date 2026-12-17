"""414K: real source asset checks, native-format records, full-ID lookup.
The PIC test uses the project's C compressor and legacy Python decoder, not RGBDS.
The TEST preview is source-audited, not executed in an emulator.
"""
from pathlib import Path
from io import BytesIO
import hashlib, json, re, shutil, subprocess, sys
from zipfile import ZipFile
import pytest
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_metadata_audit import MetadataCPU

DATA=ROOT/'data/species_native_catalog_414k.asm'
CODE=ROOT/'engine/species_native_catalog_414k.asm'
CONTRACT=json.loads((ROOT/'tools/ref414k_native_catalog_contract.json').read_text())

def sha(b):return hashlib.sha256(b).hexdigest()

def planar2bpp(im):
    """Game Boy row-major tile order; 0 white, 3 black."""
    w,h=im.size; out=bytearray()
    for ty in range(0,h,8):
        for tx in range(0,w,8):
            for y in range(ty,ty+8):
                colors=[(255-im.getpixel((x,y)))//85 for x in range(tx,tx+8)]
                out.extend(sum(((c>>bit)&1)<<(7-i) for i,c in enumerate(colors)) for bit in (0,1))
    return bytes(out)

def transpose(data,w=6,h=6):
    return b''.join(data[(y*w+x)*16:(y*w+x+1)*16] for x in range(w) for y in range(h))

def test_source_asset_contract_and_native_record_fields():
    text=DATA.read_text(); pictures=(ROOT/'data/species_native_pictures_416c.asm').read_text(); assert set(CONTRACT['species'])=={'snubbull','granbull'}
    tm=re.findall(r'^\s*db\s+(\w+)',(ROOT/'data/tms.asm').read_text(),re.M)
    tutor=re.findall(r'^\s*db\s+(\w+)',(ROOT/'data/move_tutors.asm').read_text(),re.M)
    for name,m in CONTRACT['species'].items():
        stem='Staged'+name.capitalize(); allowed=set(m['crystal_tmhm'])
        tm_flags=[sum(1<<j for j in range(8) if i*8+j<len(tm) and tm[i*8+j] in allowed) for i in range(7)]
        tutor_flags=[sum(1<<j for j in range(8) if tutor[i*8+j] in allowed) for i in range(4)]
        assert tm_flags==m['native_tm_bytes'] and tutor_flags==m['native_tutor_bytes']
        header=text.split(stem+'NativeHeader414K::',1)[1].split('ASSERT',1)[0]
        assert re.search(r'^\s*db 0 ; invalid legacy index',header,re.M)
        assert f'INCBIN "pic/bmon/{name}.pic",0,1' in header
        assert f'dw {stem}Front414K,{stem}Back414K' in header
        assert f'db BANK({stem}Front414K)' in header
        assert 'db '+','.join(f'${x:02x}' for x in tutor_flags) in header
        assert 'db '+','.join(f'${x:02x}' for x in tm_flags) in header
        palette=text.split(stem+'Palette414K::',1)[1].split('ASSERT',1)[0]
        assert re.findall(r'\$([0-9a-f]{4})',palette)==[f'{v:04x}' for v in m['normal_palette']+m['shiny_palette']]
        for kind,record in m['images'].items():
            p=ROOT/record['dest']; im=Image.open(p)
            assert im.mode=='L' and im.size==(48,48)
            assert set(im.tobytes())=={0,85,170,255}
            assert sha(im.tobytes())==record['pixel_sha256'] and sha(p.read_bytes())==record['png_sha256']
            assert f'INCBIN "{record["dest"][:-4]}.pic"' in pictures
            assert len(planar2bpp(im))==576
        learn, terminator, _=text.split(stem+'NativeMoves414K::',1)[1].partition('    db 0\n')
        assert re.findall(r'^\s*dw (\w+)',learn,re.M)==['TACKLE','TAIL_WHIP','BITE','LICK','ROAR','RAGE','TAKE_DOWN']
        assert terminator and 'OUTRAGE' not in learn and 'SCARY_FACE' not in learn and 'CHARM' not in learn
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()
    assert 'INCLUDE "engine/species_native_catalog_414k.asm"' in (ROOT/'main.asm').read_text()


def test_picture_compression_roundtrip(tmp_path):
    cc=shutil.which('cc')
    if not cc: pytest.skip('C compiler absent (asset compressor test)')
    exe=tmp_path/'pkmncompress'
    subprocess.run([cc,'-O2',str(ROOT/'tools/pkmncompress.c'),'-o',str(exe)],check=True)
    # The project decoder is Python 2 and imports a Python-2-only gfx CLI.
    # decompress() does not use that import; run its unchanged decoding logic.
    decoder=(ROOT/'tools/pic.py').read_text().replace('from pokemontools import gfx','')
    namespace={'__name__':'pic_decoder_test'};exec(compile(decoder,'pic.py','exec'),namespace)
    sizes={}
    for m in CONTRACT['species'].values():
        for rec in m['images'].values():
            raw=planar2bpp(Image.open(ROOT/rec['dest']))
            a=tmp_path/'sprite.2bpp';b=tmp_path/'sprite.pic'
            a.write_bytes(raw);subprocess.run([str(exe),str(a),str(b)],check=True)
            packed=b.read_bytes()
            assert packed[0]==0x66 and 1<len(packed)<=0x310
            assert bytes(namespace['decompress'](BytesIO(packed)))==transpose(raw)
            sizes[rec['dest']]=len(packed)
    print('PIC byte sizes:',sizes)


def test_full_identity_native_and_pic_lookup():
    source=CODE.read_text().split('StagedSnubbullNativeRow414K::',1)[0]
    pic=CODE.read_text().split('StagedSpeciesFrontLocation414K::',1)[1].split('INCLUDE',1)[0]
    cpu=MetadataCPU(ROOT,source+'\nStagedSpeciesFrontLocation414K::'+pic)
    cpu.vals.update({'STAGED_SPECIES_COUNT_414J': 2, 'LOW(STAGED_SNUBBULL_414J)':1,'LOW(STAGED_GRANBULL_414J)':2,
        'BANK(StagedSnubbullNativeRow414K)':0x70,'wMonHSpriteDim - wMonHeader':10,'wMonHBackSprite - wMonHeader':13,
        'wMonHPicBank - wMonHeader':27,'StagedLowNativeRows416B':0x5010})
    mem={}; expected={}
    for i,name in enumerate(('Snubbull','Granbull','Chikorita')):
        row=0x5000+8*i; header=0x5100+0x100*i; fields=[header,header+32,header+64,header+80]
        cpu.vals['Staged'+name+'NativeRow414K']=row
        mem.update(enumerate(b''.join(v.to_bytes(2,'little') for v in fields),row))
        front,back=0x6400+0x400*i,0x6600+0x400*i
        mem.update(enumerate(bytes(10)+b'\x66'+front.to_bytes(2,'little')+back.to_bytes(2,'little'),header))
        bank=0x72
        mem[header+27]=bank
        expected[209 if i==2 else 257+i]=(fields,front,back,bank)
    for identity in list(range(512))+[0x201,0x202,0xffff]:
        for sel in range(4):
            got=cpu.run('ResolveStagedNativeCatalog414K',de=identity,a=sel,extra_mem=mem)
            want=(expected[identity][0][sel],0x70,False) if identity in expected else (0,0,True)
            assert (got[0],got[1],got[3])==want
        for facing,method in enumerate(('StagedSpeciesFrontLocation414K','StagedSpeciesBackLocation414K')):
            trace=[];got=cpu.run(method,de=identity,extra_mem=mem,write_trace=trace)
            want=(expected[identity][facing+1],0x6600|expected[identity][3],False) if identity in expected else (0,0,True)
            assert (got[0],got[1],got[3])==want
            assert not trace
    for sel in range(4,256):
        assert cpu.run('ResolveStagedNativeCatalog414K',de=257,a=sel,extra_mem=mem)[3]


def test_preview_gated_and_uses_full_picture_pointer():
    code=CODE.read_text(); test=code.split('IF DEF(BATTLE_TEST_BUILD)',1)[1]
    menu=(ROOT/'engine/menu/pokedex.asm').read_text()
    assert 'IF DEF(BATTLE_TEST_BUILD)\n\tldh a,[hJoyHeld]\n\tand SELECT | START\n\tcp SELECT | START\n\tjr nz,.normalCry\n\tcallba StagedDexSelectShortcut414K' in menu
    assert 'call NationalDexSelectedLegacy414S' not in test
    assert 'and SELECT | START\n    cp SELECT | START' in test
    assert 'call StagedSpeciesFrontLocation414K' in test and 'call StagedSpeciesBackLocation414K' in test
    assert 'call LoadResolvedNativePicture415S' in test
    helper=code.split('LoadResolvedNativePicture415S::',1)[1].split('INCLUDE',1)[0]
    assert 'call UncompressSpriteData' in helper and 'jp LoadUncompressedSpriteData' in helper
    assert 'call LoadStagedSpeciesCryParams414J' in test and 'callba PlayCry_' in test
    for forbidden in ('GetMonHeader','LoadFrontSpriteByMonIndex','AddPartyMon','CandidateExtraSpeciesDexAction','CommitPartySpeciesSnapshot','[wMonHeader]','[wcf91]'):
        assert forbidden not in test
    assert 'push bc\n    call ResolveStagedPreviewPage414L\n    pop bc\n    ret' in test
    runtime=(ROOT/'engine/species_native_runtime_414l.asm').read_text()
    assert 'and 2\n    srl a\n    inc a\n    ld e,a\n    ld d,1' in runtime
    # Actual consumer whitelist: no new high-page table entry in any active registration table.
    for p in ('data/base_stats.asm','constants/pokemon_constants.asm','constants/pokedex_constants.asm'):
        assert 'StagedSnubbull' not in (ROOT/p).read_text()


def test_dense_native_catalog_future_rows_and_page_bounds():
    source=CODE.read_text().split('StagedSnubbullNativeRow414K::',1)[0]
    cpu=MetadataCPU(ROOT,source)
    cpu.vals.update({'LOW(STAGED_SNUBBULL_414J)':1,'STAGED_SPECIES_COUNT_414J':24,
        'BANK(StagedSnubbullNativeRow414K)':0x70,'StagedSnubbullNativeRow414K':0x5000})
    mem={}
    for i in range(24):
        for field in range(4):
            addr=0x6000+i*16+field*2
            mem.update(enumerate(addr.to_bytes(2,'little'),0x5000+i*8+field*2))
    for identity in range(0x100,0x11a):
        for field in range(4):
            trace=[]
            out=cpu.run('ResolveStagedNativeCatalog414K',de=identity,a=field,extra_mem=mem,write_trace=trace)
            want=(0x6000+(identity-0x101)*16+field*2,0x70,False) if 0x101<=identity<=0x118 else (0,0,True)
            assert (out[0],out[1],out[3])==want and not trace
    for identity in (1,24,0x201,0xffff):
        assert cpu.run('ResolveStagedNativeCatalog414K',de=identity,a=0,extra_mem=mem)[3]
