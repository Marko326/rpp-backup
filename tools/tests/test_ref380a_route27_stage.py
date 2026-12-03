from pathlib import Path
import os
import shutil
import sys

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'tools'))
from johto_route27_380a_stage import audit, STAGE


def test_frozen_crystal_assets_and_bank_relocation():
    c = audit(ROOT)
    assert c['seam_water_rows'] == [6,7,8,9]
    assert c['maps']['TOHJO_FALLS']['counts']['WATERFALL'] == 40
    assert c['maps']['ROUTE_27']['counts']['WHIRLPOOL'] == 1
    assert c['maps']['ROUTE_27_SANDSTORM_HOUSE']['source'] == 'maps/House1.blk'


def test_independent_crystal_source():
    crystal = os.environ.get('CRYSTAL_SOURCE_ROOT')
    if not crystal:
        pytest.skip('Crystal source not supplied')
    audit(ROOT, Path(crystal))


@pytest.fixture
def candidate(tmp_path):
    shutil.copytree(ROOT/STAGE, tmp_path/STAGE)
    for path in ('data/johto_stable_id_slots.asm', 'engine/johto_pilot_runtime.asm',
                 'data/johto_pilot_map_headers.asm', 'data/johto_pilot_source_resources.asm',
                 'data/johto_mount_mortar_stage/MountMortar1FInside.gold.blk'):
        dst = tmp_path/path
        dst.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(ROOT/path,dst)
    return tmp_path


@pytest.mark.parametrize('name', ['Route27.crystal.blk', 'TohjoFalls.crystal_roles.bin',
                                 'house.crystal_96tiles.png', 'REF380A_crystal_contract.json'])
def test_reject_corrupt_resource(candidate, name):
    p = candidate/STAGE/name
    b = p.read_bytes()
    p.write_bytes(bytes([b[0]^1])+b[1:])
    with pytest.raises(ValueError,match='changed'):
        audit(candidate)


def test_reject_missing_east_seam(candidate):
    p = candidate/'data/johto_pilot_map_headers.asm'
    s = p.read_text()
    p.write_text(s.replace('    db WEST | EAST\n','    db WEST\n',1))
    with pytest.raises(ValueError,match='east edge'):
        audit(candidate)


def test_reject_wrong_source_bank(candidate):
    p = candidate/'data/johto_pilot_source_resources.asm'
    s = p.read_text()
    p.write_text(s.replace('db BANK(JohtoMtMortarInsideSourceGoldBlocks374N)','db $42',1))
    with pytest.raises(ValueError,match='bank-aware pointer'):
        audit(candidate)


def test_reject_duplicate_warp(candidate):
    p = candidate/'engine/johto_pilot_runtime.asm'
    p.write_text(p.read_text().replace('JohtoRegisteredWarpRoutesEnd::',
        '    db MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID, 0, MAP_REGION_JOHTO, JOHTO_ROUTE_27_SANDSTORM_HOUSE_LOCAL_ID\nJohtoRegisteredWarpRoutesEnd::',1))
    with pytest.raises(ValueError,match='Warp registration mismatch'):
        audit(candidate)
from pathlib import Path
import re
import json

from johto_route27_380a_stage import audit_runtime


