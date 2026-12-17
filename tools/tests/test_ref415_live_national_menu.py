"""415X: actual menu window adapters, source model only (not LCD/hardware)."""
import re
from test_ref415_national_status import fixture
from test_ref414_battle_identity import ROOT, append_source
from test_ref414_national_dex import ROW, LAST, MAX
from test_ref414_dex_metadata_live import IE, SVBK

SCROLL, LIMIT, SAVED, VIEW = (0xd04a, 0xd04c, 0xd04e, 0xd050)
LATCH = 0xc033


def model(mode='all', seen=(), owned=()):
    cpu, mem, rows = fixture(mode, seen, owned)
    cpu.vals.update(wNationalDexScroll415X=SCROLL, wNationalDexMax415X=LIMIT,
                    wNationalDexSaved415X=SAVED, wNativeDexView415X=VIEW,
                    wPokedexSavedSelection=LATCH)
    # The existing fixture models callba like CALL. Inject the actual
    # documented trampoline clobbers (A/BC/HL), preserving DE/flags.
    source=(ROOT/'engine/menu/pokedex_window_415x.asm').read_text().split('PlayNationalDexCry415X::')[0]
    targets=set(re.findall(r'\b(?:callba|jpba) (\w+)',source))
    source=re.sub(r'\b(callba|jpba) (\w+)',lambda m: ('call ' if m[1]=='callba' else 'jp ')+'Far415X_'+m[2],source)
    append_source(cpu,source)
    for name in targets:
        append_source(cpu,f'Far415X_{name}::\n ld a,$71\n ld bc,$aaaa\n ld hl,$bbbb\n jp {name}\n')
    native=(ROOT/'engine/species_capture_dex_415h.asm').read_text().split('ReadNativeDexViewIdentity415X::',1)[1]
    append_source(cpu,'ReadNativeDexViewIdentity415X::'+native)
    append_source(cpu,'VisibleCount415X::\n call DexVisibleRows415X\n ld e,b\n ret\n')
    mem.update({IE:0x1f,SVBK:0xf9,ROW:0,LAST:0,MAX:208,LATCH:0})
    mem.update(dict.fromkeys(range(SCROLL,VIEW+2),0))
    return cpu,mem,rows


def word(addr, value):
    return {addr:value&255,addr+1:value>>8}


def getword(mem, addr):
    return mem[addr] | mem[addr+1]<<8


def run(cpu, mem, label, **kw):
    return cpu.run(label,extra_mem=mem,max_steps=100000,**kw)


def test_position_full_width_and_bank_restore():
    cpu,mem,_=model()
    for maximum in (1,6,7,8,208,249,255,256,257,273):
        for desired in (0,1,6,7,8,208,249,255,256,257,273,274,65535):
            for preferred in (0,3,6,7,255):
                m=mem|word(LIMIT,maximum)|{ROW:preferred}
                trace=[]
                out=run(cpu,m,'PositionNationalDexRow415X',de=desired,write_trace=trace)
                target=desired if 1<=desired<=maximum else 1
                scroll=min(max(0,target-1-min(preferred,6)),max(0,maximum-7))
                assert getword(out[4],SCROLL)==scroll
                assert out[4][ROW]==out[4][LAST]==target-1-scroll
                assert out[4][IE]==m[IE] and out[4][SVBK]==m[SVBK]
                assert all(a in {IE,SVBK,ROW,LAST,SCROLL,SCROLL+1} for a,_ in trace)
                assert run(cpu,out[4],'DexSelectedRow415X')[0]==target
                count=run(cpu,out[4],'VisibleCount415X')[1]&255
                assert count==min(7,maximum-scroll)


def test_actual_page_adapter_preserves_word_across_far_call():
    cpu,mem,_=model()
    for maximum in (1,6,7,8,208,255,256,257,273):
        for scroll in sorted({0,max(0,maximum-7),max(0,maximum-8),min(250,max(0,maximum-7))}):
            for row in range(min(7,maximum-scroll)):
                m=mem|word(LIMIT,maximum)|word(SCROLL,scroll)|{ROW:row}
                for direction in ('Left','Right'):
                    out=run(cpu,m,'DexPage'+direction+'415X',de=scroll,hl=0xabcd,b=0xff,a=0xee)
                    if direction=='Left':
                        want=(max(0,scroll-7),row if scroll>=7 else 0)
                    elif maximum<7:want=(0,maximum-1)
                    else:want=(min(scroll+7,maximum-7),6 if scroll+7>=maximum-7 else row)
                    assert (out[1],out[4][ROW],out[3])==(*want,False)
                    assert out[4][IE]==m[IE] and out[4][SVBK]==m[SVBK]
                    written=run(cpu,out[4],'WriteNationalDexScroll415X',de=out[1])[4]
                    assert run(cpu,written,'DexSelectedRow415X')[0]==want[0]+want[1]+1
    for maximum,scroll,row in [(0,0,0),(273,65535,1),(273,0,7),(273,273,0)]:
        out=run(cpu,mem|word(LIMIT,maximum)|{ROW:row},'ValidateNationalDexWindow415X',de=scroll)
        assert out[3] and out[0]==0


