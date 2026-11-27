from pathlib import Path
import json
import os
import pytest
from tools.johto_whirl_islands_stage_376f import audit, STAGE, CONTRACT
from tools.johto_warp_field_entry_gate import trace_arrival

ROOT=Path(__file__).resolve().parents[2]

def test_frozen_stage():
    assert not audit(ROOT)

def test_original_gold():
    gold=os.environ.get('GOLD_SOURCE_ROOT')
    if not gold: pytest.skip('Gold source not supplied')
    assert not audit(ROOT,Path(gold))

@pytest.mark.parametrize('name',['WhirlIslandNW','WhirlIslandNE','WhirlIslandSW','WhirlIslandCave','WhirlIslandSE','WhirlIslandB1F','WhirlIslandB2F','WhirlIslandLugiaChamber'])
@pytest.mark.parametrize('suffix',['.gold.blk','.gold_roles.bin'])
def test_corrupt_physical_data(name,suffix):
    p=STAGE/(name+suffix); b=(ROOT/p).read_bytes()
    assert audit(ROOT,overrides={str(p):bytes([b[0]^1])+b[1:]})


def test_all_whirl_warp_arrivals_follow_gold_role():
    data=json.loads((ROOT/CONTRACT).read_text())
    runtime=(ROOT/'engine/johto_pilot_runtime.asm').read_text()
    ids=((ROOT/'constants/johto_fixed_map_ids.asm').read_text()+
         (ROOT/'constants/region_map_constants.asm').read_text())
    for source_name, source_map in data['maps'].items():
        for source in source_map['warps']:
            target_name=source['target']
            target_map=data['route41'] if target_name=='ROUTE_41' else data['maps'][target_name]
            target=target_map['warps'][source['target_gold_ordinal']-1]
            target_id='JOHTO_ROUTE_41_LOCAL_ID' if target_name=='ROUTE_41' else 'JOHTO_'+target_name+'_LOCAL_ID'
            expected=1 if target['source_role']=='CAVE' else 0
            assert trace_arrival(runtime,runtime,ids,target_id,target['x'],target['y'])==expected, (source_name,target_name,target)

def test_cave_mouths_auto_step_but_ladders_and_down_carpets_stay():
    runtime=(ROOT/'engine/johto_pilot_runtime.asm').read_text()
    ids=((ROOT/'constants/johto_fixed_map_ids.asm').read_text()+
         (ROOT/'constants/region_map_constants.asm').read_text())
    def arrival(map_id,x,y):
        return trace_arrival(runtime,runtime,ids,map_id,x,y)
    assert arrival('JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID',17,21)==1
    assert arrival('JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID',7,25)==1
    assert arrival('JOHTO_WHIRL_ISLAND_NW_LOCAL_ID',5,7)==0
    assert arrival('JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID',9,13)==0
    assert arrival('JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID',5,5)==0
    assert arrival('JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID',11,5)==0

def test_cave_mouth_arrival_regression_is_caught():
    f='engine/johto_pilot_runtime.asm'; s=(ROOT/f).read_text()
    a=s.index('\n.whirlB1FCaveArrival376L\n'); b=s.index('\n.whirlB2FCaveArrival376L\n',a+1)
    mutant=s[:a]+s[a:b].replace('ld e, D_DOWN','ld e, 0',1)+s[b:]
    assert any('WHIRL_ISLAND_CAVE' in e or 'arrival role CAVE must return 1' in e for e in audit(ROOT,overrides={f:mutant}))


def test_bad_reciprocal_warp():
    data=json.loads((ROOT/CONTRACT).read_text()); data['maps']['WHIRL_ISLAND_NW']['warps'][1]['target_gold_ordinal']=2
    errors=audit(ROOT,overrides={str(CONTRACT):json.dumps(data)})
    assert any('reciprocal Warp' in e for e in errors)

def test_missing_chamber_activation():
    p='data/johto_stable_id_slots.asm'; s=(ROOT/p).read_text(); lines=s.splitlines()
    i=next(i for i,l in enumerate(lines) if '; $30-$3f' in l)
    row,comment=lines[i].split(';',1); cells=row.strip()[3:].split(','); cells[11]=' JOHTO_INVALID_ACTIVE_SLOT'; lines[i]='\tdb '+','.join(cells)+' ;'+comment
    assert any('island active roster' in e for e in audit(ROOT,overrides={p:'\n'.join(lines)}))

