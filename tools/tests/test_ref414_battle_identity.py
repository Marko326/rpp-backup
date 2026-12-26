"""414O source instruction tests: real identity and header code, stubbed legacy
bank calls. Not hardware, not a complete battle or ROM emulator.
"""
import re
from pathlib import Path
from test_ref414_prepared_transfer import make_cpu
from test_ref414_native_runtime import runtime_cpu, make_catalog_memory
from ref414_species_native_audit import roster, memory

ROOT = Path(__file__).resolve().parents[2]
PAGES, PARTY, FLAGS, SLOT, PLAYER, ENEMY = 0xd0d8, 0xd200, 0xc0f2, 0xc111, 0xd300, 0xd301
HEADER = 0xd100
MARK, SCRATCH = 0xc120, 0xc121


def append_source(cpu, src):
    scope = ''
    for line in src.replace('jpba ', 'jp ').splitlines():
        line = line.split(';', 1)[0].strip()
        if not line or line.startswith('ASSERT '): continue
        if line.endswith('::'):
            scope = line[:-2]; cpu.labels[scope] = len(cpu.code); continue
        if re.fullmatch(r'\.\w+', line):
            cpu.labels[scope+line] = len(cpu.code); continue
        op, *args = line.split(None, 1)
        cpu.code.append((scope, op, [v.strip() for v in args[0].split(',')] if args else []))


def cpu_model():
    cpu = make_cpu()
    native = runtime_cpu()
    # Copy the actual native header and catalog resolver source. Use the
    # earlier fixture's synthetic pointers; the native copy itself is executed.
    cpu.vals.update(native.vals)
    cpu.vals.update({'wBattleSpeciesPages414O':PAGES, 'wPartyCount':PARTY,
        'wExtendedPartyMoveFlags':FLAGS, 'wWhichPokemon':SLOT,
        'wBattleMonSpecies':PLAYER, 'wEnemyMonSpecies':ENEMY, 'wBattleMonSpecies2':0xcfd9,
        'marker':MARK, 'scratch':SCRATCH})
    k = (ROOT/'engine/species_native_catalog.asm').read_text().split('StagedSnubbullNativeRow414K::')[0]
    l = (ROOT/'engine/species_native_runtime.asm').read_text().split('LoadStagedSpeciesPalette414L::')[0]
    append_source(cpu, k+l)
    stubs = '''
FarCopyData::
.loop
    ld a,b
    or c
    ret z
    ld a,[hli]
    ld [de],a
    inc de
    dec bc
    jr .loop
GetCurrentPartyExtendedMoveMask::
    push de
    ld a,[wWhichPokemon]
    cp PARTY_LENGTH
    jr nc,.zero
    ld e,a
    ld d,0
    ld hl,wExtendedPartyMoveFlags
    add hl,de
    ld a,[hl]
    and $0f
    jr .store
.zero
    xor a
.store
    ld [scratch],a
    pop de
    ret
RegionalFormGetBattleSlotFormIdentity::
    ld a,8
    ld [marker],a
    ld de,$017f
    scf
    ret
'''
    names = ['InitMirrorMoveMemoryAndPlayBattleMusic','RegionalFormLoadBattleMonHeader',
        'RegionalFormLoadCurrentEnemyHeader','RegionalFormLoadStoredEnemyHeader',
        'RegionalFormLoadWildEnemyHeader','RegionalFormLoadPartyMonHeader',
        'CalcLevelFromExperience','CalcLevelFromExperienceWithHeader414O']
    for i,name in enumerate(names,1):
        stubs += f'\n{name}::\n    ld a,{i+10}\n    ld [marker],a\n    and a\n    ret\n'
    append_source(cpu, stubs)
    # Model the real multi-bank active-header chain. Only the newly added
    # far calls get explicit register clobber wrappers; old source fixtures
    # retain their historical contracts. Empty directory memory still fails.
    battle = (ROOT/'engine/species_battle_identity.asm').read_text()
    route = (ROOT/'engine/species_johto_runtime.asm').read_text().split('MaterializeBattleNativeHeader416S::',1)[1].split('ASSERT BANK(MaterializeBattleNativeHeader416S)',1)[0]
    route = 'MaterializeBattleNativeHeader416S::' + route
    for target in ('MaterializeBattleNativeHeader416S','CheckRegisteredBattleHeader416S',
                   'MaterializeJohtoHeader416O','MaterializeStagedSpeciesHeader414L',
                   'ResolveBattleNativeFront416U','PrepareBattleNativeRedraw416U',
                   'ResolveJohtoFrontPicture416U','ResolveSampleBattleFront416U',
                   'ReadOriginalBattlePaletteIdentity414Q','LoadJohtoDirectoryPalette416U',
                   'LoadSampleBattlePalette416U','CopyUnknownBattlePalette416U'):
        wrapper = 'HeaderFarModel_' + target
        battle = battle.replace('callba '+target, 'call '+wrapper)
        route = route.replace('callba '+target, 'call '+wrapper).replace('jpba '+target, 'jp '+wrapper)
        append_source(cpu, f'''
{wrapper}::
    ld a,$76
    ld bc,$1234
    ld hl,$4567
    call {target}
    ld a,$70
    ld bc,$7070
    ret
''')
    append_source(cpu,battle)
    append_source(cpu,route)
    append_source(cpu,(ROOT/'engine/species_directory.asm').read_text())
    append_source(cpu, '''CopyData::
.loop
    ld a,b
    or c
    ret z
    ld a,[hli]
    ld [de],a
    inc de
    dec bc
    jr .loop
''')
    cpu.vals.update({'JOHTO_LOW_COUNT_416O':41,'JOHTO_HIGH_COUNT_416O':24,
        'JOHTO_TOTAL_COUNT_416O':65,'StagedSpeciesDirectory416O':0x4100,
        'BANK(StagedSpeciesDirectory416O)':0x76})
    return cpu


