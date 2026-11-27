"""Gold Mt Mortar return behavior + purposeful regression injections (no ROM)."""
from pathlib import Path
import sys
import pytest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_mortar_return_374q_audit import verify


def test_full_mortar_return_contract():
    assert len(verify(ROOT))>=19


@pytest.mark.parametrize('rel,old,new', [
    ('engine/johto_pilot_runtime.asm','cp 5\n    ret nz\n    ld e, D_DOWN','cp 4\n    ret nz\n    ld e, D_DOWN'),
    ('engine/johto_pilot_runtime.asm','\n.mortarSouthCaveArrival374Q\n    ld a, [wYCoord]\n    cp 21\n    ret nz\n    ld e, D_DOWN','\n.mortarSouthCaveArrival374Q\n    ld a, [wYCoord]\n    cp 20\n    ret nz\n    ld e, D_DOWN'),
    ('engine/johto_pilot_runtime.asm','cp JOHTO_RUNTIME_MAP_HANDLE\n    jp nz, .notMortarB1F374O','cp ROUTE_1\n    jp nz, .notMortarB1F374O'),
    ('engine/johto_pilot_runtime.asm','cp MAP_REGION_JOHTO\n    ret nz\n    ld a, [wCurLocalMapID]\n    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID','cp MAP_REGION_KANTO\n    ret nz\n    ld a, [wCurLocalMapID]\n    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID'),
    ('home/overworld.asm','cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jr z,.armJohtoCarpetArrival','cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jr nz,.armJohtoCarpetArrival'),
    ('data/johto_mount_mortar_stage/REF374N_1f_inside_runtime.asm','cp 13\n    jr z, .upperLadders374U','cp 12\n    jr z, .upperLadders374U'),
    ('data/game_version.asm','db "REF-376@"','db "REF-BAD@"'),
])
def test_mutation_rejected(rel,old,new):
    txt=(ROOT/rel).read_text()
    # The release and its next development candidate share this geometry contract.
    if rel == 'data/game_version.asm' and ('db "REF-376@"' in txt or 'db "REF-376P@"' in txt or 'db "REF-376O@"' in txt or 'db "REF-376K@"' in txt):
        old = 'db "REF-376@"' if 'db "REF-376@"' in txt else 'db "REF-376P@"' if 'db "REF-376P@"' in txt else 'db "REF-376O@"' if 'db "REF-376O@"' in txt else 'db "REF-376K@"'
    assert old in txt, 'mutation must actually change the source'
    with pytest.raises(AssertionError):
        verify(ROOT,{rel:txt.replace(old,new,1)})