class Route27RoleSource:
    """Execute the actual bounded 380B ASM subset; no ROM build or CPU emulation."""
    pairs = {'bc':'bc','de':'de','hl':'hl'}
    regs = set('abcdehl')

    def __init__(self, root, source=None, extra_constants=None):
        self.root=root
        self.contract=json.loads((root/STAGE/'REF380A_crystal_contract.json').read_text())
        self.constants={f'ROUTE27_ROLE_{v}':i for i,v in enumerate(self.contract['role_encoding'])}
        self.constants.update({f'JOHTO_{name}_LOCAL_ID':rec['id'] for name,rec in self.contract['maps'].items()})
        self.constants['JOHTO_NEW_BARK_LOCAL_ID']=0
        self.constants.update(JOHTO_RUNTIME_MAP_HANDLE=0xfc,MAP_REGION_JOHTO=1,
                              PLAYER_DIR_UP=8,PLAYER_DIR_DOWN=4,PLAYER_DIR_LEFT=2,PLAYER_DIR_RIGHT=1,D_DOWN=128,
                              JOHTO_DARK_CAVE=40,JOHTO_TOHJO_FALLS=44)
        self.constants.update(extra_constants or {})
        self.grids={rec['id']:(rec['size'][0]*2,rec['size'][1]*2,(root/STAGE/f'{rec["name"]}.crystal_roles.bin').read_bytes()) for rec in self.contract['maps'].values()}
        self.external=set(); self.labels={}; self.ops={}; self.mem={}; self.branch=[]; scope=''; pc=0x4000
        if source is None:
            source=((root/STAGE/'REF380B_roles.asm').read_text()+'\n'+(root/STAGE/'REF380C_dispatch.asm').read_text()+'\nJohtoNewBarkEastEdge380D::'+(root/'engine/johto_pilot_runtime.asm').read_text() .split('JohtoNewBarkEastEdge380D::',1)[1].split('JohtoRoute26EdgeGateway381E::',1)[0])
            source+='\n'+'\n'.join((root/'data/johto_route26_stage'/name).read_text() for name in ('REF381B_roles.asm','REF381C_policy.asm','REF381D_abi.asm','REF381E_live.asm'))
            # Silver family is audited independently; a foreign call here must
            # never execute in the old Route27/Tohjo cases.
            self.external.add('JohtoSilver385BStep')
            self.constants.update(JOHTO_ROUTE_28_LOCAL_ID=197, JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID=204, JOHTO_SILVER_CAVE_NITE=52)
            self.constants.update(ROUTE26_ROLE_COUNTER=20,JOHTO_ROUTE_26_LOCAL_ID=192,JOHTO_ROUTE_26_HEAL_HOUSE_LOCAL_ID=194,JOHTO_DAY_OF_WEEK_SIBLINGS_HOUSE_LOCAL_ID=195,JOHTO_VICTORY_ROAD_GATE_LOCAL_ID=223)
        for raw in source.splitlines():
            line=raw.partition(';')[0].strip()
            if not line or line.startswith(('DEF ','ASSERT ')): continue
            if line.endswith('::') or (line.startswith('.') and ' ' not in line):
                if line.endswith('::'): scope=line[:-2]; name=scope
                else: name=scope+line
                assert name not in self.labels
                self.labels[name]=pc; continue
            if line.startswith('INCBIN '):
                b=(root/line.split('"')[1]).read_bytes()
                self.mem.update({pc+i:v for i,v in enumerate(b)});pc+=len(b);continue
            if line.startswith('db '):
                b=bytes(self.literal(v.strip()) for v in line[3:].split(','))
                self.mem.update({pc+i:v for i,v in enumerate(b)});pc+=len(b);continue
            op,_,arg=line.partition(' ')
            args=[v.strip() for v in arg.split(',')] if arg else []
            if op=='ld':
                dst,src=args
                size=3 if dst in self.pairs or (src.startswith('[') and src not in ('[hl]','[hli]')) else (1 if src in self.regs or src in ('[hl]','[hli]') else 2)
            elif op in ('jr','jp','call','callab'): size=2 if op=='jr' else 8 if op=='callab' else 3
            elif op in ('cp','sub'): size=1 if args[0] in self.regs else 2
            elif op in ('push','pop','and','add','inc','dec','ret','scf'): size=1
            else: raise AssertionError(f'unmodeled opcode {line}')
            if op in ('jr','jp','call','callab'):
                target=args[-1]; target=scope+target if target.startswith('.') else target
                args[-1]=target; self.branch.append((pc,size,op,target))
            self.ops[pc]=(op,args,pc+size);pc+=size
        for pc,size,op,target in self.branch:
            assert target in self.labels or (op=='callab' and target in self.external),target
            if op=='jr': assert -128<=self.labels[target]-(pc+size)<=127,(pc,target,self.labels[target]-(pc+size))

    def literal(self,x):
        if x in self.constants:return self.constants[x]
        if ' + ' in x:
            left,right=x.split(' + ',1); return self.literal(left)+self.literal(right)
        return int(x.replace('$','0x'),0)

    def run(self,name, regs=None, memory=None):
        r=dict(a=0,b=0,c=0,d=0x41,e=0x42,h=0x43,l=0x44);r.update(regs or {})
        m=memory or {};z=carry=False;stack=[];returns=[];pc=self.labels[name]
        def pair(p):return r[p[0]]*256+r[p[1]]
        def val(v):
            if v in r:return r[v]
            if v in self.pairs:return pair(v)
            if v=='[hl]':return self.mem[pair('hl')]
            if v=='[hli]':
                address=pair('hl'); setval('hl',address+1); return self.mem[address]
            if v.startswith('['):return m[v[1:-1]]
            if v in self.labels:return self.labels[v]
            return self.literal(v)
        def setval(d,v):
            if d in self.pairs:r[d[0]]=v>>8&255;r[d[1]]=v&255
            else:r[d]=v&255
        def cond(c):return {'z':z,'nz':not z,'c':carry,'nc':not carry}[c]
        for _ in range(1024):
            op,a,nxt=self.ops[pc];pc=nxt
            if op=='ld':setval(a[0],val(a[1]))
            elif op=='push':stack.append((a[0],pair(a[0])))
            elif op=='pop':p,v=stack.pop();assert p==a[0];setval(p,v)
            elif op=='cp':v=val(a[0]);z=r['a']==v;carry=r['a']<v
            elif op=='sub':v=val(a[0]);carry=r['a']<v;r['a']=(r['a']-v)&255;z=r['a']==0
            elif op=='and':r['a']&=val(a[0]);z=r['a']==0;carry=False
            elif op in ('inc','dec'):
                setval(a[0],val(a[0])+(1 if op=='inc' else -1));z=val(a[0])==0
            elif op=='add':v=val(a[0])+val(a[1]);carry=v>65535;setval(a[0],v)
            elif op=='scf':carry=True
            elif op in ('jr','jp','call','callab'):
                if len(a)==1 or cond(a[0]):
                    if op in ('call','callab'):returns.append((pc,op=='callab'))
                    if op=='callab':
                        assert a[-1] not in self.external, 'unexpected foreign dispatch '+a[-1]
                        r['b']=0x55;setval('hl',self.labels[a[-1]])
                    pc=self.labels[a[-1]]
            elif op=='ret':
                if a and not cond(a[0]):continue
                if returns:
                    pc,far=returns.pop()
                    if far: r['a']=0x54;r['b']=0x54;r['c']=0;setval('hl',0)
                else:
                    assert not stack
                    return r,carry,z
        raise AssertionError(f'{name} did not return')

    def raw(self,ident,x,y):
        if ident not in self.grids:return 1
        w,h,b=self.grids[ident]
        return b[y*w+x] if 0<=x<w and 0<=y<h else 1

    def target(self,ident,x,y,direction):
        if ident==0 and x==19 and direction==1:return 2 if 6<=y<=9 else 1
        if ident==193 and x==0 and direction==2:return 2 if 6<=y<=9 else 1
        if ident==193 and x==79 and direction==1:
            role=self.raw(ident,x,y);return role if role in (0,2,4) else 1
        dx,dy={1:(1,0),2:(-1,0),4:(0,1),8:(0,-1)}[direction]
        return self.raw(ident,x+dx,y+dy)

    def world(self,ident,x,y,direction=8,mode=0,block=7,region=1,handle=0xfc):
        return {'wCurMap':handle,'wCurRegion':region,'wCurLocalMapID':ident,
                'wXCoord':x,'wYCoord':y,'wPlayerDirection':direction,'wWalkBikeSurfState':mode,
                'wOverworldMap + (14 / 2 + 3) * (40 + 6) + 66 / 2 + 3':block}


