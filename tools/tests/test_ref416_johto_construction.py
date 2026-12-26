"""416R source model: actual directory and scratch constructor, not a ROM run.
Synthetic ROM addresses; stock EXP/stat math remains ABI sentinels.
"""
import json
import re
from pathlib import Path
from test_ref414_battle_identity import append_source
from test_ref416_johto_runtime import code_size_and_jrs
ROOT=Path(__file__).resolve().parents[2]
ROWS=json.loads((ROOT/'data/species_import_416n.json').read_text())['species']
DIRECTORY=ROOT/'engine/species_directory.asm'
RUNTIME=ROOT/'engine/species_johto_runtime.asm'
CHARS={ch:int(code,16) for ch,code in re.findall(r'charmap "(.)", \$([0-9a-fA-F]+)',(ROOT/'charmap.asm').read_text())}
TABLE=0x4100

def attach_directory(cpu):
    append_source(cpu,DIRECTORY.read_text())
    cpu.vals.update({'JOHTO_LOW_COUNT_416O':41,'JOHTO_HIGH_COUNT_416O':24,'JOHTO_TOTAL_COUNT_416O':65,
        'StagedSpeciesDirectory416O':TABLE,'BANK(StagedSpeciesDirectory416O)':0x76,
        'BANK(SpeciesDirectoryNativeMoves416O)':0x76,'NAME_LENGTH':11,'"@"':0x50,
        'wMonHPicBank + 1 - wMonHeader':28})

