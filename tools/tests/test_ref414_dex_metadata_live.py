"""414H executes source instructions with synthetic ROM/WRAM anchors.
Does not emulate CGB bank hardware, interrupt timing, RGBDS or actual ROM.
"""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from ref414_species_metadata_audit import MetadataCPU, CODE, ANCHORS

OWN=0xd2fa
SEEN=0xd314
EXTRA=0xd000
IE=0xffff
SVBK=0xff70
IDENT=0xc080
PREV=0xc081
CAND=0xc200
OPS=(0,1,2)


def make_cpu():
    source=(ROOT/CODE).read_text()+'\n'+(ROOT/'engine/species_dex_414h.asm').read_text()
    cpu=MetadataCPU(ROOT,source)
    cpu.vals.update(FLAG_RESET=0,FLAG_SET=1,FLAG_TEST=2,
        SPECIES_DEX_LEGACY_BYTES_414H=26,SPECIES_DEX_EXTRA_BYTES_414H=37,
        **{'SPECIES_DEX_EXTRA_BYTES_414H * 2':74,
        'HIGH(wPokedexOwned)':OWN>>8,'LOW(wPokedexOwned)':OWN&255,
        'HIGH(wPokedexSeen)':SEEN>>8,'LOW(wPokedexSeen)':SEEN&255,
        'wPokedexOwned':OWN,'wPokedexSeen':SEEN,'wd11e':IDENT,'wUnusedD153':PREV,
        'wSpeciesDexExtraOwned414H':EXTRA,'wSpeciesDexExtraSeen414H':EXTRA+37,'rIE':IE,'rSVBK':SVBK})
    return cpu


def mem(base,n,value):return dict.fromkeys(range(base,base+n),value)


def test_native_registered_dex_bounds_and_bit_operations():
    cpu=make_cpu()
    for identity in list(range(512))+[0xffff,0x201]:
        for base in (OWN,SEEN,OWN+1,SEEN-1):
            for op in OPS+(3,):
                initial=mem(OWN-2,56,0xa5)
                trace=[]
                _,_,_,bad,out,_,(_,result)=cpu.run('RegisteredSpeciesDexAction414H',hl=identity,de=base,b=op,extra_mem=initial,write_trace=trace)
                valid=1<=identity<=208 and base in (OWN,SEEN) and op in OPS
                assert bad== (not valid)
                if not valid:
                    assert not trace and result==0
                    continue
                addr=base+(identity-1)//8;mask=1<<((identity-1)%8)
                old=initial[addr]; expected=(old&~mask if op==0 else old|mask if op==1 else old)
                assert trace==([] if op==2 else [(addr,expected)])
                assert out[addr]==expected and result==expected&mask


def test_candidate_full_capacity_no_alias():
    cpu=make_cpu()
    initial=mem(CAND-1,65,0)
    for ordinal in range(1,499):
        identity=ordinal+(7 if ordinal>=250 else 0)
        trace=[]
        _,_,_,bad,out,_,(_,result)=cpu.run('CandidateSpeciesDexAction414H',hl=identity,de=CAND,b=1,extra_mem=initial,write_trace=trace)
        addr=CAND+(ordinal-1)//8;mask=1<<((ordinal-1)%8)
        assert not bad and result==mask and trace==[(addr,mask)]
        assert out[CAND-1]==out[CAND+63]==0
    for identity in (0,250,255,256,506,512,65535):
        trace=[]
        assert cpu.run('CandidateSpeciesDexAction414H',hl=identity,de=CAND,b=1,extra_mem=initial,write_trace=trace)[3]
        assert not trace
    for identity in (1,257):
        assert cpu.run('CandidateSpeciesDexAction414H',hl=identity,de=CAND,b=1,extra_mem=initial)[0]==CAND+(0 if identity==1 else 31)


def test_extra_workspace_and_interrupt_register_restore():
    cpu=make_cpu();initial=mem(EXTRA-1,76,0)|{IE:0x1f,SVBK:0xf9}
    for ordinal in range(209,499):
        identity=ordinal+(7 if ordinal>=250 else 0)
        for field in (0,1):
            for op in OPS:
                addr=EXTRA+field*37+(ordinal-209)//8;mask=1<<((ordinal-209)%8)
                m=initial|{addr:0xff if op==0 else 0}
                trace=[]
                _,_,_,bad,out,_,(_,result)=cpu.run('CandidateExtraSpeciesDexAction414H',hl=identity,b=field,c=op,extra_mem=m,write_trace=trace)
                assert not bad and out[IE]==initial[IE] and out[SVBK]==initial[SVBK]
                expected=0xff&~mask if op==0 else mask if op==1 else 0
                assert trace==[(IE,0),(SVBK,3)]+([] if op==2 else [(addr,expected)])+[(SVBK,initial[SVBK]),(IE,initial[IE])]
                assert result==expected&mask
    for identity,field,op in [(208,0,1),(0,0,1),(250,0,1),(256,1,1),(0x1fa,0,1),(209,2,1),(209,0,3)]:
        trace=[];assert cpu.run('CandidateExtraSpeciesDexAction414H',hl=identity,b=field,c=op,extra_mem=initial,write_trace=trace)[3];assert not trace
    trace=[];initial=mem(EXTRA-1,76,0xa5)|{IE:3,SVBK:1}
    out=cpu.run('ClearSpeciesDexExtension414H',extra_mem=initial,write_trace=trace)[4]
    assert trace==[(IE,0),(SVBK,3)]+[(EXTRA+i,0) for i in range(74)]+[(SVBK,1),(IE,3)]
    assert out[EXTRA-1]==out[EXTRA+74]==0xa5