def fixture(pairs=((1,0),(1,31),(2,16)), slot=0, pages=0, player=1, enemy=2):
    mem,_ = make_catalog_memory()
    mem.update(memory(PARTY,roster(0,pairs)))
    mem.update(memory(FLAGS,bytes([flag for _,flag in pairs]+[0]*(6-len(pairs)))))
    mem.update({SLOT:slot,PAGES:pages,PLAYER:player,ENEMY:enemy,MARK:0,SCRATCH:0})
    return mem


def test_switches_keep_enemy_page_and_move_mask_and_distinguish_equal_low_bytes():
    cpu=cpu_model()
    for slot,expected in [(0,0),(1,5),(2,5)]:
        m=fixture(slot=slot,pages=0x3f,player=2 if slot==2 else 1)
        out=cpu.run('LatchPlayerBattleSpeciesAndMoves414O',de=0xabcd,extra_mem=m)
        assert out[1]==0xabcd and out[4][PAGES]==(0x2a|expected)
        assert out[4][SCRATCH]==(15 if slot==1 else 0)
        assert out[4][0xcfd9]==m[PLAYER]
    # A copied native species that disagrees with the roster must not alias.
    out=cpu.run('LatchPlayerBattleSpeciesAndMoves414O',extra_mem=fixture(slot=1,player=2))
    assert out[4][PAGES]==0x15


def test_real_native_header_dispatch_and_legacy_passthrough():
    cpu=cpu_model(); _,expected=make_catalog_memory()
    for fn,bit,byte in [('LoadPlayerBattleHeader414O',1,PLAYER),('LoadCurrentEnemyBattleHeader414O',2,ENEMY),('LoadStoredEnemyBattleHeader414O',2,ENEMY)]:
        for low in (1,2):
            mem=fixture(pages=bit);mem[byte]=low
            out=cpu.run(fn,de=0x1234,extra_mem=mem)
            assert out[1]==0x1234 and not out[3] and out[4][MARK]==0
            assert bytes(out[4][HEADER+i] for i in range(28))==expected[256+low][0]
        mem=fixture();out=cpu.run(fn,de=0x1234,extra_mem=mem)
        assert out[4][MARK] in (12,13,14) and out[1]==0x1234
        for pages,low in ((bit,3),(bit|(bit<<4),1)):
            mem=fixture(pages=pages);mem[byte]=low;mem[HEADER]=0xaa
            out=cpu.run(fn,extra_mem=mem)
            assert out[3] and out[4][HEADER]==0xaa and out[4][MARK]==0


