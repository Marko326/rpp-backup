"""415K: execute real Lady snapshot, transfer, and generated learnset routines.
Native copy model stubs stats math and bank I/O. High registration enabled ONLY
by redirecting the test model's resolver; production remains closed.
"""
import binascii
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ref414_species_native_audit import memory, roster
from ref414_species_storage_audit import pack, FLAG_PTR
from test_ref414_high_snapshot import make_cpu as snapshot_cpu, run as snaprun, get, DAY_HEADER
from test_ref414_daycare_transfer import make_cpu as move_cpu, fixture as move_fixture, run as moverun, reference, COUNT, MOVES, STATE, CTX, SCRATCH, DAY
from test_ref414_live_transfer import fixture, PARTY, PFLAGS, LADY, REMOVE_BOX
from test_ref415_live_write import native_model, native_fixture
from test_ref415_boundaries import model as guard_model, EXP, run as guardrun
from test_ref414_battle_identity import append_source
from test_ref414_creation import fixture as catalog_fixture
ROOT=Path(__file__).resolve().parents[2]
SAVED, RECORD, LIVE = 0x5000,0x5100,0xc030

def test_mandatory_lady_snapshot_full_binding_pending_and_registration():
    for low in (1,2):
        for flag in range(16,32):
            cpu=snapshot_cpu()
            native=bytearray(range(56)); native[0]=1|8|((flag&15)<<4);native[23]=low
            m=memory(SAVED,native)|memory(RECORD,bytes(44))|memory(DAY_HEADER,bytes(4))|{LIVE:native[0]}
            trace=[]
            out=snaprun(cpu,'BeginDayCareSave415K',m,write_trace=trace)
            assert get(out[4],DAY_HEADER,2)==b'\xe6\x4d'
            assert snaprun(cpu,'AuthorizeSavedDayCare415K',out[4])[3]
            trace=[];out=snaprun(cpu,'PublishDayCareSave415K',out[4],write_trace=trace)
            assert not out[3]
            sealed=out[4];record=pack(14,[(low,flag)])
            assert get(sealed,RECORD,44)==record
            assert get(sealed,DAY_HEADER,4)==b'\xe5\x4d'+binascii.crc_hqx(native+record,0xffff).to_bytes(2,'little')
            assert trace[-1]==(DAY_HEADER,0xe5)
            assert snaprun(cpu,'AuthorizeSavedDayCare415K',sealed)[3] # actual closed gate
            cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['ResolveStorageSpeciesIdentity414M']
            assert not snaprun(cpu,'AuthorizeSavedDayCare415K',sealed)[3]
            for addr in (SAVED,SAVED+1,SAVED+23,SAVED+55,RECORD,RECORD+3,DAY_HEADER,DAY_HEADER+1,DAY_HEADER+2):
                broken=sealed.copy();broken[addr]^=1
                assert snaprun(cpu,'AuthorizeSavedDayCare415K',broken)[3],(low,flag,addr)
            assert snaprun(cpu,'AuthorizeSavedDayCare415K',sealed|{DAY_HEADER:0})[3]
            # Low or empty native cannot accept an old high header.
            assert snaprun(cpu,'AuthorizeSavedDayCare415K',sealed|{SAVED:1})[3]
            # A new low save invalidates old high header and publishes old format.
            legacy=sealed|{LIVE:1,SAVED:1}
            begun=snaprun(cpu,'BeginDayCareSave415K',legacy)[4]
            assert begun[DAY_HEADER]==0
            restored=snaprun(cpu,'PublishDayCareSave415K',begun)[4]
            assert get(restored,DAY_HEADER,2)==b'\xe4\x43'
            assert not snaprun(cpu,'AuthorizeSavedDayCare415K',restored)[3]

def test_lady_transfer_full_five_bits_actual_native_copy():
    cpu=native_model(True)
    cpu.vals.update(wDayCareMon=LADY+23,wDayCareMonName=LADY+1,wDayCareMonOT=LADY+12)
    for flag in range(32):
        for slot in range(6):
            low=1+(slot%2); party=[(1,0)]*6;party[slot]=(low,flag)
            m=fixture(3,party=party,slot=slot,lady=None)|memory(PARTY,native_fixture(party,0))|memory(LADY,bytes(56))
            m[LADY]=6 # unrelated reserved occupancy bits survive
            out=cpu.run('MoveMonChecked414N',extra_mem=m,max_steps=30000)
            assert not out[3],(flag,slot)
            data=out[4];addr=PARTY+8+44*slot
            expected=bytearray(get(m,addr,33));expected[3]=m[addr+33]
            assert get(data,LADY+23,33)==expected
            assert data[LADY]==7|((flag&15)<<4)|((flag&16)>>1)
            assert get(data,LADY+1,11)==get(m,cpu.vals['wPartyMonNicks']+slot*11,11)
            assert get(data,LADY+12,11)==get(m,cpu.vals['wPartyMonOT']+slot*11,11)
            data[REMOVE_BOX]=0
            removed=cpu.run('_RemovePokemon',extra_mem=data,max_steps=30000)[4]
            shifted=cpu.run('ExtendedPCRemovePartyFlag',extra_mem=removed,max_steps=30000)[4]
            assert shifted[PARTY]==5
            shifted[cpu.vals['wMoveMonType']]=2
            returned=cpu.run('MoveMonChecked414N',extra_mem=shifted,max_steps=30000)
            assert not returned[3]
            r=returned[4];assert r[PARTY]==6 and r[LADY]==6 and r[PFLAGS+5]==flag
            assert get(r,PARTY+8+5*44,33)==expected
            assert get(r,cpu.vals['wPartyMonNicks']+5*11,11)==get(m,cpu.vals['wPartyMonNicks']+slot*11,11)
            assert get(r,cpu.vals['wPartyMonOT']+5*11,11)==get(m,cpu.vals['wPartyMonOT']+slot*11,11)

