"""Shared, phase-safe validation for historical Johto source audits.

Earlier features remain testable on later milestones.  A later approved label
or map count is fine, but the *active* in-ROM label must be unique and must
match the canonical annotation if one is present.  Historical comments must
never satisfy a live-version gate.
"""
from __future__ import annotations
import re

try:
    from .rpp_version import active_label, canonical_matches, version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import active_label, canonical_matches, version_at_least


def approved_phase(version_source: str, constants_source: str, minimum_maps: int,
                   minimum_ref: int = 312) -> bool:
    # One shared parser / ordering for all live REF gates. A numeric minimum
    # admits development letters at that number, as before.
    if not version_at_least(version_source, f'REF-{minimum_ref}A'):
        return False
    label = active_label(version_source)
    # Preserve old REF-5.62.NNN annotations for historical synthetic fixtures.
    # The new canonical format must agree exactly, including its suffix.
    legacy = re.findall(r'(?m)^\s*;\s*Canonical project version REF-5\.62\.(\d+)\b', version_source)
    declarations = re.findall(r'(?mi)^[ \t]*;[ \t]*Canonical[ \t]+project[ \t]+version\b', version_source)
    if len(declarations) > 1 or len(legacy) > 1:
        return False
    if legacy and int(legacy[0]) != int(re.match(r'REF-(\d+)', label)[1]):
        return False
    if declarations and not legacy and not canonical_matches(version_source):
        return False

    counts = re.findall(r'(?m)^DEF\s+NUM_JOHTO_ACTIVE_MAPS\s+EQU\s+(\d+)\b', constants_source)
    return len(counts) == 1 and int(counts[0]) >= minimum_maps
