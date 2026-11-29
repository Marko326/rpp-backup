#!/usr/bin/env python3
"""REF-372 policy milestone adapter; shared ordering for later releases."""
from __future__ import annotations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.rpp_version import active_label as parse_label, version_at_least as at_least


def active_label(root: Path) -> str:
    source = (root / 'data/game_version.asm').read_text()
    assert at_least(source, 'REF-372C'), 'expected valid active REF >= REF-372C'
    return parse_label(source)


def development_letter(root: Path) -> str:
    """Return post-Z for final REF-372 and any subsequent release."""
    label = active_label(root)
    return label[-2] if label.startswith('REF-372') and label != 'REF-372@' else '{'


def version_at_least(root: Path, starting_at: str) -> bool:
    assert len(starting_at) == 1 and 'C' <= starting_at <= 'Z'
    label = active_label(root)
    return at_least(f'db "{label}"', f'REF-372{starting_at}')


def require_version(root: Path, starting_at: str) -> None:
    assert version_at_least(root, starting_at), (
        'development version rolled back', starting_at, active_label(root))


def current_dev_label(root: Path) -> str:
    return active_label(root)
