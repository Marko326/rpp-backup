"""REF-414R source models and wiring contracts; not a ROM or hardware test."""
from pathlib import Path
from test_ref414_creation import model, fixture, MON, CATALOG
from test_ref414_battle_identity import append_source, PAGES
from test_ref414_dex_metadata_live import make_cpu as dex_cpu, OWN, SEEN, EXTRA, IE, SVBK, IDENT
from ref414_species_native_audit import roster, memory
from test_ref416_johto_construction import CHARS

ROOT = Path(__file__).resolve().parents[2]
CODE = (ROOT/'engine/species_party_admission.asm').read_text()
PARTY, FLAGS, OT, NICKS, PLAYER_NAME, NAMEBUF = 0x2000,0x3000,0x2200,0x2250,0x2400,0x2500
BATTLE, LINK, BANK = 0xc500,0xc501,0xff70
# 416R unified the name reader; both the historical sample pointer and the
# shared directory now describe the same default name. Keep the old-name
# fixture consistent with what the real shared reader actually publishes.
NAMES = tuple(bytes(CHARS[ch] for ch in name) for name in ('Snubbull@','Granbull@'))


def party_cpu():
    cpu = model()
    cpu.vals.update({'wPartyCount':PARTY,'wPartySpecies':PARTY+1,
        'wPartyMons':PARTY+8,'wExtendedPartyMoveFlags':FLAGS,'wPartyMonOT':OT,
        'wPartyMonNicks':NICKS,'wPlayerName':PLAYER_NAME,'wcd6d':NAMEBUF,
        'NAME_LENGTH':11,'wIsInBattle':BATTLE,'wLinkState':LINK,'rSVBK':BANK})
    display = (ROOT/'engine/species_battle_display.asm').read_text().split('GetEnemyBattleName414P::')[0]
    append_source(cpu,display.replace('"@"','$50'))
    append_source(cpu,CODE)
    from test_ref416_johto_construction import attach_directory
    attach_directory(cpu)
    return cpu


def party_mem(pairs):
    mem,_ = fixture()
    mem.update(memory(PARTY,roster(0,pairs)))
    mem.update(memory(FLAGS,bytes([f for _,f in pairs]+[0xa5]*(6-len(pairs)))))
    mem.update(memory(OT,b'\xa5'*66));mem.update(memory(NICKS,b'\xa5'*66))
    mem.update(memory(PLAYER_NAME,b'PLAYER\x50'+b'\x50'*4))
    mem.update({BATTLE:0,LINK:0,BANK:1})
    for i,name in enumerate(NAMES):
        addr=0x5900+16*i
        mem.update(memory(addr,name))
        mem.update(memory(CATALOG+14*i+4,addr.to_bytes(2,'little')))
    from test_ref416_johto_construction import directory_memory
    mem.update(directory_memory()[0])
    return mem


def test_append_all_free_slots_both_identities_and_mixed_roster():
    cpu=party_cpu()
    pool=[(1,0),(1,16),(208,15),(2,16),(2,0)]
    for n in range(6):
        for i in range(2):
            for level in (1,23,100):
                mem=party_mem(pool[:n]);trace=[]
                out=cpu.run('TryAppendStagedPartyMon414R',de=0x101+i,a=level,b=0x88,c=0x88,extra_mem=mem,write_trace=trace)
                assert not out[3]
                m=out[4];dst=PARTY+8+n*44
                assert m[PARTY]==n+1 and m[PARTY+1+n]==i+1 and m[PARTY+2+n]==255
                assert m[FLAGS+n]==16
                assert bytes(m[dst+j] for j in range(44))==bytes(m[MON+j] for j in range(44))
                assert m[dst]==i+1 and m[dst+33]==level
                assert bytes(m[OT+n*11+j] for j in range(11))==bytes(m[PLAYER_NAME+j] for j in range(11))
                assert bytes(m[NICKS+n*11+j] for j in range(11))==NAMES[i].ljust(11,b'\x50')
                for j in range(n):
                    assert m[PARTY+1+j]==mem[PARTY+1+j] and m[FLAGS+j]==mem[FLAGS+j]
                    assert bytes(m[PARTY+8+j*44+k] for k in range(44))==bytes(mem[PARTY+8+j*44+k] for k in range(44))
                    assert bytes(m[OT+j*11+k] for k in range(11))==bytes(mem[OT+j*11+k] for k in range(11))
                    assert bytes(m[NICKS+j*11+k] for k in range(11))==bytes(mem[NICKS+j*11+k] for k in range(11))
                assert trace[-1]==(PARTY,n+1)
                got=cpu.run('ReadPreparedRosterSpecies414N',a=n,b=0,de=PARTY,hl=FLAGS,extra_mem=m)
                assert (got[0],got[2],got[3])==(0x101+i,16,False)


def test_reject_full_invalid_context_identity_and_roster_without_writes():
    cpu=party_cpu();good=party_mem([(1,0),(1,16)])
    cases=[(party_mem([(1,0)]*6),0x101,23),(good,0x103,23),(good,1,23),(good,0x101,0),(good,0x102,101)]
    for addr,val in ((PARTY,7),(PARTY+3,2),(PARTY+1,0),(PARTY+8,2),(FLAGS+1,0xff),(BANK,2),(BATTLE,1),(LINK,1)):
        cases.append(({**good,addr:val},0x101,23))
    for mem,identity,level in cases:
        trace=[];out=cpu.run('TryAppendStagedPartyMon414R',de=identity,a=level,b=0x88,c=0x88,extra_mem=mem,write_trace=trace)
        assert out[3]
        for addr,_ in trace:
            assert not(PARTY<=addr<PARTY+272 or FLAGS<=addr<FLAGS+6 or OT<=addr<OT+66 or NICKS<=addr<NICKS+66)


