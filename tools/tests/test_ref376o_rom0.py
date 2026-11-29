"""REF-376O decoder relocation and fresh MAP capacity gate, source-only."""
from pathlib import Path
import shutil
import json
import pytest
from tools.johto_rom0_space_preflight import inspect, source_version, build_fingerprint

ROOT = Path(__file__).resolve().parents[2]
FILES = ('home/overworld.asm', 'home.asm', 'main.asm',
         'engine/johto_violet_field_skills.asm', 'macros/asm_macros.asm',
         'engine/compact_mon_header.asm', 'home/predef.asm', 'data/game_version.asm')

@pytest.fixture
def project(tmp_path):
    for rel in FILES:
        dst = tmp_path / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, dst)
    return tmp_path


def mutate(root, rel, old, new):
    path = root / rel
    src = path.read_text()
    assert old in src
    path.write_text(src.replace(old, new, 1))


def map_fixture(root, slack, marker=True, wrong_bank=False):
    path = root / 'patches/rppred.map'
    path.parent.mkdir(exist_ok=True)
    symbol = '    $5455 = GetMonHeaderBanked376O\n' if marker else ''
    path.write_text('ROM0 bank #0:\n    $0f00 = CollisionCheckOnWater.johtoSurfNotWater\n'
                    f'    SLACK: ${slack:04x} bytes\nROMX bank #1:\n' +
                    (symbol if wrong_bank else '') + 'ROMX bank #48:\n' +
                    ('' if wrong_bank else symbol) + '    SLACK: $1c00 bytes\n')

    write_version_record(root)


def write_version_record(root, current=None, red=None):
    current = current or source_version(root)
    red = red or current
    (root / 'patches/RPP_MAP_版本说明.md').write_text(
        f'# MAP 复制记录\n\n当前版本：{current}\n\n- patches/rppred.map：{red}（与当前版本匹配）\n',
        encoding='utf8')


def test_current_source_and_missing_map(project):
    assert inspect(project)['status'] == 'PASS_STATIC_ONLY'
    assert inspect(project, require_fresh_map=True)['status'] == 'FAIL'


@pytest.mark.parametrize('rel,old,new,diagnostic', [
    ('home.asm', 'call GetMonHeaderBanked376O', 'callab GetMonHeaderBanked376O', 'HOME gateway'),
    ('home.asm', 'call GetMonHeaderBanked376O\n\tpop af\n\tld [H_LOADEDROMBANK],a',
     'call GetMonHeaderBanked376O\n\tpop af\n\tnop', 'HOME gateway'),
    ('engine/compact_mon_header.asm', 'GetMonHeaderBanked376O::\n\tpush bc',
     'GetMonHeaderBanked376O::\n\tnop', 'frozen original'),
    ('engine/compact_mon_header.asm', 'ASSERT BANK(GetMonHeaderBanked376O) == BANK(BaseStats)',
     '; missing assert', 'fixed BaseStats bank'),
    ('main.asm', 'SECTION "bank30",ROMX,BANK[$30]',
     'SECTION "bank30",ROMX,BANK[$31]', 'fixed BaseStats bank'),
    ('home/predef.asm', '.done\n\n\tpop af\n\tld [H_LOADEDROMBANK], a',
     '.done\n\n\tpop af\n\tnop', 'Predef must restore'),
])
def test_decoder_corruption_fails(project, rel, old, new, diagnostic):
    mutate(project, rel, old, new)
    got = inspect(project)
    assert got['status'] == 'FAIL'
    assert any(diagnostic in issue for issue in got['issues']), got


@pytest.mark.parametrize('slack,marker,wrong_bank,passed', [
    (29, True, False, False), (63, True, False, False),
    (64, True, False, True), (128, False, False, False),
    (128, True, True, False),
])
def test_strict_capacity_gate(project, slack, marker, wrong_bank, passed):
    map_fixture(project, slack, marker, wrong_bank)
    # Synthetic record only exercises checker semantics, not a real linker.
    record = project / 'fixture-build.json'
    record.write_text(json.dumps(build_fingerprint(project, project / 'patches/rppred.map')))
    got = inspect(project, require_fresh_map=True, fingerprint_record=record)
    assert (got['status'] == 'PASS_STATIC_ONLY') == passed, got
    assert inspect(project)['status'] == 'PASS_STATIC_ONLY'


@pytest.mark.parametrize('kind', ['missing', 'old_map', 'old_header', 'duplicate', 'wrong_target', 'changed_source_version'])
def test_strict_map_rejects_unmatched_version(project, kind):
    map_fixture(project, 110)
    note = project / 'patches/RPP_MAP_版本说明.md'
    current = source_version(project)
    if kind == 'missing':
        note.unlink()
    elif kind == 'old_map':
        write_version_record(project, red='REF-376N')
    elif kind == 'old_header':
        write_version_record(project, current='REF-376N', red=current)
    elif kind == 'duplicate':
        note.write_text(note.read_text() + f'\n- patches/rppred.map：{current}\n')
    elif kind == 'wrong_target':
        note.write_text(note.read_text().replace('rppred.map', 'rppblue.map'))
    else:
        mutate(project, 'data/game_version.asm', f'db "{current}@"', 'db "REF-999Z@"')
    got = inspect(project, require_fresh_map=True)
    assert got['status'] == 'FAIL' and not got['metrics']['map_version_matches_source'], got
    assert inspect(project)['status'] == 'PASS_STATIC_ONLY'


def test_owner_build_fingerprint_rejects_same_version_source_change(project):
    map_fixture(project, 110)
    record_path = project / 'build.json'
    record_path.write_text(json.dumps(build_fingerprint(project, project / 'patches/rppred.map')))
    assert inspect(project, True, fingerprint_record=record_path)['status'] == 'PASS_STATIC_ONLY'
    (project / 'home.asm').write_text((project / 'home.asm').read_text() + '\n; changed after build\n')
    got = inspect(project, True, fingerprint_record=record_path)
    assert got['status'] == 'FAIL' and not got['metrics']['map_build_fingerprint_matches'], got


def test_owner_build_fingerprint_rejects_changed_map(project):
    map_fixture(project, 110)
    record_path = project / 'build.json'
    record_path.write_text(json.dumps(build_fingerprint(project, project / 'patches/rppred.map')))
    map_fixture(project, 111)
    got = inspect(project, True, fingerprint_record=record_path)
    assert got['status'] == 'FAIL' and not got['metrics']['map_build_fingerprint_matches'], got


def test_matching_layout_without_owner_fingerprint_is_not_fresh(project):
    map_fixture(project, 110)
    assert inspect(project, require_map_layout=True)['status'] == 'PASS_STATIC_ONLY'
    got = inspect(project, require_fresh_map=True)
    assert got['status'] == 'FAIL'
    assert any('No owner-build fingerprint' in issue for issue in got['issues'])
