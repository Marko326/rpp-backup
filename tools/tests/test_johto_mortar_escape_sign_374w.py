"""REF-374W/X escape source regressions, preserving the current sign layout."""
from pathlib import Path
import sys
import pytest
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'tools'))
from johto_mortar_escape_sign_374w_audit import audit


def mutate(rel, old, new):
    source = (ROOT / rel).read_text()
    assert old in source, rel + ': ' + old
    return {rel: source.replace(old, new, 1)}


def test_current_integrated_road_origin_and_single_row_window():
    assert audit(ROOT) == []


@pytest.mark.parametrize('rel,old,new',[
    ('engine/johto_escape_374g.asm', 'cp JOHTO_ROUTE_42_LOCAL_ID\n    ret nz',
     'cp JOHTO_ROUTE_44_LOCAL_ID\n    ret nz'),
    ('engine/johto_escape_374g.asm', 'cp 3 ; Gold Route42 #4, central mouth',
     'cp 2 ; Gold Route42 #4, central mouth'),
    ('engine/johto_escape_374g.asm', 'cp 4 ; Gold Route42 #5, east mouth',
     'cp 5 ; Gold Route42 #5, east mouth'),
    ('engine/johto_escape_374g.asm', 'and $c6 ; preserve only unrelated bits (1,2,6,7)',
     'and $00 ; preserve only unrelated bits (1,2,6,7)'),
    ('engine/johto_escape_374g.asm', 'or $21 ; both source-validity markers',
     'or $20 ; both source-validity markers'),
    ('engine/johto_escape_374g.asm', 'and $39\n    cp $29',
     'and $18\n    cp $29'),
    ('engine/johto_escape_374g.asm', 'FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 6, 10',
     'FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 5, 10'),
    ('engine/johto_escape_374g.asm', 'FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 10, 28',
     'FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 10, 27'),
    ('engine/johto_escape_374g.asm', 'FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 8, 46',
     'FLYWARP_DATA JOHTO_ROUTE_42_WIDTH, 7, 46'),
    ('engine/items/items.asm', 'callab JohtoEscapeIsTarget374G\n    jr nc, .otherCave374W',
     'callab JohtoEscapeIsTarget374G\n    jr c, .otherCave374W'),
    ('engine/overworld/map_name_sign.asm', 'db "Mt.Mortar Outside@"', 'db "Mt.Mortar Outer@"'),
    ('engine/overworld/map_name_sign.asm', 'db "Mt.Mortar Inside@"', 'db "Mt.Mortar Inner@"'),
    ('engine/overworld/map_name_sign.asm', 'dw .MortarOutsideName', 'dw .MortarInsideName'),
    ('engine/overworld/map_name_sign.asm', 'ld b, MAP_NAME_SIGN_MORTAR_INSIDE',
     'ld b, MAP_NAME_SIGN_MORTAR_OUTSIDE'),
])
def test_deliberate_broken_source_is_rejected(rel, old, new):
    assert audit(ROOT, mutate(rel, old, new)), (rel, old)


def test_legacy_saved_anchor_does_not_equal_mortar_anchor():
    # The older Union/Ilex flags occupy D851. Mt Mortar uses guarded D84F.
    # None of the eight previously supported maps can forge an entry record.
    for original in range(256):
        result = (original & 0xc6) | 0x21 | 0x08
        assert result & 0x39 == 0x29
        assert result & 0xc6 == original & 0xc6
    for state in (0x00, 0x01, 0x08, 0x10, 0x18, 0x20, 0x28, 0x30):
        assert state & 0x39 not in (0x29, 0x31, 0x39)


def test_one_line_labels_fit_shared_frame():
    for label in ('Mt.Mortar Outside', 'Mt.Mortar Inside', 'Mt.Mortar B1F', 'Mt.Mortar 2F'):
        assert len(label) <= 18
        start=(20-len(label))//2
        assert 1 <= start and start+len(label) <= 19
