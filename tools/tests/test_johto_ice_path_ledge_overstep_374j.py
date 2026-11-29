"""REF-374J: 1F extra forced movement must be rejected BEFORE ICE glide."""
from pathlib import Path
from tools.johto_ice_path_ledge_overstep_374j_audit import audit, SOURCE_HOPS

ROOT = Path(__file__).resolve().parents[2]
LEDGES = 'engine/overworld/ledges.asm'
HOME = 'home/overworld.asm'

def broken(path,old,new,msg):
    source=(ROOT/path).read_text()
    assert old in source, (path,old)
    failures=audit(ROOT,{path:source.replace(old,new,1)})
    assert any(msg in failure for failure in failures),failures

def test_all_ten_hops_gold_two_cell_landings_and_ice_handoff():
    assert audit(ROOT)==[]
    for _,(_,_,_,hops) in SOURCE_HOPS.items():
        for x,y,d in hops:
            dx,dy=(-1,0) if d=='LEFT' else (0,1)
            assert (x+dx,y+dy)!=(x+2*dx,y+2*dy)
            assert (x+3*dx,y+3*dy)!=(x+2*dx,y+2*dy)

def test_original_i_version_missing_1f_guard_would_be_caught():
    broken(LEDGES,
       '    cp JOHTO_ICE_PATH_1F_LOCAL_ID\n    jp z, .icePath1F368D\n    cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID',
       '    cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID',
       '1F MUST route')

def test_wrong_1f_guard_table_is_caught():
    broken(LEDGES,
       '.icePath1F368D\n    ld hl, JohtoIcePath1FGoldHops368D',
       '.icePath1F368D\n    ld hl, JohtoIcePathBlackthornGoldHops368C',
       'SAME Gold hop tables')

def test_b2f_guard_cannot_be_removed_while_fixing_1f():
    broken(LEDGES,
       '    cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\n    jp z, .icePathBlackthorn368C',
       '    cp JOHTO_ICE_PATH_B2F_BLACKTHORN_SIDE_LOCAL_ID\n    ret z',
       '1F MUST route')

def test_stopping_on_wrong_coordinate_is_caught():
    broken(LEDGES,
       '.compare\n    ld a, [wXCoord]\n    cp b',
       '.compare\n    ld a, [wXCoord]\n    inc a\n    cp b',
       'precisely takeoff+2')

def test_third_move_must_be_rejected_by_live_collision():
    broken(HOME, '    jp z, .noCollision\n    scf ; refuse overrun',
           '    jp z, .noCollision\n    and a ; erroneously allow overrun',
           'block third simulated')

def test_jump_requires_active_script_only():
    broken(LEDGES,
           '    bit 7, a\n    ret z ; script ended:',
           '    bit 7, a\n    ret nz ; script ended:',
           'reject movement after simulated inputs')

def test_no_early_sliding_or_disconnected_374i_hook():
    broken('engine/overworld/player_animations.asm',
           'callab JohtoIcePathArmAfterLedge374I',
           'nop ; removed slide handoff',
           'keep REF-374I sliding arm')

def test_jump_table_remains_gold_exact():
    broken(LEDGES,
           'db 35, 16, PLAYER_DIR_LEFT',
           'db 34, 16, PLAYER_DIR_LEFT',
           'original jump directions')

def test_guard_must_still_use_2_cell_delta():
    broken(LEDGES,
           '.left\n    dec b\n    dec b',
           '.left\n    dec b\n    inc b',
           'Gold two-cell RIGHT/LEFT/DOWN')


def test_wrapper_cannot_disconnect_ice_input():
    broken('engine/johto_ice_path_slide_368f.asm',
           '    call JohtoIcePathInjectSlideInput368F',
           '    nop ; call JohtoIcePathInjectSlideInput368F',
           'slide handoff/injection')


def test_home_cannot_disconnect_special_movement():
    broken(HOME, 'callab JohtoOverworldInjectSpecialMovement375B',
           'nop ; callab JohtoOverworldInjectSpecialMovement375B',
           'slide handoff/injection')
