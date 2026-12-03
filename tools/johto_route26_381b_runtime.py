#!/usr/bin/env python3
"""REF-381B linked Crystal Route26 family runtime-format audit.

The source audit is independent of this stage. No ROM linking or device test.
"""
from __future__ import annotations
import argparse
import re
from pathlib import Path
from PIL import Image
from johto_route26_381a_stage import audit as audit_source, STAGE, OLD_STAGE, require
from johto_route27_380a_stage import strict_2bpp, sha

ROOT=Path(__file__).resolve().parents[1]
RUNTIME=STAGE/'REF381B_runtime.asm'
ROLES=STAGE/'REF381B_roles.asm'
POLICY=STAGE/'REF381C_policy.asm'
CONNECTIONS=STAGE/'REF381D_connections.asm'
ABI=STAGE/'REF381D_abi.asm'
PROFILES=(('ROUTE_26','JohtoRoute26','JOHTO_PILOT','JohtoRoute26Blocks381B'),
          ('ROUTE_26_HEAL_HOUSE','JohtoRoute26HealHouse','JOHTO_ROUTE27_HOUSE','JohtoRoute26HouseBlocks381B'),
          ('DAY_OF_WEEK_SIBLINGS_HOUSE','JohtoRoute26SiblingsHouse','JOHTO_ROUTE27_HOUSE','JohtoRoute26HouseBlocks381B'),
          ('VICTORY_ROAD_GATE','JohtoVictoryRoadGate','JOHTO_PARK_GATE','JohtoVictoryRoadGateBlocks381B'))


def palette(path):
    return [v.strip() for row in re.findall(r'^\s*tilepal 0, ([^\n;]+)',path.read_text(),re.M) for v in row.split(',')]


def instructions(text):
    return [line.partition(';')[0].strip() for line in text.splitlines() if line.partition(';')[0].strip()]


def body(text,label):
    require(text.count(label+'::')==1, f'missing or duplicate label {label}')
    return instructions(re.split(r'^\w+::?',text.split(label+'::',1)[1],maxsplit=1,flags=re.M)[0])


