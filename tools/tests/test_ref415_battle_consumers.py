"""415G: execute real source consumers. Far calls/model memory are not ROM or VRAM emulation."""
import re
from pathlib import Path
from test_ref414_battle_identity import append_source, fixture, PAGES, PLAYER, ENEMY, SLOT, FLAGS, MARK, PARTY
from test_ref415_party_summary import model as summary_model, LOCATION, LOADED
from test_ref415_live_read import box_fixture
from test_ref414_battle_runtime import runtime_model, memory as palette_memory, PAL, IE, SVBK
from ref414_species_native_audit import memory

ROOT=Path(__file__).resolve().parents[2]
GENDER, PDV, EDV, SDV, TURN, ORIGP, ORIGE = 0xc600,0xc610,0xc612,0xc614,0xc616,0xc617,0xc618
CAT, BASE, RATIOS, BUGS, ROCKS=0x5700,0x5800,0x5a00,0x5c00,0x5d00
CODE=(ROOT/'engine/species_battle_consumers_415g.asm').read_text()


def asm(cpu,src):
    # Existing source model handles global double-colon and local labels.
    src=re.sub(r'^(\w+):$',r'\1::',src,flags=re.M).replace('ldh ','ld ')
    src=re.sub(r'^\s*db .*$', '', src, flags=re.M)
    append_source(cpu,src)


def model():
    cpu,data=summary_model()
    cpu.vals.update({'wGenderTemp':GENDER,'wBattleMonDVs':PDV,'wEnemyMonDVs':EDV,
        'HIGH(wEnemyMonDVs)':EDV>>8,'LOW(wEnemyMonDVs)':EDV&255,'H_WHOSETURN':TURN,
        'wBattleMonSpecies2':ORIGP,'wEnemyMonSpecies2':ORIGE,'STAGED_SPECIES_COUNT_414J':2,
        'StagedSpeciesCatalog414J':CAT,'BANK(StagedSpeciesCatalog414J)':0x70,
        'wPartySpecies':PARTY+1,'MonGenderRatios':RATIOS,'BugBiteSpeciesIDs415G':BUGS,'RockPolishSpeciesIDs415G':ROCKS})
    for name,val in [('MALE_ONLY',0),('MALE_88_PERCENT',31),('MALE_75_PERCENT',63),('SAME_BOTH_GENDERS',127),
                     ('FEMALE_75_PERCENT',191),('FEMALE_ONLY',254),('NO_GENDER',255),('GENDERLESS',0),('MALE',1),('FEMALE',2)]:
        cpu.vals[name]=val
    catalog=(ROOT/'engine/species_catalog_414j.asm').read_text().split('StagedSpeciesCatalogStart414J::',1)[1].split('LoadStagedSpeciesCryParams414J::',1)[0]
    asm(cpu,catalog)
    asm(cpu,CODE)
    display=(ROOT/'engine/species_battle_display_414p.asm').read_text().split('ResolveLowBattleDisplay416I::',1)[1].split('SpeciesBattleDisplayEnd414P::',1)[0]
    asm(cpu,'ResolveLowBattleDisplay416I::'+display)
    # Observe cry dispatch separately from the audio engine; the real high
    # cry parameter loader has its own tests in test_ref414_creation.
    cpu.vals['cryRoute']=0xc61a
    cpu.vals['cryID']=0xc61b
    asm(cpu,'''PlayLowBattleCry416I::
PlayCry::
    ld [cryID],a
    ld a,1
    ld [cryRoute],a
    ret
PlayHighBattleCry414P::
    ld [cryID],a
    ld a,2
    ld [cryRoute],a
    ret
''')
    legacy=(ROOT/'engine/mon_gender.asm').read_text()
    asm(cpu,legacy.split('MonGenderRatios:',1)[0])
    ratios=[cpu.vals[x] for x in re.findall(r'^\s*db\s+(\w+)',legacy.split('MonGenderRatios:',1)[1],re.M)]
    data.update(memory(RATIOS,bytes(ratios)))
    for i,name in enumerate(('Snubbull','Granbull')):
        row=(ROOT/'data/species_catalog_414j.asm').read_text().split(f'Staged{name}Base414J::',1)[1].split('ASSERT',1)[0]
        tokens=re.search(r'db\s+([^\n]+)',row).group(1).split(',')
        raw=bytes(0 if v.strip()=='NORMAL' else int(v) for v in tokens)
        data.update(memory(BASE+i*16,raw))
        data.update(memory(CAT+i*14,(0x101+i).to_bytes(2,'little')+(BASE+i*16).to_bytes(2,'little')+bytes(10)))
    for label,ptr in [('BugBiteSpeciesIDs415G',BUGS),('RockPolishSpeciesIDs415G',ROCKS)]:
        names=re.search(rf'{label}:\s*db ([^\n]+)',CODE).group(1).split(',')
        data.update(memory(ptr,bytes(255 if x=='$ff' else cpu.vals[x] for x in names)))
    arr=(ROOT/'home.asm').read_text().split('IsInArray::',1)[1].split('RestoreScreenTilesAndReloadTilePatterns::',1)[0]
    asm(cpu,'IsInArray::'+arr.replace('cp -1','cp $ff'))
    selected=(ROOT/'engine/battle/primary_type_move.asm').read_text().split('GetRockPolishLearningSpecies:',1)[1].split('; Move-forget',1)[0]
    asm(cpu,'GetRockPolishLearningSpecies::'+selected)
    data.update({TURN:0,PDV:0,PDV+1:0,EDV:0,EDV+1:0,SDV:0,SDV+1:0,GENDER:1,ORIGP:1,ORIGE:1})
    return cpu,data


