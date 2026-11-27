"""Reproduce REF-374R trapped DOWN movement from GBPK-INPUT-LOG positions."""
import sys
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_mortar_south_boundary_374s_audit import verify,RUNTIME,INSIDE,VERSION

def test_video_matched_gold_floor_cells_and_boundary():
    assert len(verify(ROOT))>=15

@pytest.mark.parametrize('old,new',[
 ('cp 27 * 2 - 1','cp 18 * 2 - 1'),
 ('cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jr nz, .darkCaveNormalSouthEdge374S',
  'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID\n    jr nz, .darkCaveNormalSouthEdge374S'),
 ('jr nz, .darkCaveNormalSouthEdge374S','jr z, .darkCaveNormalSouthEdge374S'),
 ('cp JOHTO_DARK_CAVE_HEIGHT * 2 - 1','cp 27 * 2 - 1'),
 ('jp nc, .closed\n    ret\n.darkCaveNormalSouthEdge374S',
  'jp c, .closed\n    ret\n.darkCaveNormalSouthEdge374S'),
])
def test_mutated_south_guard_is_rejected(old,new):
    blob=(ROOT/RUNTIME).read_bytes()
    assert old.encode() in blob
    with pytest.raises(AssertionError):
        verify(ROOT,{RUNTIME:blob.replace(old.encode(),new.encode(),1)})

@pytest.mark.parametrize('x,y',[(11,43),(10,42),(8,39),(6,39)])
def test_video_floor_to_floor_corruption_is_rejected(x,y):
    b=bytearray((ROOT/INSIDE).read_bytes());i=(y+1)*40+x
    assert b[i]==0
    b[i]=1
    with pytest.raises(AssertionError):verify(ROOT,{INSIDE:bytes(b)})

def test_old_ref374r_version_is_not_misrepresented_as_fix():
    v=(ROOT/VERSION).read_bytes()
    marker = b'db "REF-376@"' if b'db "REF-376@"' in v else b'db "REF-376P@"' if b'db "REF-376P@"' in v else b'db "REF-376O@"' if b'db "REF-376O@"' in v else (b'db "REF-376K@"' if b'db "REF-376K@"' in v else b'db "REF-374@"')
    assert marker in v
    with pytest.raises(AssertionError):verify(ROOT,{VERSION:v.replace(marker,b'db "REF-BAD@"',1)})
