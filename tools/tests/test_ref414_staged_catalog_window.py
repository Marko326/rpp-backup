"""Source-instruction tests, not RGBDS, emulator or gameplay.
The two staged records are intentionally not accepted by the live gate.
"""
from pathlib import Path
import json, re, random, sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_metadata_audit import MetadataCPU
from ref414_species_identity_audit import SourceCPU, symbols, RESOLVE, hl as source_hl

WINDOW='engine/species_dex_window.asm'
CATALOG='engine/species_catalog.asm'
DATA='data/species_catalog.asm'
BASE=0x6000
SCROLL=0xc100
ROW=0xc101
MAX=0xc102


def window_cpu():
    code=(ROOT/WINDOW).read_text()
    # The model returns C, not B; expose the actual result register after
    # the source function without changing game code or flags.
    code+='''\nTestRight414J::\n    call SpeciesDexPageRight414J\n    ld c,b\n    ret\nTestLeft414J::\n    call SpeciesDexPageLeft414J\n    ld c,b\n    ret\n'''
    cpu=MetadataCPU(ROOT,code)
    cpu.vals.update(wListScrollOffset=SCROLL,wCurrentMenuItem=ROW,wDexMaxSeenMon=MAX)
    return cpu


def expected(maximum,scroll,row,right):
    if not 1<=maximum<=498 or not 0<=row<7 or scroll+row+1>maximum:
        return 0,0,True
    if right:
        if maximum<7: return 0,maximum-1,False
        if scroll+7>=maximum-7:return maximum-7,6,False
        return scroll+7,row,False
    if scroll<7:return 0,0,False
    return scroll-7,row,False


def test_page_math_low_and_high_boundaries():
    cpu=window_cpu()
    rng=random.Random(41410)
    cases=set()
    for maximum in range(1,499):
        for scroll in (0,1,6,7,8,248,249,250,254,255,256,257,491,497,maximum-7,maximum-1,maximum,65535):
            if scroll>=0:
                for row in (0,1,6,7,255):cases.add((maximum,scroll,row))
    for maximum in (0,499,512,65535):
        for scroll in (0,1,250,65535):cases.add((maximum,scroll,0))
    # Additional intermediate offsets, not only end-of-list cases.
    for _ in range(1000):cases.add((rng.randrange(1,499),rng.randrange(0,500),rng.randrange(8)))
    for maximum,scroll,row in cases:
        got=cpu.run('ValidateSpeciesDexWindow414J',hl=maximum,de=scroll,b=row)
        good=1<=maximum<=498 and row<7 and scroll+row+1<=maximum
        assert (got[0],got[3])==((scroll+row+1,False) if good else (0,True))
        for right in (True,False):
            got=cpu.run('TestRight414J' if right else 'TestLeft414J',hl=maximum,de=scroll,b=row)
            assert (got[1],got[2],got[3])==expected(maximum,scroll,row,right),(maximum,scroll,row,right,got[:4])


def test_live_legacy_page_adapter_matches_previous_behavior():
    cpu=window_cpu()
    for maximum in range(1,209):
        for scroll in {0,1,6,7,max(0,maximum-8),max(0,maximum-7),maximum-1,255}:
            for row in (0,3,6,7):
                for right in (True,False):
                    initial={SCROLL:scroll,ROW:row,MAX:maximum}
                    trace=[]
                    result=cpu.run('LegacyDexPageRight414J' if right else 'LegacyDexPageLeft414J',extra_mem=initial,write_trace=trace)
                    s,r,_=expected(maximum,scroll,row,right)
                    assert trace==[(SCROLL,s),(ROW,r)]
                    assert result[4][MAX]==maximum
    menu=(ROOT/'engine/menu/pokedex.asm').read_text()
    assert 'callba DexPageRight415X\n\tcall DexWriteScroll415X\n\tjp .loop' in menu
    assert 'callba DexPageLeft415X\n\tcall DexWriteScroll415X\n\tjp .loop' in menu