def seam_preview(layouts, roles, direction, offset):
    """Same original-map strip equations as the existing active seam geometry gate.
    Compute candidate full strip, independently enumerate in-bounds neighboring
    blocks within the existing conservative 5-row viewport model. Not live ASM.
    """
    (w,h,blocks),(tw,th,target)=layouts
    src=max(0,-offset-3); dst=max(0,offset+3)
    length=min(h+3-offset,th)-src
    so=tw*src+(tw-3 if direction=='WEST' else 0)
    do=(w+6)*dst+(0 if direction=='WEST' else w+3)
    require(length>0 and so%tw+3<=tw and do%(w+6)+3<=w+6 and
            so+(length-1)*tw+3<=len(target) and
            do+(length-1)*(w+6)+3<=min((w+6)*(h+6),1300),'seam source/WRAM overflow')
    copied={do+r*(w+6)+col:so+r*tw+col for r in range(length) for col in range(3)}
    poses=0; visible=set()
    for y in range(h*2):
        for x in range(w*2):
            if roles[y*w*2+x] not in (0,2,3,4,5,8,9): continue
            # Reuse the live seam gate's viewport convention: buffered block
            # coordinates +1, 5 rows, and the extra column for an odd X.
            for vy in range(y//2+1,y//2+6):
                for vx in range(x//2+1,x//2+6+x%2):
                    if not (0<=vy<h+6 and 0<=vx<w+6): continue
                    if direction=='WEST' and vx<3: tx=tw-3+vx
                    elif direction=='EAST' and vx>=w+3: tx=vx-(w+3)
                    else: continue
                    ty=vy-3-offset
                    if 0<=ty<th and 0<=tx<tw:
                        dest=vy*(w+6)+vx; source=ty*tw+tx
                        require(copied.get(dest)==source,'seam viewport has missing or wrong neighbor block')
                        visible.add(dest)
            poses+=1
    return (so,do,length),len(visible),poses


def audit(root):
    root=Path(root); c=audit_source(root); stage=root/STAGE; old=root/OLD_STAGE
    maps=c['maps']; runtime=(root/RUNTIME).read_text(); roles_asm=(root/ROLES).read_text()
    orig=(stage/'Route26.crystal.blk').read_bytes(); converted=(stage/'Route26.runtime.blk').read_bytes()
    require(converted==bytes(0x91 if v==6 else v for v in orig),'Route26 runtime remap mismatch')
    # Verify metatiles, pixel bytes and palette slots, not merely numeric IDs.
    blocksets={'johto':('johto',old),'house':('johto_route27_house',old),'gate':('johto_park_gate',stage)}
    for key,m in maps.items():
        name,source=blocksets[m['tileset']]; kind=m['tileset']
        src=(source/f'{kind}.crystal_metatiles.bin').read_bytes()
        dst=(root/f'gfx/blocksets/{name}.bst').read_bytes()
        if kind=='johto':
            s=(root/'data/johto_pilot_runtime_assets.asm').read_text().split('JohtoPilotRoute27OriginalLadderBlock380B::',1)[1].split('JohtoPilot_BlockEnd380B::',1)[0]
            ladder=bytes(int(v,16) for v in re.findall(r'\$([0-9a-fA-F]{2})',s))
            require(ladder==src[6*16:7*16],'shared ladder metatile changed')
        raw=(stage/f'{m["name"]}.crystal.blk').read_bytes()
        for v in set(raw)|{m['border']}:
            actual=ladder if kind=='johto' and v==6 else dst[v*16:v*16+16]
            require(actual==src[v*16:v*16+16],f'{key}: metatile mismatch {v}')
        a=strict_2bpp(Image.open(source/f'{kind}.crystal_96tiles.png'),96)
        b=strict_2bpp(Image.open(root/f'gfx/tilesets/{name}.png'),96)
        pa,pb=palette(source/f'{kind}.crystal_palette_map.asm'),palette(root/f'color/tilesets/{name}.asm')
        require(len(pa)==len(pb)==96,f'{key}: palette window')
        for t in m['used_tiles']:
            require(a[t*16:t*16+16]==b[t*16:t*16+16] and pa[t]==pb[t],f'{key}: tile/palette mismatch {t}')
    # Reuse only after checking both shared house assets are byte-identical.
    for ext in ('blk','roles.bin'):
        sep='.' if ext=='blk' else '_'
        require((stage/f'Route26HealHouse.crystal{sep}{ext}').read_bytes()==
                (stage/f'DayOfWeekSiblingsHouse.crystal{sep}{ext}').read_bytes(),'house shared resource mismatch')
    for key,pre,tileset,blk in PROFILES:
        m=maps[key]; w,h=m['size']; label=pre+'RuntimeHeader381B'; objects=pre+'RuntimeObjects381B'
        require(body(runtime,label)==[f'db {tileset}',f'db {h}, {w}',f'dw {blk}',
            'dw JohtoRoute26FamilyTextPointers381B','dw JohtoRoute26FamilyScript381B','db 0',f'dw {objects}',
            f'ASSERT @ - {label} == 12',f'ASSERT BANK({label}) == BANK({blk})'],f'{key}: header or closed connection mismatch')
        expected=[f'db ${m["border"]:02x}',f'db {len(m["warps"])}']+[f'db {v["y"]}, {v["x"]}, {v["target_ordinal"]-1}, JOHTO_REGISTERED_WARP_SELECTOR' for v in m['warps']]+['db 0','db 0']
        require(body(runtime,objects)==expected,f'{key}: object Warp ordinal or event mismatch')
    assets=[(runtime,'JohtoRoute26Blocks381B','Route26.runtime.blk',540),
            (runtime,'JohtoRoute26HouseBlocks381B','Route26HealHouse.crystal.blk',16),
            (runtime,'JohtoVictoryRoadGateBlocks381B','VictoryRoadGate.crystal.blk',90),
            (roles_asm,'JohtoRoute26Roles381B','Route26.crystal_roles.bin',2160),
            (roles_asm,'JohtoRoute26HouseRoles381B','Route26HealHouse.crystal_roles.bin',64),
            (roles_asm,'JohtoVictoryRoadGateRoles381B','VictoryRoadGate.crystal_roles.bin',360)]
    for text,label,file,size in assets:
        require(re.search(rf'^{label}::\s*(?:\n\s*)?INCBIN "{STAGE}/{re.escape(file)}"\nASSERT @ - {label} == {size}$',text,re.M) is not None and (stage/file).stat().st_size==size,f'{label}: asset ABI')
    # Verify the local raw lookup control flow, bounds and register preservation.
    lookup=body(roles_asm,'JohtoRoute26FamilyRoleAt381B')
    require(lookup==instructions('''push de
push hl
cp 0
jr z, .route
cp 1
jr z, .house
cp 2
jr z, .house
cp 3
jr nz, .wall
ld a, b
cp 18
jr nc, .wall
ld de, 20
ld hl, JohtoVictoryRoadGateRoles381B
jr .index
.route
ld a, b
cp 108
jr nc, .wall
ld de, 20
ld hl, JohtoRoute26Roles381B
jr .index
.house
ld a, b
cp 8
jr nc, .wall
ld de, 8
ld hl, JohtoRoute26HouseRoles381B
.index
ld a, c
cp e
jr nc, .wall
ld a, b
and a
jr z, .column
.row
add hl, de
dec a
jr nz, .row
.column
ld d, 0
ld e, c
add hl, de
ld a, [hl]
jr .done
.wall
ld a, ROUTE27_ROLE_WALL
.done
pop hl
pop de
ret'''),'role lookup control flow/bounds')
    grid=(stage/'Route26.crystal_roles.bin').read_bytes(); names=c['role_encoding']; hops=[]
    for y in range(108):
        for x in range(20):
            name=names[grid[y*20+x]]
            if name not in ('HOP_DOWN','HOP_DOWN_LEFT'): continue
            for dx,dy,d in [(0,1,'DOWN')]+([(-1,0,'LEFT')] if name=='HOP_DOWN_LEFT' else []):
                def at(a,b):
                    require(0<=a<20 and 0<=b<108,'hop outside map'); return names[grid[b*20+a]]
                require(at(x+dx,y+dy)=='WALL' and at(x+dx*2,y+dy*2) in ('FLOOR','TALL_GRASS','HOP_DOWN','HOP_DOWN_LEFT','LADDER'),'hop landing unsafe')
                hops.append(f'db {x}, {y}, PLAYER_DIR_{d}')
    require(body(roles_asm,'JohtoRoute26Hops381B')==hops+['db $ff'],'ledge table mismatch')
    gate=maps['VICTORY_ROAD_GATE']; closed=[f'db {v["y"]}, {v["x"]}' for v in gate['warps'] if v['target'] not in maps and v['target'] not in ('VICTORY_ROAD','ROUTE_28')]
    require(body(roles_asm,'JohtoRoute26GateClosedExits381B')==closed+['db $ff'],'external gate exit closure mismatch')
    require(body(roles_asm,'JohtoRoute26GateExternalExit381B')==instructions('''push hl
ld hl, JohtoRoute26GateClosedExits381B
.loop
ld a, [hli]
cp $ff
jr z, .open
cp b
ld a, [hli]
jr nz, .loop
cp c
jr nz, .loop
scf
pop hl
ret
.open
and a
pop hl
ret'''),'gate closure helper control flow')
    require('DEF ROUTE26_ROLE_COUNTER EQU 20' in roles_asm and names[20]=='COUNTER','role encoding')
    main=(root/'main.asm').read_text()
    policy=(root/POLICY).read_text()
    section='SECTION "Johto Crystal Route26 family 381B", ROMX, BANK[$55]\nJohtoRoute26FamilyStart381B::\nINCLUDE "data/johto_route26_stage/REF381B_runtime.asm"\nINCLUDE "data/johto_route26_stage/REF381B_roles.asm"\nINCLUDE "data/johto_route26_stage/REF381C_policy.asm"\nINCLUDE "data/johto_route26_stage/REF381D_abi.asm"\nJohtoRoute26FamilyEnd381B::\nASSERT JohtoRoute26FamilyEnd381B - JohtoRoute26FamilyStart381B <= $1100'
    require(main.count(section)==1,'runtime ROMX section or budget changed')
    # Explicit live ABI/descriptor references; arbitrary candidate calls remain forbidden.
    connections=(root/CONNECTIONS).read_text(); abi=(root/ABI).read_text()
    label_names=set(re.findall(r'^(\w+381[BCD])::?',runtime+'\n'+roles_asm+'\n'+policy+'\n'+connections+'\n'+abi,re.M))
    refs=re.compile(r'\b(?:'+'|'.join(sorted(label_names))+r')\b')
    allowed={'data/johto_header_descriptors.asm': ['db BANK(JohtoRoute26ConnectedHeader381D)', 'db BANK(JohtoRoute26HealHouseRuntimeHeader381B)', 'db BANK(JohtoRoute26SiblingsHouseRuntimeHeader381B)', 'db BANK(JohtoRoute27ConnectedHeader381D)', 'db BANK(JohtoVictoryRoadGateRuntimeHeader381B)', 'dw JohtoRoute26ConnectedHeader381D', 'dw JohtoRoute26HealHouseRuntimeHeader381B', 'dw JohtoRoute26SiblingsHouseRuntimeHeader381B', 'dw JohtoRoute27ConnectedHeader381D', 'dw JohtoVictoryRoadGateRuntimeHeader381B'], 'data/johto_pilot_source_resources.asm': ['db BANK(JohtoRoute26HouseBlocks381B)', 'db BANK(JohtoRoute26OriginalBlocks381D)', 'db BANK(JohtoVictoryRoadGateBlocks381B)', 'dw JohtoRoute26HouseBlocks381B', 'dw JohtoRoute26OriginalBlocks381D', 'dw JohtoVictoryRoadGateBlocks381B'], 'data/johto_pilot_runtime_assets.asm': ['db BANK(JohtoRoute26ConnectionMirror381D)', 'db BANK(JohtoRoute26HouseBlocks381B)', 'db BANK(JohtoVictoryRoadGateBlocks381B)', 'dw JohtoRoute26ConnectionMirror381D', 'dw JohtoRoute26HouseBlocks381B', 'dw JohtoVictoryRoadGateBlocks381B'], 'engine/johto_violet_field_skills.asm': ['callab JohtoRoute26StepFromState381D'], 'data/johto_route27_stage/REF380C_dispatch.asm': ['callab JohtoRoute26StepFromState381D'], 'data/johto_route26_stage/REF381E_live.asm': ['call JohtoRoute26CandidateStandable381C', 'call JohtoRoute26CandidateWarpMode381C', 'call JohtoRoute26FamilyRoleAt381B', 'call JohtoRoute26GateExternalExit381B', 'call JohtoRoute26LoadCoords381D', 'call JohtoRoute26ProfileFromState381D', 'call JohtoRoute26StepFromState381D', 'call JohtoRoute26WarpFromState381D', 'call JohtoRoute26WestSeam381C']}
    for path in root.rglob('*.asm'):
        if path in (root/RUNTIME,root/ROLES,root/POLICY,root/CONNECTIONS,root/ABI) or any(part in ('RPP_PROJECT_CONTEXT','RPP_COMMIT_RESTORE') for part in path.relative_to(root).parts):continue
        for line in instructions(path.read_text()):
            require(not refs.search(line) or line in allowed.get(str(path.relative_to(root)),[]),f'premature runtime reference {path.relative_to(root)}: {line}')
    seam=[c['role_encoding'].index(r['route26_role']) for r in c['seam_rows']]
    require(body(policy,'JohtoRoute26SeamRoles381C')==['db '+', '.join(map(str,seam))],'candidate seam role table mismatch')
    a=(40,9,(old/'Route27.runtime.blk').read_bytes()); b=(10,54,converted)
    east=seam_preview((a,b),(old/'Route27.crystal_roles.bin').read_bytes(),'EAST',-45)
    west=seam_preview((b,a),grid,'WEST',45)
    require(east[0]==(420,43,12) and west[0]==(37,768,9),'seam full preview geometry mismatch')
    # Real engine-format headers are now selected by active descriptors.
    section54=main.split('SECTION "Johto Crystal Route27 family 380B", ROMX, BANK[$54]',1)[1].split('SECTION ',1)[0]
    require('JohtoRoute26ConnectionStart381D::\nINCLUDE "data/johto_route26_stage/REF381D_connections.asm"\nJohtoRoute26ConnectionEnd381D::\nASSERT JohtoRoute26ConnectionEnd381D - JohtoRoute26ConnectionStart381D <= $600' in section54,'connected header bank or budget')
    require(body(connections,'JohtoRoute26ConnectionMirror381D')==['INCBIN "data/johto_route26_stage/Route26.runtime.blk"','ASSERT @ - JohtoRoute26ConnectionMirror381D == 540'],'connection mirror mismatch')
    # derive engine header values from the independently checked strip geometry
    def strip(block, preview, width, offset, west):
        so,do,length=preview[0]
        return ['db JOHTO_RUNTIME_MAP_HANDLE',f'dw {block} + {so}',f'dw wOverworldMap + {do}',
                f'db {length}, {width}, {"$a6" if offset==45 else 90}, {width*2-1 if west else 0}',
                f'dw wOverworldMap + {6+2*width if west else 7+width}']
    shared=['dw JohtoRoute27FamilyTextPointers380B','dw JohtoRoute27FamilyScript380B']
    require(body(connections,'JohtoRoute27ConnectedHeader381D')==['db JOHTO_PILOT','db 9, 40','dw JohtoRoute27Blocks380B',*shared,'db WEST | EAST',
       'db JOHTO_RUNTIME_MAP_HANDLE','dw JohtoRoute27NewBarkMirror380B + 7','dw wOverworldMap + 138','db 9, 10, 0, 19','dw wOverworldMap + 26',
       *strip('JohtoRoute26ConnectionMirror381D',east,10,-45,False),'dw JohtoRoute27RuntimeObjects380B','ASSERT @ - JohtoRoute27ConnectedHeader381D == 34'],'east connected header mismatch')
    require(body(connections,'JohtoRoute26ConnectedHeader381D')==['db JOHTO_PILOT','db 54, 10','dw JohtoRoute26ConnectionMirror381D',*shared,'db WEST',
       *strip('JohtoRoute27Blocks380B',west,40,45,True),'dw JohtoRoute26ConnectedObjects381D','ASSERT @ - JohtoRoute26ConnectedHeader381D == 23'],'west connected header mismatch')
    obj=body(runtime,'JohtoRoute26RuntimeObjects381B')
    require(body(connections,'JohtoRoute26ConnectedObjects381D')[:len(obj)]==obj,'connected Route26 objects mismatch')
    for header,targets in [('JohtoRoute27ConnectedHeader381D',('JohtoRoute27Blocks380B','JohtoRoute27NewBarkMirror380B','JohtoRoute26ConnectionMirror381D')),('JohtoRoute26ConnectedHeader381D',('JohtoRoute27Blocks380B','JohtoRoute26ConnectionMirror381D','JohtoRoute26ConnectedObjects381D','JohtoRoute27FamilyScript380B','JohtoRoute27FamilyTextPointers380B'))]:
        for target in targets:require(f'ASSERT BANK({header}) == BANK({target})' in connections,'connected header same-bank assertion missing')
    require(body(connections,'JohtoRoute26OriginalBlocks381D')==['INCBIN "data/johto_route26_stage/Route26.crystal.blk"','ASSERT @ - JohtoRoute26OriginalBlocks381D == 540'],'raw source mirror mismatch')
    header_rows=[]; source_rows=[]; runtime_rows=[]; warp_rows=[]
    for key,pre,tileset,blk in PROFILES:
        m=maps[key]; w,h=m['size']; ident=f'JOHTO_{key}_LOCAL_ID'
        header='JohtoRoute26ConnectedHeader381D' if key=='ROUTE_26' else pre+'RuntimeHeader381B'
        src='JohtoRoute26OriginalBlocks381D' if key=='ROUTE_26' else blk
        dst='JohtoRoute26ConnectionMirror381D' if key=='ROUTE_26' else blk
        header_rows.extend([f'dw {header}',f'db BANK({header})'])
        source_rows.extend([f'db MAP_REGION_JOHTO, {ident}, {w}, {h}',f'dw {src}',f'db BANK({src})'])
        runtime_rows.extend([f'db {ident}, {tileset}, {w}, {h}',f'dw {dst}',f'db BANK({dst})'])
        for ordinal,warp in enumerate(m['warps']):
            if warp['target'] in maps:
                warp_rows.append(f'db MAP_REGION_JOHTO, {ident}, {ordinal}, MAP_REGION_JOHTO, JOHTO_{warp["target"]}_LOCAL_ID')
    for label,rows,check in [('Header',header_rows,'4 * JOHTO_HEADER_DESCRIPTOR_BYTES'),('Source',source_rows,'4 * JOHTO_PILOT_SOURCE_RECORD_BYTES'),('Runtime',runtime_rows,'4 * JOHTO_PILOT_RUNTIME_RECORD_SIZE'),('Warp',warp_rows,'9 * JOHTO_REGISTERED_WARP_RECORD_BYTES'),('Direct',['db MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID, EAST, MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID','db MAP_REGION_JOHTO, JOHTO_ROUTE_26_LOCAL_ID, WEST, MAP_REGION_JOHTO, JOHTO_ROUTE_27_LOCAL_ID'],'10')]:
        name=f'JohtoRoute26{label}Rows381D'
        require(body(connections,name)==rows+[f'ASSERT @ - {name} == {check}'],f'candidate {label} registry rows mismatch')
    return dict(hops=len(hops),closed=len(closed),east=east,west=west,remapped=converted.count(0x91))


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--root',type=Path,default=ROOT); a=p.parse_args()
    if not __debug__:p.exit(1,'[FAIL] optimized Python not supported\n')
    try: result=audit(a.root)
    except (OSError,ValueError,KeyError,IndexError) as exc:p.exit(1,f'[FAIL] {exc}\n')
    print(f'[PASS] 4 active headers, 15 original Warp records, raw roles, 48 directed hops, 2 closed gate exits; {result}')

if __name__=='__main__':main()