def learn_model():
    cpu=move_cpu()
    high=(ROOT/'engine/species_high_snapshot_414m.asm').read_text()
    prepared=high.split('SpeciesTransferStart414N::',1)[1]
    resolver=high.split('ResolveStorageSpeciesIdentity414M::',1)[1].split('; HL=structurally',1)[0]
    catalog=(ROOT/'engine/species_native_catalog_414k.asm').read_text().split('StagedSnubbullNativeRow414K::',1)[0]
    code=(ROOT/'engine/species_daycare_415k.asm').read_text().split('TryDayCareReturnMoves415K::',1)[1].split('; Both cry callers',1)[0]
    append_source(cpu,'ResolveStorageSpeciesIdentity414M::'+resolver+'\nSpeciesTransferStart414N::'+prepared+'\n'+catalog+'\nTryDayCareReturnMoves415K::'+code+'\nRegionalFormTryWriteStoredMonMoves::\n    and a\n    ret\n')
    cpu.vals.update({'STAGED_SPECIES_COUNT_414J': 2, 'LOW(STAGED_SNUBBULL_414J)':1,'LOW(STAGED_GRANBULL_414J)':2,
        'StagedSnubbullNativeRow414K':0x5000,'StagedGranbullNativeRow414K':0x5008,'BANK(StagedSnubbullNativeRow414K)':0x70,
        'EXT_MOVE_SLOT_ESCAPE':255,'wCurEnemyLVL':0xc050,'wDayCareStartLevel':0xc051,'wExtendedPartyMoveFlags':FLAG_PTR})
    return cpu

def test_native_growth_move_rows_and_full_sidecar_preservation():
    cpu=learn_model();catalog,learnsets=catalog_fixture()
    # Catalog fixture and PP table share address $5000 in the old learner
    # model. Move PP table to disjoint space and keep its deterministic rows.
    cpu.vals['Moves']=0x6000
    rows=bytes(v for i in range(1,256) for v in (0,1,2,3,4,5+i%35))
    for low in (1,2):
        for mask in range(16):
            for start,end in ((1,1),(1,13),(13,26),(19,38),(1,100),(99,100)):
                m,slot=move_fixture(16|mask,(1,2,3,4),count=4)
                m.update(memory(COUNT,roster(0,[(1,0)]*3+[(low,16|mask)])))
                m.update(memory(slot,b'\x01\x02\x03\x04'));m.update(memory(slot+21,b'\x15\x16\x17\x18'))
                m.update(catalog);m.update(memory(0x6000,rows));m.update({0xc050:end,0xc051:start,CTX:1,SCRATCH:99})
                out=moverun(cpu,'TryDayCareReturnMoves415K',m,de=slot)
                assert out[3] and out[1]==slot
                expected_moves,expected_pp,expected_mask=(1,2,3,4),(21,22,23,24),mask
                for level,move in learnsets[low-1]:
                    if start<level<=end:expected_moves,expected_pp,expected_mask=reference(expected_moves,expected_pp,expected_mask,move,True)
                r=out[4]
                assert (get(r,slot,4),get(r,slot+21,4),r[FLAG_PTR+3])==(bytes(expected_moves),bytes(expected_pp),16|expected_mask)
                assert r[CTX]==1 and r[SCRATCH]==99

def test_growth_gate_and_no_high_egg_marker():
    for auth in (False,True):
        cpu=guard_model(auth)
        cpu.vals['wExtraFlags']=0xc724
        src=(ROOT/'engine/species_daycare_415k.asm').read_text().split('MarkLegacyDayCareEgg415K::',1)[1]
        append_source(cpu,'MarkLegacyDayCareEgg415K::'+src)
        for low,flag,valid in ((1,16,auth),(2,31,auth),(3,16,False),(1,0,True)):
            for exp in (0,0xffff,0x4fffff,0x500000):
                m=fixture(lady=(low,flag))|memory(EXP,exp.to_bytes(3,'big'))|{0xc724:0}
                out,_=guardrun(cpu,m,'IncrementLegacyDayCareExp415J')
                assert int.from_bytes(get(out[4],EXP,3),'big')==exp+int(valid and exp<0x500000)
                out,_=guardrun(cpu,m,'MarkLegacyDayCareEgg415K')
                assert out[4][0xc724]==(0 if flag&16 else 2)

def test_real_call_order_and_no_layout_or_gate_change():
    save=(ROOT/'engine/save.asm').read_text()
    assert 'call SaveSAVtoSRAM0\n\tjr c,.done\n\tcall SaveSAVtoSRAM1' in save
    script=(ROOT/'scripts/Daycarem.asm').read_text()
    assert script.index('callba CheckRegisteredDayCare415K')<script.index('call LoadMonData')
    assert script.index('callba MoveDayCareToPartyAndCharge414N')<script.index('callba TryDayCareReturnMoves415K')
    assert 'callba PlayDayCareDepositCry415K' in script and 'callba PlayDayCareReturnCry415K' in script
    assert 'callba CheckLiveDayCareForLegacy414N' in (ROOT/'scripts/DayCareManScript.asm').read_text()
    gate=(ROOT/'engine/species_identity_414a.asm').read_text().split('ResolveRegisteredSpeciesIdentity414A::',1)[1]
    assert 'ld a, h\n    and a\n    jr nz, .invalid' in gate
