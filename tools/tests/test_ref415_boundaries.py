"""Execute 415J guard source; link and animation I/O are stubbed, not emulated."""
from test_ref414_live_transfer import cpu_model, fixture, run, PARTY, PFLAGS, LADY, SLOT
from test_ref414_battle_identity import append_source
from ref414_species_native_audit import memory
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
EXP, HOF, SERIAL, CLOSED, RETURNED, PRINTED, EVENT = 0xc700,0xc703,0xc710,0xc720,0xc721,0xc722,0xc723


def model(authorize=False):
    cpu=cpu_model()
    cpu.vals.update(wDayCareMonSpecies=LADY+23,wDayCareMonExp=EXP,wNumHoFTeams=HOF,
                    wSerialPlayerDataBlock=SERIAL,SERIAL_PREAMBLE_BYTE=0xfd,
                    closed=CLOSED,returned=RETURNED,printed=PRINTED,event=EVENT,
                    LegacyLinkPartyText415J=0x5000)
    if authorize:
        append_source(cpu,'ResolveRegisteredSpeciesIdentity414A::\n    jp ResolveStorageSpeciesIdentity414M\n')
    src=(ROOT/'engine/species_boundaries_415j.asm').read_text().split('LegacyLinkPartyText415J:',1)[0]
    src=src.replace('CheckEvent EVENT_GOT_POKEDEX','ld a,[event]\n    bit 5,a').replace('callba ','call ')
    append_source(cpu,src+'''
CloseLinkConnection::
    ld a,1
    ld [closed],a
    ret
ReturnToCableClubRoom::
    ld a,1
    ld [returned],a
    ret
PrintText::
    ld a,1
    ld [printed],a
    ret
AnimateHallOfFame::
    jp BeginLegacyHallOfFameRecord415J
''')
    return cpu


def test_link_all_active_sidecar_bits_rejected_before_wire_write():
    cpu=model(True)
    for slot in range(6):
        for flag in range(32):
            pairs=[(1,0)]*6;pairs[slot]=(1,flag)
            m=fixture(party=pairs)|memory(SERIAL,b'\xa5'*8)|{CLOSED:0,RETURNED:0,EVENT:32,PRINTED:0}
            result,trace=run(cpu,m,'CheckLegacyLinkParty415J')
            assert result[3] == bool(flag) and not trace
            result,trace=run(cpu,m,'PrepareLegacyLinkTransfer415J')
            assert result[3] == bool(flag)
            if flag:
                assert trace==[(CLOSED,1),(RETURNED,1)]
            else:
                assert trace==[(SERIAL+i,0xfd) for i in range(6)]
            result,trace=run(cpu,m,'CheckCableClubAdmission415J')
            assert result[3] == bool(flag)
            assert trace == ([(PRINTED,1)] if flag else [])
    m=fixture(party=((1,0),))|{PFLAGS+5:0xff,EVENT:32}
    result,trace=run(cpu,m,'CheckLegacyLinkParty415J');assert not result[3] and not trace
    result,trace=run(cpu,m|{EVENT:0},'CheckCableClubAdmission415J');assert not result[3] and result[6][0] and not trace


def test_link_reject_empty_bad_count_list_or_struct():
    cpu=model()
    m=fixture(party=((1,0),(2,0)))
    for damaged in [fixture(party=()),m|{PARTY:7},m|{PARTY+3:0},m|{PARTY+8:2},m|{PFLAGS:0x80}]:
        result,trace=run(cpu,damaged,'CheckLegacyLinkParty415J');assert result[3] and not trace


def test_hof_keeps_old_records_when_high_or_invalid_and_saturates_count():
    cpu=model(True)
    for pairs,valid in [(((1,15),(208,1)),True),(((1,0),(1,16)),False),(((1,32),),False),((),False)]:
        for count in (0,1,49,255):
            m=fixture(party=pairs)|{HOF:count}
            result,trace=run(cpu,m,'BeginLegacyHallOfFameRecord415J')
            assert result[3] is not valid
            expected=min(count+1,255) if valid else count
            assert result[4][HOF]==expected
            assert trace==([(HOF,expected)] if valid and count!=255 else [])


