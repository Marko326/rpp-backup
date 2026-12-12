#!/usr/bin/env python3
"""Audit BG palette families and live selection; not a ROM/PPU simulation.
Gold map geometry keeps Gold palettes. Crystal-native house retains its special
palette. UI palette 7 is deliberately not replaced by Gold text colors.
"""
from pathlib import Path
import argparse, re, os, json
from collections import Counter
from johto_gate_palette_audit_310 import color_bands, palette_sets, palette_tags
from johto_warp_field_entry_gate import active_ids

ROOT = Path(__file__).resolve().parents[1]
GROUPS = ('GRAY','RED','GREEN','WATER','YELLOW','BROWN','ROOF','TEXT')
# Independent original Gold RGB5; source pack is additionally compared when available.
DAY = ((27,31,27,21,21,21,13,13,13,7,7,7),(27,31,27,31,19,24,30,10,6,7,7,7),
       (22,31,10,12,25,1,5,14,0,7,7,7),(31,31,31,8,12,31,1,4,31,7,7,7),
       (27,31,27,31,31,7,31,16,1,7,7,7),(27,31,27,24,18,7,20,15,3,7,7,7),
       (27,31,27,15,31,31,5,17,31,7,7,7))
INDOOR = ((30,28,26,19,19,19,13,13,13,7,7,7),(30,28,26,31,19,24,30,10,6,7,7,7),
          (18,24,9,15,20,1,9,13,0,7,7,7),(30,28,26,15,16,31,9,9,31,7,7,7),
          (30,28,26,31,31,7,31,16,1,7,7,7),(26,24,17,21,17,7,16,13,3,7,7,7),
          (30,28,26,17,19,31,14,16,31,7,7,7))
FIRST21 = 'NewBarkTown Route29 CherrygroveCity Route30 Route31 VioletCity Route31VioletGate Route32 UnionCave1F Route33 AzaleaTown IlexForestAzaleaGate IlexForest Route34IlexForestGate Route34 GoldenrodCity Route36 Route35 Route35GoldenrodGate Route36RuinsOfAlphGate RuinsOfAlphOutside'.split()
OVERRIDES = {'JOHTO_GOLDENROD_BIKE_SHOP_LOCAL_ID':'JOHTO_GATE','JOHTO_MR_POKEMONS_HOUSE_LOCAL_ID':'JOHTO_GATE',
             'JOHTO_DRAGONS_DEN_B1F_LOCAL_ID':'JOHTO_DARK_CAVE',
             'JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID':'JOHTO_GATE',
             'JOHTO_ECRUTEAK_TIN_TOWER_ENTRANCE_LOCAL_ID':'JOHTO_GATE',
             'JOHTO_GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES_LOCAL_ID':'JOHTO_ALPH_RUINS',
             'JOHTO_TIN_TOWER_ROOF_LOCAL_ID':'JOHTO_PILOT'}
OVERRIDES.update({
    'JOHTO_OLIVINE_PORT_PASSAGE_LOCAL_ID': 'JOHTO_GATE',
    'JOHTO_FAST_SHIP_1F_LOCAL_ID': 'JOHTO_GATE',
    'JOHTO_FAST_SHIP_CABINS_NNW_NNE_NE_LOCAL_ID': 'JOHTO_GATE',
    'JOHTO_FAST_SHIP_CABINS_SW_SSW_NW_LOCAL_ID': 'JOHTO_GATE',
    'JOHTO_FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN_LOCAL_ID': 'JOHTO_GATE',
    'JOHTO_FAST_SHIP_B1F_LOCAL_ID': 'JOHTO_GATE',
    'JOHTO_VERMILION_PORT_PASSAGE_LOCAL_ID': 'JOHTO_GATE',
})
OVERRIDES.update({
    'JOHTO_VIOLET_GYM_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_AZALEA_GYM_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_GOLDENROD_GYM_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_ECRUTEAK_GYM_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_CIANWOOD_GYM_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_OLIVINE_GYM_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_MAHOGANY_GYM_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_BLACKTHORN_GYM_1F_LOCAL_ID': "JOHTO_GATE",
    'JOHTO_BLACKTHORN_GYM_2F_LOCAL_ID': "JOHTO_GATE",
})
# Scope of corrected native families. AUTO roof preview is not a fixed-DAY dungeon.
NATIVE_DAY = {'JOHTO_BURNED_TOWER_1F','JOHTO_BURNED_TOWER_B1F','JOHTO_SILVER_CAVE_DAY',
              'JOHTO_TOWER','JOHTO_LIGHTHOUSE','JOHTO_ALPH_FACILITY','JOHTO_ALPH_RUINS',
              'JOHTO_ROCKET_UNDERGROUND','JOHTO_GOLDENROD_UNDERGROUND_GATE'}
