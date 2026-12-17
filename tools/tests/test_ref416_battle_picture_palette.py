"""416J source-model routes, not linked ROM or CGB picture/palette rendering."""
from test_ref414_battle_runtime import (runtime_model, redraw_model, memory,
    PAL, MOD, MARK, IE, SVBK, UNKNOWN, PLAYER_ORIGINAL, ENEMY_ORIGINAL)
from test_ref414_battle_identity import PAGES, PARTY, FLAGS, ENEMY
from test_ref416_low_creation import low_fixture
from test_ref415_wild_enemy import model as wild_model, fixture as wild_fixture, PIC, DIM, DEST, PICBANK

# Real RGB555 words from the staged Chikorita record.
COLORS=bytes.fromhex('ff7ff53283020000ff7ffd32da010000')


def authorize(cpu):
    cpu.labels['ResolveRegisteredSpeciesIdentity414A']=cpu.labels['DecodeCandidateSpeciesIdentity414A']


def test_low_original_palette_gate_and_live_slot_not_temporary_species2():
    for allowed in (False,True):
        cpu=runtime_model()
        if allowed: authorize(cpu)
        for side in (0,1):
            for shiny in (0,1):
                for current in range(4):
                    for species in (209,210,249,250,255):
                        for invalid in (0,16<<side):
                            mem=memory(current|invalid,player=species,enemy=species)
                            low_fixture(mem);mem.update(dict(enumerate(COLORS,0x5500)))
                            mem[FLAGS+1]=15 # move bits do not select a species page
                            mem[PLAYER_ORIGINAL]=1 # menu/animation scratch is stale
                            fn='LoadBattleShinyPokemonPalette414Q' if shiny else 'LoadBattlePokemonPalette414Q'
                            trace=[];out=cpu.run(fn,de=0x3400|side,extra_mem=mem,write_trace=trace)[4]
                            ok=allowed and species==209 and not invalid
                            expected=COLORS[8*shiny:8*shiny+8] if ok else bytes(mem[UNKNOWN+i] for i in range(8))
                            assert bytes(out[PAL+side*8+i] for i in range(8))==expected
                            assert bytes(out[PAL+(1-side)*8+i] for i in range(8))==b'\xa5'*8
                            assert (out[SVBK],out[IE],out[MOD],out[MARK])==(2,31,1,0x80)
                            assert trace==[(IE,0),(SVBK,1),(SVBK,2),(IE,31),(IE,0),(SVBK,2)]+list(enumerate(expected,PAL+side*8))+[(MOD,1),(SVBK,2),(IE,31)]


def test_low_player_palette_rejects_corrupt_native_slot_and_ignores_menu_native_scratch():
    cpu=runtime_model();authorize(cpu)
    mem=memory(player=209);low_fixture(mem);mem.update(dict(enumerate(COLORS,0x5500)))
    mem[FLAGS+1]=0;mem[PLAYER_ORIGINAL]=209
    for address,value in ((FLAGS+1,16),(FLAGS+1,32),(PARTY+8+44,210),(0xc139,6),(PARTY,1),(0x5300,1)):
        out=cpu.run('LoadBattlePokemonPalette414Q',de=0x3400,extra_mem=mem|{address:value})[4]
        assert bytes(out[PAL+i] for i in range(8))==bytes(mem[UNKNOWN+i] for i in range(8))
        assert out[MARK]==0x80
    # A legacy live slot remains legacy even if the menu's Species2 is native.
    out=cpu.run('LoadBattlePokemonPalette414Q',de=0x3400,extra_mem=memory(player=1)|{PLAYER_ORIGINAL:209})[4]
    assert out[MARK]==1 and out[MOD]==0


def test_low_enemy_front_initial_and_redraw_share_gate_and_pointer():
    for allowed in (False,True):
        redraw=redraw_model();initial=wild_model()
        if allowed:
            authorize(redraw);authorize(initial)
        for species in (209,210,249,250,255):
            for pages in (0,1,4,32):
                for cpu,fn in ((redraw,'RedrawCurrentEnemyBattlePic414Q'),(initial,'LoadInitialWildFront415F')):
                    mem=memory(pages,enemy=species) if cpu is redraw else wild_fixture(pages=pages,low=species)[0]
                    low_fixture(mem);mem[ENEMY]=species
                    trace=[];out=cpu.run(fn,de=0x9000,extra_mem=mem,write_trace=trace)[4]
                    ok=allowed and species==209 and pages!=32
                    if not ok:
                        assert not trace
                    elif cpu is redraw:
                        assert (out[0xc140],out[0xc141],out[0xc143],out[0xc144],out[0xc145],out[0xc146])==(0x34,0x41,0x72,0x55,0x90,2)
                    else:
                        assert (out[PIC],out[PIC+1],out[PICBANK],out[DIM],out[DEST],out[DEST+1])==(0x34,0x41,0x72,0x55,0,0x90)
        # A nonzero native header sentinel must not reach either renderer.
        for cpu,fn in ((redraw,'RedrawCurrentEnemyBattlePic414Q'),(initial,'LoadInitialWildFront415F')):
            mem=memory(enemy=209) if cpu is redraw else wild_fixture(pages=0,low=209)[0]
            low_fixture(mem);mem[ENEMY]=209;mem[0x5300]=1
            trace=[];cpu.run(fn,de=0x9000,extra_mem=mem,write_trace=trace)
            assert not trace
