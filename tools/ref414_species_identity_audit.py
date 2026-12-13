"""REF-414A: execute the isolated codec's LR35902 source semantics.

This is not RGBDS or a Game Boy emulator. Unknown instructions fail loudly.
No game data is modified. See docs/REF414A_SPECIES_IDENTITY.md.
"""
from collections import Counter
import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CODE = 'engine/species_identity_414a.asm'
CONSTS = 'constants/pokemon_constants.asm'
DEX = 'constants/pokedex_constants.asm'
DECODE = 'DecodeCandidateSpeciesIdentity414A'
ENCODE = 'EncodeCandidateSpeciesIdentity414A'
RESOLVE = 'ResolveRegisteredSpeciesIdentity414A'


def symbols(root):
    vals = {}
    for rel in (CONSTS, DEX):
        src = (root / rel).read_text()
        for i, n in enumerate(re.findall(r'^\s*const\s+(\w+)', src, re.M), 1):
            vals[n] = i
        for n, expr in re.findall(r'^\s*(\w+)\s+EQU\s+([^;\n]+)', src, re.M):
            if n.startswith(('MON_SIDECAR_', 'SPECIES_IDENTITY_', 'FORM_', 'REGIONAL_FORM_MARKER_')) or n in ('TRAINER_FORM_MON', 'NUM_POKEMON'):
                vals[n] = evaluate(expr.strip(), vals)
    return vals


def evaluate(expr, vals):
    # Only numeric constants, bitwise OR, left shift, addition, and known names.
    expr = re.sub(r'\$([0-9a-fA-F]+)', r'0x\1', expr)
    expr = re.sub(r'\b[A-Z][A-Z0-9_]*\b', lambda m: str(vals[m[0]]), expr)
    if not re.fullmatch(r'[\dabcdefx\s|<+()]+', expr):
        raise ValueError(expr)
    return eval(expr, {'__builtins__': {}}, {})


class SourceCPU:
    def __init__(self, source, vals):
        labels, raw = {}, []
        scope = ''
        for line in source.splitlines():
            line = line.split(';', 1)[0].strip()
            if not line or line.startswith('ASSERT '):
                continue
            if line.endswith('::'):
                scope = line[:-2]
                labels[scope] = len(raw)
                continue
            if re.fullmatch(r'\.\w+', line):
                labels[scope + line] = len(raw)
                continue
            op, _, operands = line.partition(' ')
            raw.append((scope, op, [x.strip() for x in operands.split(',')] if operands else []))
        self.labels = labels
        self.code = []
        for scope, op, args in raw:
            def operand(v):
                return v if v in 'a b c d e h l hl'.split() else evaluate(v, vals)
            if op in ('jr', 'call'):
                dst = args[-1]
                self.code.append((op, (args[0] if len(args) == 2 else None, labels[scope + dst if dst.startswith('.') else dst])))
            elif op == 'ret':
                self.code.append((op, tuple(args)))
            elif op in ('ld', 'and', 'xor', 'cp', 'bit', 'set', 'inc', 'scf'):
                self.code.append((op, tuple(operand(a) for a in args)))
            else:
                raise AssertionError(f'unsupported instruction {op}')

    def run(self, entry, *, a=0, c=0, hl=0):
        r = dict(a=a, b=0x97, c=c, d=0x5a, e=0xa5, h=hl >> 8, l=hl & 255)
        pc = self.labels[entry]
        z = carry = False
        stack = []
        def val(x):
            return r[x] if isinstance(x, str) else x
        def condition(x):
            return {None: True, 'z': z, 'nz': not z, 'c': carry, 'nc': not carry}[x]
        for _ in range(80):
            op, args = self.code[pc]
            pc += 1
            if op == 'ld':
                dst, src = args
                if dst == 'hl':
                    v = val(src)
                    r['h'], r['l'] = v >> 8, v & 255
                else:
                    r[dst] = val(src)
            elif op == 'and':
                r['a'] &= val(args[0]); z, carry = r['a'] == 0, False
            elif op == 'xor':
                r['a'] ^= val(args[0]); z, carry = r['a'] == 0, False
            elif op == 'cp':
                v = val(args[0]); z, carry = r['a'] == v, r['a'] < v
            elif op == 'bit':
                z = not (val(args[1]) & (1 << args[0]))
            elif op == 'set':
                r[args[1]] |= 1 << args[0]
            elif op == 'inc':
                r[args[0]] = (r[args[0]] + 1) & 255; z = r[args[0]] == 0
            elif op == 'scf':
                carry = True
            elif op == 'jr':
                if condition(args[0]): pc = args[1]
            elif op == 'call':
                stack.append(pc); pc = args[1]
            elif op == 'ret':
                if condition(args[0] if args else None):
                    if stack: pc = stack.pop()
                    else: return r, carry
        raise AssertionError('codec did not terminate')


def hl(r):
    return r['h'] << 8 | r['l']


