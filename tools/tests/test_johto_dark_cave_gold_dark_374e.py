"""REF-374E Gold Dark Cave lit/unlit isolation contracts."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_dark_cave_gold_dark_374e_audit import audit, negatives

def test_dark_cave_palette_contract():
    assert audit(ROOT)>=10

def test_dark_cave_palette_negative_mutations():
    assert negatives(ROOT)==7