NATIVE_INDOOR = {'JOHTO_MAGNET_STATION','JOHTO_GAME_CORNER','JOHTO_NEW_BARK_LAB','JOHTO_PLAYERS_HOUSE','JOHTO_PLAYERS_ROOM','JOHTO_DEPT_STORE', 'JOHTO_TRADITIONAL_HOUSE','JOHTO_RADIO_TOWER','JOHTO_SILVER_HOUSE','JOHTO_HOUSE','JOHTO_INDIGO_PLATEAU'}

def require(ok, msg):
    if not ok: raise AssertionError(msg)

def palettes(path):
    numbers=[]
    for line in path.read_text().splitlines():
        line=line.partition(';')[0].strip()
        if line.startswith('RGB '): numbers.extend(map(int,re.findall(r'\d+',line)))
    require(len(numbers)%12==0,'RGB5 palette stride')
    return [tuple(numbers[i:i+12]) for i in range(0,len(numbers),12)]

def roster(root):
    s=(root/'constants/region_map_constants.asm').read_text()+'\n'+(root/'constants/johto_fixed_map_ids.asm').read_text()
    ids={m[1]:int(m[2]) for m in re.finditer(r'DEF\s+(JOHTO_\w+_LOCAL_ID)\s+EQU\s+(\d+)',s)}
    names={int(m[2]):m[3] for m in re.finditer(r'DEF\s+(JOHTO_\w+_LOCAL_ID)\s+EQU\s+(\d+)\s*;\s*(\w+)',s)}
    names.update(dict(enumerate(FIRST21)));names.update({222:'DragonShrine',223:'VictoryRoadGate'})
    # New hidden-room IDs have no trailing original-name comment; resolve
    # the original map names from the actual source descriptors.
    from johto_surf_coverage_audit import read_active_maps
    names.update({m['stable_id']:m['map'] for m in read_active_maps(root) if m['stable_id']>=232})
    ts=[m[1] for m in re.finditer(r'^\s*const\s+(\w+)',(root/'constants/tilesets.asm').read_text(),re.M)]
    s=(root/'data/johto_pilot_runtime_assets.asm').read_text().split('JohtoPilotRuntimeResourceDescriptors::',1)[1].split('JohtoPilotRuntimeResourceDescriptorsEnd::',1)[0]
    rows=[(ids[k],k,'JOHTO_PILOT' if t=='JOHTO_PILOT_TILESET_ID' else t) for k,t in re.findall(r'^\s*db\s+(JOHTO_\w+_LOCAL_ID),\s*(\w+),',s,re.M)]
    active=active_ids((root/'data/johto_stable_id_slots.asm').read_text())
    require(len(rows)==len(active)==len(set(i for i,k,t in rows)) and {i for i,k,t in rows}==set(active),'palette roster')
    return ids,names,ts,rows

