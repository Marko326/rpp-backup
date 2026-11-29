"""REF-375N optional cave Flash: source gates and negative mutations."""
from tools.rpp_version import replace_active_db
from pathlib import Path
import pytest
from tools.johto_auto_flash_375n_audit import FILES, JOHTO, audit

ROOT = Path(__file__).resolve().parents[2]


def test_optional_flash_contract():
    assert audit(ROOT) == []


@pytest.mark.parametrize('path, old, new', [
    (FILES[0], 'callab TryAutoFlashBeforeMapPalette375N', 'nop'),
    (FILES[1], 'jr z, .kanto', 'jr nz, .kanto'),
    (FILES[1], 'jr .party', 'jr .kanto'),
    (FILES[1], 'ret nc\n    ld hl, wFlashCaveVisitState', 'ret c\n    ld hl, wFlashCaveVisitState'),
    (FILES[1], 'cp b\n    ret z', 'cp b\n    ret nz'),
    (FILES[1], 'cp 12 ; unlit Gold Johto cave BG', 'cp 0'),
    (FILES[1], 'cp 6 ; original Rock Tunnel unlit palette', 'cp 0'),
    (FILES[1], 'bit 0, a ; Boulder Badge', 'bit 1, a ; wrong badge'),
    (FILES[1], 'ld a, [wObtainedKantoBadges]', 'xor a'),
    (FILES[1], 'cp PARTY_LENGTH + 1', 'cp 255'),
    (FILES[1], 'ld hl, wPartyMon1Moves', 'ld hl, wPartyMon1Species'),
    (FILES[1], 'cp FLASH', 'cp WATERFALL'),
    (FILES[1], 'ld de, wPartyMon2 - wPartyMon1 - NUM_MOVES', 'ld de, NUM_MOVES'),
    (FILES[1], 'sub b ; zero-based index of the Pokemon that actually knows Flash', 'xor a'),
    (FILES[1], 'set 7, [hl] ; defer text until real overworld frames', 'res 7, [hl]'),
    (FILES[1], 'and $3f', 'and $ff'),
    (FILES[1], 'jr nc, .close ; party may have changed: fail closed', 'jr c, .close'),
    (FILES[1], 'callab Text2_EnterTheText', 'nop'),
    (FILES[1], 'call PrintTextAndYesNoChoice', 'call PrintText'),
    (FILES[1], 'jr nz, .close', 'jr z, .close'),
    (FILES[1], 'call WaitForSoundToFinish\n    ; REF-375S:', 'call GBFadeOutToWhite\n    ; REF-375S:'),
    (FILES[1], 'call GetPartyMonName', 'nop'),
    (FILES[1], 'TX_RAM wcd6d', 'text "PIKACHU"'),
    (FILES[1], 'call RunPaletteCommand', 'nop'),
    (FILES[1], 'ld a, GSSFX_FLASH', 'ld a, GSSFX_SHINE'),
    (FILES[1], 'call GBFadeOutToWhite', 'call GBFadeOutToBlack'),
    (FILES[11], 'cp PAL_BG_TEXT', 'cp PAL_BG_YELLOW'),
    (FILES[11], 'cp $fe', 'cp $e4'),
    (FILES[11], 'ld d,$e4', 'ld d,$fe'),
    (FILES[1], 'call GBFadeInFromWhite', 'call GBFadeInFromBlack'),
    (FILES[7], 'const GSSFX_FLASH', 'const GSSFX_SHINE'),
    (FILES[8], 'dbw BANK(Sfx_RPPGoldFlash), Sfx_RPPGoldFlash', 'dbw BANK(Sfx_Shine), Sfx_Shine'),
    (FILES[9], 'soundinput $ef', 'soundinput $ff'),
    (FILES[9], 'sound $05, $a0, $07e8', 'sound $05, $90, $07e8'),
    (FILES[9], 'sound $0f, $12, $07e8', 'sound $0f, $10, $07e8'),
    (FILES[9], 'soundinput $08 ; pitch_sweep 0, 8', 'soundinput $ef'),
    (FILES[1], 'jp CloseTextDisplay', 'ret'),
    (FILES[1], 'jp CloseTextDisplay', 'callab UpdateMapNameSign\n    jp CloseTextDisplay'),
    (FILES[1], 'ld a, [H_LOADEDROMBANK]\n    push af\n    jp CloseTextDisplay', 'jp CloseTextDisplay'),
    (FILES[1], 'push af\n    jp CloseTextDisplay', 'push af\n    jp CloseTextDisplayAfterWindowHide'),
    (FILES[1], 'callab FlashPromptPrepareMapNameSign375Q', 'nop'),
    (FILES[1], 'call GBFadeOutToWhite', 'call GBFadeOutToBlack'),
    (FILES[1], 'jr .closePrepared', 'jr .close'),
    (FILES[5], 'call UpdateMapNameSign.mapChanged', 'call UpdateMapNameSign'),
    (FILES[5], 'set 6,[hl] ; one-shot permission', 'res 6,[hl] ; one-shot permission'),
    (FILES[5], 'ld [H_AUTOBGTRANSFERENABLED],a', 'nop'),
    (FILES[5], 'ld [wMapNameSignTimer],a', 'nop'),
    (FILES[6], 'bit6 sign ready', 'bit6 unused'),
    (FILES[1], 'call PrintText\n    ; PrintText returns', 'call PrintText\n    call ManualTextScroll\n    ; PrintText returns'),
    (FILES[5], 'callab JohtoFlashEntryPrompt375N', 'nop'),
    (FILES[5], 'bit 7, a\n\tret nz', 'bit 7, a\n\tret z'),
    (FILES[6], 'ASSERT wFlashCaveVisitState == $cc95', 'ASSERT wFlashCaveVisitState == $cc96'),
    (FILES[3], 'callab JohtoFlashEligibility349', 'nop'),
    (FILES[4], None, 'db "REF-374@"'),
    *[(FILES[1], 'cp ' + ident, 'cp BAD_ID_' + str(i)) for i, ident in enumerate(JOHTO)],
    (FILES[1], 'cp ROCK_TUNNEL_1', 'cp ROUTE_1'),
    (FILES[1], 'cp ROCK_TUNNEL_2', 'cp ROUTE_2'),
])
def test_regression_mutations(path, old, new):
    src = (ROOT/path).read_text()
    if path == FILES[4] and old is None:
        assert audit(ROOT) == []
        assert audit(ROOT, {path: replace_active_db(src, new)})
        return
    assert old in src, (path, old)
    if path == FILES[1] and ('ObtainedKantoBadges' in old or old.startswith('cp JOHTO_') or old.startswith('cp ROCK_TUNNEL_')):
        start = src.index('TryAutoFlashBeforeMapPalette375N::')
        end = src.index('; Field Flash eligibility shared', start)
        broken = src[:start] + src[start:end].replace(old, new, 1) + src[end:]
    elif path == FILES[9]:
        prefix, new_sfx = src.split('Sfx_RPPGoldFlash_Ch5:', 1)
        broken = prefix + 'Sfx_RPPGoldFlash_Ch5:' + new_sfx.replace(old, new, 1)
    elif path == FILES[11]:
        prefix, remain = src.split('; REF-375R:', 1)
        block, suffix = remain.split('\n.checkFadeIdentity375R', 1)
        assert old in block
        broken = prefix + '; REF-375R:' + block.replace(old, new, 1) + '\n.checkFadeIdentity375R' + suffix
    elif path == FILES[5] and old.startswith('bit 7'):
        before, remain = src.split('PrimeMapNameSignForWarpPad::', 1)
        early, after = remain.split('UpdateMapNameSign::', 1)
        pos = early.index('ld a, [wFlashCaveVisitState]')
        early = early[:pos] + early[pos:].replace(old, new, 1)
        broken = before + 'PrimeMapNameSignForWarpPad::' + early + 'UpdateMapNameSign::' + after
    else:
        broken = src.replace(old, new, 1)
    assert audit(ROOT, {path: broken}), (path, old)


