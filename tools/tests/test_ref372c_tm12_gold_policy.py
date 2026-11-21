#!/usr/bin/env python3
"""REF-372 TM12 Water Gun source audit.

Run from RPP root: python tools/tests/test_ref372c_tm12_gold_policy.py
Optional source cross-check (no Gold/Red source bundled):
  python tools/tests/test_ref372c_tm12_gold_policy.py --gold-root /path/to/pokegold --red-root /path/to/pokered

Gold 1.01 has SWEET_SCENT for TM12; WATER_GUN can only be checked via
Gold's level-up data. Red's original 57 TM12 grants and their forward
RPP evolutions are explicitly stronger than absence from Gold level-ups.
"""
from __future__ import annotations
from ref372_policy_version import version_at_least, current_dev_label
import argparse
from pathlib import Path
import re

DEFAULT_ROOT = Path(__file__).resolve().parents[2]
RED_TM12 = set("""ARTICUNO BLASTOISE CHANSEY CLEFABLE CLEFAIRY CLOYSTER CUBONE DEWGONG DRAGONAIR DRAGONITE DRATINI GOLDEEN GOLDUCK GYARADOS HORSEA JIGGLYPUFF JYNX KABUTO KABUTOPS KANGASKHAN KINGLER KRABBY LAPRAS LICKITUNG MAROWAK MEOWTH MEW MEWTWO NIDOKING NIDOQUEEN NIDORINA NIDORINO OMANYTE OMASTAR PERSIAN POLIWAG POLIWHIRL POLIWRATH PSYDUCK RATICATE RATTATA RHYDON SEADRA SEAKING SEEL SHELLDER SLOWBRO SLOWPOKE SNORLAX SQUIRTLE STARMIE STARYU TENTACOOL TENTACRUEL VAPOREON WARTORTLE WIGGLYTUFF""".split())
# Five additional Gold-original species have WATER_GUN in level-up data.
# The remaining three follow from RED_TM12 predecessors via RPP evolution.
GOLD_NATIVE_NEW = set("POLITOED SLOWKING KINGDRA CHINCHOU LANTURN".split())
EVOLUTION_INHERITED_NEW = set("BLISSEY RHYPERIOR LICKILICKY".split())
NEW_TM12 = GOLD_NATIVE_NEW | EVOLUTION_INHERITED_NEW
# Species present in Gold 1.01 but NOT naturally learning WATER_GUN;
# BLISSEY is the intentional special case inherited from Gen-I CHANSEY.
GOLD_KNOWN_NO_WATER_GUN = set("""LUGIA HOUNDOUR HOUNDOOM MURKROW HERACROSS ESPEON UMBREON SCIZOR STEELIX CROBAT BELLOSSOM BLISSEY PORYGON2 TOGEPI TOGETIC SNEASEL SKARMORY MISDREAVUS MILTANK SLUGMA MAGCARGO HITMONTOP TYROGUE PICHU CLEFFA IGGLYBUFF SMOOCHUM ELEKID MAGBY HO_OH""".split())
# Not present in Gold 1.01. Do not mistake 'not present' for proof of non-learnability.
NOT_IN_GOLD = set("""HONCHKROW GLACEON LEAFEON SYLVEON PORYGONZ MAGMORTAR ELECTIVIRE MAGNEZONE RHYPERIOR TANGROWTH LICKILICKY TOGEKISS WEAVILE MISMAGIUS TORKOAL LATIAS LATIOS MIME_JR HAPPINY MUNCHLAX ZIGZAGOON LINOONE""".split())


def load_species(root: Path) -> list[str]:
    s = (root / 'data/pokedex_order.asm').read_text()
    result = re.findall(r'(?m)^\s*pokedex_order_override\s+([A-Z0-9_]+),', s)
    assert len(result) == 208 and len(set(result)) == 208, 'RPP species list should be 208 unique'
    return result


def species_stats(root: Path, species: list[str]) -> dict[str, bool]:
    files = {p.stem.replace('_', '').upper(): p for p in (root / 'data/baseStats').glob('*.asm')}
    answer = {}
    for sp in species:
        path = files.get(sp.replace('_', ''))
        assert path, f'missing baseStats species {sp}'
        tokens = []
        for line in path.read_text().splitlines():
            if line.strip().startswith('tmlearn '):
                tokens.extend(int(n) for n in re.findall(r'\b\d+\b', line.split(';')[0]))
        answer[sp] = 12 in tokens
    return answer


def evolution_edges(root: Path, species: list[str]) -> set[tuple[str, str]]:
    s = (root / 'data/evos_moves.asm').read_text()
    blocks = re.findall(r'Mon(\d+)_EvosMoves:\s*\n(.*?)(?=\nMon\d+_EvosMoves:|\Z)', s, re.S)
    assert len(blocks) == 208
    edges = set()
    declarations = 0
    for i, (num, body) in enumerate(blocks):
        assert int(num) == i + 1, f'Evos block {i} index {num}'
        for line in body.split(';Learnset')[0].splitlines():
            if 'EV_' not in line:
                continue
            m = re.search(r'EV_\w+\s*,.*?,\s*([A-Z_0-9]+)(?:\s*;.*)?$', line)
            assert m and m.group(1) in species, f'unparsed evolution line {i+1}: {line}'
            edges.add((species[i], m.group(1)))
            declarations += 1
    assert declarations == 121, f'expected 121 evolution declarations; got {declarations}'
    return edges


