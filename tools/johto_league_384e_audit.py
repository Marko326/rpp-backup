#!/usr/bin/env python3
"""Gold-priority league physical map audit. No battle or device claim."""
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
from pathlib import Path
import argparse,json,hashlib,re,os
from johto_warp_field_entry_gate import active_ids, registered_routes
from johto_victory_road_383a_stage import warps
from johto_surf_coverage_audit import read_active_maps
ROOT=Path(__file__).resolve().parents[1]
STAGE=Path('data/johto_league_stage')
CONTRACT_SHA="c37b1ea0956cf79acd490b8170713496dea2974aad1d2d515d72c5c4c37bcf11"
D=((1,1,0),(2,-1,0),(4,0,1),(8,0,-1))
LOBBY='JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID'
def req(v,m):
    if not v: raise ValueError(m)
def masks(g,w,h,allowed):
    return bytes(sum(bit for bit,dx,dy in D if g[y*w+x] in allowed and 0<=x+dx<w and 0<=y+dy<h and g[(y+dy)*w+x+dx] in allowed) for y in range(h) for x in range(w))
def reach(m,w,start):
    seen={start};todo=[start]
    while todo:
        x,y=todo.pop()
        for bit,dx,dy in D:
            p=(x+dx,y+dy)
            if m[y*w+x]&bit and p not in seen: seen.add(p);todo.append(p)
    return seen

def check_arrival_loader(root):
    """Same-tileset transitions must not reuse the source viewport / XY."""
    root=Path(root)
    table=(root/'data/dungeon_tilesets.asm').read_text().split('DungeonTilesets:',1)[1]
    entries=[v.strip() for line in table.splitlines() if line.strip().startswith('db ') for v in line.split(';',1)[0].strip()[3:].split(',')]
    req(entries[-1]=='$FF' and entries.count('$FF')==1,'dungeon tileset sentinel')
    req('JOHTO_ELITE_FOUR_ROOM' in entries[:-1],'league same-tileset destination XY not rebuilt')
    loader=(root/'engine/overworld/tileset_header.asm').read_text().split('LoadTilesetHeader:',1)[1].split('INCLUDE',1)[0]
    loader='\n'.join(line.split(';',1)[0].strip() for line in loader.splitlines() if line.split(';',1)[0].strip())
    req('ld hl, DungeonTilesets\nld de, $1\ncall IsInArray\npop de\npop hl\njr c, .asm_c797' in loader,'league destination loader dispatch')
    req('cp b\njr z, .done\n.asm_c797\nld a, [wDestinationWarpID]\ncp $ff\njr z, .done\ncall LoadDestinationWarpPosition' in loader,'league destination loader or Continue guard')
    return set(entries[:-1])