@pytest.fixture(scope='module')
def role_source():return Route27RoleSource(ROOT)


def test_380b_runtime_art_headers_and_warp_objects():
    assert audit_runtime(ROOT,audit(ROOT)) == (360,13)


def test_380b_actual_asm_all_role_cells_and_directions(role_source):
    s=role_source
    for ident,(w,h,grid) in s.grids.items():
        for y in range(h):
            for x in range(w):
                r,_,_=s.run('JohtoRoute27FamilyRoleAt380B',dict(a=ident,b=y,c=x))
                assert (r['a'],r['b'],r['c'],r['d'],r['e'],r['h'],r['l'])==(grid[y*w+x],y,x,0x41,0x42,0x43,0x44)
                for d in (1,2,4,8):
                    r,_,_=s.run('JohtoRoute27FamilyTargetRole380B',dict(a=ident,b=y,c=x,d=d))
                    assert (r['e'],r['b'],r['c'],r['d'],r['h'],r['l'])==(s.target(ident,x,y,d),y,x,d,0x43,0x44)
        for x,y in ((255,0),(0,255),(w,0),(0,h)):
            for d in (1,2,4,8):
                r,_,_=s.run('JohtoRoute27FamilyTargetRole380B',dict(a=ident,b=y,c=x,d=d))
                assert r['e']==1
    r,_,_=s.run('JohtoRoute27FamilyTargetRole380B',dict(a=255,b=6,c=19,d=1))
    assert r['e']==1


