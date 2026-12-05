#!/usr/bin/env python3
"""Gold Blackthorn Strength: live bindings, 8 block/role states and solvability model."""
import os,re
from pathlib import Path
from collections import deque
from heapq import heappush, heappop
from itertools import count
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_gym_stage')
DIRS=((0,-1),(0,1),(-1,0),(1,0))
STONES=((8,2),(2,3),(6,16),(3,3),(6,1),(8,14))
PITS=((8,3),(2,5),(8,7))
LANDINGS=((7,6),(2,6),(7,7))
CHANGES=((8,2,0x3b),(2,4,0x3a),(8,6,0x3b))
LADDERS=((1,7),(7,9))
ROLES=('FLOOR','WALL','ICE','PIT','LADDER','WARP_CARPET_DOWN','UP_WALL')
def need(ok,msg):
    if not ok:raise AssertionError(msg)
def plus(p,d):return p[0]+d[0],p[1]+d[1]
def role(grid,p):
    x,y=p
    return grid[y*10+x] if 0<=x<10 and 0<=y<18 else 1

def reach(grid,start,stones=(),upper=False):
    occupied=set(stones)-{None};seen={start};q=deque([start]);exits=set()
    while q:
        p=q.popleft()
        for d in DIRS:
            z=plus(p,d)
            if z in occupied or z in seen:continue
            t=role(grid,z)
            if upper and t in (3,4):exits.add(z);continue
            if t not in (0,4,5):continue
            seen.add(z);q.append(z)
    return seen,exits

def solve_drop(grid,start,initial,target,lower):
    # Search legal pushes; non-dropped stones reset on leaving the floor.
    # Walking components are canonicalized to avoid counting identical states.
    serial=count();heap=[];seen=set()
    def insert(stones,player,n):
        component,exits=reach(grid,player,stones,True)
        key=(stones,min(component))
        if key in seen:return
        seen.add(key)
        # The target stone distance is only search ordering, not a proof.
        p=stones[target];dist=0 if p is None else abs(p[0]-PITS[target][0])+abs(p[1]-PITS[target][1])
        heappush(heap,(n+dist*3,n,next(serial),stones,component,exits))
    insert(initial,start,0)
    while heap and len(seen)<40000:
        _,n,_,stones,component,exits=heappop(heap)
        if stones[target] is None:
            # An exit back to the entrance-connected lower component is needed.
            for p in exits:
                dst=p if p in LADDERS else LANDINGS[PITS.index(p)]
                if dst in lower:return n
            continue
        for i,p in enumerate(stones):
            if p is None:continue
            for d in DIRS:
                behind=(p[0]-d[0],p[1]-d[1]);dest=plus(p,d)
                if behind not in component or dest in stones:continue
                t=role(grid,dest)
                if t==0:newpos=dest
                elif t==3 and i==target and dest==PITS[i]:newpos=None
                else:continue
                changed=list(stones);changed[i]=newpos
                insert(tuple(changed),p,n+1)
    return None

