"""Execute the actual collision/current instruction paths against native Gold cells.

Narrow source interpreter: index/role reads are modeled from the frozen grids,
not a CPU/PPU emulator. Unsupported instructions or branches fail closed.
"""
from pathlib import Path
import re
import pytest

ROOT = Path(__file__).resolve().parents[2]
STAGE = ROOT / 'data/johto_silver_cave_stage'
CAVE = (STAGE / 'silver_cave_caves.asm').read_text()
SHARED = (ROOT / 'data/johto_mount_mortar_stage/mount_mortar_1f_outside_runtime.asm').read_text()
ROLES = (STAGE / 'SilverCaveRoom2.gold_roles.bin').read_bytes()
MASK = (STAGE / 'SilverCaveRoom2.385b_waterfall.bin').read_bytes()
WIDTH, HEIGHT = 30, 36
UP, DOWN, LEFT, RIGHT = 8, 4, 2, 1
WATER, FALL = 2, 13
ARMED, MOVING = 0xA1, 0xA2
CONST = dict(PLAYER_DIR_UP=UP, PLAYER_DIR_DOWN=DOWN, PLAYER_DIR_LEFT=LEFT,
             PLAYER_DIR_RIGHT=RIGHT, PLAYER_DIR_BIT_UP=3,
             JOHTO_MORTAR_WATERFALL_ARMED=ARMED, JOHTO_MORTAR_WATERFALL_MOVING=MOVING,
             JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID=202, JOHTO_TOHJO_FALLS_LOCAL_ID=190,
             JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID=100, JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID=101,
             JOHTO_RUNTIME_MAP_HANDLE=250, MAP_REGION_JOHTO=1, D_UP=64, D_DOWN=128,
             JohtoSilverRoom2Falls385C=0x1000, JohtoSilverCaveRoom2385BRoles=0x2000)
# Map comparison tokens use distinct values; no dependence on numeric IDs in the model.


def body(source, name, end):
    return source.split(name+'::',1)[1].split(end+'::',1)[0]


EXTRA = body(CAVE,'JohtoSilverCave385CExtraStep','JohtoSilverWaterfallTarget385C')
TARGET = body(CAVE,'JohtoSilverWaterfallTarget385C','JohtoSilverWaterfallCurrent385C')
CURRENT = CAVE.split('JohtoSilverWaterfallCurrent385C::',1)[1]
INJECT = body(SHARED,'JohtoMortarWaterfallInjectInput375B','JohtoMortarWaterfallAfterStep375B')
AFTER = body(SHARED,'JohtoMortarWaterfallAfterStep375B','JohtoMortarWaterfallStop375B')
STOP = body(SHARED,'JohtoMortarWaterfallStop375B','JohtoMortarWaterfallPoisonTick375B')


