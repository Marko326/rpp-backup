"""REF-375J: Gold 1.01 19-tileframe buffered waterfall animation port.

Source/static/model-only; not a Game Boy ROM/VRAM execution proof.
Read the supplied Gold 1.01 archive directly if present in the workspace,
otherwise assert the locally audited Gold frame contract in source.
"""
from tools.rpp_version import version_at_least
from pathlib import Path
import hashlib
import re
import pytest

ROOT = Path(__file__).resolve().parents[2]


def sources():
    return {
        'vb': (ROOT / 'color/vblank.asm').read_text(),
        'w2': (ROOT / 'color/wram.asm').read_text(),
        'loader': (ROOT / 'engine/johto_south_roofs_269.asm').read_text(),
        'menu': (ROOT / 'engine/menu/start_sub_menus.asm').read_text(),
        'moves': (ROOT / 'engine/overworld/field_moves.asm').read_text(),
        'version': (ROOT / 'data/game_version.asm').read_text(),
    }


def inspect(src):
    problems = []
    def ensure(ok, reason):
        if not ok: problems.append(reason)
    code = src['vb'].split('JohtoMtMortarAnimateCaveWater374M:',1)[1].split('; This is the last vblank',1)[0]
    ensure(version_at_least(src['version'], 'REF-375K'), '375K/L/M developer version')
    for token in (
        'cp JOHTO_RUNTIME_MAP_HANDLE', 'cp MAP_REGION_JOHTO',
        'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID',
        'cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID',
        'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID',
        'ld a, [wIsInBattle]', 'ld a, [H_AUTOBGTRANSFERENABLED]',
        'ld a, [hTilesetType]', 'ret nz ; menu/text transfer owns BG VRAM',
        'ld a, [rSVBK]', 'ld [W2_MortarWaterfallSavedSVBK], a',
        'ld a, [W2_MortarWaterfallSavedSVBK]',
        'ld [rSVBK], a', 'cp 19', 'ld [W2_MortarWaterfallAnimPhase], a',
        'ld hl, vTileset + $40 * $10',
        'ld de, W2_MortarWaterfallTileBuffer',
        'ld hl, W2_MortarWaterfallTileBuffer + $e',
        'ld hl, W2_MortarWaterfallTileBuffer',
        'ld de, vTileset + $40 * $10',
        'ld hl, vTileset + $14 * $10', 'and 15',
        'rrca', 'rlca', '.tileRead', '.tileScroll', '.tileWrite',
        'push bc', 'push de', 'push hl', 'pop hl', 'pop de', 'pop bc',
    ):
        ensure(token in code, 'missing: ' + token)
    for step in (8,10,12,14,16):
        ensure('cp '+str(step)+'\n' in code, f'Gold frame {step} not scheduled')
    ensure('cp 8\n    jr z, .tileRead' in code and
           'cp 10\n    jr z, .tileScroll' in code and
           'cp 12\n    jr z, .tileScroll' in code and
           'cp 14\n    jr z, .tileScroll' in code and
           'cp 16\n    jr z, .tileWrite' in code,
           'Gold exact $40 tileframe phase mapping')
    ensure(code.count('cp 19')==2, 'Gold 19-frame wrapping must be enforced both ways')
    ensure(code.count('jr z, .tileScroll')==3, 'Gold must shift buffered tile 3 times')
    ensure(code.index('.tileRead\n') < code.index('.tileScroll\n') < code.index('.tileWrite\n')
           < code.index('.tileFinished\n'), 'Gold read/shift/commit ordering')
    ensure('jr nz, .bufferRow' in code and 'ld b, 7' in code,
           'rotate complete eight rows of 2bpp in buffer')
    ensure('.waterfallRow' not in code and 'ld hl, vTileset + $40 * $10 + $e' not in code,
           'do not directly scroll VRAM tile')
    ensure('ld a, [W2_MortarWaterfallSavedSVBK]' in code and
           code.find('ld a, [W2_MortarWaterfallSavedSVBK]') < code.find('ld a, [wMovingBGTilesCounter2]'),
           'restore WRAM bank 1 before $14 water counter')
    # A Bank 2 switched subroutine cannot CALL, PUSH/POP or RET until restoring
    # bank 1's live stack; there are no mid-branch calls in this path.
    window = code.split('ld [W2_MortarWaterfallSavedSVBK], a',1)[1].split('ld a, [W2_MortarWaterfallSavedSVBK]',1)[0]
    ensure(not re.search(r'^\s*(?:call|callab|callba|push|pop|ret)\b',window,re.M),
           'stack/bank unsafe instruction inside WRAM bank2')
    for token in ('W2_MortarWaterfallAnimPhase     EQU $d7a0',
                  'W2_MortarWaterfallSavedSVBK     EQU $d7a1',
                  'W2_MortarWaterfallTileBuffer    EQU $d7b0',
                  'ASSERT W2_MortarWaterfallTileBuffer + $10 <= W2_DoorwayAttrMapBuffer'):
        ensure(token in src['w2'], 'WRAM2 buffer isolation: '+token)
    post = src['loader'].split('JohtoSouthTilesetGfxFinalizer270::',1)[1].split('JohtoSouthRoofAfterTilesetLoad::',1)[0]
    ensure('callba ApplySnowTilesetGfxPatch' in post and
           'ld [W2_MortarWaterfallAnimPhase], a' in post and
           'jp JohtoSouthRoofAfterTilesetLoad' in post,
           'atlas reload must reset pending buffer before menu/map return')
    ensure('ld a, [rSVBK]' in post and 'ld e, a' in post and
           'ld a, e\n    ld [rSVBK], a' in post,
           'postloader must restore WRAM bank without popping from bank2 stack')
    m=src['menu'].split('\n.waterfall\n',1)[1].split('\n.newBadgeRequired\n',1)[0]
    ensure(m.count('call GBPalWhiteOutWithDelay3')==1 and
           'call RestoreScreenTilesAndReloadTilePatterns' in m and
           'call ReloadMapData' in m and
           'jp CloseTextDisplay' in m,
           'keep 375H Party success whiteout and shared tail-close')
    helper=src['moves'].split('JohtoMortarWaterfallPartyAction375F::',1)[1].split('WantToUseWaterfallTxt:',1)[0]
    ensure('callab JohtoMortarWaterfallStart375B' in helper and
           'call CloseTextDisplay' not in helper,
           'keep 375G Party stack fix')
    return problems


