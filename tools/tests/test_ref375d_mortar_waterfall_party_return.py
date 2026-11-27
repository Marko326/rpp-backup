"""REF-375G Party Waterfall successful return via the proven menu tail.

375F introduced CALL CloseTextDisplay inside a far-call helper. That closer
POP's the saved bank and never returns normally. Guard this structural ABI and
preserve the existing location, badge and move checks. Source-only audit.
"""
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]


def scopes():
    party = (ROOT / 'engine/menu/start_sub_menus.asm').read_text()
    effects = (ROOT / 'engine/overworld/field_moves.asm').read_text()
    cave = (ROOT / 'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm').read_text()
    lookup = (ROOT / 'engine/menu/text_box.asm').read_text()
    return {
        'success': party.split('\n.waterfall\n', 1)[1].split('\n.goBackToMap\n', 1)[0],
        'exit': party.split('\n.goBackToMap\n', 1)[1].split('\n.newBadgeRequired\n', 1)[0],
        'helper': effects.split('JohtoMortarWaterfallPartyAction375F::', 1)[1].split('WantToUseWaterfallTxt:', 1)[0],
        'a': effects.split('TryWaterfall::', 1)[1].split('JohtoMortarWaterfallMenu375B::', 1)[0],
        'party': effects.split('JohtoMortarWaterfallMenu375B::', 1)[1].split('JohtoMortarWaterfallPartyAction375F::', 1)[0],
        'effects': effects,
        'cave': cave,
        'lookup': lookup.split('GetMonFieldMoves:', 1)[1].split('FieldMoveDisplayData:', 1)[0],
        'version': (ROOT / 'data/game_version.asm').read_text(),
    }


def validate(s):
    errors = []
    def need(ok, why):
        if not ok:
            errors.append(why)
    need(any(f'db "{tag}"' in s['version'] for tag in ('REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')), 'current CLEAN REF-374 release label')
    need('callba JohtoMortarWaterfallPartyAction375F' in s['success'], 'Party dispatch to ROMX helper')
    need('jp nc,.loop' in s['success'], 'Failure returns to Party without closing')
    need([line.split(';',1)[0].strip() for line in s['success'].splitlines() if line.split(';',1)[0].strip()] == ['callba JohtoMortarWaterfallPartyAction375F', 'jp nc,.loop', 'call GBPalWhiteOutWithDelay3'], 'Success must white-out then fall through to standard close')
    need('call RestoreScreenTilesAndReloadTilePatterns' in s['exit'] and
         'call ReloadMapData' in s['exit'] and 'jp CloseTextDisplay' in s['exit'],
         'Existing START map restore and tail-close preserved')
    need('callab JohtoMortarWaterfallMenu375B' in s['helper'] and 'ret nc' in s['helper'],
         'Location and Party failure gate')
    need('callab JohtoMortarWaterfallStart375B' in s['helper'], 'Success arms waterfall')
    for forbidden in ('call CloseTextDisplay', 'jp CloseTextDisplay',
                      'call ReloadMapData', 'call RestoreScreenTilesAndReloadTilePatterns'):
        need(forbidden not in s['helper'], 'No ROMX partial closure: ' + forbidden)
    need('callab JohtoMortarWaterfallStart375B' not in s['party'], 'No arm in text helper')
    need('call Text2_EnterTheText' not in s['party'], 'No nested overworld text init')
    need('call Text3_DrakesDeception' not in s['party'], 'No duplicate text close')
    need('callab JohtoMortarWaterfallStart375B' in s['a'], 'A-button still arms climb')
    need('ld d, WATERFALL\n\tcall HasPartyMove' in s['a'], 'A-button move gate')
    need('callab JohtoMortarWaterfallTarget375B' in s['a'] and
         'callab JohtoMortarWaterfallTarget375B' in s['party'], 'Both check exact Gold tile')
    need('scf\n\tret' in s['party'] and 'scf\n\tret' in s['helper'], 'Success via carry')
    need('JohtoMortarWaterfallBadgeAllowed375B' not in s['effects'], 'Waterfall badge-free')
    need('cp WATERFALL' in s['lookup'] and 'cp MAP_REGION_JOHTO' in s['lookup'] and
         'jr nz, .nextMove' in s['lookup'], 'Kanto Party hides only Waterfall')
    need('cp 9 ; Gold WATERFALL only' in s['cave'] and
         'cp 2 ; Waterfall is entered from the Surf state only' in s['cave'],
         'Gold terrain / Surf gate')
    return errors


def test_party_standard_tail_and_badge_free_contract():
    assert validate(scopes()) == []


@pytest.mark.parametrize('section,old,new', [
    ('success', 'callba JohtoMortarWaterfallPartyAction375F', 'callba JohtoMortarWaterfallMenu375B'),
    ('success', 'jp nc,.loop', 'jp c,.loop'),
    ('success', 'jp nc,.loop', 'jp nc,.loop\n\tret'),
    ('exit', 'jp CloseTextDisplay', 'call CloseTextDisplay'),
    ('exit', 'call RestoreScreenTilesAndReloadTilePatterns', 'nop'),
    ('exit', 'call ReloadMapData', 'nop'),
    ('helper', 'callab JohtoMortarWaterfallStart375B', 'call CloseTextDisplay\n\tcallab JohtoMortarWaterfallStart375B'),
    ('helper', 'callab JohtoMortarWaterfallStart375B', 'nop'),
    ('a', 'ld d, WATERFALL', 'ld d, SURF'),
    ('party', 'scf\n\tret', 'and a\n\tret'),
    ('lookup', 'cp MAP_REGION_JOHTO', 'cp MAP_REGION_KANTO'),
    ('cave', 'cp 9 ; Gold WATERFALL only', 'cp 2 ; ordinary water'),
])
def test_missing_guard_is_detected(section, old, new):
    s = scopes()
    assert old in s[section]
    s[section] = s[section].replace(old, new, 1)
    assert validate(s), (section, old)


@pytest.mark.parametrize('entry', ['a', 'party'])
def test_badge_gate_regression_rejected(entry):
    s = scopes()
    s['effects'] += '\ncallab JohtoMortarWaterfallBadgeAllowed375B\n'
    assert validate(s)