def test_380b_live_whirlpool_and_kanto_identity(role_source):
    s=role_source
    for block,expect in ((7,12),(0x36,2),(0x35,1)):
        r,_,_=s.run('JohtoRoute27FamilyRoleAhead380B',memory=s.world(193,66,13,4,2,block))
        assert r['e']==expect
    r,_,_=s.run('JohtoRoute27FamilyRoleAhead380B',memory=s.world(193,67,13,4,2,0x36))
    assert r['e']==6
    for region,handle in ((0,0xfc),(1,193)):
        r,_,_=s.run('JohtoRoute27FamilyRoleAhead380B',memory=s.world(193,0,6,2,2,region=region,handle=handle))
        assert r['e']==1


def test_380b_door_and_carpet_hooks_exact_direction(role_source):
    s=role_source
    for ident,(w,h,_) in s.grids.items():
        # Every coordinate, all directions, for the small indoor maps;
        # Route27's three doors and their immediate surrounding coordinates.
        coords=([(x,y) for y in range(h) for x in range(w)] if ident!=193 else
                [(x+dx,y+dy) for x,y in ((33,7),(26,5),(36,5)) for dx in range(-1,2) for dy in range(-1,3)])
        for x,y in coords:
            for d in (1,2,4,8):
                m=s.world(ident,x,y,d)
                for fn,want in [('DoorBefore',int(ident==193 and d==8 and (x,y) in {(33,8),(26,6),(36,6)})),
                                ('DoorAfter',2*int(ident==193 and d==8 and (x,y) in {(33,7),(26,5),(36,5)})),
                                ('CarpetExit',int(d==4 and ((ident==196 and (x,y) in {(2,7),(3,7)}) or (ident==205 and (x,y) in {(13,15),(25,15)})))),
                                ('ArrivalStep',128*int(ident==193 and (x,y) in {(33,7),(26,5),(36,5)}))]:
                    r,_,_=s.run(f'JohtoRoute27Family{fn}380B',memory=m)
                    assert r['e']==want,(fn,ident,x,y,d)


