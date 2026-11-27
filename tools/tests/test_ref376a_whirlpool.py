from pathlib import Path
import os
import sys
import pytest
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from tools.johto_whirlpool_376a_audit import audit, ENGINE, WEST, FIELD, MENU, LOOKUP, ROLES

def test_whirlpool_source():
    assert audit(ROOT) == []

def test_gold_reference():
    gold=os.getenv('GOLD_SOURCE_ROOT')
    if not gold:
        pytest.skip('Gold 1.01 source unavailable')
    assert audit(ROOT, Path(gold)) == []

@pytest.mark.parametrize('path,old,new', [
    (ENGINE,'cp JOHTO_ROUTE_41_LOCAL_ID','cp JOHTO_ROUTE_40_LOCAL_ID'),
    (ENGINE,'db 22, 12','db 23, 12'),
    (ENGINE,'cp 2\n    jr nz, .no','cp 0\n    jr nz, .no'),
    (ENGINE,'cp $07','cp $36'),
    (ENGINE,'ld d, WHIRLPOOL','ld d, SURF'),
    (ENGINE,'jr nz, .closeUnchanged','jr z, .closeUnchanged'),
    (ENGINE,'ld [hl], $36','ld [hl], $35'),
    (WEST,'cp $36 ; Gold','cp $35 ; Gold'),
    (FIELD,'callab TryJohtoWhirlpool376A\n\tret z','callab TryJohtoWhirlpool376A\n\tret nz'),
    (MENU,'callba JohtoWhirlpoolParty376A\n\tjp nc,.loop','callba JohtoWhirlpoolParty376A\n\tjp c,.loop'),
    (LOOKUP,'db WHIRLPOOL, $0B, $09','db WHIRLPOOL, $0A, $09'),
    (WEST,'db 4 ; four original Whirl Islands mouths','db 3 ; four original Whirl Islands mouths'),
])
def test_negative_mutations(path,old,new):
    source=(ROOT/path).read_text()
    assert old in source
    assert audit(ROOT,overrides={path:source.replace(old,new,1)})

def test_uncleared_role_grid_must_remain_static():
    roles=bytearray((ROOT/ROLES).read_bytes()); roles[12*50+22]=2
    assert audit(ROOT,overrides={ROLES:bytes(roles)})


@pytest.mark.parametrize('path,old,new', [
    (ENGINE, 'ld [wJohtoWhirlpoolPending], a\n    scf', 'ld [wJohtoWhirlpoolPending], a\n    ld [hl], $36\n    scf'),
    (ENGINE, 'callab Text2_EnterTheText\n    pop bc', 'nop\n    pop bc'),
    (ENGINE, 'call WaitForSoundToFinish\n    callab RedrawMapView', 'callab RedrawMapView\n    call WaitForSoundToFinish'),
    (ENGINE, 'ld [wJohtoWhirlpoolPending], a\n    ld a, [wPartyCount]', 'nop\n    ld a, [wPartyCount]'),
    ('engine/overworld/clear_variables.asm', 'ld hl, wWhichTrade', 'ld hl, wStandingOnWarpPadOrHole'),
    ('engine/johto_ice_path_slide_368f.asm', 'cp JOHTO_ROUTE_41_LOCAL_ID', 'cp JOHTO_ROUTE_40_LOCAL_ID'),
    ('wram.asm', 'ASSERT wJohtoWhirlpoolPending == $cd55', 'ASSERT wJohtoWhirlpoolPending == $cc94'),
    ('engine/johto_ice_path_slide_368f.asm', 'callab JohtoWhirlpoolResume376D', 'callab JohtoIcePathInjectSlideInput368F'),
    ('color/vblank.asm', 'cp 104 ; 8 Gold ticks', 'cp 52 ; 8 Gold ticks'),
    ('color/vblank.asm', 'ld [W2_BgPaletteDataBuffer + PAL_BG_WATER * 8], a', 'ld [rBGPD], a'),
    ('color/vblank.asm', 'ld [W2_ForceBGPUpdate], a\n.done', 'nop\n.done'),
    ('color/vblank.asm', 'ld de, vTileset + $14 * $10', 'ld de, vTileset + $15 * $10'),
])
def test_ref376d_performance_and_water_regression(path,old,new):
    source=(ROOT/path).read_text()
    # Match the new sea writer specifically: earlier Mortar code also uses water.
    if path=='color/vblank.asm':
        start=source.index('JohtoSeaAnimationMap376D:')
        assert old in source[start:]
        changed=source[:start]+source[start:].replace(old,new,1)
    else:
        assert old in source
        changed=source.replace(old,new,1)
    assert audit(ROOT,overrides={path:changed})


