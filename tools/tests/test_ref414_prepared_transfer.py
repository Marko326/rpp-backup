"""414N prepared-buffer transfer source-model tests, not ROM emulation."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from ref414_species_identity_audit import symbols
from ref414_species_storage_audit import CPU
from ref414_species_native_audit import roster, memory

NATIVE, SIDECAR = 0x2000, 0x3000
READ = 'ReadPreparedRosterSpecies414N'
WRITES = ('WritePreparedPartySpecies414N', 'WritePreparedBoxSpecies414N')
DAY_READ = 'ReadPreparedDayCareSpecies414N'
DAY_WRITE = 'WritePreparedDayCareSpecies414N'
MOVE = 'ReplacePreparedSpeciesMoveMask414N'


def make_cpu():
    # Reuse the existing LR35902 instruction runner, without the unrelated
    # live removal / SRAM setup. Every routine executed here is real source.
    cpu = CPU.__new__(CPU)
    cpu.vals = symbols(ROOT)
    cpu.vals.update({'PARTY_LENGTH': 6, 'MONS_PER_BOX': 20,
                     'wPartyMons - wPartyCount': 8, 'wBoxMons - wNumInBox': 22,
                     'wPartyMon2 - wPartyMon1': 44, 'wBoxMon2 - wBoxMon1': 33,
                     'wDayCareMon - wDayCareInUse': 23,
                     'LOW(STAGED_SNUBBULL_414J)': 1, 'LOW(STAGED_GRANBULL_414J)': 2})
    high = (ROOT/'engine/species_high_snapshot_414m.asm').read_text()
    resolver = high.split('ResolveStorageSpeciesIdentity414M::', 1)[1].split('; HL=structurally', 1)[0]
    transfer = high.split('SpeciesTransferStart414N::', 1)[1]
    day = (ROOT/'engine/species_daycare_414g.asm').read_text().split('DecodePackedDayCareSidecar414G::', 1)[1].split('ReadDayCareMoveMask414G::', 1)[0]
    src = (ROOT/'engine/species_identity_414a.asm').read_text() + '\nResolveStorageSpeciesIdentity414M::' + resolver + '\nDecodePackedDayCareSidecar414G::' + day + '\nSpeciesTransferStart414N::' + transfer
    cpu.code, cpu.labels = [], {}
    scope = ''
    for line in src.splitlines():
        line = line.split(';', 1)[0].strip()
        if not line or line.startswith('ASSERT '):
            continue
        if line.endswith('::'):
            scope = line[:-2]
            cpu.labels[scope] = len(cpu.code)
            continue
        if re.fullmatch(r'\.\w+', line):
            cpu.labels[scope+line] = len(cpu.code)
            continue
        op, *args = line.split(None, 1)
        cpu.code.append((scope, op, [v.strip() for v in args[0].split(',')] if args else []))
    return cpu


def execute(cpu, entry, mem=None, **kw):
    trace = []
    out = cpu.run(entry, de=NATIVE, hl=SIDECAR, extra_mem=mem or {}, write_trace=trace, **kw)
    return out, trace


def valid(low, flag):
    return flag < 32 and (low in (1, 2) if flag & 16 else 1 <= low <= 208)


def fixture(domain, pairs, flags=None):
    return memory(NATIVE, roster(domain, pairs)) | memory(SIDECAR, bytes(flags if flags is not None else [f for _, f in pairs]))


def test_every_active_party_box_slot_and_cross_domain_transfer():
    cpu = make_cpu()
    for source, cap in ((0, 6), (1, 20)):
        target = 1 - source
        target_cap = 20 if target else 6
        for slot in range(cap):
            for low, flag in ((1, 0), (1, 31), (2, 16), (208, 15)):
                pairs = [(1, 0)] * cap
                pairs[slot] = (low, flag)
                src = fixture(source, pairs)
                out, trace = execute(cpu, READ, src, a=slot, b=source)
                assert (out[0], out[2], out[3]) == (low + (256 if flag & 16 else 0), flag, False)
                assert not trace
                for dest in (0, target_cap-1):
                    dest_pairs = [(2, 0)] * target_cap
                    dest_pairs[dest] = (low, flag)
                    # Stale destination flag is intentionally invalid; writer
                    # validates the incoming pair, not that old flag.
                    dst = fixture(target, dest_pairs, [255]*target_cap)
                    result, trace = execute(cpu, WRITES[target], dst, a=dest, b=out[0]&255, c=out[2])
                    assert (result[0], result[3]) == (SIDECAR+dest, False)
                    assert trace == [(SIDECAR+dest, flag)]
                    readback, trace = execute(cpu, READ, result[4], a=dest, b=target)
                    assert (readback[0], readback[2], readback[3]) == (out[0], flag, False)
                    assert not trace


def test_full_sidecar_range_and_registered_storage_gate():
    cpu = make_cpu()
    for low in (0, 1, 2, 3, 208, 209, 249, 250, 255):
        for flag in range(256):
            allowed = valid(low, flag)
            mem = fixture(0, [(low, flag)])
            out, trace = execute(cpu, READ, mem, a=0, b=0)
            assert (out[0], out[2], out[3]) == ((low + (256 if flag & 16 else 0), flag, False) if allowed else (0, 0, True))
            assert not trace
            out, trace = execute(cpu, WRITES[0], mem, a=0, b=low, c=flag)
            assert (out[0], out[3]) == ((SIDECAR, False) if allowed else (0, True))
            assert trace == ([(SIDECAR, flag)] if allowed else [])


def test_invalid_roster_or_mismatched_source_never_writes():
    cpu = make_cpu()
    for domain, cap, offset, stride in ((0, 6, 8, 44), (1, 20, 22, 33)):
        for count in (0, cap+1, 255):
            mem = {NATIVE: count}
            for entry, b in ((READ, domain), (WRITES[domain], 1)):
                out, trace = execute(cpu, entry, mem, a=0, b=b, c=16)
                assert out[0] == 0 and out[3] and not trace
        for slot in range(cap):
            mem = fixture(domain, [(1, 16)]*cap)
            for broken in (mem | {NATIVE+1+cap: 0}, mem | {NATIVE+offset+slot*stride: 2}):
                for entry, b in ((READ, domain), (WRITES[domain], 1)):
                    out, trace = execute(cpu, entry, broken, a=slot, b=b, c=16)
                    assert out[0] == 0 and out[3] and not trace
            out, trace = execute(cpu, WRITES[domain], mem, a=slot, b=2, c=16)
            assert out[0] == 0 and out[3] and not trace
        for slot in (cap, 255):
            out, trace = execute(cpu, READ, mem, a=slot, b=domain)
            assert out[0] == 0 and out[3] and not trace
    for domain in (2, 14, 255):
        out, trace = execute(cpu, READ, {}, a=0, b=domain)
        assert out[0] == 0 and out[3] and not trace


def test_daycare_packed_roundtrip_and_no_write_on_failure():
    cpu = make_cpu()
    for state in range(8):
        for low in (0, 1, 2, 3, 208, 209):
            for flag in range(32):
                mem = {NATIVE: state | 0xf8, NATIVE+23: low}
                expected = (state & 1) and valid(low, flag)
                out, trace = execute(cpu, DAY_WRITE, mem, b=low, c=flag)
                assert out[3] == (not expected)
                if expected:
                    packed = state | ((flag & 16) >> 1) | ((flag & 15) << 4)
                    assert trace == [(NATIVE, packed)]
                    read, trace = execute(cpu, DAY_READ, out[4])
                    assert (read[0], read[2], read[3]) == (low + (256 if flag & 16 else 0), flag, False)
                    assert not trace
                else:
                    assert not trace
    for flag in (32, 128, 255):
        out, trace = execute(cpu, DAY_WRITE, {NATIVE: 1, NATIVE+23: 1}, b=1, c=flag)
        assert out[3] and not trace
    out, trace = execute(cpu, DAY_WRITE, {NATIVE: 1, NATIVE+23: 1}, b=2, c=16)
    assert out[3] and not trace
    for state, low in ((0xf8,1),(0x09,3),(1,209)):
        out, trace = execute(cpu, DAY_READ, {NATIVE:state,NATIVE+23:low})
        assert (out[0], out[2], out[3]) == (0,0,True) and not trace


def test_move_mask_replacement_never_touches_species_bit():
    cpu = make_cpu()
    for low in (0, 1, 2, 3, 208, 209):
        for flag in range(256):
            for mask in (0, 1, 7, 15, 16, 255):
                out, trace = execute(cpu, MOVE, a=mask, b=low, c=flag)
                allowed = valid(low, flag) and mask < 16
                assert (out[0], out[2], out[3]) == ((low + (256 if flag & 16 else 0), (flag & 16) | mask, False) if allowed else (0, flag, True))
                assert not trace