def test_save_daycare_never_allows_unloadable_active_identity():
    for authorized in (False,True):
        cpu=model(authorized)
        for lady,valid in [(None,True),((1,0),True),((208,15),True),((1,16),authorized),((2,31),authorized),((3,16),False),((0,0),False),((209,0),False)]:
            m=fixture(lady=lady)
            out,trace=run(cpu,m,'CheckSaveDayCare415J');assert out[3] is not valid and not trace
    out,trace=run(cpu,fixture(lady=None)|{LADY:8},'CheckSaveDayCare415J');assert not out[3] and not trace


def test_daycare_low_growth_carry_and_saturation_high_does_not_grow():
    cpu=model()
    for packed,low,valid in [(1,1,True),(0xf7,208,True),(0,1,False),(9,1,False),(0xf9,2,False),(1,0,False),(1,209,False)]:
        for exp in (0,255,65535,0x4ffffe,0x4fffff,0x500000,0x500001):
            m=fixture()|{LADY:packed,LADY+23:low}|memory(EXP,exp.to_bytes(3,'big'))
            out,trace=run(cpu,m,'IncrementLegacyDayCareExp415J')
            expected=exp+1 if valid and exp<0x500000 else exp
            assert int.from_bytes(bytes(out[4][EXP+i] for i in range(3)),'big')==expected
            assert all(EXP<=addr<EXP+3 for addr,_ in trace)
            if not valid or exp>=0x500000:assert not trace


def test_daycare_low_member_transfer_with_unrelated_registered_high():
    cpu=model(True)
    pairs=((1,16),(2,7),(208,0))
    for slot,ok in [(0,True),(1,True),(2,True)]:
        out,trace=run(cpu,fixture(3,party=pairs,slot=slot,lady=None));assert out[3] is not ok and not trace
    out,trace=run(cpu,fixture(2,party=pairs,lady=(2,15)));assert not out[3] and not trace
    out,trace=run(cpu,fixture(2,party=pairs,lady=(2,16)));assert not out[3] and not trace
    out,trace=run(model(False),fixture(3,party=pairs,slot=1,lady=None));assert out[3] and not trace


def test_actual_entrypoints_fail_closed_and_hof_still_ends():
    read=lambda p:(ROOT/p).read_text()
    npc=read('engine/overworld/cable_club_npc.asm');assert npc.index('callba CheckCableClubAdmission415J')<npc.index('.establishConnectionLoop\n')
    assert 'jp c, .didNotConnect' in npc
    wire=read('engine/cable_club.asm').split('CableClub_DoBattleOrTradeAgain:',1)[1];assert wire.index('callba PrepareLegacyLinkTransfer415J')<wire.index('wSerialRandomNumberListBlock');assert 'ret c ; reject' in wire
    hof=read('engine/hall_of_fame.asm');assert hof.index('callba BeginLegacyHallOfFameRecord415J')<hof.index('.partyMonLoop\n')<hof.index('call SaveHallOfFameTeams')<hof.index('.showPlayer\n')
    assert 'jr c, .showPlayer' in hof
    assert 'callba AnimateLegacyHallOfFame415J' in read('engine/HoF_room_pc.asm')
    preflight=read('engine/species_box_persistence_415b.asm').split('PreflightSave415B::',1)[1];assert preflight.index('call CheckSaveDayCare415J')<preflight.index('call ExtendedPCEnableBank1')
    lady=read('scripts/Daycarem.asm');assert 'callab CalcLevelFromExperienceWithHeader414O' in lady
    man=read('scripts/DayCareManScript.asm');assert man.index('callba CheckLiveDayCareForLegacy414N')<man.index('call IsABabymon');assert man.index('ret nc ; failed gift')<man.index('call SetupBabymonStats')
