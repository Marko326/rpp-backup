"""414Q source-instruction tests, not a hardware emulator or linked ROM."""
from pathlib import Path
from test_ref414_battle_identity import append_source, fixture as roster_fixture, MARK, PAGES, ENEMY, PARTY, FLAGS, SLOT
from test_ref414_creation import model, fixture as creation_fixture, LEVEL

ROOT = Path(__file__).resolve().parents[2]
CODE = (ROOT/'engine/species_battle_runtime.asm').read_text()
PLAYER_ORIGINAL, ENEMY_ORIGINAL = 0xCfd9, 0xCfd8
PAL, MOD, SVBK, IE, UNKNOWN = 0xD000, 0xD704, 0xFF70, 0xFFFF, 0x5900
LOG, SPECIES = 0xC130, 0xC131


def runtime_model():
    cpu = model()
    cpu.vals.update({'wBattleMonSpecies2':PLAYER_ORIGINAL, 'wEnemyMonSpecies2':ENEMY_ORIGINAL,
        'rIE':IE, 'W2_BgPaletteData':PAL, 'W2_BgPaletteDataModified':MOD,
        'UnknownBattlePalette414Q':UNKNOWN,'wd11e':SPECIES,'learnLog':LOG,
        'wPlayerMonNumber':0xc139,'wPartySpecies':PARTY+1,'wPartyMons':PARTY+8,'MON_SIDECAR_LIVE_REJECT_MASK':0xf0})
    source=(ROOT/'engine/species_native_runtime.asm').read_text()
    append_source(cpu,'ResolveStagedSpeciesPalette415R::'+source.split('ResolveStagedSpeciesPalette415R::',1)[1].split('ResolveStagedPreviewPage414L::',1)[0])
    display=(ROOT/'engine/species_battle_display.asm').read_text()
    append_source(cpu,'ResolveLowBattleDisplay416I::'+display.split('ResolveLowBattleDisplay416I::',1)[1].split('SpeciesBattleDisplayEnd414P::',1)[0])
    append_source(cpu, CODE.replace('callba PrepareBattleNativeRedraw416U','call HeaderFarModel_PrepareBattleNativeRedraw416U').replace("coord hl,12,0", "ld hl,$c3ac").replace("predef CopyUncompressedPicToTilemap", "call CopyUncompressedPicToTilemap"))
    append_source(cpu, '''RegionalFormLoadBattlePokemonPalette::
    ld a,1
    ld [marker],a
    ret
RegionalFormLoadBattleShinyPokemonPalette::
    ld a,2
    ld [marker],a
    ret
RegionalFormTryLearnLevelMove::
    ld a,3
    ld [marker],a
    and a
    ret
TryLearnPartyLevelMove::
    ld a,d
    ld [learnLog],a
    ld a,e
    ld [marker],a
    ret
''')
    return cpu


def memory(pages=0, player=1, enemy=2, bank=2, ie=31):
    mem, _ = creation_fixture()
    mem.update(roster_fixture(pairs=((1,0),(player,16)),slot=0,pages=pages))
    mem.update({0xc139:1,PAGES:pages, PLAYER_ORIGINAL:3 if pages&4 else player, ENEMY_ORIGINAL:enemy,
                SVBK:bank, IE:ie, MARK:0x80, MOD:0})
    mem.update(dict(enumerate([0xa5]*16, PAL)))
    mem.update(dict(enumerate(bytes.fromhex('ff7fb5564a290000'), UNKNOWN)))
    return mem


