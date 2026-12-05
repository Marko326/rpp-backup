"""REF-374F: prevent the reintroduction of Johto-wide indoor Fly."""
from pathlib import Path
import sys
import os
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from johto_fly_environment_374f_audit import audit, negatives, VERSION
from johto_surf_coverage_audit import read_active_maps
from rpp_version import replace_active_db


def gold_root():
    path = os.environ.get("GOLD_SOURCE_ROOT") or os.environ.get("JOHTO_GOLD_SOURCE")
    return Path(path) if path else None


def test_all_active_johto_fly_environment_flags():
    checks, outdoors, indoors = audit(ROOT, gold=gold_root())
    assert checks >= 10
    assert outdoors >= 31 and indoors >= 51
    maps = read_active_maps(ROOT)
    assert outdoors + indoors == len(maps)
    # Gold declares both ports ROUTE (the map macro's sixth field is the
    # phone-service flag, not Fly permission); retain the original outdoor gate.
    runtime = (ROOT / 'engine/johto_pilot_runtime.asm').read_text()
    profile_rows = [line for line in runtime.split('JohtoPilotMapProfiles::', 1)[1].split('JohtoPilotMapProfilesEnd::', 1)[0].splitlines()
                    if line.strip().startswith('johto_map_profile')]
    assert [maps[i]['map'] for i in (156, 158)] == ['OlivinePort', 'VermilionPort']
    assert [profile_rows[i].split('johto_map_profile', 1)[1].strip()[0] for i in (156, 158)] == ['1', '1']


def test_fly_permission_negative_mutations():
    assert negatives(ROOT, gold=gold_root()) == 11


@pytest.mark.parametrize('label', ['REF-374E@', 'REF-BAD@'])
def test_old_or_invalid_version_rejected(label):
    text = (ROOT / VERSION).read_text()
    with pytest.raises(AssertionError, match='minimum REF-374F'):
        audit(ROOT, {VERSION: replace_active_db(text, f'db "{label}"')}, gold_root())


def test_appended_cave_requires_independent_environment(monkeypatch, tmp_path):
    import johto_fly_environment_374f_audit as fly
    import shutil
    maps = read_active_maps(ROOT)
    if len(maps) != fly.ACCEPTED_SLOTS:
        # This fixture extends the already accepted base, independent of a later live roster.
        maps = maps[:fly.ACCEPTED_SLOTS]
    # The synthetic active roster is supplied by a mocked descriptor reader;
    # it is a policy unit test, not evidence that a real new map was imported.
    maps.append(dict(slot=len(maps), map='TestNewCave'))
    monkeypatch.setattr(fly, 'read_active_maps', lambda _: maps)
    runtime = (ROOT / fly.RUNTIME).read_text()
    start, end = runtime.split('JohtoPilotMapProfiles::', 1)
    profiles, tail = end.split('JohtoPilotMapProfilesEnd::', 1)
    lines = [line for line in profiles.splitlines() if line.strip().startswith('johto_map_profile')][:fly.ACCEPTED_SLOTS]
    base = start + 'JohtoPilotMapProfiles::\n' + '\n'.join(lines) + '\n'
    suffix = 'JohtoPilotMapProfilesEnd::' + tail
    correct = base + '    johto_map_profile 0, 0, MUSIC_DUNGEON2, 0\n' + suffix
    with pytest.raises(AssertionError, match='independent Gold'):
        fly.audit(ROOT, {fly.RUNTIME: correct})
    gold = gold_root()
    if gold is None:
        pytest.skip('Gold reference not supplied for appended-map comparison')
    for rel in ('data/maps/maps.asm', 'engine/events/overworld.asm', 'home/map.asm'):
        dst = tmp_path / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(gold / rel, dst)
    with (tmp_path / 'data/maps/maps.asm').open('a') as stream:
        stream.write('\nmap TestNewCave, TILESET_CAVE, CAVE, LANDMARK_TEST\n')
    fly.audit(ROOT, {fly.RUNTIME: correct}, tmp_path)
    wrong = base + '    johto_map_profile 1, 0, MUSIC_DUNGEON2, 0\n' + suffix
    with pytest.raises(AssertionError, match='differs from Gold'):
        fly.audit(ROOT, {fly.RUNTIME: wrong}, tmp_path)
