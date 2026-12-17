"""414M source-instruction tests, not RGBDS or MBC hardware emulation."""
import binascii
from pathlib import Path
import sys
import re
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from ref414_species_native_audit import NativeCPU, roster, memory, CODE
from ref414_species_storage_audit import RECORD_PTR, ROSTER_PTR, pack
HEADER, FLAGS = 0x3000, 0x3100
PARTY_HEADER, BOX_HEADER, DAY_HEADER = 0x3200, 0x3204, 0x3208
LEGACY, MAGIC0, MAGIC1, CHECKSUM, LIVE_NATIVE = 0x3500, 0x3506, 0x3507, 0x3508, 0x4000
LEARNING, STATUS, ACTIVE = 0xc020, 0xc021, 0xc022
BUILD = 'BuildHighSpeciesSnapshot414M'
CHECK = 'ValidateHighSpeciesSnapshot414M'
READ = 'ReadHighSpeciesSnapshotPairs414M'
BEGIN = 'BeginHighSpeciesSnapshot414M'
SEAL = 'SealHighSpeciesSnapshot414M'
GUARD = 'IsHighSpeciesHeader414M'


def make_cpu():
    code = (ROOT / 'engine/species_high_snapshot_414m.asm').read_text()
    code = '\n'.join(l for l in code.splitlines() if not l.startswith('DEF '))
    bridge = (ROOT / 'engine/species_party_save_414e.asm').read_text()
    bridge = '\n'.join(l for l in bridge.splitlines() if not l.startswith('DEF '))
    legacy = (ROOT/'engine/battle/extended_party_flags.asm').read_text()
    legacy = '\n'.join(l for l in legacy.splitlines() if ' EQU ' not in l)
    party = (ROOT/'engine/species_party_persistence_415a.asm').read_text()
    party = '\n'.join(l for l in party.splitlines() if not l.startswith('DEF '))
    copy = '\n.fast\n'+(ROOT/'home/copy.asm').read_text().split('\nCopyData::',1)[1].split('\n.fast\n',1)[1].split('\n\n',1)[0]
    fill = (ROOT/'home.asm').read_text().split('FillMemory::',1)[1].split('\n\n',1)[0]
    day = (ROOT / 'engine/species_daycare_414g.asm').read_text().split('DecodePackedDayCareSidecar414G::', 1)[1].split('ReadDayCareMoveMask414G::', 1)[0]
    cpu = NativeCPU(ROOT, (ROOT / CODE).read_text() + '\n' + bridge + '\n' + legacy + '\nDecodePackedDayCareSidecar414G::' + day + '\n' + code + '\n' + party + '\nCopyData::' + copy + '\nFillMemory::' + fill)
    cpu.vals.update({'LOW(STAGED_SNUBBULL_414J)': 1, 'LOW(STAGED_GRANBULL_414J)': 2,
        'wPartyDataEnd - wPartyDataStart': 404, 'wBoxDataEnd - wBoxDataStart': 1122,
        'wDayCareMon2Name - wDayCareInUse': 56, 'wDayCareMon - wDayCareInUse': 23,
        'SPECIES_RECORD_BYTES': 44, 'HIGH_SNAPSHOT_MAGIC0_414M': 0xe5,
        'HIGH_SNAPSHOT_PENDING_414M': 0xe6, 'HIGH_SNAPSHOT_MAGIC1_414M': 0x4d,
        'sSpeciesIdentityHeader414B': PARTY_HEADER, 'sSpeciesCurrentBoxHeader414F': BOX_HEADER,
        'sSpeciesDayCareHeader414G': DAY_HEADER, 'sSpeciesStoredBoxHeadersBank2_414F': 0x3400, 'NUM_BOXES / 2': 6,
        'sPartyData':ROSTER_PTR, 'sSpeciesPartyRecord414B':RECORD_PTR, 'wPartyCount':LIVE_NATIVE,
        'sExtendedPartyMoveFlags':LEGACY, 'sExtendedPartyFlagsMagic0':MAGIC0,
        'sExtendedPartyFlagsMagic1':MAGIC1, 'sExtendedPartyFlagsChecksum':CHECKSUM,
        'EXT_PARTY_MAGIC_0':0xd3, 'EXT_PARTY_MAGIC_1':0x69, 'EXT_PARTY_CHECK_SEED':0xb7,
        'PARTY_SNAPSHOT_MAGIC0':0xe4, 'PARTY_SNAPSHOT_MAGIC1':0x41,
        'HIGH_PARTY_FLAGS_MAGIC0_415A':0xd5, 'HIGH_PARTY_FLAGS_MAGIC1_415A':0x6a,
        'wExtendedLearningMoveOrdinal':LEARNING,'wExtendedStatusMoveFlags':STATUS,'wExtendedActiveMoveOrdinal':ACTIVE})
    append_box_code(cpu)
    from test_ref414_battle_identity import append_source
    lady=(ROOT/'engine/species_daycare_415k.asm').read_text().split('; Read the actual returned',1)[0]
    legacy_day=(ROOT/'engine/species_daycare_save_414g.asm').read_text()
    legacy_day='\n'.join(l for l in legacy_day.splitlines() if not l.startswith('DEF '))
    append_source(cpu,lady+'\n'+legacy_day)
    cpu.vals.update({'sMainData + (wDayCareInUse - wMainDataStart)':0x5000,
        'sMainData + (wDayCareMon - wMainDataStart)':0x5017,
        'sSpeciesDayCareRecord414B':0x5100,'wDayCareInUse':0xc030,
        'DAYCARE_SNAPSHOT_MAGIC0':0xe4,'DAYCARE_SNAPSHOT_MAGIC1':0x43})
    return cpu


