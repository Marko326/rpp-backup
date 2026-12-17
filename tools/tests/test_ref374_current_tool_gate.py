"""Release gate regression: keep current contracts and frozen milestone suites separate.

This checks the integration routing and deliberately corrupts real audit inputs.
No ROM or device behavior is inferred from these source tests.
"""
from tools.rpp_version import replace_active_db, canonical_matches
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
    assert len(observed) == 81
    for audit_name in ('identity', 'metadata', 'native', 'storage'):
        assert any(f'tools/ref414_species_{audit_name}_audit.py' in command for _, command in observed)
    for tool in (
        'tools/johto_ecruteak_402a.py', 'tools/johto_olivine_403a.py',
        'tools/johto_cianwood_404a.py', 'tools/johto_mahogany_405a.py',
        'tools/johto_blackthorn_406a.py', 'tools/johto_park_contest_407a.py',
        'tools/johto_dept_roof_409a.py', 'tools/johto_seer_409c.py',
        'tools/johto_alph_crystal_409e.py', 'tools/johto_alph_crystal_412a.py', 'tools/johto_alph_crystal_412b.py',
    ):
        assert any(tool in command for _, command in observed), tool
    assert any("tools/johto_tin_tower_388_source.py" in command for _, command in observed)
    assert any("tools/johto_sprout_tower_387a.py" in command for _, command in observed)
    assert any("tools/johto_silver_cave_385d_alignment.py" in command for _, command in observed)
    assert any("tools/johto_silver_cave_385c_live.py" in command for _, command in observed)
    assert any("tools/johto_silver_cave_385b_geometry.py" in command for _, command in observed)
    assert any("tools/johto_silver_cave_385a_stage.py" in command for _, command in observed)
    assert any("tools/johto_league_384g_entry_audit.py" in command for _, command in observed)
    assert any("tools/johto_wills_room_384d_stage.py" in command for _, command in observed)
    assert any("tools/johto_indigo_plateau_384b_runtime.py" in command for _, command in observed)
    assert any("tools/johto_indigo_plateau_384a_stage.py" in command for _, command in observed)
    assert any("--town-map-only" in command and "tools/johto_pilot_migration_audit.py" in command for _, command in observed)
    assert any("tools/johto_burned_tower_bike_374d_audit.py" in command for _, command in observed)
    assert any("tools/johto_victory_road_383a_stage.py" in command for _, command in observed)
    assert any("tools/johto_victory_road_383b_runtime.py" in command for _, command in observed)
    names = ' '.join(label for label, _ in observed)
    assert 'Crystal Route26 family active source and original topology' in names
    assert any('tools/johto_route26_381a_stage.py' in command for _, command in observed)
    assert any('tools/johto_route26_381b_runtime.py' in command for _, command in observed)
    assert 'Crystal Route27 family active source resources / Bank $42 relocation' in names
    assert 'Dragon Den Gold physical resources and runtime activation' in names
    assert 'Whirl Islands cave-mouth arrival / waterfall animation stage' in names
    assert 'Route41 Whirlpool / A and Party / live collision' in names
    assert 'ten-ladder' in names
    assert 'Gold source resources and activation lifecycle' in names
    assert 'Gold deep-floor safety' in names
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
    bad = replace_active_db(v, 'db "REF-UNSUPPORTED@"')
    assert '374Z-development-version' in audit(ROOT, {VERSION: bad})

    source = (ROOT / SIGN).read_text()
    old = '\tld c, 2\n\tjr .positionName'
    assert old in source
    damaged = source.replace(old, '\tld c, 3\n\tjr .positionName', 1)
    assert audit(ROOT, {SIGN: damaged})


def test_release_version_comment_and_label_are_consistent():
    text = (ROOT / VERSION).read_text()
    assert canonical_matches(text)


def test_current_gate_rejects_inconsistent_identity_before_source_checks(monkeypatch, tmp_path, capsys):
    path = tmp_path / VERSION
    path.parent.mkdir()
    path.write_text('; Canonical project version REF-300; wrong\nGameVersionText::\n db "REF-378A@"\n')
    monkeypatch.setattr(gate, 'ROOT', tmp_path)
    def unexpected(*args):
        raise AssertionError('must reject identity before launching any source check')
    monkeypatch.setattr(gate, 'run_command', unexpected)
    assert gate.main(['--skip-pytest']) == 1
    assert 'canonical version must exactly match' in capsys.readouterr().err


def test_required_test_file_missing_is_not_silently_dropped(monkeypatch, tmp_path, capsys):
    version = tmp_path / VERSION
    version.parent.mkdir()
    version.write_text((ROOT / VERSION).read_text())
    tests = tmp_path / 'tools/tests'
    tests.mkdir(parents=True)
    for path in (ROOT / 'tools/tests').glob('test_*.py'):
        if path.name != 'test_ref377a_surf_speed.py':
            (tests / path.name).touch()
    monkeypatch.setattr(gate, 'ROOT', tmp_path)
    monkeypatch.setattr(gate, 'run_command', lambda label, cmd, env: (label, 0, 'mocked source check'))
    assert gate.main([]) == 1
    assert 'missing required current tests: test_ref377a_surf_speed.py' in capsys.readouterr().err


