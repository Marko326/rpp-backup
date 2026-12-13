"""REF-414D: native record building / matching / party reads, source model.
Not hardware emulation, not an SRAM transaction or ROM build.
"""
from pathlib import Path
from collections import Counter
import random
import re
from ref414_species_storage_audit import CPU, pack, RECORD_PTR, ROSTER_PTR, FLAG_PTR, VALID
ROOT = Path(__file__).resolve().parents[1]
CODE = 'engine/species_native_414d.asm'
MATCH = 'MatchNativeSpeciesRecord414D'
BUILD = 'BuildNativeSpeciesRecord414D'
READ = 'ReadNativeSpeciesRecordSlot414D'
DAY_BUILD = 'BuildNativeDayCareRecord414D'
DAY_MATCH = 'MatchNativeDayCareRecord414D'
PARTY = 'ReadLivePartySpecies414D'
SIDECAR_PTR = 0x4000
PARTY_PTR = 0xd100

class NativeCPU(CPU):
    def __init__(self, root=ROOT, source=None):
        super().__init__(root)
        self.vals.update({'wPartyMons - wPartyCount':8, 'wBoxMons - wNumInBox':22,
                          'wPartyMon2 - wPartyMon1':44, 'wBoxMon2 - wBoxMon1':33,
                          'wPartyCount':PARTY_PTR, 'wPartySpecies':PARTY_PTR+1,
                          'wPartyMons':PARTY_PTR+8})
        scope=''
        for line in (source if source is not None else (root/CODE).read_text()).splitlines():
            line=line.split(';',1)[0].strip()
            if not line or line.startswith('ASSERT '): continue
            if line.endswith('::'):
                scope=line[:-2]; self.labels[scope]=len(self.code); continue
            if re.fullmatch(r'\.\w+',line):
                self.labels[scope+line]=len(self.code); continue
            op,*args=line.split(None,1)
            self.code.append((scope,op,[x.strip() for x in args[0].split(',')] if args else []))

def roster(domain, pairs):
    cap,stride=(6,44) if domain==0 else (20,33)
    out=bytearray([0xa5]*(cap+2+cap*stride))
    out[0]=len(pairs)
    for i,(low,_) in enumerate(pairs):
        out[1+i]=low; out[cap+2+i*stride]=low
    out[1+len(pairs)]=255
    return out

def memory(addr, data): return dict(enumerate(data,addr))
def output(result): return bytes(result[4][RECORD_PTR+i] for i in range(44))

