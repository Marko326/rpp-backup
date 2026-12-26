"""414P real source instruction model. Bank switches and stock math are
stubbed; no claim of a ROM run or verified arithmetic implementation."""
from pathlib import Path
import re
from test_ref414_battle_identity import append_source, cpu_model
from test_ref414_native_runtime import make_catalog_memory

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT/'engine/species_create.asm'
MON = 0xcf98
HEADER = 0xd100
LEVEL = 0xd12a
EXP = 0xff96
MOVES = 0x6000
CATALOG = 0x5700
EVO = 0x5800
PLAYER = 0xd40a
IDS = {name:i for i,name in enumerate(re.findall(r'^\s*const\s+(\w+)', (ROOT/'constants/move_constants.asm').read_text().split('NUM_ATTACKS EQU')[0],re.M),1)}
# The first field is an animation alias, NOT the move identity. Index the
# actual six-byte table by row order, including comments on later rows.
PP = {i:int(pp) for i,pp in enumerate(re.findall(r'^\s*move\s+[^;\n]*,\s*(\d+)\s*(?:;[^\n]*)?$', (ROOT/'data/moves.asm').read_text(),re.M),1)}
assert len(PP)==len(IDS)
FIELDS = {'Species':0,'HP':1,'BoxLevel':3,'Status':4,'Type':5,'CatchRate':7,'Moves':8,'OTID':12,'Exp':14,'HPExp':17,'DVs':27,'PP':29,'Level':33,'MaxHP':34,'Attack':36,'Defense':38,'Speed':40,'Special':42}


def model():
    cpu=cpu_model()
    cpu.vals.update({'wLoadedMon':MON, **{'wLoadedMon'+k:MON+v for k,v in FIELDS.items()},
                     'wPartyMon2 - wPartyMon1':44,'wMonHTypes':HEADER+6,
                     'wPlayerID':PLAYER,'wCurEnemyLVL':LEVEL,'hExperience':EXP,
                     'NUM_MOVES':4,'EXT_MOVE_SLOT_ESCAPE':255,'Moves + 5':MOVES+5,
                     'MoveEnd - Moves':6,'BANK(Moves)':0x0e,'STAGED_SPECIES_COUNT_414J':2,
                     'StagedSpeciesCatalog414J':CATALOG,'BANK(StagedSpeciesCatalog414J)':0x70})
    catalog=(ROOT/'engine/species_catalog.asm').read_text().split('StagedSpeciesCatalogStart414J::',1)[1].split('LoadStagedSpeciesCryParams414J::',1)[0]
    append_source(cpu,catalog)
    # Source copies and repeated add mimic their actual instruction semantics.
    # CalcExperience / CalcStats are deliberately distinctive ABI sentinels.
    # The latter verifies current level and header route, not numerical math.
    append_source(cpu,'''CopyData::
.loop
    ld a,b
    or c
    ret z
    ld a,[hli]
    ld [de],a
    inc de
    dec bc
    jr .loop
FillMemory::
    push de
    ld d,a
.loop
    ld a,d
    ld [hli],a
    dec bc
    ld a,b
    or c
    jr nz,.loop
    pop de
    ret
AddNTimes::
    and a
    ret z
.loop
    add hl,bc
    dec a
    jr nz,.loop
    ret
CalcExperience::
    ld a,d
    ld [hExperience],a
    ld a,[wMonHTypes]
    ld [hExperience + 1],a
    ld a,[wCurEnemyLVL]
    ld [hExperience + 2],a
    ret
CalcStats::
    ld a,[wCurEnemyLVL]
    ld c,a
    ld b,5
.loop
    xor a
    ld [de],a
    inc de
    ld a,c
    ld [de],a
    inc de
    dec b
    jr nz,.loop
    ret
''')
    append_source(cpu,CODE.read_text().split('IF DEF(BATTLE_TEST_BUILD)',1)[0].replace('callab ','call '))
    return cpu


def fixture():
    mem,_=make_catalog_memory()
    def put(addr,data): mem.update({addr+i:v for i,v in enumerate(data)})
    put(MON,bytes([0x99])*44)
    put(PLAYER,b'\x12\x34')
    put(LEVEL,b'\x49')
    for move,pp in PP.items(): put(MOVES+(move-1)*6+5,[pp])
    learn=[]
    for i,name in enumerate(('Snubbull','Granbull')):
        data=(ROOT/'data/species_native_catalog.asm').read_text().split(f'Staged{name}NativeMoves414K::',1)[1].split('    db 0\n',1)[0]+'    db 0\n'
        rows=[(int(lv),IDS[move]) for lv,move in re.findall(r'db (\d+)\s+dw (\w+)',data)]
        learn.append(rows)
        put(0x5180+i*0x100,bytes(v for lv,m in rows for v in (lv,m,0))+b'\0')
        row=(0x101+i).to_bytes(2,'little')+b'\0'*6+(EVO+i*3).to_bytes(2,'little')+b'\0'*4
        put(CATALOG+i*14,row)
        put(EVO+i*3,bytes([23,2,1] if i==0 else [0,0,0]))
    return mem,learn


