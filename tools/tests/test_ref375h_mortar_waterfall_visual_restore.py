"""REF-375H: match established Party Surf/Strength visual restore on Waterfall.

This proves the source code invokes the same success-only whiteout before the
shared map graphics reload, NOT that CGB/DMG runtime graphics have been tested.
"""
from pathlib import Path
import hashlib
import pytest

ROOT = Path(__file__).resolve().parents[2]
MAPDIR = ROOT / 'data/johto_mount_mortar_stage'
# Exact, unedited REF-375G user-supplied Gold map bytes.
GOLD_HASHES = {
    'MountMortar1FOutside.gold_roles.bin': 'f0a285dce772ad5fe098325210768580a558648abc9f7151b05654558530ff80',
    'MountMortar1FOutside.gold.blk': '6720581db24c9d5886cd39dcd1cb1ee632a65551574bbc24e45a177616d435ef',
}


def parts():
    start = (ROOT / 'engine/menu/start_sub_menus.asm').read_text()
    effects = (ROOT / 'engine/overworld/field_moves.asm').read_text()
    def take(label, end):
        return start.split('\n'+label+'\n', 1)[1].split('\n'+end+'\n', 1)[0]
    return {
        'waterfall': take('.waterfall', '.goBackToMap'),
        'restore': take('.goBackToMap', '.newBadgeRequired'),
        'surf': take('.surf', '.strength'),
        'strength': take('.strength', '.flash'),
        'flash': take('.flash', '.dig'),
        'party': effects.split('JohtoMortarWaterfallPartyAction375F::',1)[1].split('WantToUseWaterfallTxt:',1)[0],
        'a': effects.split('TryWaterfall::',1)[1].split('JohtoMortarWaterfallMenu375B::',1)[0],
    }


def check(s):
    errors = []
    def req(v, why):
        if not v:
            errors.append(why)
    section=s['waterfall']
    success=section.split('callba JohtoMortarWaterfallPartyAction375F',1)[-1]
    req('callba JohtoMortarWaterfallPartyAction375F' in section,
        'Party calls existing banked helper')
    req(success.count('call GBPalWhiteOutWithDelay3')==1,
        'exactly one successful whiteout')
    req(success.index('jp nc,.loop') < success.index('call GBPalWhiteOutWithDelay3')
        if 'jp nc,.loop' in success and 'call GBPalWhiteOutWithDelay3' in success else False,
        'failure returns to Party before whiteout')
    req(section.strip().endswith('call GBPalWhiteOutWithDelay3'),
        'success falls through directly from whiteout to shared restore')
    req('call GBPalWhiteOutWithDelay3' in s['surf'] and
        'call GBPalWhiteOutWithDelay3' in s['strength'] and
        'call GBPalWhiteOutWithDelay3' in s['flash'],
        'matches established successful moves')
    req('call RestoreScreenTilesAndReloadTilePatterns' in s['restore'] and
        'call ReloadMapData' in s['restore'] and
        'jp CloseTextDisplay' in s['restore'],
        'keep START-owned map restore and non-returning close')
    for forbidden in ('CloseTextDisplay', 'ReloadMapData', 'RestoreScreenTilesAndReloadTilePatterns'):
        req(forbidden not in s['party'], 'ROMX helper cannot own '+forbidden)
    req('call GBPalWhiteOutWithDelay3' not in s['a'],
        'A-key stable text lifecycle remains separate')
    return errors


def test_success_whiteout_matches_surf_strength():
    assert check(parts())==[]


@pytest.mark.parametrize('section,old,new', [
    ('waterfall','\tcall GBPalWhiteOutWithDelay3','\tnop'),
    ('waterfall','\tcall GBPalWhiteOutWithDelay3','\tcall GBPalWhiteOutWithDelay3\n\tcall GBPalWhiteOutWithDelay3'),
    ('waterfall','\tjp nc,.loop\n','\tcall GBPalWhiteOutWithDelay3\n\tjp nc,.loop\n'),
    ('waterfall','\tjp nc,.loop','\tjp c,.loop'),
    ('restore','jp CloseTextDisplay','call CloseTextDisplay'),
    ('party','callab JohtoMortarWaterfallStart375B','call ReloadMapData\n\tcallab JohtoMortarWaterfallStart375B'),
])
def test_unsafe_visual_restore_mutation_is_detected(section,old,new):
        s=parts()
        assert old in s[section]
        s[section]=s[section].replace(old,new,1)
        assert check(s)


def test_gold_waterfall_top_and_bottom_terrain_unchanged():
    for name,expected in GOLD_HASHES.items():
        assert hashlib.sha256((MAPDIR/name).read_bytes()).hexdigest()==expected
    a=(MAPDIR/'MountMortar1FOutside.gold_roles.bin').read_bytes()
    assert len(a)==40*36
    assert a.count(9)==48
    for y in range(18,24):
        for x in range(16,24):
            assert a[y*40+x]==9
    for y in (17,24):
        for x in range(16,24):
            assert a[y*40+x]==2


def test_gold_water_graphics_water_only_and_waterfall_outline_preserved():
    vb=(ROOT/'color/vblank.asm').read_text()
    body=vb.split('JohtoMtMortarAnimateCaveWater374M:',1)[1].split('; This is the last vblank',1)[0]
    for tag in ('cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
                'ld a, [H_AUTOBGTRANSFERENABLED]',
                'ld hl, vTileset + $14 * $10'):
        assert tag in body
    assert 'ld hl, vTileset + $40 * $10 + $e' not in body
    assert '.waterfallRow' not in body
    assert 'ld de, W2_MortarWaterfallTileBuffer' in body
    assert 'ld de, vTileset + $40 * $10' in body
    assert 'ld b, 7' in body and '.bufferRow' in body
    assert 'and 15' in body
    assert 'call JohtoMtMortarAnimateCaveWater374M' in vb
    # The native 96-tile PNG must remain untouched; it supplies the stable waterfall glyph and moving water.
    png=(ROOT/'gfx/tilesets/johto_dark_cave_violet_gold.png')
    assert png.is_file() and png.stat().st_size > 100
