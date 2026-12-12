#!/usr/bin/env python3
"""REF-387A: independent Gold/Crystal tower assets and live source contracts."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from pathlib import Path
from collections import Counter
import hashlib, json, os, re, sys
from PIL import Image
from johto_route27_380a_stage import extract_crystal_maps, ROLES, strict_2bpp
from johto_warp_field_entry_gate import active_ids, registered_routes, trace_arrival
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_sprout_tower_stage')
MAPS=tuple((f'SPROUT_TOWER_{i}F',f'SproutTower{i}F',j,'tower',10,8,0) for i,j in enumerate([116,166,167],1))
ORDER=[9,10,7,8,5,6,3,4,1,2]
TILES=[0x2d,0x2f,0x3d,0x3f,0x3c,0x2c,0x4d,0x4f,0x5d,0x5f]
FRAMES=[0,1,2,3,4,3,2,1]

def require(value, message):
    if not value: raise ValueError(message)

def schedule(source):
    body=source.split('JohtoTowerAnimationSchedule387A:',1)[1].split('ASSERT @ - JohtoTowerAnimationSchedule387A',1)[0]
    out=[]
    for raw in body.splitlines():
        line=raw.split(';',1)[0].strip()
        if not line: continue
        m=re.fullmatch(r'dw vTileset \+ \$([0-9a-f]+) \* 16, JohtoTowerPillar(\d+)387A \+ (\d+) \* 16',line)
        if m: out.append((int(m[1],16),int(m[2]),int(m[3])))
        else:
            require(line=='dw '+', '.join(['0']*12),'invalid animation timing slots')
            out.extend([None]*6)
    expected=[item for f in FRAMES for item in [(TILES[i-1],i,f) for i in ORDER]+[None]*6]
    require(out==expected,'original pillar schedule mismatch')
    return out

def check(root=ROOT, reference=None, override=None):
    root=Path(root); stage=root/STAGE
    override=override or {}
    def text(p): return override.get(str(p),(root/p).read_text())
    # REF-387B: original $35 slack was 8B; 3*5 + 13 = 28B Town Map growth.
    # Keep the WRAM-only 55B leaf in a separate roomy section, with its far ABI.
    require(re.search(r'^SECTION "Warp Destination Helpers", ROMX, BANK\[\$5C\]\nINCLUDE "engine/overworld/warp_destination.asm"\nASSERT @ - ReconstructDestinationWarpPosition == \$37$',text('main.asm'),re.M),'warp helper relocation/size guard')
    require(re.search(r'^LoadDestinationWarpPosition::\s*\n\s*jpba ReconstructDestinationWarpPosition\s*$',text('home.asm'),re.M),'warp helper far entry')
    require(re.search(r'^jpba: MACRO\s*\n\s*ld b, BANK\(\\1\)\s*\n\s*ld hl, \\1\s*\n\s*jp Bankswitch\s*\nENDM',text('macros/asm_macros.asm'),re.M),'warp helper dynamic bank ABI')
    raw=read_asset(stage/'source_contract.json')
    require(hashlib.sha256(raw).hexdigest()=='b699bac76837dcb8cb4128d4e3543be0ff27f6eda0a02d64dcc74927b8e87e56','frozen tower contract drift')
    c=json.loads(raw)
    for name,digest in c['assets'].items():
        require(hashlib.sha256(read_asset(stage/name)).hexdigest()==digest,'tower resource drift '+name)
    if reference:
        for ed in ['gold','crystal']:
            ref=Path(reference)/ed
            maps,grids,atlases,files,_=extract_crystal_maps(ref,MAPS,ROLES,edition=ed)
            require(json.loads(json.dumps(maps))==c["editions"][ed]["maps"] and json.loads(json.dumps(atlases))==c["editions"][ed]["atlases"],'independent map contract mismatch '+ed)
            for name,b in files.items(): require(read_asset(stage/name)==b,'independent resource mismatch '+name)
            for i in range(1,11): require(read_asset(stage/f'pillar{i}.{ed}.png')==read_asset(ref/f'gfx/tilesets/tower-pillar/{i}.png'),'independent pillar mismatch')
        gold=Path(reference)/'gold'
        anim=(gold/'data/tileset_anims.asm').read_text().split('TilesetTowerAnim:',1)[1].split('UnusedTilesetRocketHouseAnim:',1)[0]
        require(list(map(int,re.findall(r'TowerPillarTilePointer(\d+)',anim)))==ORDER,'Gold animation order drift')
        require(len(re.findall(r'^\s*tileframe ',anim,re.M))==16,'Gold animation timing drift')
    runtime=text(STAGE/'runtime.asm'); pilot=text('engine/johto_pilot_runtime.asm')
    # New Violet door handling lengthens the existing Route31 branch span.
    gate=pilot.split('JohtoPilotGateDoorWarpMatched::',1)[1]
    require(re.search(r'^\s*cp JOHTO_ROUTE_31_LOCAL_ID\n\s*jp z, \.route31$',gate,re.M),
            'Route31 gate long branch required')
    ids=active_ids(text('data/johto_stable_id_slots.asm'))
    require(len(ids)==244 and [ids.get(m[2]) for m in MAPS]==[109,110,111],'tower slots')
    routes=registered_routes(pilot)
    expected=['MAP_REGION_JOHTO,JOHTO_VIOLET_CITY_LOCAL_ID,3,MAP_REGION_JOHTO,JOHTO_SPROUT_TOWER_1F_LOCAL_ID']
    for sym,name,ident,*_ in MAPS:
        m=c['editions']['gold']['maps'][sym]; roles=read_asset(stage/f'{name}.gold_roles.bin'); blocks=read_asset(stage/f'{name}.gold.blk')
        require(len(roles)==320 and len(blocks)==80 and set(roles)<={0,1,4,14},'tower collision roles')
        require(roles==read_asset(stage/f'{name}.crystal_roles.bin'),'edition role drift')
        coll=[tuple(ROLES.index(v.strip()) if v.strip() in ROLES else 255 for v in row.split(',')) for row in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(stage/'tower.gold_collision.asm').read_text(),re.M)]
        # The full atlas includes unrelated roles; the tower map only uses native floor/wall/ladder/carpet.
        grid=bytes(coll[blocks[(y//2)*10+x//2]][(y%2)*2+x%2] for y in range(16) for x in range(20))
        require(grid==roles,'role grid vs original block/collision')
        o=runtime.split(f'Johto{name}RuntimeObjects::',1)[1].split(f'Johto{name}RuntimeRoles::',1)[0]
        rows=[tuple(map(int,r)) for r in re.findall(r'db (\d+), (\d+), (\d+), JOHTO_REGISTERED_WARP_SELECTOR',o)]
        want=[]
        for j,w in enumerate(m['warps']):
            x,y=w['x'],w['y'];target=w['target'];ordinal=3 if target=='VIOLET_CITY' else w['target_ordinal']-1
            want.append((y,x,ordinal));expected.append(f'MAP_REGION_JOHTO,JOHTO_{sym}_LOCAL_ID,{j},MAP_REGION_JOHTO,JOHTO_{target}_LOCAL_ID')
            require(roles[y*20+x]==(14 if target=='VIOLET_CITY' else 4),'warp role')
            require(trace_arrival(pilot,text('data/johto_vertical_gate_runtime_314.asm'),text('constants/johto_fixed_map_ids.asm')+'\n'+text('constants/region_map_constants.asm'),f'JOHTO_{sym}_LOCAL_ID',x,y)==0,'ladder/carpet arrival must stand still')
        require(rows==want,'runtime warp coordinates or ordinal '+name)
        require(f'INCBIN "{STAGE}/{name}.gold.blk"' in runtime and f'INCBIN "{STAGE}/{name}.gold_roles.bin"' in runtime,'runtime geometry binding')
    require(len(routes)==835 and set(r for r in routes if 'SPROUT_TOWER' in r)==set(expected),'tower route inventory')
    require(trace_arrival(pilot,text('data/johto_vertical_gate_runtime_314.asm'),text('constants/johto_fixed_map_ids.asm')+'\n'+text('constants/region_map_constants.asm'),'JOHTO_VIOLET_CITY_LOCAL_ID',23,5)==1,'city door arrival')
    require('db 5, 23, 0, JOHTO_REGISTERED_WARP_SELECTOR' in text('data/johto_pilot_map_headers.asm'),'Violet door object')
    require('cp JOHTO_TOWER\n    jp z, .shore' in text('engine/johto_violet_field_skills.asm'),'Surf denial')
    require('JOHTO_TOWER' not in text('data/bike_riding_tilesets.asm'),'bike denial')
    require('FLYWARP_DATA JOHTO_VIOLET_CITY_WIDTH, 6, 23' in text('engine/johto_escape_374g.asm'),'escape mouth')
    require('callab JohtoTowerAnimate387A' in text('color/vblank.asm'),'missing VBlank dispatch')
    require('ldh [hMovingBGTilesCounter1], a\n.notTower387A' in text('engine/johto_south_roofs_269.asm'),'missing reload reset')
    a=runtime.split('JohtoTowerAnimate387A::',1)[1].split('JohtoTowerAnimationSchedule387A:',1)[0]
    for token in ['cp JOHTO_TOWER\n    ret nz','ld a, [wIsInBattle]\n    and a\n    ret nz','ld a, [H_AUTOBGTRANSFERENABLED]\n    and a\n    ret nz','ldh a, [hMapLoadVRAMSafeFlag]\n    and a\n    ret nz','ld a, [rVBK]\n    and 1\n    ret nz','rept 16\n    ld a, [hli]\n    ld [de], a\n    inc de\n    endr','and $7f\n    ldh [hMovingBGTilesCounter1], a']:
        require(token in a,'animation guard/write/reset '+token)
    require(a.count('ld a, [rLY]\n    cp $90\n    ret c\n    cp $96\n    ret nc\n    ld a, [rSTAT]\n    and 3\n    cp 1\n    ret nz')==2,'animation scanline/mode guard')
    seq=schedule(runtime)
    for i in range(1,11): require(strict_2bpp(Image.open(stage/f'pillar{i}.gold.png'),5)==read_asset(stage/f'pillar{i}.gold.bin'),'pillar 2bpp mismatch')
    require(strict_2bpp(Image.open(stage/'tower.gold_96tiles.png'),96)==read_asset(stage/'tower.gold_96tiles.bin'),'tower atlas encoding')
    return dict(maps=3,roles=960,routes=11,animation_steps=len(seq),tile_writes=sum(v is not None for v in seq))

if __name__=='__main__':
    try: print('PASS_SOURCE_ONLY',check(ROOT,os.environ.get('RPP_MAP_REFERENCE_ROOT')))
    except Exception as e: print('FAIL',e,file=sys.stderr);sys.exit(1)
