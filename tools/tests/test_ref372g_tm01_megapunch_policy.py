#!/usr/bin/env python3
"""REF-372: TM01 Mega Punch, original Red compatibility + forward evolutions.

python tools/tests/test_ref372g_tm01_megapunch_policy.py \
  --red-root /path/to/pokered --gold-root /path/to/pokegold \
  --baseline-root /path/to/REF-372F
"""
from __future__ import annotations
from ref372_policy_version import version_at_least, current_dev_label
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import load_species, evolution_edges, RED_TM12, NEW_TM12
from test_ref372f_tm11_bubblebeam_policy import machine_learners, RED_TM11, NEW_TM11

# Explicit independent reference lists: source cross-check is optional for users
# who have not downloaded the pokered reference project.
RED_TM01 = set("""ABRA ALAKAZAM BLASTOISE CHANSEY CHARIZARD CHARMANDER CHARMELEON
CLEFABLE CLEFAIRY CUBONE DROWZEE ELECTABUZZ GENGAR GEODUDE GOLDUCK GOLEM
GRAVELER HITMONCHAN HITMONLEE HYPNO JIGGLYPUFF JYNX KADABRA KANGASKHAN
LICKITUNG MACHAMP MACHOKE MACHOP MAGMAR MANKEY MAROWAK MEW MEWTWO MR_MIME
NIDOKING NIDOQUEEN PIKACHU POLIWHIRL POLIWRATH PRIMEAPE PSYDUCK RAICHU
RHYDON SLOWBRO SNORLAX SQUIRTLE WARTORTLE WIGGLYTUFF""".split())
NEW_TM01 = set('BLISSEY ELECTIVIRE LICKILICKY MAGMORTAR POLITOED RHYPERIOR'.split())
assert len(RED_TM01) == 48 and len(NEW_TM01) == 6


def tm_layout(root: Path, species: list[str]) -> dict[str, tuple[tuple[int, ...], ...]]:
    files = {re.sub(r'[^A-Z0-9]', '', p.stem.upper()): p
             for p in (root / 'data/baseStats').glob('*.asm')}
    results = {}
    for name in species:
        path = files.get(re.sub(r'[^A-Z0-9]', '', name))
        assert path, ('missing baseStats', name)
        lines = [re.findall(r'\b\d+\b', line.split(';', 1)[0])
                 for line in path.read_text().splitlines()
                 if re.match(r'^\s*tmlearn\s+', line)]
        assert len(lines) == 7, ('TM/HM byte-group count changed', name, len(lines))
        groups = tuple(tuple(int(n) for n in line) for line in lines)
        for n, row in enumerate(groups):
            assert len(set(row)) == len(row), (name, n, 'duplicate bit')
            # Legacy project rows can contain out-of-group numbers; preserve them byte-for-byte.
        results[name] = groups
    return results


def red_crosscheck(red_root: Path, original: set[str]):
    files = {re.sub(r'[^A-Z0-9]', '', p.stem.upper()): p
             for p in (red_root / 'data/pokemon/base_stats').glob('*.asm')}
    found = set()
    for name in original:
        p = files.get(re.sub(r'[^A-Z0-9]', '', name))
        assert p, name
        m = re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)', p.read_text())
        assert m, name
        if re.search(r'\bMEGA_PUNCH\b', m.group(1)):
            found.add(name)
    assert found == RED_TM01, ('US Red TM01 source differs', sorted(found ^ RED_TM01))


