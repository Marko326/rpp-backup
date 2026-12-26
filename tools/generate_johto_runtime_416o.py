#!/usr/bin/env python3
"""Generate banked candidate data from the unchanged 416N Gold/Silver manifest."""
import json, re
from pathlib import Path
from import_johto_species_416n import SAMPLES
PICTURE_BANKS = {'CHIKORITA': 117, 'BAYLEEF': 114, 'MEGANIUM': 114, 'CYNDAQUIL': 114, 'QUILAVA': 114, 'TYPHLOSION': 114, 'TOTODILE': 114, 'CROCONAW': 114, 'FERALIGATR': 114, 'SENTRET': 114, 'FURRET': 114, 'HOOTHOOT': 114, 'NOCTOWL': 114, 'LEDYBA': 114, 'LEDIAN': 114, 'SPINARAK': 114, 'ARIADOS': 114, 'NATU': 114, 'XATU': 114, 'MAREEP': 114, 'FLAAFFY': 114, 'AMPHAROS': 114, 'MARILL': 114, 'AZUMARILL': 114, 'SUDOWOODO': 116, 'HOPPIP': 116, 'SKIPLOOM': 116, 'JUMPLUFF': 116, 'AIPOM': 116, 'SUNKERN': 116, 'SUNFLORA': 116, 'YANMA': 116, 'WOOPER': 116, 'QUAGSIRE': 116, 'UNOWN': 116, 'WOBBUFFET': 116, 'GIRAFARIG': 116, 'PINECO': 116, 'FORRETRESS': 116, 'DUNSPARCE': 116, 'GLIGAR': 116, 'SNUBBULL': 117, 'GRANBULL': 117, 'QWILFISH': 116, 'SHUCKLE': 116, 'TEDDIURSA': 116, 'URSARING': 116, 'SWINUB': 116, 'PILOSWINE': 116, 'CORSOLA': 116, 'REMORAID': 116, 'OCTILLERY': 116, 'DELIBIRD': 116, 'MANTINE': 116, 'PHANPY': 116, 'DONPHAN': 117, 'STANTLER': 117, 'SMEARGLE': 117, 'RAIKOU': 117, 'ENTEI': 117, 'SUICUNE': 117, 'LARVITAR': 117, 'PUPITAR': 117, 'TYRANITAR': 117, 'CELEBI': 117}

def asm_name(species):
    return ''.join(part.title() for part in species.split('_'))


def asm_quote(value):
    if any(ch in value for ch in '\r\n') or '"' in value:
        raise ValueError(('unsafe ASM string', value))
    return '"' + value.replace('\\', '\\\\') + '"'


def dex_pages(source):
    """Split original G/S Dex source into the two runtime PlaceString pages."""
    pages=[[], []]
    page=0
    metrics=False
    for line in source.splitlines():
        if re.match(r'^\s*dw\s+\d+\s*,\s*\d+\s*;\s*height, weight', line):
            metrics=True
            continue
        if not metrics:
            continue
        m=re.match(r'^\s*(db|next|page)\s+"([^"]*)"', line)
        if not m:
            continue
        command,text=m.groups()
        if command=='page':
            page=1
            pages[1].append(text)
        elif command=='db':
            if page != 0:
                raise ValueError('unexpected second db page line')
            pages[0].append(text)
        else:
            pages[page].append(text)
    if not all(pages):
        raise ValueError(('missing Dex page', pages))
    for page_lines in pages:
        if not page_lines[-1].endswith('@'):
            page_lines[-1]+='@'
        if any(len(line[:-1] if line.endswith('@') else line)>18 for line in page_lines):
            raise ValueError(('Dex line wider than 18 display columns', page_lines))
        encoded=sum(len(line) for line in page_lines)+len(page_lines)-1
        if encoded>64:
            raise ValueError(('Dex page exceeds 64-byte far-copy buffer', encoded))
    return pages


def gender_symbol(value):
    return {
        'GENDER_F12_5':'MALE_88_PERCENT',
        'GENDER_F25':'MALE_75_PERCENT',
        'GENDER_F50':'SAME_BOTH_GENDERS',
        'GENDER_F75':'FEMALE_75_PERCENT',
        'GENDER_F100':'FEMALE_ONLY',
        'GENDER_UNKNOWN':'NO_GENDER',
    }[value]


def growth_value(value):
    return {'GROWTH_MEDIUM_FAST':0, 'GROWTH_MEDIUM_SLOW':3,
            'GROWTH_FAST':4, 'GROWTH_SLOW':5}[value]