def test_both_native_gender_ratios_all_256_combined_dvs_and_sides():
    cpu,data=model()
    for low in (1,2):
        for side,dv in ((0,PDV),(1,EDV)):
            for combined in range(256):
                m=data|fixture(pages=1<<side,player=low,enemy=low)|{dv:combined&0xf0,dv+1:(combined&15)<<4,GENDER:low,TURN:1-side}
                trace=[];out=cpu.run('GetBattleGender415G',de=dv,extra_mem=m,write_trace=trace)
                assert out[4][GENDER]==(2 if combined<=191 else 1)
                assert trace==[(GENDER,2 if combined<=191 else 1)]
                assert 'GetMonGender' not in out[5]


def test_gender_low_page_original_algorithm_and_invalid_no_alias():
    cpu,data=model()
    for side,dv in ((0,PDV),(1,EDV)):
        for low in (1,2):
            for combined in (0,31,32,191,192,255):
                m=data|fixture(pages=0,player=low,enemy=low)|{dv:combined&0xf0,dv+1:(combined&15)<<4,GENDER:low}
                out=cpu.run('GetBattleGender415G',de=dv,extra_mem=m)
                assert out[4][GENDER]==(2 if combined<=31 else 1)
                for pages,ident in (((0x11<<side),low),(1<<side,3)):
                    bad=m|{PAGES:pages,PLAYER:ident,ENEMY:ident}
                    assert cpu.run('GetBattleGender415G',de=dv,extra_mem=bad)[4][GENDER]==0


def test_summary_gender_party_box_and_invalid():
    cpu,data=model()
    for low in (1,2):
        for high in (0,16):
            pairs=((low,0),(low,high))
            party=data|fixture(pairs=pairs,slot=1)|{LOCATION:0,LOADED:low,GENDER:low,SDV:0x80,SDV+1:0}
            boxes=[party|box_fixture(cpu,((low,16),(low,high)),1)]
            if not high: boxes.append(party|box_fixture(cpu,pairs,1,False))
            for m in (party,*boxes):
                out=cpu.run('GetSummaryGender415G',de=SDV,extra_mem=m)
                assert out[4][GENDER]==(2 if high else 1)
                if high:
                    assert cpu.run('GetSummaryGender415G',de=SDV,extra_mem=m|{LOADED:3})[4][GENDER]==0


def test_transform_equal_full_ids_invalid_reject_and_legacy_forms():
    cpu,data=model()
    for pages in range(64):
        for player,enemy in ((1,1),(1,2),(2,1),(2,2)):
            m=data|fixture(pages=pages,player=player,enemy=enemy)
            out=cpu.run('CompareActiveBattleSpecies415G',extra_mem=m)
            same=bool(pages&0x30) or (bool(pages&1)==bool(pages&2) and player==enemy)
            assert out[6][0]==same
            if not pages&0x33 and player==enemy:
                assert out[5].count('RegionalFormGetBattleSlotFormIdentity')==2
            else:
                assert 'RegionalFormGetBattleSlotFormIdentity' not in out[5]


