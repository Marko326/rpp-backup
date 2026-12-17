"""416A: simulated population growth and failure injection; source model only."""
from test_ref414_prepared_transfer import make_cpu
from ref414_species_identity_audit import SourceCPU, symbols, RESOLVE
from ref414_species_metadata_audit import MetadataCPU, LOC, CODE
from test_ref415_live_national_menu import model as dex_model, run as dex_run
from test_ref415_items import model as item_model, fixture, MARK, HEADER
from test_ref415_relearn import setup, run as relearn_run, LIST
from test_ref414_battle_identity import ROOT


def test_legacy_registration_storage_and_metadata_do_not_follow_population():
    vals = symbols(ROOT)
    assert vals['SPECIES_IDENTITY_LEGACY_COUNT'] == 208
    vals['NUM_POKEMON'] = 249
    cpu = SourceCPU((ROOT/'engine/species_identity_414a.asm').read_text(), vals)
    storage = make_cpu(); storage.vals['NUM_POKEMON'] = 249
    meta = MetadataCPU(ROOT); meta.vals['NUM_POKEMON'] = 249
    for identity in range(512):
        low, flag = identity & 255, 16 if identity >= 256 else 0
        valid = 1 <= identity <= 208
        assert cpu.run(RESOLVE,a=low,c=flag)[1] == (not valid)
        assert storage.run('ResolveStorageSpeciesIdentity414M',a=low,c=flag)[3] == (not (valid or identity in (257,258)))
        for selector in range(5):
            out=meta.run(LOC,hl=identity,a=selector)
            assert out[3] == (not valid)
            if not valid: assert out[0] == 0
    broken=MetadataCPU(ROOT,(ROOT/CODE).read_text().replace('cp SPECIES_IDENTITY_LEGACY_COUNT + 1','cp NUM_POKEMON + 1'))
    broken.vals['NUM_POKEMON']=249
    assert not broken.run(LOC,hl=209,a=0)[3]


def test_dex_legacy_dispatch_stays_fixed_under_population_change():
    cpu,mem,_=dex_model('all');cpu.vals['NUM_POKEMON']=249
    for identity in (0,1,208,209,249,250,255,256,257,280,512,65535):
        assert dex_run(cpu,mem,'IsLegacyDexIdentity415X',de=identity)[3] == (1<=identity<=208)


def test_item_and_relearn_reject_future_low_without_native_rows_even_if_gates_widen():
    cpu=item_model(True)
    for label in ('ResolveStorageSpeciesIdentity414M','ResolveRegisteredSpeciesIdentity414A'):
        cpu.labels[label]=cpu.labels['DecodeCandidateSpeciesIdentity414A']
    cpu.vals['NUM_POKEMON']=249
    for low in range(209,250):
        for mask in (0,15):
            m=fixture(0,low,mask)
            m.update({0x5010+i:0 for i in range(8)})
            out=cpu.run('LoadRegisteredPartyHeader415M',extra_mem=m)
            assert out[3] and out[4][MARK]==0 and out[4][HEADER]==255
            m,_=setup(0,low,mask)
            m.update({0x5010+i:0 for i in range(8)})
            out=relearn_run(cpu,m)
            assert out[3] and out[4][MARK]==0 and out[4][LIST]==0 and out[4][LIST+1]==255
    scope='ClassifySelectedSpecies416F'
    indices=[i for i,(s,op,args) in enumerate(cpu.code) if s==scope and op=='cp' and args==['SPECIES_IDENTITY_LEGACY_COUNT + 1']]
    assert len(indices)==1
    i=indices[0];cpu.code[i]=(scope,'cp',['NUM_POKEMON + 1'])
    assert not cpu.run('LoadRegisteredPartyHeader415M',extra_mem=fixture(0,209,0))[3]
