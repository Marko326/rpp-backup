"""REF-374V Gold cave field-move activation and deliberate corruptions."""
import os
from pathlib import Path
import sys
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from johto_mortar_field_moves_374v_audit import audit

ROOT=Path(__file__).resolve().parents[2]
GOLD=Path(os.environ['GOLD_SOURCE_ROOT']) if os.environ.get('GOLD_SOURCE_ROOT') else None
STAGE='data/johto_mount_mortar_stage/'


def mutate(rel: str, old: str, new: str) -> dict[str,str]:
    s=(ROOT/rel).read_text()
    assert old in s, (rel,old)
    if s.count(old)>1:
        # The earlier role-ahead routine has the same direction label.
        # Damage the NEW Strength routine, not the established movement.
        before, suffix=s.split('JohtoMtMortarStrengthCheckPush374V::',1)
        assert suffix.count(old)==1
        return {rel:before+'JohtoMtMortarStrengthCheckPush374V::'+suffix.replace(old,new,1)}
    return {rel:s.replace(old,new,1)}


def test_mortar_both_gold_boulders_and_exact_push_and_badge():
    assert audit(ROOT,GOLD)==[]


@pytest.mark.parametrize('rel,old,new,why',[
    (STAGE+'mount_mortar_1f_inside_runtime.asm',
      'object SPRITE_BOULDER, 21, 43, STAY, BOULDER_MOVEMENT_BYTE_2',
      'object SPRITE_BOULDER, 21, 42, STAY, BOULDER_MOVEMENT_BYTE_2','Inside'),
    (STAGE+'mount_mortar_deep_floors_runtime.asm',
      'object SPRITE_BOULDER, 9, 10, STAY, BOULDER_MOVEMENT_BYTE_2',
      'object SPRITE_BOULDER, 9, 11, STAY, BOULDER_MOVEMENT_BYTE_2','B1F'),
    (STAGE+'mount_mortar_1f_inside_runtime.asm',
      'callab JohtoMtMortarStrengthCheckPush374V',
      'callab JohtoIcePathB1FCheckPush369B','dispatcher'),
    (STAGE+'mount_mortar_1f_inside_runtime.asm',
      '.down\n    inc b', '.down\n    dec b', 'target'),
    (STAGE+'mount_mortar_1f_inside_runtime.asm',
      'callba CheckForBoulderCollisionWithSprites',
      'callba GetTileTwoStepsInFrontOfPlayer', 'occupancy'),
    (STAGE+'mount_mortar_1f_inside_runtime.asm',
      'ld d, b\n    ld e, c\n    callab JohtoMtMortarB1FPushFloor374V',
      'ld d, c\n    ld e, b\n    callab JohtoMtMortarB1FPushFloor374V', 'callab ABI caller'),
    (STAGE+'mount_mortar_deep_floors_runtime.asm',
      'ld b, d\n    ld c, e\n    ld e, 1',
      'ld b, e\n    ld c, d\n    ld e, 1', 'callab ABI callee'),
    (STAGE+'mount_mortar_deep_floors_runtime.asm',
      'JohtoMtMortarB1FPushFloor374V::',
      'BrokenB1FPushFloor374V::', 'bank'),
    ('engine/menu/start_sub_menus.asm',
      'callab JohtoStrengthBadgeAllowed374V',
      'callab JohtoSurfBadgeAllowed349', 'START'),
    ('engine/overworld/field_moves.asm',
      'callab JohtoStrengthBadgeAllowed374V',
      'callab JohtoSurfBadgeAllowed349', 'A-button'),
    ('engine/johto_dark_cave_stage2.asm',
      'bit 2, a ; Plain Badge',
      'bit 1, a ; Plain Badge', 'badge'),
    ('engine/johto_dark_cave_stage2.asm',
      'cp JOHTO_UNION_CAVE',
      'cp JOHTO_PILOT', 'Surf Cave Fog'),
    (STAGE+'mount_mortar_1f_outside_runtime.asm',
      'ret nz ; ordinary WATERFALL stays blocked here',
      'jr nz, .pass ; ordinary WATERFALL stays blocked here', 'Waterfall safety'),
])
def test_corrupted_field_move_contract_is_rejected(rel,old,new,why):
    errors=audit(ROOT,None,mutate(rel,old,new))
    assert errors,why


def test_exact_gold_boulder_sites_are_floor_and_do_not_change_terrain():
    for name,x,y,width in [('MountMortar1FInside',21,43,40),('MountMortarB1F',9,10,40)]:
        tiles=(ROOT/STAGE/(name+'.gold_roles.bin')).read_bytes()
        assert tiles[y*width+x]==0
        for dx,dy in ((-1,0),(0,1),(1,0),(0,-1)):
            xx,yy=x+dx,y+dy
            assert tiles[yy*width+xx] in range(13)


@pytest.mark.skipif(GOLD is None,reason='requires Gold reference')
def test_surf_audit_rejects_missing_real_entry_branch(tmp_path):
    # Copy/symlink the tree except one actual runtime dispatcher file, then
    # remove an outside map's Surf continuation path.  The audit must turn
    # a formerly REGISTERED map back into MISSING_SURF.
    import shutil
    from johto_surf_coverage_audit import audit as surf_inventory
    rel=Path('engine/johto_violet_field_skills.asm')
    for item in ROOT.iterdir():
        if item.name != 'engine':
            (tmp_path/item.name).symlink_to(item, target_is_directory=item.is_dir())
            continue
        d=tmp_path/'engine';d.mkdir()
        for child in item.iterdir():
            if child.name==rel.name:
                s=child.read_text()
                old='    callab JohtoMtMortarOutsideSurfDecision374L'
                assert old in s
                (d/child.name).write_text(s.replace(old, '    callab JohtoMtMortarDeepSurfDecision374O',1))
            else:
                (d/child.name).symlink_to(child, target_is_directory=child.is_dir())
    result=surf_inventory(tmp_path,GOLD,set())
    assert 'MountMortar1FOutside' in result['missing']