def audit(root: Path, red_root: Path | None = None,
          gold_root: Path | None = None, baseline_root: Path | None = None):
    species = load_species(root)
    first, later = set(species[:151]), set(species[151:])
    assert len(species) == 208 and len(first) == 151 and len(later) == 57
    layout = tm_layout(root, species)
    learned = {name for name, groups in layout.items() if 1 in groups[0]}
    assert learned & first == RED_TM01, ('initial 151 mismatch', sorted((learned & first) ^ RED_TM01))
    assert learned & later == NEW_TM01, ('new species mismatch', sorted((learned & later) ^ NEW_TM01))
    assert len(learned) == 54, len(learned)
    edges = evolution_edges(root, species)
    assert len(edges) == 114, '121 declared evolution links should yield 114 distinct edges'
    assert not [(a, b) for a, b in edges if a in learned and b not in learned], 'forward inheritance violated'
    for newcomer in NEW_TM01:
        assert any(a in learned and b == newcomer for a, b in edges), ('not evolution inherited', newcomer)
    for denied in ('NIDORAN_F', 'NIDORAN_M', 'GRIMER', 'RHYHORN', 'POLIWAG',
                   'SLOWPOKE', 'TAUROS', 'CLEFFA', 'HAPPINY', 'MUNCHLAX',
                   'ELEKID', 'MAGBY', 'PICHU', 'SLOWKING', 'TYROGUE', 'HITMONTOP'):
        assert denied not in learned, ('unauthorized TM01', denied)
    assert machine_learners(root, species, 11) == RED_TM11 | NEW_TM11
    assert machine_learners(root, species, 12) == RED_TM12 | NEW_TM12
    assert len(machine_learners(root, species, 21)) == 37, 'TM21 Giga Drain compatibility changed'
    moves = [m.group(1) for line in (root / 'data/tms.asm').read_text().splitlines()
             if (m := re.match(r'^\s*db\s+([A-Z0-9_]+)', line))]
    assert len(moves) == 55 and moves[0] == 'MEGA_PUNCH'
    assert (moves[3], moves[10], moves[11], moves[20], moves[33]) == (
        'STEEL_WING', 'BUBBLEBEAM', 'WATER_GUN', 'GIGA_DRAIN', 'HEADBUTT')
    assert 'move MEGA_PUNCH,   NO_ADDITIONAL_EFFECT,        80, NORMAL,    85, 20' in (root/'data/moves.asm').read_text()
    assert 'move MEGA_PUNCH,   DYNAMIC_PUNCH_EFFECT,' in (root/'data/moves.asm').read_text(), 'DynamicPunch move removed'
    t = (root/'text/maps/SilphCo2F.asm').read_text()
    assert 'text "TM01 is"' in t and 'line "Mega Punch!"' in t and 'line "DynamicPunch!"' not in t
    assert 'TM01  Mega Punch' in (root/'engine/menu/item_descriptions.asm').read_text()
    assert version_at_least(root, 'G')
    if red_root:
        red_crosscheck(red_root, first)
    if gold_root:
        tms = re.findall(r'(?m)^\s*add_tm\s+(\w+)', (gold_root/'constants/item_constants.asm').read_text())
        assert len(tms) == 50 and tms[0] == 'DYNAMICPUNCH', 'Gold TM01 not the Mega Punch machine'
    if baseline_root:
        old_layout = tm_layout(baseline_root, species)
        old_learners = {name for name, v in old_layout.items() if 1 in v[0]}
        assert len(old_learners) == 83 and learned <= old_learners
        assert len(old_learners - learned) == 29
        for name in species:
            before = old_layout[name]
            after = layout[name]
            assert before[1:] == after[1:], ('another TM group changed', name)
            assert set(before[0]) - {1} == set(after[0]) - {1}, ('TM02-08 changed', name)
        for file in ('data/evos_moves.asm', 'data/moves.asm', 'text/maps/CeruleanGym.asm'):
            previous = (baseline_root/file).read_text()
            current = (root/file).read_text()
            if file == 'data/evos_moves.asm' and version_at_least(root, 'K'):
                from test_ref372k_tm35_tm36_policy import INSERT_LINE as K_LINE
                assert current.count(K_LINE)==1
                current=current.replace(K_LINE,'',1)
            if file == 'data/evos_moves.asm' and version_at_least(root, 'M'):
                from test_ref372m_tm43_tm49_policy import NEW_LINES as M_LINES
                for entry in M_LINES:
                    assert current.count(entry)==1
                    current=current.replace(entry,'',1)
            if file == 'data/evos_moves.asm' and version_at_least(root, 'L'):
                from test_ref372l_mew_rare_moves_policy import NEW_LINES as L_LINES
                for L_LINE in L_LINES:
                    assert current.count(L_LINE)==1
                    current=current.replace(L_LINE,'',1)
            if file == 'data/evos_moves.asm' and version_at_least(root, 'H'):
                allowed = ['\tlevel_move 30,PAY_DAY ; REF-372: MEOWTH forward inheritance; Gold Persian learns Pay Day\n']
                if version_at_least(root, 'I'):
                    from test_ref372i_tm20_tm23_policy import INSERTS
                    allowed.extend(line for species,line in INSERTS)
                if version_at_least(root, 'J'):
                    from test_ref372j_tm30_teleport_policy import INSERT_LINE
                    assert current.count(INSERT_LINE)==2
                    current=current.replace(INSERT_LINE,'',2)
                for line in allowed:
                    assert current.count(line)==1,('missing approved insertion',file,line)
                    current=current.replace(line,'',1)
                assert current == previous, ('unapproved learnset change', file)
            else:
                assert current == previous, ('unexpected other move change', file)
    print('PASS REF-372 TM01: 48/151 Red Mega Punch + 6 forward evolutions = 54/208; '
          'TM11 BubbleBeam 63, TM12 Water Gun 65, TM21 Giga Drain 37 unchanged; 0 evolution violations')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--red-root', type=Path)
    ap.add_argument('--gold-root', type=Path)
    ap.add_argument('--baseline-root', type=Path)
    a = ap.parse_args()
    audit(a.root, a.red_root, a.gold_root, a.baseline_root)
