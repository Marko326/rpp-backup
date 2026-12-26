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
CODE = 'engine/species_identity.asm'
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
    for rel, reject, mask in [('engine/battle/extended_party_flags.asm', 1, 1), ('engine/battle/extended_pc_flags.asm', 2, 2)]:
        text = (root / rel).read_text()
        assert text.count('and MON_SIDECAR_LIVE_REJECT_MASK') == reject
        assert text.count('and MON_SIDECAR_MOVE_MASK') == mask
    pc=(root/'engine/battle/extended_pc_flags.asm').read_text()
    assert pc.count('and $1f ; all four move flags and species bit') == 2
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
        if p in (root / CODE, root / "engine/species_storage.asm", root / "engine/species_native.asm", root / "engine/species_daycare_transfer.asm", root / "engine/species_high_snapshot.asm"): continue
        s = '\n'.join(x.split(';', 1)[0] for x in p.read_text().splitlines())
        # 415A authorizes each already validated saved party pair through the
        # unchanged low-only gate. Do not authorize other codec use here.
        if p == root / 'engine/species_party_persistence.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('AuthorizeHighPartyLoad415A::',1)[1].split('RestoreValidatedHighPartyFlags415A::',1)[0]
            assert 'call ValidateHighPartySnapshot415A\n    ret c' in gate
            assert 'call ResolveRegisteredSpeciesIdentity414A\n    pop hl\n    ret c' in gate
            s = s.replace(approved, '', 1)
        if p == root / 'engine/species_box_persistence.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 3
            for label, end in (('AuthorizeHighBoxPairs415B','AuthorizeHighCurrentBox415B'),
                               ('PreflightLiveCurrentBox415B','PreflightLiveHighParty415B'),
                               ('PreflightLiveHighParty415B','PreflightSave415B')):
                gate = s.split(label+'::',1)[1].split(end+'::',1)[0]
                assert gate.count(approved) == 1
            s = s.replace(approved,'')
        if p == root / 'engine/species_live_write.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate=s.split('CheckRegisteredPartyRoster415D::',1)[1].split('CheckRegisteredPartyAppend415D::',1)[0]
            assert 'call ReadPreparedPartySpecies415T\n    jr c,.bad\n    ld a,l\n'+approved+'\n    jr c,.bad' in gate
            s=s.replace(approved,'',1)
        if p == root / 'engine/species_capture.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('PreflightHighBall415E::',1)[1].split('CommitHighCapture415E::',1)[0]
            assert 'ld c,MON_SIDECAR_SPECIES_MASK\n'+approved+'\n    ret c' in gate
            assert 'call PreflightHighBall415E\n    jp c,.bad' in s
            s = s.replace(approved,'',1)
        if p == root / 'engine/species_wild_enemy.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('ValidateHighWildTarget415F::',1)[1].split('HighWildSlots415F::',1)[0]
            assert 'ld c,MON_SIDECAR_SPECIES_MASK\n'+approved+'\n    ret c' in gate
            assert s.count('call ValidateHighWildTarget415F\n    jr c,') == 2
            s = s.replace(approved,'',1)
        if p == root / 'engine/species_evolution.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('PrepareHighEvolution415I::',1)[1].split('HighEvolutionPartyPointer415I::',1)[0]
            assert 'call CheckRegisteredPartyRoster415D\n    ret c' in gate
            assert 'ld c,MON_SIDECAR_SPECIES_MASK\n'+approved+'\n    pop de\n    jr c,.badPop' in gate
            s=s.replace(approved,'',1)
        if p == root / 'engine/species_daycare_snapshot.asm':
            approved = '    jp ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 2
            live=s.split('CheckRegisteredDayCare415K::',1)[1].split('AuthorizeSavedDayCare415K::',1)[0]
            saved=s.split('AuthorizeSavedDayCare415K::',1)[1].split('BeginDayCareSave415K::',1)[0]
            assert 'call ReadPreparedDayCareSpecies414N\n    ret c\n    ld a,l\n'+approved in live
            assert 'call ValidateHighSpeciesSnapshot414M\n    ret c' in saved and approved in saved
            s = s.replace(approved,'')
        if p == root / 'engine/species_relearn.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('ReadRegisteredSelectedParty415L::',1)[1].split('PrepareIdentityRelearnList415L::',1)[0]
            assert 'call ReadSelectedPartyIdentity414O\n    ret c\n    ld a,l\n'+approved+'\n    ret c' in gate
            assert 'ret c\n    jp ClassifySelectedSpecies416F' in gate
            classifier = (root/'engine/species_native_runtime.asm').read_text().split('ClassifySelectedSpecies416F::',1)[1].split('LoadStagedSpeciesPalette414L::',1)[0]
            assert 'cp SPECIES_IDENTITY_LEGACY_COUNT + 1\n    jr nc,.native' in classifier
            assert 'call ValidateNativeHeader415U' in classifier and 'jr c,.bad' in classifier
            locator = (root/'engine/species_native_catalog.asm').read_text().split('ResolveStagedNativeCatalog414K::',1)[1].split('StagedSnubbullNativeRow414K::',1)[0]
            assert 'cp $40\n    jr c,.bad\n    cp $80\n    jr nc,.bad' in locator
            s = s.replace(approved,'',1)
        if p == root / 'engine/species_battle_identity.asm':
            approved = '    jp ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('LoadLowNativeBattleHeader416H::',1)[1].split('InvalidBattleHeader414O::',1)[0]
            assert 'push de\n    ld d,0\nLoadBattleNativeHeader416S::\n    ld e,a\n    callba MaterializeBattleNativeHeader416S\n    pop de\n    ret' in gate
            bridge = s.split('CheckRegisteredBattleHeader416S::',1)[1].split('SpeciesBattleIdentityEnd414O::',1)[0]
            assert 'ld a,d\n    cp 2\n    jr nc,.bad' in bridge
            assert 'swap a \n    ld c,a' in bridge or 'swap a\n    ld c,a' in bridge
            assert 'ld a,e\n'+approved in bridge
            adapter = (root/'engine/species_johto_runtime.asm').read_text().split('MaterializeBattleNativeHeader416S::',1)[1].split('ASSERT BANK(MaterializeBattleNativeHeader416S)',1)[0]
            assert 'cp SPECIES_IDENTITY_LEGACY_COUNT + 1\n    jr c,.bad\n    jr nz,.registered' in adapter
            assert 'callba CheckRegisteredBattleHeader416S\n    ret c\n.sample\n    xor a\n    ret' in adapter
            assert '.registered\n    callba CheckRegisteredBattleHeader416S\n    ret c\n    or 1\n    ret' in adapter
            assert adapter.count('call ClassifyBattleNativeData416U') == 3
            assert 'call ClassifyBattleNativeData416U\n    ret c\n    jr z,.sample\n    jpba MaterializeJohtoHeader416O' in adapter
            assert 'call ClassifyBattleNativeData416U\n    ret c\n    jr z,.sample\n    callba ResolveJohtoFrontPicture416U' in adapter
            assert s.count('cp SPECIES_IDENTITY_LEGACY_COUNT + 1\n    jr nc,LoadLowNativeBattleHeader416H') == 3
            selected = s.split('PrepareSelectedPartyBattleHeader416T::',1)[1].split('CheckRegisteredBattleHeader416S::',1)[0]
            assert s.count('call PrepareSelectedPartyBattleHeader416T') == 2
            assert 'call ReadSelectedPartyIdentity414O\n    ret c' in selected
            assert 'cp SPECIES_IDENTITY_LEGACY_COUNT + 1\n    jr nc,.native' in selected
            assert 'ld d,h\n    ld e,l\n    callba MaterializeBattleNativeHeader416S\n    ret c' in selected
            assert 'or 1\n    ret' in selected
            wild = (root/'engine/species_wild_enemy.asm').read_text()
            initial = wild.split('LoadInitialEnemyHeader415F::',1)[1].split('TryWriteWildEnemyMoves415F::',1)[0]
            assert 'call ValidateHighWildTarget415F\n    jr c,.bad' in initial and 'callba MaterializeBattleNativeHeader416S\n    jr c,.bad' in initial
            assert 'jp ValidateNativeHeader415U' in wild
            exp = (root/'engine/species_party_summary.asm').read_text().split('LoadBattleExperienceHeader415A::',1)[1]
            assert 'call ReadPreparedPartySpecies415T\n    ret c\n    ld a,h\n    cp 1\n    jr nz,.bad' in exp
            assert 'ld d,h\n    ld e,l\n    jpba MaterializeBattleNativeHeader416S' in exp
            s = s.replace(approved,'',1)
        if p == root / 'engine/species_battle_display.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('ResolveLowBattleDisplay416I::',1)[1].split('SpeciesBattleDisplayEnd414P::',1)[0]
            assert 'ld c,0\n'+approved+'\n    ret c\n    ld d,h\n    ld e,l' in gate
            assert 'call ResolveLowBattleDisplay416I\n    jr c,.unknown' in s
            assert 'call ResolveLowBattleDisplay416I\n    ret c\nPlayNativeBattleCry416I::' in s
            s = s.replace(approved,'',1)
        if p == root / 'engine/species_national_rows.asm':
            approved = '    call ResolveRegisteredSpeciesIdentity414A'
            assert s.count(approved) == 1
            gate = s.split('NextRegisteredNationalSpecies415P::',1)[1]
            assert 'ld a,e\n'+approved+'\n    pop hl\n    pop bc\n    jr c,.loop' in gate
            assert 'cp 2\n    jr nc,.loop' in gate
            s = s.replace(approved,'',1)
        assert not re.search(r'\b(?:' + '|'.join((DECODE, ENCODE, RESOLVE)) + r')\b', s), p
        n = len(terms.findall(s))
        if n: consumers[str(p.relative_to(root))] += n
    # New daycare reader is candidate-only: no active gameplay caller.
    for p in root.rglob('*.asm'):
        if p == root / 'engine/species_daycare_transfer.asm': continue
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
