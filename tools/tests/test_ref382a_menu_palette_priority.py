"""Source-path regression for the REF-382 Window palette priority fix.

No ROM build or PPU timing emulation: test the actual gate and producer/consumer
contracts; phone acceptance is needed to identify the real timing failure.
"""
from pathlib import Path
import re
import pytest

ROOT = Path(__file__).resolve().parents[2]


def commands(source):
    return '\n'.join(line.split(';', 1)[0].strip() for line in source.splitlines()
                     if line.split(';', 1)[0].strip())


def section(source, first, last):
    return commands(source.split(first, 1)[1].split(last, 1)[0])


def check_contract(vblank, wram):
    errors = []
    def require(condition, message):
        if not condition:
            errors.append(message)
    pre = section(vblank, 'GbcPrepareVBlank:', 'RefreshPalettesPreVBlank:')
    hook = section(vblank, 'GbcVBlankHook:', 'StatusScreen_UpdatePictureAttributesVBlank:')
    commit = section(vblank, 'RefreshPalettesVBlank:', 'SetColor:')
    require('ld a,[W2_JohtoSeaPaletteActive]\nand a\njr z,.preparePalettes382A\n'
            'ldh a,[H_AUTOBGTRANSFERENABLED]\nand a\njr z,.preparePalettes382A\n'
            'xor a\nld [W2_JohtoSeaPaletteActive],a\ninc a\nld [W2_ForceBGPUpdate],a\n'
            '.preparePalettes382A\ncall RefreshPalettesPreVBlank' in pre,
            'release sea overlay before Window palette conversion, not after commit')
    require('ldh a,[hMapLoadVRAMSafeFlag]\nand a\njr nz,.mapLoadMovingBg376D\n'
            'ldh a,[H_AUTOBGTRANSFERENABLED]\nand a\njr z,.worldAnimation382A\n'
            'ld a,2\nldh [rSVBK],a\nld hl,W2_BgPaletteDataModified\nld a,[hli]\n'
            'or [hl]\njr nz,.skipMovingBgTiles350B\nxor a\nldh [rSVBK],a\n'
            '.worldAnimation382A\ncall JohtoMtMortarAnimateCaveWater374M' in hook,
            'Window BG or OBJ pending skips optional map work; no-pending restores bank 1')
    require('ld hl,W2_DrewRowOrColumn\nld a,[hl]\nand a\njr nz,.pictureAttributes\n'
            'call RefreshPalettesVBlank' in hook,
            'preserve row/column exclusion and real hardware consumer')
    require('.checkScanline\nld a,[rLY]\ncp $97\nret nc\ncp $90\nccf\nret' in commit,
            'preserve scanline cutoff')
    require('call .load8\nxor a\nld [W2_BgPaletteDataModified],a' in commit and
            'call .load8\nxor a\nld [W2_SprPaletteDataModified],a' in commit,
            'only clear palette pending after hardware write')
    addresses = dict(re.findall(r'^(W2_(?:Bg|Spr)PaletteDataModified)\s+EQU\s+\$([0-9a-fA-F]+)', wram, re.M))
    require(len(addresses) == 2 and int(addresses['W2_SprPaletteDataModified'], 16) ==
            int(addresses['W2_BgPaletteDataModified'], 16) + 1, 'adjacent BG/OBJ flag ABI')
    return errors


def sources():
    return (ROOT/'color/vblank.asm').read_text(), (ROOT/'color/wram.asm').read_text()


def test_live_menu_palette_priority_contract():
    assert check_contract(*sources()) == []


@pytest.mark.parametrize('old,new', [
    ('jr nz,.skipMovingBgTiles350B ; bank 2', 'jr z,.skipMovingBgTiles350B ; bank 2'),
    ('or [hl] ; adjacent', 'and [hl] ; adjacent'),
    ('jr z,.worldAnimation382A', 'jr nz,.worldAnimation382A'),
    ('ldh [rSVBK],a ; restore map WRAM', 'nop ; restore map WRAM'),
    ('ld [W2_ForceBGPUpdate],a\n.preparePalettes382A', 'nop\n.preparePalettes382A'),
    ('jr nz,.pictureAttributes', 'jr z,.pictureAttributes'),
    ('cp $97\n\tret nc', 'cp $99\n\tret nc'),
    ('call .load8\n\n\txor a\n\tld [W2_SprPaletteDataModified],a',
     'nop\n\n\txor a\n\tld [W2_SprPaletteDataModified],a'),
])
def test_source_mutations_are_rejected(old,new):
    vb, wr = sources()
    assert old in vb
    assert check_contract(vb.replace(old, new, 1), wr)


def test_nonadjacent_flags_are_rejected():
    vb, wr = sources()
    assert check_contract(vb, wr.replace('EQU $d785', 'EQU $d786', 1))


def test_start_paths_share_palette_consumer_not_party_return_only():
    sub = (ROOT/'engine/menu/start_sub_menus.asm').read_text()
    card = section(sub, 'StartMenu_TrainerInfo:', 'DrawTrainerInfo:')
    assert 'call GBPalWhiteOut' in card and 'call GBPalNormal' in card
    assert 'call WaitForTextScrollButtonPress' in card and 'jp RedisplayStartMenu' in card
    assert 'StartMenuFinishWhiteReturn' not in card
    assert 'callba StartMenuFinishWhiteReturn' in section(sub, 'StartMenu_Pokedex:', 'StartMenu_Pokemon:')
    assert 'callba StartMenuFinishWhiteReturn' in (ROOT/'engine/menu/start_menu.asm').read_text()
    assert 'callba StartMenuFinishWhiteReturn' in (ROOT/'engine/menu/summary_return_helpers.asm').read_text()