def audit(root=ROOT,reference=None):
    root=Path(root);st=root/STAGE;rt=(st/'runtime.asm').read_text();asm=(st/'blackthorn_strength_396d.asm').read_text()
    # Bind all six real sprites to source coordinates, stable IDs and the script.
    obj=rt.split('JohtoBlackthornGym2FRuntimeObjects::',1)[1].split('JohtoBlackthornGym2FRuntimeRoles::',1)[0]
    got=tuple((int(x),int(y),int(i,16)) for x,y,i in re.findall(r'object SPRITE_BOULDER, (\d+), (\d+), STAY, BOULDER_MOVEMENT_BYTE_2, \$([0-9a-f]+)',obj))
    need(got==tuple((x,y,i) for i,(x,y) in enumerate(STONES,1)),'Blackthorn six live stones')
    need('db 6 ; all original Gold Strength stones' in obj,'Blackthorn object count')
    header=rt.split('JohtoBlackthornGym2FRuntimeHeader::',1)[1].split('JohtoBlackthornGym2FRuntimeObjects::',1)[0]
    need('dw JohtoBlackthornTextPointers396D\n    dw JohtoBlackthornScript396D' in header,'Blackthorn script/text header')
    pairs=tuple((int(x),int(y),int(m,16)) for y,x,m in re.findall(r'^\s*db (\d+), (\d+), \$([0-9a-f]+) ; Gold stone',asm,re.M))
    need(pairs==tuple((*p,1<<(i+2)) for i,p in enumerate(PITS)),'Blackthorn live drop pairs')
    if reference:
        gold=Path(reference)/'gold/maps';s=(gold/'BlackthornGym2F.asm').read_text();l=(gold/'BlackthornGym1F.asm').read_text()
        need(tuple((int(x),int(y)) for x,y in re.findall(r'object_event\s+(\d+),\s*(\d+), SPRITE_BOULDER,',s))==STONES,'independent Gold stones')
        need(tuple(map(int,re.findall(r'stonetable (\d+), BLACKTHORNGYM2F_BOULDER',s)))==(5,3,4),'independent Gold stone table')
        need(tuple((int(x),int(y),int(b,16)) for x,y,b in re.findall(r'changeblock\s+(\d+),\s*(\d+),\s*\$([0-9a-f]+)',l))==CHANGES,'independent Gold block callbacks')
    # Read the actual header and role pointer tables, and derive each byte from Gold blocks + original collision table.
    orig=(st/'BlackthornGym1F.gold.blk').read_bytes();blocks=(st/'BlackthornGym1F.partial_blocks396d.bin').read_bytes();roles=(st/'BlackthornGym1F.partial_roles396d.bin').read_bytes()
    need(len(blocks)==315 and len(roles)==1260,'Blackthorn state table lengths')
    coll=[tuple(v.strip() for v in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(root/'data/johto_league_stage/elite_four_room.gold_collision.asm').read_text(),re.M)]
    states=[];hdrs=asm.split('JohtoBlackthornHeaders396D:',1)[1].split('JohtoBlackthornRoles396D:',1)[0];rls=asm.split('JohtoBlackthornRoles396D:',1)[1].split('JohtoBlackthornState396D:',1)[0]
    need(re.findall(r'^\s*dw (\w+)\s*$',hdrs,re.M)==[f'JohtoBlackthornHeaderState{i}396D' for i in range(7)]+['JohtoBlackthornGym1FRuntimeHeader'],'Blackthorn header pointer order')
    need(re.findall(r'^\s*dw (JohtoBlackthorn[^\n]+)\s*$',rls,re.M)==[f'JohtoBlackthornPartialRoles396D + {i} * 180' for i in range(7)]+['JohtoBlackthornGym1FRuntimeRoles'],'Blackthorn role pointer order')
    for state in range(8):
        b=bytearray(orig)
        for i,(x,y,v) in enumerate(CHANGES):
            if state&(1<<i):b[y//2*5+x//2]=v
        expect=bytes(ROLES.index(coll[b[y//2*5+x//2]][2*(y%2)+x%2]) for y in range(18) for x in range(10))
        if state<7:
            need(blocks[state*45:(state+1)*45]==b and roles[state*180:(state+1)*180]==expect,f'Blackthorn partial visual/collision state {state}')
            h=asm.split(f'JohtoBlackthornHeaderState{state}396D:',1)[1].split('ASSERT',1)[0]
            need(f'db 9, 5\n    dw JohtoBlackthornPartialBlocks396D + {state} * 45' in h and 'dw JohtoBlackthornGym1FRuntimeObjects' in h,'Blackthorn live partial header')
        else:need((st/'BlackthornGym1F.runtime.blk').read_bytes()==b and (st/'BlackthornGym1F.runtime_roles.bin').read_bytes()==expect,'Blackthorn solved state')
        states.append(expect)
        for p in LANDINGS:need(role(expect,p)==0,'Blackthorn player pit landing must remain FLOOR')
    need('callab JohtoBlackthornHeader396D' in (root/'data/johto_header_descriptors.asm').read_text(),'Blackthorn live header resolver')
    need('call JohtoBlackthornSelectRoles396D\n    ld de, $0a12' in rt,'Blackthorn live role selector')
    need('call JohtoBlackthornCanDrop396D\n    jr nc, .blocked' in rt,'Blackthorn reject wrong drops')
    need('cp JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID\n\tjr nz, .checkStrength\n.checkPending396D' in (root/'engine/overworld/push_boulder.asm').read_text(),'Blackthorn pending source guard')
    need('call JohtoBlackthornCanDrop396D\n    ret nc\n    ld hl, wEventFlags + JOHTO_BLACKTHORN_FLAGS_396D\n    or [hl]\n    ld [hl], a\n    call JohtoBlackthornHideDropped396D' in asm,'Blackthorn flag commit before disappearance')
    need('and $e3\n    or $20' in asm and 'and $1c\n    rrca\n    rrca' in asm,'Blackthorn state mask and migration')
    constants=(root/'constants/event_constants.asm').read_text()
    for i,name in enumerate(('STONE1','STONE2','STONE3','INIT')):
        need(re.search(r'\bconst EVENT_JOHTO_BLACKTHORN_GYM_'+name+r'_396D\b',constants) and f'ASSERT EVENT_JOHTO_BLACKTHORN_GYM_{name}_396D == ${0x40a+i:x}' in asm,'Blackthorn existing event slot')
    # Puzzle route search from a fresh save, with non-fallen stones reset after a floor change.
    upper=(st/'BlackthornGym2F.gold_roles.bin').read_bytes();need(all(role(upper,p)==0 for p in STONES) and all(role(upper,p)==3 for p in PITS),'Blackthorn source stone/PIT roles')
    startmask=0;queue=deque([(startmask,[])]);done={0};solution=None
    while queue:
        mask,history=queue.popleft();lower,_=reach(states[mask],(4,17))
        if mask==7:
            # The leader platform is reached via the other floor, not via a
            # direct 1F route from the entrance. Prove a route and return
            # using the original ladders and player-fall destinations.
            final_stones=(None,None,None,*STONES[3:])
            def walk_two_floors(start):
                q=deque([start]);visited={start}
                while q:
                    f,p=q.popleft();g=states[7] if f==0 else upper
                    for d in DIRS:
                        z=plus(p,d);t=role(g,z)
                        if t not in (0,3,4,5) or (f==1 and z in final_stones):continue
                        next_node=(f,z)
                        if t==4:next_node=(1-f,z)
                        elif f==1 and t==3:next_node=(0,LANDINGS[PITS.index(z)])
                        if next_node not in visited:visited.add(next_node);q.append(next_node)
                return visited
            need((0,(5,3)) in walk_two_floors((0,(4,17))),'Blackthorn solved leader region reachable')
            need((0,(4,17)) in walk_two_floors((0,(5,3))),'Blackthorn solved leader region has return')
            solution=history;break
        initial=tuple(None if i<3 and mask&(1<<i) else p for i,p in enumerate(STONES))
        for i in range(3):
            if mask&(1<<i):continue
            for stair in LADDERS:
                if stair not in lower:continue
                new=mask|1<<i
                if new in done:continue
                next_lower,_=reach(states[new],(4,17))
                pushes=solve_drop(upper,stair,initial,i,next_lower)
                if pushes is not None:
                    done.add(new);queue.append((new,history+[(i+1,stair,pushes)]));break
    need(solution is not None,'Blackthorn three-stone puzzle no route')
    return dict(states=8,stones=6,designated_drops=3,save_bits=4,solution=solution,source_checked=bool(reference))

if __name__=='__main__':print('PASS Blackthorn Strength:',audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