def test_route41_mouth_inventory():
    p='data/johto_west_sea_runtime_299.asm'; s=(ROOT/p).read_text().replace('db 4 ; four original Whirl Islands mouths','db 3',1)
    assert any('Route41 four original mouths' in e for e in audit(ROOT,overrides={p:s}))


def test_nw_activation_contract():
    assert not audit(ROOT)


@pytest.mark.parametrize("allow_water,allow_waterfall",[(True,True),(True,False),(False,False)])
@pytest.mark.parametrize("boulder",[None,(23,26)])
def test_internal_directed_return(allow_water,allow_waterfall,boulder):
    # Model source-role walking, two-cell ledges, stationary arrivals, step-on
    # internal transfers and down-carpet exit. A warp landing can be left normally;
    # walking back onto it triggers the reciprocal warp. No CPU/VRAM simulation.
    data=json.loads((ROOT/CONTRACT).read_text())
    maps={k:v for k,v in data['maps'].items() if v['id']<=59}
    cells={}; warps={}; exits=set(); hops={4:[(0,1)],5:[(-1,0)],10:[(1,0)],11:[(0,1),(-1,0)],12:[(0,1),(1,0)]}
    for name,m in maps.items():
        w,h=m['size_cells']; raw=(ROOT/STAGE/(m['name']+'.gold_roles.bin')).read_bytes()
        blocked={(a['x'],a['y']) for a in m['warps'] if a['target'] not in maps and a['target']!='ROUTE_41'}
        if name=="WHIRL_ISLAND_B1F" and boulder is not None: blocked.add(boulder)
        cells.update({(name,x,y):raw[y*w+x] for y in range(h) for x in range(w) if raw[y*w+x] not in ((1,) if allow_water else (1,2,9)) and (x,y) not in blocked})
        for a in m['warps']:
            src=(name,a['x'],a['y'])
            if a['target']=='ROUTE_41': exits.add(src)
            elif a['target'] in maps:
                b=maps[a['target']]['warps'][a['target_gold_ordinal']-1];warps[src]=(a['target'],b['x'],b['y'])
    edges={k:[] for k in cells}
    for (name,x,y),v in cells.items():
        src=(name,x,y)
        for dx,dy in [(0,1),(0,-1),(1,0),(-1,0)]:
            dst=(name,x+dx,y+dy)
            if (dx,dy) in hops.get(v,[]):
                if not allow_water and name=="WHIRL_ISLAND_NE" and (x,y) in {(12,8),(12,9)}:continue
                dst=(name,x+2*dx,y+2*dy)
            if dst not in cells:
                if v==6 and (dx,dy)==(0,1) and src in warps:edges[src].append(warps[src])
                continue
            role=cells[dst]
            # Waterfall CURRENT_DOWN forces south unless powered north climb.
            if v==9 and (dx!=0 or (dy==-1 and not allow_waterfall)):continue
            if role==9 and (dx!=0 or v not in (2,9)):continue
            if v==3 and dy==-1 or role==3 and dy==1:continue
            if any((dx,dy)==(-hx,-hy) for hx,hy in hops.get(role,[])):continue
            edges[src].append(warps[dst] if dst in warps and role!=6 else dst)
    def visit(graph,starts):
        seen=set(starts);todo=list(starts)
        while todo:
            for dst in graph[todo.pop()]:
                if dst not in seen:seen.add(dst);todo.append(dst)
        return seen
    reverse={k:[] for k in edges}
    for k,vs in edges.items():
        for v in vs:reverse[v].append(k)
    reachable=visit(edges,exits);returnable=visit(reverse,exits)
    print('MODEL',allow_water,allow_waterfall,len(reachable),len(reachable-returnable),len(set(warps)-reachable),{a[0] for a in reachable})
    assert reachable<=returnable, sorted(reachable-returnable)[:30]
    if allow_water: assert {a[0] for a in reachable}==set(maps)
    if allow_waterfall: assert set(warps)<=reachable, sorted(set(warps)-reachable)