def test_380b_waterfall_and_surf_seam_source_decisions(role_source):
    s=role_source
    # Exact source-level movement decisions for all seam rows, with
    # both Surf and ordinary land movement; no other edge may pass.
    for ident,x,d in ((0,19,1),(193,0,2)):
        for y in range(18):
            m=s.world(ident,x,y,d,2)
            r,_,_=s.run('JohtoRoute27FamilySurfDecision380B',memory=m)
            assert r['e']==(2 if 6<=y<=9 else 1)
            for mode in (0,2):
                r,_,_=s.run('JohtoRoute27FamilyLandDecision380B',memory=s.world(ident,x,y,d,mode))
                assert r['e']==(0 if mode==2 and 6<=y<=9 else 1)
    # Only the exact bottom water-to-waterfall transitions can start HM.
    w,h,grid=s.grids[205]; count=0
    for y in range(h):
        for x in range(w):
            for d in (1,2,4,8):
                for mode in (0,2):
                    want=mode==2 and d==8 and s.raw(205,x,y)==2 and s.target(205,x,y,d)==13
                    _,carry,_=s.run('JohtoTohjoFallsWaterfallTarget380B',memory=s.world(205,x,y,d,mode))
                    assert carry==want
                    count+=want
    assert count>0


def test_380b_directed_ledge_table(role_source):
    s=role_source; base=s.labels['JohtoRoute27GoldHops380B'];found=set();ptr=base
    while s.mem[ptr]!=255:
        found.add(tuple(s.mem[ptr+i] for i in range(3)));ptr+=3
    w,h,grid=s.grids[193]
    expected={(x,y,d) for y in range(h) for x in range(w) for d in (4,2)
              if (s.raw(193,x,y)==8 and d==4) or s.raw(193,x,y)==9}
    assert found==expected and len(found)==12
    for x,y,d in found:
        dx,dy=(0,1) if d==4 else (-1,0)
        assert s.raw(193,x+dx,y+dy)==1
        assert s.raw(193,x+2*dx,y+2*dy) in (0,4)


def test_380c_edge_gate_every_boundary(role_source):
    s=role_source
    for ident,(w,h,_) in s.grids.items():
        for x,y in {(x,y) for x in range(w) for y in (0,h-1)} | {(x,y) for x in (0,w-1) for y in range(h)}:
            for d,(dx,dy) in {1:(1,0),2:(-1,0),4:(0,1),8:(0,-1)}.items():
                for mode in (0,2):
                    want=0<=x+dx<w and 0<=y+dy<h or ident==193 and x==0 and d==2 and 6<=y<=9 and mode==2
                    if ident==193 and x==79 and d==1:
                        role=s.raw(ident,x,y);want=role in (0,4) or role==2 and mode==2
                    r,_,_=s.run('JohtoRoute27FamilyEdge380C',memory=s.world(ident,x,y,d,mode))
                    assert r['e']==int(not want)


def test_380c_warp_mode_and_waterfall_identity(role_source):
    s=role_source
    for ident,(w,h,_) in s.grids.items():
        for x,y in ((0,0),(26,5),(36,5),(33,7),(2,7),(13,15),(25,15)):
            for d in (1,2,4,8):
                r,_,_=s.run('JohtoRoute27FamilyWarpMode380C',memory=s.world(ident,x,y,d))
                assert r['e']==(2 if ident==193 and d==8 and (x,y) in {(26,5),(36,5),(33,7)} else 1)
        for y in range(h):
            for x in range(w):
                _,_,z=s.run('JohtoTohjoFallsWaterfallCurrent380C',memory=s.world(ident,x,y))
                assert z==(ident==205 and s.raw(ident,x,y)==13)


