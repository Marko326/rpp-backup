"""REF-375R: protect CGB dark-cave UI palette and Gold white-out window timing."""
from pathlib import Path
import pytest
from tools.johto_auto_flash_375n_audit import audit

ROOT = Path(__file__).resolve().parents[2]


def test_ui_does_not_change_johto_dark_source_or_global_dmg_shade():
    src = (ROOT / 'color/vblank.asm').read_text()
    header = src.split('RefreshPalettesPreVBlank:', 1)[1].split('\n.checkSprPalettes', 1)[0]
    assert 'cp PAL_BG_TEXT' in header
    assert 'cp $fe' in header
    assert 'ld d,$e4' in header
    cave = (ROOT / 'color/loadpalettes.asm').read_text()
    assert 'ld b, 7 ; slots 0..6, excluding textbox 7' in cave
    assert 'ld [rBGP]' not in header.split('; REF-375R:', 1)[1].split('\n.checkFadeIdentity375R', 1)[0]
    assert audit(ROOT) == []


def test_yes_sign_is_prepared_at_white_peak_before_scene_fade_in():
    src = (ROOT / 'engine/johto_dark_cave_stage2.asm').read_text()
    yes = src.split('JohtoFlashEntryPrompt375N::', 1)[1].split('\n.close\n', 1)[0]
    ordered = ('call GBFadeOutToWhite', 'call RunPaletteCommand',
               'callab FlashPromptPrepareMapNameSign375Q', 'call GBFadeInFromWhite')
    assert all(left in yes for left in ordered)
    assert [yes.index(x) for x in ordered] == sorted(yes.index(x) for x in ordered)
    assert 'ld [hWY], a' not in yes and 'ld [rWY], a' not in yes
    assert 'ld a, [FadePal6]' not in yes
    assert audit(ROOT) == []


@pytest.mark.parametrize('path, old, new', [
    ('color/vblank.asm', 'cp PAL_BG_TEXT', 'cp PAL_BG_YELLOW'),
    ('color/vblank.asm', 'cp $fe', 'cp $e4'),
    ('color/vblank.asm', 'ld d,$e4', 'ld d,$fe'),
    ('engine/johto_dark_cave_stage2.asm', 'callab FlashPromptPrepareMapNameSign375Q', 'nop'),
])
def test_negative_mutations_rejected(path, old, new):
    src = (ROOT / path).read_text()
    assert old in src
    # The flash first-stage mutation is caught by the source gate, not by
    # matching its cosmetic comment.
    if path == 'color/vblank.asm':
        prefix, remain = src.split('; REF-375R:', 1)
        block, suffix = remain.split('\n.checkFadeIdentity375R', 1)
        assert old in block
        src = prefix + '; REF-375R:' + block.replace(old, new, 1) + '\n.checkFadeIdentity375R' + suffix
    else:
        src = src.replace(old, new, 1)
    assert audit(ROOT, {path: src}), (path, old)