def test_ne_hop_cannot_be_reclosed():
    f='engine/johto_dark_cave_stage2.asm'; s=(ROOT/f).read_text()
    a=s.index('JohtoWhirlNERoleAt376H::');b=s.index('JohtoWhirlNEGoldRoles376H::',a)
    s=s[:a]+s[a:b].replace('pop de\n    ret','pop de\n    cp 10\n    jr z, .wall\n    ret')+s[b:]
    assert any('NE open ladders' in e for e in audit(ROOT,overrides={f:s}))


def test_b2f_chamber_cave_must_open():
    f='engine/johto_dark_cave_stage2.asm'; s=(ROOT/f).read_text();a=s.index('JohtoWhirlB2FRoleAt376J::');b=s.index('JohtoWhirlB2FGoldRoles376J::',a)
    s=s[:a]+s[a:b].replace('pop de\n    ret','pop de\n    cp 7\n    jr z, .wall\n    ret')+s[b:]
    assert any('B2F open ladders' in e for e in audit(ROOT,overrides={f:s}))


def test_b1f_hop_table_missing_direction():
    f='engine/overworld/ledges.asm'; s=(ROOT/f).read_text().replace('    db 8, 14, PLAYER_DIR_RIGHT\n','',1)
    assert any('B1F Gold hop table' in e for e in audit(ROOT,overrides={f:s}))


def test_ne_restored_hop_cannot_disappear():
    f='engine/overworld/ledges.asm'; s=(ROOT/f).read_text().replace('    db 12, 8, PLAYER_DIR_RIGHT','    ; missing right hop',1)
    assert any('NE Gold hop table' in e for e in audit(ROOT,overrides={f:s}))


def test_whirl_internal_flash_palette_cannot_reset():
    f='engine/johto_pilot_runtime.asm';s=(ROOT/f).read_text().replace('jr c, .copyDark365\n.otherDarkSource376I','jr c, .normalPalette349\n.otherDarkSource376I')
    assert any('Flash palette continuity' in e for e in audit(ROOT,overrides={f:s}))


def test_b2f_waterfall_runtime_contract():
    role=(ROOT/'engine/johto_dark_cave_stage2.asm').read_text()
    executor=(ROOT/'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm').read_text()
    vb=(ROOT/'color/vblank.asm').read_text()
    guard=(ROOT/'engine/overworld/ledges.asm').read_text().split('.whirlNE376I\n',2)[-1].split('.whirlB1F376I\n',1)[0]
    assert 'callab JohtoSurfBadgeAllowed349\n    ret nc' in guard
    assert 'ld d, SURF\n    callab HasPartyMove' in guard and 'ret nz\n.whirlNEReady376J' in guard
    assert 'callab JohtoWhirlB2FRoleAt376J' not in executor # B and A clobbered by bank trampoline
    assert 'callab JohtoWhirlB2FWaterfallAhead376J\n.role376J\n    ret nz' in executor
    assert executor.count('callab JohtoWhirlB2FWaterfallCurrent376J\n.role376J\n    jr nz')==2
    assert 'JohtoWhirlB2FWaterfallAhead376J::\n    call JohtoDarkCaveRoleAhead\n    cp 9\n    ret' in role
    assert 'JohtoWhirlB2FWaterfallCurrent376J::\n    ld a, [wYCoord]\n    ld b, a\n    ld a, [wXCoord]\n    ld c, a\n    call JohtoWhirlB2FRoleAt376J\n    cp 9\n    ret' in role
    assert 'cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID\n    jr z, .mortarWater374O' in vb
    hook='\n'.join(line.split(';',1)[0].strip() for line in vb.split('GbcVBlankHook:',1)[1].split('; If necessary, copy palettes',1)[0].splitlines() if line.split(';',1)[0].strip())
    assert 'call JohtoMtMortarAnimateCaveWater374M\ncall JohtoSeaAnimationMap376D' in hook
    anim=vb.split('JohtoMtMortarAnimateCaveWater374M:',1)[1].split('; This is the last vblank',1)[0]
    assert 'cp $98 ; allow through LY=151; two full VBlank lines remain for one 16-byte transfer' in anim
    raw=(ROOT/STAGE/'WhirlIslandB2F.gold_roles.bin').read_bytes()
    assert raw.count(9)==24 and raw.count(2)==156
    for y in range(14,26):
        for x in (12,13): assert raw[y*20+x]==9
    for y in (13,26):
        for x in (12,13): assert raw[y*20+x]==2


