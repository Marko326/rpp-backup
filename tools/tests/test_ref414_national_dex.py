"""414S: actual table and instruction-level routing, not linked ROM."""
import json
import random
import re
from pathlib import Path
from test_ref414_dex_metadata_live import make_cpu, OWN, SEEN, IDENT
from test_ref414_battle_identity import append_source

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT/'engine/species_national_dex_414s.asm'
DATA = ROOT/'data/species_national_dex_414s.asm'
MAX, SCROLL, ROW, LAST, CURRENT, BUFFER = range(0xc100, 0xc106)
DEST = 0xc600


def reference():
    roster=re.findall(r'^\s*const\s+(\w+)',(ROOT/'constants/pokemon_constants.asm').read_text(),re.M)
    plan=json.loads((ROOT/'tools/ref414c_johto_species_plan.json').read_text())['johto']
    by_number={i:i for i in range(1,152)}
    by_number.update((r['national_dex'],r['identity']) for r in plan)
    extras=[i for i in range(1,209) if i not in by_number.values()]
    by_number.update(dict(enumerate(extras,252)))
    by_identity={i:n for n,i in by_number.items()}
    rows=[i for i in by_number.values() if i<=208]
    return roster,by_number,by_identity,rows


def model():
    roster,_,_,_=reference();symbols={name:i for i,name in enumerate(roster,1)}
    cpu=make_cpu();mem={};addr=0x6000
    for line in DATA.read_text().splitlines():
        s=line.split(';')[0].strip()
        if not s or s.startswith('ASSERT'):continue
        if s.endswith('::'):
            cpu.vals[s[:-2]]=addr;continue
        op,values=s.split(None,1)
        for token in values.split(','):
            v=symbols[token] if token in symbols else int(token.replace('$','0x'),0)
            for byte in v.to_bytes(2 if op=='dw' else 1,'little'):
                mem[addr]=byte;addr+=1
    window=(ROOT/'engine/species_dex_window_414j.asm').read_text()
    append_source(cpu,window)
    dex=(ROOT/'engine/species_dex_save_414i.asm').read_text()
    append_source(cpu,'StoreLegacyDexCursor414I::'+dex.split('StoreLegacyDexCursor414I::',1)[1].split('SpeciesDexSaveEnd414I::')[0])
    src=CODE.read_text().split('INCLUDE ',1)[0].replace('lb bc,LEADING_ZEROES | 2,3','ld bc,$8203').replace('    db 0,0','')
    append_source(cpu,src+'\nPrintNumber::\n    ret\n')
    # PrintNumber itself is an ABI stub; verify pointer, big-endian input,
    # destination, identity, and unchanged Seen/Owned bits, not actual rendering.
    cpu.vals.update({'wd11e':IDENT,'wDexMaxSeenMon':MAX,'wListScrollOffset':SCROLL,
        'wCurrentMenuItem':ROW,'wLastMenuItem':LAST,'wcf91':CURRENT,'wBuffer + 20':BUFFER,
        'BIT_D_UP':6,'.zeroNumber':addr})
    mem.update({addr:0,addr+1:0})
    return cpu,mem


def run(cpu,mem,label,**kw):
    return cpu.run(label,extra_mem=mem,max_steps=50000,**kw)