def audit_arrivals(root,c,reference=None):
    """Resolve actual object ordinal + registered map + destination XY for 26 routes."""
    root=Path(root); stage=root/STAGE; dungeon=check_arrival_loader(root)
    lobby=root/'data/johto_indigo_plateau_stage'; route=root/'data/johto_route23_stage'
    lobby_contract=json.loads((lobby/'REF384A_source_contract.json').read_text())['editions']['gold']['warps']
    route_contract=json.loads((route/'REF383E_source_contract.json').read_text())['editions']['gold']['warps']
    data={'ROUTE_23':('Route23','JOHTO_ROUTE23',route/'route23_runtime.asm','JohtoRoute23Objects383E',route_contract,20),
          'INDIGO_PLATEAU_POKECENTER_1F':('IndigoPlateauPokecenter1F','JOHTO_INDIGO_PLATEAU',lobby/'indigo_plateau_runtime.asm','JohtoIndigoPlateauObjects384B',lobby_contract,18)}
    for m in c['rooms']:
        tile='JOHTO_ELITE_FOUR_ROOM' if m['id']<220 else 'JOHTO_CHAMPIONS_ROOM' if m['id']==220 else 'JOHTO_HALL_OF_FAME'
        data[m['key']]=(m['name'],tile,stage/'runtime.asm','Johto'+m['name']+'384EObjects',m['warps'],10)
    objects={}; routes={}
    for key,(name,tile,path,label,ws,width) in data.items():
        source=path.read_text()
        header={'ROUTE_23':'JohtoRoute23RuntimeHeader383E','INDIGO_PLATEAU_POKECENTER_1F':'JohtoIndigoPlateauRuntimeHeader384B'}.get(key,label.removesuffix('Objects')+'RuntimeHeader')
        header_tile=source.split(header+'::',1)[1].splitlines()[1].split(';',1)[0].strip()[3:].split(',')[0].strip()
        if key=='INDIGO_PLATEAU_POKECENTER_1F':
            req('DEF '+header_tile+' EQU '+tile in source,'league lobby tileset alias')
        else: req(header_tile==tile,'league actual header tileset '+name)
        obj=source.split(label+'::',1)[1]
        lines=[line.split(';',1)[0].strip() for line in obj.splitlines() if line.split(';',1)[0].strip()]
        count=int(lines[1][3:]); rows=[]
        for line in lines[2:2+count]:
            y,x,index,selector=[v.strip() for v in line[3:].split(',')]
            req(selector=='JOHTO_REGISTERED_WARP_SELECTOR','league object selector '+name)
            rows.append((int(x),int(y),int(index)))
        req(len(rows)==len(ws),'league object count '+name)
        req(all(row==(w['x'],w['y'],w['ordinal']-1) for row,w in zip(rows,ws)),'league destination ordinal '+name)
        if reference:
            independent=warps(Path(reference)/'gold'/'maps'/f'{name}.asm')
            req(independent==[{k:w[k] for k in ('x','y','target','ordinal')} for w in ws],'league independent arrival '+name)
        objects[key]=rows
    for row in registered_routes((root/'engine/johto_pilot_runtime.asm').read_text()):
        sr,src,i,dr,dst=row.split(',')
        if sr==dr=='MAP_REGION_JOHTO':routes[(src.removeprefix('JOHTO_').removesuffix('_LOCAL_ID'),int(i))]=dst.removeprefix('JOHTO_').removesuffix('_LOCAL_ID')
    results=[]
    for key,(name,tile,path,label,ws,width) in data.items():
        for i,w in enumerate(ws):
            dst=w['target']
            if dst not in data:continue
            req(routes.get((key,i))==dst,'league runtime target '+name)
            x,y,j=objects[key][i]
            req(0<=j<len(objects[dst]),'league invalid destination index '+name)
            dx,dy,_=objects[dst][j]
            target_tile=data[dst][1]
            req(tile!=target_tile or target_tile in dungeon,'league stale XY '+name)
            target_warp=data[dst][4][j]
            req((dx,dy)==(target_warp['x'],target_warp['y']) and target_warp['target']==key and target_warp['ordinal']==i+1,'league nonreciprocal landing '+name)
            results.append((key,i+1,(x,y),dst,j+1,(dx,dy)))
    req(len(results)==26,'league full arrival count')
    return results


