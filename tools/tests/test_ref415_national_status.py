"""415V: registered 16-bit list status using the real legacy/extra bit ops.
The gate is injected only by the older source-model fixture, not in ROM.
"""
import random
from test_ref415_national_rows import setup
from test_ref414_dex_metadata_live import OWN, SEEN, EXTRA, IE, SVBK, IDENT


def fixture(mode, seen=(), owned=()):
    cpu, mem, rows = setup(mode)
    cpu.vals['SPECIES_DEX_LEGACY_BYTES_414H * 8'] = 208
    mem.update(dict.fromkeys(range(OWN, SEEN+26), 0))
    mem.update(dict.fromkeys(range(EXTRA, EXTRA+74), 0))
    mem.update({IE: 0x1f, SVBK: 0xf9, IDENT: 77})
    for field, species in enumerate((owned, seen)):
        for identity in species:
            ordinal = identity - (7 if identity >= 256 else 0)
            base, index = ((OWN, SEEN)[field], ordinal-1) if ordinal <= 208 else (EXTRA+37*field, ordinal-209)
            mem[base+index//8] |= 1 << (index%8)
    return cpu, mem, rows


def check(cpu, mem, entry, **kw):
    trace=[]
    out=cpu.run(entry, extra_mem=mem, write_trace=trace, max_steps=100000, **kw)
    # Only the original banked extension may temporarily change IE/SVBK.
    assert all(addr in (IE, SVBK) for addr, _ in trace)
    assert all(out[4][addr] == value for addr, value in mem.items())
    assert trace == [(IE,0),(SVBK,3),(SVBK,mem[SVBK]),(IE,mem[IE])]*(len(trace)//4)
    return out, trace


def test_every_registered_row_status_and_low_byte_alias():
    for mode in ('closed','samples','all'):
        _, _, rows=setup(mode)
        seen={s for s in rows if s%3==0} | {257}
        owned={s for s in rows if s%5==0} | {1,258}
        cpu,mem,rows=fixture(mode,seen,owned)
        for n,s in enumerate(rows,1):
            out,trace=check(cpu,mem,'RegisteredNationalDexRowStatus415V',de=n)
            assert (out[0],out[1],out[3]) == (s,(s in seen)+2*(s in owned),False)
            assert len(trace)==(8 if s>208 else 0)
        for n in (0,len(rows)+1,274,65535):
            out,trace=check(cpu,mem,'RegisteredNationalDexRowStatus415V',de=n)
            assert (out[0],out[1],out[3],trace)==(0,0,True,[])


def test_maximum_seen_ignores_owned_and_unregistered_bits():
    for mode in ('closed','samples','all'):
        _,_,rows=setup(mode)
        rng=random.Random(415)
        subsets=[[],[rows[0]],[rows[-1]],rows,rng.sample(rows,20)]
        if len(rows)>256: subsets += [[rows[254]],[rows[255]],[rows[256]]]
        for subset in subsets:
            # Force bits for *unregistered* identities in the two closed modes.
            seen=set(subset)|({257,258,280,249}-set(rows))
            cpu,mem,rows=fixture(mode,seen,{rows[-1]})
            out,_=check(cpu,mem,'HighestRegisteredNationalSeen415V')
            assert (out[0],out[3])==(max((i for i,s in enumerate(rows,1) if s in subset),default=0),False)
            assert out[5].count('NextRegisteredNationalSpecies415P')==len(rows)+1
            assert out[5].count('TestRegisteredDexField415V')==len(rows)


def test_selected_status_validates_viewport_and_preserves_state():
    cpu,mem,rows=fixture('all',set(range(1,250)) | set(range(257,281)), {257})
    for n in (1,208,249,255,256,257,273):
        for offset in (0,min(6,n-1)):
            out,_=check(cpu,mem,'RegisteredNationalDexSelectedStatus415V',hl=273,de=n-offset-1,b=offset)
            s=rows[n-1]
            assert (out[0],out[1],out[3])==(s,1+2*(s==257),False)
    for maximum,scroll,row in ((0,0,0),(273,273,0),(273,65535,1),(273,0,7),(274,0,0)):
        out,trace=check(cpu,mem,'RegisteredNationalDexSelectedStatus415V',hl=maximum,de=scroll,b=row)
        assert (out[0],out[1],out[3],trace)==(0,0,True,[])
    cpu,mem,_=fixture('closed', {257}, {258})
    out,trace=check(cpu,mem,'RegisteredNationalDexSelectedStatus415V',hl=210,de=0,b=0)
    assert (out[0],out[1],out[3],trace)==(0,0,True,[])
