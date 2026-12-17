"""416E scratch-only creation: source instructions, not linked ROM/stat math."""
import re
from test_ref414_creation import model, fixture, MON, LEVEL, IDS, PP
from test_ref414_native_runtime import put, runtime_cpu
from test_ref414_battle_identity import append_source
from test_ref414_party_admission import party_cpu, party_mem
from test_ref414_native_catalog import ROOT, DATA


def low_fixture(mem):
    put(mem, 0x5010, b''.join(x.to_bytes(2, 'little') for x in (0x5300, 0x5400, 0x5500, 0x5600)))
    header = bytes([0,45,49,65,45,65,22,22,45,64,0x55,0x34,0x41,0x78,0x42,0,0,0,0,3,0xa4,0x82,0x32,0x80,3,8,0x46,0x72])
    put(mem, 0x5300, header)
    data = DATA.read_text().split('StagedChikoritaNativeMoves416B::',1)[1]
    learn = [(int(lv),IDS[move]) for lv,move in re.findall(r'db (\d+)\s+dw (\w+)',data)]
    put(mem, 0x5600, bytes(v for lv,m in learn for v in (lv,m,0))+b'\0')
    return learn


def test_low_scratch_creation_all_levels_and_sidecar():
    cpu=model(); mem,_=fixture(); learn=low_fixture(mem)
    for level in range(1,101):
        for dvs in (0x8888,0xfbdf):
            out=cpu.run('BuildStagedMon414P',a=level,b=dvs>>8,c=dvs&255,de=209,extra_mem=mem)
            assert (out[1],out[2],out[3])==(209,0,False)
            got=out[4]; rec=bytes(got[MON+j] for j in range(44))
            wanted=[m for lv,m in learn if lv<=level][-4:]; wanted += [0]*(4-len(wanted))
            assert rec[0]==209 and rec[3]==rec[33]==level
            assert rec[5:8]==bytes([22,22,45])
            assert rec[8:12]==bytes(wanted) and rec[29:33]==bytes(PP.get(m,0) for m in wanted)
            assert rec[27:29]==dvs.to_bytes(2,'big') and got[LEVEL]==0x49
    for ident,level in ((209,0),(209,101),(210,22),(208,22),(0x1d1,22)):
        trace=[];out=cpu.run('BuildStagedMon414P',a=level,de=ident,extra_mem=mem,write_trace=trace)
        assert out[3] and not trace
    # Chikorita has no staged evolution row yet; no fake evolution.
    cpu.vals.update({"StagedChikoritaName416D":0x5b00,"StagedChikoritaCry416D":0x5b10})
    for level in (1,16,100):
        assert cpu.run('ResolveStagedLevelEvolution414P',a=level,de=209,extra_mem=mem)[3]


def test_all_preview_creation_pages_choose_correct_dvs():
    src=(ROOT/'engine/species_create_414p.asm').read_text().split('ShowStagedCreationTest414P::',1)[1].split('\n.page',1)[0]
    cpu=runtime_cpu()
    # Expand the RGBDS constant expression for the source interpreter.
    src=src.replace('(ATKDEFDV_SHINY << 8) | SPDSPCDV_SHINY','$fbdf')
    append_source(cpu,'Entry::'+src+'\n    ld h,b\n    ld l,c\n    ret\n')
    for page in range(12):
        out=cpu.run('Entry',de=page)
        shiny=bool(page & (4 if page<8 else 2))
        assert out[0]==(0xfbdf if shiny else 0x8888)
        assert out[1]==(257+((page>>1)&1) if page<8 else 209) and not out[3]
    for page in (12,256,65535):
        assert cpu.run('Entry',de=page)[3]


def test_low_scratch_does_not_authorize_high_page_publication():
    cpu=party_cpu(); mem=party_mem([]); low_fixture(mem)
    trace=[];out=cpu.run('TryAppendStagedPartyMon414R',a=22,de=209,b=0x88,c=0x88,extra_mem=mem,write_trace=trace)
    assert out[3] and not trace
    # Existing high-page publication remains unchanged.
    assert not cpu.run('TryAppendStagedPartyMon414R',a=22,de=257,b=0x88,c=0x88,extra_mem=mem)[3]
