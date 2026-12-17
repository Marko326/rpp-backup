"""414I source instruction tests. Synthetic memory, not linked ROM or CGB timing."""
from pathlib import Path
import binascii, sys, random, re
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_metadata_audit import MetadataCPU
from test_ref414_dex_metadata_live import OWN, SEEN, EXTRA, IE, SVBK, make_cpu as make_h_cpu
from test_ref414_party_snapshot import get
HEADER=0xb610
BITS=HEADER+4
PLAYER=0xa598
MAIN=0xa5a3
PID=0xa6a0
MAGIC=b'\xe4\x44'


def make_cpu():
    code=(ROOT/'engine/species_dex_save_414i.asm').read_text()
    code='\n'.join(x for x in code.splitlines() if not x.startswith('DEF '))
    clear=(ROOT/'engine/species_dex_414h.asm').read_text().split('ClearSpeciesDexExtension414H::',1)[1].split('ResetSpeciesAndCurrentBox414H::',1)[0]
    crc=(ROOT/'engine/species_party_save_414e.asm').read_text().split('UpdateSpeciesSnapshotCRC414E::',1)[1].split('; Bind all native',1)[0]
    cpu=MetadataCPU(ROOT,code+'\nClearSpeciesDexExtension414H::'+clear+'\nUpdateSpeciesSnapshotCRC414E::'+crc)
    cpu.vals.update({'sSpeciesDexHeader414I':HEADER,'sSpeciesDexBits414I':BITS,
        'sPlayerName':PLAYER,'sMainData':MAIN,'sMainData + (wPlayerID - wMainDataStart)':PID,
        'NAME_LENGTH':11,'SPECIES_DEX_SNAPSHOT_BYTES_414I':74,
        'SPECIES_DEX_SNAPSHOT_MAGIC0_414I':0xe4,'SPECIES_DEX_SNAPSHOT_MAGIC1_414I':0x44,
        'SPECIES_DEX_LEGACY_BYTES_414H':26,'SPECIES_DEX_LEGACY_BYTES_414H * 2':52,
        'SPECIES_DEX_EXTRA_BYTES_414H':37,'SPECIES_DEX_EXTRA_BYTES_414H * 2':74,
        'sSpeciesDexBits414I + SPECIES_DEX_EXTRA_BYTES_414H - 1':BITS+36,
        'sSpeciesDexBits414I + SPECIES_DEX_SNAPSHOT_BYTES_414I - 1':BITS+73,
        'wSpeciesDexExtraOwned414H':EXTRA,'wPokedexOwned':OWN,'wPokedexSeen':SEEN,
        'wPokedexSeenEnd - 1':SEEN+25,'rIE':IE,'rSVBK':SVBK,
        'wDexMaxSeenMon':0xc100,'wListScrollOffset':0xc101,
        'wCurrentMenuItem':0xc102,'wLastMenuItem':0xc103})
    return cpu


def mem(base,data):return dict(enumerate(data,base))
def run(cpu,label,m,**kw):return cpu.run(label,extra_mem=m,max_steps=40000,**kw)


def fixture(extra):
    return mem(EXTRA-1,b'\xa5'+extra+b'\x5a')|mem(HEADER-1,b'\x17'+bytes(78)+b'\x29')|mem(PLAYER,b'PLAYER01234')|mem(PID,b'\x45\x67')|mem(MAIN,bytes(range(52)))|{IE:0x1f,SVBK:0xf9}


def test_snapshot_round_trip_binding_and_interrupt_restore():
    cpu=make_cpu(); rng=random.Random(414)
    for extra in (bytes(74),bytes([255]*36+[3])*2,bytes([0x80]*36+[1]+[0x01]*36+[2]),bytes(rng.randrange(256) if i not in (36,73) else rng.randrange(4) for i in range(74))):
        m=fixture(extra);trace=[]
        saved=run(cpu,'CommitDexSnapshot414I',m,write_trace=trace)[4]
        crc=binascii.crc_hqx(get(m,PLAYER,11)+get(m,PID,2)+get(m,MAIN,52)+extra,0xffff)
        assert get(saved,HEADER,4)==MAGIC+crc.to_bytes(2,'little')
        assert get(saved,BITS,74)==extra
        assert trace[0]==(HEADER,0) and trace[-1]==(HEADER,0xe4)
        assert (saved[IE],saved[SVBK])==(m[IE],m[SVBK])
        assert saved[HEADER-1]==0x17 and saved[BITS+74]==0x29
        assert not run(cpu,'ValidateDexSnapshot414I',saved)[3]
        loaded=run(cpu,'LoadDexSnapshot414I',saved|mem(EXTRA,bytes([0x99]*74)))[4]
        assert get(loaded,EXTRA,74)==extra and (loaded[IE],loaded[SVBK])==(m[IE],m[SVBK])
        assert loaded[EXTRA-1]==0xa5 and loaded[EXTRA+74]==0x5a
        assert get(loaded,MAIN,52)==get(m,MAIN,52)


