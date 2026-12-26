"""Guard the stable-name rule for ASM sources linked into ordinary ROMs."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
VERSIONED_ASM = re.compile(r"^(?:REF|DEV)\d{3}[A-Z]?_|[_-]\d{3,}[a-z]?\.asm$", re.IGNORECASE)
INCLUDE = re.compile(r"^\s*INCLUDE\s+[\"']([^\"']+)[\"']", re.IGNORECASE)


def _branch_modes(expression):
    expression = expression.upper()
    if "BATTLE_TEST_BUILD" not in expression:
        return True, True
    negated = bool(re.search(r"!\s*DEF\s*\(\s*BATTLE_TEST_BUILD\s*\)", expression))
    return (True, False) if negated else (False, True)


def _compiled_sources(entry="main.asm"):
    reached = {}
    visited = set()

    def visit(relative, ordinary=True, test=True):
        key = (relative, ordinary, test)
        if key in visited:
            return
        visited.add(key)
        source = ROOT / relative
        lines = source.read_text(encoding="utf-8").splitlines()
        current_ordinary, current_test = ordinary, test
        stack = []

        for raw in lines:
            line = raw.split(";", 1)[0].strip()
            if not line:
                continue

            match = re.match(r"^IF\s+(.+)$", line, re.IGNORECASE)
            if match:
                branch = _branch_modes(match.group(1))
                stack.append((current_ordinary, current_test, branch))
                current_ordinary = current_ordinary and branch[0]
                current_test = current_test and branch[1]
                continue

            if re.match(r"^ELSE\b", line, re.IGNORECASE):
                if stack:
                    parent_ordinary, parent_test, branch = stack[-1]
                    current_ordinary = parent_ordinary and branch[1]
                    current_test = parent_test and branch[0]
                continue

            if re.match(r"^ENDC\b", line, re.IGNORECASE):
                if stack:
                    current_ordinary, current_test, _ = stack.pop()
                continue

            match = INCLUDE.match(line)
            if not match:
                continue
            included = match.group(1)
            candidate = ROOT / included
            if not candidate.exists():
                candidate = source.parent / included
            if not candidate.exists():
                continue
            child = candidate.resolve().relative_to(ROOT).as_posix()
            previous = reached.get(child, (False, False))
            reached[child] = (
                previous[0] or current_ordinary,
                previous[1] or current_test,
            )
            visit(child, current_ordinary, current_test)

    visit(entry)
    return reached


def test_every_ordinary_rom_asm_include_has_a_stable_filename():
    reached = _compiled_sources()
    offenders = sorted(
        path for path, (ordinary, _test) in reached.items()
        if ordinary and VERSIONED_ASM.search(Path(path).name)
    )
    assert offenders == [], "ordinary ROM includes must not carry development IDs: " + ", ".join(offenders)


def test_only_the_two_preview_modules_keep_test_only_versioned_names():
    reached = _compiled_sources()
    test_only = {
        path for path, (ordinary, test) in reached.items()
        if test and not ordinary and VERSIONED_ASM.search(Path(path).name)
    }
    assert test_only == {
        "engine/species_preview_416o.asm",
        "engine/species_preview_ui_416q.asm",
    }


def test_official_rom_targets_keep_stable_filenames():
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    for target in (
        "patches/rppred.gbc",
        "patches/rppblue.gbc",
        "patches/rppredtest.gbc",
        "patches/rppbluetest.gbc",
    ):
        assert target in makefile
    assert not re.search(r"rpp(?:red|blue)(?:test)?[-_]\d+\.gbc", makefile, re.IGNORECASE)
