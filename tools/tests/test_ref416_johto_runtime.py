"""416O: complete candidate directory, bank layout and TEST page boundaries.
Source-instruction model only; not RGBDS or hardware.
"""
import json
import re
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"tools"))
from ref414_species_metadata_audit import MetadataCPU
from generate_johto_runtime_416o import PICTURE_BANKS, generate_runtime_asm
from test_ref416_test_bank_budget import estimate
DATA=ROOT/'data/species_directory.asm'
CODE=ROOT/'engine/species_directory.asm'
PREVIEW=ROOT/'engine/species_preview_416o.asm'
PREVIEW_UI=ROOT/'engine/species_preview_ui_416q.asm'
ROWS=json.loads((ROOT/'data/species_import_416n.json').read_text())['species']
IDS=[r['identity'] for r in ROWS]


def fixture():
    code=CODE.read_text()+'''
CopyData::
.loop
    ld a,[hli]
    ld [de],a
    inc de
    dec bc
    ld a,b
    or c
    jr nz,.loop
    ret
'''
    cpu=MetadataCPU(ROOT,code)
    cpu.vals.update({'JOHTO_LOW_COUNT_416O':41,'JOHTO_HIGH_COUNT_416O':24,'JOHTO_TOTAL_COUNT_416O':65,
        'StagedSpeciesDirectory416O':0x4100,'BANK(StagedSpeciesDirectory416O)':0x76,
        'wMonHeader':0xd100,'wMonHPicBank + 1 - wMonHeader':28,
        'wMonHPicBank - wMonHeader':27,'wMonHSpriteDim - wMonHeader':10})
    mem={}; headers={}
    def put(addr,data):mem.update({addr+i:b for i,b in enumerate(data)})
    for i,r in enumerate(ROWS):
        ident=r['identity']; ptr=0x5000+i*0x40
        pointers=[ptr+2*j for j in range(9)];pointers[5]=0x6100+i*28
        put(0x4100+i*20,ident.to_bytes(2,'little')+b''.join(p.to_bytes(2,'little') for p in pointers))
        h=bytearray(28);h[1:6]=bytes(r['candidate_rpp_five_stats']);h[10]=0x55
        h[11:13]=(0x4200+i*8).to_bytes(2,'little');h[13:15]=(0x4600+i*8).to_bytes(2,'little');h[27]=PICTURE_BANKS[r['species']]
        put(pointers[5],h);headers[ident]=(pointers,bytes(h))
    return cpu,mem,headers


def test_all_typed_pointers_and_reject_reserved_identities():
    cpu,mem,headers=fixture()
    for identity in range(512):
        for selector in range(10):
            out=cpu.run('SpeciesDirectoryLookup416O',a=selector,de=identity,extra_mem=mem)
            if identity in headers and selector<9:
                assert out[0]==headers[identity][0][selector] and out[1]&255==0x76 and not out[3]
            else:assert out[0]==0 and out[1]==0 and out[3]
    for identity in (0x201,0xffff):assert cpu.run('SpeciesDirectoryLookup416O',de=identity,extra_mem=mem)[3]
    bad=dict(mem);bad[0x4100]=0
    assert cpu.run('SpeciesDirectoryLookup416O',de=209,extra_mem=bad)[3]
    bad=dict(mem);bad[0x4102]=0;bad[0x4103]=0x80
    assert cpu.run('SpeciesDirectoryLookup416O',de=209,extra_mem=bad)[3]


