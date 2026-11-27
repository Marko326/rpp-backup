"""REF-375G START/Party Waterfall lifecycle and stack-return regressions.

375F froze because a ROMX subroutine CALLed CloseTextDisplay, a tail-only
text-session closer that POPs START's saved bank and JP's to UpdateSprites.
We require the exact already-working Surf/Strength menu-exit lifecycle.
Source-only evidence; not a ROM execution or device proof.
"""
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]


def sources():
    text = (ROOT / 'engine/overworld/field_moves.asm').read_text()
    start = (ROOT / 'engine/menu/start_sub_menus.asm').read_text()
    home = (ROOT / 'home.asm').read_text()
    return {
        'a': text.split('TryWaterfall::', 1)[1].split('JohtoMortarWaterfallMenu375B::', 1)[0],
        'party': text.split('JohtoMortarWaterfallMenu375B::', 1)[1].split('JohtoMortarWaterfallPartyAction375F::', 1)[0],
        'helper': text.split('JohtoMortarWaterfallPartyAction375F::', 1)[1].split('WantToUseWaterfallTxt:', 1)[0],
        'caller': start.split('\n.waterfall\n', 1)[1].split('\n.goBackToMap\n', 1)[0],
        'exit': start.split('\n.goBackToMap\n', 1)[1].split('\n.newBadgeRequired\n', 1)[0],
        'surf': start.split('\n.surf\n', 1)[1].split('\n.strength\n', 1)[0],
        'strength': start.split('\n.strength\n', 1)[1].split('\n.flash\n', 1)[0],
        'prompt': text.split('WantToUseWaterfallTxt:', 1)[1].split('UsedWaterfallTxt:', 1)[0],
        'environment': text.split('HugeWaterfallTxt:', 1)[1].split('WaterfallCannotUseHereTxt:', 1)[0],
        'home_close': home.split('CloseTextDisplayAfterWindowHide::', 1)[1].split('DisplayPokemartDialogue::', 1)[0],
        'home_display': home.split('DisplayTextID::', 1)[1].split('CloseTextDisplay::', 1)[0],
        'version': (ROOT / 'data/game_version.asm').read_text(),
    }


def validate(s):
    errors = []
    def require(cond, reason):
        if not cond:
            errors.append(reason)
    require(any(f'db "{tag}"' in s['version'] for tag in ('REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')), 'current CLEAN REF-374 release version')
    for name in ('a', 'party'):
        marker = '.cannotWaterfall' if name == 'a' else '.notHere'
        fragment = s[name].split('ld hl, UsedWaterfallTxt', 1)[-1].split('\n'+marker+'\n', 1)[0]
        require('ld hl, UsedWaterfallTxt' in s[name] and
                0 <= fragment.find('call PrintText') < fragment.find('call ManualTextScroll'),
                name + ' requires a separate success acknowledgement')
        if name == 'a':
            require('call Text3_DrakesDeception' in fragment,
                    'A-key success must close standalone dialogue')
    require('call Text2_EnterTheText' in s['a'], 'A-key dialogue init remains standalone')
    for forbidden in ('call Text2_EnterTheText', 'call Text3_DrakesDeception',
                      'callab JohtoMortarWaterfallStart375B', 'call CloseTextDisplay'):
        require(forbidden not in s['party'], 'Party text may not ' + forbidden)
    require('callab JohtoMortarWaterfallMenu375B' in s['helper'] and
            'ret nc' in s['helper'], 'helper success/failure uses existing Party text')
    require('callab JohtoMortarWaterfallStart375B' in s['helper'] and
            'scf\n\tret' in s['helper'], 'successful helper arms and returns carry')
    for forbidden in ('call CloseTextDisplay', 'jp CloseTextDisplay',
                      'call ReloadMapData', 'call RestoreScreenTilesAndReloadTilePatterns',
                      'call Text2_EnterTheText'):
        require(forbidden not in s['helper'], 'ROMX must never own START graphics/stack close: ' + forbidden)
    require('callba JohtoMortarWaterfallPartyAction375F' in s['caller'] and
            'jp nc,.loop' in s['caller'], 'Party must return to selection on failure')
    require([line.split(';',1)[0].strip() for line in s['caller'].splitlines() if line.split(';',1)[0].strip()] == ['callba JohtoMortarWaterfallPartyAction375F', 'jp nc,.loop', 'call GBPalWhiteOutWithDelay3'],
            'success must white-out then fall through into standard .goBackToMap')
    require('call RestoreScreenTilesAndReloadTilePatterns' in s['exit'] and
            'call ReloadMapData' in s['exit'] and
            'jp CloseTextDisplay' in s['exit'], 'START owns regular tail close')
    require('jp .goBackToMap' in s['surf'] and
            'jp .goBackToMap' in s['strength'], 'success shares working Surf/Strength exit')
    require('pop af' in s['home_close'] and 'jp UpdateSprites' in s['home_close'],
            'CloseTextDisplay is a bank-consuming non-returning tail close')
    require('push af' in s['home_display'], 'DisplayTextID supplies saved bank for close')
    require('text "Want to use"' in s['prompt'] and 'line "Waterfall?@@"' in s['prompt'],
            'A-key confirmation style')
    require('text "Wow, it\'s a huge"' in s['environment'],
            'unmodified environmental waterfall text')
    return errors


