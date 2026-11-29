"""Future-version gates must not require appending another label per release."""
from pathlib import Path
import os
import shutil
import subprocess
import sys

import pytest
from tools.rpp_version import active_db_literal, active_label, canonical_matches, version_at_least, replace_active_db, update_version

ROOT = Path(__file__).resolve().parents[2]


def source(tag):
    return f'; Canonical project version {tag}; one shared label\nGameVersionText::\n\tdb "{tag}@"\n'


@pytest.mark.parametrize('current,minimum,expected', [
    ('REF-377A', 'REF-377B', False), ('REF-377B', 'REF-377A', True),
    ('REF-377', 'REF-377B', True), ('REF-378A', 'REF-377B', True),
    ('REF-1000', 'REF-377B', True), ('REF-376', 'REF-377A', False),
    ('REF-374Z', 'REF-375A', False), ('REF-375A', 'REF-374Z', True),
    ('REF-375M', 'REF-374', False), ('REF-374', 'REF-375M', True),
    ('REF-374', 'REF-375N', False), ('REF-375N', 'REF-374', True),
    ('REF-375', 'REF-375S', True),
])
def test_milestone_order(current, minimum, expected):
    assert version_at_least(source(current), minimum) is expected


@pytest.mark.parametrize('text', [
    '; db "REF-999@"\n', 'db "REF-BAD@"', 'db "REF-378a@"',
    'db "REF-378AA@"', 'db "REF-378"', 'db "REF-378@"\ndb "REF-377@"',
    'db "REF-378@"\ndb "TEST-378@"', '; REF-999@\ndb "REF-300@"',
    'db "REF-378@"\ndb 0', 'db "REF-378@"\ndb "REF-377@", 0',
])
def test_invalid_or_old_label_cannot_pass(text):
    assert not version_at_least(text, 'REF-377A')


def test_exact_version_reading_and_annotation():
    text = source('REF-378A')
    assert active_label(text) == 'REF-378A@'
    assert active_db_literal(text.encode()) == 'db "REF-378A@"'
    assert canonical_matches(text)
    assert not canonical_matches(text.replace('version REF-378A;', 'version REF-377;'))


def test_current_source_gates_accept_future_version_without_script_edits(tmp_path):
    # Exercise all real maintained source checks in a throwaway copy. Do not
    # modify the owner worktree or fabricate a MAP for the synthetic version.
    work = tmp_path / 'future'
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
        '.git', '.pytest_cache', '__pycache__', 'RPP_PROJECT_CONTEXT',
        'RPP_COMMIT_RESTORE', '*.gb', '*.gbc', '*.o', '*.sym'))
    path = work / 'data/game_version.asm'
    text = path.read_text()
    label = active_label(text)
    number = int(label.split('-')[1].rstrip('@ABCDEFGHIJKLMNOPQRSTUVWXYZ'))
    future = f'REF-{number + 1}A'
    text = update_version(text, future)
    assert canonical_matches(text)
    path.write_text(text)
    command = [sys.executable, 'tools/validate_current_project.py', '--skip-pytest']
    gold_root = os.environ.get('GOLD_SOURCE_ROOT') or os.environ.get('JOHTO_GOLD_SOURCE')
    if gold_root:
        command += ['--gold-root', str(Path(gold_root).resolve())]
    result = subprocess.run(command,
                            cwd=work, capture_output=True, text=True, timeout=180)
    assert result.returncode == 0, result.stdout[-12000:] + result.stderr[-4000:]


@pytest.mark.parametrize('tag,expected', [('REF-372C', False), ('REF-372L', True),
    ('REF-372', True), ('REF-377', True), ('REF-378A', True)])
def test_ref372_policy_adapter_accepts_successors(tmp_path, tag, expected):
    from tools.tests import ref372_policy_version as policy
    path = tmp_path / 'data/game_version.asm'
    path.parent.mkdir()
    path.write_text(source(tag))
    assert policy.version_at_least(tmp_path, 'L') is expected
    assert policy.current_dev_label(tmp_path) == tag + '@'


@pytest.mark.parametrize('tag', ['REF-371', 'REF-372B', 'REF-BAD'])
def test_ref372_policy_adapter_rejects_invalid_or_older(tmp_path, tag):
    from tools.tests import ref372_policy_version as policy
    path = tmp_path / 'data/game_version.asm'
    path.parent.mkdir()
    path.write_text(source(tag))
    with pytest.raises(AssertionError):
        policy.active_label(tmp_path)


@pytest.mark.parametrize('text', [
    'db "REF-377@"\nGameVersionText:: db "REF-378@"',
    'IF 0\ndb "REF-377@"\nENDC',
    'db "REF-000377@"', 'db "REF-３７７@"',
    'db "REF-377@"\nINCLUDE "other.asm"',
    'db "REF-377@"\nGameVersionText::',
    'GameVersionText::\nGameVersionText::\ndb "REF-377@"',
])
def test_ambiguous_or_noncanonical_assembly_rejected(text):
    assert not version_at_least(text, 'REF-377')
    with pytest.raises(ValueError):
        active_label(text)


@pytest.mark.parametrize('extra', [
    '; Canonical project version REF-BAD; malformed\n',
    '; Canonical project version REF-378A; duplicate\n',
    '; Canonical project version REF-３７８A; invalid\n',
])
def test_duplicate_canonical_declaration_cannot_hide(extra):
    assert not canonical_matches(source('REF-378A') + extra)


def test_mutation_targets_real_db_even_with_identical_comment():
    text = '; db "REF-378A@"\n' + source('REF-378A')
    changed = replace_active_db(text, 'db "REF-377@"')
    assert changed.startswith('; db "REF-378A@"\n')
    assert active_label(changed) == 'REF-377@'
    assert not canonical_matches(changed)
    assert replace_active_db(text.encode(), 'db "REF-377@"') == changed.encode()
    assert not version_at_least(replace_active_db(text, 'db "REF-BAD@"'), 'REF-377')
    assert canonical_matches(update_version(text, 'REF-1000'))
    with pytest.raises(ValueError):
        replace_active_db(text, 'db "REF-378A@"')