def seen_state(mem,seen=(),**kw):
    bits=bytearray(26)
    for s in seen:bits[(s-1)//8]|=1<<((s-1)%8)
    return mem|dict(enumerate(bits,SEEN))|dict(enumerate(bytes(26),OWN))|{IDENT:77,MAX:208,SCROLL:0,ROW:0,LAST:0,CURRENT:1,BUFFER:0}|kw


def test_full_bidirectional_mapping_and_reserved_ids():
    cpu,mem=model();_,by_number,by_identity,_=reference()
    assert len(by_number)==len(by_identity)==273
    assert [(by_identity[i],i) for i in (1,25,151,152,208,257,258)]==[(1,1),(25,25),(151,151),(249,152),(250,208),(209,257),(210,258)]
    for v in list(range(512))+[0x1000,0xff01,0xffff]:
        for label,expected in [('SpeciesToNationalDex414S',by_identity.get(v,0)),('NationalDexToSpecies414S',by_number.get(v,0))]:
            trace=[];out=run(cpu,mem,label,de=v,write_trace=trace)
            assert (out[0],out[3])==(expected,not bool(expected)),(v,label,out[:4])
            assert not trace


def test_registered_order_and_viewport_selection():
    cpu,mem=model();_,_,numbers,rows=reference()
    assert len(rows)==208 and sorted(rows)==list(range(1,209))
    assert [numbers[i] for i in rows]==sorted(numbers[i] for i in rows)
    for value in range(256):
        row=rows[value-1] if 1<=value<=208 else 0
        reverse=rows.index(value)+1 if 1<=value<=208 else 0
        for label,want in [('LegacyNationalRowToSpecies414S',row),('LegacySpeciesToNationalRow414S',reverse)]:
            out=run(cpu,mem,label,de=value)
            assert (out[1]&255,out[3])==(want,not bool(want))
    for k,s in enumerate(rows,1):
        for cursor in (0,min(6,k-1)):
            m=seen_state(mem)|{SCROLL:k-cursor-1,ROW:cursor}
            out=run(cpu,m,'NationalDexSelectedLegacy414S')
            assert not out[3] and out[1]&255==s
    for scroll,row in ((207,6),(255,0),(0,7)):
        out=run(cpu,seen_state(mem)|{SCROLL:scroll,ROW:row},'NationalDexSelectedLegacy414S')
        assert out[3] and out[1]&255==0


def test_printing_actual_pointer_and_identity():
    cpu,mem=model();_,_,numbers,rows=reference()
    for k,s in enumerate(rows,1):
        for label,source in [('PrintNationalDexListRow414S',k),('PrintNationalLegacyDexNumber414S',s)]:
            m=seen_state(mem)|{IDENT:source};trace=[]
            out=run(cpu,m,label,de=DEST,write_trace=trace)
            ptr=out[1]
            assert out[0]==DEST and (out[4][ptr]<<8 | out[4][ptr+1])==numbers[s] and out[2]==3
            assert out[4][IDENT]==s
            assert trace==([(IDENT,s)] if label=='PrintNationalDexListRow414S' else [])
    for i in (0,209,255):
        out=run(cpu,seen_state(mem)|{IDENT:i},'PrintNationalLegacyDexNumber414S',de=DEST)
        assert out[4][out[1]]==out[4][out[1]+1]==0


def test_seen_max_and_cursor_use_sorted_rows_not_native_ids():
    cpu,mem=model();_,_,_,rows=reference()
    for k in range(209):
        seen=[] if k==0 else [rows[k-1]]
        m=seen_state(mem,seen)|{SCROLL:207,ROW:6,LAST:6}
        out=run(cpu,m,'HighestNationalLegacySeen414S')
        assert out[1]&255==k and out[4][IDENT]==77
        trace=[];out=run(cpu,m,'UpdateNationalDexCursor414S',write_trace=trace)
        assert out[4][MAX]==max(1,k) and out[4][IDENT]==77
        assert (out[4][SCROLL],out[4][ROW],out[4][LAST])==(0,0,0)
        assert not any(OWN<=a<SEEN+26 for a,_ in trace)
    rng=random.Random(414)
    for _ in range(30):
        subset=rng.sample(rows,rng.randrange(1,209));k=max(rows.index(i)+1 for i in subset)
        out=run(cpu,seen_state(mem,subset),'HighestNationalLegacySeen414S')
        assert out[1]&255==k


def test_info_steps_seen_only_and_never_changes_native_bits():
    # 415Y retired the 8-bit implementation; run the same old behavior
    # against the actual replacement using closed registration.
    from test_ref415_national_status import fixture, check
    _,_,_,rows=reference()
    rng=random.Random(415)
    for subset in ([rows[0],rows[-1]],rows,[rows[i] for i in (151,152,160,180,202)],rng.sample(rows,31)):
        ordered=sorted(subset,key=rows.index)
        cpu,mem,_=fixture('closed',subset)
        for idx,s in enumerate(ordered):
            for direction,delta in [(0x8000,-1),(0,1)]:
                out,_=check(cpu,mem,'StepNationalDexInfo415Y',de=direction|s)
                n=idx+delta;good=0<=n<len(ordered)
                assert (out[0],out[3])==(ordered[n] if good else 0,not good)


def test_real_menu_wiring_and_old_storage_stays_identity_based():
    menu=(ROOT/'engine/menu/pokedex.asm').read_text();info=(ROOT/'engine/menu/pokedex_info.asm').read_text()
    window=(ROOT/'engine/menu/pokedex_window_415x.asm').read_text()
    assert menu.count('call DexSelectedStatus415X')==3
    assert 'call DrawNationalDexListRow415X' in menu
    assert 'call RefreshNationalDexMax415X' in menu
    assert 'jpba RegisteredNationalDexRowStatus415V' in window
    assert 'callba SpeciesToNationalDex414S' in window
    assert 'callba PrintNationalLegacyDexNumber414S' in menu and 'callba PrintNationalLegacyDexNumber414S' in info
    assert 'callba StepNationalDexInfo415Y' in info
    assert 'NationalDexStepSeen414S::' not in CODE.read_text()
    assert 'callba RegisteredSpeciesToNationalRow415P' in menu
    assert 'call NationalDexSelectedLegacy414S' not in (ROOT/'engine/species_native_catalog_414k.asm').read_text()
    assert 'ASSERT PokedexOrderOverrideCount == 0' in (ROOT/'engine/species_metadata_414c.asm').read_text()
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()
