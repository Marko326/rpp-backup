from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from johto_mortar_name_water_374m_audit import audit
ROOT=Path(__file__).resolve().parents[2]

def source(path):return (ROOT/path).read_text()

def test_success():
    assert audit(ROOT)==[]

def test_fault_injection():
    mutants=[
        ('engine/overworld/map_name_sign.asm', 'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID\n    jp z, .johtoMtMortar1FOutside', 'cp JOHTO_ROUTE_42_LOCAL_ID\n    jp z, .johtoMtMortar1FOutside'),
        ('engine/overworld/map_name_sign.asm', 'db "Mt.Mortar@"', 'db "Johto@"'),
        ('engine/overworld/map_name_sign.asm', 'ld b, MAP_NAME_SIGN_BASEMENT | 2', 'ld b, MAP_NAME_SIGN_BASEMENT | 3'),
        ('color/vblank.asm', 'call JohtoMtMortarAnimateCaveWater374M', 'nop'),
        ('color/vblank.asm', 'cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID', 'cp JOHTO_ROUTE_42_LOCAL_ID'),
        ('color/vblank.asm', 'ld hl, vTileset + $40 * $10 + $e', 'ld hl, vTileset + $41 * $10 + $e'),
        ('color/vblank.asm', 'ld hl, vTileset + $14 * $10', 'ld hl, vTileset + $12 * $10'),
        ('data/tileset_headers.asm', 'JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR', 'JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, CAVE'),
        ('data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm', 'ret nz ; ordinary WATERFALL stays blocked here', 'jr nz, .pass ; ordinary WATERFALL stays blocked here'),
    ]
    for path, old, new in mutants:
        original=source(path)
        assert old in original, path
        changed=original.replace(old,new,1)
        assert audit(ROOT, {path:changed}), (path,old)