def test_real_session_save_restore_and_registration():
    for mode in ('closed','samples','all'):
        _,_,rows=fixture(mode)
        cpu,mem,rows=model(mode,{rows[-1],257},{257})
        maximum=len(rows)
        for saved in (1,208,255,256,273,274,65535):
            m=mem|word(SAVED,saved)|{LATCH:1}
            out=run(cpu,m,'InitNationalDexSession415X')[4]
            target=saved if saved<=maximum else 1
            assert getword(out,LIMIT)==maximum
            status=run(cpu,out,'DexSelectedStatus415X')
            assert status[0]==rows[target-1] and not status[3]
            assert run(cpu,out,'DexSelectedRow415X')[0]==target
            stored=run(cpu,out,'SaveNationalDexSession415X')[4]
            assert getword(stored,SAVED)==target and stored[LATCH]==1
        # Stale full-width word must be ignored after the original title reset.
        out=run(cpu,mem|word(SAVED,256)|{LATCH:0},'InitNationalDexSession415X')[4]
        assert getword(out,SCROLL)==0 and out[ROW]==0
    cpu,mem,_=model('closed',{257},{258})
    out=run(cpu,mem,'InitNationalDexSession415X')[4]
    assert getword(out,LIMIT)==1
    assert run(cpu,out,'DexSelectedStatus415X')[1]==0


def test_native_view_mode_mask_and_legacy_route():
    cpu,mem,_=model('samples',{257,258},{258})
    for species in (257,258):
        for mode in (0,0x8000):
            m=mem|word(VIEW,species|mode)
            out=run(cpu,m,'ReadNativeDexViewIdentity415X')
            assert out[0]==out[1]==species
            assert run(cpu,m,'NativeDexViewBrowse415X')[6][0]==(not bool(mode))
            assert run(cpu,m,'NativeDexViewOwned415X')[6][0]==(species!=258)
    for identity in (0,1,208,209,249,255,256,257,258,65535):
        assert run(cpu,mem,'IsLegacyDexIdentity415X',de=identity)[3]==(1<=identity<=208)


def test_live_ui_wiring_and_reused_drawers():
    menu=(ROOT/'engine/menu/pokedex.asm').read_text()
    window=(ROOT/'engine/menu/pokedex_window_415x.asm').read_text()
    native=(ROOT/'engine/species_capture_dex_415h.asm').read_text()
    main=(ROOT/'main.asm').read_text()
    assert 'SECTION "National Dex Menu 415X", ROMX, BANK[$71]' in main
    assert main.count('INCLUDE "engine/menu/pokedex.asm"')==1
    assert 'call HandleMenuInput' in menu and 'call DrawNationalDexListRow415X' in menu
    assert 'call ShowNationalDexInfo415Y' in menu and 'callba ShowHighRegisteredDex415X' in window
    assert 'callba DexPageRight415X' in menu and 'callba DexPageLeft415X' in menu
    assert 'call IsLegacyDexIdentity415X\n\tjp nc,.loop' in menu # no native habitat alias
    assert 'callba RegionalDexDrawPokedexListBall' in window
    assert 'callba DrawOwnedDexListBall415X' in window and 'callba DrawEmptyDexListBall415X' in window
    assert 'call PrintNumber' in window and 'jp PlaceString' in window
    assert 'call GetStagedSpeciesName414P' not in window and 'callba GetStagedSpeciesName414P' in window
    assert 'call ReadNationalDexStatus415V' in native and 'bit 0,e\n    ret z' in native
    assert native.count('callba DrawPokedexDataFrame415W')==1
    assert 'call NativeDexViewOwned415X\n    jr z,.metricsDone' in native
    assert 'call NativeDexViewOwned415X\n    jr z,.descriptionDone' in native
    assert '[wCapturedMonSpecies]' not in native.split('ShowHighRegisteredDex415X::',1)[1]
    assert '[wPokedexSavedSelection], a' in (ROOT/'engine/menu/main_menu.asm').read_text()


