"""Static visual regression and independent negative input mutations."""
import os
from pathlib import Path
import sys
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_active_seam_coverage_gate_291 import audit_gold_geometry
from johto_whirlpool_376a_audit import audit


def test_all_58_registered_seams():
    gold=os.environ.get('GOLD_SOURCE_ROOT')
    result=audit_gold_geometry(ROOT,Path(gold) if gold else None)
    assert result['errors']==[]
    assert result['count']==58 and result['legacy']==11
    if gold: assert all(row['missing_visible']==0 for row in result['rows'])


@pytest.mark.parametrize('file,old,new',[
    ('data/johto_silver_cave_stage/REF385B_runtime.asm','dw JohtoSilverCaveOutside385BBlocks + 137','dw JohtoSilverCaveOutside385BBlocks + 117'),
    ('data/johto_silver_cave_stage/REF385B_runtime.asm','db 12, 20, 18, 39','db 9, 20, 18, 39'),
    ('data/johto_west_sea_runtime_299.asm','dw JohtoRoute41Blocks + 12','dw JohtoRoute41Blocks + 15'),
    ('data/johto_west_sea_runtime_299.asm','db JOHTO_ROUTE_40_WIDTH + MAP_BORDER','db JOHTO_ROUTE_40_WIDTH'),
    ('data/johto_west_sea_runtime_299.asm','dw JohtoRoute40EastOlivineMirror + JOHTO_OLIVINE_CITY_WIDTH * 6','dw JohtoRoute40EastOlivineMirror + JOHTO_OLIVINE_CITY_WIDTH * 9'),
    ('data/johto_west_runtime_297.asm','dw wOverworldMap + (9 + 3) * (JOHTO_OLIVINE_CITY_WIDTH + 6)\n    db 12','dw wOverworldMap + (9 + 3) * (JOHTO_OLIVINE_CITY_WIDTH + 6)\n    db 9'),
    ('data/johto_south_chain_runtime_328.asm','JOHTO_ROUTE_45_HEIGHT - 36 + MAP_BORDER','JOHTO_ROUTE_45_HEIGHT - 36 + 20'),
    ('data/johto_pilot_map_headers.asm','dw JohtoPilotCherrygroveRuntimeBlocks + 2','dw JohtoPilotCherrygroveRuntimeBlocks + 5'),
    ('data/johto_south_runtime.asm','dw JohtoSouthGoldenrodCityBlocks + 20 * (18 - 3) + 2','dw JohtoSouthGoldenrodCityBlocks + 20 * (18 - 3) + 5'),
    ('data/johto_route44_runtime_324.asm','dw JohtoRoute44EastBlackthornPreview + 6 * 20','dw JohtoRoute44EastBlackthornPreview + 9 * 20'),
])
def test_bad_strip_is_rejected(file,old,new):
    source=(ROOT/file).read_text()
    assert old in source
    r=audit_gold_geometry(ROOT,overrides={file:source.replace(old,new,1)})
    assert r['errors']


@pytest.mark.parametrize('old,new',[
    ('cp $94 ; one tile','cp $a0 ; one tile'),
    ('ld a, [rVBK]\n    and 1\n    ret nz\n    ; No calls','ld a, [rVBK]\n    and 1\n    ret z\n    ; No calls'),
    ('cp JOHTO_PILOT\n    ret nz','cp JOHTO_PILOT\n    ret z'),
    ('dw vTileset + $42 * $10, vTileset + $43 * $10','dw vTileset + $41 * $10, vTileset + $43 * $10'),
    ('sub 13\n    inc c','sub 12\n    inc c'),
    ('    call JohtoAnimateWhirlpool376B','    nop'),
])
def test_bad_animation_rejected(old,new):
    file='color/vblank.asm'; text=(ROOT/file).read_text()
    assert old in text
    assert audit(ROOT,overrides={file:text.replace(old,new,1)})


@pytest.mark.parametrize('file,old,new',[
    ('text.asm','MOVE_NAMES     EQU $2A','MOVE_NAMES     EQU $2C'),
    ('home.asm','ld a,BANK(MoveNames)','ld a,$2c'),
    ('engine/battle/core.asm','ld a, BANK(MoveNames)','ld a, $2c'),
    ('engine/name_compression.asm','ld a,[wcd6d + 2]','ld a,$2c'),
    ('color/color.asm','SECTION "bank2C",ROMX,BANK[$2C]','SECTION "bank2C",ROMX,BANK[$2A]'),
    ('color/vblank.asm','JohtoAnimateWhirlpool376B:\n','JohtoAnimateWhirlpool376B:\n' + '    ld hl, $1234\n' * 600),
])
def test_bad_bank_contract_rejected(file,old,new):
    source=(ROOT/file).read_text()
    assert old in source
    assert audit(ROOT,overrides={file:source.replace(old,new,1)})