def test_metadata_bridge_full_identity_and_result_registers():
    cpu=make_cpu()
    entries=['SpeciesBaseLocation414H','SpeciesNameLocation414H','SpeciesEntryLocation414H','SpeciesEvoLocation414H','SpeciesCryLocation414H']
    for i,entry in enumerate(entries):
        for identity in list(range(512))+[65535]:
            hl,de,_,bad,*_=cpu.run(entry,de=identity)
            if 1<=identity<=208:
                _,bank,addr,stride=ANCHORS[i]
                off=identity-1
                assert (hl,de,bad)==(addr+stride*(off//16 if i==1 else off),((off%16 if i==1 else 0)<<8)|bank,False)
            else:assert (hl,de,bad)==(0,0,True)


def test_live_acquisition_and_preview_preserves_ownership():
    cpu=make_cpu()
    for identity in (1,8,9,208,0,209,255):
        for owned in (0,255):
            m=mem(OWN,52,0)|{IDENT:identity,PREV:0}
            if 1<=identity<=208:m[OWN+(identity-1)//8]=owned
            trace=[];result=cpu.run('LegacyDexAcquire414H',extra_mem=m,write_trace=trace)
            out=result[4]
            if 1<=identity<=208:
                offset=(identity-1)//8;mask=1<<((identity-1)%8)
                assert out[PREV]==owned&mask and out[OWN+offset]&mask and out[SEEN+offset]&mask
            else:assert not trace and result[3]
    preview=(ROOT/'engine/predefs17.asm').read_text()
    assert preview.index('callba LegacyDexOwnedTest414H')<preview.index('push af ; remember')<preview.index('callba LegacyDexOwnedSet414H')<preview.index('predef ShowPokedexData')<preview.index('pop af')<preview.index('jr nz,.alreadyOwned')<preview.index('callba LegacyDexOwnedReset414H')


def test_live_hooks_and_banked_critical_regions():
    source=(ROOT/'engine/species_dex_414h.asm').read_text()
    windows=re.findall(r'ld a,3\n    ld \[rSVBK\],a\n(.*?)    ld \[rSVBK\],a',source,re.S)
    assert len(windows)==2
    for w in windows:assert not re.search(r'^\s*(?:push|pop|call\w*|ret\w*|rst|ei|di)\b',w,re.M)
    assert 'SECTION "Species Dex Extension 414H", WRAMX[$d000], BANK[3]' in (ROOT/'wram.asm').read_text()
    for rel,fn in [('engine/init_player_data.asm','ResetSpeciesAndCurrentBox414H'),('engine/save.asm','LoadDayCareAndResetDex414H'),('engine/compact_mon_header.asm','SpeciesBaseLocation414H'),('engine/monster_name_lookup.asm','SpeciesNameLocation414H'),('engine/menu/pokedex.asm','SpeciesEntryLocation414H'),('engine/menu/pokedex_info.asm','SpeciesEntryLocation414H'),('engine/evos_moves.asm','SpeciesEvoLocation414H'),('engine/evolution_stone_ui.asm','SpeciesEvoLocation414H')]:
        assert 'callba '+fn in (ROOT/rel).read_text(),rel
    for p in ROOT.rglob('*.asm'):
        if p==ROOT/'engine/species_dex_414h.asm':continue
        src='\n'.join(l.split(';',1)[0] for l in p.read_text().splitlines())
        found=re.findall(r'\bCandidateExtraSpeciesDexAction414H\b',src)
        if p==ROOT/'engine/species_party_admission_414r.asm':
            assert len(found)==1 and 'jp CandidateExtraSpeciesDexAction414H' in src.split('MarkOriginalEnemySeen414R::',1)[1]
        elif p==ROOT/'engine/species_capture_415e.asm':
            assert len(found)==1
            acquire=src.split('.acquired\n',1)[1].split('.legacy\n',1)[0]
            assert 'ld h,1\n    push hl\n    ld b,0\n    ld c,FLAG_TEST\n    call CandidateExtraSpeciesDexAction414H' in acquire
            assert 'pop hl\n    push af \n    call MarkCandidateOwnedSeen415T' in acquire
            assert acquire.index('ld c,FLAG_TEST')<acquire.index('call MarkCandidateOwnedSeen415T')
            assert src.index('call PublishPreparedStagedParty415E')<src.index('call CandidateExtraSpeciesDexAction414H')
            assert src.index('call PublishPreparedStagedBox415E')<src.index('call CandidateExtraSpeciesDexAction414H')
        elif p==ROOT/'engine/species_evolution_415i.asm':
            assert len(found)==0
            publish=src.split('.publish\n',2)[-1].split('.badBoth\n',1)[0]
            assert 'ld [hl],a\n    ld l,a\n    ld h,1' in publish
            assert 'call MarkCandidateOwnedSeen415T' in publish
        else:assert not found,p
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()