def test_full_original_identity_palettes_both_slots_and_shiny():
    cpu=runtime_model()
    for side in (0,1):
        for low in (1,2):
            for shiny in (0,1):
                for current_bits in range(4):
                    for bank in range(8):
                        for ie in (0,1,31):
                            pages=(4<<side)|current_bits
                            mem=memory(pages,low,low,bank,ie)
                            ptr=0x5160+(low-1)*0x100+8*shiny
                            expected=bytes(mem[ptr+i] for i in range(8))
                            fn='LoadBattleShinyPokemonPalette414Q' if shiny else 'LoadBattlePokemonPalette414Q'
                            trace=[]
                            out=cpu.run(fn,de=0x3400|side,extra_mem=mem,write_trace=trace)
                            m=out[4]
                            assert bytes(m[PAL+side*8+i] for i in range(8))==expected
                            assert bytes(m[PAL+(1-side)*8+i] for i in range(8))==b'\xa5'*8
                            assert (m[SVBK],m[IE],m[MOD],m[MARK])==(bank,ie,1,0x80)
                            assert trace==[(IE,0),(SVBK,1),(SVBK,bank),(IE,ie),(IE,0),(SVBK,2)]+list(enumerate(expected,PAL+side*8))+[(MOD,1),(SVBK,bank),(IE,ie)]


def test_legacy_palette_dispatch_and_invalid_high_never_alias():
    cpu=runtime_model()
    for side in (0,1):
        for shiny in (0,1):
            fn='LoadBattleShinyPokemonPalette414Q' if shiny else 'LoadBattlePokemonPalette414Q'
            # Current page may differ after Transform; original low remains legacy.
            out=cpu.run(fn,de=0x3400|side,extra_mem=memory(3))
            assert out[1]==0x3400|side and out[4][MARK]==1+shiny and out[4][MOD]==0
            for pages, low in (((4<<side)|(16<<side),1),(4<<side,0),(4<<side,3),(4<<side,255)):
                out=cpu.run(fn,de=0x3400|side,extra_mem=memory(pages,low,low))
                assert out[4][MARK]==0x80
                assert bytes(out[4][PAL+side*8+i] for i in range(8))==bytes.fromhex('ff7fb5564a290000')
            trace=[]
            out=cpu.run(fn,de=0x3402,extra_mem=memory(12),write_trace=trace)
            assert not trace


def test_real_level_learnsets_all_levels_and_legacy_delegation():
    cpu=runtime_model(); _,learn=creation_fixture()
    for low in (1,2):
        for level in range(1,101):
            mem=memory(); mem.update(roster_fixture(pairs=((low,16),),slot=0))
            # roster_fixture includes synthetic catalog; restore actual staged moves.
            original,_=creation_fixture()
            mem.update({k:v for k,v in original.items() if 0x5180<=k<0x51a0 or 0x5280<=k<0x52a0})
            mem.update({LEVEL:level,MARK:0x80,SPECIES:99})
            trace=[];out=cpu.run('TryLearnSelectedPartyLevelMove414Q',extra_mem=mem,write_trace=trace)
            assert out[3] and out[4][SPECIES]==low
            assert [v for k,v in trace if k==LOG]==[move for lv,move in learn[low-1] if lv==level]
            assert all(v==0 for k,v in trace if k==MARK)
    mem=memory();mem.update(roster_fixture(pairs=((1,0),),slot=0));mem[MARK]=0x80
    out=cpu.run('TryLearnSelectedPartyLevelMove414Q',extra_mem=mem)
    assert not out[3] and out[4][MARK]==3
    for pairs,slot in [(((3,16),),0),(((1,16),),6),(((1,16),),0)]:
        mem=memory();mem.update(roster_fixture(pairs=pairs,slot=slot));mem[MARK]=0x80
        if pairs==((1,16),) and slot==0: mem[0xd208]=2 # list/native disagreement
        trace=[];out=cpu.run('TryLearnSelectedPartyLevelMove414Q',extra_mem=mem,write_trace=trace)
        assert out[3] and not trace


