#!/usr/bin/env python3
"""Stage original Gold/Silver data for the 65 planned Johto species, offline.
Preserve the three validated runtime sample PNGs. Never enable registration.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
from PIL import Image

SAMPLES = {'CHIKORITA', 'SNUBBULL', 'GRANBULL'}
ALIASES = {'SOLAR_BEAM':'SOLARBEAM','POISON_POWDER':'POISONPOWDER',
           'THUNDER_PUNCH':'THUNDERPUNCH','THUNDER_SHOCK':'THUNDERSHOCK',
           'BUBBLE_BEAM':'BUBBLEBEAM','DOUBLE_SLAP':'DOUBLESLAP',
           'VICE_GRIP':'VICEGRIP','SONIC_BOOM':'SONICBOOM',
           'ANCIENT_POWER':'ANCIENTPOWER','EXTREME_SPEED':'EXTREMESPEED',
           'FAINT_ATTACK':'FEINT_ATTACK','DYNAMIC_PUNCH':'DYNAMICPUNCH','DAZZLING_GLEAM':'DAZZLINGLEAM'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def one(pattern, text):
    matches = re.findall(pattern,text,re.M|re.I)
    if len(matches) != 1: raise ValueError((pattern,len(matches)))
    return matches[0]


def number(value):
    return int(value.replace('$','0x'),0)


def palette(text):
    rgb = [tuple(map(int, x)) for x in re.findall(r'\bRGB\s+(\d+),\s*(\d+),\s*(\d+)',text)]
    if len(rgb)!=2 or any(not 0<=c<=31 for row in rgb for c in row): raise ValueError(text)
    return [0x7fff, *(r|(g<<5)|(b<<10) for r,g,b in rgb), 0]


def move_symbols(root):
    code=(root/'constants/move_constants.asm').read_text().split('NUM_ATTACKS EQU',1)[0]
    return set(re.findall(r'^\s*const\s+(\w+)',code,re.M)) | {'EXT_MOVE_POWER_WHIP','EXT_MOVE_PLAY_ROUGH'}


def mapped(move, symbols):
    target={'POWER_WHIP':'EXT_MOVE_POWER_WHIP','PLAY_ROUGH':'EXT_MOVE_PLAY_ROUGH'}.get(move,ALIASES.get(move,move))
    return target if target in symbols else None


def flags(allowed, table, n):
    return [sum(1<<j for j in range(8) if i*8+j<len(table) and table[i*8+j] in allowed) for i in range(n)]


def candidate_tutor_flags(allowed, table, species):
    # RPP tutor 04 is the Beach House surfing Pikachu special, not a
    # general-purpose copy of HM03 compatibility. Keep those bits distinct.
    if table[3] != 'SURF':
        raise ValueError('RPP Surf tutor slot changed')
    result=flags(allowed,table,4)
    if species not in {'PIKACHU','RAICHU','PICHU'}:
        result[0] &= ~(1 << 3)
    return result


WHITE=(31,31,31)
BLACK=(0,0,0)


def colors_and_pixels(im):
    """Decode actual RGB values, not assumed PNG palette indices."""
    if im.mode != 'P': raise ValueError(('expected indexed PNG',im.mode))
    pal=im.getpalette()
    if not pal or len(pal)%3: raise ValueError('invalid RGB palette')
    rgb=[tuple(c >> 3 for c in pal[i:i+3]) for i in range(0,len(pal),3)]
    pixels=im.tobytes()
    if max(pixels,default=0)>=len(rgb): raise ValueError('palette index out of range')
    return [rgb[i] for i in pixels]


def normal_colors(images):
    # Gold tools/gbcpal.c: remove white/black, sort by luminance. None of
    # the 65 planned species uses the Makefile's --reverse exception.
    colors=set().union(*(set(colors_and_pixels(im)) for im in images))
    middle=sorted(colors-{WHITE,BLACK},key=lambda c:sum(a*b for a,b in zip(c,(299,587,114))),reverse=True)
    if len(middle)!=2 or not {WHITE,BLACK}<=colors: raise ValueError(colors)
    return [WHITE,*middle,BLACK]


def grayscale(im, colors):
    lookup={c:255-85*i for i,c in enumerate(colors)}
    return Image.frombytes('L',im.size,bytes(lookup[c] for c in colors_and_pixels(im)))


def pack_rgb(colors):
    return [r|(g<<5)|(b<<10) for r,g,b in colors]


def import_species(root, ref, replace_manifest=None):
    plan=json.loads((root/'tools/ref414c_johto_species_plan.json').read_text())
    planned=[x for x in plan['johto'] if x['status']=='proposed_unregistered']
    if len(planned)!=65: raise ValueError('unexpected plan size')
    identities={x['species']:x['identity'] for x in plan['johto']}
    symbols=move_symbols(root)
    tm=re.findall(r'^\s*db\s+(\w+)',(root/'data/tms.asm').read_text(),re.M)
    tutor=re.findall(r'^\s*db\s+(\w+)',(root/'data/move_tutors.asm').read_text(),re.M)
    if (len(tm),len(tutor))!=(55,32): raise ValueError('RPP machine table layout changed')
    source_files={}
    def raw(path):
        data=(ref/path).read_bytes();source_files[path]=sha(data);return data
    def read(path): return raw(path).decode('utf-8')
    def image(path):
        from io import BytesIO
        im=Image.open(BytesIO(raw(path)));im.load();return im
    evos=read('data/pokemon/evos_attacks.asm')
    cries=read('data/pokemon/cries.asm')
    names=re.findall(r'^\s*dname\s+"([^"]+)"',read('data/pokemon/names.asm'),re.M)
    cry_ids={s:i for i,s in enumerate(re.findall(r'^\s*const\s+(CRY_\w+)',read('constants/cry_constants.asm'),re.M))}
    cry_pointers=(root/'crysaudio/cry_pointers.asm').read_text()
    makefile=read('Makefile');read('tools/gbcpal.c');read('data/pokemon/palettes.asm')
    reverse=set(re.findall(r'^gfx/pokemon/(\w+)/normal\.gbcpal: tools/gbcpal \+= --reverse',makefile,re.M))
    # Existing non-sample PNGs may be replaced only if they match the previous
    # importer manifest exactly. Never overwrite unrelated local edits.
    old={}
    if replace_manifest:
        prior=json.loads(replace_manifest.read_text())
        for r in prior['species']:
            if r['species'] not in SAMPLES:
                for p in r['pictures'].values():old[p['path']]=p['pixel_sha256']
    records=[];pending={}
    def stage(path,im):
        dest=root/path
        if dest.exists():
            with Image.open(dest) as existing:
                if existing.mode=='L' and existing.size==im.size and existing.tobytes()==im.tobytes(): return
                if existing.mode!='L' or old.get(path)!=sha(existing.tobytes()): raise ValueError(f'will not overwrite {path}')
        if path in pending and pending[path].tobytes()!=im.tobytes(): raise ValueError(f'conflicting picture {path}')
        pending[path]=im
    for row in planned:
        species=row['species'];slug=species.lower();title=species.title().replace('_','')
        base_path=f'data/pokemon/base_stats/{slug}.asm';base=read(base_path)
        if int(one(r'^\s*db\s+'+species+r'\s*;\s*(\d+)\s*$',base))!=row['national_dex']: raise ValueError((species,'national index mismatch'))
        stats=list(map(int,one(r'^\s*db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\s*$',base)))
        types=list(one(r'^\s*db\s+(\w+),\s*(\w+)\s*; type\s*$',base))
        catch=int(one(r'^\s*db\s+(\d+)\s*; catch rate',base));exp=int(one(r'^\s*db\s+(\d+)\s*; base exp',base))
        gender=one(r'^\s*db\s+(GENDER_\w+)\s*; gender ratio',base)
        hatch=int(one(r'^\s*db\s+(\d+)\s*; step cycles to hatch',base))
        growth=one(r'^\s*db\s+(GROWTH_\w+)\s*; growth rate',base)
        held_items=list(one(r'^\s*db\s+(\w+),\s*(\w+)\s*; items',base))
        egg_groups=list(one(r'^\s*dn\s+(EGG_\w+),\s*(EGG_\w+)\s*; egg groups',base))
        tm_line=one(r'^\s*tmhm(?:[ \t]+([^;\n]*))?[ \t]*$',base)
        source_tm=[x.strip() for x in tm_line.split(',') if x.strip()]
        allowed={mapped(x,symbols) for x in source_tm}-{None}
        evo_block=one(r'^'+title+r'EvosAttacks:\s*\n([\s\S]*?)(?=^\w+EvosAttacks:|\Z)',evos).strip()
        parts=re.split(r'^\s*db\s+0\s*; no more evolutions\s*$',evo_block,flags=re.M)
        if len(parts)!=2: raise ValueError((species,'evolution delimiter'))
        evolution=[]
        for line in parts[0].splitlines():
            if not line.strip(): continue
            args=[x.strip() for x in one(r'^\s*db\s+([^;\n]+)',line).split(',')]
            if args[0] not in ('EVOLVE_LEVEL','EVOLVE_ITEM','EVOLVE_TRADE','EVOLVE_HAPPINESS','EVOLVE_STAT') or len(args)!=(4 if args[0]=='EVOLVE_STAT' else 3): raise ValueError(args)
            target=args[-1];evolution.append({'source_args':args,'target_species':target,'planned_identity':identities.get(target)})
        learn=[]
        for line in parts[1].splitlines():
            if not line.strip(): continue
            if re.match(r'^\s*db\s+0\s*; no more level-up moves',line):break
            level,move=one(r'^\s*db\s+(\d+),\s*(\w+)\s*$',line)
            learn.append({'level':int(level),'source_move':move,'rpp_symbol':mapped(move,symbols)})
        if not learn or any(not 1<=x['level']<=100 for x in learn): raise ValueError((species,'learnset'))
        dex={}
        for version in ('gold','silver'):
            path=f'data/pokemon/dex_entries/{version}/{slug}.asm';text=read(path).strip()
            category=one(r'^\s*db\s+"([^"@]+)@"',text)
            height,weight=map(int,one(r'^\s*dw\s+(\d+),\s*(\d+)\s*; height, weight',text))
            dex[version]={'source_path':path,'source':text,'category':category,'height_feet_inches':height,'weight_tenths_lb':weight}
        cry,pitch,length=one(r'^\s*mon_cry\s+(CRY_\w+),\s*([-\$0-9a-f]+),\s*([-\$0-9a-f]+)\s*;\s*'+species+r'\s*$',cries)
        wave=cry_ids[cry]
        if f'BANK(Cry_{wave:02X}), Cry_{wave:02X}' not in cry_pointers: raise ValueError((species,cry,wave))
        gfxstem='unown_a' if species=='UNOWN' else slug
        folder=f'gfx/pokemon/{gfxstem}'
        front=f'{folder}/front.png'
        front_paths=[front,front] if (ref/front).is_file() else [f'{folder}/front_gold.png',f'{folder}/front_silver.png']
        source_paths=[*front_paths,f'{folder}/back.png']
        images=[image(p) for p in source_paths]
        if images[0].size!=images[1].size or images[0].width!=images[0].height or images[0].width not in (40,48,56) or images[2].size!=(48,48):raise ValueError((species,'dimensions'))
        if slug in reverse: raise ValueError((species,'unhandled reverse palette'))
        colors=normal_colors(images)
        if species=='UNOWN':
            # Verify all 26 letters share the same original palette; only A
            # is imported as the current candidate form.
            others=[image(f'gfx/pokemon/unown_{letter}/{facing}.png') for letter in 'bcdefghijklmnopqrstuvwxyz' for facing in ('front','back')]
            if normal_colors(images+others)!=colors: raise ValueError('Unown shared palette mismatch')
        palettes={'normal':pack_rgb(colors),'shiny':palette(read(f'gfx/pokemon/{slug}/shiny.pal'))}
        gray=[grayscale(im,colors) for im in images]
        pictures={}
        for key,src,im in zip(('front_gold','front_silver','back'),source_paths,gray):
            folder='monback' if key=='back' else 'bmon'
            suffix='_gold' if species in SAMPLES else ''
            if key=='front_silver':
                if im.tobytes()==gray[0].tobytes():
                    dest=pictures['front_gold']['path']
                else:dest=f'pic/{folder}/{slug}_silver.png'
            else:dest=f'pic/{folder}/{slug}{suffix}.png'
            stage(dest,im)
            pictures[key]={'reference_source':src,'path':dest,'size':list(im.size),'pixel_sha256':sha(im.tobytes())}
        name=names[row['national_dex']-1]
        if name.replace('-','').replace(' ','')!=species.replace('_',''): raise ValueError((species,name,'national name mismatch'))
        records.append({'species':species,'name':name,'identity':row['identity'],'national_dex':row['national_dex'],'dense_ordinal':row['dense_ordinal'],
            'status':'existing_native_sample' if species in SAMPLES else 'offline_candidate_unlinked',
            'reference_base_path':base_path,'reference_base_source':base.strip(),'reference_stats':dict(zip(('hp','attack','defense','speed','sp_attack','sp_defense'),stats)),
            'candidate_rpp_five_stats':stats[:5],'reference_types':types,'candidate_rpp_types':['PSYCHIC' if x=='PSYCHIC_TYPE' else x for x in types],
            'reference_catch_rate':catch,'reference_base_exp':exp,'reference_gender':gender,'reference_hatch_cycles':hatch,'reference_growth':growth,'reference_held_items':held_items,'reference_egg_groups':egg_groups,
            'reference_tmhm':source_tm,'candidate_rpp_tmhm_flags':flags(allowed,tm,7),'candidate_rpp_tutor_flags':candidate_tutor_flags(allowed,tutor,species),
            'reference_evolution_source':evo_block,'reference_evolutions':evolution,'reference_learnset':learn,'reference_dex':dex,
            'reference_cry':{'symbol':cry,'waveform_index':wave,'pitch':number(pitch),'length':number(length)},'reference_palettes_rgb555':palettes,'pictures':pictures})
    for path,im in pending.items():
        dest=root/path;dest.parent.mkdir(parents=True,exist_ok=True);im.save(dest,optimize=True)
    result={'schema':2,'source':'user-supplied pokegold-master Gold/Silver disassembly','policy':'Offline original Gold/Silver data; Red uses Gold front and dex, Blue uses Silver; shared back and palettes. Three validated runtime sample PNGs untouched. RPP candidate mappings not final; no registration or ROM linkage.','source_sha256':source_files,'species':records}
    (root/'data/species_import_416n.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference',type=Path)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--replace-manifest',type=Path,help='416M manifest to authorize exact previous non-sample PNG replacement')
    args=parser.parse_args();result=import_species(args.root,args.reference,args.replace_manifest)
    print(f"Staged {len(result['species'])} original Gold/Silver records; runtime registration unchanged.")
