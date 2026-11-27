"""Release gate regression: keep current contracts and frozen milestone suites separate.

This checks the integration routing and deliberately corrupts real audit inputs.
No ROM or device behavior is inferred from these source tests.
"""
from pathlib import Path

from tools import validate_current_project as gate
from tools.johto_mortar_fixed_column_374y_audit import SIGN, VERSION, audit

ROOT = Path(__file__).resolve().parents[2]


def test_current_gate_runs_real_source_checks_including_warp_and_waterfall(monkeypatch):
    observed = []

    def record(label, command, env):
        observed.append((label, command))
        return label, 0, 'mocked successful execution (routing only)'

    monkeypatch.setattr(gate, 'run_command', record)
    assert gate.main(['--skip-pytest']) == 0
    assert len(observed) == 22
    names = ' '.join(label for label, _ in observed)
    assert 'Whirl Islands cave-mouth arrival / waterfall animation stage' in names
    assert 'Route41 Whirlpool / A and Party / live collision' in names
    assert 'ten-ladder' in names
    assert 'Warp / Field Move' in names
    assert 'tile animation' in names
    assert 'Flash Yes/No / cave visit / map-sign order' in names
    assert 'map sign' in names
    assert not any('374K Mount Mortar Gold geometry / stage lifecycle' in k for k, _ in observed)
    assert not any('374V Mount Mortar Strength boulders / Surf' in k for k, _ in observed)


def test_historical_checks_are_still_available_and_failure_remains_visible(monkeypatch):
    observed = []

    def fail_first(label, command, env):
        observed.append(label)
        return label, 1, 'deliberate historical failure'

    monkeypatch.setattr(gate, 'run_command', fail_first)
    assert gate.main(['--historical', '--skip-pytest']) == 1
    assert observed and '374Z' in observed[0]


def test_current_version_mutation_cannot_bypass_geometry_and_sign_audit():
    v = (ROOT / VERSION).read_text()
    marker = 'db "REF-376@"' if 'db "REF-376@"' in v else 'db "REF-376P@"' if 'db "REF-376P@"' in v else 'db "REF-376O@"' if 'db "REF-376O@"' in v else ('db "REF-376K@"' if 'db "REF-376K@"' in v else ('db "REF-375@"' if 'db "REF-375@"' in v else 'db "REF-374@"'))
    assert marker in v
    bad = v.replace(marker, 'db "REF-UNSUPPORTED@"', 1)
    assert '374Z-development-version' in audit(ROOT, {VERSION: bad})

    source = (ROOT / SIGN).read_text()
    old = '\tld c, 2\n\tjr .positionName'
    assert old in source
    damaged = source.replace(old, '\tld c, 3\n\tjr .positionName', 1)
    assert audit(ROOT, {SIGN: damaged})


def test_release_version_comment_and_label_are_consistent():
    text = (ROOT / VERSION).read_text()
    if 'db "REF-376@"' in text:
        assert 'Canonical project version REF-376;' in text
    elif 'db "REF-376P@"' in text:
        assert 'Canonical project version REF-376P;' in text
    elif 'db "REF-376O@"' in text or 'db "REF-376K@"' in text:
        assert 'Canonical project version REF-376O;' in text
    elif 'db "REF-375@"' in text:
        assert 'Canonical project version REF-375;' in text
    else:
        assert 'Canonical project version REF-374;' in text
        assert 'db "REF-374@"' in text