def test_live_hooks_and_unchanged_gate_and_bank_safe_regions():
    import re
    color=(ROOT/'color/color.asm').read_text()
    assert color.count('callba LoadBattlePokemonPalette414Q')==2
    assert color.count('callba LoadBattleShinyPokemonPalette414Q')==2
    for name in ('engine/battle/experience.asm','engine/items/items.asm','engine/evos_moves.asm'):
        assert (ROOT/name).read_text().count('callba TryLearnSelectedPartyLevelMove414Q')==1
    anim=(ROOT/'engine/battle/animations.asm').read_text()
    assert 'callba RedrawCurrentEnemyBattlePic414Q\n\tjr .done\n.enemyStockHeader\n\tcall GetMonHeader' in anim
    redraw=CODE.split('RedrawCurrentEnemyBattlePic414Q::')[1].split('TryLearnSelectedPartyLevelMove414Q::')[0]
    high=redraw.split('\n.native\n',1)[1].split('ClassifyCurrentEnemyPicture416J::',1)[0]
    assert 'callba PrepareBattleNativeRedraw416U' in high and 'LoadFrontSpriteByMonIndex' not in high
    assert 'predef CopyUncompressedPicToTilemap' in high
    for entry in ('ReadOriginalBattlePaletteIdentity414Q','CopyBattlePalette414Q'):
        body=CODE.split(entry+'::')[1].split('\n    ld [rSVBK],a',2)[1]
        assert not re.search(r'\b(?:push|pop|call|callba|ret|reti|rst)\b',body)
    assert 'jp RequireLegacyTransferSpecies414N' in (ROOT/'engine/species_live_transfer.asm').read_text()
    assert 'NUM_POKEMON    EQU 208' in (ROOT/'constants/pokedex_constants.asm').read_text()


def redraw_model():
    cpu=runtime_model()
    locator=(ROOT/'engine/species_native_catalog.asm').read_text().split('; Native picture locator:',1)[1].split('INCLUDE "data/species_native_catalog.asm"',1)[0]
    append_source(cpu, ';'+locator)
    cpu.vals.update({'wMonHSpriteDim - wMonHeader':10,'wMonHBackSprite - wMonHeader':13,
                     'wSpriteInputPtr':0xc140,'vFrontPic':0x9000,'hStartTileID':0xffa0,
                     'wSpriteFlipped':0xc142,'picBank':0xc143,'picDim':0xc144,
                     'picDest':0xc145,'renderMarker':0xc146})
    append_source(cpu, """UncompressSpriteData::
    ld [picBank],a
    ret
LoadUncompressedSpriteData::
    ld [picDim],a
    ld a,d
    ld [picDest],a
    ret
CopyUncompressedPicToTilemap::
    ld a,2
    ld [renderMarker],a
    ret
LoadFrontSpriteByMonIndex::
    ld a,1
    ld [renderMarker],a
    ret
""")
    return cpu


def test_active_enemy_redraw_uses_actual_full_pointer_and_dimensions():
    cpu=redraw_model()
    for low,ptr,dim in ((1,0x6155,0x55),(2,0x6266,0x66)):
        mem=memory(2,enemy=1);mem[ENEMY]=low
        h=0x5100+(low-1)*0x100
        mem.update({h+10:dim,h+11:ptr&255,h+12:ptr>>8,0xc142:1})
        out=cpu.run('RedrawCurrentEnemyBattlePic414Q',extra_mem=mem); m=out[4]
        assert m[0xc140]|(m[0xc141]<<8)==ptr
        assert (m[0xc143],m[0xc144],m[0xc145],m[0xc146],m[0xc142],m[0xffa0])==(0x72,dim,0x90,2,0,0)
    out=cpu.run('RedrawCurrentEnemyBattlePic414Q',extra_mem={**memory(), ENEMY:1})
    assert out[4][0xc146]==1
    for pages,low in ((0x22,1),(2,3)):
        trace=[]
        out=cpu.run('RedrawCurrentEnemyBattlePic414Q',extra_mem={**memory(pages),ENEMY:low},write_trace=trace)
        assert not trace
