try:
    from tools.johto_png_assets import read_asset, write_asset
except ImportError:
    from johto_png_assets import read_asset, write_asset
import json, os, sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_battle_tower_facade_410d import ROOT,ST,audit,build


def test_reviewed_facade():
    report=audit()
    assert report['original_slots']==121 and report['slots']==96
    assert report['changed_metatile_ids']==[8,9,11,14,15,18,21,23,26,27]
    assert report['changed_tile_positions']==156


def test_exact_reference_replay():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref:pytest.skip('verified reference root required')
    report=audit(ROOT,ref)
    assert report['gold_water_rgb']==[[31,31,31],[8,12,31],[1,4,31],[7,7,7]]


@pytest.mark.parametrize('bad',['Outside.gfx.bin','Outside.meta.bin','Outside.palette.asm','color/data/map_palette_sets.asm'])
def test_reject_graphics_or_palette_mutation(tmp_path,bad):
    files=[ST/'manifest.json',*(ST/n for n in ['Outside.gfx.bin','Outside.meta.bin','Outside.palette.asm']),Path('color/data/map_palette_sets.asm'),Path('color/data/map_palettes.asm')]
    for f in files:
        p=tmp_path/f;p.parent.mkdir(parents=True,exist_ok=True);write_asset(p, read_asset(ROOT/f))
    if bad.startswith('color/'):
        p=tmp_path/bad;s=p.read_text();s=s.replace('JOHTO_GOLD_DUNGEON_DAY_WATER','OUTDOOR_BLUE');p.write_text(s)
    else:
        p=tmp_path/ST/bad;data=bytearray(read_asset(p));data[0]^=1;write_asset(p, data)
    with pytest.raises(AssertionError):audit(tmp_path)