def append_box_code(cpu):
    source = '\n'.join((ROOT/name).read_text() for name in (
        'engine/species_box_save_414f.asm','engine/battle/extended_pc_flags.asm',
        'engine/species_box_persistence_415b.asm','engine/species_live_write_415d.asm'))
    source = re.sub(r'^(\w+):$',r'\1::',source,flags=re.M)
    scope = ''
    for raw in source.splitlines():
        line = raw.split(';',1)[0].strip()
        if not line or line.startswith(('ASSERT ','DEF ','dw ')) or ' EQU ' in line: continue
        if line.endswith('::'):
            scope=line[:-2];cpu.labels[scope]=len(cpu.code);continue
        if re.fullmatch(r'\.\w+',line):
            cpu.labels[scope+line]=len(cpu.code);continue
        op,*args=line.split(None,1)
        cpu.code.append((scope,op,[v.strip() for v in args[0].split(',')] if args else []))
    cpu.vals.update({'sExtendedCurrentBoxMoveFlags':0x3600,'sSpeciesCurrentBoxRecord414B':0x3700,
        'sLiveCurrentBoxMoveFlags415D':0x3650,'sLiveCurrentBoxChecksum415D':0x3664,
        'sLiveCurrentBoxMagic0415D':0x3665,'sLiveCurrentBoxMagic1415D':0x3666,
        'sCurBoxData':0x3800,'sExtendedCurrentBoxChecksum':0x3614,'sExtendedCurrentBoxMagic0':0x3615,
        'sExtendedCurrentBoxMagic1':0x3616,'HIGH_BOX_MAGIC0_415B':0xa8,'HIGH_BOX_MAGIC1_415B':0x52,
        'EXT_BOX_MAGIC_0':0xa7,'EXT_BOX_MAGIC_1':0x51,'EXT_BOX_SEED':0xb7,
        'wNumInBox':0x8000,'wBoxDataStart':0x8000,'wCurrentBoxNum':0xc100,
        'wExtendedMoveFlagsScratch':0xc101,'wHaltAudio':0xc102,
        'MBC1SRamEnable':0xc103,'MBC1SRamBankingMode':0xc104,'MBC1SRamBank':0xc105,
        'SRAM_ENABLE':10,'BOX_SNAPSHOT_MAGIC0':0xe4,'BOX_SNAPSHOT_MAGIC1':0x42,
        'SPECIES_RECORD_CURRENT_BOX':1,'SPECIES_RECORD_FIRST_STORED':2,'NUM_BOXES':12})


def run(cpu, entry, mem, **kw):
    return cpu.run(entry, extra_mem=memory(0x3600,bytes(23)) | memory(0x3650,bytes(23)) | {0x5000:0} | mem, max_steps=180000, **kw)


def get(mem, addr, count):
    return bytes(mem[addr+i] for i in range(count))


def fixture(domain, pairs):
    if domain == 14:
        native = bytearray(range(56))
        low, flag = pairs[0]
        native[0] = 1 | ((flag & 16) >> 1) | ((flag & 15) << 4)
        native[23] = low
    else:
        native = roster(domain, pairs)
        size = 404 if domain == 0 else 1122
        native += bytes(i % 256 for i in range(size-len(native)))
    return (memory(ROSTER_PTR, native) | memory(RECORD_PTR, bytes(44)) |
            memory(HEADER, bytes(4)) | memory(FLAGS, bytes(f for _, f in pairs))), bytes(native)


def build(cpu, domain, mem):
    return run(cpu, BUILD, mem, a=domain, b=FLAGS >> 8, c=FLAGS & 255)


def validate(cpu, domain, mem, entry=CHECK, **kw):
    return run(cpu, entry, mem, a=domain, b=HEADER >> 8, c=HEADER & 255, **kw)


