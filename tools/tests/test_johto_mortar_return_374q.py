"""Gold Mt Mortar return behavior + purposeful regression injections (no ROM)."""
from tools.rpp_version import replace_active_db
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
    ('engine/johto_pilot_runtime.asm','JohtoPilotGateExteriorCollisionAllowed::\n    ld e, 0\n    ; REF-374Q: Kanto local IDs must never trigger a native cave exit.\n    ld a, [wCurMap]\n    cp JOHTO_RUNTIME_MAP_HANDLE\n    ret nz\n    ld a, [wCurRegion]\n    cp MAP_REGION_JOHTO','JohtoPilotGateExteriorCollisionAllowed::\n    ld e, 0\n    ; REF-374Q: Kanto local IDs must never trigger a native cave exit.\n    ld a, [wCurMap]\n    cp JOHTO_RUNTIME_MAP_HANDLE\n    ret nz\n    ld a, [wCurRegion]\n    cp MAP_REGION_KANTO'),
    ('home/overworld.asm','cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jr z,.armJohtoCarpetArrival','cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID\n    jr nz,.armJohtoCarpetArrival'),
    ('data/johto_mount_mortar_stage/mount_mortar_1f_inside_runtime.asm','cp 13\n    jr z, .upperLadders374U','cp 12\n    jr z, .upperLadders374U'),
    ('data/game_version.asm','db "REF-376@"','db "REF-BAD@"'),
])
def test_mutation_rejected(rel,old,new):
    txt=(ROOT/rel).read_text()
    # The release and its next development candidate share this geometry contract.
    assert rel == 'data/game_version.asm' or old in txt, 'mutation must actually change the source'
    with pytest.raises(AssertionError):
        verify(ROOT,{rel:(replace_active_db(txt, new) if rel == 'data/game_version.asm' else txt.replace(old,new,1))})
