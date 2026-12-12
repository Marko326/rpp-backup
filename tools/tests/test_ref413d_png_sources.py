"""Fixed 96-slot build inputs and fail-closed graphic hash verification."""
import json
from pathlib import Path
import shutil
import pytest
from PIL import Image
from tools.johto_png_assets import ATLAS_SOURCES, read_asset, write_asset, source_path
from tools.johto_png_atlas_audit import ROOT, CONTRACT, audit


def test_png_atlas_inventory():
    result = audit(ROOT)
    assert result['png_sources'] == 54
    assert result['historical_graphic_keys'] == 55
    assert result['runtime_atlases'] == 38


def fixture_root(tmp_path):
    # Only copy source files that this resource gate needs; no cached 2bpp.
    for name in set(ATLAS_SOURCES.values()) | {CONTRACT, 'Makefile', '.gitignore'}:
        dest = tmp_path / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, dest)
    for folder in ('data', 'gfx'):
        (tmp_path / folder).mkdir(exist_ok=True)
    c = json.loads((tmp_path / CONTRACT).read_text())
    (tmp_path / 'main.asm').write_text('\n'.join(f'INCBIN "{p}"' for p in c['runtime']) + '\n')
    return tmp_path


@pytest.mark.parametrize('failure', ['pixel','missing','oldbin','trim','incbin'])
def test_resource_gate_fails_closed(tmp_path, failure):
    root = fixture_root(tmp_path)
    old = 'gfx/tilesets/johto_route23.bin'
    png = source_path(root / old)
    if failure == 'pixel':
        raw = bytearray(read_asset(root / old)); raw[0] ^= 1
        write_asset(root / old, raw)
        assert not (root / old).exists()
        assert read_asset(root / old) == raw
        expected = 'PNG encoded hash'
    elif failure == 'missing':
        png.unlink(); expected = None
    elif failure == 'oldbin':
        (root / old).write_bytes(read_asset(root / old)); expected = 'legacy graphics binary'
    elif failure == 'trim':
        p = root / 'Makefile'; p.write_text(p.read_text().replace('gfx/tilesets/johto_route23.2bpp \\\n', '')); expected = 'may be trimmed'
    else:
        p = root / 'main.asm'; p.write_text(p.read_text().replace('gfx/tilesets/johto_route23.2bpp',old)); expected = 'legacy linked graphics'
    if expected is None:
        with pytest.raises(FileNotFoundError): audit(root)
    else:
        with pytest.raises(ValueError, match=expected): audit(root)
