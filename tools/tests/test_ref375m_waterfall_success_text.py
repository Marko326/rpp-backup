"""REF-375M: Waterfall used-move capitalization only (source level)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def parts():
    asm = (ROOT / "engine/overworld/field_moves.asm").read_text()
    return asm


def check(asm):
    block = asm.split("UsedWaterfallTxt:\n", 1)[1].split("HugeWaterfallTxt:", 1)[0]
    a = asm.split("TryWaterfall::", 1)[1].split("JohtoMortarWaterfallMenu375B::", 1)[0]
    party = asm.split("JohtoMortarWaterfallMenu375B::", 1)[1].split("JohtoMortarWaterfallPartyAction375F::", 1)[0]
    return (block == '\tTX_RAM wcd6d\n\ttext " used"\n\tline "Waterfall!@@"\n'
            and 'ld hl, UsedWaterfallTxt' in a
            and 'ld hl, UsedWaterfallTxt' in party
            and 'text "Want to use"\n\tline "Waterfall?@@"' in asm
            and 'text "Can\'t use WATERFALL"' in asm)


def test_both_field_move_entries_keep_dynamic_name_and_title_case():
    assert check(parts())
    assert any(f'db "{tag}"' in (ROOT / "data/game_version.asm").read_text() for tag in ('REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@'))


def test_wrong_uppercase_and_hardcoded_mon_cannot_pass():
    asm = parts()
    assert not check(asm.replace('line "Waterfall!@@"', 'line "WATERFALL!@@"', 1))
    assert not check(asm.replace('TX_RAM wcd6d', 'text "Seaking"', 1))
