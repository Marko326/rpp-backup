"""Source-model checks of Summary and battle EXP consumers."""
from pathlib import Path
from test_ref414_battle_identity import cpu_model, fixture, append_source, HEADER, PARTY, MARK
from test_ref414_high_snapshot import append_box_code
from test_ref414_native_runtime import make_catalog_memory
from test_ref414_national_dex import model as national_model, reference, DEST
ROOT=Path(__file__).resolve().parents[2]
IDENT, LOCATION, LOADED, ACTIVE_SLOT, ORIGINAL, STATUS, SPECIES, MARKER = range(0xc310,0xc318)

def model():
    cpu=cpu_model(); nat,data=national_model()
    append_box_code(cpu)
    high=(ROOT/'engine/species_high_snapshot.asm').read_text()
    detect=high.split('IsHighSpeciesHeader414M::',1)[1].split('; Bank 1 selected; called by actual Continue',1)[0]
    append_source(cpu,'IsHighSpeciesHeader414M::'+detect)
    cpu.vals.update({'HIGH_SNAPSHOT_MAGIC0_414M':0xe5,'HIGH_SNAPSHOT_PENDING_414M':0xe6,'HIGH_SNAPSHOT_MAGIC1_414M':0x4d,
                     'sSpeciesCurrentBoxHeader414F':0x3204,'BOX_DATA':2,'DAYCARE_DATA':3,'wDayCareInUse':0xc400})
    append_source(cpu,(ROOT/'engine/species_live_read.asm').read_text())
    cpu.vals.update({k:v for k,v in nat.vals.items() if k.endswith('Table414S') or k=='.zeroNumber'})
    cpu.vals.update({'wd11e':IDENT,'wMonDataLocation':LOCATION,'wLoadedMonSpecies':LOADED,'wPlayerMonNumber':ACTIVE_SLOT,'wBattleMonSpecies2':ORIGINAL,'wPlayerBattleStatus3':STATUS,'Transformed':3,'wPartyMon1':PARTY+8,'wPartyMon1CatchRate - wPartyMon1Species':7,'wd0b5':SPECIES,'marker_value':MARKER})
    src=(ROOT/'engine/species_metadata.asm').read_text().split('SpeciesToDenseOrdinal414C::',1)[1].split('DenseOrdinalToSpecies414C::',1)[0]
    append_source(cpu,'SpeciesToDenseOrdinal414C::'+src)
    for name in ('species_national_dex','species_party_summary'):
        src=(ROOT/f'engine/{name}.asm').read_text().split('INCLUDE ',1)[0].replace('lb bc,LEADING_ZEROES | 2,3','ld bc,$8203').replace('    db 0,0','')
        append_source(cpu,src.replace('jpba MaterializeBattleNativeHeader416S','jp HeaderFarModel_MaterializeBattleNativeHeader416S'))
    append_source(cpu,'''PrintNumber::
    ret
RegionalFormLoadLoadedMonHeader::
    ld a,77
    ld [marker],a
    scf
    ret
GetMonHeader::
    ret
RegionalFormApplySpeciesMarkerHeader::
    ld a,e
    ld [marker_value],a
    ld a,d
    ld [marker],a
    scf
    ret
FillMemory::
.loop
    ld [hli],a
    dec bc
    ld a,b
    or c
    ret z
    xor a
    jr .loop
AddNTimes::
    and a
    ret z
.loop
    add hl,bc
    dec a
    jr nz,.loop
    ret
''')
    return cpu,data

def run(cpu,m,label,**kw):
    return cpu.run(label,extra_mem=m,max_steps=50000,**kw)

def test_summary_official_display_no_native_identity_mutation():
    cpu,data=model();_,_,numbers,_=reference()
    for s in range(1,209):
        m=data|fixture(pairs=((s,0),))|{IDENT:s,LOCATION:0,LOADED:s}
        trace=[];out=run(cpu,m,'PrintSummaryNationalNumber415A',de=DEST,write_trace=trace)
        assert out[0]==DEST and out[2]==3 and not trace
        p=out[1];assert (out[4][p]<<8|out[4][p+1])==numbers[s]
    for low in (1,2):
        m=data|fixture(pairs=((low,16),))|{IDENT:low,LOCATION:0,LOADED:low}
        out=run(cpu,m,'PrintSummaryNationalNumber415A',de=DEST)
        p=out[1];assert (out[4][p]<<8|out[4][p+1])==numbers[256+low]
        out=run(cpu,m|{LOADED:3},'PrintSummaryNationalNumber415A',de=DEST)
        p=out[1];assert out[4][p]==out[4][p+1]==0

