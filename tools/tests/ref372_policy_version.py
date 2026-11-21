#!/usr/bin/env python3
"""REF-372 policy version reader: future development tags and final REF-372@.

The published game version is REF-372@; historical development test IDs are
accepted only for audit/replay compatibility. Older official releases are rejected.
"""
from __future__ import annotations
import re
from pathlib import Path


def active_label(root: Path) -> str:
    source = (root / "data/game_version.asm").read_text()
    labels = re.findall(r'(?m)^\s*db\s+"(REF-372[A-Z]?@)"', source)
    assert len(labels) == 1, ("expected one active REF-372 tag", labels)
    label = labels[0]
    if label != "REF-372@":
        assert "C" <= label[-2] <= "Z", ("unknown development version", label)
    return label


def development_letter(root: Path) -> str:
    """Return '{' for the final (post-Z) version for legacy ordering callers."""
    label = active_label(root)
    return "{" if label == "REF-372@" else label[-2]


def version_at_least(root: Path, starting_at: str) -> bool:
    assert len(starting_at) == 1 and "C" <= starting_at <= "Z"
    return development_letter(root) >= starting_at


def require_version(root: Path, starting_at: str) -> None:
    assert version_at_least(root, starting_at), (
        "development version rolled back", starting_at, active_label(root))


def current_dev_label(root: Path) -> str:
    """Historical compatibility name; now returns the exact active tag."""
    return active_label(root)