class Model:
    def __init__(self,x,y,d=UP,surf=2,state=0,local=202):
        self.r=dict(a=0,b=0,c=0,d=0,e=0,h=0,l=0)
        self.m=dict(wXCoord=x,wYCoord=y,wPlayerDirection=d,wWalkBikeSurfState=surf,
                    wWaterfallClimbing=state,wCurLocalMapID=local,wCurMap=250,wCurRegion=1,
                    wd730=0,wd736=0,wCurOpponent=0,hJoyHeld=64,hJoyPressed=64,hJoyReleased=32)
        self.z=self.c=False
    def get(self,t):
        if t in self.r:return self.r[t]
        if t in ('bc','de','hl'):return (self.r[t[0]]<<8)|self.r[t[1]]
        if t.startswith('['):
            k=t[1:-1]
            if k=='hl':
                a=self.get('hl')
                if 0x1000<=a<0x1000+len(MASK):return MASK[a-0x1000]
                if 0x2000<=a<0x2000+len(ROLES):return ROLES[a-0x2000]
                raise AssertionError(('invalid memory',a))
            return self.m[k]
        return CONST[t] if t in CONST else int(t,0)
    def set(self,t,v):
        if t in self.r:self.r[t]=v&255
        elif t in ('bc','de','hl'):
            self.r[t[0]]=(v>>8)&255;self.r[t[1]]=v&255
        elif t.startswith('['):self.m[t[1:-1]]=v&255
        else:raise AssertionError(t)
    def role(self):
        x,y=self.m['wXCoord'],self.m['wYCoord']
        return ROLES[y*WIDTH+x] if 0<=x<WIDTH and 0<=y<HEIGHT else 1
    def cond(self,t):return {'z':self.z,'nz':not self.z,'c':self.c,'nc':not self.c}[t]
    def execute(self,source):
        code=[];labels={};stack=[]
        for raw in source.splitlines():
            s=raw.split(';',1)[0].strip()
            if not s:continue
            if s.startswith('.') and ' ' not in s:labels[s]=len(code)
            else:code.append(s)
        pc=0
        for _ in range(200):
            s=code[pc];pc+=1;op,_,args=s.partition(' ');p=[t.strip() for t in args.split(',')]
            if op=='ld':self.set(p[0],self.get(p[1]))
            elif op=='cp':a,b=self.get('a'),self.get(p[0]);self.z=a==b;self.c=a<b
            elif op=='and':self.set('a',self.get('a')&self.get(p[0]));self.z=self.get('a')==0;self.c=False
            elif op=='xor':self.set('a',self.get('a')^self.get(p[0]));self.z=self.get('a')==0;self.c=False
            elif op=='bit':self.z=not (self.get(p[1])&(1<<self.get(p[0])))
            elif op=='add':assert p[0]=='hl';self.set('hl',self.get('hl')+self.get(p[1]))
            elif op in ('jr','jp'):
                if len(p)==1 or self.cond(p[0]):pc=labels[p[-1]]
            elif op=='ret':
                if not args or self.cond(p[0]):assert not stack;return
            elif op=='push':stack.append((p[0],self.get(p[0])))
            elif op=='pop':k,v=stack.pop();assert k==p[0];self.set(k,v)
            elif op=='call' and args=='JohtoSilverCave385CIndex':
                x,y=self.m['wXCoord'],self.m['wYCoord'];self.c=0<=x<WIDTH and 0<=y<HEIGHT
                if self.c:self.set('bc',y*WIDTH+x)
            elif op=='call' and args=='JohtoSilverCave385CRole':self.set('a',self.role())
            elif op=='callab' and args=='JohtoSilverWaterfallCurrent385C':
                self.execute(CURRENT);self.set('a',0x59);self.set('bc',0x5900) # bank restore clobbers A/BC, preserves flags
            else:raise AssertionError(s)
        raise AssertionError('instruction loop')

    def allowed(self):
        self.execute(EXTRA);return self.get('e')==2
    def move(self,d):
        self.m['wPlayerDirection']=d
        if not self.allowed():return False
        self.m['wYCoord']+=1 if d==DOWN else -1
        return True


def native_edges():
    for i,v in enumerate(ROLES):
        x,y=i%WIDTH,i//WIDTH
        for d,dy in ((UP,-1),(DOWN,1),(LEFT,0),(RIGHT,0)):
            tx=x+(-1 if d==LEFT else 1 if d==RIGHT else 0);ty=y+dy
            target=ROLES[ty*WIDTH+tx] if 0<=tx<WIDTH and 0<=ty<HEIGHT else 1
            valid=d in (UP,DOWN) and v in (WATER,FALL) and target in (WATER,FALL) and FALL in (v,target)
            yield x,y,d,valid


def test_every_cell_direction_and_surf_state_matches_native_edges():
    assert ROLES.count(FALL)==52
    count=0
    for x,y,d,valid in native_edges():
        assert bool(MASK[y*WIDTH+x]&d)==valid
        for surf,state in ((0,0),(1,0),(2,0),(2,ARMED),(2,MOVING)):
            model=Model(x,y,d,surf,state)
            assert model.allowed()==(valid and surf==2),(x,y,d,surf,state)
        count+=valid
    assert count==124