def audit(root=ROOT):
    vals = symbols(root)
    # The exact ordered roster is frozen, not merely the last ID/count.
    for rel, digest in ((CONSTS, '5ed13553f4afe4bbdc23dae7b3f68ab7d073fea8dae74175b868fac4da139b78'),
                        (DEX, 'bac8d2823b1c971de490702dba6764b5e7041b8a5714cde7ce04690fe1998ef9')):
        names = re.findall(r'^\s*const\s+(\w+)', (root / rel).read_text(), re.M)
        assert len(names) == 208 and hashlib.sha256('\n'.join(names).encode()).hexdigest() == digest
    assert vals['NUM_POKEMON'] == 208 and vals['HO_OH'] == 208
    for suffix, form, marker in [('ALOLA', 1, 0xfe), ('HISUI', 2, 0xfd), ('GALAR', 3, 0xfc),
                                 ('PALDEA_BLAZE', 4, 0xfb), ('PALDEA_COMBAT', 5, 0xfa), ('PALDEA_AQUA', 6, 0xf9)]:
        assert vals['FORM_' + suffix] == form and vals['REGIONAL_FORM_MARKER_' + suffix] == marker
    assert vals['FORM_NORMAL'] == 0
    assert vals['TRAINER_FORM_MON'] == 250
    assert vals['MON_SIDECAR_MOVE_MASK'] == 15
    assert vals['MON_SIDECAR_SPECIES_MASK'] == 16
    assert vals['MON_SIDECAR_RESERVED_MASK'] == 224
    assert vals['MON_SIDECAR_LIVE_REJECT_MASK'] == 240
    cpu = SourceCPU((root / CODE).read_text(), vals)
    counts = Counter()
    for low in range(256):
        for flags in range(256):
            good = 1 <= low <= 249 and flags < 32
            expected = low | ((flags & 16) << 4) if good else 0
            for entry, valid in ((DECODE, good), (RESOLVE, good and expected <= 208)):
                r, carry = cpu.run(entry, a=low, c=flags, hl=0xffff)
                assert carry == (not valid) and hl(r) == (expected if valid else 0), (entry, low, flags, r, carry)
                assert (r['b'], r['c'], r['d'], r['e']) == (0x97, flags, 0x5a, 0xa5)
                counts[entry] += 1
    # All 9-bit values, all possible sidecar bytes, plus invalid high bytes.
    for identity in list(range(512)) + [0x200, 0x201, 0x2f9, 0xff01, 0xffff]:
        low = identity & 255
        for flags in range(256):
            good = identity < 512 and 1 <= low <= 249 and flags < 32
            r, carry = cpu.run(ENCODE, c=flags, hl=identity)
            assert carry == (not good) and r['a'] == (low if good else 0)
            assert r['c'] == ((flags & 15) | ((identity >> 8) << 4) if good else flags)
            assert hl(r) == identity and (r['b'], r['d'], r['e']) == (0x97, 0x5a, 0xa5)
            counts[ENCODE] += 1
    # Check live persistence gates have not been relaxed, and shift masks
    # preserve bit 4 without leaking it into a move slot.
    for rel, reject, mask in [('engine/battle/extended_party_flags.asm', 1, 1), ('engine/battle/extended_pc_flags.asm', 2, 5)]:
        text = (root / rel).read_text()
        assert text.count('and MON_SIDECAR_LIVE_REJECT_MASK') == reject
        assert text.count('and MON_SIDECAR_MOVE_MASK') == mask
    text = (root / 'engine/battle/extended_move_slot_codec.asm').read_text()
    low_masks, upper_masks = text.split('\n.lowMasks\n', 1)[1].split('\n.upperMasks\n', 1)
    def db_values(s):
        return [evaluate(x.strip(), vals) for row in re.findall(r'^\s*db\s+(.+)$', s, re.M) for x in row.split(',')]
    lower, upper = db_values(low_masks), db_values(upper_masks)
    assert len(lower) == len(upper) == 4
    for flags in range(32):
        for slot in range(4):
            actual = flags & lower[slot] | (flags & upper[slot]) >> 1
            move_bits = flags & 15
            expected = flags & 16 | (move_bits & ((1 << slot) - 1)) | ((move_bits >> (slot + 1)) << slot)
            assert actual == expected
            counts['delete_slot'] += 1
    # The codec must stay isolated: no direct/far-call references elsewhere.
    consumers = Counter()
    terms = re.compile(r'\b(?:wPartySpecies|wBoxSpecies|wCurSpecies|wEnemyMonSpecies|wBattleMonSpecies|wPokedexNum|wcf91|wPartyMon[1-6]Species)\b')
    for p in root.rglob('*.asm'):
        if p in (root / CODE, root / "engine/species_storage_414b.asm", root / "engine/species_native_414d.asm", root / "engine/species_daycare_414g.asm", root / "engine/species_high_snapshot_414m.asm"): continue
        s = '\n'.join(x.split(';', 1)[0] for x in p.read_text().splitlines())
        assert not re.search(r'\b(?:' + '|'.join((DECODE, ENCODE, RESOLVE)) + r')\b', s), p
        n = len(terms.findall(s))
        if n: consumers[str(p.relative_to(root))] += n
    # New daycare reader is candidate-only: no active gameplay caller.
    for p in root.rglob('*.asm'):
        if p == root / 'engine/species_daycare_414g.asm': continue
        assert not re.search(r'\bReadLiveDayCareSpecies414G\b', '\n'.join(x.split(';',1)[0] for x in p.read_text().splitlines())), p
    assert 'SECTION "Species Identity Codec 414A", ROMX, BANK[$70]' in (root / 'main.asm').read_text()
    assert (root / 'main.asm').read_text().count('INCLUDE "' + CODE + '"') == 1
    return counts, consumers


if __name__ == '__main__':
    counts, consumers = audit(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT)
    for name, n in counts.items(): print(f'PASS {name}: {n}')
    print(f'PASS total: {sum(counts.values())} source-model cases')
    print(f'Inventory (lower bound): {len(consumers)} files, {sum(consumers.values())} identity-symbol occurrences')
    for path, count in sorted(consumers.items()): print(f'{count:3} {path}')