def test_sequential_list_cursor_preserves_registered_order_and_status():
    for mode in ('closed', 'samples', 'all'):
        _, _, rows = fixture(mode)
        seen = set(rows[::3]) | {257, 258}
        owned = set(rows[::5]) | {257, 258}
        cpu, mem, rows = model(mode, seen, owned)
        # Simulate CALLBA's documented A/BC/HL clobbers; DE remains the input.
        append_source(cpu, 'Far415X_InitNationalDexListCursor415Z::\n ld a,$71\n ld bc,$aaaa\n ld hl,$bbbb\n jp InitNationalDexListCursor415Z\n')
        append_source(cpu, 'Far415X_NextNationalDexListCursor415Z::\n ld a,$71\n ld bc,$aaaa\n ld hl,$bbbb\n jp NextNationalDexListCursor415Z\n')
        offsets = sorted({0, min(1, len(rows)), max(0, len(rows) - 7), len(rows)})
        for scroll in offsets:
            initialized = run(cpu, mem, 'Far415X_InitNationalDexListCursor415Z', de=scroll)
            assert initialized[3] is False
            current = initialized[4]
            visible = rows[scroll:scroll + 7]
            for identity in visible:
                out = run(cpu, current, 'Far415X_NextNationalDexListCursor415Z')
                flags = (identity in seen) | ((identity in owned) << 1)
                assert (out[0], out[1], out[3]) == (identity, flags, False)
                assert out[4][IE] == current[IE]
                assert out[4][SVBK] == current[SVBK]
                current = out[4]
            if scroll + len(visible) < len(rows):
                out = run(cpu, current, 'Far415X_NextNationalDexListCursor415Z')
                assert (out[0], out[3]) == (rows[scroll + len(visible)], False)
            else:
                out = run(cpu, current, 'Far415X_NextNationalDexListCursor415Z')
                assert (out[0], out[1], out[3]) == (0, 0, True)

        # Exactly-at-end is valid; beyond-end is rejected and stays exhausted.
        end = run(cpu, mem, 'InitNationalDexListCursor415Z', de=len(rows))
        assert not end[3]
        exhausted = run(cpu, end[4], 'Far415X_NextNationalDexListCursor415Z')
        assert (exhausted[0], exhausted[1], exhausted[3]) == (0, 0, True)
        beyond = run(cpu, mem, 'InitNationalDexListCursor415Z', de=len(rows) + 1)
        assert beyond[3]
        exhausted = run(cpu, beyond[4], 'Far415X_NextNationalDexListCursor415Z')
        assert (exhausted[0], exhausted[1], exhausted[3]) == (0, 0, True)


def test_sequential_cursor_reduces_last_page_table_scans():
    cpu, mem, rows = model('closed')
    append_source(cpu, 'Far415X_NextNationalDexListCursor415Z::\n ld a,$71\n ld bc,$aaaa\n ld hl,$bbbb\n jp NextNationalDexListCursor415Z\n')
    scroll = len(rows) - 7
    initialized = run(cpu, mem, 'InitNationalDexListCursor415Z', de=scroll)
    sequential_scans = initialized[5].count('ResolveRegisteredSpeciesIdentity414A')
    current = initialized[4]
    for _ in range(7):
        out = run(cpu, current, 'Far415X_NextNationalDexListCursor415Z')
        sequential_scans += out[5].count('ResolveRegisteredSpeciesIdentity414A')
        current = out[4]

    repeated_scans = 0
    for row in range(scroll + 1, scroll + 8):
        out = run(cpu, mem, 'RegisteredNationalDexRowStatus415V', de=row)
        assert not out[3]
        repeated_scans += out[5].count('ResolveRegisteredSpeciesIdentity414A')

    # One ordered traversal reaches the last registered row; the old path
    # rescanned from the canonical table head independently for all 7 rows.
    assert sequential_scans <= 273
    assert repeated_scans > sequential_scans * 5


def test_list_cursor_and_detail_mailbox_lifetimes_are_wired_explicitly():
    menu = (ROOT/'engine/menu/pokedex.asm').read_text()
    window = (ROOT/'engine/menu/pokedex_window_415x.asm').read_text()
    rows = (ROOT/'engine/species_national_rows_415p.asm').read_text()
    assert 'callba InitNationalDexListCursor415Z' in menu
    assert 'callba NextNationalDexListCursor415Z' in window
    draw = window.split('DrawNationalDexListRow415X::', 1)[1].split('.badNumber', 1)[0]
    assert 'RegisteredNationalDexRowStatus415V' not in draw
    assert 'ReadNationalDexStatus415V' in rows.split('NextNationalDexListCursor415Z::', 1)[1]
    info = window.split('ShowNationalDexInfo415Y::', 1)[1]
    assert 'callba WriteNativeDexView415Y' in info
    assert 'wNativeDexView415X' in rows.split('InitNationalDexListCursor415Z::', 1)[1]