def test_380c_bike_and_safe_escape_source(role_source):
    s=role_source
    for ident in (193,205):
        w,h,_=s.grids[ident]
        for y in range(h):
            for x in range(w):
                _,carry,_=s.run('JohtoRoute27FamilyBike380C',memory=s.world(ident,x,y))
                assert carry==(s.raw(ident,x,y) in (0,3,4,5,8,9,10,11,14))
    assert all(s.raw(193,x,6)==0 for x in (26,36))
    code=(ROOT/'engine/johto_escape_374g.asm').read_text()
    assert 'cp 1\n    jr z, .west\n    cp 2\n    jr nz, .store' in code
    assert 'ld b, $30' in code and 'ld b, $28' in code
    assert 'and $c7\n    or b\n    ld [hl], a' in code


def test_380c_shared_dispatch_and_ledge_copy():
    from johto_route27_380a_stage import audit_dispatch
    audit_dispatch(ROOT)


def test_380d_live_routes_and_activation(role_source):
    contract=audit(ROOT)
    audit_runtime(ROOT,contract)
    s=role_source
    for y in range(18):
        for mode in (0,1,2):
            for direction in (1,2,4,8):
                regs,_,_=s.run('JohtoNewBarkEastEdge380D',memory=s.world(0,19,y,direction,mode))
                assert regs['e']==int(direction==1 and not (6<=y<=9 and mode==2))
    for rec in contract['maps'].values():
        if rec['id']==0: continue  # New Bark indoor events remain outside this activation.
        for warp in rec['warps']:
            target=contract['maps'][warp['target']]
            dest=target['warps'][warp['target_ordinal']-1]
            assert s.raw(target['id'],dest['x'],dest['y']) in (10,11,14)


# REF-380E: exercise the actual ASM helper for all tileset/state combinations.
def test_380e_static_cave_mount_state(role_source):
    for tileset in range(54):
        for state in range(4):
            _,carry,_=role_source.run('JohtoStaticCaveSurfMount380E', memory={
                'wCurMapTileset':tileset,'wWalkBikeSurfState':state})
            assert carry == (tileset in (40,44,52) and state==2)
    for path,label in (('home/overworld.asm','LoadPlayerSpriteGraphics::'),
                       ('engine/menu/summary_return_helpers.asm','Summary_LoadPlayerSpriteGraphicsLCDOff:')):
        routine=(ROOT/path).read_text().split(label,1)[1].split('\n.ridingBike\n',1)[0]
        assert 'callab JohtoStaticCaveSurfMount380E' in routine
        assert re.search(r'callab JohtoStaticCaveSurfMount380E\s+pop hl\s+pop bc\s+jr c, \.determineGraphics',routine)


def test_380e_manual_shore_dispatch(role_source):
    s=role_source
    seen=set()
    for ident in (193,205):
        w,h,_=s.grids[ident]
        for y in range(h):
            for x in range(w):
                if s.raw(ident,x,y) not in (2,12,13):continue
                for d in (1,2,4,8):
                    m=s.world(ident,x,y,d,2)
                    r,carry,_=s.run('JohtoRoute27ManualShore380E',memory=m)
                    movement,_,_=s.run('JohtoRoute27FamilySurfDecision380B',memory=m)
                    assert carry and r['e']==movement['e']
                    seen.add(r['e'])
    assert seen=={0,1,2}
    for ident,region,handle in ((0,1,0xfc),(196,1,0xfc),(193,0,0xfc),(205,1,1)):
        _,carry,_=s.run('JohtoRoute27ManualShore380E',memory=s.world(ident,0,0,region=region,handle=handle))
        assert not carry
    code=(ROOT/'engine/items/items.asm').read_text().split('.tryToStopSurfing\n',1)[1].split('; uses a simulated button press',1)[0]
    assert code.index('call CheckForTilePairCollisions') < code.index('callab JohtoRoute27ManualShore380E')
    assert 'callab JohtoRoute27ManualShore380E\n\tjr c, .verifyDarkCaveShore374L' in code
    assert re.search(r'\.verifyDarkCaveShore374L\s+ld a, e\s+and a\s+jr z, \.stopSurfing',code)


