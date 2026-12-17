"""Full-width compact registered rows, real ASM and canonical table.
Registration of future identities is injected only in the source model.
"""
from test_ref414_national_dex import model, reference, run
from test_ref414_battle_identity import append_source, ROOT

CODE = ROOT/'engine/species_national_rows_415p.asm'


def setup(mode):
    cpu, mem = model()
    append_source(cpu, (ROOT/'engine/species_identity_414a.asm').read_text())
    append_source(cpu, CODE.read_text())
    end = cpu.vals['IdentityToNationalDexTable414S']
    cpu.vals['HIGH(IdentityToNationalDexTable414S)'] = end >> 8
    cpu.vals['LOW(IdentityToNationalDexTable414S)'] = end & 255
    if mode == 'samples':
        # Simulate future registration of both staged samples, not all IDs.
        src=(ROOT/'engine/species_high_snapshot_414m.asm').read_text()
        append_source(cpu,'ResolveStorageSpeciesIdentity414M::'+src.split('ResolveStorageSpeciesIdentity414M::',1)[1].split('; HL=structurally',1)[0])
        cpu.vals.update({'LOW(STAGED_SNUBBULL_414J)':1,'LOW(STAGED_GRANBULL_414J)':2})
        cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['ResolveStorageSpeciesIdentity414M']
    elif mode == 'all':
        # Stress full-width boundary with all valid planned identities.
        cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
    _, by_number, _, _ = reference()
    rows=[v for v in by_number.values() if mode=='all' or v<=208 or (mode=='samples' and v in (257,258))]
    return cpu,mem,rows


def test_registered_counts_and_roundtrip():
    for mode in ('closed','samples','all'):
        cpu,mem,rows=setup(mode)
        trace=[]
        out=run(cpu,mem,'RegisteredNationalDexCount415P',write_trace=trace)
        assert (out[0],out[3])==(len(rows),False) and not trace
        # Full mapping exercised with actual canonical source table.
        for row,identity in enumerate(rows,1):
            for label,value,want in [('RegisteredNationalDexRowToSpecies415P',row,identity),('RegisteredSpeciesToNationalRow415P',identity,row)]:
                trace=[];out=run(cpu,mem,label,de=value,write_trace=trace)
                assert (out[0],out[3])==(want,False),(mode,row,identity,label,out[:4])
                assert not trace


def test_invalid_rows_and_unregistered_identity_never_alias():
    for mode in ('closed','samples','all'):
        cpu,mem,rows=setup(mode)
        for label,values in [('RegisteredNationalDexRowToSpecies415P',(0,len(rows)+1,274,512,65535)),('RegisteredSpeciesToNationalRow415P',tuple(v for v in (0,209,249,250,255,256,257,258,259,280,281,512,65535) if v not in rows))]:
            for value in values:
                trace=[];out=run(cpu,mem,label,de=value,write_trace=trace)
                assert (out[0],out[3])==(0,True),(mode,label,value,out[:4])
                assert not trace


def test_full_width_viewport_boundaries():
    cpu,mem,rows=setup('all')
    for row in (1,208,249,250,255,256,257,272,273):
        for offset in (0,min(row-1,6)):
            out=run(cpu,mem,'RegisteredNationalDexSelected415P',hl=273,de=row-offset-1,b=offset)
            assert (out[0],out[3])==(rows[row-1],False)
    for maximum,scroll,row in ((0,0,0),(273,273,0),(273,65535,1),(273,0,7),(273,270,6)):
        out=run(cpu,mem,'RegisteredNationalDexSelected415P',hl=maximum,de=scroll,b=row)
        assert (out[0],out[3])==(0,True)
    cpu,mem,_=setup('closed')
    assert run(cpu,mem,'RegisteredNationalDexSelected415P',hl=273,de=255,b=0)[3]
    assert run(cpu,mem,'RegisteredNationalDexSelected415P',hl=273,de=0,b=0)[3]
    assert run(cpu,mem,'RegisteredNationalDexSelected415P',hl=208,de=0,b=0)[0]==1


def test_full_menu_migrated_and_same_bank_include():
    main=(ROOT/'main.asm').read_text()
    assert main.count('INCLUDE "engine/species_national_rows_415p.asm"')==1
    block=main.split('SECTION "Species Identity Codec 414A", ROMX, BANK[$70]',1)[1].split('\nSECTION ',1)[0]
    assert 'engine/species_national_rows_415p.asm' in block
    menu=(ROOT/'engine/menu/pokedex.asm').read_text()
    window=(ROOT/'engine/menu/pokedex_window_415x.asm').read_text()
    assert 'callba RegisteredSpeciesToNationalRow415P' in menu
    assert 'callba NextNationalDexListCursor415Z' in window
    assert 'SECTION "National Dex Menu 415X", ROMX, BANK[$71]' in main
