"""Execute the 414B isolated record/party-shift source instructions.
Not RGBDS, not full-game emulation; native removal is stubbed in wrapper tests.
"""
from pathlib import Path
from collections import Counter
import binascii
import random
import re
from ref414_species_identity_audit import symbols
ROOT = Path(__file__).resolve().parents[1]
RECORD = 'engine/species_storage_414b.asm'
CODEC = 'engine/species_identity_414a.asm'
CRC = 'ComputeSpeciesRecordCRC414B'
VALID = 'ValidateCandidateSpeciesRecord414B'
MATCH = 'MatchCandidateSpeciesRecordRoster414B'
READ = 'ReadCandidateSpeciesRecordSlot414B'
WRAP = 'RemovePokemonWithPartySidecar414B'
RECORD_PTR, ROSTER_PTR = 0x1000, 0x2000
FLAG_PTR, REMOVE_PTR, WHICH_PTR = 0xc000, 0xc010, 0xc011

class CPU:
    def __init__(self, root):
        self.vals = symbols(root)
        self.vals.update(PARTY_LENGTH=6, MONS_PER_BOX=20, SPECIES_RECORD_SLOTS=20,
                         SPECIES_RECORD_PAYLOAD=42, SPECIES_RECORD_DAYCARE=14,
                         wExtendedPartyMoveFlags=FLAG_PTR, wRemoveMonFromBox=REMOVE_PTR,
                         wWhichPokemon=WHICH_PTR)
        pc = (root/'engine/battle/extended_pc_flags.asm').read_text()
        shift = pc[pc.index('ExtendedPCRemovePartyFlag::'):pc.index('; Called after Box removal')]
        src = (root/CODEC).read_text()+'\n'+(root/RECORD).read_text()+'\n'+shift
        self.code, self.labels = [], {}
        scope = ''
        for line in src.splitlines():
            line = line.split(';')[0].strip()
            if not line or line.startswith('ASSERT '): continue
            if line.endswith('::'):
                scope = line[:-2]; self.labels[scope] = len(self.code); continue
            if line.startswith('.') and re.fullmatch(r'\.\w+', line):
                self.labels[scope+line] = len(self.code); continue
            op, *args = line.split(None, 1)
            self.code.append((scope,op,[v.strip() for v in args[0].split(',')] if args else []))

    def run(self, entry, *, a=0, b=0, c=0, hl=RECORD_PTR, de=ROSTER_PTR, record=b'', roster=b'', flags=b'', removal=0, which=0, extra_mem=None, max_steps=10000, write_trace=None, sram_bank_reg=None):
        r = dict(a=a,b=b,c=c,d=de>>8,e=de&255,h=hl>>8,l=hl&255)
        mem = dict(enumerate(record,RECORD_PTR)) | dict(enumerate(roster,ROSTER_PTR)) | dict(enumerate(flags,FLAG_PTR))
        mem.update({REMOVE_PTR:removal, WHICH_PTR:which})
        if extra_mem is not None: mem.update(extra_mem)
        stack, calls = [], []
        z=carry=False
        # Optional physical SRAM banking for PC source-model tests. Default
        # remains flat memory for every historical codec test. A physical key
        # above 64K represents one SRAM bank; CPU addresses never exceed 64K.
        def physical(addr):
            if sram_bank_reg is not None and 0xa000 <= addr < 0xc000:
                return 0x10000 + mem[sram_bank_reg]*0x2000 + addr-0xa000
            return addr
        def get(v):
            if v in r: return r[v]
            if v in ('hl','bc','de'): return r[v[0]]*256+r[v[1]]
            if v=='af': return r['a']*256+(128 if z else 0)+(16 if carry else 0)
            if v.startswith('['):
                p=v[1:-1]; addr=get('hl' if p=='hli' else p); out=mem[physical(addr)]
                if p=='hli': put('hl',(addr+1)&65535)
                return out
            if v in self.vals: return self.vals[v]
            if v.startswith('$'): return int(v[1:],16)
            if v.startswith('-') and v[1:] in self.vals: return -self.vals[v[1:]]
            if '+' in v or '-' in v:
                m=re.fullmatch(r'(.+?)\s*([+-])\s*(\d+)',v)
                if m: return get(m[1].strip())+(1 if m[2]=='+' else -1)*int(m[3])
            return int(v)
        def put(v,n):
            nonlocal z,carry
            if v in r: r[v]=n&255
            elif v in ('hl','bc','de'): r[v[0]],r[v[1]]=(n>>8)&255,n&255
            elif v=='af': r['a']=n>>8;z=bool(n&128);carry=bool(n&16)
            elif v.startswith('['):
                p=v[1:-1];addr=physical(get('hl' if p=='hli' else p));mem[addr]=n&255
                if write_trace is not None: write_trace.append((addr,n&255))
                if p=='hli': put('hl',(addr+1)&65535)
            else: raise AssertionError(v)
        def cond(v): return {None:True,'z':z,'nz':not z,'c':carry,'nc':not carry}[v]
        pc=self.labels[entry]
        for _ in range(max_steps):
            scope,op,x=self.code[pc];pc+=1
            if op=='ld': put(x[0],get(x[1]))
            elif op in ('inc','dec'):
                v=(get(x[0])+(1 if op=='inc' else -1)) & (65535 if x[0] in ('hl','de','bc') else 255)
                put(x[0],v)
                if x[0] not in ('hl','de','bc'): z=v==0
            elif op in ('and','or','xor'):
                v=get(x[0]);r['a']={'and':r['a']&v,'or':r['a']|v,'xor':r['a']^v}[op];z=r['a']==0;carry=False
            elif op=='cp': v=get(x[0]);z=r['a']==v;carry=r['a']<v
            elif op=='bit': z=not (get(x[1])&(1<<get(x[0])))
            elif op=='set': put(x[1],get(x[1])|(1<<get(x[0])))
            elif op=='res': put(x[1],get(x[1])&~(1<<get(x[0])))
            elif op=='scf': carry=True
            elif op=='cpl': r['a']^=255
            elif op in ('sla','rl'):
                old=get(x[0]);v=((old<<1)|(int(carry) if op=='rl' else 0))&255;carry=bool(old&128);put(x[0],v);z=v==0
            elif op in ('srl','rr'):
                old=get(x[0]);v=(old>>1)|((int(carry)<<7) if op=='rr' else 0);carry=bool(old&1);put(x[0],v);z=v==0
            elif op=='swap':
                old=get(x[0]);v=((old<<4)|(old>>4))&255;put(x[0],v);z=v==0;carry=False
            elif op in ('sub','sbc'):
                v=get(x[-1])+(int(carry) if op=='sbc' else 0);carry=r['a']<v;r['a']=(r['a']-v)&255;z=r['a']==0
            elif op=='add':
                if len(x)==1: x=['a',x[0]]  # RGBDS implicit accumulator syntax
                v=get(x[0])+get(x[1])
                if x[0]=='a':
                    carry=v>255;put('a',v&255);z=r['a']==0
                else:
                    carry=v>65535;put(x[0],v&65535)
            elif op=='push': stack.append(get(x[0]))
            elif op=='pop': put(x[0],stack.pop())
            elif op in ('jr','jp','call','callba'):
                if not cond(x[0] if len(x)==2 else None): continue
                target=x[-1];target=scope+target if target.startswith('.') else target
                if target=='ExtendedPCRemoveBoxFlag':
                    calls.append(target); r.update(a=0x52,b=0,c=0,d=0x55,e=0x66,h=0x77,l=0x88);z=False;carry=True;continue
                if target=='_RemovePokemon':
                    # Native body is not emulated: model its unchanged return ABI.
                    calls.append(target); r.update(a=0x51,b=0,c=0,d=0x77,e=0x88,h=0x66,l=0x55);z=True;carry=False;continue
                if op in ('call','callba'):
                    stack.append(pc);calls.append(target)
                pc=self.labels[target]
            elif op=='ret':
                if not cond(x[0] if x else None): continue
                if stack: pc=stack.pop()
                else: return get('hl'),get('de'),r['c'],carry,mem,calls,(z,r['a'])
            else: raise AssertionError((op,x))
        raise AssertionError('no termination')


