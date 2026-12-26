"""415F random encounter producer, native header/move/picture routes.
No ROM, hardware or production gate override. Tests inject explicit table rows
and opt in to the future authorization only in the source model.
"""
from pathlib import Path
from test_ref414_battle_identity import append_source, PAGES, MARK, ENEMY, HEADER
from test_ref414_creation import model as creation_model, fixture as creation_fixture, LEVEL
from test_ref414_native_runtime import make_catalog_memory
from ref414_species_native_audit import memory

ROOT=Path(__file__).resolve().parents[2]
CODE=(ROOT/'engine/species_wild_enemy.asm').read_text()
ORIG, SPEC, MAP, TILE, OPP, LINK, BATTLE, BANK, FORM, WILD_FORM, MOVES = range(0xc500,0xc50b)
MOVES=0xc520
TABLE, LOG, PIC, DIM, DEST, PICBANK=0x5b00,0xc530,0xc531,0xc533,0xc534,0xc536
TOWER, LAVENDER, SAFARI_START, SAFARI_END, SAFARI_TILE=0x8e,0x95,0xd9,0xdd,0x18


def model(authorize=False):
    cpu=creation_model()
    cpu.vals.update({'wEnemyMonSpecies2':ORIG,'wcf91':SPEC,'wCurMap':MAP,
        'wCurMapTileset':TILE,'wCurOpponent':OPP,'wLinkState':LINK,'wIsInBattle':BATTLE,
        'rSVBK':BANK,'wEnemyMonForm':FORM,'wWildEncounterFormMarker':WILD_FORM,
        'wEnemyMonMoves':MOVES,'HighWildSlots415F':TABLE,'SAFARI':SAFARI_TILE,
        'POKEMONTOWER_1':TOWER,'LAVENDER_HOUSE_1':LAVENDER,
        'SAFARI_ZONE_EAST':SAFARI_START,'SAFARI_ZONE_REST_HOUSE_1':SAFARI_END,
        'wMonHSpriteDim - wMonHeader':10,'wMonHBackSprite - wMonHeader':13,
        'wSpriteInputPtr':PIC,'vFrontPic':0x9000,'log':LOG,'dim':DIM,'dest':DEST,'picbank':PICBANK})
    locator=(ROOT/'engine/species_native_catalog.asm').read_text().split('; Native picture locator:',1)[1].split('INCLUDE "data/species_native_catalog.asm"',1)[0]
    append_source(cpu,';'+locator)
    src=CODE.split('HighWildSlots415F::',1)[0]+CODE.split('HighWildSlotsEnd415F::',1)[1]
    append_source(cpu,src.replace('callba MaterializeBattleNativeHeader416S','call HeaderFarModel_MaterializeBattleNativeHeader416S').replace('callba ResolveBattleNativeFront416U','call HeaderFarModel_ResolveBattleNativeFront416U'))
    runtime=(ROOT/'engine/species_battle_runtime.asm').read_text()
    append_source(cpu,'ResolveSampleBattleFront416U::'+runtime.split('ResolveSampleBattleFront416U::',1)[1].split('; E = side.',1)[0])
    append_source(cpu,'ClassifyCurrentEnemyPicture416J::'+runtime.split('ClassifyCurrentEnemyPicture416J::',1)[1].split('; Same carry ABI',1)[0])
    display=(ROOT/'engine/species_battle_display.asm').read_text()
    append_source(cpu,'ResolveLowBattleDisplay416I::'+display.split('ResolveLowBattleDisplay416I::',1)[1].split('SpeciesBattleDisplayEnd414P::',1)[0])
    if authorize:
        append_source(cpu,'ResolveRegisteredSpeciesIdentity414A::\n    jp ResolveStorageSpeciesIdentity414M\n')
    append_source(cpu,'''RegionalFormStageWildEncounter::
    ld a,d
    ld [log],a
    ld a,e
    ld [log + 1],a
    ld a,1
    ld [marker],a
    ret
RegionalFormClearNewMonForm::
    ld a,2
    ld [marker],a
    ret
RegionalFormTryWriteEnemyMonMoves::
    ld a,3
    ld [marker],a
    and a
    ret
ApplyNativeEnemyMoveSource::
    ld a,4
    ld [marker],a
    ret
LoadMonFrontSprite::
    ld a,5
    ld [marker],a
    ret
UncompressSpriteData::
    ld [picbank],a
    ret
LoadUncompressedSpriteData::
    ld a,c
    ld [dim],a
    ld a,e
    ld [dest],a
    ld a,d
    ld [dest + 1],a
    ret
PlayDefaultMusic::
    ld a,6
    ld [marker],a
    ret
''')
    return cpu


