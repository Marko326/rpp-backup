import os,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_ecruteak_402a import audit,grid,hop_audit,ROOT,STAGE,MAPS

def test_live_ecruteak():
    result=audit(reference=os.environ.get('GOLD_SOURCE_ROOT'))
    assert result['maps']==4 and result['roles']==392 and result['routes']==12 and result['hops']==10 and result['hop_roles']==12 and result['stairs']==2 and result['movement_checks']>0

@pytest.mark.parametrize('k,n,i,t,w,h,b',MAPS)
def test_bad_grid_rejected(k,n,i,t,w,h,b):
    rt=(ROOT/STAGE/'runtime.asm').read_text();dispatch=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text()
    old=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*w:02x}{2*h:02x}'
    new=f'ld hl, Johto{n}RuntimeRoles\n    ld de, ${2*h if w!=h else 2*w+2:02x}{2*w:02x}'
    assert old in dispatch
    with pytest.raises(AssertionError,match='width/height'):
        grid(ROOT,rt,dispatch.replace(old,new),k,n,i,t,w,h)

@pytest.mark.parametrize('old,new',[('db 0, 3, PLAYER_DIR_DOWN','db 0, 3, PLAYER_DIR_UP'),('db 11, 3, PLAYER_DIR_DOWN','db 11, 4, PLAYER_DIR_DOWN'),('jp z, .danceLanding402A','jp z, .ecruteak')])
def test_bad_hop_rejected(old,new):
    rt=(ROOT/STAGE/'runtime.asm').read_text();shared=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text();ledges=(ROOT/'engine/overworld/ledges.asm').read_text();land=(ROOT/'engine/johto_land_collision_gateway_272.asm').read_text();g=grid(ROOT,rt,shared,*MAPS[1][:-1])[2]
    # Scope the mutation to the Dance Theater table or dispatch.
    assert old in ledges
    if old.startswith('db '):
        head,tail=ledges.split('JohtoDanceTheaterGoldHops402A:\n',1);ledges=head+'JohtoDanceTheaterGoldHops402A:\n'+tail.replace(old,new,1)
    else:ledges=ledges.replace(old,new,1)
    with pytest.raises(AssertionError):hop_audit(ledges,land,shared,g)

def test_bad_landing_rejected():
    rt=(ROOT/STAGE/'runtime.asm').read_text();shared=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text();ledges=(ROOT/'engine/overworld/ledges.asm').read_text();land=(ROOT/'engine/johto_land_collision_gateway_272.asm').read_text();g=list(grid(ROOT,rt,shared,*MAPS[1][:-1])[2]);g[5*12]='WALL'
    with pytest.raises(AssertionError,match='safe two-step landing'):hop_audit(ledges,land,shared,g)


@pytest.fixture
def dance_inputs():
    shared=(ROOT/'data/johto_new_bark_stage/runtime.asm').read_text()
    ledges=(ROOT/'engine/overworld/ledges.asm').read_text()
    land=(ROOT/'engine/johto_land_collision_gateway_272.asm').read_text()
    g=list(grid(ROOT,(ROOT/STAGE/'runtime.asm').read_text(),shared,*MAPS[1][:-1])[2])
    return ledges,land,shared,g

@pytest.mark.parametrize('x',[1,10])
def test_stair_forced_hop_rejected(dance_inputs,x):
    ledges,land,shared,g=dance_inputs
    ledges=ledges.replace('JohtoDanceTheaterGoldHops402A:\n',f'JohtoDanceTheaterGoldHops402A:\n    db {x}, 3, PLAYER_DIR_DOWN\n',1)
    with pytest.raises(AssertionError,match='exact ten stage hop table'):hop_audit(ledges,land,shared,g)

@pytest.mark.parametrize('x,role',[(1,'WALL'),(10,'WALL'),(2,'FLOOR')])
def test_lane_or_wall_mutation_rejected(dance_inputs,x,role):
    ledges,land,shared,g=dance_inputs;g[4*12+x]=role
    with pytest.raises(AssertionError,match='exact two original stage approach lanes'):hop_audit(ledges,land,shared,g)

@pytest.mark.parametrize('old,new',[
    ('callab JohtoNewBarkLand397A\n    ld a, e\n    and a\n    ret z\n    callab HandleLedges','callab HandleLedges\n    callab JohtoNewBarkLand397A\n    ld a, e\n    and a\n    ret z'),
    ('and a\n    ret z','and a\n    ret nz'),
    ('ld e, 1 ; HandleLedges','ld e, 0 ; HandleLedges'),
    ('jp nz, .allowJump','jp z, .allowJump'),
])
def test_gateway_mutation_rejected(dance_inputs,old,new):
    ledges,land,shared,g=dance_inputs
    head,tail=land.split('\n.dance402A\n',1);body,end=tail.split('\n.newBark397A\n',1)
    assert old in body
    land=head+'\n.dance402A\n'+body.replace(old,new,1)+'\n.newBark397A\n'+end
    with pytest.raises(AssertionError,match='walk first'):hop_audit(ledges,land,shared,g)

@pytest.mark.parametrize('old,new',[
    ('call JohtoNewBarkCurrentRole397A','call JohtoNewBarkCurrentRole397A\n    cp 17\n    jr z, .blocked'),
    ('cp 17 ; HOP_DOWN: takeoff is passable, including approach stairs\n    jr z, .allowed','cp 17\n    jr z, .blocked'),
])
def test_shared_hop_walk_mutation_rejected(dance_inputs,old,new):
    ledges,land,shared,g=dance_inputs
    head,tail=shared.split('JohtoNewBarkLand397A::\n',1); assert old in tail
    shared=head+'JohtoNewBarkLand397A::\n'+tail.replace(old,new,1)
    with pytest.raises(AssertionError,match='shared HOP_DOWN walkable'):hop_audit(ledges,land,shared,g)