def validate_gold(gold_root: Path, new_species: set[str]) -> None:
    gold_src = (gold_root / 'data/pokemon/evos_attacks.asm').read_text()
    blocks = {m.group(1).upper(): m.group(2) for m in re.finditer(
        r'(?m)^(\w+)EvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)', gold_src, re.S | re.M)}
    assert len(blocks) == 251, 'Gold 1.01 source has 251 evolution/attack blocks'
    normal = lambda name: re.sub(r'[^A-Z0-9]', '', name)
    gold_by_normal = {normal(name): name for name in blocks}
    found = set()
    missing = set()
    for sp in new_species:
        gsp = gold_by_normal.get(normal(sp))
        if gsp is None:
            missing.add(sp)
        elif re.search(r'\bWATER_GUN\b', blocks[gsp]):
            found.add(sp)
    assert found == GOLD_NATIVE_NEW, ('Gold Water Gun list changed', sorted(found), sorted(GOLD_NATIVE_NEW))
    assert missing == NOT_IN_GOLD, ('Gold coverage changed', sorted(missing), sorted(NOT_IN_GOLD))
    assert {sp for sp in new_species if sp not in missing and sp not in found} == GOLD_KNOWN_NO_WATER_GUN
    assert 'WATER_GUN' not in (gold_root / 'data/pokemon/egg_moves.asm').read_text(), 'Gold egg moves may need review'
    tm_list = (gold_root / 'constants/item_constants.asm').read_text()
    tms = re.findall(r'(?m)^\s*add_tm\s+(\w+)', tm_list)
    assert len(tms) >= 12 and tms[11] == 'SWEET_SCENT', 'Gold TM12 is Sweet Scent, not Water Gun'
    print('PASS Gold 1.01: 251 original species, 35/57 RPP additions present, 5 with level-up WATER_GUN')


def validate_red(red_root: Path, original_species: set[str]) -> None:
    source_dir = red_root / 'data/pokemon/base_stats'
    normalize = lambda name: re.sub(r'[^a-z0-9]', '', name.lower())
    files = {normalize(p.stem): p for p in source_dir.glob('*.asm')}
    found = set()
    for sp in original_species:
        file = files.get(normalize(sp))
        assert file, f'PokéRed source missing {sp}'
        block = re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)', file.read_text())
        assert block, f'PokéRed TM/HM list missing {sp}'
        if re.search(r'\bWATER_GUN\b', block.group(1)):
            found.add(sp)
    assert found == RED_TM12, ('original Red learnability drifted', sorted(found ^ RED_TM12))
    print('PASS PokéRed source: original 57/151 WATER_GUN TM12 learners')


def audit(root: Path, gold_root: Path | None, red_root: Path | None = None) -> None:
    species = load_species(root)
    tm12 = species_stats(root, species)
    allowed = {sp for sp, val in tm12.items() if val}
    red = set(species[:151]); newer = set(species[151:]); assert len(newer) == 57
    assert GOLD_NATIVE_NEW | GOLD_KNOWN_NO_WATER_GUN | NOT_IN_GOLD == newer
    assert not (GOLD_NATIVE_NEW & GOLD_KNOWN_NO_WATER_GUN)
    assert allowed & red == RED_TM12, ('Red TM12 mismatch', sorted(RED_TM12 - allowed), sorted((allowed & red) - RED_TM12))
    assert allowed & newer == NEW_TM12, ('Gold-veto TM12 mismatch', sorted(NEW_TM12 - allowed), sorted((allowed & newer) - NEW_TM12))
    assert len(allowed) == 65, f'expected 65/208; got {len(allowed)}'
    edges = evolution_edges(root, species)
    violations = sorted((a,b) for a,b in edges if a in allowed and b not in allowed)
    assert not violations, ('forward evolution TM12 inheritance broken', violations)
    # Prove each of the three Gold-absent/Gold-level-up-negative additions
    # really has a predecessor in the permitted Red TM12 evolution lineage.
    for sp in EVOLUTION_INHERITED_NEW:
        assert any(a in allowed and b == sp for a,b in edges), f'{sp} missing allowed immediate predecessor'
    # Additional Gold prohibition applies to WATER_GUN level-up as well;
    # REF-372B's custom LUGIA level-1 WATER_GUN is disallowed.
    evos_src = (root / 'data/evos_moves.asm').read_text()
    blocks = re.findall(r'Mon(\d+)_EvosMoves:\s*\n(.*?)(?=\nMon\d+_EvosMoves:|\Z)', evos_src, re.S)
    illegal_levels = sorted(species[int(num)-1] for num, body in blocks if int(num) > 151
                            and re.search(r'(?m)^\s*level_move\s+\d+,\s*WATER_GUN\b', body)
                            and species[int(num)-1] not in GOLD_NATIVE_NEW)
    assert not illegal_levels, ('New species with Water Gun level-up not in Gold', illegal_levels)
    tms = (root / 'data/tms.asm').read_text()
    stm = [re.search(r'(?m)^\s*db\s+([A-Z0-9_]+)', line).group(1) for line in tms.splitlines()
           if re.search(r'(?m)^\s*db\s+([A-Z0-9_]+)', line)]
    assert len(stm) >= 12 and stm[11] == 'WATER_GUN', 'RPP TM12 should remain WATER_GUN'
    assert version_at_least(root, 'C')
    if gold_root:
        validate_gold(gold_root, newer)
    if red_root:
        validate_red(red_root, red)
    print(f'PASS REF-372: Red {len(allowed & red)}/151, newer {len(allowed & newer)}/57, total {len(allowed)}/208; 121 evolution declarations ({len(edges)} unique edges) / 0 violations; Gold restrictions PASS')


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--root', type=Path, default=DEFAULT_ROOT)
    cli.add_argument('--gold-root', type=Path)
    cli.add_argument('--red-root', type=Path)
    args = cli.parse_args()
    audit(args.root, args.gold_root, args.red_root)
