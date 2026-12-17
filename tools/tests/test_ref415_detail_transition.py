"""415Y: execute actual detail handoff and common navigator; no LCD simulation."""
import re
from test_ref415_live_national_menu import model, run, word, getword, VIEW
from test_ref414_battle_identity import ROOT, append_source
from test_ref414_national_dex import CURRENT
from test_ref414_dex_metadata_live import IDENT, IE, SVBK, OWN, SEEN, EXTRA

KEY, NEXT, ROUTE = 0xc740, 0xc741, 0xc743


def far_source(cpu, source):
    # Actual Bankswitch consumes A, BC, HL; DE and flags are the interface.
    targets=set(re.findall(r'\b(?:callba|jpba|callab) (\w+)',source))
    source=re.sub(r'\b(callba|jpba|callab) (\w+)',lambda m: ('jp ' if m[1]=='jpba' else 'call ')+'FarY_'+m[2],source)
    append_source(cpu,source)
    for name in targets:
        append_source(cpu,f'FarY_{name}::\n ld a,$71\n ld bc,$aaaa\n ld hl,$bbbb\n jp {name}\n')


def transition_model(mode, seen):
    cpu,mem,rows=model(mode,seen,seen)
    cpu.vals.update({'A_BUTTON':1,'D_UP | D_DOWN':0xc0,'wTestKey':KEY,
                     'wTestNext':NEXT,'wTestRoute':ROUTE})
    legacy=(ROOT/'engine/menu/pokedex_info.asm').read_text().split('PokedexData_TryStepSeen::',1)[1]
    native=(ROOT/'engine/species_capture_dex_415h.asm').read_text().split('NativeDexBrowseInput415Y::',1)[1].split('; Reuse the same interrupt-safe',1)[0]
    far_source(cpu,'PokedexData_TryStepSeen::'+legacy+'\nNativeDexBrowseInput415Y::'+native)
    append_source(cpu,'PokedexData_ReadInternalInput::\n ld a,[wTestKey]\n ld e,a\n ret\n')
    mem.update({KEY:0,ROUTE:0,**word(NEXT,0)})
    return cpu,mem,rows


def test_legacy_step_handoff_and_same_page_behavior():
    for mode in ('closed','samples'):
        _,_,rows=model(mode)
        seen=set(rows[::9])|{257,258,rows[-1]}
        cpu,mem,rows=transition_model(mode,seen)
        visible=[s for s in rows if s in seen]
        for i,s in enumerate(visible):
            if s>208:continue
            for key,delta in ((0x40,-1),(0x80,1)):
                m=mem|{CURRENT:s,IDENT:s}|word(VIEW,0)
                out=run(cpu,m,'PokedexData_TryStepSeen',de=key)
                target=visible[i+delta] if 0<=i+delta<len(visible) else 0
                assert out[3]==bool(target)
                assert out[4][IDENT]==(target if 0<target<=208 else s)
                assert getword(out[4],VIEW)==(0x4000|target if target>208 else 0)
                if target:assert out[1]>>8==int(target>208)
                assert out[4][IE]==m[IE] and out[4][SVBK]==m[SVBK]
                assert all(out[4][a]==m[a] for a in range(OWN,SEEN+26))
                assert all(out[4][a]==m[a] for a in range(EXTRA,EXTRA+74))


def test_native_browse_navigation_and_key_priority():
    _,_,rows=model('samples')
    seen=set(rows)|{257,258}
    cpu,mem,rows=transition_model('samples',seen)
    for s in (257,258):
        idx=rows.index(s)
        for key in (0,1,2,3,0x40,0x80,0x41,0x82):
            m=mem|{KEY:key}|word(VIEW,0x8000|s)
            out=run(cpu,m,'NativeDexBrowseInput415Y')
            if key&2:assert out[3] and getword(out[4],VIEW)==0x8000|s
            elif key&1:assert not out[3] and not out[6][0] and getword(out[4],VIEW)==0x8000|s
            elif key:
                target=rows[idx+(-1 if key&0x40 else 1)]
                assert out[3] and getword(out[4],VIEW)==0x4000|target
            else:assert not out[3] and out[6][0] and getword(out[4],VIEW)==0x8000|s
            assert out[4][IE]==m[IE] and out[4][SVBK]==m[SVBK]
            assert all(out[4][a]==m[a] for a in range(OWN,SEEN+26))
            assert all(out[4][a]==m[a] for a in range(EXTRA,EXTRA+74))
    # Unregistered high Seen bits must not produce any transition.
    cpu,mem,rows=transition_model('samples',{257,280})
    for key in (0x40,0x80):
        m=mem|{KEY:key}|word(VIEW,0x8101)
        out=run(cpu,m,'NativeDexBrowseInput415Y')
        assert not out[3] and out[6][0] and getword(out[4],VIEW)==0x8101


def test_dispatcher_consumes_mailbox_and_returns_final_identity():
    cpu,mem,_=transition_model('samples',{1,257,258})
    source=(ROOT/'engine/menu/pokedex_window_415x.asm').read_text().split('ShowNationalDexInfo415Y::',1)[1]
    far_source(cpu,'ShowNationalDexInfo415Y::'+source)
    # Rendering stubs: queue a single transition on first visit, then exit.
    # Real dispatcher, banking, mailbox, and return identity code execute.
    append_source(cpu,'''ShowPokedexDataInternal::
 ld a,[wd11e]
 ld [wTestRoute],a
 jr TestDexMaybeTransition415Y
ShowHighRegisteredDex415X::
 ld a,d
 ld [wTestRoute],a
 set 7,d
 call WriteNativeDexView415Y
 ld a,$ee
 ld [wd11e],a ; native renderer may use old scratch; never infer return from it
TestDexMaybeTransition415Y::
 ld hl,wTestNext
 ld e,[hl]
 inc hl
 ld d,[hl]
 ld a,d
 or e
 ret z
 xor a
 ld [hl],a
 dec hl
 ld [hl],a
 jp QueueNationalDexTransition415Y
GBPalWhiteOut::
 ret
LoadPokedexTilePatterns::
 ret
''')
    for start,target in ((1,257),(257,1),(257,258),(258,257),(1,0),(257,0)):
        m=mem|word(VIEW,0x4102)|word(NEXT,target)
        out=run(cpu,m,'ShowNationalDexInfo415Y',de=start)
        assert out[1]==(target or start)
        last=target or start
        assert getword(out[4],VIEW)==(last|0x8000 if last>208 else last)
        assert out[4][IE]==m[IE] and out[4][SVBK]==m[SVBK]


def test_actual_wiring_keeps_capture_separate():
    menu=(ROOT/'engine/menu/pokedex.asm').read_text()
    window=(ROOT/'engine/menu/pokedex_window_415x.asm').read_text()
    legacy=(ROOT/'engine/menu/pokedex_info.asm').read_text()
    native=(ROOT/'engine/species_capture_dex_415h.asm').read_text()
    assert 'call ShowNationalDexInfo415Y' in menu
    assert 'callba ReadNationalDexWord415X\n    pop de\n    bit 6,h' in window
    assert 'bit 0,d ; full identity transition queued' in legacy
    assert 'callba StepNationalDexInfo415Y' in legacy and 'call StepNationalDexInfo415Y' in native
    assert 'call ManualTextScroll ; preserve capture one-shot behavior' in native
    assert native.count('call NativeDexBrowseInput415Y')==3
    assert 'call NativeDexViewBrowse415X\n    jr z,.waitExit' in native
    assert 'callba PokedexData_ReadInternalInput' in native
