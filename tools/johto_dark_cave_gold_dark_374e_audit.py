#!/usr/bin/env python3
"""REF-374E Dark Cave CGB Gold darkness, isolated from player/Kanto (source audit only).

This does not build ROMs or prove visual timing. Requires source-level guards
for the two active Johto Dark Cave IDs, Flash state, and Gold exact RGB5 data.
"""
from __future__ import annotations
try:
    from .rpp_version import version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import version_at_least
import argparse
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
SPRITE = 'color/sprites.asm'
BG = 'color/loadpalettes.asm'

def audit(root: Path=ROOT, overrides:dict[str,str]|None=None, gold:Path|None=None):
    overrides=overrides or {}
    def read(x): return overrides.get(x, (root/x).read_text())
    sprites=read(SPRITE)
    bg=read(BG)
    fade=read('home/fade.asm')
    version=read('data/game_version.asm')
    c=0
    def chk(cond, name):
        nonlocal c
        if not (cond):
            raise AssertionError(name)
        c+=1
    chk(version_at_least(version, 'REF-374E'), 'development version REF-374E/F/G')
    chk('FadePalJohtoDark349:: db %11111110, %11100100, %11100100' in fade,
        'must preserve dark BG / bright player OBP, no global OBP dimming')
    chk('cp JOHTO_DARK_CAVE\n\tjr z, .gotPaletteList' in sprites and
        'call LoadSpritePaletteData\n\t; REF-374E:' in sprites and
        'jp ApplyJohtoUnlitDarkCaveRockPalette374E' in sprites,
        'Dark Cave sprite palette must select night colors + rock patch after load')
    rock = sprites.split('ApplyJohtoUnlitDarkCaveRockPalette374E:',1)[1].split('LoadAttackSpritePalettes:',1)[0]
    chk(all(f'cp {s}' in rock for s in ('JOHTO_RUNTIME_MAP_HANDLE','MAP_REGION_JOHTO','JOHTO_DARK_CAVE',
          'JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID','JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID'))
        and 'cp 12 ; unlit only' in rock and 'jr nz, .done' in rock,
        'rock darkness must fail closed on map/region/ID/unlit')
    chk('W2_SprPaletteData + PAL_OW_ROCK * 8' in rock and 'ld b, 8' in rock and
        'ld [W2_ForceOBPUpdate], a' in rock and
        bool(re.search(r'\.goldRockDark\s*;[^\n]*\n\s*RGB 1,1,2\s+RGB 0,0,0\s+RGB 0,0,0\s+RGB 0,0,0',rock)),
        'Gold ROCK four RGB5 slots only; force OBJ refresh')
    chk('call ApplyJohtoUnlitDarkCaveBGP374E' in bg and
        bg.index('call ApplyJohtoUnlitDarkCaveBGP374E') < bg.index('ApplyJohtoUnlitDarkCaveBGP374E:'),
        'BG helper must be called when source tileset palettes are reloaded')
    bgh = bg.split('ApplyJohtoUnlitDarkCaveBGP374E:',1)[1].split('; Gold gfx/tilesets/roofs.pal',1)[0]
    chk(all(f'cp {s}' in bgh for s in ('JOHTO_RUNTIME_MAP_HANDLE','MAP_REGION_JOHTO','JOHTO_DARK_CAVE',
          'JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID','JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID'))
        and 'cp 12' in bgh, 'BG helper limited to unlit active Johto cave')
    chk('W2_BgPaletteData + 4' in bgh and 'ld b, 7 ; slots 0..6' in bgh and
        'cp PAL_BG_YELLOW' in bgh and
        bool(re.search(r'ld a, \$21\s+ld \[hli\], a\s+ld a, \$08',bgh)) and
        bool(re.search(r'ld a, \$de\s+ld \[hli\], a\s+ld a, \$2b',bgh)) and
        'rept 7' in bgh and 'ld [W2_ForceBGPUpdate], a' in bgh,
        'Gold darkness BGP FE color2 remap, yellow exact RGB5 $2bde, text slot isolated')
    chk('push bc ; saved in the current WRAM bank' in rock and
        'ld c, a ; keep the bank in a CPU register' in rock and
        'ld a, c\n\tld [rSVBK], a\n\tpop bc\n\tret' in rock and
        'push de ; only pop after restoring' in bgh and
        'ld d, a ; D stores the original bank' in bgh and
        'ld a, d\n\tld [rSVBK], a\n\tpop de\n\tret' in bgh,
        'banked WRAM stack must be restored to original bank BEFORE pop/ret')
    chk('cp ROCK_TUNNEL_1' in read('home/overworld.asm') and
        'FadePal2:: db %11111110, %11111110, %11111110' in fade,
        'Kanto Rock Tunnel darkness branch stays independent')
    if gold:
        pal=(gold/'gfx/overworld/npc_sprites.pal').read_text()
        tile=(gold/'gfx/tilesets/bg_tiles.pal').read_text()
        chk('RGB 01,01,02, 00,00,00, 00,00,00, 00,00,00 ; rock' in pal and
            'RGB 30,30,11, 00,00,00, 00,00,00, 00,00,00 ; yellow' in tile,
            'exact Gold dark palette references')
    return c

def negatives(root=ROOT,gold=None):
    originals={r:(root/r).read_text() for r in (SPRITE,BG,'home/fade.asm')}
    cases=[
        (SPRITE,'cp 12 ; unlit only','cp 0 ; wrong bright state'),
        (SPRITE,'W2_SprPaletteData + PAL_OW_ROCK * 8','W2_SprPaletteData + PAL_OW_RED * 8'),
        (SPRITE,'RGB 1,1,2\n\tRGB 0,0,0','RGB 31,31,31\n\tRGB 0,0,0'),
        (BG,'cp PAL_BG_YELLOW','cp PAL_BG_BROWN'),
        (BG,'ld a, $de\n\tld [hli], a','ld a, $21\n\tld [hli], a'),
        (BG,'ld b, 7 ; slots 0..6','ld b, 8 ; incorrectly recolors textbox'),
        ('home/fade.asm','FadePalJohtoDark349:: db %11111110, %11100100, %11100100',
          'FadePalJohtoDark349:: db %11111110, %11111110, %11111110'),
    ]
    for filename,old,new in cases:
        if not (old in originals[filename]):
            raise AssertionError((filename,old))
        ov={filename:originals[filename].replace(old,new,1)}
        try: audit(root,ov,gold)
        except AssertionError: pass
        else: raise AssertionError('Mutation escaped source gate: '+filename+': '+old)
    return len(cases)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--gold-root',type=Path)
    args=ap.parse_args()
    good=audit(args.root,gold=args.gold_root)
    neg=negatives(args.root,args.gold_root)
    print(f'PASS REF-374E dark cave Gold darkness: {good} structural/Gold checks; {neg} negative mutations blocked')
if __name__=='__main__':main()