def test_creation_all_levels_real_learnsets_and_pp():
    cpu=model();mem,learn=fixture()
    for i in range(2):
        for level in range(1,101):
            for dvs in (0x8888,0x2aaa):
                out=cpu.run('BuildStagedMon414P',a=level,b=dvs>>8,c=dvs&255,de=0x101+i,extra_mem=mem)
                assert (out[1],out[2],out[3])==(0x101+i,16,False)
                got=out[4]; rec=bytes(got[MON+j] for j in range(44))
                wanted=[m for lv,m in learn[i] if lv<=level][-4:]
                wanted+= [0]*(4-len(wanted))
                assert list(rec[8:12])==wanted
                assert list(rec[29:33])==[PP.get(m,0) for m in wanted]
                assert rec[0]==i+1 and rec[3]==rec[33]==level and rec[4]==0
                assert rec[5:8]==bytes((0,0,190-i*115))
                assert rec[12:14]==b'\x12\x34' and rec[17:27]==bytes(10)
                assert rec[27:29]==dvs.to_bytes(2,'big')
                assert rec[14:17]==bytes([level,0,level]) # stock EXP ABI sentinel
                assert rec[1:3]==rec[34:36]==bytes([0,level])
                assert got[LEVEL]==0x49 and got[HEADER]==0
                assert 'CalcLoadedMonStats415U' in out[5] and 'CalcExperience' in out[5]
                assert 'CalcLoadedMonStats415U::\n    ld hl,wLoadedMonHPExp - 1\n    ld de,wLoadedMonMaxHP\n    jp CalcStats' in CODE.read_text()


def test_invalid_creation_no_writes():
    cpu=model();mem,_=fixture()
    for ident,level in [(0x101,0),(0x102,101),(0x102,255),(1,50),(2,23),(0x100,1),(0x103,50),(0xffff,50)]:
        trace=[]
        out=cpu.run('BuildStagedMon414P',a=level,de=ident,extra_mem=mem,write_trace=trace)
        assert out[3] and not trace
    # Corrupt native header index must also fail without writing.
    mem[0x5100]=1
    trace=[]
    assert cpu.run('BuildStagedMon414P',a=23,de=0x101,extra_mem=mem,write_trace=trace)[3] and not trace


def test_duplicate_and_unsupported_moves_not_truncated():
    cpu=model();mem,_=fixture()
    # 0x101 must not become 0x01, FF escape has no supported native sidecar.
    rows=[(1,1),(2,2),(3,2),(4,0x101),(5,255),(6,3),(7,4),(8,5),(9,0)]
    raw=bytes(v for lv,m in rows for v in (lv,m&255,m>>8))+b'\0'
    mem.update({0x5180+i:b for i,b in enumerate(raw)})
    out=cpu.run('BuildStagedMon414P',a=20,de=0x101,extra_mem=mem)
    assert not out[3] and [out[4][MON+8+i] for i in range(4)]==[2,3,4,5]


def test_full_identity_evolution_all_levels():
    cpu=model();mem,_=fixture()
    for ident in (0x101,0x102,1,0x103):
        for level in range(0,102):
            trace=[]
            out=cpu.run('ResolveStagedLevelEvolution414P',a=level,de=ident,extra_mem=mem,write_trace=trace)
            assert not trace
            ok=ident==0x101 and 23<=level<=100
            assert (out[1],out[3])==((0x102,False) if ok else (0,True))


def test_test_ui_does_not_admit_high_species():
    code=CODE.read_text()
    ui=code.split('IF DEF(BATTLE_TEST_BUILD)',1)[1]
    preview=(ROOT/'engine/species_native_catalog.asm').read_text()
    assert 'call ShowStagedCreationTest414P' in preview.split('IF DEF(BATTLE_TEST_BUILD)',1)[1]
    assert 'call BuildStagedMon414P' in ui and 'call ResolveStagedLevelEvolution414P' in ui
    assert 'ld [wParty' not in code and 'ld [wNumInBox' not in code
    assert 'ld [wCurEnemyLVL],a' in code and 'ld [wcf91]' not in code
    assert 'INCLUDE "engine/species_create.asm"' in (ROOT/'main.asm').read_text()