def fixture(rows=(),pages=0x15,low=45,level=23):
    mem,learn=creation_fixture()
    mem.update(memory(TABLE,bytes(x for row in rows for x in row)+b'\xff'))
    mem.update(memory(MOVES,b'\x99'*4))
    mem.update({ORIG:low,SPEC:low,ENEMY:low,MAP:12,TILE:0,OPP:0,LINK:0,BATTLE:0,BANK:1,
                FORM:9,WILD_FORM:7,LEVEL:level,PAGES:pages,MARK:0})
    return mem,learn


def test_default_empty_table_and_closed_registration_keep_legacy():
    cpu=model();assert CODE.split('HighWildSlots415F::',1)[1].split('HighWildSlotsEnd415F::',1)[0].strip()=='db $ff'
    for rows in ((),((12,3,45,1),),((12,3,45,2),)):
        mem,_=fixture(rows,pages=0x55)
        out=cpu.run('StageWildSpecies415F',de=0x0c03,extra_mem=mem)
        r=out[4];assert (r[ORIG],r[SPEC],r[PAGES],r[MARK],r[LOG],r[LOG+1])==(45,45,0x15,1,12,3)


def test_exact_slot_map_and_expected_species_both_pages_with_future_gate():
    cpu=model(True)
    for slot in (0,3,9,0x10,0x19):
        for target in (1,2):
            rows=((8,slot,45,2),(12,slot^1,45,2),(12,slot,44,2),(12,slot,45,target))
            mem,_=fixture(rows)
            out=cpu.run('StageWildSpecies415F',de=0x0c00|slot,extra_mem=mem)
            r=out[4];assert (r[ORIG],r[SPEC],r[PAGES],r[MARK],r[LEVEL])==(target,target,0x55,2,23)
            reset=cpu.run('ResetBattleSpeciesAndInitMusic414O',extra_mem=r)[4]
            assert reset[PAGES]==0x40 and reset[MARK]==11
            reset[BATTLE]=1;reset[ENEMY]=target
            result=cpu.run('LoadInitialEnemyHeader415F',extra_mem=reset)
            rr=result[4];native=make_catalog_memory()[1][0x100+target][0]
            assert not result[3] and rr[PAGES]==0x0a and rr[FORM]==rr[WILD_FORM]==0
            assert bytes(rr[HEADER+i] for i in range(28))==native
            assert rr[MARK]==11 # never called legacy header


def test_rejected_wild_context_and_bad_native_row_never_replace_low():
    cpu=model(True)
    for address,val in ((BANK,2),(LINK,1),(OPP,1),(TILE,SAFARI_TILE),(MAP,TOWER),
                        (MAP,SAFARI_START),(LEVEL,0),(LEVEL,101),(0x5100,1)):
        mem,_=fixture(((12,3,45,1),));mem[address]=val
        result=cpu.run('StageWildSpecies415F',de=0x0c03,extra_mem=mem)[4]
        assert (result[ORIG],result[SPEC],result[PAGES],result[MARK])==(45,45,0x15,1)
    for target in (0,3,255):
        mem,_=fixture(((12,3,45,target),))
        result=cpu.run('StageWildSpecies415F',de=0x0c03,extra_mem=mem)[4]
        assert result[ORIG]==45 and result[MARK]==1


def test_reset_explicit_opponents_and_corrupt_pending_fail_closed():
    cpu=model(True);mem,_=fixture(pages=0x7f)
    out=cpu.run('StageLegacyOpponent415F',extra_mem=mem|{OPP:72})[4]
    assert (out[PAGES],out[ORIG],out[SPEC])==(0x15,72,72)
    for pages in range(128):
        out=cpu.run('ResetBattleSpeciesAndInitMusic414O',extra_mem=mem|{PAGES:pages})[4]
        assert out[PAGES]==(pages&0x40)
    for low in (0,3,255):
        out=cpu.run('LoadInitialEnemyHeader415F',extra_mem=mem|{PAGES:0x40,ORIG:low,BATTLE:1,HEADER:0xa5})
        assert out[3] and out[4][PAGES]==0x2a and out[4][HEADER]==0xa5 and out[4][MARK]==0
    out=model().run('LoadInitialEnemyHeader415F',extra_mem=mem|{PAGES:0x40,ORIG:1,BATTLE:1})
    assert out[3] and out[4][PAGES]==0x2a
    abort=cpu.run('AbortInitialWildEnemy415F',extra_mem=out[4])
    assert not abort[3] and all(abort[4][k]==0 for k in (PAGES,ORIG,ENEMY,SPEC,BATTLE))
    assert abort[4][MARK]==6
    for battle in (0,2):
        normal=cpu.run('LoadInitialEnemyHeader415F',extra_mem=mem|{PAGES:0x7f,BATTLE:battle})
        assert not normal[3] and normal[4][PAGES]==0x15 and normal[4][MARK]==15
    normal=cpu.run('LoadInitialEnemyHeader415F',extra_mem=mem|{PAGES:0x3f})
    assert not normal[3] and normal[4][PAGES]==0x15 and normal[4][MARK]==15


