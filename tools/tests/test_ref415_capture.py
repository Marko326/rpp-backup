"""415E actual capture-source routes; no ROM, hardware or normal-mode gate override.
Future high-success fixtures explicitly replace only registration with storage gate.
The underlying roster, box, sidecar, native-data and dex writers execute source.
"""
from pathlib import Path
import re
from test_ref414_party_admission import party_cpu, party_mem, PARTY, FLAGS, OT, NICKS, PLAYER_NAME, NAMEBUF, BATTLE, LINK, BANK, NAMES
from test_ref414_creation import MON
from test_ref414_live_transfer import cpu_model as transfer_cpu, BOX, BFLAGS, AUDIO, ENABLE, MODE, BANK as SRAM_BANK
from test_ref414_dex_metadata_live import make_cpu as dex_cpu, OWN, SEEN, EXTRA, IE
from test_ref414_battle_identity import append_source, PAGES
from test_ref415_live_write import sidecar
from ref414_species_native_audit import memory, roster

ROOT=Path(__file__).resolve().parents[2]
BOX_OT, BOX_NICKS=BOX+682,BOX+902
ENEMY, ORIGINAL, LEVEL, DVS, HP, STATUS, ENEMY_STATE, BATTLE_TYPE, CAPTURED, NICK, ANIM=0xc600,0xc601,0xc602,0xc603,0xc605,0xc607,0xc608,0xc609,0xc60a,0xc610,0xc61c
TABLE=0x5b00
MESSAGES=[0x4400+i*8 for i in range(5)]
OUTCOMES=(0x10,0x20,0x61,0x62,0x63)


def model(authorize=False):
    cpu=party_cpu(); tc=transfer_cpu(); dc=dex_cpu()
    def merge(other, start=0):
        offset=len(cpu.code)-start
        cpu.code.extend(other.code[start:]);cpu.labels.update({k:v+offset for k,v in other.labels.items() if v>=start})
    cpu.vals.update(tc.vals);merge(tc,tc.labels['ExtendedPCEnableBank1'])
    cpu.vals.update(dc.vals);merge(dc)
    # The live party helpers must use the same synthetic roster as the builder.
    cpu.vals.update({'wPartyCount':PARTY,'wPartySpecies':PARTY+1,'wPartyMons':PARTY+8,'wExtendedPartyMoveFlags':FLAGS,
        'wBoxSpecies':BOX+1,'wBoxMons':BOX+22,'wBoxMonOT':BOX_OT,'wBoxMonNicks':BOX_NICKS,
        'wBattleSpeciesPages414O':PAGES,'wEnemyMonSpecies':ENEMY,'wEnemyMonSpecies2':ORIGINAL,'wEnemyMonLevel':LEVEL,
        'wEnemyMonDVs':DVS,'wEnemyMonHP':HP,'wEnemyMonStatus':STATUS,'wEnemyBattleStatus3':ENEMY_STATE,
        'wBattleType':BATTLE_TYPE,'wCapturedMonSpecies':CAPTURED,'wEnemyMonNick':NICK,'wPokeBallAnimData':ANIM,
        'BATTLE_TYPE_SAFARI':2,'Transformed':3,'ResolveBallOutcome415E.messages':TABLE})
    # Metadata model also defines the candidate decoder. Restore registration
    # gate from the real production codec, or opt in to future fixture only.
    src=(ROOT/'engine/species_identity_414a.asm').read_text()
    append_source(cpu,src)
    if authorize:
        append_source(cpu,'ResolveRegisteredSpeciesIdentity414A::\n    jp ResolveStorageSpeciesIdentity414M\n')
    pc=(ROOT/'engine/battle/extended_pc_flags.asm').read_text()
    init=pc[pc.index('EnsureExtendedCurrentBoxFlags:'):pc.index('; Called once on a new game;')]
    append_source(cpu,re.sub(r'^(\w+):$',r'\1::',init,flags=re.M))
    code=(ROOT/'engine/species_capture_415e.asm').read_text()
    code=code[:code.index('\n.messages\n')]+ '\n'+ code[code.index('PreflightHighBall415E::'):]
    append_source(cpu,code.replace('ld hl,.messages','ld hl,ResolveBallOutcome415E.messages'))
    return cpu


def fixture(pairs=((1,3),(208,15)), box=((2,7),), identity=1):
    m=party_mem(list(pairs));m|=memory(BOX,roster(1,box));m|=memory(BOX_OT,b'\xa5'*220)|memory(BOX_NICKS,b'\xa5'*220)
    m|=memory(BFLAGS,sidecar(box));m|=memory(BFLAGS+0x40,b'\xa5'*23)
    m|=memory(OWN,bytes(52))|memory(EXTRA,bytes(74))|memory(NICK,b'\xa5'*11)
    m.update({PAGES:10,ENEMY:identity,ORIGINAL:identity,LEVEL:23,DVS:0x2a,DVS+1:0xaa,HP:0,HP+1:7,STATUS:8,ENEMY_STATE:0,BATTLE_TYPE:0,CAPTURED:0,BATTLE:1,LINK:0,BANK:1,IE:31,AUDIO:7,ENABLE:0,MODE:0,SRAM_BANK:0,ANIM:0x43})
    m|=memory(TABLE,b''.join(bytes([x])+a.to_bytes(2,'little') for x,a in zip(OUTCOMES,MESSAGES)))
    return m