def select_row(source, ids, ts, tile, mid, region=1, handle=252):
    """Trace the live selector before bank-2 palette copy, including branch guards."""
    part=source.split('JohtoBGFamily393B::',1)[1].split('\n.done',1)[0]
    # initial A is the current tileset. End label is outside sliced body.
    lines=[]; labels={}
    for line in part.splitlines()[1:]:
        line=line.partition(';')[0].strip()
        if not line:continue
        if line.startswith('.'):labels[line]=len(lines)
        else:lines.append(line)
    labels['.done']=len(lines)
    r={'a':ts.index(tile),'b':ts.index(tile),'e':0}; z=False;pc=0
    vals={**ids,**{t:i for i,t in enumerate(ts)},'0':0,'JOHTO_RUNTIME_MAP_HANDLE':252,'MAP_REGION_JOHTO':1,
          '[wCurMap]':handle,'[wCurRegion]':region,'[wCurLocalMapID]':mid}
    for _ in range(100):
        if pc==len(lines):return ts[r['e'] or r['b']]
        line=lines[pc];pc+=1
        if line.startswith('ld '):
            l,v=map(str.strip,line[3:].split(','));r[l]=r[v] if v in r else vals[v]
        elif line.startswith('cp '):z=r['a']==vals[line[3:].strip()]
        elif line.startswith(('jr ','jp ')):
            v=[x.strip() for x in line[3:].split(',')];
            if len(v)==1 or (v[0]=='z' and z) or (v[0]=='nz' and not z):pc=labels[v[-1]]
        else:raise ValueError('unsupported palette selector '+line)
    raise ValueError('palette selector did not return')

def original_maps(path):
    return {m[1]:(m[2],m[3],m[4]) for m in re.finditer(r'^\s*map\s+(\w+),\s*(\w+),\s*(\w+),[^\n]*?,\s*(PALETTE_\w+),',path.read_text(),re.M)}