def test_legacy_move_alias_policy_all_species_both_sides_and_pages():
    cpu,data=model()
    for low in range(1,209):
        for side in (0,1):
            for high in (False,True):
                m=data|fixture(pages=(1<<side) if high else 0,player=low,enemy=low)|{TURN:side}
                for label,table in [('IsActingBugBite415G',BUGS),('IsActingRockPolish415G',ROCKS)]:
                    allowed=[];p=table
                    while data[p]!=255: allowed.append(data[p]);p+=1
                    out=cpu.run(label,extra_mem=m)
                    assert out[3]==(not high and low in allowed)
    for f in (0,1,15,16,31,32,255):
        m=data|fixture(pairs=((cpu.vals['GEODUDE'],f),),slot=0)
        out=cpu.run('GetRockPolishLearningSpecies',extra_mem=m)
        assert out[6][1]==(cpu.vals['GEODUDE'] if f<16 else 0)
    for slot,count in ((1,1),(6,6),(0,0),(0,7)):
        m=data|fixture(pairs=((cpu.vals['GEODUDE'],0),),slot=slot)|{PARTY:count}
        assert cpu.run('GetRockPolishLearningSpecies',extra_mem=m)[6][1]==0
    for side in (0,1):
        for high in (0,1):
            m=data|fixture(pages=(4<<side) if high else 0)|{ORIGP:cpu.vals['DITTO'],ORIGE:cpu.vals['DITTO']}
            out=cpu.run('IsOriginalPlayerDitto415G' if side==0 else 'IsOriginalEnemyDitto415G',extra_mem=m)
            assert out[6][0]==(not high)


def test_palette_live_slot_guard_and_no_wram_bank_leak():
    cpu=runtime_model()
    for override in ({0xc139:6},{0xc139:0},{FLAGS+1:0},{FLAGS+1:0x30},{PARTY:7},{PARTY+8+44:2}):
        m=palette_memory(pages=4)|override
        out=cpu.run('LoadBattlePokemonPalette414Q',de=0x3400,extra_mem=m)
        assert bytes(out[4][PAL+i] for i in range(8))==bytes.fromhex('ff7fb5564a290000')
        assert out[4][IE]==m[IE] and out[4][SVBK]==m[SVBK]


def test_live_hooks_bank_space_and_gate_not_changed():
    def read(p):return (ROOT/p).read_text()
    assert 'callba GetBattleGender415G' in read('engine/battle/bank34_helpers.asm')
    assert 'callba GetSummaryGender415G' in read('engine/menu/status_screen.asm')
    assert 'callba CompareActiveBattleSpecies415G' in read('engine/battle/moveEffects/transform_effect.asm')
    assert read('engine/battle/imposter.asm').count('callba IsOriginal')==4
    p=read('engine/battle/primary_type_move.asm')
    assert p.count('callba IsActing')==4 and p.count('callba IsEnemy')==2 and p.count('callba IsPlayer')==2
    assert 'GetActingBattleSpecies:' not in p
    assert 'ld [wBattleMonSpecies2],a\n    push de' in read('engine/species_battle_identity_414o.asm')
    assert 'INCLUDE "engine/species_battle_consumers_415g.asm"' in read('main.asm')
    from rpp_version import version_at_least, canonical_matches
    assert version_at_least(read('data/game_version.asm'),'REF-415G')
    assert canonical_matches(read('data/game_version.asm'))


def test_acting_cry_routes_current_page_and_rejects_invalid():
    cpu,data=model()
    for side in (0,1):
        for pages in range(64):
            m=data|fixture(pages=pages,player=1,enemy=2)|{TURN:side,0xc61a:0,0xc61b:0}
            out=cpu.run('PlayActingBattleCry415G',extra_mem=m)[4]
            expected=0 if pages&(16<<side) else 2 if pages&(1<<side) else 1
            assert out[0xc61a]==expected
            assert out[0xc61b]==(side+1 if expected else 0)
    for path,count in [('engine/battle/animations.asm',2),('engine/battle/hyper_voice_animation.asm',1)]:
        assert (ROOT/path).read_text().count('callba PlayActingBattleCry415G')==count
