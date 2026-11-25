"""REF-375S: Flash Yes sign is swapped at ALL-WHITE, not after fade-in."""
from pathlib import Path
import pytest
from tools.johto_auto_flash_375n_audit import audit

ROOT = Path(__file__).resolve().parents[2]
CAVE = 'engine/johto_dark_cave_stage2.asm'


def section(src):
    return src.split('JohtoFlashEntryPrompt375N::',1)[1].split('\n.question',1)[0]


def test_yes_white_peak_prepared_name_sign_while_no_keeps_direct_transition():
    s = section((ROOT/CAVE).read_text())
    yes = s.split('\n.close\n',1)[0]
    no = s.split('\n.close\n',1)[1].split('\n.closePrepared\n',1)[0]
    assert yes.index('call GBFadeOutToWhite') < yes.index('call RunPaletteCommand')
    assert yes.index('call RunPaletteCommand') < yes.index('callab FlashPromptPrepareMapNameSign375Q') < yes.index('call GBFadeInFromWhite')
    assert 'ld [hWY], a' not in yes and 'ld [rWY], a' not in yes
    assert 'callab FlashPromptPrepareMapNameSign375Q' in no
    assert 'call GBFadeOutToWhite' not in no
    assert 'jr .closePrepared' in yes
    assert audit(ROOT) == []


@pytest.mark.parametrize('old,new', [
    ('    callab FlashPromptPrepareMapNameSign375Q\n    call GBFadeInFromWhite',
     '    call GBFadeInFromWhite\n    callab FlashPromptPrepareMapNameSign375Q'),
    ('    call GBFadeOutToWhite',
     '    call GBFadeOutToBlack'),
    ('    callab FlashPromptPrepareMapNameSign375Q\n    call GBFadeInFromWhite',
     '    nop\n    call GBFadeInFromWhite'),
    ('    jr .closePrepared\n.close',
     '    jr .close\n.close'),
    ('    call GBFadeInFromWhite\n    jr .closePrepared',
     '    call GBFadeInFromWhite\n    ld a,SCREEN_HEIGHT_PIXELS\n    ld [rWY],a\n    jr .closePrepared'),
    ('    callab FlashPromptPrepareMapNameSign375Q\n.closePrepared',
     '    nop\n.closePrepared'),
])
def test_negative_wrong_handoff_is_detected(old,new):
    source=(ROOT/CAVE).read_text()
    assert old in source
    corrupt=source.replace(old,new,1)
    assert audit(ROOT,{CAVE:corrupt}),old


def test_window_latch_guard_is_owned_by_original_renderer_and_home():
    s=(ROOT/'engine/overworld/map_name_sign.asm').read_text()
    handoff=s.split('FlashPromptPrepareMapNameSign375Q::',1)[1].split('UpdateMapNameSign::',1)[0]
    assert 'call UpdateMapNameSign.mapChanged' in handoff
    assert 'set 6,[hl]' in handoff
    assert 'callab UpdateMapNameSign' not in handoff
    home=(ROOT/'home.asm').read_text()
    close=home.split('CloseTextDisplay::',1)[1].split('CloseTextDisplayAfterWindowHide::',1)[0]
    assert 'res 6,[hl]' in close and 'jr z,.hideWindowNormally' in close
    assert audit(ROOT) == []
