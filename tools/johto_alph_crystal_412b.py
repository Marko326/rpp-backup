#!/usr/bin/env python3
"""REF-412B: linked hidden-room headers, closed routes, native atlas and role ABI.
Source-level tests only; no ROM execution or RGBDS build.
"""
from __future__ import annotations
try:
    from tools.johto_png_assets import read_asset
except ImportError:
    from johto_png_assets import read_asset
import json, os, re
from pathlib import Path
from johto_alph_crystal_412a import ROOT, OUT, audit as audit_preflight
from johto_alph_crystal_409e import STAGE, require
from johto_warp_field_entry_gate import active_ids, registered_routes, warp_objects

RUN=Path('data/johto_alph_crystal_runtime')
NAMES=('ItemRoom','KabutoWordRoom','OmanyteWordRoom','AerodactylWordRoom','HoOhWordRoom')
FAMILIES=('Kabuto','Omanyte','Aerodactyl','HoOh')
DIRS={'PLAYER_DIR_RIGHT':1,'PLAYER_DIR_LEFT':2,'PLAYER_DIR_DOWN':4,'PLAYER_DIR_UP':8}

def symbol(m):return 'JOHTO_'+m['symbol']+'_LOCAL_ID'
def label(i):return 'JohtoRuinsOfAlph'+FAMILIES[i//2]+('WordRoom' if i%2 else 'ItemRoom')+'Runtime'
def tileset(n):return 'JOHTO_ALPH_'+re.sub(r'(?<!^)(?=[A-Z])','_',n).upper()

def parse_land(root, maps, test=False):
    """Interpret the actual small LR35902 movement routine, not a copied model.
    Unsupported instructions fail closed. This is not the whole game CPU.
    """
    p=root/RUN/'bank6c.asm'; code=p.read_text().split('JohtoAlphHiddenGrid412B:',1)[1]
    code='JohtoAlphHiddenGrid412B:\n'+code.split('; REF-412C: closed unsolved',1)[0]+'\nJohtoAlphPuzzleLand412C::\n'+code.split('JohtoAlphPuzzleLand412C::',1)[1]
    ins=[]; labels={}; scope=''
    for raw in code.splitlines():
        line=raw.split(';',1)[0].strip()
        if not line:continue
        if line.startswith('.') and ' ' not in line:
            labels[scope+line.rstrip(':')]=len(ins);continue
        if line.endswith(':'):
            scope=line.rstrip(':');labels[scope]=len(ins);continue
        ins.append((scope,line))
    vals={**DIRS,**{symbol(m):m['proposed_id'] for m in maps}}
    mem={}; addr=0x4000
    for n in NAMES:
        b=read_asset(root/RUN/f'{n}.roles.bin');vals[f'JohtoAlph{n}Roles412B']=addr
        mem.update({addr+i:v for i,v in enumerate(b)});addr+=len(b)
    b=read_asset(root/RUN/('open_unsolved.roles.bin' if test else 'closed_unsolved.roles.bin'));vals['JohtoAlphPuzzleRoles412C']=addr;mem.update({addr+i:v for i,v in enumerate(b)})
    def execute(mid,x,y,direction,entry='JohtoAlphHiddenLand412B',warp=0,destination=0):
        r=dict.fromkeys('abcdehl',0); z=c=False; stack=[];pc=labels[entry]
        variables={'wCurLocalMapID':mid,'wXCoord':x,'wYCoord':y,'wPlayerDirection':direction,'wWarpedFromWhichWarp':warp,'wDestinationWarpID':destination}
        def get(v):
            if v in r:return r[v]
            if v in ('hl','de'):return r[v[0]]*256+r[v[1]]
            if v=='[hl]':return mem[get('hl')]
            if v.startswith('['):return variables[v[1:-1]]
            if v in vals:return vals[v]
            return int(v.replace('$','0x'),0)
        def setreg(k,v):
            if k in ('hl','de'):r[k[0]]=(v>>8)&255;r[k[1]]=v&255
            else:r[k]=v&255
        def cond(k):return {'z':z,'nz':not z,'c':c,'nc':not c}[k]
        for _ in range(500):
            sc,stmt=ins[pc];pc+=1;op,*tail=stmt.split(' ',1);args=[v.strip() for v in tail[0].split(',')] if tail else []
            if op=='ld':setreg(args[0],get(args[1]))
            elif op=='cp':v=get(args[0]);z=r['a']==v;c=r['a']<v
            elif op=='sub':v=get(args[0]);c=r['a']<v;r['a']=(r['a']-v)&255;z=r['a']==0
            elif op=='and':r['a']&=get(args[0]);z=r['a']==0;c=False
            elif op=='scf':c=True
            elif op in ('inc','dec'):
                setreg(args[0],get(args[0])+(1 if op=='inc' else -1));z=get(args[0])==0
            elif op=='add' and args[0]=='hl':
                v=get('hl')+get(args[1]);c=v>65535;setreg('hl',v)
            elif op=='jr':
                if len(args)==1 or cond(args[0]):
                    target=args[-1];pc=labels[sc+target if target.startswith('.') else target]
            elif op=='call':stack.append(pc);pc=labels[args[0]]
            elif op=='ret':
                if not args or cond(args[0]):
                    if not stack:return r['e']
                    pc=stack.pop()
            else:raise AssertionError('unsupported movement instruction '+stmt)
        raise AssertionError('movement routine did not return')
    return execute

def audit(root=ROOT,reference=None):
    root=Path(root);c=audit_preflight(root,reference);maps=c['proposed_maps_detail']
    read=lambda p:(root/p).read_text(); banks={b:read(RUN/f'bank{b}.asm') for b in ('6c','6d')};asm='\n'.join(banks.values())
    slot=active_ids(read('data/johto_stable_id_slots.asm'));fixed=read('constants/johto_fixed_map_ids.asm');pilot=read('engine/johto_pilot_runtime.asm');routes=registered_routes(pilot)
    require(set(slot)==set(range(244)) and set(slot.values())==set(range(244)) and all(slot[i]==i for i in range(232,240)),'stable ID roster')
    expected={f"MAP_REGION_JOHTO,JOHTO_{a['from']}_LOCAL_ID,{a['source_index']},MAP_REGION_JOHTO,JOHTO_{a['target']}_LOCAL_ID" for a in c['routes'] if a['trigger_policy']!='ARRIVAL_ONLY'}
    require(len(routes)==len(set(routes))==835 and {row for row in routes if any(symbol(m) in row.split(',') for m in maps)}==expected,'hidden route set')
    hdesc=read('data/johto_header_descriptors.asm');rdesc=read('data/johto_pilot_runtime_assets.asm');sdesc=read('data/johto_pilot_source_resources.asm');main=read('main.asm');tiles=read('data/tileset_headers.asm');pal=read('color/loadpalettes.asm')
    for b in ('6c','6d'):
        require(f'BANK[${b.upper()}]\nINCLUDE "{RUN}/bank{b}.asm"' in main,'bank include '+b)
    for n in NAMES:
        for ext in ('blk','compact.bin','metatiles.bin','palette.asm','roles.bin'):
            require(read_asset(root/RUN/f'{n}.{ext}')==read_asset(root/STAGE/'candidate'/f'{n}.{ext}'),'runtime asset differs from verified original compaction '+n+'.'+ext)
        require(f'tileset JohtoAlph{n}Meta412B, JohtoAlph{n}GFX412B, JohtoDarkCave_Coll, $FF,$FF,$FF,$FF, INDOOR' in tiles,'tileset header '+n)
        require(f'dw JohtoAlph{n}Palette412B\n' in pal and f'ASSERT BANK(JohtoAlph{n}Palette412B) == BANK(JohtoSilverHousePalette385C)' in main,'palette pointer bank '+n)
        require(f'dw JohtoHouseWarpTileIDs ; {tileset(n)}' in read('data/warp_tile_ids.asm'),'generic tile Warp must remain disabled '+n)
    for i,m in enumerate(maps):
        s=symbol(m);l=label(i);t=tileset(m['layout']);w,h=m['width_blocks'],m['height_blocks'];bank='6c' if m['layout'] in NAMES[:2] else '6d';body=banks[bank]
        require(f'DEF {s} EQU {232+i}\n' in fixed,'stable symbol '+s)
        require(f'dw {l}Header\n    db BANK({l}Header)' in hdesc,'header registration '+s)
        require(f'db {s}, {t}, {w}, {h}\n    dw {l}Blocks\n    db BANK({l}Blocks)' in rdesc,'runtime descriptor '+s)
        require(f'db MAP_REGION_JOHTO, {s}, {h}, {w}\n    dw {l}Blocks\n    db BANK({l}Blocks)' in sdesc,'source descriptor '+s)
        require(f'{l}Header::\n    db {t}\n    db {h}, {w}\n    dw {l}Blocks\n    dw JohtoAlphHiddenText{bank.upper()}412B\n    dw JohtoAlphHiddenScript{bank.upper()}412B\n    db 0\n    dw {l}Objects' in body,'native header ABI '+s)
        expected_obj=[(a['x'],a['y'],5 if a['trigger_policy']=='DOWN_ONLY' else a['target_index']) for a in c['routes'] if a['from']==m['symbol']]
        require(warp_objects(body,l+'Objects')==expected_obj,'object ordinals '+s)
        require(f'johto_map_profile 0, 8, MUSIC_DUNGEON2, 0 ; slot{232+i} {m["symbol"]}' in pilot,'map profile '+s)
        sign_target = '.johtoAlphWord413G' if s.endswith('_WORD_ROOM_LOCAL_ID') else '.johtoAlphItem413G'
        require(f'cp {s}\n    jp z, {sign_target}' in read('engine/overworld/map_name_sign.asm'),'sign dispatch '+s)
    require('callab JohtoCenterOrAlphLand413' in read('engine/johto_land_collision_gateway_272.asm') and 'callab JohtoAlphHiddenLand412B' in read('data/johto_pokecenter_2f_stage/runtime.asm'),'collision gateway missing')
    require('cp JOHTO_ALPH_ITEM_ROOM\n    jr nc, .afterSea376D' in read('color/vblank.asm'),'animation isolation missing')
    cpu=parse_land(root,maps);cases=0
    for m in maps:
        w,h=m['width_blocks']*2,m['height_blocks']*2;grid=read_asset(root/RUN/f'{m["layout"]}.roles.bin');require(len(grid)==w*h and set(grid)<=set(range(4)),'role ABI')
        for y in range(h):
            for x in range(w):
                for d,dx,dy in [(1,1,0),(2,-1,0),(4,0,1),(8,0,-1)]:
                    nx,ny=x+dx,y+dy;expected=0 if 0<=nx<w and 0<=ny<h and grid[ny*w+nx] in (0,2,3) else 1
                    require(cpu(m['proposed_id'],x,y,d)==expected,f'collision mismatch {m["symbol"]} ({x},{y}) {d}')
                    cases+=1
        for x,y,d in ((255,0,1),(0,255,4),(w,0,2),(0,h,8),(0,0,0)):
            require(cpu(m['proposed_id'],x,y,d)==1,'invalid coordinate/direction accepted');cases+=1
    for test in (False,True):
        cpu=parse_land(root,maps,test);grid=read_asset(root/RUN/('open_unsolved.roles.bin' if test else 'closed_unsolved.roles.bin'))
        for y in range(10):
            for x in range(8):
                for d,dx,dy in [(1,1,0),(2,-1,0),(4,0,1),(8,0,-1)]:
                    nx,ny=x+dx,y+dy;expected=1
                    if 0<=nx<8 and 0<=ny<10:
                        role=grid[ny*8+nx];expected=0 if role in (0,3) or role==4 and d==8 else 1
                    require(cpu(109,x,y,d,'JohtoAlphPuzzleLand412C')==expected,'puzzle role mismatch');cases+=1
    return {'status':'PASS_STATIC_ONLY','registered_maps':244,'directional_routes':835,'new_hidden_rooms':8,'active_hidden_room_routes':24,'movement_cases':cases,'rom_built':False}

if __name__=='__main__':print(json.dumps(audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT')),ensure_ascii=False,indent=2))