def test_summary_growth_high_and_legacy_region_dispatch():
    cpu,data=model();_,expected=make_catalog_memory()
    for low in (1,2):
        m=data|fixture(pairs=((low,16),))|{LOCATION:0,LOADED:low}
        out=run(cpu,m,'LoadSummaryExperienceHeader415A')
        assert not out[3] and bytes(out[4][HEADER+i] for i in range(28))==expected[256+low][0]
        out=run(cpu,m|{LOADED:3},'LoadSummaryExperienceHeader415A');assert out[3]
        out=run(cpu,m|{LOCATION:1},'LoadSummaryExperienceHeader415A');assert not out[3] and out[4][MARK]==77
    out=run(cpu,data|fixture()|{LOCATION:0,LOADED:1},'LoadSummaryExperienceHeader415A')
    assert not out[3] and out[4][MARK]==77

def test_original_battle_growth_not_transform_or_menu_cursor():
    cpu,data=model();_,expected=make_catalog_memory()
    for low in (1,2):
        for pages in (4,5,6,7):
            m=data|fixture(pairs=((1,0),(low,16)),slot=0,pages=pages)|{ACTIVE_SLOT:1,ORIGINAL:low,STATUS:8}
            out=run(cpu,m,'LoadBattleExperienceHeader415A')
            assert not out[3] and bytes(out[4][HEADER+i] for i in range(28))==expected[256+low][0]
            other=run(cpu,m|{ORIGINAL:3},'LoadBattleExperienceHeader415A')
            assert not other[3] and bytes(other[4][HEADER+i] for i in range(28))==expected[256+low][0]
            assert run(cpu,m|{ACTIVE_SLOT:6},'LoadBattleExperienceHeader415A')[3]
    m=data|fixture(pairs=((152,0),(2,0)),slot=1,pages=1)|{ACTIVE_SLOT:0,ORIGINAL:152,STATUS:8}
    m[PARTY+8+7]=0x7f
    out=run(cpu,m,'LoadBattleExperienceHeader415A')
    assert not out[3] and out[4][MARK]==152 and out[4][MARKER]==0x7f and out[4][SPECIES]==152
    out=run(cpu,m|{STATUS:0},'LoadBattleExperienceHeader415A')
    assert not out[3] and out[4][MARK]==12

def test_narrow_wiring_preserves_dex_code():
    assert 'callba PrintSummaryNationalNumber415A' in (ROOT/'engine/menu/status_screen.asm').read_text()
    s=(ROOT/'color/exp_bar.asm').read_text()
    assert 'callba LoadSummaryExperienceHeader415A' in s and 'callba LoadBattleExperienceHeader415A' in s
    assert 'INCLUDE "engine/species_party_summary.asm"' in (ROOT/'main.asm').read_text()


def test_original_high_battle_exp_independent_storage_and_header_gates():
    from test_ref416_battle_headers import candidate_headers
    directory,expected=candidate_headers()
    _,samples=make_catalog_memory()
    cases=0
    for storage in (False,True):
        for registered in (False,True):
            cpu,data=model()
            if storage:
                cpu.labels['ResolveStorageSpeciesIdentity414M']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
            if registered:
                cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
            for ident in expected:
                if ident<256:
                    continue
                for pages in (4,5):
                    m=data|fixture(pairs=((1,0),(ident&255,31)),slot=0,pages=pages)|directory
                    m.update({ACTIVE_SLOT:1,ORIGINAL:99,STATUS:8,HEADER:0xaa})
                    trace=[]
                    out=run(cpu,m,'LoadBattleExperienceHeader415A',write_trace=trace)
                    good=ident in samples or storage and registered
                    assert out[3]==(not good)
                    if good:
                        want=samples[ident][0] if ident in samples else expected[ident][1]
                        assert bytes(out[4][HEADER+i] for i in range(28))==want
                        assert trace==list(enumerate(want,HEADER))
                    else:
                        assert out[4][HEADER]==0xaa and not trace
                    cases+=1
    assert cases==192