def test_ball_result_all_bytes_match_stock_classification():
    cpu=model();m=fixture()
    for value in range(256):
        out=cpu.run('ResolveBallOutcome415E',extra_mem=m|{ANIM:value})
        assert out[3]==(value in OUTCOMES)
        if out[3]:assert out[0]==MESSAGES[OUTCOMES.index(value)]


def test_closed_gate_and_low_original_never_modify_rosters_or_dex():
    cpu=model();m=fixture();trace=[]
    assert cpu.run('PreflightHighBall415E',extra_mem=m,write_trace=trace)[3]
    assert not trace
    out=cpu.run('CommitHighCapture415E',extra_mem=m,write_trace=trace)
    assert out[3] and out[6][0] and not trace
    # Current page high but original low (Transform) remains stock capture.
    out=cpu.run('CommitHighCapture415E',extra_mem=m|{PAGES:2},write_trace=trace)
    assert not out[3] and not trace


def test_future_high_party_capture_preserves_old_data_and_dex_page():
    cpu=model(True)
    for n in range(6):
        for identity in (1,2):
            pairs=[(1,0),(1,31),(208,15),(2,0),(2,16)][:n];m=fixture(pairs,identity=identity);trace=[]
            out=cpu.run('CommitHighCapture415E',extra_mem=m,write_trace=trace)
            assert out[3] and not out[6][0]
            r=out[4];slot=PARTY+8+n*44
            assert (r[PARTY],r[PARTY+1+n],r[PARTY+2+n],r[FLAGS+n],r[CAPTURED])==(n+1,identity,255,16,identity)
            assert bytes(r[slot+j] for j in range(44))==bytes(r[MON+j] for j in range(44))
            assert bytes(r[slot+j] for j in (1,2,4,27,28,33))==bytes((0,7,8,0x2a,0xaa,23))
            assert bytes(r[NICKS+n*11+j] for j in range(11))==NAMES[identity-1].ljust(11,b'\x50')
            assert all(r[PARTY+8+j]==m[PARTY+8+j] for j in range(44*n))
            assert all(r[OWN+j]==0 for j in range(52))
            bit=249+identity-209
            assert r[EXTRA+bit//8]==r[EXTRA+37+bit//8]==1<<(bit%8)
            assert trace.index((PARTY,n+1))<trace.index((CAPTURED,identity))
            assert (r[BANK],r[IE])==(1,31)


def test_future_full_party_box_capture_only_modifies_live_sidecar():
    cpu=model(True);party=[(1,0),(1,16),(208,15),(2,0),(2,16),(208,1)]
    for n in (0,1,19):
        for identity in (1,2):
            box=([(1,0),(1,31),(2,0)]+[(208,7)]*19)[:n];m=fixture(party,box,identity);trace=[]
            out=cpu.run('CommitHighCapture415E',extra_mem=m,write_trace=trace)
            assert out[3] and not out[6][0]
            r=out[4];slot=BOX+22+n*33
            assert (r[BOX],r[BOX+1+n],r[BOX+2+n],r[CAPTURED])==(n+1,identity,255,identity)
            assert bytes(r[slot+j] for j in range(33))==bytes(r[MON+j] for j in range(33))
            assert bytes(r[BFLAGS+j] for j in range(23))==sidecar(box+[(identity,16)])
            assert all(r[BFLAGS+0x40+j]==m[BFLAGS+0x40+j] for j in range(23))
            assert (r[AUDIO],r[ENABLE],r[MODE])==(7,0,0)
            assert trace.index((BOX,n+1))<trace.index((CAPTURED,identity))


def test_future_rejects_full_malformed_or_unsupported_context_before_publication():
    cpu=model(True);m=fixture();full=fixture([(1,0)]*6,[(1,0)]*20)
    cases=[full,m|{PAGES:8},m|{PAGES:42},m|{ENEMY:2},m|{ORIGINAL:3,ENEMY:3},m|{LEVEL:0},m|{LEVEL:101},m|{HP+1:0},m|{HP+1:24},m|{ENEMY_STATE:8},m|{BATTLE_TYPE:2},m|{LINK:1},m|{BANK:2},m|{BATTLE:2},m|{PARTY+8:2},fixture([(1,0)]*6,[(1,16)])|{BFLAGS+20:0}]
    for m in cases:
        trace=[];out=cpu.run('CommitHighCapture415E',extra_mem=m,write_trace=trace)
        assert out[3] and out[6][0]
        assert not any(PARTY<=a<PARTY+404 or BOX<=a<BOX+1122 or FLAGS<=a<FLAGS+6 or BFLAGS<=a<BFLAGS+23 or EXTRA<=a<EXTRA+74 or a==CAPTURED for a,_ in trace)


def test_actual_item_dispatch_keeps_legacy_and_fails_before_ball_spend():
    s=(ROOT/'engine/items/items.asm').read_text().split('BallAnyway:',1)[1].split('ItemUseBallText00:',1)[0]
    assert s.index('callba PreflightHighBall415E')<s.index('dec [hl] ; remove a Safari Ball')
    assert s.index('callba CommitHighCapture415E')<s.index('callba RegionalFormReloadCapturedWildEnemyMonData')
    assert 'jp c,.highHandled' in s and 'jpba FinishHighCapture415H' in s
    ui=(ROOT/'engine/species_capture_ui_415h.asm').read_text()
    assert 'jr nz,.success\n    jpba ItemUseNotTime' in ui and 'jpba BallAnyway.done' in ui
    gate=(ROOT/'engine/species_identity_414a.asm').read_text().split('ResolveRegisteredSpeciesIdentity414A::',1)[1]
    assert 'ld a, h\n    and a\n    jr nz, .invalid' in gate