def audit(root=ROOT, reference=None):
    root=Path(root);ids,names,ts,rows=roster(root)
    bands=color_bands((root/'color/data/map_palettes.asm').read_text())
    flat=palette_sets((root/'color/data/map_palette_sets.asm').read_text());require(len(flat)==len(ts)*8,'palette set stride')
    sets={t:tuple(flat[i*8:i*8+8]) for i,t in enumerate(ts)}
    actual={t:tuple(tuple(v for rgb in bands[k] for v in rgb) for k in row) for t,row in sets.items()}
    loader=(root/'color/loadpalettes.asm').read_text()
    require('ld a, c ; override BG family only, retain current tileset assignments' in loader and 'pop af\t; Retrieve wCurMapTileset' in loader,'live selector retains actual tileset assignments')
    for t in NATIVE_DAY:require(actual[t][:7]==DAY,t+' dungeon DAY RGB5')
    for t in NATIVE_INDOOR|{'JOHTO_GATE'}:require(actual[t][:7]==INDOOR,t+' indoor DAY RGB5')
    helper=(root/'color/johto_bg_family_393b.asm').read_text()
    require('callab JohtoBGFamily393B' in loader and 'ld c,e' in loader and 'INCLUDE "color/johto_bg_family_393b.asm"' in (root/'main.asm').read_text(),'live far selector wiring')
    selected={k:select_row(helper,ids,ts,t,i) for i,k,t in rows}
    for i,k,t in rows:
        require(selected[k]==OVERRIDES.get(k,t),'wrong live palette family '+k)
        require(select_row(helper,ids,ts,t,i,region=0)==t and select_row(helper,ids,ts,t,i,handle=0)==t,'foreign region/handle override '+k)
    # All native source files in these stages must retain original Gold tile tags.
    folders=('johto_sprout_tower_stage','johto_tin_tower_stage','johto_lighthouse_stage','johto_alph_stage','johto_rocket_stage','johto_radio_stage','johto_goldenrod_underground_stage','johto_dept_store_stage','johto_fast_ship_stage','johto_new_bark_stage','johto_goldenrod_city_stage')
    files=[p for f in folders for p in sorted((root/'data'/f).glob('*.gold_palette_map.asm'))];require(len(files)==21,'native tag file count')
    tag_count=0
    for p in files:
        tags=palette_tags(p.read_text());require(len(tags)==96 and set(tags)<=set(GROUPS),'96 native tile tags '+p.name);tag_count+=len(tags)
    results=[]
    if reference:
        ref=Path(reference);gold=ref/'gold';crystal=ref/'crystal'
        gp=palettes(gold/'gfx/tilesets/bg_tiles.pal');cp=palettes(crystal/'gfx/tilesets/bg_tiles.pal')
        require(tuple(gp[8:15])==DAY and tuple(gp[32:39])==INDOOR,'independent Gold DAY/INDOOR source RGB5')
        for p in files:
            n=p.name.split('.')[0];src=gold/'gfx/tilesets'/(n+'_palette_map.asm');require(palette_tags(p.read_text())==palette_tags(src.read_text())[:96],'native tile tag mismatch '+str(p))
        # Gold native radio remains Gold, not Crystal's special radio palette.
        cradio=palettes(crystal/'gfx/tilesets/radio_tower.pal')
        require(len(cradio)==8 and cradio[1]!=INDOOR[1],'Crystal independent radio palette difference')
        goldmaps=original_maps(gold/'data/maps/maps.asm');crmaps=original_maps(crystal/'data/maps/maps.asm')
        for i,k,t in rows:
            name=names[i];native_crystal=(i>=222 or t in ('JOHTO_ROUTE27_HOUSE','JOHTO_DRAGONS_DEN_CRYSTAL','JOHTO_DRAGON_SHRINE','JOHTO_TOHJO_FALLS'))
            maps=crmaps if native_crystal else goldmaps;colors=cp if native_crystal else gp
            require(name in maps,'missing original map '+name)
            tile,env,tod=maps[name];family=selected[k];base=actual[family]
            if t=='JOHTO_ROUTE27_HOUSE':want=palettes(crystal/'gfx/tilesets/house.pal')
            elif tod in ('PALETTE_NITE','PALETTE_DARK'):want=colors[16:24] # lit base; darkness handled separately
            elif env in ('INDOOR','GATE'):want=colors[32:40]
            elif env in ('TOWN','ROUTE'):
                want=list(colors[8:16]);want[3]=colors[40] # outdoor water; roof group override separate
            else:want=colors[8:16]
            diff=[GROUPS[j] for j in range(7) if base[j]!=want[j]]
            corrected=(t in NATIVE_DAY|NATIVE_INDOOR or k in OVERRIDES) and tod=='PALETTE_DAY' and k!='JOHTO_DRAGONS_DEN_B1F_LOCAL_ID'
            if corrected or t=='JOHTO_PORT':require(not diff,'native map RGB mismatch '+name+' '+str(diff))
            status='EXACT_BASE' if not diff else 'REVIEW_BASE_DIFFERENCE'
            if tod=='PALETTE_AUTO':status='AUTO_DAY_PREVIEW'
            if tod=='PALETTE_DARK':status='FLASH_LIT_BASE' if not diff else 'REVIEW_FLASH_LIT_BASE'
            results.append(dict(id=i,map=name,edition='Crystal' if native_crystal else 'Gold',tileset=t,family=family,environment=env,tod=tod,base_difference=diff,text_difference=base[7]!=want[7],status=status,
                                runtime_rgb5=dict(zip(GROUPS,base)),reference_rgb5=dict(zip(GROUPS,want))))
    return {'active':len(rows),'palette_sets':len(ts),'tag_files':len(files),'native_tags':tag_count,'reference_rows':results}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--reference',default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));parser.add_argument('--json');a=parser.parse_args();r=audit(reference=a.reference)
    if a.json:Path(a.json).write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
    print('PASS BG palette audit:',{k:v for k,v in r.items() if k!='reference_rows'},Counter(x['status'] for x in r['reference_rows']))