def test_lugia_directional_exit_exact():
    f='engine/johto_pilot_runtime.asm'; s=(ROOT/f).read_text()
    assert any('Lugia exact DOWN carpet' in e for e in audit(ROOT,overrides={f:s.replace('.lugia376K\n    ld a, [wXCoord]\n    cp 9','.lugia376K\n    ld a, [wXCoord]\n    cp 8')}))
    assert any('Lugia directional exit' in e for e in audit(ROOT,overrides={f:s.replace('cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID\n    jp z, JohtoWhirlNWDownCarpet376G','cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID\n    jp z, JohtoWhirlRoute41NoCollisionWarp376G',1)}))


def test_lugia_no_event_payload():
    f=str(STAGE/'REF376K_LUGIA_CHAMBER_runtime.asm');s=(ROOT/f).read_text()
    assert any('Lugia empty physical-only' in e for e in audit(ROOT,overrides={f:s.replace('db 0 ; no NPCs/events','db 1 ; no NPCs/events')}))


def test_whirl_bike_range_does_not_spill():
    from tools.johto_warp_field_entry_gate import bike_entry
    f='home/rom0_relief_349.asm';s=(ROOT/f).read_text()
    assert bike_entry(s,'JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID')
    assert not bike_entry(s.replace('cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 1','cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID + 2'),'JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID')

@pytest.mark.parametrize('file,old,new,expected',[
    ('engine/johto_escape_374g.asm','cp JOHTO_ROUTE_41_LOCAL_ID\n    ret nz','cp JOHTO_ROUTE_41_LOCAL_ID\n    nop','exterior-only'),
    ('engine/johto_escape_374g.asm','cp 4\n    jr nc, .invalid','cp 5\n    jr nc, .invalid','exterior-only'),
    ('engine/johto_escape_374g.asm','and $83\n    or b','and $00\n    or b','unrelated save bits'),
    ('engine/johto_escape_374g.asm','cp $64\n    jr c, .deny','cp $60\n    jr c, .deny','old saved anchor'),
    ('engine/johto_escape_374g.asm','FLYWARP_DATA JOHTO_ROUTE_41_WIDTH, 20, 36','FLYWARP_DATA JOHTO_ROUTE_41_WIDTH, 19, 36','safe outdoor landings'),
    ('engine/johto_escape_374g.asm','ld de, .whirlLandings376M\n    add hl, de','ld de, .whirlLandings376M\n    nop','table indexing'),
    ('data/johto_whirl_islands_stage/REF376I_B1F_runtime.asm','object SPRITE_BOULDER, 23, 26','object SPRITE_BOULDER, 24, 26','event isolation'),
    ('engine/johto_dark_cave_stage2.asm','call JohtoWhirlB1FRoleAt376I\n    and a\n    ret nz\n    ld e, 0','call JohtoWhirlB1FRoleAt376I\n    and a\n    nop\n    ld e, 0','FLOOR-only'),
    ('engine/overworld/map_name_sign.asm','.johtoWhirlB2F376M\n    ld hl, .JohtoWhirlIslandsName\n    ld b, MAP_NAME_SIGN_BASEMENT | 2','.johtoWhirlB2F376M\n    ld hl, .JohtoWhirlIslandsName\n    ld b, MAP_NAME_SIGN_BASEMENT | 1','distinct B2F'),
])
def test_whirl_completion_corruption_is_rejected(file,old,new,expected):
    original=(ROOT/file).read_text()
    assert old in original
    assert any(expected in e for e in audit(ROOT,overrides={file:original.replace(old,new,1)}))


def test_whirl_saved_byte_exhaustive_and_original_landings():
    # Exhaust all prior byte values and four recorded sources. The actual ASM
    # masks, guard comparisons, indexing and table order are checked by audit.
    accepted={0x64,0x68,0x6c,0x70}
    for value in range(256):
        assert (0x64 <= (value & 0x7c) < 0x74) == ((value & 0x7c) in accepted)
        for ordinal in range(4):
            saved=(value & 0x83) | 0x60 | ((ordinal+1)<<2)
            assert saved & 0x83 == value & 0x83
            assert saved & 0x7c in accepted
            assert (((saved & 0x1c)>>2)-1)*6 == ordinal*6
    assert not audit(ROOT)
