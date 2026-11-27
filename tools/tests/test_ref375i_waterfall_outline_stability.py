"""Historical 375I regression: do NOT freeze the Gold waterfall.
375J replaces the removed direct-VRAM scroll with Gold's buffered animation.
Source-only checks; they do not emulate Game Boy VRAM/VBlank.
"""
from pathlib import Path
import hashlib
import re
import pytest

ROOT = Path(__file__).resolve().parents[2]


def body(text):
    return text.split('JohtoMtMortarAnimateCaveWater374M:', 1)[1].split('; This is the last vblank', 1)[0]


def checks(vblank, menu, field_moves):
    b = body(vblank)
    errors = []
    def require(ok, msg):
        if not ok:
            errors.append(msg)
    require('cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID' in b and
            'cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID' in b and
            'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID' in b and
            'cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID' in b, 'scope must include Mount Mortar and Whirl Islands B2F only')
    require('ld a, [H_AUTOBGTRANSFERENABLED]' in b and
            'ld a, [wIsInBattle]' in b and
            'ld a, [hTilesetType]' in b, 'VBlank safety guards stay')
    require('ld hl, vTileset + $40 * $10 + $e' not in b and
            '.waterfallRow' not in b and
            'ld de, W2_MortarWaterfallTileBuffer' in b and
            'ld de, vTileset + $40 * $10' in b and
            'ld [W2_MortarWaterfallAnimPhase], a' in b,
            'Gold waterfall must animate through a WRAM buffer, not freeze or edit VRAM in place')
    require('ld hl, vTileset + $14 * $10' in b and
            'rrca' in b and 'rlca' in b and 'and 15' in b,
            'ordinary cave water must keep 16-frame motion')
    hook = '\n'.join(line.split(';',1)[0].strip() for line in vblank.split('GbcVBlankHook:',1)[1].split('; If necessary, copy palettes',1)[0].splitlines() if line.split(';',1)[0].strip())
    require('call JohtoMtMortarAnimateCaveWater374M' in vblank and
            'call JohtoMtMortarAnimateCaveWater374M\ncall JohtoSeaAnimationMap376D' in hook,
            'Gold cave waterfall animation runs first in the VBlank moving-tile hook')
    section = menu.split('\n.waterfall\n', 1)[1].split('\n.goBackToMap\n',1)[0]
    shared = menu.split('\n.goBackToMap\n', 1)[1].split('\n.newBadgeRequired\n', 1)[0]
    require('callba JohtoMortarWaterfallPartyAction375F' in section and
            'jp nc,.loop' in section and
            section.count('call GBPalWhiteOutWithDelay3') == 1,
            'Party Waterfall success/failure and whiteout unchanged')
    require('call RestoreScreenTilesAndReloadTilePatterns' in shared and
            'call ReloadMapData' in shared and 'jp CloseTextDisplay' in shared,
            'Party uses proven START close path')
    party = field_moves.split('JohtoMortarWaterfallPartyAction375F::',1)[1].split('WantToUseWaterfallTxt:',1)[0]
    require('callab JohtoMortarWaterfallStart375B' in party and
            'call CloseTextDisplay' not in party and 'call ReloadMapData' not in party,
            'Party ROMX does not own map restore or text close')
    a = field_moves.split('TryWaterfall::', 1)[1].split('; REF-375F:',1)[0]
    require('call Text3_DrakesDeception' in a and
            'callab JohtoMortarWaterfallStart375B' in a,
            'A-key path remains unchanged')
    return errors


def sources():
    return ((ROOT/'color/vblank.asm').read_text(),
            (ROOT/'engine/menu/start_sub_menus.asm').read_text(),
            (ROOT/'engine/overworld/field_moves.asm').read_text())


def test_stable_gold_waterfall_and_shared_field_move_exit():
    assert checks(*sources()) == []


def test_gold_data_unchanged():
    content = (ROOT/'gfx/tilesets/johto_dark_cave_violet_gold.png').read_bytes()
    assert len(content)>100
    roles = (ROOT/'data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin').read_bytes()
    assert hashlib.sha256(roles).hexdigest() == 'f0a285dce772ad5fe098325210768580a558648abc9f7151b05654558530ff80'
    assert roles.count(9)==48
    blocks = (ROOT/'gfx/blocksets/johto_dark_cave_violet_gold.bst').read_bytes()
    assert blocks[44*16:45*16] == bytes([0x40])*16


@pytest.mark.parametrize('which,old,new', [
    ('vblank','    ld de, W2_MortarWaterfallTileBuffer',
      '    ld de, vTileset + $40 * $10'),
    ('vblank','    and 15\n    jr nz, .done','    and 7\n    jr nz, .done'),
    ('vblank','    ld hl, vTileset + $14 * $10','    ld hl, vTileset + $40 * $10'),
    ('menu','call GBPalWhiteOutWithDelay3\n.goBackToMap','nop\n.goBackToMap'),
    ('menu','\tjp CloseTextDisplay\n.newBadgeRequired','\tcall CloseTextDisplay\n.newBadgeRequired'),
    ('field','callab JohtoMortarWaterfallStart375B', 'call CloseTextDisplay'),
])
def test_regression_mutations_detected(which,old,new):
    vb,menu,field = sources()
    parts={'vblank':vb,'menu':menu,'field':field}
    assert old in parts[which]
    parts[which]=parts[which].replace(old,new,1)
    assert checks(parts['vblank'],parts['menu'],parts['field'])
