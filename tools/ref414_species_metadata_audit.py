"""414C: execute source instructions for ordinal and raw metadata locators.
No emulator or RGBDS. The source-level addresses are independently selected
synthetic relocation anchors; actual link addresses require a new MAP.
"""
from pathlib import Path
from collections import Counter
import json
import re
from ref414_species_storage_audit import CPU
ROOT=Path(__file__).resolve().parents[1]
CODE='engine/species_metadata_414c.asm'
TO='SpeciesToDenseOrdinal414C'
BACK='DenseOrdinalToSpecies414C'
BIT='SpeciesDexBitLocation414C'
LOC='ResolveLegacySpeciesMetadata414C'
# Symbol, representative bank and address, record stride. Name is special.
ANCHORS=[('BaseStats',0x30,0x4000,24),('MonsterNameBlockPointers',7,0x4200,2),
         ('PokedexEntryPointers',0x10,0x4600,2),('EvosMovesPointerTable',0xe,0x5300,2),
         ('CryHeaders',8,0x6800,4)]

class MetadataCPU(CPU):
    def __init__(self,root,source=None):
        super().__init__(root)
        for label,bank,addr,_ in ANCHORS:
            self.vals[label]=addr;self.vals[f'BANK({label})']=bank
        scope=''
        for line in (source if source is not None else (root/CODE).read_text()).splitlines():
            line=line.split(';')[0].strip()
            if not line or line.startswith('ASSERT '):continue
            if line.endswith('::'):
                scope=line[:-2];self.labels[scope]=len(self.code);continue
            if re.fullmatch(r'\.\w+',line):
                self.labels[scope+line]=len(self.code);continue
            op,*args=line.split(None,1)
            self.code.append((scope,op,[v.strip() for v in args[0].split(',')] if args else []))

def audit(root=ROOT):
    cpu=MetadataCPU(root);counts=Counter();
    def run(entry,**kw):
        counts[entry]+=1
        h,d,c,bad,mem,calls,(_,a)=cpu.run(entry,**kw)
        return h,c,bad,a
    # Exhaustive 16-bit inputs, including invalid high pages and reserved lows.
    for v in range(65536):
        valid=v<512 and 1<=v%256<=249
        ordinal=v-(7 if v>=256 else 0) if valid else 0
        h,_,bad,_=run(TO,hl=v)
        assert (h,bad)==(ordinal,not valid),(TO,v,h,bad)
        h,_,bad,_=run(BACK,hl=v)
        expected=v+(7 if v>=250 else 0) if 1<=v<=498 else 0
        assert (h,bad)==(expected,not 1<=v<=498),(BACK,v,h,bad)
        h,c,bad,_=run(BIT,hl=v)
        assert (h,c,bad)==(((ordinal-1)//8,1<<((ordinal-1)%8),False) if valid else (0,0,True)),(BIT,v,h,c,bad)
    for v in list(range(512))+[0x200,0x201,0x1000,0xffff]:
        for a in range(6):
            h,c,bad,bank=run(LOC,a=a,hl=v)
            if 1<=v<=208 and a<5:
                _,b,p,stride=ANCHORS[a]
                expected=(p+stride*((v-1)//16 if a==1 else v-1),(v-1)%16 if a==1 else 0,False,b)
            else:expected=(0,0,True,0)
            assert (h,c,bad,bank)==expected,(LOC,v,a,h,c,bad,bank)
    for a in range(6,256):
        for v in (0,1,208,209,0x101,0x1f9):
            assert run(LOC,a=a,hl=v)==(0,0,True,0)
    # Source contracts: existing order/record shapes, not guessed from addresses.
    roster=re.findall(r'^\s*const\s+(\w+)',(root/'constants/pokemon_constants.asm').read_text(),re.M)
    dex=re.findall(r'^\s*const\s+DEX_(\w+)',(root/'constants/pokedex_constants.asm').read_text(),re.M)
    order=re.findall(r'^\s*pokedex_order_override\s+(\w+),\s*DEX_(\w+)',(root/'data/pokedex_order.asm').read_text(),re.M)
    assert roster==dex==[a for a,b in order]==[b for a,b in order] and len(roster)==208
    assert len(re.findall(r'^INCLUDE "data/baseStats/[^\"]+"',(root/'data/base_stats.asm').read_text(),re.M))==208
    assert 'NUM_POKEMON * COMPACT_MON_HEADER_SIZE' in (root/'data/base_stats.asm').read_text()
    p=(root/'data/pokedex_entries.asm').read_text().split('; string: species name')[0]
    assert len(re.findall(r'^\s*dw\s+\w+DexEntry',p,re.M))==208
    evo=(root/'data/evos_moves.asm').read_text().split('EvosMovesPointerTableEnd:')[0]
    assert [int(x) for x in re.findall(r'^\s*dw Mon(\d+)_EvosMoves',evo,re.M)]==list(range(1,209))
    assert re.findall(r'^\s*cry_header\s+(\w+)\s*,',(root/'crysaudio/cry_header_data.asm').read_text(),re.M)==roster
    names=(root/'text/monster_names.asm').read_text()
    blocks=re.findall(r'^MonsterNameBlock\d+:\n(.*?)(?=^MonsterNameBlock\d+:|\Z)',names,re.M|re.S)
    assert len(blocks)==13 and all(len(re.findall(r'^\s*db\s+".*@"',b,re.M))==16 for b in blocks)
    assert 'ASSERT PokedexOrderOverrideCount == 0' in (root/CODE).read_text()
    plan=json.loads((root/'tools/ref414c_johto_species_plan.json').read_text())
    rows=plan['johto'];assert len(rows)==100 and [x['national_dex'] for x in rows]==list(range(152,252))
    assert len({x['species'] for x in rows})==len({x['identity'] for x in rows})==100
    new=[x for x in rows if x['status']=='proposed_unregistered']; old=[x for x in rows if x['status']=='existing']
    assert len(new)==65 and len(old)==35
    assert [x['identity'] for x in new]==list(range(209,250))+list(range(257,281))
    for x in old:assert roster[x['identity']-1]==x['species'] and x['dense_ordinal']==x['identity']
    for x in new:assert x['species'] not in roster and x['dense_ordinal']==x['identity']-(7 if x['identity']>=256 else 0)
    for p in root.rglob('*.asm'):
        if p in (root/CODE, root/"engine/species_dex_414h.asm", root/"engine/species_native_catalog_414k.asm", root/"engine/species_national_dex_414s.asm"):continue # 414K calls dense-ordinal helper only inside BATTLE_TEST_BUILD preview
        s='\n'.join(x.split(';',1)[0] for x in p.read_text().splitlines())
        assert not re.search(r'\b(?:'+ '|'.join((TO,BACK,BIT,LOC))+r')\b',s),p
    assert (root/'main.asm').read_text().count('INCLUDE "'+CODE+'"')==1
    return counts

if __name__=='__main__':
    counts=audit()
    for k,v in counts.items():print(f'PASS {k}: {v}')
    print(f'PASS {sum(counts.values())} total source-model cases; 100 planned Johto identities')