def test_all_domains_mixed_identity_and_binding_crc():
    cpu = make_cpu()
    for domain in range(15):
        pairs = [(1, 11), (1, 27), (2, 16), (208, 15)] if domain < 14 else [(2, 31)]
        mem, native = fixture(domain, pairs)
        started = run(cpu, BEGIN, mem, hl=HEADER)[4]
        assert get(started, HEADER, 2) == b'\xe6\x4d'
        out = build(cpu, domain, started)
        record = pack(domain, pairs)
        crc = binascii.crc_hqx(native + record, 0xffff)
        assert (out[0], out[1], out[3]) == (RECORD_PTR, crc, False)
        assert get(out[4], RECORD_PTR, 44) == record
        assert get(out[4], ROSTER_PTR, len(native)) == native
        assert validate(cpu, domain, out[4])[3]
        trace = []
        sealed = run(cpu, SEAL, out[4], hl=HEADER, de=crc, write_trace=trace)
        assert not sealed[3] and trace[-1] == (HEADER, 0xe5)
        assert get(sealed[4], HEADER, 4) == b'\xe5\x4d' + crc.to_bytes(2, 'little')
        trace = []
        recovered = validate(cpu, domain, sealed[4], READ, write_trace=trace)
        assert (recovered[0], recovered[6][1], recovered[3]) == (RECORD_PTR+2, len(pairs), False)
        assert not trace
        assert get(recovered[4], recovered[0], len(pairs)*2) == bytes(v for p in pairs for v in p)
        for addr in (HEADER+2, ROSTER_PTR+len(native)-1, RECORD_PTR+3):
            bad = sealed[4].copy(); bad[addr] ^= 1
            result = validate(cpu, domain, bad, READ)
            assert (result[0], result[6][1], result[3]) == (0, 0, True)
        assert validate(cpu, (domain+1)%15, sealed[4])[3]


def test_storage_gate_no_alias_and_no_unregistered_ids():
    cpu = make_cpu()
    for low in (0, 1, 2, 3, 208, 209, 249, 250, 255):
        for flag in range(256):
            result = run(cpu, 'ResolveStorageSpeciesIdentity414M', {}, a=low, c=flag)
            valid = flag < 32 and (low in (1, 2) if flag & 16 else 1 <= low <= 208)
            assert (result[0], result[3]) == ((low + (256 if flag & 16 else 0), False) if valid else (0, True))
    for pairs in ([], [(1,0)], [(3,16)], [(1,32)], [(209,0),(1,16)]):
        m, _ = fixture(0, pairs)
        assert build(cpu, 0, m)[3]
    for pairs in ([(1,0)], [(3,16)]):
        m, _ = fixture(14, pairs)
        assert build(cpu, 14, m)[3]


def test_pending_committed_markers_and_main_save_guard():
    cpu = make_cpu()
    for first, second, blocked in ((0,0,False),(0xe4,0x41,False),(0xe5,0x4d,True),(0xe6,0x4d,True),(0xe5,0,False)):
        header = bytes([first,second,0,0])
        assert run(cpu, GUARD, memory(HEADER, header), hl=HEADER)[3] == blocked
        for address in (PARTY_HEADER, BOX_HEADER, DAY_HEADER):
            m = memory(PARTY_HEADER, bytes(12)) | memory(LEGACY, bytes(9)) | memory(address, header)
            assert run(cpu, 'RejectHighSpeciesMainSave414M', m)[3] == blocked
    assert run(cpu, SEAL, memory(HEADER, bytes(4)), hl=HEADER, de=1)[3]
    save = (ROOT / 'engine/save.asm').read_text()
    for label, end, native in [('LoadSAV0:', 'LoadSAV1:', 'ld de, wPlayerName'), ('LoadSAV2:', 'SAVBadCheckSum:', 'ld de, wPartyDataStart')]:
        code = save.split(label, 1)[1].split(end, 1)[0]
        assert code.index('callba RejectHighSpeciesMainSave414M') < code.index(native)
    high = (ROOT/'engine/species_high_snapshot_414m.asm').read_text()
    assert 'LoadSAV1:\n\tjpba LoadSAV1HighGuard414M' in save
    load1 = high.split('LoadSAV1HighGuard414M::',1)[1].split('SAVCheckSumForLoad414M::',1)[0]
    assert load1.index('call RejectHighSpeciesMainSave414M') < load1.index('ld de, wBoxDataStart')
    old_crc = save.split('SAVCheckSum:\n',1)[1].split('CalcIndividualBoxCheckSums:',1)[0].strip()
    new_crc = high.split('SAVCheckSumForLoad414M::\n',1)[1].split('SpeciesHighSnapshotEnd414M::',1)[0].strip()
    assert old_crc == new_crc
    switch = save.split('ChangeBox::', 1)[1].split('WhenYouChangeBoxText:', 1)[0]
    assert switch.index('callba RejectHighSpeciesStoredBoxes414M') < switch.index('call z, EmptyAllSRAMBoxes') < switch.index('call CopyBoxToOrFromSRAM')
    assert 'INCLUDE "engine/species_high_snapshot_414m.asm"' in (ROOT/'main.asm').read_text()


def test_stored_bank_guard_checks_every_header_without_writes():
    cpu = make_cpu()
    m = memory(0x3400, bytes(24))
    assert not run(cpu, 'RejectHighSpeciesStoredBank414M', m)[3]
    for slot in range(6):
        for first in (0xe5, 0xe6):
            changed = m | memory(0x3400 + slot * 4, bytes([first, 0x4d]))
            trace = []
            assert run(cpu, 'RejectHighSpeciesStoredBank414M', changed, write_trace=trace)[3]
            assert not trace