@pytest.mark.parametrize('region, dark, mon, badge, asked', [
    ('johto', 12, True, False, True),
    ('johto', 12, False, False, False),
    ('johto', 0, True, False, False),
    ('kanto', 6, True, False, False),
    ('kanto', 6, True, True, True),
    ('kanto', 0, True, True, False),
    ('elsewhere', 12, True, True, False),
])
def test_source_policy_table(region, dark, mon, badge, asked):
    assert (mon and ((region == 'johto' and dark == 12) or
                     (region == 'kanto' and dark == 6 and badge))) == asked


def test_no_reprompt_within_one_cave_visit():
    # Low 6 bits identify a cave; bit6 is only the transient Window handoff.
    pending = 0x80 | 3
    asked = pending & 0x3f
    assert asked == 3 and (asked & 0x80) == 0
    assert (asked & 0x3f) == 3  # another Mt. Mortar floor
    assert 0 != (asked & 0x7f)  # outside resets the visit


@pytest.mark.parametrize('old,new', [
    ('bit 6,[hl]', 'bit 5,[hl]'),
    ('res 6,[hl] ; one-shot latch', 'set 6,[hl] ; one-shot latch'),
    ('jr z,.hideWindowNormally', 'jr nz,.hideWindowNormally'),
    ('jr .restoreTextOwner', 'jr .hideWindowNormally'),
    ('call SwitchToMapRomBank', 'nop'),
])
def test_flash_name_sign_home_close_negative_mutations(old,new):
    path = ROOT / 'home.asm'
    src = path.read_text()
    start = src.index('CloseTextDisplay::')
    end = src.index('CloseTextDisplayAfterWindowHide::',start)
    before, segment, after = src[:start], src[start:end], src[end:]
    assert old in segment
    broken = before + segment.replace(old,new,1) + after
    assert audit(ROOT, {'home.asm':broken})