def test_all_bottom_entries_bounce_back_without_waterfall_move():
    entries=[(i%WIDTH,i//WIDTH) for i,v in enumerate(ROLES) if v==WATER and MASK[i]&UP]
    assert len(entries)==14
    for x,y in entries:
        m=Model(x,y);assert m.move(UP);assert m.role()==FALL
        m.execute(INJECT)
        assert m.m['hJoyHeld']==128 and m.m['hJoyPressed']==m.m['hJoyReleased']==0
        assert m.move(DOWN);assert m.role()==WATER and m.m['wYCoord']==y
        m.m['hJoyHeld']=64;m.execute(INJECT);assert m.m['hJoyHeld']==64


def test_top_entries_auto_descend_to_first_water_and_stop():
    entries=[(i%WIDTH,i//WIDTH) for i,v in enumerate(ROLES) if v==WATER and MASK[i]&DOWN]
    assert len(entries)==10
    for x,y in entries:
        m=Model(x,y,DOWN);assert m.move(DOWN)
        steps=0
        while m.role()==FALL:
            m.m['hJoyHeld']=64;m.execute(INJECT);assert m.m['hJoyHeld']==128
            assert m.move(DOWN);steps+=1;assert steps<=6
        assert m.role()==WATER
        m.m['hJoyHeld']=64;m.execute(INJECT);assert m.m['hJoyHeld']==64


def test_authorized_ascent_overrides_downstream_and_ends_on_water_or_native_edge():
    ends=[]
    for i,v in enumerate(ROLES):
        if v!=WATER or not MASK[i]&UP:continue
        m=Model(i%WIDTH,i//WIDTH);m.execute(TARGET);assert m.get('e')==1
        m.m['wWaterfallClimbing']=ARMED
        for _ in range(8):
            m.execute(INJECT);assert m.m['hJoyHeld']==64 and m.m['wWaterfallClimbing']==MOVING
            if not m.move(UP):
                # Native north boundary has no top WATER; normal collision cancels ascent.
                assert m.m['wYCoord']==0 and m.role()==FALL
                m.execute(STOP);assert m.m['wWaterfallClimbing']==0
                while m.role()==FALL:
                    m.execute(INJECT);assert m.m['hJoyHeld']==128
                    assert m.move(DOWN)
                assert m.role()==WATER;ends.append('edge');break
            m.execute(AFTER)
            if m.role()==WATER:
                assert m.m['wWaterfallClimbing']==0;ends.append('water');break
            assert m.m['wWaterfallClimbing']==ARMED
        else:raise AssertionError('ascent did not terminate')
    assert ends.count('water')==10 and ends.count('edge')==4


def test_old_385e_gate_reproduces_bottom_entry_failure():
    old=EXTRA.replace('    ld e, 2\n    ret', '''    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    jr z, .yes
    cp PLAYER_DIR_UP
    jr nz, .no
    ld a, [wWaterfallClimbing]
    cp JOHTO_MORTAR_WATERFALL_ARMED
    jr z, .yes
    cp JOHTO_MORTAR_WATERFALL_MOVING
    jr nz, .no
.yes
    ld e, 2
    ret''',1)
    for i,v in enumerate(ROLES):
        if v==WATER and MASK[i]&UP:
            m=Model(i%WIDTH,i//WIDTH);m.execute(old);assert m.get('e')==1
            assert m.allowed()


@pytest.mark.parametrize('guard,value',[('wd730',128),('wd736',64),('wCurOpponent',1),('wWalkBikeSurfState',0),('wCurLocalMapID',203),('wCurRegion',0)])
def test_current_does_not_steal_other_movement(guard,value):
    i=ROLES.index(FALL);m=Model(i%WIDTH,i//WIDTH);m.m[guard]=value
    m.execute(INJECT);assert m.m['hJoyHeld']==64


def test_live_collision_and_shared_dispatch_still_connected():
    assert 'jp JohtoSilverCave385CExtraStep' in CAVE
    assert 'callab JohtoSilverCave385CStep' in (STAGE/'silver_cave_runtime.asm').read_text()
    assert 'callab JohtoSilver385BStep' in (ROOT/'engine/johto_violet_field_skills.asm').read_text()
    assert 'callab JohtoSilver385BLand' in (ROOT/'engine/johto_land_collision_gateway.asm').read_text()
    assert 'callab JohtoMortarWaterfallInjectInput375B' in (ROOT/'engine/johto_ice_path_slide.asm').read_text()
    assert 'callab JohtoMortarWaterfallStepOrNewBattle375B' in (ROOT/'home/overworld.asm').read_text()