def test_gold_19_tileframe_buffered_pipeline():
    assert inspect(sources()) == []


def rotate_down(tile):
    assert len(tile)==16
    return tile[-2:]+tile[:-2]


def test_gold_reference_19_tileframe_cycle_bitplanes():
    """Gold's Read -> Scroll x3 -> Write, not a frozen tile or a VRAM write per tick."""
    tile = bytes(range(16))
    dst = tile
    for cycle in range(8):
        buf = dst
        for phase in range(19):
            if phase in (10,12,14):
                buf = rotate_down(buf)
            elif phase == 16:
                dst=buf
            elif phase == 8:
                buf=dst
        expected=tile[-((cycle+1)*6 % 16):]+tile[:-((cycle+1)*6 % 16)] if ((cycle+1)*6)%16 else tile
        assert dst == expected
    assert dst == tile # 8 cycles * 3 rows wrap the original 8-row glyph


def test_original_gold_terrain_unchanged():
    r=ROOT/'data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin'
    assert hashlib.sha256(r.read_bytes()).hexdigest()=='f0a285dce772ad5fe098325210768580a558648abc9f7151b05654558530ff80'
    blocks=(ROOT/'gfx/blocksets/johto_dark_cave_violet_gold.bst').read_bytes()
    assert blocks[44*16:45*16] == bytes([0x40])*16


@pytest.mark.parametrize('part,old,new', [
    ('vb','cp 19\n', 'cp 8\n'),
    ('vb','    jr z, .tileScroll\n','    jr nz, .tileScroll\n'),
    ('vb','ld de, W2_MortarWaterfallTileBuffer','ld de, vTileset + $40 * $10'),
    ('vb','ld a, [W2_MortarWaterfallSavedSVBK]','ld a, [W2_MortarWaterfallAnimPhase]'),
    ('vb','    ld de, vTileset + $40 * $10','    ld de, vTileset + $41 * $10'),
    ('vb','    and 15\n    jr nz, .done','    and 7\n    jr nz, .done'),
    ('vb','    ld a, [W2_MortarWaterfallSavedSVBK]','    call DelayFrame\n    ld a, [W2_MortarWaterfallSavedSVBK]'),
    ('loader','    ld [W2_MortarWaterfallAnimPhase], a','    nop'),
    ('menu','call GBPalWhiteOutWithDelay3\n.goBackToMap','nop\n.goBackToMap'),
    ('menu','\tjp CloseTextDisplay\n.newBadgeRequired','\tcall CloseTextDisplay\n.newBadgeRequired'),
])
def test_mutation_caught(part,old,new):
    s=sources()
    assert old in s[part], (part,old)
    s[part]=s[part].replace(old,new) if old == 'cp 19\n' else s[part].replace(old,new,1)
    assert inspect(s), (part,old)


def test_gold_101_local_reference_if_available():
    """Local user-provided Gold 1.01 source is authoritative for frame order."""
    import zipfile
    import os
    gold_root = os.environ.get('GOLD_SOURCE_ROOT') or os.environ.get('JOHTO_GOLD_SOURCE')
    if gold_root:
        data = (Path(gold_root) / 'data/tileset_anims.asm').read_text()
    else:
        archive = ROOT.parent / 'pokegold_1.01.zip'
        if not archive.exists():
            pytest.skip('Original Gold 1.01 archive is an external development reference')
        with zipfile.ZipFile(archive) as z:
            data = z.read('data/tileset_anims.asm').decode('utf-8')
    section = data.split('TilesetDarkCaveAnim:',1)[1].split('TilesetIcePathAnim:',1)[0]
    frames = [line.strip().removeprefix('tileframe ').strip() for line in section.splitlines()
              if line.strip().startswith('tileframe ')]
    assert len(frames) == 19
    assert frames[8].startswith('ReadTileToAnimBuffer') and '$40' in frames[8]
    for i in (10,12,14):
        assert frames[i].startswith('ScrollTileDown')
    assert frames[16].startswith('WriteTileFromAnimBuffer') and '$40' in frames[16]
    assert frames[18].startswith('DoneTileAnimation')
