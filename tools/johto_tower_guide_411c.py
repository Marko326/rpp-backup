#!/usr/bin/env python3
"""Source-level paired movement/point contract. Does not execute GB CPU."""
from pathlib import Path
import argparse,re
from collections import deque
ROOT=Path(__file__).resolve().parents[1]
ST=Path('data/johto_battle_tower_stage/runtime')
DIR={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
CASES=[('Lobby','Lobby',16,(7,7),(7,6),(7,1),(7,0),(7,0)),('ElevatorIn','Elevator',4,(1,3),(1,2),(1,2),(2,2),None),('ElevatorOut','Elevator',4,(1,2),(2,2),(2,2),(2,3),(2,3))]+[(f'Hall{x}','Hallway',22,(11,1),(11,2),(x,1),(x+(1 if x>11 else -1),1),None) for x in (15,13,9,7,5)]
POSITIONS=[('BattleTower1F','Lobby',16,7,6,'DOWN'),('BattleTowerElevator','Elevator',4,1,2,'RIGHT'),('BattleTowerHallway','Hallway',22,11,2,'DOWN'),('BattleTowerBattleRoom','BattleRoom',8,1,6,'RIGHT')]

def stream(code,label,npc):
    text=re.search(r'^JohtoTowerGuide'+label+r':\n\s+db ([^\n]+)',code,re.M).group(1)
    words=[w.strip() for w in text.split(',')];assert words[-1]=='$ff',label
    assert len(words)%2==1,label
    out=[]
    for tok,num in zip(words[:-1:2],words[1:-1:2]):
        n=int(num);assert 0<n<32,label
        prefix='NPC_MOVEMENT_' if npc else 'D_'
        if not npc and tok=='0': out.extend([None]*n);continue
        assert tok.startswith(prefix) and tok[len(prefix):] in DIR,label
        out.extend([DIR[tok[len(prefix):]]]*n)
    if not npc:out.reverse()
    return out

def audit(root=ROOT,reference=None):
    root=Path(root);code=(root/ST/'guide.asm').read_text();rt=(root/ST/'runtime.asm').read_text();counts={}
    for n,g,w,x,y,face in POSITIONS:
        grid=(root/ST/(g+'.roles.bin')).read_bytes();assert grid[y*w+x]==0,(n,'NPC on blocked cell')
        assert f'SPRITE_CABLE_CLUB_WOMAN, {x}, {y}, STAY, {face}, $1' in rt,(n,'NPC position/facing')
        if reference:
            src=(Path(reference)/'crystal/maps'/f'{n}.asm').read_text()
            assert re.search(rf'object_event\s+{x},\s*{y},\s*SPRITE_RECEPTIONIST,\s*SPRITEMOVEDATA_STANDING_{face}\b',src),n
    for name,g,w,p,n,pe,ne,nwarp in CASES:
        grid=(root/ST/(g+'.roles.bin')).read_bytes();h=len(grid)//w
        def floor(q):
            x,y=q;return 0<=x<w and 0<=y<h and grid[y*w+x]==0
        def step(q,d):return q[0]+d[0],q[1]+d[1]
        ns=stream(code,name+'NPC',True);ps=stream(code,name+'Player',False)
        assert ps[-1:]==[None] and len(ns)==len(ps)-1,(name,'paired count/idle tail')
        assert floor(n) and (floor(p) or name in ('ElevatorIn','Hall15','Hall13','Hall9','Hall7','Hall5')) and n!=p,name
        for i,(pd,nd) in enumerate(zip(ps,ns)):
            pp,nn=step(p,pd),step(n,nd)
            assert floor(pp),(name,i,'player collision',pp)
            assert floor(nn) or (i==len(ns)-1 and nn==nwarp),(name,i,'NPC collision',nn)
            assert pp!=nn and not (pp==n and nn==p),(name,i,'overlap/crossing')
            # The player follows the previous leader position exactly.
            assert pp==n,(name,i,'not following',pp,n)
            p,n=pp,nn
        assert (p,n)==(pe,ne),(name,'endpoints',p,n,pe,ne)
        counts[name]=len(ns)
    records=re.findall(r'dw JohtoTowerGuideHall(\d+)Player, JohtoTowerGuideHall(\d+)NPC\n\s+db (\d+), (\d+), (LEFT|RIGHT), PLAYER_DIR_(LEFT|RIGHT)',code)
    assert records==[('15','15','15','16','LEFT','RIGHT'),('13','13','13','14','LEFT','RIGHT'),('9','9','9','8','RIGHT','LEFT'),('7','7','7','6','RIGHT','LEFT'),('5','5','5','4','RIGHT','LEFT')],records
    assert stream(code,'RoomPlayer',False)==[DIR['UP']]*4
    g=(root/ST/'BattleRoom.roles.bin').read_bytes();assert all(g[y*8+3]==0 for y in (3,4,5,6))
    # Manual returns: no escort actor blocks the sole path. Battle room actor
    # is outside the route back to the two south carpets.
    for grid,w,start,blocked,goals in [('Lobby',16,(7,1),None,[(7,8),(8,8)]),('Elevator',4,(2,2),None,[(1,2)]),('Hallway',22,(9,1),None,[(11,2)]),('BattleRoom',8,(3,3),(1,6),[(3,6),(4,6)])]:
        g=(root/ST/(grid+'.roles.bin')).read_bytes();h=len(g)//w;q=deque([start]);seen={start}
        while q:
            x,y=q.popleft()
            for dx,dy in DIR.values():
                u,v=x+dx,y+dy
                if 0<=u<w and 0<=v<h and g[v*w+u]==0 and (u,v)!=blocked and (u,v) not in seen:
                    seen.add((u,v));q.append((u,v))
        assert set(goals)<=seen,(grid,'return blocked')
    assert 'call DecodeRLEList' in code and 'ld hl, wNPCMovementDirections2' in code and 'ld [wNPCMovementScriptSpriteOffset], a' in code
    assert not re.search(r'^\s*(?:call|jp)\s+MoveSprite\b',code,re.M),'alternate per-cell mover survived'
    assert 'ld [Sprite01SpriteStateData2 + $0a], a' in code,'60 FPS phase init missing'
    assert 'call EndNPCMovementScript' in code and 'ld [Sprite01MapX], a' in code and 'call JohtoTowerGuideHide' in code
    assert 'call DisplayTextID' in code and 'callba ShakeBuildingElevator' in code
    assert 'FLOOR_1F' not in code and 'SPECIALLISTMENU' not in code
    return counts
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--reference',type=Path);a=p.parse_args();r=audit(reference=a.reference);print('PASS_STATIC_SYNC_GUIDE',r,'paired steps',sum(r.values()))