def test_both_native_learnsets_at_every_level_and_no_low_override():
    cpu=model(True)
    for low in (1,2):
        for level in range(1,101):
            mem,learn=fixture(pages=0x0a,low=low,level=level)
            out=cpu.run('TryWriteWildEnemyMoves415F',extra_mem=mem)
            wanted=[move for lv,move in learn[low-1] if lv<=level][-4:]
            assert out[3] and list(out[4][MOVES+i] for i in range(4))==wanted+[0]*(4-len(wanted))
            assert cpu.run('ApplyEnemyMoveSource415F',extra_mem=out[4])[4][MARK]==0
    mem,_=fixture(pages=0)
    assert cpu.run('TryWriteWildEnemyMoves415F',extra_mem=mem)[4][MARK]==3
    assert cpu.run('ApplyEnemyMoveSource415F',extra_mem=mem)[4][MARK]==4


def test_initial_front_uses_native_pointer_and_dimensions():
    cpu=model(True)
    for low in (1,2):
        mem,_=fixture(pages=0x0a,low=low)
        hdr=0x5100+(low-1)*0x100
        mem.update({hdr+10:0x65+low,hdr+11:low,hdr+12:0x63})
        out=cpu.run('LoadInitialWildFront415F',de=0x9000,extra_mem=mem)[4]
        assert (out[PIC],out[PIC+1],out[DIM],out[DEST],out[DEST+1],out[PICBANK])==(low,0x63,0x65+low,0,0x90,0x72)
    mem,_=fixture(pages=0)
    assert cpu.run('LoadInitialWildFront415F',de=0x9000,extra_mem=mem)[4][MARK]==5
    trace=[];cpu.run('LoadInitialWildFront415F',extra_mem=mem|{PAGES:0x22},write_trace=trace)
    assert not trace


def test_live_wiring_and_no_new_registration_or_encounter_content():
    core=(ROOT/'engine/battle/core.asm').read_text()
    wild=(ROOT/'engine/battle/wild_encounters.asm').read_text()
    assert wild.count('callba StageWildSpecies415F')==1 and wild.index('jr c, .CantEncounter2 ; repel')<wild.index('callba StageWildSpecies415F')
    for hook in ('LoadInitialEnemyHeader415F','TryWriteWildEnemyMoves415F','ApplyEnemyMoveSource415F','LoadInitialWildFront415F','StageLegacyOpponent415F','AbortInitialWildEnemy415F'):
        assert core.count(hook)==1
    assert core.index('jr nc,.enemyReady')<core.index('jpba AbortInitialWildEnemy415F')<core.index('\n.enemyReady\n')
    assert 'callba MarkOriginalEnemySeen414R' in core
    assert 'INCLUDE "engine/species_wild_enemy.asm"' in (ROOT/'main.asm').read_text()
    gate=(ROOT/'engine/species_identity.asm').read_text().split('ResolveRegisteredSpeciesIdentity414A::',1)[1]
    assert 'ld a, h\n    and a\n    jr nz, .invalid' in gate


def test_new_directory_cannot_admit_incomplete_initial_wild_route():
    from test_ref416_battle_headers import candidate_headers
    cpu=model()
    cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']
    data,expected=candidate_headers()
    cases=0
    for ident in expected:
        if ident<259:
            continue
        mem,_=fixture(pages=0x40,low=ident&255)
        mem.update(data)
        mem.update({BATTLE:1,HEADER:0xa5})
        out=cpu.run('LoadInitialEnemyHeader415F',extra_mem=mem)
        assert out[3] and out[4][PAGES]==0x2a and out[4][HEADER]==0xa5 and out[4][MARK]==0
        cases+=1
    assert cases==22