def test_380e_bike_house_and_wrong_region(role_source):
    for ident,region,handle in ((196,1,0xfc),(193,0,0xfc),(205,1,1)):
        _,carry,_=role_source.run('JohtoRoute27FamilyBike380C',memory=role_source.world(ident,2,2,region=region,handle=handle))
        assert not carry


def _route27_palette_colors():
    code=(ROOT/'color/data/map_palette_sets.asm').read_text()
    rows=[]
    for row in re.findall(r'^\s*db ([^;\n]+)',code,re.M):
        rows.extend(v.strip() for v in row.split(','))
    constants=(ROOT/'color/data/map_palette_constants.asm').read_text().split('const_value = 0',2)[1]
    names=re.findall(r'^\s*const (\w+)',constants,re.M)
    pal=(ROOT/'color/data/map_palettes.asm').read_text()
    colors=[tuple(map(int,v)) for v in re.findall(r'^\s*RGB\s+(\d+),\s*(\d+),\s*(\d+)',pal,re.M)]
    assert len(names)==64 and len(colors)==64*4
    assert rows[44*8:45*8]==['CAVE_GRAY','CAVE_RED','CAVE_GREEN','CAVE_BLUE','CAVE_YELLOW','CAVE_BROWN','CAVE_LIGHT_BLUE','CRYS_TEXTBOX']
    assert rows[45*8:46*8]==['INDOOR_GRAY','INDOOR_RED','INDOOR_GREEN','INDOOR_BLUE','INDOOR_YELLOW','JOHTO_GATE_GOLD_BROWN','JOHTO_CRYSTAL_HOUSE_GLASS','CRYS_TEXTBOX']
    assert rows.count('JOHTO_CRYSTAL_HOUSE_GLASS')==1
    return [[v for name in rows[i*8:i*8+7] for v in colors[names.index(name)*4:names.index(name)*4+4]] for i in (44,45)]


def test_380f_all_cave_and_house_background_rgb():
    cave, house = _route27_palette_colors()
    assert cave==[
        (15,14,24),(11,11,19),(7,7,12),(0,0,0),
        (15,14,24),(14,7,17),(13,0,8),(0,0,0),
        (15,14,24),(8,13,19),(0,11,13),(0,0,0),
        (15,14,24),(5,5,17),(3,3,10),(0,0,0),
        (30,30,11),(16,14,18),(16,14,10),(0,0,0),
        (15,14,24),(12,9,15),(8,4,5),(0,0,0),
        (15,14,24),(13,12,23),(11,9,20),(0,0,0)]
    assert house==[
        (30,28,26),(19,19,19),(13,13,13),(7,7,7),
        (30,28,26),(31,19,24),(30,10,6),(7,7,7),
        (30,28,26),(15,20,1),(9,13,0),(7,7,7),
        (30,28,26),(15,16,31),(9,9,31),(7,7,7),
        (30,28,26),(31,31,7),(31,16,1),(7,7,7),
        (26,24,17),(21,17,7),(16,13,3),(7,7,7),
        (30,28,26),(31,19,24),(16,13,3),(7,7,7)]


def test_380f_independent_crystal_background_rgb():
    crystal=os.environ.get('CRYSTAL_SOURCE_ROOT')
    if not crystal:
        pytest.skip('Crystal source not supplied')
    def colors(text):
        values=[]
        for line in text.splitlines():
            line=line.split(';')[0].strip()
            if line.startswith('RGB '):
                v=list(map(int,line[4:].split(',')))
                assert len(v)%3==0
                values.extend(tuple(v[i:i+3]) for i in range(0,len(v),3))
        return values
    base=Path(crystal)/'gfx/tilesets'
    cave,house=_route27_palette_colors()
    assert cave==colors((base/'bg_tiles.pal').read_text().split('; nite',1)[1].split('; dark',1)[0])[:28]
    assert house==colors((base/'house.pal').read_text())[:28]