def test_safe_party_text_and_tail_close():
    assert validate(sources()) == []


@pytest.mark.parametrize('section,old,new', [
    ('a', 'call ManualTextScroll', 'nop'),
    ('party', 'call ManualTextScroll', 'nop'),
    ('a', 'call Text3_DrakesDeception', 'nop'),
    ('party', 'ld hl, UsedWaterfallTxt', 'call Text2_EnterTheText\n\tld hl, UsedWaterfallTxt'),
    ('helper', 'callab JohtoMortarWaterfallMenu375B', 'call Text2_EnterTheText\n\tcallab JohtoMortarWaterfallMenu375B'),
    ('helper', 'callab JohtoMortarWaterfallStart375B', 'call CloseTextDisplay\n\tcallab JohtoMortarWaterfallStart375B'),
    ('helper', 'callab JohtoMortarWaterfallStart375B', 'nop'),
    ('caller', 'jp nc,.loop', 'jp nc,.loop\n\tret'),
    ('caller', 'jp nc,.loop', 'jp c,.loop'),
    ('exit', 'jp CloseTextDisplay', 'call CloseTextDisplay'),
    ('exit', 'call ReloadMapData', 'nop'),
    ('prompt', 'Want to use', 'Do you want to use'),
    ('version', 'REF-376@', 'REF-375F@'),
])
def test_mutated_bad_lifecycle_is_rejected(section, old, new):
    s = sources()
    if section == 'version' and any(tag in s['version'] for tag in ('REF-376@', 'REF-376P@', 'REF-376O@', 'REF-376K@')):
        old = next(tag for tag in ('REF-376@', 'REF-376P@', 'REF-376O@', 'REF-376K@') if tag in s['version'])
        new = 'REF-BAD@'
    assert old in s[section], (section, old)
    s[section] = s[section].replace(old, new, 1)
    assert validate(s), (section, old)


def test_regression_375f_frozen_return_exact_pattern_rejected():
    """Reintroduce the 375F CALL closer and the caller RET; both must fail."""
    s = sources()
    s['helper'] = s['helper'].replace('callab JohtoMortarWaterfallStart375B',
                                    'call RestoreScreenTilesAndReloadTilePatterns\n'
                                    '\tcall ReloadMapData\n\tcall CloseTextDisplay\n'
                                    '\tcallab JohtoMortarWaterfallStart375B')
    s['caller'] += '\n\tret\n'
    errors = validate(s)
    assert any('ROMX must never' in err for err in errors)
    assert any('fall through' in err for err in errors)
