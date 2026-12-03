from pathlib import Path
import os,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_silver_cave_385c_live import check

def test_live_silver():
    assert check(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))=={'maps':4,'family_arrivals':6,'registered_routes':9,'direct_connections':2,'hops':56}


def test_cave_mouth_cannot_be_reopened(monkeypatch):
    import pytest
    original=Path.read_bytes
    def damaged(path):
        data=original(path)
        if path==ROOT/'data/johto_silver_cave_stage/SilverCaveOutside.385.road_land.bin':
            index=12*40+18
            assert not data[index]&8
            return data[:index]+bytes([data[index]|8])+data[index+1:]
        return data
    monkeypatch.setattr(Path,'read_bytes',damaged)
    with pytest.raises(ValueError,match='385 cave-mouth collision closure'):
        check(ROOT)