def test_diagnosis_continues_after_failure_and_timeout(monkeypatch, capsys):
    calls=[]
    def record(label, command, env, timeout=None):
        calls.append((label,timeout))
        return label, (124 if len(calls)==1 else 1 if len(calls)==2 else 0), 'synthetic diagnostic output'
    monkeypatch.setattr(gate,'run_command',record)
    assert gate.main(['--historical','--skip-pytest','--diagnose','--timeout-seconds','5'])==1
    assert len(calls)>2 and all(timeout==5 for _,timeout in calls)
    output=capsys.readouterr().out
    assert '2 failed (including 1 timed out)' in output


def test_real_subprocess_timeout_preserves_output():
    import os,sys
    name,code,output=gate.run_command('timeout test',[sys.executable,'-u','-c','import time; print("started",flush=True); time.sleep(20)'],os.environ.copy(),timeout=2)
    assert code==124 and 'started' in output and '[TIMEOUT]' in output
    assert '[EXIT 124]' in output


def test_real_subprocess_exit_failure_is_not_hidden():
    import os,sys
    _,code,output=gate.run_command('exit test',[sys.executable,'-c','import sys; print("diagnostic",file=sys.stderr); sys.exit(7)'],os.environ.copy(),timeout=5)
    assert code==7 and 'diagnostic' in output and '[EXIT 7]' in output


def test_diagnosis_reports_all_pytest_groups_after_source_failure(monkeypatch, capsys):
    calls=[]
    def record(label, command, env, timeout=None):
        calls.append(label)
        if label.startswith('pytest group 1/'):
            return label,124,'synthetic timeout'
        if label.startswith('pytest group 2/'):
            return label,1,'synthetic failure'
        return label,1 if len(calls)==1 else 0,'synthetic output'
    monkeypatch.setattr(gate,'run_command',record)
    assert gate.main(['--diagnose','--jobs','1','--timeout-seconds','5'])==1
    groups=[label for label in calls if label.startswith('pytest group ')]
    assert len(groups)>=2
    assert '2 failed (including 1 timed out)' in capsys.readouterr().out


import pytest

@pytest.mark.parametrize('missing', [('SECTION',), ('GameVersionText::',), ('SECTION', 'GameVersionText::')])
def test_current_gate_requires_real_version_section_and_label(monkeypatch, tmp_path, capsys, missing):
    text = (ROOT / VERSION).read_text()
    path = tmp_path / VERSION
    path.parent.mkdir()
    lines = text.splitlines(keepends=True)
    damaged = ''.join(line for line in lines if not any(line.strip().startswith(prefix) for prefix in missing))
    assert damaged != text and canonical_matches(damaged)  # legacy fixture compatibility
    path.write_text(damaged)
    monkeypatch.setattr(gate, 'ROOT', tmp_path)
    def unexpected(*args):
        raise AssertionError('invalid structure must not launch any source check')
    monkeypatch.setattr(gate, 'run_command', unexpected)
    assert gate.main(['--skip-pytest']) == 1
    assert 'invalid project identity' in capsys.readouterr().err


def test_verified_dual_reference_root_is_propagated(monkeypatch, tmp_path):
    for edition in ('gold', 'crystal'):
        (tmp_path / edition / 'maps').mkdir(parents=True)
    observed = []
    def record(label, command, env):
        observed.append((command, env.copy()))
        return label, 0, 'routing only'
    monkeypatch.setattr(gate, 'run_command', record)
    assert gate.main(['--skip-pytest', '--reference-root', str(tmp_path)]) == 0
    for command, env in observed:
        assert env['RPP_MAP_REFERENCE_ROOT'] == str(tmp_path.resolve())
        assert env['GOLD_SOURCE_ROOT'] == env['JOHTO_GOLD_SOURCE'] == str(tmp_path.resolve() / 'gold')
        assert env['CRYSTAL_SOURCE_ROOT'] == str(tmp_path.resolve() / 'crystal')
    assert any('tools/johto_alph_crystal_409e.py' in command for command, _ in observed)


def test_species_contracts_are_mandatory_in_current_gate(monkeypatch, tmp_path, capsys):
    version = tmp_path / VERSION
    version.parent.mkdir()
    version.write_text((ROOT / VERSION).read_text())
    tests = tmp_path / 'tools/tests'
    tests.mkdir(parents=True)
    names = {p.name for p in (ROOT / 'tools/tests').glob('test_*.py')}
    for name in names:
        (tests / name).touch()
    monkeypatch.setattr(gate, 'ROOT', tmp_path)
    commands = []
    def record(label, command, env):
        commands.append(command)
        return label, 0, 'routing only'
    monkeypatch.setattr(gate, 'run_command', record)
    assert gate.main(['--jobs', '1']) == 0
    selected = {Path(arg).name for cmd in commands if 'pytest' in cmd for arg in cmd if arg.endswith('.py')}
    required = {n for n in names if n.startswith(('test_ref414', 'test_ref415', 'test_ref416'))}
    assert len(required) >= 58 and required <= selected
    assert 'test_ref364_pokedex_habitat_buffer.py' in selected
    (tests / 'test_ref416_test_bank_budget.py').unlink()
    commands.clear()
    assert gate.main(['--jobs', '1']) == 1
    assert 'test_ref416_test_bank_budget.py' in capsys.readouterr().err
    assert not any('pytest' in cmd for cmd in commands)
