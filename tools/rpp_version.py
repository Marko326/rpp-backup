"""Shared offline REF milestone ordering; never use it for MAP identity.

REF-375A..M were development candidates of the formal REF-374 release.
See docs/CLEAN_REF374_MT_MORTAR_FINAL_ACCEPTANCE.md. Keep that exception here.
"""
from __future__ import annotations
import re

_TAG = re.compile(r'REF-([1-9][0-9]{2,})([A-Z]?)@?\Z')
# The version file is deliberately a tiny, non-conditional ASM document.
# This is not a general RGBDS parser: unexpected syntax fails closed.
_DB = re.compile(r'^[ \t]*db[ \t]+("[^"\r\n]+")[ \t]*(?:;[^\r\n]*)?\r?$', re.M | re.I)
_SECTION = re.compile(r'SECTION[ \t]+"Game Version"[ \t]*,[ \t]*ROM0', re.I)
_CANONICAL = re.compile(r'^[ \t]*;[ \t]*Canonical project version[ \t]+(REF-[1-9][0-9]{2,}[A-Z]?);[^\r\n]*\r?$', re.M)
_CANONICAL_DECL = re.compile(r'^[ \t]*;[ \t]*Canonical[ \t]+project[ \t]+version\b[^\r\n]*\r?$', re.M | re.I)


def version_key(label: str) -> tuple[int, int]:
    m = _TAG.fullmatch(label)
    if not m:
        raise ValueError(f'invalid REF label: {label!r}')
    number, letter = int(m[1]), m[2]
    if number == 375 and letter and letter <= 'M':
        return 374, 27 + ord(letter) - ord('A')
    return number, 40 if not letter else ord(letter) - ord('A') + 1


def _active_match(source: str | bytes, *, require_structure: bool = False) -> re.Match:
    if isinstance(source, bytes):
        source = source.decode('utf-8')
    matches = list(_DB.finditer(source))
    if len(matches) != 1:
        raise ValueError('expected exactly one active game version db literal')
    # Accept minimal historical test fixtures without section/label, but never
    # arbitrary directives, inline labels, extra DBs, macros or conditionals.
    stage = 0
    for line in source.splitlines():
        code = line.split(';', 1)[0].strip()
        if not code:
            continue
        if stage == 0 and _SECTION.fullmatch(code):
            stage = 1
        elif (stage == 1 or (not require_structure and stage == 0)) and code == 'GameVersionText::':
            stage = 2
        elif (stage == 2 or (not require_structure and stage < 2)) and _DB.fullmatch(code):
            stage = 3
        else:
            raise ValueError(f'unexpected game version syntax: {code!r}')
    if stage != 3:
        raise ValueError('missing active game version db')
    literal = matches[0][1][1:-1]
    if not literal.endswith('@'):
        raise ValueError('active REF label must end in @')
    version_key(literal)
    return matches[0]


def active_label(source: str | bytes, *, require_structure: bool = False) -> str:
    """Read the actual DB; real project entrypoints require SECTION and label."""
    return _active_match(source, require_structure=require_structure)[1][1:-1]


def active_db_literal(source: str | bytes) -> str:
    """Return the exact active instruction for negative test mutations."""
    match = _active_match(source)
    return match.group(0).split(';', 1)[0].strip()


def version_at_least(source: str | bytes, minimum: str) -> bool:
    """Fail closed on invalid source. Historical comments cannot pass."""
    minimum_key = version_key(minimum)
    try:
        return version_key(active_label(source)) >= minimum_key
    except (ValueError, UnicodeError):
        return False


def canonical_matches(source: str) -> bool:
    try:
        label = active_label(source).removesuffix('@')
    except ValueError:
        return False
    return len(_CANONICAL_DECL.findall(source)) == 1 and _CANONICAL.findall(source) == [label]


def replace_active_db(source: str | bytes, new_instruction: str) -> str | bytes:
    """Replace the real DB by span, not a matching comment. Allow invalid
    replacement labels for negative tests, while requiring a single DB line.
    """
    binary = isinstance(source, bytes)
    text = source.decode('utf-8') if binary else source
    match = _active_match(text)
    new = _DB.fullmatch(new_instruction)
    if not new or '\n' in new_instruction or '\r' in new_instruction:
        raise ValueError('replacement must be one DB instruction')
    old_literal, new_literal = match[1], new[1]
    if old_literal == new_literal:
        raise ValueError('version mutation did not change active DB')
    start, end = match.span(1)
    result = text[:start] + new_literal + text[end:]
    matches = list(_DB.finditer(result))
    if len(matches) != 1 or matches[0][1] != new_literal:
        raise ValueError('version mutation did not target the unique active DB')
    return result.encode('utf-8') if binary else result


def update_version(source: str, target: str) -> str:
    """Update both canonical and active label; require exact starting identity."""
    if not canonical_matches(source):
        raise ValueError('canonical version does not match active DB')
    tag = target.removesuffix('@')
    version_key(tag)
    result = replace_active_db(source, f'db "{tag}@"')
    match = _CANONICAL.search(result)
    start, end = match.span(1)
    result = result[:start] + tag + result[end:]
    if not canonical_matches(result) or active_label(result) != tag + '@':
        raise ValueError('version update failed')
    return result
