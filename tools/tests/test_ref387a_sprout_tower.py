"""Native tower audit and narrow source execution; not ROM/PPU emulation."""
import os, re, sys
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_sprout_tower_387a import check, schedule, STAGE, MAPS
SOURCE=(ROOT/STAGE/'runtime.asm').read_text()
C={'JOHTO_RUNTIME_MAP_HANDLE':252,'MAP_REGION_JOHTO':1,'JOHTO_TOWER':54,'PLAYER_DIR_UP':8,'PLAYER_DIR_DOWN':4,'PLAYER_DIR_LEFT':2,'PLAYER_DIR_RIGHT':1,'JohtoTowerAnimationSchedule387A':0x5000}
MEM={}
for i,(sym,name,id,*_) in enumerate(MAPS):
    C[f'JOHTO_{sym}_LOCAL_ID']=id;addr=0x4000+i*0x200;C[f'Johto{name}RuntimeRoles']=addr
    MEM.update({addr+j:b for j,b in enumerate((ROOT/STAGE/f'{name}.gold_roles.bin').read_bytes())})
for i in range(1,11):
    addr=0x6000+i*0x80;MEM.update({addr+j:b for j,b in enumerate((ROOT/STAGE/f'pillar{i}.gold.bin').read_bytes())})
for i,row in enumerate(schedule(SOURCE)):
    tile,pillar,frame=row or (0,0,0);a=0x9000+tile*16 if row else 0;b=0x6000+pillar*0x80+frame*16 if row else 0
    MEM.update(dict(zip(range(0x5000+i*4,0x5000+i*4+4),[a&255,a>>8,b&255,b>>8])))
# The interpreter executes the actual leaf instructions including address arithmetic.
def parse(source):
    code=[];labels={};scope='';repeat=None
    for raw in source.splitlines():
        s=raw.split(';',1)[0].strip()
        if not s:continue
        if s.startswith('rept '):repeat=(int(s.split()[1]),len(code));continue
        if s=='endr':n,start=repeat;code.extend(code[start:]*(n-1));repeat=None;continue
        if re.fullmatch(r'\w+::?',s):scope=s.rstrip(':');labels[scope]=len(code);continue
        if re.fullmatch(r'\.\w+:?',s):labels[scope+s.rstrip(':')]=len(code);continue
        code.append((scope,s))
    return code,labels
START=SOURCE.index('JohtoSproutRole387A:');END=SOURCE.index('JohtoTowerAnimationSchedule387A:')
CODE,LABELS=parse(SOURCE[START:END])
class CPU:
    def __init__(self,**memory):
        self.r=dict.fromkeys('abcdehl',0);self.m=dict(wCurMap=252,wCurRegion=1,wCurMapTileset=54,wCurLocalMapID=116,wIsInBattle=0,H_AUTOBGTRANSFERENABLED=0,hMapLoadVRAMSafeFlag=0,hTilesetType=0,rVBK=0,rLY=144,rSTAT=1,hMovingBGTilesCounter1=0,wXCoord=0,wYCoord=0,wPlayerDirection=8);self.m.update(memory);self.writes={};self.z=self.c=False
    def get(self,s):
        if s in self.r:return self.r[s]
        if s in ('bc','de','hl'):return self.r[s[0]]*256+self.r[s[1]]
        if s.startswith('['):
            k=s[1:-1];v=MEM[self.get('hl')] if k in ('hl','hli') else self.m[k]
            if k=='hli':self.set('hl',self.get('hl')+1)
            return v
        return C[s] if s in C else int(s.replace('$','0x'),0)
    def set(self,s,v):
        if s in self.r:self.r[s]=v&255
        elif s in ('bc','de','hl'):self.r[s[0]]=(v>>8)&255;self.r[s[1]]=v&255
        elif s=='[de]':self.writes[self.get('de')]=v&255
        elif s.startswith('['):self.m[s[1:-1]]=v&255
        else:raise AssertionError(s)
    def run(self,name):
        pc=LABELS[name];stack=[]
        def cond(v):return {'z':self.z,'nz':not self.z,'c':self.c,'nc':not self.c}[v]
        for _ in range(500):
            scope,s=CODE[pc];pc+=1;op,_,arg=s.partition(' ');p=[v.strip() for v in arg.split(',')]
            if op in ('ld','ldh'):self.set(p[0],self.get(p[1]))
            elif op=='cp':self.z=self.r['a']==self.get(p[0]);self.c=self.r['a']<self.get(p[0])
            elif op=='and':self.r['a']&=self.get(p[0]);self.z=self.r['a']==0;self.c=False
            elif op=='scf':self.c=True
            elif op=='add':self.set(p[0],self.get(p[0])+self.get(p[1]))
            elif op in ('inc','dec'):
                self.set(p[0],self.get(p[0])+(1 if op=='inc' else -1));self.z=self.get(p[0])==0
            elif op in ('sla','rl'):
                old=self.get(p[0]);v=(old<<1)+(int(self.c) if op=='rl' else 0);self.set(p[0],v);self.c=old>=128;self.z=(v&255)==0
            elif op=='call':stack.append(pc);pc=LABELS[arg]
            elif op in ('jr','jp'):
                if len(p)==1 or cond(p[0]):pc=LABELS[scope+p[-1] if p[-1].startswith('.') else p[-1]]
            elif op=='ret':
                if not arg or cond(arg):
                    if not stack:return self.r['e']
                    pc=stack.pop()
            else:raise AssertionError(s)
        raise AssertionError('source execution overflow')