def directory_memory():
    # Each fixture row has independent name, cry, header and learnset pointers.
    from test_ref414_creation import IDS
    data=(ROOT/'data/species_directory.asm').read_text()
    type_ids={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+EQU \$([0-9A-Fa-f]+)',(ROOT/'constants/type_constants.asm').read_text(),re.M)}
    mem={}; entries={}
    def put(addr,raw):mem.update(enumerate(raw,addr))
    for i,r in enumerate(ROWS):
        # Read the actual generated names, not a guessed case conversion.
        block=data.split(f'; {r["species"]}: internal ',1)[1]
        name=re.search(r'Name416O::\s+db "([^\"]+)"',block)[1]
        cry=r['reference_cry']; rawcry=b''.join((cry[k]&65535).to_bytes(2,'little') for k in ('waveform_index','pitch','length'))
        crywords=re.search(r'Cry416O::\s+dw ([^\n]+)',block)[1]
        assert rawcry==b''.join(int(v.strip().replace('$','0x'),0).to_bytes(2,'little') for v in crywords.split(','))
        p=0x6600+i*96
        ptrs=[p,p,p,p,p+12,p+18,p,p,p+46]
        put(TABLE+20*i,r['identity'].to_bytes(2,'little')+b''.join(x.to_bytes(2,'little') for x in ptrs))
        put(p,bytes(CHARS[x] for x in name));put(p+12,rawcry)
        # Actual stats, catch rate, and type symbols. Other header bytes are
        # distinctive synthetic values; directory header byte-for-byte tested elsewhere.
        types=[type_ids[t] for t in r['candidate_rpp_types']]
        header=bytes([0,*r['candidate_rpp_five_stats'],*types,r['reference_catch_rate'],r['reference_base_exp']]+[0]*18)
        put(p+18,header)
        learn=[(m['level'],IDS[m['rpp_symbol']]) for m in r['reference_learnset'] if m['rpp_symbol']]
        moveblock=block.split('NativeMoves416O::',1)[1].split('\n\tdb 0',1)[0]
        assert learn==[(int(lv),IDS[m]) for lv,m in re.findall(r'db (\d+)\s+dw (\w+)',moveblock)]
        raw=b''.join(bytes((lv,mid&255,mid>>8)) for lv,mid in learn)+b'\0'
        assert len(raw)<=50
        put(p+46,raw)
        entries[r['identity']]=(name,rawcry,header,learn,p+46)
    return mem,entries

def model_far_clobber(cpu):
    # Model the actual Bankswitch ABI: A/BC/HL not usable as inputs;
    # A/BC overwritten on return, DE/HL/flags are callee outputs.
    targets={x[-1] for _,op,x in cpu.code if op=='callba' and x[-1] in cpu.labels}
    for target in targets:
        wrapper='FarModel_'+target
        for i,(scope,op,x) in enumerate(cpu.code):
            if op=='callba' and x[-1]==target:cpu.code[i]=(scope,'call',x[:-1]+[wrapper])
        append_source(cpu,f'{wrapper}::\n    ld a,$76\n    ld bc,$1234\n    ld hl,$4567\n    call {target}\n    ld a,$77\n    ld bc,$7700\n    ret\n')

def test_all_names_and_cries_and_invalid_no_writes():
    from test_ref414_creation import model
    cpu=model();attach_directory(cpu)
    cpu.vals.update(wcd6d=0xcd6d,CryPitch=0xc130,CryEcho=0xc131,CryLength=0xc134)
    mem,entries=directory_memory()
    for ident in list(range(512))+[0xffff]:
        for label in ('CopyJohtoRuntimeName416R','LoadJohtoRuntimeCry416R'):
            trace=[];out=cpu.run(label,de=ident,extra_mem=mem,write_trace=trace)
            if ident not in entries:assert out[3] and not trace;continue
            name,cry,*_=entries[ident];assert not out[3]
            if label.startswith('Copy'):
                assert out[1]==0xcd6d and bytes(out[4][0xcd6d+j] for j in range(11))==bytes(CHARS[x] for x in name).ljust(11,b'\x50')
            else:assert out[1]==int.from_bytes(cry[:2],'little') and bytes(out[4][a] for a in (0xc130,0xc131,0xc134,0xc135))==cry[2:]

def test_all_candidate_construction_at_move_boundaries():
    from test_ref414_creation import model,fixture,MON,HEADER,LEVEL,PP
    cpu=model();attach_directory(cpu)
    append_source(cpu,RUNTIME.read_text().split('IF DEF(BATTLE_TEST_BUILD)',1)[0].replace('callab ','callba '))
    model_far_clobber(cpu)
    mem,_=fixture();dm,entries=directory_memory();mem.update(dm)
    cases=0
    for ident,(_,_,header,learn,_) in entries.items():
        for level in sorted({1,22,100,*[lv for lv,_ in learn],*[max(1,lv-1) for lv,_ in learn]}):
            cases+=1
            dvs=0xfbdf if level%2 else 0x8888
            out=cpu.run('BuildJohtoMon416R',a=level,b=dvs>>8,c=dvs&255,de=ident,extra_mem=mem)
            assert out[1]==ident and not out[3],(ident,level)
            got=out[4];rec=bytes(got[MON+j] for j in range(44))
            wanted=[]
            for lv,mid in learn:
                if lv<=level and 0<mid<255 and mid not in wanted:wanted=(wanted+[mid])[-4:]
            wanted += [0]*(4-len(wanted))
            assert rec[0]==ident&255 and rec[3]==rec[33]==level and rec[4]==0
            assert rec[5:8]==header[6:9] and rec[8:12]==bytes(wanted)
            assert rec[29:33]==bytes(PP.get(m,0) for m in wanted)
            assert rec[12:14]==b'\x12\x34' and rec[17:27]==bytes(10) and rec[27:29]==dvs.to_bytes(2,'big')
            assert rec[14:17]==bytes([level,header[6],level]) and rec[1:3]==rec[34:36]==bytes([0,level])
            assert got[LEVEL]==mem[LEVEL] and bytes(got[HEADER+j] for j in range(28))==header
    print(f'{cases} candidate level-boundary constructions')
    for ident,level in [(0,1),(208,50),(250,50),(256,1),(281,50),(65535,50),(209,0),(209,101)]:
        trace=[];out=cpu.run('BuildJohtoMon416R',a=level,de=ident,extra_mem=mem,write_trace=trace)
        assert out[3] and not trace

def test_preview_page_shiny_and_bank_clobber():
    from test_ref414_creation import model
    cpu=model();attach_directory(cpu)
    src=RUNTIME.read_text().split('ShowJohtoCreationTest416R::',1)[1].split('\n.page',1)[0]
    src=src.replace('(ATKDEFDV_SHINY << 8) | SPDSPCDV_SHINY','$fbdf')
    append_source(cpu,'Entry::'+src+'\n    ld h,b\n    ld l,c\n    ret\n')
    model_far_clobber(cpu)
    for page in range(260):
        out=cpu.run('Entry',de=page)
        assert out[0]==(0xfbdf if page&2 else 0x8888) and out[1]==ROWS[page//4]['identity'] and not out[3]
    for page in (260,512,65535):assert cpu.run('Entry',de=page)[3]

def test_new_bank_and_publication_boundaries():
    from test_ref416_test_bank_budget import estimate
    s=RUNTIME.read_text();main=(ROOT/'main.asm').read_text()
    assert 'SECTION "Johto Runtime Construction", ROMX, BANK[$77]\nINCLUDE "engine/species_johto_runtime.asm"' in main
    assert 'call FarCopyData' in s and 'callba SpeciesDirectoryNativeMoves416O' in s
    assert not re.search(r'ld \[(?:wParty|wNumInBox|s|wExtendedParty|wPokedex)',s)
    assert estimate(s)<1024 and code_size_and_jrs(RUNTIME)<1024
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()


def test_invalid_header_and_extended_move_rejection():
    from test_ref414_creation import model,fixture,MON
    cpu=model();attach_directory(cpu)
    append_source(cpu,RUNTIME.read_text().split('IF DEF(BATTLE_TEST_BUILD)',1)[0].replace('callab ','callba '))
    model_far_clobber(cpu)
    mem,_=fixture();dm,entries=directory_memory();mem.update(dm)
    ptr=entries[209][-1]
    rows=[(1,1),(2,2),(3,2),(4,0x101),(5,255),(6,3),(7,4),(8,5),(9,0)]
    raw=b''.join(bytes((lv,mid&255,mid>>8)) for lv,mid in rows)+b'\0'
    mem.update(enumerate(raw,ptr))
    out=cpu.run('BuildJohtoMon416R',a=20,de=209,extra_mem=mem)
    assert not out[3] and bytes(out[4][MON+8+i] for i in range(4))==bytes([2,3,4,5])
    mem[ptr-28]=1 # nonzero native header sentinel
    trace=[];out=cpu.run('BuildJohtoMon416R',a=20,de=209,extra_mem=mem,write_trace=trace)
    assert out[3] and not trace
