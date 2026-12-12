#!/usr/bin/env python3
"""Audit fixed 96-slot PNG sources without ROM builds or generated 2bpp files."""
import hashlib
import json
import re
from pathlib import Path
from PIL import Image
try:
    from .johto_png_assets import ATLAS_SOURCES, read_asset
    from .johto_png_codec import strict_2bpp
except ImportError:
    from johto_png_assets import ATLAS_SOURCES, read_asset
    from johto_png_codec import strict_2bpp

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = 'tools/johto_png_atlas_contract.json'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def audit(root=ROOT):
    root = Path(root)
    c = json.loads((root / CONTRACT).read_text())
    expected, live = c['png_encoded_sha256'], c['runtime']
    require(set(expected) == set(ATLAS_SOURCES.values()), 'PNG source roster')
    for logical, png in ATLAS_SOURCES.items():
        # The 413A .2bpp keys denote ignored outputs, not frozen source files.
        if logical.endswith('.bin'):
            require(not (root / logical).exists(), 'legacy graphics binary present: ' + logical)
        require(hashlib.sha256(read_asset(root / logical)).hexdigest() == expected[png], 'PNG encoded hash: ' + png)
    for folder in ('data', 'gfx'):
        for path in (root / folder).rglob('*.bin'):
            # These known graphics-specific names must not re-enter the source tree.
            require(not re.search(r'(?:96tiles|\.compact|\.gfx)\.bin$', path.name), 'unregistered graphics binary: ' + str(path))
    linked = set()
    for path in root.rglob('*.asm'):
        text = '\n'.join(line.split(';',1)[0] for line in path.read_text(errors='replace').splitlines())
        for p in re.findall(r'\bINCBIN\s+"([^"]+)"', text):
            require(p not in ATLAS_SOURCES or p.endswith('.2bpp'), 'legacy linked graphics: ' + p)
            if p in live:
                linked.add(p)
    require(linked == set(live), 'linked PNG roster')
    for p, png in live.items():
        require(p == str(Path(png).with_suffix('.2bpp')), 'Make implicit PNG dependency: ' + p)
        require(png in expected, 'unknown live PNG: ' + png)
    make = (root / 'Makefile').read_text().replace('\\\n', ' ')
    require('%.2bpp: %.png' in make and '$(RGBGFX) $(rgbgfx) -o $@ $<' in make, 'missing PNG build rule')
    rules = [line.split(':',1)[0].split() for line in make.splitlines() if line.endswith(': tools/gfx =')]
    no_trim = set(p for row in rules for p in row)
    require(set(live) <= no_trim, '96-slot graphics may be trimmed')
    require('*.2bpp' in (root / '.gitignore').read_text().splitlines(), 'generated 2bpp not ignored')
    return {'status':'PASS_PNG_SOURCE_ONLY', 'png_sources':len(expected), 'historical_graphic_keys':len(ATLAS_SOURCES), 'runtime_atlases':len(live), 'tile_slots':96, 'bytes_per_atlas':1536, 'ROM_built':False}


if __name__ == '__main__':
    print(json.dumps(audit(), ensure_ascii=False))