def parse_catalog():
    """Assemble just the data directives with synthetic addresses and the
    existing main charmap (not a general assembler). Resolves all pointer rows.
    """
    src=(ROOT/DATA).read_text()
    vals={n:int(v,16) for n,v in re.findall(r'^DEF (\w+) EQU \$([0-9a-f]+)$',src,re.M)}
    for name,code in re.findall(r'^\s*const\s+(\w+)\s*;\s*([0-9a-f]+)',(ROOT/'constants/move_constants.asm').read_text(),re.M):
        vals.setdefault(name,int(code,16))
    vals['NORMAL']=0
    vals['STAGED_SPECIES_COUNT_414J']=2
    vals['BANK(StagedSpeciesCatalog414J)']=0x70
    charmap={c:int(n,16) for c,n in re.findall(r'^charmap "(.)", \$([0-9a-fA-F]+)',(ROOT/'charmap.asm').read_text().split('NEWCHARMAP packed_names')[0],re.M)}
    rows=[];at=BASE
    for l in src.splitlines():
        l=l.split(';',1)[0].strip()
        if not l or l.startswith(('DEF ','ASSERT ','SETCHARMAP ')):continue
        if '::' in l:
            n,l=l.split('::',1);vals[n]=at;l=l.strip()
        if not l:continue
        op,raw=l.split(None,1)
        if raw.startswith('"'):
            tokens=list(raw[1:-1]); data=bytes(charmap[x] for x in tokens); rows.append((at,data));at+=len(data);continue
        args=raw.split(',');rows.append((at,op,args));at+=len(args)*(2 if op=='dw' else 1)
    mem={}
    for row in rows:
        at=row[0]
        if len(row)==2:data=row[1]
        else:
            _,op,args=row
            data=b''.join((int(a.strip()[1:],16) if a.strip().startswith('$') else int(a.strip()) if a.strip().isdigit() else vals[a.strip()]).to_bytes(2 if op=='dw' else 1,'little') for a in args)
        mem.update(enumerate(data,at))
    return vals,mem,charmap


def test_real_high_catalog_pointer_queries_and_no_low_alias():
    vals,mem,_=parse_catalog()
    code=(ROOT/CATALOG).read_text().split('INCLUDE "data/species_catalog.asm"')[0]
    code='\n'.join(x for x in code.splitlines() if not x.startswith('DEF '))
    cpu=MetadataCPU(ROOT,code);cpu.vals.update(vals)
    fields=['Base','Name','Dex','Evo','Cry','Moves']
    functions=['Base','Name','Dex','Evolution','Cry','Moves']
    for identity in list(range(512))+[0x201,0xffff]:
        for selector,field in enumerate(fields):
            got=cpu.run('ResolveStagedSpeciesMetadata414J',de=identity,a=selector,extra_mem=mem)
            bridge=cpu.run('StagedSpecies'+functions[selector]+'Location414J',de=identity,extra_mem=mem)
            if identity in (257,258):
                label='Staged'+('Snubbull' if identity==257 else 'Granbull')+field+'414J'
                assert (got[0],got[1],got[3])==(vals[label],0x70,False)
            elif identity == 209 and selector in (1,4):
                label='StagedChikorita'+field+'416D'
                assert (got[0],got[1],got[3])==(vals[label],0x70,False)
            else:assert (got[0],got[1],got[3])==(0,0,True)
            assert (got[0],got[1],got[3])==(bridge[0],bridge[1],bridge[3])
    for sel in range(6,256):
        assert cpu.run('ResolveStagedSpeciesMetadata414J',a=sel,de=257,extra_mem=mem)[3]