def test_all_headers_and_picture_banks_and_preview_pages():
    cpu,mem,headers=fixture()
    for identity,(ptrs,h) in headers.items():
        out=cpu.run('MaterializeJohtoHeader416O',de=identity,extra_mem=mem)
        assert (out[0],out[1],out[3])==(0xd100,identity,False)
        assert bytes(out[4][0xd100+i] for i in range(28))==h
        for facing in (0,1):
            out=cpu.run('ResolveJohtoPicture416O',de=identity,a=facing,extra_mem=mem)
            off=11+2*facing
            assert (out[0],out[1],out[3])==(int.from_bytes(h[off:off+2],'little'),((0x66 if facing else 0x55)<<8)|h[27],False)
    for page in range(512):
        out=cpu.run('ResolveJohtoPreviewPage416O',de=page)
        if page<260:assert out[1]==IDS[page//4] and out[-1][1]==(page>>1)&1 and not out[3]
        else:assert out[3] and out[1]==0
    for identity in (0,208,250,256,281,0xffff):
        trace=[];out=cpu.run('MaterializeJohtoHeader416O',de=identity,extra_mem=mem,write_trace=trace)
        assert out[3] and out[1]==identity and not trace
    bad=dict(mem);bad[headers[209][0][5]]=1
    assert cpu.run('MaterializeJohtoHeader416O',de=209,extra_mem=bad)[3]
    bad=dict(mem);bad[headers[209][0][5]+27]=0x70
    assert cpu.run('ResolveJohtoPicture416O',de=209,extra_mem=bad)[3]


def metadata_size(flavor):
    n=0;active=True
    for line in DATA.read_text().splitlines():
        line=line.split(';')[0].strip()
        if line.startswith(('IF DEF','ELIF DEF')):active=f'_{flavor})' in line;continue
        if line=='ENDC':active=True;continue
        if not active:continue
        if line.startswith('dw '):n+=2*len(line[3:].split(','))
        elif line.startswith('db '):n+=len(line.split('"')[1]) if '"' in line else len(line[3:].split(','))
        elif line.startswith('next '):n+=1+len(line.split('"')[1])
        elif line.startswith('INCBIN '):n+=1
    return n


def code_size_and_jrs(path):
    # Conservative instruction lengths; no RGBDS or ROM generation.
    n=0;scope='';labels={};branches=[]
    for line in path.read_text().splitlines():
        line=line.split(';')[0].strip()
        if not line or line.startswith('ASSERT '):continue
        m=re.match(r'^(\.?\w+)::?\s*(.*)$',line)
        if m:
            label,line=m.groups()
            if not label.startswith('.'):scope=label
            labels[scope+label if label.startswith('.') else label]=n
        elif re.fullmatch(r'\.\w+',line):labels[scope+line]=n;continue
        if not line:continue
        if line.startswith('jr '):
            target=line.split()[-1].split(',')[-1];branches.append((n,scope+target if target.startswith('.') else target))
        if line.startswith('dw '):n+=2*len(line[3:].split(','))
        elif line.split()[0] in ('rr','rl','srl','sla'):n+=2
        else:n+=estimate(line)
    for pos,target in branches:
        assert -128<=labels[target]-(pos+2)<=127,(path.name,target,labels[target]-(pos+2))
    return n


def test_generated_directory_reproducible_and_bank_budget(tmp_path):
    (tmp_path/'data').mkdir()
    doc=json.loads((ROOT/'data/species_import_416n.json').read_text())
    assert generate_runtime_asm(tmp_path,doc)=={'picture_species':65,'runtime_species':65,'native_moves':463}
    for f in ('species_directory.asm','species_native_pictures_johto.asm'):
        assert (tmp_path/'data'/f).read_bytes()==(ROOT/'data'/f).read_bytes()
    assert len(re.findall(r'^\tdw \$[0-9A-F]{4} ; ',DATA.read_text().split('StagedSpeciesDirectoryRowsEnd416O::')[0],re.M))==65
    assert set(PICTURE_BANKS)=={r['species'] for r in ROWS}
    for f in ('RED','BLUE'):
        assert metadata_size(f)+code_size_and_jrs(CODE)+code_size_and_jrs(PREVIEW)<=0x4000-256
    assert code_size_and_jrs(PREVIEW_UI)<512
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()
    assert 'callba ShowJohtoPreview416O' in (ROOT/'engine/species_native_catalog.asm').read_text()


def test_picture_bank_capacity_both_builds(tmp_path):
    import shutil, subprocess
    from PIL import Image
    from test_ref414_native_catalog import planar2bpp
    cc=shutil.which('cc')
    assert cc, 'host asset compressor requires C compiler'
    exe=tmp_path/'pkmncompress'
    subprocess.run([cc,'-O2',str(ROOT/'tools/pkmncompress.c'),'-o',str(exe)],check=True)
    sizes={}
    for r in ROWS:
        for p in r['pictures'].values():
            path=p['path']
            if path in sizes:continue
            with Image.open(ROOT/path) as im:raw=planar2bpp(im)
            a=tmp_path/'sprite.2bpp';b=tmp_path/'sprite.pic';a.write_bytes(raw)
            subprocess.run([str(exe),str(a),str(b)],check=True)
            sizes[path]=b.stat().st_size
    assert len(sizes)==187
    for version in ('gold','silver'):
        free={0x72:14679,0x74:16384,0x75:16384}
        for r in ROWS:
            p=r['pictures'];free[PICTURE_BANKS[r['species']]]-=sizes[p['front_'+version]['path']]+sizes[p['back']['path']]
        assert min(free.values())>=256,free
        print(version,{hex(k):v for k,v in free.items()})


def test_preview_navigation_and_palette_restore():
    src=PREVIEW_UI.read_text()
    # Execute the actual navigation branches with UI calls excluded.
    for entry,end,delta in (('leftDec','right',-1),('right','previousSpecies',1),('previousSpecies','nextSpecies',-4),('nextSpecies','cry',4)):
        if entry=='leftDec':
            block=src.split('    ld a,d\n    or e\n',1)[1].split('\n.right\n',1)[0]
            block='    ld a,d\n    or e\n'+block
        else:block=src.split('\n.'+entry+'\n',1)[1].split('\n.'+end+'\n',1)[0]
        cpu=MetadataCPU(ROOT,'Entry::\n'+block+'\n.page\n    ret\n')
        for page in range(260):
            out=cpu.run('Entry',de=page)
            assert out[1]==(page+delta)%260,(entry,page,out[1])
    cpu,base,headers=fixture()
    cpu.vals.update(W2_BgPaletteData=0xd000,W2_BgPaletteDataModified=0xd704,rIE=0xffff,rSVBK=0xff70)
    ptr=headers[209][0][7]
    for ie in (0,1,0x1f):
        for bank in (1,2,3):
            mem=base|{0xffff:ie,0xff70:bank,**{ptr+i:0x20+i for i in range(16)}}
            for side in (0,1):
                for shiny in (0,1):
                    out=cpu.run('LoadJohtoDirectoryPalette416U',de=((side*2+shiny*4)<<8)|209,extra_mem=mem)
                    assert not out[3]
                    assert bytes(out[4][0xd000+8*side+i] for i in range(8))==bytes(range(0x20+8*shiny,0x28+8*shiny))
                    assert out[4][0xffff]==ie and out[4][0xff70]==bank and out[4][0xd704]==1


def test_directory_assert_symbols_are_defined_in_assembly():
    # The source CPU ignores ASSERT directives. Check their new identifiers
    # independently against actual assembly declarations, not fixture values.
    constants = ROOT/'constants/pokemon_constants.asm'
    assert 'INCLUDE "constants/pokemon_constants.asm"' in (ROOT/'constants.asm').read_text()
    assert re.search(r'^JOHTO_TOTAL_COUNT_416O\s+EQU\s+65\s*$', constants.read_text(), re.M)
    files = [constants, CODE, DATA, PREVIEW, PREVIEW_UI, ROOT/'data/species_native_pictures_johto.asm']
    sources = [p.read_text() for p in files]
    definitions = set()
    for source in sources:
        definitions.update(re.findall(r'^\s*([A-Za-z_]\w*416O)(?:\s+EQU\b|::?)', source, re.M))
    assertions = [line.split(';', 1)[0] for source in sources for line in source.splitlines()
                  if line.lstrip().startswith('ASSERT ')]
    references = {name for line in assertions for name in re.findall(r'\b[A-Za-z_]\w*416O\b', line)}
    assert references <= definitions, sorted(references - definitions)
    assert 'ASSERT StagedSpeciesDirectoryRowsEnd416O - StagedSpeciesDirectory416O == JOHTO_TOTAL_COUNT_416O * 20' in assertions
    assert len(ROWS) * 20 == 1300


def test_preview_ui_bank_split_and_far_call_contract():
    main=(ROOT/'main.asm').read_text()
    assert 'IF DEF(BATTLE_TEST_BUILD)\nSECTION "Johto Candidate Preview 416O", ROMX, BANK[$76]\nINCLUDE "engine/species_preview_416o.asm"\nSECTION "Johto Candidate Preview UI 416Q", ROMX, BANK[$73]\nINCLUDE "engine/species_preview_ui_416q.asm"\nENDC' in main
    ui=PREVIEW_UI.read_text(); render=PREVIEW.read_text()
    assert set(re.findall(r'^\s*callba (\w+)',ui,re.M))=={'RenderJohtoPreview416O','PlayJohtoPreviewCry416Q','ShowJohtoCreationTest416R'}
    assert 'push de\n    callba RenderJohtoPreview416O\n    call WaitJohtoPreviewRelease416O' in ui
    assert '.cry\n    push de\n    callba PlayJohtoPreviewCry416Q\n    call WaitJohtoPreviewRelease416O\n    jp .read' in ui
    assert 'pop de\n    bit 1,a' in ui
    assert 'SpeciesDirectory' not in ui
    assert 'WaitJohtoPreviewRelease416O' not in render
    assert 'call ResolveJohtoPreviewPage416O\n    call LoadJohtoRuntimeCry416R\n    ret c' in render
    assert 'ld [wSFXDontWait],a\n    ret' in render
    assert 'ASSERT BANK(RenderJohtoPreview416O) == BANK(SpeciesDirectoryLookup416O)' in render
    assert 'ASSERT BANK(PlayJohtoPreviewCry416Q) == BANK(SpeciesDirectoryLookup416O)' in render
    # Far calls clobber A/BC/HL, not DE; caller page is on stack.
    macro=(ROOT/'macros/asm_macros.asm').read_text().split('callba: MACRO',1)[1].split('ENDM',1)[0]
    assert 'ld b, BANK(\\1)' in macro and 'ld hl, \\1' in macro and 'rst $18' in macro
    bank=(ROOT/'home.asm').read_text().split('\nBankswitch::',1)[1].split('YesNoChoice::',1)[0]
    assert 'push af' in bank and 'push bc' in bank and 'jp hl' in bank and 'pop bc' in bank
    assert not re.search(r'^\s*(?:ld|pop|inc|dec) (?:d|e|de)\b',bank,re.M)
    # Only the UI and existing creation display occupy $73 in TEST.
    create=(ROOT/'engine/species_create.asm').read_text().split('PUSHS',1)[1].split('POPS',1)[0]
    assert estimate(create)+code_size_and_jrs(PREVIEW_UI)<1024
