import sys,os
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_park_contest_407a import audit, ROOT, K, P, S

def test_live_contest():
    assert audit()['registered_gold']==222

@pytest.mark.parametrize('file,old,new,err',[
 ('data/johto_park_runtime_286.asm','db 19, 33, 0, JOHTO_REGISTERED_WARP_SELECTOR','db 19, 33, 1, JOHTO_REGISTERED_WARP_SELECTOR','return warp objects'),
 ('engine/johto_pilot_runtime.asm',f'MAP_REGION_JOHTO, {S}, 0, MAP_REGION_JOHTO, {P}',f'MAP_REGION_JOHTO, {S}, 0, MAP_REGION_JOHTO, {K}','unauthorized contest ingress'),
 ('engine/johto_south_geometry.asm',f'cp {K}\n    jp z, .NationalPark','cp $ff\n    jp z, .NationalPark','shared physical dispatch'),
 ('engine/johto_south_portals.asm','\n.park\n    ld a, [wPlayerDirection]\n    cp PLAYER_DIR_RIGHT','\n.park\n    ld a, [wPlayerDirection]\n    cp PLAYER_DIR_LEFT','exact outward direction'),
 ('engine/menu/options_menu.asm','db MUSIC_GBP_GSC_BUG_CATCHING_CONTEST ; slot223','db MUSIC_GBP_GSC_NATIONAL_PARK ; slot223','distinct contest music'),
])
def test_reject_mutation(file,old,new,err):
    text=(ROOT/file).read_text();assert old in text
    with pytest.raises(AssertionError,match=err):audit(overrides={file:text.replace(old,new,1)})
