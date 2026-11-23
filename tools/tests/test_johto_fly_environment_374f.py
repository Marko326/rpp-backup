"""REF-374F: prevent the reintroduction of Johto-wide indoor Fly."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from johto_fly_environment_374f_audit import audit, negatives


def test_all_74_johto_fly_environment_flags():
    checks, outdoors, indoors = audit(ROOT)
    assert checks >= 10
    assert (outdoors, indoors) == (31, 43)


def test_fly_permission_negative_mutations():
    assert negatives(ROOT) == 9