def test_corruption_old_save_and_padding_fail_closed():
    cpu=make_cpu();m=fixture(bytes([0x01]*74));saved=run(cpu,'CommitDexSnapshot414I',m)[4]
    for addr in (HEADER,HEADER+1,HEADER+2,HEADER+3,BITS,BITS+36,BITS+37,BITS+73,PLAYER,PLAYER+10,PID,PID+1,MAIN,MAIN+51):
        bad=saved|{addr:saved[addr]^0x80}
        assert run(cpu,'ValidateDexSnapshot414I',bad)[3]
        trace=[];loaded=run(cpu,'LoadDexSnapshot414I',bad,write_trace=trace)[4]
        assert get(loaded,EXTRA,74)==bytes(74)
        assert all(a in (IE,SVBK) or EXTRA<=a<EXTRA+74 for a,_ in trace)
    for i in (36,73):
        for val in (4,8,0x80,0xff):
            bad=m|{EXTRA+i:val,HEADER:0xe4}
            out=run(cpu,'CommitDexSnapshot414I',bad)[4]
            assert out[HEADER]==0
            assert run(cpu,'ValidateDexSnapshot414I',out)[3]
    assert get(run(cpu,'LoadDexSnapshot414I',m)[4],EXTRA,74)==bytes(74)


def test_counts_and_highest_seen():
    cpu=make_cpu();rng=random.Random(413)
    for n in (0,1,26,63):
        for values in (bytes(n),bytes([255]*n),bytes(rng.randrange(256) for _ in range(n))):
            for start in (0,208,255):
                out=run(cpu,'CountSpeciesDexBits414I',mem(0xc200,values),hl=0xc200,de=start,b=n)
                assert out[1]==start+sum(v.bit_count() for v in values)
    for v in range(209):
        data=bytearray(26)
        if v:data[(v-1)//8]=1<<((v-1)%8)
        m=mem(SEEN,data)|mem(OWN,bytes([255]*26))
        assert run(cpu,'HighestRegisteredDexSeen414I',m)[1]&255==v
        assert run(cpu,'CountRegisteredDexSeen414I',m)[1]==bool(v)
        assert run(cpu,'CountRegisteredDexOwned414I',m)[1]==208
    assert run(cpu,'CountSpeciesDexBits414I',mem(0xc200,bytes([255]*62+[3])),hl=0xc200,de=0,b=63)[1]==498


def test_cursor_empty_stale_and_valid():
    cpu=make_cpu()
    for maxseen in (0,1,6,7,8,208):
        data=bytearray(26)
        if maxseen:data[(maxseen-1)//8]=1<<((maxseen-1)%8)
        for scroll,row in ((0,0),(0,6),(1,0),(1,6),(201,6),(207,0),(249,6),(255,0),(255,255),(1,7),(0,255)):
            m=mem(SEEN,data)|{0xc100:0,0xc101:scroll,0xc102:row,0xc103:row}
            out=run(cpu,'UpdateLegacyDexCursor414I',m)[4]
            highest=max(1,maxseen)
            assert out[0xc100]==highest
            if row<7 and scroll+row+1<=highest:
                assert (out[0xc101],out[0xc102],out[0xc103])==(scroll,row,row)
            else:
                assert (out[0xc101],out[0xc102],out[0xc103])==(0,0,0)


def test_native_hook_order_and_no_stack_in_banked_window():
    s=(ROOT/'engine/species_dex_save_414i.asm').read_text()
    hooks=(ROOT/'engine/species_party_save_hooks_414e.asm').read_text()
    save=(ROOT/'engine/save.asm').read_text()
    assert 'jpba LoadPartyAndDexSnapshot414I' in hooks and 'jpba CommitPartyAndDexSnapshot414I' in hooks
    assert 'call CommitPartySnapshot415A' in s and 'call CommitDexSnapshot414I' in s
    assert 'call IsHighPartySave415A\n    ret c\n.dex' in s
    assert 'call RestorePartySnapshot415A\n    ret c\n    call LoadDexSnapshot414I' in s
    assert save.index('callba PrepareRegionAndInvalidateDex414I')<save.index('ld de, sMainData')<save.index('call SealPartySpeciesSnapshot414E')
    assert save.index('call LoadExtendedPartyFlagsFromSRAM')<save.index('ld de, wPokedexOwned')
    assert 'sSpeciesDexHeader414I:: ds 4\nsSpeciesDexBits414I:: ds SPECIES_DEX_EXTRA_BYTES_414H * 2' in (ROOT/'sram.asm').read_text()
    window=s.split('CopyDexExtensionToSRAM414I::',1)[1].split('RestoreDexCopyBanks414I::',1)[0]
    assert not re.search(r'^\s*(?:push|pop|call\w*|ret\w*|rst|ei|di)\b',window,re.M)
    menu=(ROOT/'engine/menu/pokedex.asm').read_text()
    assert 'callba PrintRegisteredDexCounts414I' in menu and 'call RefreshNationalDexMax415X' in menu
    assert 'call HighestRegisteredDexSeen414I' in s and '.maxSeenPokemonInnerLoop' not in menu
    assert s.count('lb bc, 2, 3\n\tcall PrintNumber\n\tpop de')==2