def generate_runtime_asm(root, doc=None):
    """Generate the 65-row far directory and version-specific picture banks."""
    root=Path(root)
    if doc is None:
        doc=json.loads((root/'data/species_import_416n.json').read_text())
    rows=doc['species']
    if len(rows)!=65 or doc.get('schema')!=2:
        raise ValueError('runtime generator requires the schema-2 65-species manifest')
    plan={'metadata_bank':0x76,'picture_banks':[0x72,0x74,0x75]}
    rows=[dict(r,runtime_picture_bank=PICTURE_BANKS[r['species']]) for r in rows]
    if plan.get('metadata_bank')!=0x76 or plan.get('picture_banks')!=[0x72,0x74,0x75]:
        raise ValueError('missing/unsupported runtime bank plan')
    if {r['species'] for r in rows if r.get('status')=='existing_native_sample'} != SAMPLES:
        raise ValueError('the three previously validated picture samples changed')
    if any('runtime_picture_bank' not in r for r in rows):
        raise ValueError('runtime picture bank assignments are incomplete')

    # Generate one pair per species. The largest Gold/Silver pair
    # determined the bank assignment, so either build flavor fits the same bank.
    pictures=[]
    for bank in (0x72,0x74,0x75):
        group=[r for r in rows if r['runtime_picture_bank']==bank]
        if not group:
            continue
        pictures += [f'; REF-416O: version-specific Johto front art and shared back art in BANK ${bank:02X}.',
                     f'SECTION "Johto Native Pictures 416O ${bank:02X}", ROMX, BANK[${bank:02X}]',
                     f'StagedJohtoNativePicturesBank{bank:02X}Start416O::']
        for r in group:
            sym=asm_name(r['species'])
            front_gold=r['pictures']['front_gold']['path'].replace('.png','.pic')
            front_silver=r['pictures']['front_silver']['path'].replace('.png','.pic')
            back=r['pictures']['back']['path'].replace('.png','.pic')
            pictures += [f'Staged{sym}Front416O::', 'IF DEF(_RED)', f'\tINCBIN "{front_gold}"',
                         'ELIF DEF(_BLUE)', f'\tINCBIN "{front_silver}"', 'ENDC',
                         f'Staged{sym}FrontEnd416O::', f'Staged{sym}Back416O::',
                         f'\tINCBIN "{back}"', f'Staged{sym}BackEnd416O::',
                         f'ASSERT BANK(Staged{sym}Front416O) == BANK(Staged{sym}Back416O)',
                         f'ASSERT Staged{sym}FrontEnd416O - Staged{sym}Front416O <= $310',
                         f'ASSERT Staged{sym}BackEnd416O - Staged{sym}Back416O <= $310']
        pictures += [f'StagedJohtoNativePicturesBank{bank:02X}End416O::',
                     f'ASSERT StagedJohtoNativePicturesBank{bank:02X}End416O <= $8000']
    (root/'data/species_native_pictures_johto.asm').write_text('\n'.join(pictures)+'\n',encoding='utf-8')

    # Directory row is 20 bytes: identity + nine bank-local pointers. All
    # metadata is placed in BANK $76; image data remains in its header's bank.
    out=['; REF-416O: complete 65-species runtime directory in BANK $76.',
         '; Row: identity, base, name, National number, level evolution, cry,',
         '; native header, native Dex, RGB555 palette, native learnset.',
         'StagedSpeciesDirectory416O::']
    for r in rows:
        sym=asm_name(r['species'])
        out += [f'\tdw ${r["identity"]:04X} ; {r["name"]} / National #{r["national_dex"]}',
                f'\tdw Staged{sym}Base416O, Staged{sym}Name416O',
                f'\tdw Staged{sym}DexSummary416O, Staged{sym}Evolution416O',
                f'\tdw Staged{sym}Cry416O, Staged{sym}NativeHeader416O',
                f'\tdw Staged{sym}NativeDex416O, Staged{sym}Palette416O',
                f'\tdw Staged{sym}NativeMoves416O']
    out += ['StagedSpeciesDirectoryRowsEnd416O::',
            'ASSERT StagedSpeciesDirectoryRowsEnd416O - StagedSpeciesDirectory416O == JOHTO_TOTAL_COUNT_416O * 20',
            '', 'StagedSpeciesDirectoryDataStart416O::']

    for r in rows:
        sym=asm_name(r['species'])
        stats=r['reference_stats']
        five=r['candidate_rpp_five_stats']
        types=r['candidate_rpp_types']
        gender=gender_symbol(r['reference_gender'])
        growth=growth_value(r['reference_growth'])
        cry=r['reference_cry']
        wave=cry['waveform_index']; pitch=cry['pitch'] & 0xffff; length=cry['length'] & 0xffff
        dex_gold=r['reference_dex']['gold']; dex_silver=r['reference_dex']['silver']
        pages={v:dex_pages(r['reference_dex'][v]['source']) for v in ('gold','silver')}
        name=r['name'].title()
        if len(name)+1>11:
            raise ValueError((r['species'],'name exceeds NAME_LENGTH',name))
        out += [f'; {r["name"]}: internal ${r["identity"]:04X}, National #{r["national_dex"]}.',
                f'Staged{sym}Base416O::',
                '\tdb '+', '.join(map(str,[stats['hp'],stats['attack'],stats['defense'],stats['speed'],stats['sp_attack'],stats['sp_defense']])) + ', ' + ', '.join(types) + f', {r["reference_catch_rate"]}, {r["reference_base_exp"]}, {gender}, {r["reference_hatch_cycles"]}, {growth}',
                f'Staged{sym}Name416O::', f'\tdb {asm_quote(name+"@")} ',
                f'Staged{sym}DexSummary416O::',
                f'\tdw {r["national_dex"]}, {dex_gold["height_feet_inches"]}, {dex_gold["weight_tenths_lb"]} ; Red/Gold; overridden for Blue below']
        # Height and weight are already in the version-specific native Dex
        # record. Keep only the National number in this typed field.
        out[-1]=f'\tdw {r["national_dex"]}'
        level_evos=[e for e in r['reference_evolutions'] if e['source_args'][0]=='EVOLVE_LEVEL' and e['planned_identity'] is not None]
        if len(level_evos)==1:
            evo=level_evos[0]
            evo_bytes=f'\tdb {int(evo["source_args"][1])}\n\tdw ${evo["planned_identity"]:04X} ; {evo["target_species"]}'
        else:
            evo_bytes='\tdb 0\n\tdw 0 ; no level-up evolution (item evolution remains reference-only)'
        out += [f'Staged{sym}Evolution416O::',evo_bytes,
                f'Staged{sym}Cry416O::',f'\tdw ${wave:02X}, ${pitch:04X}, ${length:04X}',
                f'Staged{sym}NativeHeader416O::',
                '\tdb 0 ; never alias the legacy one-byte species index',
                '\tdb '+', '.join(map(str,five)),
                '\tdb '+', '.join(types)+f', {r["reference_catch_rate"]}, {r["reference_base_exp"]}',
                'IF DEF(_RED)',f'\tINCBIN "{r["pictures"]["front_gold"]["path"].replace(".png",".pic")}", 0, 1',
                'ELIF DEF(_BLUE)',f'\tINCBIN "{r["pictures"]["front_silver"]["path"].replace(".png",".pic")}", 0, 1','ENDC',
                f'\tdw Staged{sym}Front416O, Staged{sym}Back416O',
                '\tdb '+', '.join(f'${x:02X}' for x in r['candidate_rpp_tutor_flags']),
                f'\tdb {growth} ; native growth-rate index',
                '\tdb '+', '.join(f'${x:02X}' for x in r['candidate_rpp_tmhm_flags']),
                f'\tdb BANK(Staged{sym}Front416O)',
                f'ASSERT @ - Staged{sym}NativeHeader416O == wMonHPicBank + 1 - wMonHeader',
                f'Staged{sym}NativeDex416O::']
        # The category, dimensions, weight and both text pages are selected
        # together so Red/Blue never cross-read the other version's strings.
        for version,dex in (('gold',dex_gold),('silver',dex_silver)):
            upper=version.title()
            feet=dex['height_feet_inches']//100; inches=dex['height_feet_inches']%100
            p1,p2=pages[version]
            out += [f'IF DEF(_{ "RED" if version=="gold" else "BLUE" })' if version=='gold' else 'ELIF DEF(_BLUE)',
                    f'\tdb {asm_quote(dex["category"].title()+"@")} ',
                    f'\tdb {feet}, {inches}',f'\tdw {dex["weight_tenths_lb"]}',
                    f'\tdw Staged{sym}Dex{upper}Page1_416O, Staged{sym}Dex{upper}Page2_416O',
                    f'Staged{sym}Dex{upper}Page1_416O::']
            for i,line in enumerate(p1):
                out.append(('\tdb ' if i==0 else '\tnext ') + asm_quote(line))
            out.append(f'Staged{sym}Dex{upper}Page2_416O::')
            for i,line in enumerate(p2):
                out.append(('\tdb ' if i==0 else '\tnext ') + asm_quote(line))
        out += ['ENDC',f'Staged{sym}Palette416O::',
                '\tdw '+', '.join(f'${x:04X}' for x in r['reference_palettes_rgb555']['normal']),
                '\tdw '+', '.join(f'${x:04X}' for x in r['reference_palettes_rgb555']['shiny']),
                f'Staged{sym}NativeMoves416O::']
        mapped_moves=[m for m in r['reference_learnset'] if m['rpp_symbol']]
        if len(mapped_moves)>10:
            raise ValueError((r['species'],'native learnset exceeds current source contract'))
        for move in mapped_moves:
            out.extend([f'\tdb {move["level"]}',f'\tdw {move["rpp_symbol"]}'])
        out.append('\tdb 0 ; end of native (level, 16-bit move ID) rows')
        out.append('')
    out += ['StagedSpeciesDirectorySectionEnd416O::',
            'ASSERT StagedSpeciesDirectorySectionEnd416O - StagedSpeciesDirectorySectionStart416O <= $3F00',
            'ASSERT BANK(StagedSpeciesDirectory416O) == $76']
    (root/'data/species_directory.asm').write_text('\n'.join(line.rstrip() for line in out)+'\n',encoding='utf-8')
    return {'picture_species':len(rows),
            'runtime_species':len(rows), 'native_moves':sum(sum(1 for m in r['reference_learnset'] if m['rpp_symbol']) for r in rows)}



if __name__=='__main__':
    print(generate_runtime_asm(Path(__file__).resolve().parents[1]))