def test_live_tower():
    assert check(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT'))==dict(maps=3,roles=960,routes=11,animation_steps=128,tile_writes=80)

@pytest.mark.parametrize('floor',range(3))
def test_every_native_direction(floor):
    _,name,id,*_=MAPS[floor];roles=(ROOT/STAGE/f'{name}.gold_roles.bin').read_bytes()
    for y in range(16):
        for x in range(20):
            for direction,dx,dy in [(8,0,-1),(4,0,1),(2,-1,0),(1,1,0)]:
                tx,ty=x+dx,y+dy;inside=0<=tx<20 and 0<=ty<16
                c=CPU(wCurLocalMapID=id,wXCoord=x,wYCoord=y,wPlayerDirection=direction)
                assert c.run('JohtoSproutEdge387A')==int(not inside)
                assert c.run('JohtoSproutLand387A')==int(not inside or roles[ty*20+tx]==1)
                assert c.run('JohtoSproutCarpet387A')==int(floor==0 and y==15 and x in (9,10) and direction==4)
            assert CPU(wCurLocalMapID=id,wXCoord=x,wYCoord=y).run('JohtoSproutMode387A')==(2 if roles[y*20+x]==4 else 1)

@pytest.mark.parametrize('floor',range(3))
def test_animation_full_cycles(floor):
    c=CPU(wCurLocalMapID=MAPS[floor][2]);seq=schedule(SOURCE)
    for _ in range(2):
        for step,row in enumerate(seq):
            c.writes={};c.run('JohtoTowerAnimate387A');assert c.m['hMovingBGTilesCounter1']==(step+1)%128
            if row:
                t,i,f=row;data=(ROOT/STAGE/f'pillar{i}.gold.bin').read_bytes()[f*16:(f+1)*16]
                assert c.writes=={0x9000+t*16+j:b for j,b in enumerate(data)}
            else:assert not c.writes

@pytest.mark.parametrize('m,v',[('wCurMap',1),('wCurRegion',0),('wCurMapTileset',53),('wIsInBattle',1),('H_AUTOBGTRANSFERENABLED',1),('hMapLoadVRAMSafeFlag',1),('hTilesetType',1),('rVBK',1),('rLY',143),('rLY',150),('rSTAT',3)])
def test_unsafe_frame_never_advances_or_writes(m,v):
    c=CPU(**{m:v});c.run('JohtoTowerAnimate387A');assert not c.writes and c.m['hMovingBGTilesCounter1']==0

@pytest.mark.parametrize('a,b',[('dw vTileset + $5d * 16, JohtoTowerPillar9387A + 0 * 16','dw vTileset + $5c * 16, JohtoTowerPillar9387A + 0 * 16'),('cp $96','cp $99'),('db 4, 6, 0, JOHTO_REGISTERED_WARP_SELECTOR','db 4, 7, 0, JOHTO_REGISTERED_WARP_SELECTOR'),('rept 16','rept 15')])
def test_faults_rejected(a,b):
    s=SOURCE.replace(a,b,1);assert s!=SOURCE
    with pytest.raises(ValueError):check(ROOT,override={str(STAGE/'runtime.asm'):s})

@pytest.mark.parametrize('path,old,new',[
    ('main.asm','SECTION "Warp Destination Helpers", ROMX, BANK[$5C]','SECTION "Warp Destination Helpers", ROMX, BANK[$35]'),
    ('main.asm','ASSERT @ - ReconstructDestinationWarpPosition == $37','; missing size guard'),
    ('home.asm','jpba ReconstructDestinationWarpPosition','jp ReconstructDestinationWarpPosition'),
    ('macros/asm_macros.asm','jpba: MACRO\n\tld b, BANK(\\1)','jpba: MACRO\n\tld b, $35'),
])
def test_warp_helper_bank_faults_rejected(path,old,new):
    source=(ROOT/path).read_text(); changed=source.replace(old,new,1); assert changed!=source
    with pytest.raises(ValueError,match='warp helper'):check(ROOT,override={path:changed})


def test_route31_gate_short_branch_rejected():
    path='engine/johto_pilot_runtime.asm'
    source=(ROOT/path).read_text()
    prefix,gate=source.split('JohtoPilotGateDoorWarpMatched::',1)
    old='cp JOHTO_ROUTE_31_LOCAL_ID\n    jp z, .route31'
    changed=gate.replace(old,old.replace('jp z','jr z'),1)
    assert changed!=gate
    with pytest.raises(ValueError,match='Route31 gate long branch'):
        check(ROOT,override={path:prefix+'JohtoPilotGateDoorWarpMatched::'+changed})
