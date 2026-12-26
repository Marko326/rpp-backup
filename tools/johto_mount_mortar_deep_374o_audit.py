#!/usr/bin/env python3
"""REF-374O Gold Mt Mortar B1F/2F physical maps and 4 reciprocal warps.

Deliberately an offline assertion; not RGBDS linking or phone verification.
"""
from pathlib import Path
from collections import deque,Counter
import hashlib,re,json,argparse
try:
 from .rpp_version import version_at_least
 from .johto_mount_mortar_stage_374k_audit import active_table_contract, ROLE_CODES
 from .johto_gold_tileset_semantics import collision_rows
except ImportError:
 from rpp_version import version_at_least
 from johto_mount_mortar_stage_374k_audit import active_table_contract, ROLE_CODES
 from johto_gold_tileset_semantics import collision_rows
ROOT=Path(__file__).resolve().parents[1]
D='data/johto_mount_mortar_stage/'
NAMES={'2F':'MountMortar2FInside','B1F':'MountMortarB1F'}
B='JOHTO_MOUNT_MORTAR_'
ID=lambda x:B+x+'_LOCAL_ID'
WARPS=[('1F_OUTSIDE',3,'2F_INSIDE'),('2F_INSIDE',0,'1F_OUTSIDE'),
       ('1F_INSIDE',5,'2F_INSIDE'),('2F_INSIDE',1,'1F_INSIDE'),
       ('1F_OUTSIDE',6,'B1F'),('B1F',1,'1F_OUTSIDE'),
       ('1F_INSIDE',4,'B1F'),('B1F',0,'1F_INSIDE')]
HOPS={4:[('PLAYER_DIR_DOWN',0,1)],5:[('PLAYER_DIR_LEFT',-1,0)],
      10:[('PLAYER_DIR_RIGHT',1,0)],11:[('PLAYER_DIR_DOWN',0,1),('PLAYER_DIR_LEFT',-1,0)],
      12:[('PLAYER_DIR_DOWN',0,1),('PLAYER_DIR_RIGHT',1,0)]}