def audit(root=ROOT,reference=None):
    root=Path(root);stage=root/STAGE;raw=read_asset(stage/'source_contract.json')
    req(hashlib.sha256(raw).hexdigest()==CONTRACT_SHA,'league contract drift'); c=json.loads(raw)
    for name,digest in c['assets'].items():req(hashlib.sha256(read_asset(stage/name)).hexdigest()==digest,'league resource drift '+name)
    roster=active_ids((root/'data/johto_stable_id_slots.asm').read_text());req(len(roster)==244,'league active count')
    runtime=(stage/'runtime.asm').read_text();pilot=(root/'engine/johto_pilot_runtime.asm').read_text();routes=registered_routes(pilot);req(len(routes)==len(set(routes))==835,'league Warp count or duplicate')
    names={m['key']:m for m in c['rooms']};expected={f'MAP_REGION_JOHTO,{LOBBY},3,MAP_REGION_JOHTO,JOHTO_WILLS_ROOM_LOCAL_ID'}
    symbols=set()
    for m in c['rooms']:
        n=m['name'];key=m['key'];symbol='JOHTO_'+key+'_LOCAL_ID';symbols.add(symbol);h=m['height']*2
        req(roster[m['id']]==m['slot'],'league slot '+n)
        for ed in ('gold','crystal'):
            b=read_asset(stage/f'{n}.{ed}.runtime.blk');o=read_asset(stage/f'{n}.{ed}.original.blk')
            req(len(b)==len(o)==5*m['height'],'league blocks '+n)
            want=bytearray(o)
            if m['id']<220:want[7]=0x16
            elif m['id']==220:want[2]=0x0b
            req(b==want,'frozen 384E open-door preview drift '+n)
            rows=[tuple(v.strip() for v in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(stage/f"{m['tileset']}.{ed}_collision.asm").read_text(),re.M)]
            g=bytes(c['roles'].index(rows[b[y//2*5+x//2]][y%2*2+x%2]) for y in range(h) for x in range(10));req(g==read_asset(stage/f'{n}.{ed}.roles.bin'),'league role grid '+n)
            mask=read_asset(stage/f'{n}.{ed}.masks.bin');req(mask==masks(g,10,h,{1,2,3}),'league movement mask '+n)
            ws=m['warps'] if ed=='gold' else m['crystal_warps'];seen=reach(mask,10,(ws[0]['x'],ws[0]['y']));req(all((v['x'],v['y']) in seen for v in ws),'league disconnected exit '+n)
            if ed=='gold':
                meta=read_asset(stage/f"{m['tileset']}.gold_metatiles.bin");req(max(v for k in set(b)|{0} for v in meta[k*16:k*16+16])<96,'league graphics window '+n)
                req(len(seen)==m['reachable'],'league reachability '+n)
            if reference:
                p=Path(reference)/ed
                req(o==read_asset(p/'maps'/f'{n}.blk') and ws==warps(p/'maps'/f'{n}.asm'),'independent original layout/warp '+n)
                req(read_asset(stage/f"{m['tileset']}.{ed}_collision.asm")==read_asset(p/'data/tilesets'/f"{m['tileset']}_collision.asm"),'independent collision '+n)
        label='Johto'+n+'384E';obj=runtime.split(label+'Objects::',1)[1].split('    db 0, 0',1)[0]
        expected_rows=[f"db {v['y']}, {v['x']}, {v['ordinal']-1}, JOHTO_REGISTERED_WARP_SELECTOR" for v in m['warps']]
        req([a.strip() for a in obj.splitlines() if a.strip()][2:]==expected_rows,'league object ordinal '+n)
        for i,v in enumerate(m['warps']):
            dest=v['target'];target='JOHTO_'+dest+'_LOCAL_ID';expected.add(f'MAP_REGION_JOHTO,{symbol},{i},MAP_REGION_JOHTO,{target}')
            if dest in names:
                other=names[dest]['warps'][v['ordinal']-1];req(other['target']==key and other['ordinal']==i+1,'league nonreciprocal ordinal '+n)
            else:req(dest=='INDIGO_PLATEAU_POKECENTER_1F' and v['ordinal']==4,'lobby return ordinal')
        req(f'johto_map_profile 0, 45,' in pilot and f'; slot{m["slot"]} {n}' in pilot,'league profile '+n)
        req(f'dw {label}RuntimeHeader' in (root/'data/johto_header_descriptors.asm').read_text(),'league header '+n)
    actual={v for v in routes if symbols.intersection(v.split(','))};req(actual==expected,'league registered route mismatch')
    req(f'MAP_REGION_JOHTO,{LOBBY},2,MAP_REGION_JOHTO,JOHTO_POKECENTER_2F_LOCAL_ID' in routes,'lobby second floor missing')
    g=bytearray(read_asset(root/'data/johto_indigo_plateau_stage/IndigoPlateauPokecenter1F.gold_roles.bin'));g[3*18+14]=1;mask=read_asset(stage/'Lobby.live_masks.bin');req(mask==masks(g,18,14,{1,5}) and (14,3) in reach(mask,18,(5,13)) and mask[13*18]==0,'lobby stair policy')
    req([v['map'] for v in read_active_maps(root)[95:101]]==[m['name'] for m in c['rooms']],'league source registration')
    req('BANK[$59]' in (root/'main.asm').read_text(),'league bank registration')
    audit_arrivals(root,c,reference)
    return c
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--reference-root',default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));a=p.parse_args();c=audit(a.root,a.reference_root);print('PASS: 6 league physical rooms, 26 checked arrivals including Route23; frozen 384E preview and native Warp geometry; live shutter policy checked by entry audit')
