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
                            low_fixture(mem);mem.update({0x4114:0,0x4115:0,0x4420:0,0x4421:0});mem.update(dict(enumerate(COLORS,0x5500)))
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
    mem=memory(player=209);low_fixture(mem);mem.update({0x4114:0,0x4115:0,0x4420:0,0x4421:0});mem.update(dict(enumerate(COLORS,0x5500)))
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
                    low_fixture(mem);mem.update({0x4114:0,0x4115:0,0x4420:0,0x4421:0});mem[ENEMY]=species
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


def full_candidate_graphics():
    from test_ref416_battle_headers import candidate_headers
    data,headers=candidate_headers()
    palettes={}
    for i,ident in enumerate(headers):
        ptr=0x6200+16*i
        # Independent normal/shiny sentinels including the full 8-byte payload.
        colors=bytes((i*11+j*17)&255 for j in range(16))
        data.update(enumerate(ptr.to_bytes(2,'little'),0x4100+20*i+16))
        data.update(enumerate(colors,ptr))
        palettes[ident]=(ptr,colors)
    return data,headers,palettes


def test_416u_all_candidate_original_palettes_with_gate_side_shiny_transform():
    data,headers,palettes=full_candidate_graphics()
    cases=0
    for allowed in (False,True):
        cpu=runtime_model()
        if allowed:authorize(cpu)
        for ident in headers:
            high=ident>=256
            for side in (0,1):
                for shiny in (0,1):
                    for active in range(4):
                        pages=active|((4<<side) if high else 0)
                        m=memory(pages,player=ident&255,enemy=ident&255)|data
                        low_fixture(m);m.update(enumerate(COLORS,0x5500))
                        m[FLAGS+1]=(16 if high else 0)|15
                        m[PLAYER_ORIGINAL]=99 # not the actual live slot
                        fn='LoadBattleShinyPokemonPalette414Q' if shiny else 'LoadBattlePokemonPalette414Q'
                        trace=[]
                        out=cpu.run(fn,de=0x3400|side,extra_mem=m,write_trace=trace)[4]
                        good=allowed or ident in (257,258)
                        if not good:want=bytes(m[UNKNOWN+i] for i in range(8))
                        elif ident in (209,257,258):
                            ptr={209:0x5500,257:0x5160,258:0x5260}[ident]+8*shiny
                            want=bytes(m[ptr+i] for i in range(8))
                        else:want=palettes[ident][1][8*shiny:8*shiny+8]
                        assert bytes(out[PAL+side*8+i] for i in range(8))==want
                        assert bytes(out[PAL+(1-side)*8+i] for i in range(8))==b'\xa5'*8
                        assert (out[SVBK],out[IE],out[MOD],out[MARK])==(2,31,1,0x80)
                        assert trace==[(IE,0),(SVBK,1),(SVBK,2),(IE,31),(IE,0),(SVBK,2)]+list(enumerate(want,PAL+side*8))+[(MOD,1),(SVBK,2),(IE,31)]
                        cases+=1
    assert cases==2080


def test_416u_all_candidate_front_routes_share_gate_and_descriptor():
    from test_ref414_battle_identity import HEADER
    data,headers,_=full_candidate_graphics()
    cases=0
    for allowed in (False,True):
        redraw=redraw_model();initial=wild_model()
        if allowed:authorize(redraw);authorize(initial)
        for ident,(adr,header) in headers.items():
            for invalid in (False,True):
                pages=(2 if ident>=256 else 0)|(32 if invalid else 0)
                for cpu,fn in ((redraw,'RedrawCurrentEnemyBattlePic414Q'),(initial,'LoadInitialWildFront415F')):
                    m=(memory(pages,enemy=ident&255) if cpu is redraw else wild_fixture(pages=pages,low=ident&255)[0])|data
                    low_fixture(m);m[ENEMY]=ident&255;m[HEADER]=0xa5
                    sample={209:0x5300,257:0x5100,258:0x5200}.get(ident)
                    if sample:
                        m.update({sample+10:0x65,sample+11:0x5a,sample+12:0x42,sample+27:0x72})
                        header=bytes(m[sample+i] for i in range(28))
                    trace=[]
                    out=cpu.run(fn,de=0x9000,extra_mem=m,write_trace=trace)
                    good=not invalid and (allowed or ident in (257,258))
                    if not good:
                        assert out[3] and not trace and out[4][HEADER]==0xa5
                    else:
                        r=out[4];ptr=int.from_bytes(header[11:13],'little')
                        if cpu is redraw:
                            assert (r[0xc140],r[0xc141],r[0xc143],r[0xc144],r[0xc145],r[0xc146])==(ptr&255,ptr>>8,header[27],header[10],0x90,2)
                            assert bytes(r[HEADER+i] for i in range(28))==header
                        else:
                            assert (r[PIC],r[PIC+1],r[PICBANK],r[DIM],r[DEST],r[DEST+1])==(ptr&255,ptr>>8,header[27],header[10],0,0x90)
                            assert r[HEADER]==0xa5 # first loader is read-only
                    cases+=1
    assert cases==520


def test_416u_corrupt_graphics_no_native_fallback_or_wrong_slot():
    from test_ref414_battle_identity import HEADER
    data,headers,palettes=full_candidate_graphics()
    ident=259;adr,_=headers[ident];row=0x4100+20*43
    # 259 is the third high page directory row.
    assert int.from_bytes(bytes(data[row+i] for i in range(2)),'little')==ident
    redraw=redraw_model();initial=wild_model();palette=runtime_model()
    for cpu in (redraw,initial,palette):authorize(cpu)
    for address,value in ((adr,1),(adr+10,0),(adr+10,0x85),(adr+10,0x58),(adr+12,0x80),(adr+27,0x76),(row,0)):
        for cpu,fn in ((redraw,'RedrawCurrentEnemyBattlePic414Q'),(initial,'LoadInitialWildFront415F')):
            m=(memory(2,enemy=3) if cpu is redraw else wild_fixture(pages=2,low=3)[0])|data|{ENEMY:3,HEADER:0xa5,address:value}
            trace=[]
            out=cpu.run(fn,de=0x9000,extra_mem=m,write_trace=trace)
            assert out[3] and not trace and out[4][HEADER]==0xa5
    # New palette extent must contain both variants, including the exact
    # legal boundary at $7ff0. Invalid palette uses neutral, never a sample.
    for ptr in (0,0x3fff,0x7ff1,0x7fff,0x8000,0xffff):
        m=memory(8,enemy=3)|data|dict(enumerate(ptr.to_bytes(2,'little'),row+16))
        out=palette.run('LoadBattleShinyPokemonPalette414Q',de=0x3401,extra_mem=m)[4]
        assert bytes(out[PAL+8+i] for i in range(8))==bytes(m[UNKNOWN+i] for i in range(8))
        assert bytes(out[PAL+i] for i in range(8))==b'\xa5'*8
    edge=memory(8,enemy=3)|data|{row+16:0xf0,row+17:0x7f}|dict(enumerate(palettes[ident][1],0x7ff0))
    out=palette.run('LoadBattleShinyPokemonPalette414Q',de=0x3401,extra_mem=edge)[4]
    assert bytes(out[PAL+8+i] for i in range(8))==palettes[ident][1][8:]
    for address,value in ((adr,1),(0x5100,1)):
        low=3 if address==adr else 1
        m=memory(8,enemy=low)|data|{address:value}
        out=palette.run('LoadBattlePokemonPalette414Q',de=0x3401,extra_mem=m)[4]
        assert bytes(out[PAL+8+i] for i in range(8))==bytes(m[UNKNOWN+i] for i in range(8))
