"""416G: actual wrapper instructions and unchanged WRAM CopyData fast path.
Not a ROM build, interrupt-timing test, or hardware emulator.
"""
from pathlib import Path
import re
from test_ref414_prepared_transfer import make_cpu
from test_ref414_battle_identity import append_source

ROOT = Path(__file__).resolve().parents[2]
TILE, BUF1, BUF2, FLAG = 0xc3a0, 0xc508, 0xcd81, 0xffba
N = 20 * 18


def source():
    return 'SaveScreenTilesToBuffer2::' + (ROOT/'home.asm').read_text().split('SaveScreenTilesToBuffer2::',1)[1].split('DelayFrames::',1)[0]


def model():
    cpu = make_cpu()
    cpu.vals.update(wTileMap=TILE,wTileMapBackup=BUF1,wTileMapBackup2=BUF2,H_AUTOBGTRANSFERENABLED=FLAG)
    src = source().replace('ldh ', 'ld ')
    src = re.sub(r'coord (hl|de), 0, 0', r'ld \1, wTileMap', src)
    src = src.replace('SCREEN_WIDTH * SCREEN_HEIGHT', str(N))
    # Both destinations are WRAM, so the unchanged CopyData always takes .fast.
    fast = (ROOT/'home/copy.asm').read_text().split('\n.fast\n',1)[1].split('\nSECTION',1)[0]
    append_source(cpu,src+'\nCopyData::\n.fast\n'+fast)
    return cpu


def test_screen_copy_preserves_both_buffers_and_transfer_flag_order():
    cpu = model()
    data = {addr+i: (i*mul+7)&255 for addr,mul in ((TILE,3),(BUF1,5),(BUF2,7)) for i in range(N)}
    for index,buf in ((1,BUF1),(2,BUF2)):
        for flag in (0,1,255):
            for entry,src,dst,mode in (
                (f'SaveScreenTilesToBuffer{index}',TILE,buf,'save'),
                (f'LoadScreenTilesFromBuffer{index}',buf,TILE,'enable'),
                (f'LoadScreenTilesFromBuffer{index}DisableBGTransfer',buf,TILE,'disable')):
                mem=data|{FLAG:flag}
                trace=[]
                result=cpu.run(entry,extra_mem=mem,write_trace=trace)
                writes=[(dst+i,mem[src+i]) for i in range(N)]
                if mode!='save': writes.insert(0,(FLAG,0))
                if mode=='enable': writes.append((FLAG,1))
                assert trace==writes
                assert result[:4]==(src+N,dst+N,0,False)
                assert result[-1]==(True,int(mode=='enable'))
                assert all(result[4][addr]==val for addr,val in mem.items() if not dst<=addr<dst+N and addr!=FLAG)


def test_screen_copy_static_size_and_short_branch_bounds():
    # 416C linked MAP: $3697..$36df inclusive, next symbol $36e0.
    # Size model covers only this exact straight-line wrapper block.
    labels={};branches=[];pc=0
    for line in source().splitlines():
        line=line.split(';',1)[0].strip()
        if not line: continue
        if line.endswith('::'): labels[line[:-2]]=pc;continue
        op,*args=line.split(None,1);arg=args[0] if args else ''
        if op in ('coord','call','jp'): size=3
        elif op=='jr': size=2;branches.append((pc+size,arg))
        elif op in ('ret','xor'): size=1
        elif op=='ldh': size=2
        elif op=='ld': size=2 if arg.startswith('a,') else 3
        else: raise AssertionError(line)
        pc+=size
    assert pc==53
    assert 73-pc==20
    assert all(-128<=labels[target]-end<=127 for end,target in branches)