def test_transform_current_pages_and_invalid_context_not_original_pages():
    cpu=cpu_model()
    for target in (0,1):
        for pages in range(64):
            srcmask=0x11<<target; destmask=0x11<<(1-target)
            expected=(pages&~destmask)|(((pages&srcmask)>>target)<<(1-target))
            out=cpu.run('CopyTransformSpeciesPageAndForm414O',de=target,extra_mem=fixture(pages=pages))
            assert out[4][PAGES]==expected
            if pages&srcmask: assert out[1]==0 and not out[3] and out[4][MARK]==0
            else: assert out[1]==0x17f and out[3] and out[4][MARK]==8


def test_enemy_refresh_vs_new_instance_and_battle_init_reset():
    cpu=cpu_model()
    for fn in ('LoadLegacyWildEnemyHeader414O','LoadLegacyLinkEnemyHeader414O'):
        out=cpu.run(fn,extra_mem=fixture(pages=0x3f))
        assert out[4][PAGES]==0x15
    out=cpu.run('ResetBattleSpeciesAndInitMusic414O',extra_mem=fixture(pages=0x3f))
    assert out[4][PAGES]==0 and out[4][MARK]==11


def test_party_exp_header_uses_stored_identity_not_transformed_active_page():
    cpu=cpu_model();_,expected=make_catalog_memory()
    for slot in (0,1,2):
        mem=fixture(slot=slot,pages=0x3f,player=99)
        out=cpu.run('LoadSelectedPartySpeciesHeader414O',de=0x1234,extra_mem=mem)
        assert out[1]==0x1234 and not out[3]
        if slot==0: assert out[4][MARK]==16
        else: assert bytes(out[4][HEADER+i] for i in range(28))==expected[0x100+slot][0]
        out=cpu.run('CalcSelectedPartyLevel414O',extra_mem=mem)
        assert out[4][MARK]==(17 if slot==0 else 18)
        if slot: assert bytes(out[4][HEADER+i] for i in range(28))==expected[0x100+slot][0]
    mem=fixture(pairs=((3,16),),slot=0);mem[HEADER]=0xaa
    out=cpu.run('CalcSelectedPartyLevel414O',extra_mem=mem)
    assert out[3] and out[4][MARK]==0 and out[4][HEADER]==0xaa


def test_live_hooks_and_layout_size_neutral():
    core=(ROOT/'engine/battle/core.asm').read_text()
    assert core.count('callba LatchPlayerBattleSpeciesAndMoves414O')==1
    assert core.count('callba LoadPlayerBattleHeader414O')==2
    assert 'callba LoadInitialEnemyHeader415F' in core and 'callba LoadLegacyLinkEnemyHeader414O' in core
    assert 'call LoadLegacyWildEnemyHeader414O' in (ROOT/'engine/species_wild_enemy.asm').read_text()
    assert 'callba LoadStoredEnemyBattleHeader414O' in core
    assert (ROOT/'engine/battle/animations.asm').read_text().count('callba CopyTransformSpeciesPageAndForm414O')==2
    exp=(ROOT/'engine/battle/experience.asm').read_text()
    assert exp.count('callba LoadSelectedPartySpeciesHeader414O')==2 and 'callba CalcSelectedPartyLevel414O' in exp
    assert 'jpab ResetBattleSpeciesAndInitMusic414O' in (ROOT/'engine/battle/init_battle_variables.asm').read_text()
    assert 'wBattleSpeciesPages414O:: ds 1\n\tds 1' in (ROOT/'wram.asm').read_text()
    assert 'INCLUDE "engine/species_battle_identity.asm"' in (ROOT/'main.asm').read_text()
    assert 'jp RequireLegacyTransferSpecies414N' in (ROOT/'engine/species_live_transfer.asm').read_text()