def audit(root=ROOT):
    cpu=NativeCPU(root); counts=Counter(); rng=random.Random(41404)
    def run(entry,**kw):
        counts[entry]+=1; return cpu.run(entry,**kw)
    blank=bytes([0xa5]*44)
    for domain in range(14):
        cap,stride=(6,44) if domain==0 else (20,33)
        for n in sorted({0,1,2,cap//2,cap-1,cap}):
            pairs=[(rng.randrange(1,250),rng.randrange(32)) for _ in range(n)]
            if n>=2: pairs[:2]=[(1,0x0b),(1,0x1b)]
            native=roster(domain,pairs); flags=memory(SIDECAR_PTR,bytes(f for _,f in pairs))
            result=run(BUILD,a=domain,b=SIDECAR_PTR>>8,c=SIDECAR_PTR&255,record=blank,roster=native,extra_mem=flags)
            assert not result[3] and result[0]==RECORD_PTR and output(result)==pack(domain,pairs)
            assert not run(MATCH,a=domain,record=output(result),roster=native)[3]
            for i in range(n+1):
                h,_,c,bad,*_=run(READ,a=domain,c=i,record=output(result),roster=native)
                if i==n: assert (h,c,bad)==(0,0,True)
                else: assert (h,c,bad)==(pairs[i][0]+(256 if pairs[i][1]&16 else 0),pairs[i][1],False)
            # Each active struct byte must agree, even though the roster and CRC agree.
            for i in range(n):
                wrong=bytearray(native); wrong[cap+2+i*stride]^=1
                assert run(MATCH,a=domain,record=output(result),roster=wrong)[3]
                assert run(READ,a=domain,c=i,record=output(result),roster=wrong)[:1]==(0,)
                bad=run(BUILD,a=domain,b=SIDECAR_PTR>>8,c=SIDECAR_PTR&255,record=blank,roster=wrong,extra_mem=flags)
                assert bad[3] and output(bad)[0]==255
            wrong=bytearray(native); wrong[1+n]=0
            assert run(MATCH,a=domain,record=output(result),roster=wrong)[3]
        # Bad count must not access or write any array entries.
        for n in (cap+1,255):
            result=run(BUILD,a=domain,record=blank,roster=bytes([n]))
            assert result[3] and output(result)==blank
    for domain in (14,15,255):
        result=run(BUILD,a=domain,record=blank)
        assert result[3] and output(result)==blank
    for low in (0,1,208,209,249,250,255):
        for flag in (range(256) if low in (1,249) else (0,1,15,16,31,32,128,255)):
            result=run(DAY_BUILD,a=1,c=flag,record=blank,roster=bytes([low]))
            valid=1<=low<=249 and flag<32
            assert result[3]!=valid
            if valid:
                assert output(result)==pack(14,[(low,flag)])
                assert not run(DAY_MATCH,a=1,record=output(result),roster=bytes([low]))[3]
                assert run(DAY_MATCH,a=1,record=output(result),roster=bytes([low^1]))[3]
                assert run(DAY_MATCH,a=0,record=output(result))[3]
            else: assert output(result)[0]==255
    result=run(DAY_BUILD,a=0,c=255,record=blank)
    assert output(result)==pack(14,[]) and not result[3]
    assert not run(DAY_MATCH,a=0,record=output(result))[3]
    for n in (2,255):
        result=run(DAY_BUILD,a=n,record=blank)
        assert result[3] and output(result)==blank
        assert run(DAY_MATCH,a=n,record=pack(14,[]))[3]
    # Live party reader: all slot/capacity boundaries and byte-level identities.
    for n in range(7):
        for low in (0,1,208,209,249,250,255):
            for flag in (range(256) if n==6 and low==1 else (0,1,15,16,31,32,255)):
                pairs=[(low,flag)]*n
                native=roster(0,pairs); extra=memory(PARTY_PTR,native)
                for slot in range(7):
                    h,_,c,bad,*_=run(PARTY,a=slot,flags=bytes([flag]*n),extra_mem=extra)
                    valid=slot<n and 1<=low<=249 and flag<32
                    assert (h,c,bad)==((low+(256 if flag&16 else 0),flag,False) if valid else (0,0,True))
    for n in (7,255): assert run(PARTY,a=0,extra_mem={PARTY_PTR:n})[3]
    for i in range(6):
        native=roster(0,[(1,0)]*6); native[8+i*44]=2
        assert run(PARTY,a=i,flags=bytes(6),extra_mem=memory(PARTY_PTR,native))[3]
    native=roster(0,[(1,16)]); native[2]=0
    assert run(PARTY,a=0,flags=b'\x10',extra_mem=memory(PARTY_PTR,native))[3]
    # Candidate code remains behind the existing registration boundary. No live save hook.
    labels=(MATCH,BUILD,READ,DAY_BUILD,DAY_MATCH,PARTY)
    for p in root.rglob('*.asm'):
        if p in (root/CODE,root/'engine/species_party_save_414e.asm',root/'engine/species_box_save_414f.asm',root/'engine/species_daycare_save_414g.asm',root/'engine/species_high_snapshot_414m.asm'): continue
        code='\n'.join(x.split(';',1)[0] for x in p.read_text().splitlines())
        assert not re.search(r'\b(?:'+'|'.join(labels)+r')\b',code),p
    assert (root/'main.asm').read_text().count('INCLUDE "'+CODE+'"')==1
    return counts

if __name__=='__main__':
    result=audit()
    for label,n in result.items():print(f'PASS {label}: {n}')
    print(f'PASS {sum(result.values())} source-model cases')
