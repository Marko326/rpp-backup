from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_silver_cave_385d_alignment import check

def test_shared_grass_bike_contract():
    assert check(ROOT)=={'Route28':80,'SilverCaveOutside':84,'Route23':0}


def test_missing_grass_marker_is_rejected(monkeypatch):
    import pytest
    original=Path.read_text
    def damaged(path,*args,**kwargs):
        text=original(path,*args,**kwargs)
        if path==ROOT/'data/tileset_headers.asm':
            old='JohtoRoute23GFX383E, JohtoDarkCave_Coll, $FF,$FF,$FF,$52, OUTDOOR'
            assert text.count(old)==1
            return text.replace(old,old.replace('$52','$FF'),1)
        return text
    monkeypatch.setattr(Path,'read_text',damaged)
    with pytest.raises(ValueError,match='shared KANTO grass header'):
        check(ROOT)