def test_reference_data_and_live_gate_remain_distinct():
    vals,mem,charmap=parse_catalog()
    def get(n,count):return bytes(mem[vals[n]+i] for i in range(count))
    for name,identity,national,stats,height,weight,evo,cry,levels in [
        ('Snubbull',257,209,[60,80,50,30,40,40,0,0,190,63,75,20,4],200,170,[23,2,1],[66,274,232],[1,1,4,8,13,19,26,34,43]),
        ('Granbull',258,210,[90,120,75,45,60,60,0,0,75,178,75,20,4],407,1070,[0,0,0],[66,0,384],[1,1,4,8,13,19,28,38,51])]:
        stem='Staged'+name
        assert get(stem+'Base414J',13)==bytes(stats)
        assert get(stem+'Name414J',len(name)+1)==bytes(charmap[x] for x in name+'@')
        assert get(stem+'Dex414J',6)==b''.join(x.to_bytes(2,'little') for x in [national,height,weight])
        assert get(stem+'Evo414J',3)==bytes(evo)
        assert get(stem+'Cry414J',6)==b''.join(x.to_bytes(2,'little') for x in cry)
        moves=get(stem+'Moves414J',37)
        assert list(moves[:36:4])==levels and moves[-1]==0
        assert list(moves[1:36:4])==[0x21,0xb8,0x27,0xcc,0x2c,0x7a,0x2e,0x63,0x24]
        assert [int.from_bytes(moves[i+2:i+4],'little') for i in range(0,36,4)]==[vals['TACKLE'],0,vals['TAIL_WHIP'],0,vals['BITE'],vals['LICK'],vals['ROAR'],vals['RAGE'],vals['TAKE_DOWN']]
        plan=json.loads((ROOT/'tools/ref414c_johto_species_plan.json').read_text())
        record=next(x for x in plan['johto'] if x['species']==name.upper())
        assert record['identity']==identity and record['national_dex']==national and record['status']=='proposed_unregistered'
        cpu=SourceCPU((ROOT/'engine/species_identity.asm').read_text(),symbols(ROOT))
        r,bad=cpu.run(RESOLVE,a=identity&255,c=16)
        assert bad and source_hl(r)==0
    # No stock/active consumer may call the staged catalog by mistake.
    for p in ROOT.rglob('*.asm'):
        if p.relative_to(ROOT).as_posix() in (CATALOG,DATA):continue
        src='\n'.join(x.split(';',1)[0] for x in p.read_text().splitlines())
        if p.relative_to(ROOT).as_posix() == 'engine/species_native_catalog.asm':
            # The explicit read-only TEST preview is the sole newly permitted
            # consumer. Keep the production guard; do not exempt this file.
            src, preview = src.split('IF DEF(BATTLE_TEST_BUILD)',1)
            assert preview.count('ENDC') == 1 and preview.rstrip().endswith('ENDC')
            assert 'call StagedSpeciesNameLocation414J' in preview
        # 414P explicitly adds only these full-DE consumers; do not exempt
        # an entire production file or allow arbitrary legacy lookups.
        allowed = {
            'engine/species_create.asm': ['StagedSpeciesEvolutionLocation414J', 'StagedSpeciesNameLocation414J'],
            'engine/species_battle_display.asm': ['StagedSpeciesNameLocation414J'],
            'engine/species_battle_consumers.asm': ['StagedSpeciesBaseLocation414J'],
            'engine/species_evolution.asm': ['StagedSpeciesNameLocation414J'],
        }.get(p.relative_to(ROOT).as_posix(), [])
        found = re.findall(r'\b(?:ResolveStagedSpeciesMetadata414J|StagedSpecies\w+Location414J)\b',src)
        assert sorted(found) == sorted(allowed),(p,found)
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()


def test_audio_parameter_abi_and_invalid_no_writes():
    vals,mem,_=parse_catalog();code=(ROOT/CATALOG).read_text().split('INCLUDE "data/species_catalog.asm"')[0]
    cpu=MetadataCPU(ROOT,'\n'.join(x for x in code.splitlines() if not x.startswith('DEF ')));cpu.vals.update(vals)
    from test_ref416_johto_construction import attach_directory, directory_memory
    attach_directory(cpu); mem.update(directory_memory()[0])
    cpu.vals.update({'CryPitch':0xba08,'CryEcho':0xba09,'CryLength':0xba0a,'CryLength + 1':0xba0b})
    for identity in list(range(512))+[65535]:
        trace=[];result=cpu.run('LoadStagedSpeciesCryParams414J',de=identity,extra_mem=mem,write_trace=trace)
        if identity in (257,258):
            assert not result[3] and result[1]==66
            assert trace==list(enumerate((18,1,232,0) if identity==257 else (0,0,128,1),0xba08))
        elif identity==209:
            assert not result[3] and result[1]==49
            assert trace==list(enumerate((240,255,176,0),0xba08))
        else:assert result[3] and not trace
    pointers=(ROOT/'crysaudio/cry_pointers.asm').read_text()
    rows=re.findall(r'dbw BANK\((Cry_[0-9A-F]+)\),\s*\1',pointers)
    assert rows[66]=='Cry_42' and rows[49]=='Cry_31'
    assert 'ld a, [CryPitch]\n\tld [hli], a\n\tld a, [CryEcho]' in (ROOT/'crysaudio/engine.asm').read_text()


def test_live_selection_uses_checked_ordinal():
    cpu=window_cpu()
    for maximum in (0,1,6,7,8,208,255):
        for scroll in (0,1,7,201,207,249,255):
            for row in (0,1,6,7,255):
                result=cpu.run('LegacyDexSelectedOrdinal414J',extra_mem={MAX:maximum,SCROLL:scroll,ROW:row})
                valid=maximum>0 and row<7 and scroll+row+1<=maximum
                assert (result[1]&255,result[3])==((scroll+row+1,False) if valid else (0,True))
    assert (ROOT/'engine/menu/pokedex.asm').read_text().count('call DexSelectedStatus415X')==3