def test_gold_sea_phase_model():
    # 8 ticks, 13 slots. Quadrants loop twice while the water uses 4 frames.
    phase=[divmod(i,13) for i in range(104)]
    assert [tick//2 for tick,slot in phase if slot==0]==[0,0,1,1,2,2,3,3]
    assert [tick%4 for tick,slot in phase if slot==6]==[0,1,2,3,0,1,2,3]
    assert [min(tick//2,4-tick//2) for tick,slot in phase if slot==3 and tick%2==0]==[0,1,2,1]


@pytest.mark.parametrize('path,old,new', [
    (WEST,'cp $07 ; uncleared Whirlpool','cp $08 ; uncleared Whirlpool'),
    (WEST,'jr z, .whirlpoolWater376E','jr nz, .whirlpoolWater376E'),
    (WEST,'cp 2\n    jr nz, .unchanged376A','cp 0\n    jr nz, .unchanged376A'),
    ('engine/johto_ice_path_slide_368f.asm','callab JohtoWhirlpoolForceAfterStep376E','nop'),
    (ENGINE,'call JohtoWhirlpoolBlockAhead376A.find','call JohtoWhirlpoolBlockAhead376A'),
    (ENGINE,'cp $07\n    ret nz','cp $36\n    ret nz'),
    (ENGINE,'lb de, -1, 0','lb de, 1, 0'),
    (ENGINE,'jp nz, .cancel','jp z, .cancel'),
    (ENGINE,'ld c, 16\n    call JohtoWhirlpoolSpinFrames376E','ld c, 8\n    call JohtoWhirlpoolSpinFrames376E'),
    (ENGINE,'ld c, 8\n    call JohtoWhirlpoolSpinFrames376E','ld c, 16\n    call JohtoWhirlpoolSpinFrames376E'),
    (ENGINE,'call AdvancePlayerSprite\n    call AdvancePlayerSprite','call AdvancePlayerSprite'),
    (ENGINE,'ld [wSpriteStateData1 + 2], a\n    push bc\n    call DelayFrame','push bc\n    call DelayFrame\n    ld [wSpriteStateData1 + 2], a'),
    (ENGINE,'and 3\n    jr nz, .frame','and 7\n    jr nz, .frame'),
    (ENGINE,'ld b, SPRITE_FACING_RIGHT\n    jr .frame','ld b, SPRITE_FACING_LEFT\n    jr .frame'),
    (ENGINE,'ld [hJoyHeld], a\n    ld [hJoyPressed], a','nop\n    ld [hJoyPressed], a'),
])
def test_ref376e_forced_movement_regression(path,old,new):
    source=(ROOT/path).read_text()
    assert old in source
    assert audit(ROOT,overrides={path:source.replace(old,new,1)})

@pytest.mark.parametrize('x,y', [(22,12),(42,24),(6,30),(28,48)])
@pytest.mark.parametrize('dx,dy', [(0,1),(0,-1),(-1,0),(1,0)])
def test_whirlpool_return_geometry(x,y,dx,dy):
    roles=(ROOT/ROLES).read_bytes()
    source=(x-dx,y-dy)
    if dx:
        assert roles[source[1]*50+source[0]] == 1
        return
    assert roles[source[1]*50+source[0]] == 2
    assert roles[y*50+x] == 1  # static mask; live $07 Surf override only
    # Two normal RPP pixel updates per frame over Gold's 8-frame return.
    pos=(x*16,y*16)
    for _ in range(8):
        pos=(pos[0]-2*dx,pos[1]-2*dy)
    assert pos == (source[0]*16,source[1]*16)


def test_whirlpool_prompt_style_regression():
    s=(ROOT/ENGINE).read_text()
    assert 'WantWhirlpool376AText:\n    text "Want to use"\n    line "Whirlpool?@@"' in s
    assert 'line "Whirlpool!@@"' in s and 'line "Whirlpool here!@@"' in s
    assert 'text "A whirlpool is in"' not in s