def display_fixture():
    cpu=model();mem,_=fixture()
    src=(ROOT/'engine/species_battle_display.asm').read_text()
    src=re.sub(r'^\.unknownName:.*$', '', src, flags=re.M)
    append_source(cpu,src)
    cry=(ROOT/'engine/species_catalog.asm').read_text().split('LoadStagedSpeciesCryParams414J::',1)[1].split('StagedSpeciesCatalogCodeEnd414J::',1)[0]
    append_source(cpu,'LoadStagedSpeciesCryParams414J::\n'+cry)
    cpu.vals.update({'NAME_LENGTH':11,'wcd6d':0xcd6d,'"@"':0x50,'wd11e':0xd11e,'wcf91':0xcf91,
                     'wEnemyMonSpecies2':0xc133,'CryPitch':0xc130,'CryEcho':0xc131,'CryLength':0xc134,
                     '.unknownName':0x5a30,'cryMarker':0xc140,'nameMarker':0xc141,'waitMarker':0xc142})
    append_source(cpu,'''GetMonName::
    ld a,[wd11e]
    ld [nameMarker],a
    ld de,wcd6d
    ret
PlayCry::
    ld [cryMarker],a
    ret
PlayCry_::
    ld a,e
    ld [cryMarker],a
    ret
WaitForSoundToFinish::
    ld a,1
    ld [waitMarker],a
    ret
''')
    for i,name in enumerate(('Snubbull','Granbull')):
        # Synthetic ROM addresses, real name encoding from charmap.
        chars={ch:int(code,16) for ch,code in re.findall(r'charmap "(.)", \$([0-9a-fA-F]+)',(ROOT/'charmap.asm').read_text())}
        n=0x5a00+0x10*i;c=0x5a40+8*i
        row=CATALOG+14*i
        mem.update({row+4:n&255,row+5:n>>8,row+10:c&255,row+11:c>>8})
        mem.update({n+j:chars[ch] for j,ch in enumerate(name+'@')})
        raw=(0x42).to_bytes(2,'little')+(274 if i==0 else 0).to_bytes(2,'little')+(232 if i==0 else 384).to_bytes(2,'little')
        mem.update({c+j:v for j,v in enumerate(raw)})
    mem.update({0x5a30+j:chars[ch] for j,ch in enumerate('Unknown@')})
    mem.update({0xc140:0,0xc141:0,0xc142:0,0xc133:1,0xcf91:2,0xd300:1,0xd0d8:0,0xd11e:0})
    from test_ref416_johto_construction import attach_directory, directory_memory
    attach_directory(cpu); mem.update(directory_memory()[0])
    return cpu,mem


def test_actual_battle_name_high_path_and_fixed_padding():
    cpu,mem=display_fixture()
    for low in (1,2):
        for pages in (0,8,0x28):
            m=mem|{0xc133:low,0xd0d8:pages}
            out=cpu.run('GetEnemyBattleName414P',extra_mem=m)[4]
            if not pages:
                assert out[0xc141]==low
            else:
                start=0x5a30 if pages==0x28 else 0x5a00+0x10*(low-1)
                name=[]
                while m[start+len(name)]!=0x50:name.append(m[start+len(name)])
                assert [out[0xcd6d+j] for j in range(11)]==name+[0x50]*(11-len(name))
                assert out[0xc141]==0
    trace=[]
    assert cpu.run('GetStagedSpeciesName414P',de=1,extra_mem=mem,write_trace=trace)[3] and not trace


def test_actual_battle_cry_routes_original_and_current_pages():
    cpu,mem=display_fixture()
    for entry,bit,invalid,low in [('PlayPlayerFaintedCry414P',1,16,1),('PlayPlayerSendOutCry414P',4,16,2),('PlayEnemyEntryCry414P',8,32,1)]:
        for pages in (0,bit,bit|invalid):
            m=mem|{0xd0d8:pages}
            out=cpu.run(entry,extra_mem=m)[4]
            assert out[0xc140]==(low if pages==0 else 0x42 if pages==bit else 0)
            assert out[0xc142]==int(pages==bit)
            if pages==bit: assert bytes(out[j] for j in (0xc130,0xc131,0xc134,0xc135))==b'\x12\x01\xe8\x00'
    core=(ROOT/'engine/battle/core.asm').read_text()
    for call in ('PlayPlayerFaintedCry414P','PlayPlayerSendOutCry414P','PlayEnemyEntryCry414P','GetEnemyBattleName414P'):
        assert 'callba '+call in core
    assert 'callba PlayEnemyEntryCry414P' in (ROOT/'engine/battle/common_text.asm').read_text()


def test_evolution_rejects_self_target_and_invalid_native_header():
    cpu=model();mem,_=fixture()
    for edits in ({EVO+1:1},{EVO+1:0},{EVO+2:0},{EVO+1:3},{0x5200:1},{EVO:101},{EVO:0}):
        trace=[]
        out=cpu.run('ResolveStagedLevelEvolution414P',a=100,de=0x101,extra_mem=mem|edits,write_trace=trace)
        assert (out[1],out[3])==(0,True) and not trace
    # Reverse the sample rule in the synthetic table: no code special cases.
    out=cpu.run('ResolveStagedLevelEvolution414P',a=42,de=0x102,extra_mem=mem|{EVO+3:42,EVO+4:1,EVO+5:1})
    assert (out[1],out[3])==(0x101,False)