def audit(root=ROOT, overrides=None, gold_root=None):
 root=Path(root);overrides=overrides or {};errors=[]
 def ck(p,m):
  if not p:errors.append(m)
 def raw(p):
  v=overrides.get(p)
  return (root/p).read_bytes() if v is None else (v.encode() if isinstance(v,str) else v)
 def read(p):return raw(p).decode()
 core=read('engine/johto_pilot_runtime.asm');slot=read('data/johto_stable_id_slots.asm')
 runtime=read(D+'mount_mortar_deep_floors_runtime.asm');gold=json.loads(read(D+'REF374O_deep_floors_contract.json'))
 version=read('data/game_version.asm');head=read('data/johto_header_descriptors.asm')
 resources=read('data/johto_pilot_runtime_assets.asm');src=read('data/johto_pilot_source_resources.asm')
 ck(version_at_least(version, 'REF-374O'),'minimum REF-374O required')
 count,issues=active_table_contract(read,74)
 errors.extend(issues)
 row=next(x for x in slot.splitlines() if '; $50-$5f' in x)
 entries=[x.strip() for x in row.partition(';')[0].split('db',1)[1].split(',')]
 ck(len(entries)==16 and entries[11:16]==['70','71','72','73','66'],'stable 91-94 append 70-73, ID95=66 unchanged')
 ck('mount_mortar_deep_floors_runtime.asm' in read('main.asm'),'Gold deep-floor runtime missing from main')
 profiles=core.split('JohtoPilotMapProfiles::',1)[1].split('JohtoPilotMapProfilesEnd::',1)[0]
 rows=[line.split(';',1)[0].strip() for line in profiles.splitlines() if line.split(';',1)[0].strip()]
 # REF-375L corrected all four Mortar landmark IDs from Route42 (32) to 33.
 landmark=33 if version_at_least(version,'REF-375L') else 32
 ck(len(rows)==count and len(rows)>73 and all(rows[i]==f'johto_map_profile 0, {landmark}, MUSIC_DUNGEON2, 0' for i in (72,73)), 'no Fly on 2F or B1F / profile count or landmark')
 # Original Gold data integrity is independent of object/event staging.
 for stage,name in NAMES.items():
  meta=gold[stage];blocks=raw(D+name+'.gold.blk');roles=raw(D+name+'.gold_roles.bin')
  ck(len(blocks)==20*18 and hashlib.sha256(blocks).hexdigest()==meta['blocks_sha256'],name+' Gold blocks')
  ck(len(roles)==40*36 and hashlib.sha256(roles).hexdigest()==meta['roles_sha256'],name+' Gold role grid')
  ck(meta['size_blocks']==[20,18] and meta['size_roles']==[40,36],name+' geometry')
  if gold_root is not None:
   # Compare the independent original bytes, quadrants and warp ordinals;
   # merely agreeing with the project's local JSON hash is insufficient.
   try:
    gold_root=Path(gold_root)
    original=(gold_root/'maps'/f'{name}.blk').read_bytes()
    ck(blocks==original,name+' original Gold blocks')
    table=collision_rows(gold_root,'TILESET_DARK_CAVE')
    expected_roles=bytes(ROLE_CODES[table[original[(y//2)*20+x//2]][(y%2)*2+x%2]] for y in range(36) for x in range(40))
    ck(roles==expected_roles,name+' original Gold quadrant roles')
    source=(gold_root/'maps'/f'{name}.asm').read_text()
    expected_warps=[(int(x),int(y),dst,int(n)) for x,y,dst,n in re.findall(r'^\s*warp_event\s+(\d+),\s*(\d+),\s*([A-Z_0-9]+),\s*(\d+)',source,re.M)]
    ck(expected_warps==[(w['x'],w['y'],w['target'],w['target_ordinal']) for w in meta['warps_original_gold_1_based']],name+' original Gold warp ordinals')
   except (OSError,ValueError,TypeError,KeyError,IndexError) as exc:
    errors.append(name+' Gold source error: '+str(exc))
  for warp in meta['warps_original_gold_1_based']:
   x,y=warp['x'],warp['y'];expected=6 if stage=='2F' and (x,y)==(17,33) else 8
   ck(roles[y*40+x]==expected,name+f' warp role {x},{y}')
  tag='2F' if stage=='2F' else 'B1F'
  ck(f'JohtoMtMortar{tag}RuntimeHeader374O' in head and f'JohtoMtMortar{tag}RuntimeDescriptor374O' in resources and f'JohtoMtMortar{tag}SourceGoldBlocks374O' in src,name+' missing source/Header/bank registration')
  ck(f'JohtoMtMortar{tag}RuntimeHeader374O::' in runtime and 'db 18, 20' in runtime,name+' header wrong')
  ck(f'JohtoMtMortar{tag}Objects374O::' in runtime,name+' warp objects absent')
  ck(f'INCBIN "{D}{name}.gold_roles.bin"' in runtime,name+' role source not linked')
 # Test 8 routes, including the exact source and target Gold ordinal.
 body=core.split('JohtoRegisteredWarpRoutes::',1)[1].split('JohtoRegisteredWarpRoutesEnd::',1)[0]
 got=[]
 for line in body.splitlines():
  line=line.partition(';')[0].strip()
  if line.startswith('db MAP_REGION_'):
   vals=[v.strip() for v in line[3:].split(',')]
   if any(ID(s) in vals for s in ('2F_INSIDE','B1F')):got.append(tuple(vals))
 expected=[('MAP_REGION_JOHTO',ID(src),str(i),'MAP_REGION_JOHTO',ID(dst)) for src,i,dst in WARPS]
 ck(sorted(got)==sorted(expected),'eight Gold B1F/2F reciprocal route records (4 pairs)')
 want={('2F',0):(33,17,3),('2F',1):(5,3,5),('B1F',0):(3,3,4),('B1F',1):(29,19,6)}
 for stage,idx,coords in [(s,i,c) for (s,i),c in want.items()]:
  label='JohtoMtMortar'+stage+'Objects374O::'
  body=runtime.split(label,1)[1].split('    db 0',1)[0] # includes the 2 source rows
  n,x,t=coords
  ck(f'db {n}, {x}, {t}, JOHTO_REGISTERED_WARP_SELECTOR' in body,f'{stage} Gold warp #{idx+1} destination ordinal')
 out=read(D+'mount_mortar_1f_outside_runtime.asm');inside=read(D+'mount_mortar_1f_inside_runtime.asm')
 ck('db 5, 17, 0, JOHTO_REGISTERED_WARP_SELECTOR' in out and 'db 29, 17, 1, JOHTO_REGISTERED_WARP_SELECTOR' in out,'outside Gold #4/#7 enabled without changing others')
 ck('db 19, 3, 0, JOHTO_REGISTERED_WARP_SELECTOR' in inside and 'db 9, 9, 1, JOHTO_REGISTERED_WARP_SELECTOR' in inside,'inside Gold #5/#6 enabled without changing others')
 ck('JohtoMtMortarOutsideInternalAheadAllowed374N::' in inside and 'cp 6 ; Outside #4 -> 2F #1' in inside and '.ladderTarget374U' in inside and 'cp 29' in inside,'outside deep cave/ladder exact approach gating')
 ck('cp 3\n    jr nz, .checkUpperLadder' in inside and 'cp 9\n    jr nz, .checkWestLadder' in inside,'inside new ladder exact positions')
 ck('JohtoMtMortarDeepRoleAt374O::' in runtime and 'cp 36' in runtime and 'cp 40' in runtime and 'JohtoMtMortarDeepLadderAhead374O::' in runtime,'spatial collision/ladder bounds')
 ck('cp 2 ; WATER: only while Surf is active' in runtime and 'cp 2\n    ret nz' in runtime and 'JohtoMtMortarDeepSurfDecision374O::' in runtime,'Surf/water safe barriers')
 ck('JohtoMtMortarDeepCarpetStand374O::' in runtime and 'JohtoMtMortarDeepDownCarpet374O::' in runtime and 'cp PLAYER_DIR_DOWN' in runtime,'2F exit carpet direction gating')
 ck('callab JohtoMtMortarDeepLandDecision374O' in read('engine/johto_land_collision_gateway.asm'),'runtime collision gateway')
 ck('callab JohtoMtMortarDeepWaterAhead374O' in read('engine/johto_violet_field_skills.asm'),'Surf field move entry')
 ck('callab JohtoMtMortarDeepSurfDecision374O' in read('engine/items/items.asm'),'Surf dismount / shore')
 ck('callab JohtoMtMortarDeepBikeFloor374O' in read('home/rom0_relief.asm'),'bike dry-floor only')
 ck('cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID' in read('color/vblank.asm') and 'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID' in read('color/vblank.asm'),'Gold cave water animation active for both deep floors')
 sign=read('engine/overworld/map_name_sign.asm')
 ck('.johtoMtMortar2F374O' in sign and '.johtoMtMortarB1F374O' in sign and 'MAP_NAME_SIGN_BASEMENT | 1' in sign,'2F / B1F map sign and floor suffix')
 ck(re.search(r'cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID\s+jp z, \.johtoMtMortarB1F374O',sign) is not None,'B1F must dispatch to its own basement label')
 escape=read('engine/johto_escape.asm')
 if version_at_least(version,'REF-374W'):
  ck(all(re.search(r'cp '+ID(floor)+r'\s+j[pr] z, \.mortar\b',escape) for floor in ('2F_INSIDE','B1F')) and 'cp JOHTO_ROUTE_42_LOCAL_ID' in escape,'deep floor escape requires valid Route42 source anchor')
 else:
  ck(all(ID(floor) not in escape for floor in ('2F_INSIDE','B1F')),'deep floor escape requires valid Route42 source anchor')
 ledges=read('engine/overworld/ledges.asm')
 hops_table=ledges.split('JohtoMtMortar2FGoldHops374O:',1)[1].split('db $ff',1)[0]
 actual=[(int(x),int(y),d) for x,y,d in re.findall(r'db\s+(\d+),\s*(\d+),\s*(PLAYER_DIR_(?:LEFT|RIGHT|DOWN))',hops_table)]
 roles=raw(D+'MountMortar2FInside.gold_roles.bin');derived=[]
 for y in range(36):
  for x in range(40):
   for d,dx,dy in HOPS.get(roles[y*40+x],[]):
    X,Y=x+2*dx,y+2*dy
    if 0<=X<40 and 0<=Y<36 and roles[Y*40+X]!=1:derived.append((x,y,d))
 ck(sorted(actual)==sorted(derived) and len(actual)==62,'2F all 62 Gold two-step jump directions (no extra)')
 ck('jp z, .mortar2FGuard374O' in ledges and 'jr z, .mortar2F374O' in ledges,'Gold 2F ledge executor and overstep protection')
 # Gold topological correctness: no assumption that both 2F entrances connect.
 for stage,seeds in [('2F',[(17,33),(3,5)]),('B1F',[(3,3),(19,29)])]:
  roles=raw(D+NAMES[stage]+'.gold_roles.bin')
  for x,y in seeds:
   ck(any(0<=X<40 and 0<=Y<36 and roles[Y*40+X] == 0 for X,Y in ((x+1,y),(x-1,y),(x,y+1),(x,y-1))),stage+f' safe dry step near warp ({x},{y})')
 c=json.loads(read('tools/johto_warp_field_entry_contracts.json'))
 ck(all(any(q['stable_id']==v for q in c['new_map_activation_reviews']) for v in (93,94)),'new map activation reviews')
 ck(any(q['name']=='REF374O_MOUNT_MORTAR_DEEP_FLOORS_FOUR_RECIPROCAL_PAIRS' for q in c['approved_route_groups']),'new warp route audit registration')
 return errors

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--gold-root',type=Path);a=p.parse_args();e=audit(a.root,gold_root=a.gold_root)
 if e:
  for line in e:print('FAIL',line)
  return 1
 print('PASS REF-374O: Gold B1F/2F source bytes, 4 reciprocal links, Surf, 62 ledge directions, floors, gates (static only)')
 return 0
if __name__=='__main__':raise SystemExit(main())
