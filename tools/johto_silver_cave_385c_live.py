#!/usr/bin/env python3
"""Audit live Silver Cave headers, object ordinal pairs, terrain and skill dispatch (static)."""
import json, os, re
from pathlib import Path
from collections import deque
from johto_silver_cave_385a_stage import audit, ROOT, STAGE, MAPS, EXPECTED_WARPS, require
from johto_silver_cave_385b_geometry import audit as geometry, DIRECTIONS
from johto_warp_field_entry_gate import warp_objects

def check(root=ROOT, reference=None):
    root=Path(root); c=audit(root,reference); g=geometry(root,reference); maps=c['editions']['gold']['maps']; p=root/STAGE
    asm=(p/'silver_cave_runtime.asm').read_text()+'\n'+(p/'silver_cave_caves.asm').read_text()
    header=(root/'data/johto_header_descriptors.asm').read_text(); source=(root/'data/johto_pilot_source_resources.asm').read_text(); runtime=(root/'data/johto_pilot_runtime_assets.asm').read_text()
    objects={}; roles={}; masks={}
    for key,name,ident,_,bw,bh,border in MAPS:
        label='Johto'+name+'385B'; m=maps[key]
        require(header.count('dw '+label+'Header\n')==1,'missing header '+name)
        require(source.count('dw '+label+'Blocks\n')==1 and runtime.count('dw '+label+'Blocks\n')==1,'descriptor mismatch '+name)
        require(f'{label}Blocks:: INCBIN "{STAGE}/{name}.gold.blk"' in asm,'wrong live blocks '+name)
        h=asm.split(label+'Header::\n')[1].split('ASSERT @',1)[0]
        require(f'db {bh}, {bw}\n' in h and 'dw '+label+'Objects' in h,'header dimensions '+name)
        body=asm.split(label+'Objects::\n')[1].split(label+'Roles::',1)[0]
        expected=[f'db ${border:02x}',f'db {len(m["warps"])}']+[f'db {y}, {x}, {n-1}, JOHTO_REGISTERED_WARP_SELECTOR' for x,y,_,n in EXPECTED_WARPS[key]]+['db 0, 0']
        require([l.strip() for l in body.splitlines() if l.strip()]==expected,'object Warp mismatch '+name)
        objects[key]=EXPECTED_WARPS[key]; roles[key]=(p/f'{name}.gold_roles.bin').read_bytes()
        masks[key]=[(p/f'{name}.385b_{t}.bin').read_bytes() for t in ('land','surf','waterfall')]
        for labelpart,filename in [('Roles',f'{name}.gold_roles.bin'),('Land',f'{name}.385b_land.bin'),('Water',f'{name}.385b_surf.bin')]:
            require(f'{label}{labelpart}:: INCBIN "{STAGE}/{filename}"' in asm,'movement data mismatch '+name)
    # Exact destination ordinal and DOWN vs stationary policy; validate actual target floor.
    arrivals=[]
    for key,ws in objects.items():
        for x,y,dest,n in ws:
            if dest not in objects: continue
            tx,ty,back,_=objects[dest][n-1]; w=maps[dest]['size'][0]*2; role=c['role_encoding'][roles[dest][ty*w+tx]]
            require(back==key,'bad reciprocal arrival '+key)
            require(role in ('DOOR','CAVE','WARP_CARPET_DOWN'),'unsupported arrival role '+dest)
            if role in ('DOOR','CAVE'):
                require(masks[dest][0][ty*w+tx]&4 and c['role_encoding'][roles[dest][(ty+1)*w+tx]] in ('FLOOR','HOP_DOWN'),'unsafe automatic south step '+dest)
            arrivals.append((key,x,y,dest,tx,ty))
    require(len(arrivals)==16,'family internal arrival count')
    gate=(root/'data/johto_route26_stage/route26_runtime.asm').read_text()
    require('db 7, 1, 1, JOHTO_REGISTERED_WARP_SELECTOR' in gate and 'db 7, 2, 1, JOHTO_REGISTERED_WARP_SELECTOR' in gate,'gate west lane target ordinal')
    # Terrain graph with legal Surf and Waterfall, no cut needed for main route.
    def reachable(key,start):
        w,h=(v*2 for v in maps[key]['size']); land,surf,falls=masks[key]; q=deque([start]); seen={start}; hops={(x,y,d):(tx,ty) for x,y,d,tx,ty in g[key]['hops']}
        while q:
            x,y=q.popleft();i=y*w+x
            for bit,dx,dy,_ in DIRECTIONS:
                t=hops.get((x,y,bit))
                if t is None and (land[i]|surf[i]|falls[i])&bit:t=(x+dx,y+dy)
                if t is not None and 0<=t[0]<w and 0<=t[1]<h and t not in seen:seen.add(t);q.append(t)
        return seen
    # The item map has two *disconnected* pockets; the house is approached
    # via Silver Cave Outside's upper seam, not directly from the gate.
    for key,ws in objects.items():
        if key in ('ROUTE_28','SILVER_CAVE_ITEM_ROOMS'): continue
        valid=[(x,y) for x,y,dest,n in ws if dest!='POKECENTER_2F']
        for xy in valid:
            require(all(t in reachable(key,xy) for t in valid),'no skill-enabled route between mouths '+key+' '+str(xy))
    require((7,15) not in reachable('SILVER_CAVE_ITEM_ROOMS',(13,3)),'item pockets incorrectly joined')
    outdoor=('ROUTE_28','SILVER_CAVE_OUTSIDE')
    cutpart=asm.split('JohtoSilverCutSteps385C:\n')[1].split('db $ff')[0]
    cutsteps={(int(x),int(y),int(d)) for y,x,d,by,bx,block in re.findall(r'db (\d+), (\d+), (\d+), (\d+), (\d+), (\d+)',cutpart)}
    require(len(cutsteps)==10,'cut direction table')
    seen={('ROUTE_28',33,6)}; q=deque(seen)
    while q:
        k,x,y=q.popleft();w,h=(v*2 for v in maps[k]['size']);i=y*w+x;land,surf,falls=masks[k]
        hops={(x,y,d):(tx,ty) for x,y,d,tx,ty in g[k]['hops']}
        for bit,dx,dy,_ in DIRECTIONS:
            t=hops.get((x,y,bit))
            if t is None and ((land[i]|surf[i]|falls[i])&bit or (k==outdoor[1] and (x,y,bit) in cutsteps)):t=(x+dx,y+dy)
            if t is None: continue
            tx,ty=t;dest=k
            if tx==-1 and k==outdoor[0]:dest=outdoor[1];tx=39;ty+=18
            elif tx==40 and k==outdoor[1]:dest=outdoor[0];tx=0;ty-=18
            dw,dh=(v*2 for v in maps[dest]['size']);v=(dest,tx,ty)
            if 0<=tx<dw and 0<=ty<dh and v not in seen:seen.add(v);q.append(v)
    require(all((k,x,y) in seen for k in outdoor for x,y,_,_ in objects[k]),'outdoor route/house not reachable')
    require((masks['SILVER_CAVE_OUTSIDE'][0][12*40+18]&8)!=0,'outside escape return cannot re-enter')
    require((masks['SILVER_CAVE_POKECENTER_1F'][0][7*10+1]&2)==0,'center stair unlocked')
    for path,needle in [('engine/johto_land_collision_gateway.asm','callab JohtoSilver385BLand'),('engine/johto_violet_field_skills.asm','callab JohtoSilver385BWaterAhead'),('engine/johto_violet_field_skills.asm','JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID, 23, 34, $60'),('data/johto_route27_stage/route27_dispatch.asm','callab JohtoSilver385BStep'),('data/johto_mount_mortar_stage/mount_mortar_1f_outside_runtime.asm','callab JohtoSilverWaterfallTarget385C'),('data/johto_mount_mortar_stage/mount_mortar_1f_outside_runtime.asm','callab JohtoSilverWaterfallCurrent385C'),('engine/johto_dark_cave_stage2.asm','cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID'),('engine/johto_escape.asm','.silverData385C\n    FLYWARP_DATA 20, 12, 18'),('engine/johto_escape.asm','.victoryData383C\n    FLYWARP_DATA 10, 6, 7'),('color/loadpalettes.asm','call FarCopyData2'),('data/dungeon_tilesets.asm','JOHTO_SILVER_CAVE_NITE')]:
        require(needle in (root/path).read_text(),'missing live hook '+path)
    return {'maps':8,'family_arrivals':len(arrivals),'registered_routes':19,'direct_connections':2,'hops':sum(len(v['hops']) for v in g.values())}

if __name__=='__main__':
    print('PASS:',check(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')))
