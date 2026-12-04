import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_underground_393a import audit,trace_mode,ROOT,STAGE,MAPS

def test_live_underground():
    assert audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))['maps']==4

def test_direction_and_elevator_active():
    source=(ROOT/STAGE/'runtime.asm').read_text()
    main,switch,store,warehouse=[m[0] for m in MAPS]
    for d in ('UP','DOWN','LEFT','RIGHT'):
        assert trace_mode(source,'JohtoUndergroundMode393A',main,18,6,d)==(2 if d=='UP' else 1)
        assert trace_mode(source,'JohtoUndergroundCarpet393A',warehouse,2,12,d)==(1 if d=='DOWN' else 0)
        for x in (9,10):
            assert trace_mode(source,'JohtoUndergroundMode393A',store,x,4,d)==1
            assert trace_mode(source,'JohtoUndergroundCarpet393A',store,x,4,d)==int(d=='UP')