def test_original_enemy_seen_uses_correct_page_and_preserves_low_form_route():
    cpu=dex_cpu();enemy=0xcfd8;form_log=0xc502
    cpu.vals.update({'wBattleSpeciesPages414O':PAGES,'wEnemyMonSpecies2':enemy,
        'wIsInBattle':BATTLE,'LOW(STAGED_SNUBBULL_414J)':1,'LOW(STAGED_GRANBULL_414J)':2,'formLog':form_log})
    storage=(ROOT/'engine/species_high_snapshot.asm').read_text().split('ResolveStorageSpeciesIdentity414M::',1)[1].split('; HL=structurally',1)[0]
    append_source(cpu,'ResolveStorageSpeciesIdentity414M::'+storage)
    append_source(cpu,'MarkOriginalEnemySeen414R::'+CODE.split('MarkOriginalEnemySeen414R::',1)[1])
    append_source(cpu,'RegionalDexMarkBattleEnemySeen::\n    ld a,1\n    ld [formLog],a\n    ret\n')
    for pages in range(64):
        for low in (1,2,3,208):
            initial=memory(OWN,bytes(52))|memory(EXTRA,bytes(74))|{IE:31,SVBK:1,IDENT:0xaa,enemy:low,PAGES:pages,form_log:0,BATTLE:1}
            out=cpu.run('MarkOriginalEnemySeen414R',extra_mem=initial);m=out[4]
            if pages&8:
                assert m[form_log]==0 and bytes(m[SEEN+j] for j in range(26))==bytes(26)
                expected=bytearray(37)
                if not pages&32 and low in (1,2):
                    ordinal=249+low;bit=ordinal-209;expected[bit//8]=1<<(bit%8)
                assert bytes(m[EXTRA+37+j] for j in range(37))==expected
                assert (m[IE],m[SVBK])==(31,1)
            else:
                assert m[form_log]==1 and m[SEEN+(low-1)//8]==1<<((low-1)%8)
                assert bytes(m[EXTRA+j] for j in range(74))==bytes(74)

    for state in (0,2,3,255):
        initial=memory(OWN,bytes(52))|memory(EXTRA,bytes(74))|{IE:31,SVBK:1,IDENT:0xaa,enemy:1,PAGES:8,form_log:0,BATTLE:state}
        m=cpu.run('MarkOriginalEnemySeen414R',extra_mem=initial)[4]
        expected=bytearray(37)
        if state==2:
            bit=250-209;expected[bit//8]=1<<(bit%8)
        assert bytes(m[EXTRA+37+j] for j in range(37))==expected


def test_preview_guard_covers_all_map_writers_and_restores_mode():
    k=(ROOT/'engine/species_native_catalog.asm').read_text();v=(ROOT/'color/vblank.asm').read_text()
    scope=k.split('StagedDexSelectShortcut414K::',1)[1].split('ShowStagedDexPreview414K::',1)[0].split('\n.preview\n',1)[1]
    assert scope.index('ld [wStagedPreviewOwnsVram414R],a')<scope.index('call ShowStagedDexPreview414K')<scope.index('pop af')<scope.rindex('ld [wStagedPreviewOwnsVram414R],a')
    assert 'ld [hTilesetType],a' in scope and scope.count('ld [hTilesetType],a')==2
    hook=v.split('GbcVBlankHook:',1)[1].split('StatusScreen_UpdatePictureAttributesVBlank:',1)[0]
    guard=hook.split('IF DEF(BATTLE_TEST_BUILD)',1)[1].split('ENDC',1)[0]
    assert 'ld a,[wStagedPreviewOwnsVram414R]\n\tand a\n\tjr nz,.mapLoadMovingBg376D' in guard
    assert hook.index(guard)<hook.index('.worldAnimation382A\n')
    assert all(hook.index(guard)<hook.index('call '+name) for name in ('JohtoMtMortarAnimateCaveWater374M','JohtoAnimateWhirlpool376B','UpdateMovingBgTiles'))
    assert '.mapLoadMovingBg376D\n    call JohtoSeaRestorePalette376D\n.skipMovingBgTiles350B' in hook
    assert 'call RefreshPalettesVBlank' in hook and 'call StatusScreen_UpdatePictureAttributesVBlank' in hook


def test_native_header_picture_bank_branch_and_real_seen_hook():
    home=(ROOT/'home.asm').read_text().split('UncompressMonSprite::',1)[1].split('LoadMonFrontSprite::',1)[0]
    assert home.index('ld a,[wMonHIndex]')<home.index('cp BANK(StagedSnubbullFront414K)')<home.index('ld a, [wcf91]')
    assert 'jr z,.GotBank' in home and 'cp MON_GHOST' in home and 'cp FOSSIL_AERODACTYL' in home
    core=(ROOT/'engine/battle/core.asm').read_text().split('LoadEnemyMonData:',1)[1].split('DoBattleTransitionAndInitBattleVariables:',1)[0]
    assert 'callba MarkOriginalEnemySeen414R' in core and 'callba LegacyDexSeenSet414H' not in core
    # No call site exposes the append before save, PC, and all consumers are ready.
    for f in ROOT.rglob('*.asm'):
        if f.name=='species_party_admission.asm': continue
        assert 'TryAppendStagedPartyMon414R' not in f.read_text(),f
