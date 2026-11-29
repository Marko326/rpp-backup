"""Keep restored live checks active, including their own negative tests."""
from pathlib import Path
import os
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("script", [
    "johto_burned_tower_bike_374d_audit.py",
    "johto_fall_shake_margin_374a_audit.py",
    "verify_ref373o_dynamic_shake_guard.py",
])
def test_live_legacy_cli(script):
    command = [sys.executable, str(ROOT / "tools" / script)]
    gold_root = os.environ.get("GOLD_SOURCE_ROOT") or os.environ.get("JOHTO_GOLD_SOURCE")
    if gold_root and script == "johto_burned_tower_bike_374d_audit.py":
        command += ["--gold-root", str(Path(gold_root).resolve())]
    result = subprocess.run(command,
                            cwd=ROOT, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize('optimized', [False, True])
@pytest.mark.parametrize('script,source_files,reason', [
    ('verify_ref373o_dynamic_shake_guard.py',
     ('engine/overworld/field_moves.asm', 'data/johto_ice_path_stage/ice_path_b1f_runtime_367k.asm',
      'color/refreshmaps.asm'), 'version_at_least'),
    ('johto_fly_environment_374f_audit.py',
     ('engine/menu/start_sub_menus.asm', 'home/rom0_relief_349.asm',
      'engine/johto_pilot_runtime.asm'), 'minimum REF-374F'),
])
def test_cli_bad_version_rejected_even_when_optimized(tmp_path, optimized, script, source_files, reason):
    import shutil
    # The scripts load these real files before checking the version; only the
    # version is deliberately changed. This is not a fake full project.
    shutil.copytree(ROOT / 'tools', tmp_path / 'tools', ignore=shutil.ignore_patterns('__pycache__', '.pytest_cache'))
    for rel in source_files:
        dst = tmp_path / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, dst)
    version = tmp_path / 'data/game_version.asm'
    version.parent.mkdir(exist_ok=True)
    from tools.rpp_version import update_version
    version.write_text(update_version((ROOT / 'data/game_version.asm').read_text(), 'REF-300'))
    command = [sys.executable] + (['-O'] if optimized else []) + [str(tmp_path / 'tools' / script)]
    result = subprocess.run(command, cwd=tmp_path, capture_output=True, text=True, timeout=30)
    assert result.returncode != 0
    assert reason in result.stderr, result.stderr