def pack(domain,pairs):
    payload=bytes([domain,len(pairs)])+bytes(v for p in pairs for v in p)+bytes(2*(20-len(pairs)))
    return seal(payload)
def seal(payload): return payload+binascii.crc_hqx(payload,0xffff).to_bytes(2,'little')

def audit(root=ROOT):
    cpu=CPU(root); counts=Counter(); rng=random.Random(414)
    def run(entry,**kw):
        counts[entry]+=1;return cpu.run(entry,**kw)
    for domain in range(15):
        capacity=6 if domain==0 else 1 if domain==14 else 20
        for size in range(capacity+1):
            pairs=[(rng.randrange(1,250),rng.randrange(32)) for _ in range(size)]
            if size>=2: pairs[:2]=[(1,0x0b),(1,0x1b)] # same low byte, distinct identities
            record=pack(domain,pairs)
            h,d,_,_,_,_,_=run(CRC,record=record)
            assert h==RECORD_PTR+42 and d==int.from_bytes(record[-2:],'little')
            h,_,_,bad,*_=run(VALID,a=domain,record=record);assert h==RECORD_PTR and not bad
            roster=bytes([size]+[p[0] for p in pairs]+[255])
            if domain!=14:
                assert not run(MATCH,a=domain,record=record,roster=roster)[3]
                for pos in range(len(roster)):
                    bad_roster=bytearray(roster);bad_roster[pos]^=1
                    assert run(MATCH,a=domain,record=record,roster=bad_roster)[3]
            for i in range(size+1):
                h,_,c,bad,*_=run(READ,a=domain,c=i,record=record)
                if i==size: assert bad and h==0
                else: assert not bad and h==pairs[i][0]+(256 if pairs[i][1]&16 else 0) and c==pairs[i][1]
    # Exhaustive single-bit corruption on representative records, including CRC.
    for domain,pairs in [(0,[(1,0),(1,16),(249,31)]),(1,[(249,31)]*20),(14,[(7,16)])]:
        record=pack(domain,pairs)
        for bit in range(44*8):
            damaged=bytearray(record);damaged[bit//8]^=1<<(bit%8)
            assert run(VALID,a=domain,record=damaged)[3]
        assert run(VALID,a=(domain+1)%15,record=record)[3]
    # Invalid structure even with recomputed CRC.
    for low in (0,250,251,252,253,254,255):
        assert run(VALID,a=0,record=pack(0,[(low,16)]))[3]
    for flag in range(32,256):
        assert run(VALID,a=0,record=pack(0,[(1,flag)]))[3]
    for domain,size in [(0,7),(14,2),(1,21)]:
        payload=bytearray(pack(domain,[])[:-2]);payload[1]=size
        assert run(VALID,a=domain,record=seal(payload))[3]
    payload=bytearray(pack(0,[])[:-2]);payload[-1]=1
    assert run(VALID,a=0,record=seal(payload))[3]
    # Wrapper runs the real shift ASM, with native party removal stubbed.
    for idx in range(6):
        for flagset in (bytes(range(6)),bytes([16,1,18,3,20,31]),bytes([15]*6)):
            for box in (0,1):
                h,d,_,bad,mem,calls,ret=run(WRAP,which=idx,removal=box,flags=flagset)
                expected=flagset if box else flagset[:idx]+flagset[idx+1:]+b'\0'
                assert bytes(mem[FLAG_PTR+i] for i in range(6))==expected
                assert calls.count('_RemovePokemon')==1 and calls.count('ExtendedPCRemovePartyFlag')==(0 if box else 1)
                assert calls.count('ExtendedPCRemoveBoxFlag')==bool(box)
                assert (h,d,bad,ret)==(0x6655,0x7788,False,(True,0x51))
    assert 'jpab RemovePokemonWithPartySidecar414B' in (root/'home.asm').read_text()
    assert 'callba ExtendedPCRemovePartyFlag' not in (root/'engine/menu/bills_pc.asm').read_text()
    assert 'callba ExtendedPCRemoveBoxFlag' not in (root/'engine/menu/bills_pc.asm').read_text()
    assert 'call ExtendedPCRemoveBoxFlag' in (root/RECORD).read_text()
    # Only explicitly audited native/storage/save bridges may use reserved records.
    sram=(root/'sram.asm').read_text()
    assert len(re.findall(r'^sSpecies\w+Record414B:: ds SPECIES_RECORD_BYTES$',sram,re.M))==15
    assert sram.count('sSpeciesIdentityHeader414B:: ds SPECIES_RECORD_HEADER_BYTES')==1
    for p in root.rglob('*.asm'):
        if p in (root/RECORD,root/'sram.asm',root/'engine/species_native_414d.asm',root/'engine/species_party_save_414e.asm',root/'engine/species_party_save_hooks_414e.asm',root/'engine/species_box_save_414f.asm',root/'engine/species_daycare_save_414g.asm',root/'engine/species_high_snapshot_414m.asm'): continue
        s='\n'.join(line.split(';')[0] for line in p.read_text().splitlines())
        if p == root/'engine/species_party_persistence_415a.asm':
            # Only the existing party header/record, not a box/daycare record
            # or a direct legacy storage decoder, may be accessed by 415A.
            assert s.count('sSpeciesIdentityHeader414B') == 9
            assert s.count('sSpeciesPartyRecord414B') == 5
            assert 'call ValidateHighSpeciesSnapshot414M' in s
            assert 'jp SealHighSpeciesSnapshot414M' in s
            s = re.sub(r'\bsSpecies(?:IdentityHeader|PartyRecord)414B\b','',s)
        if p == root/'engine/species_box_persistence_415b.asm':
            assert s.count('sSpeciesCurrentBoxRecord414B') == 3
            assert 'call BuildHighSpeciesSnapshot414M' in s
            assert 'call MatchHighSpeciesSnapshot414M' in s
            assert 'jp SealHighSpeciesSnapshot414M' in s
            s = s.replace('sSpeciesCurrentBoxRecord414B','')
        if p == root/'engine/species_daycare_415k.asm':
            assert s.count('sSpeciesDayCareRecord414B') == 3
            assert 'call ValidateHighSpeciesSnapshot414M' in s
            assert 'call BuildHighSpeciesSnapshot414M' in s
            assert 'jp SealHighSpeciesSnapshot414M' in s
            s=s.replace('sSpeciesDayCareRecord414B','')
        assert not re.search(r'\b(?:'+ '|'.join((CRC,VALID,MATCH,READ))+r'|sSpecies\w+414B)\b',s),p
    return counts
if __name__=='__main__':
    for name,n in audit().items(): print(f'PASS {name}: {n}')
