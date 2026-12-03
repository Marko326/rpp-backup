from pathlib import Path
import os,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_silver_cave_385c_live import check

def test_live_silver():
    assert check(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))=={'maps':8,'family_arrivals':16,'registered_routes':19,'direct_connections':2,'hops':84}


def test_open_cave_mouth_cannot_be_blocked(monkeypatch):
    import pytest
    original=Path.read_bytes
    def damaged(path):
        data=original(path)
        if path==ROOT/'data/johto_silver_cave_stage/SilverCaveOutside.385b_land.bin':
            index=12*40+18
            assert data[index]&8
            return data[:index]+bytes([data[index]&~8])+data[index+1:]
        return data
    import johto_silver_cave_385c_live as live
    frozen=live.geometry(ROOT)
    monkeypatch.setattr(live,'geometry',lambda *args: frozen)
    monkeypatch.setattr(Path,'read_bytes',damaged)
    with pytest.raises(ValueError,match='no skill-enabled route between mouths SILVER_CAVE_OUTSIDE'):
        check(ROOT)
