#!/usr/bin/env python3
"""Check shared grass priority, native LAND bike roles."""
import json,re
from pathlib import Path
from johto_silver_cave_385a_stage import ROOT, STAGE, require

def check(root=ROOT):
    root=Path(root); p=root/STAGE
    header=(root/'data/tileset_headers.asm').read_text()
    require(re.search(r'tileset JohtoRoute23Metatiles383E, JohtoRoute23GFX383E, JohtoDarkCave_Coll, \$FF,\$FF,\$FF,\$52, OUTDOOR',header),'shared KANTO grass header')
    blocks=(root/'gfx/blocksets/johto_route23.bst').read_bytes()
    require(blocks[0xb*16:0xc*16]==bytes([0x52])*16,'native grass metatile')
    require({i//16 for i,b in enumerate(blocks) if b==0x52}=={0xb},'grass marker on non-grass metatile')
    c=json.loads((p/'REF385A_source_contract.json').read_text()); counts={}
    for name,w in [('Route28',20),('SilverCaveOutside',20),('Route23',10)]:
        q=p if name!='Route23' else root/'data/johto_route23_stage'
        layout=(q/f'{name}.gold.blk').read_bytes(); roles=(q/f'{name}.gold_roles.bin').read_bytes()
        encoding=c['role_encoding'] if name!='Route23' else json.loads((q/'REF383E_source_contract.json').read_text())['role_encoding']
        count=0
        for i,r in enumerate(roles):
            y,x=divmod(i,w*2); b=layout[y//2*w+x//2]; grass=encoding[r]=='TALL_GRASS'; count+=grass
            require((b==0xb)==grass,f'grass/role mismatch {name} {x},{y}')
        counts[name]=count
    require(counts=={'Route28':80,'SilverCaveOutside':84,'Route23':0},'grass counts')
    move=(root/'engine/overworld/movement.asm').read_text()
    require(move.count('call GetGrassSpritePriority')==2 and 'ld a, [wGrassTile]\n\tcp c\n\tjr z, .inGrass' in move and '.inGrass\n\tld a, $80' in move,'shared player/NPC foot priority')
    pal=(root/'color/tilesets/johto_route23.asm').read_text(); rows=re.findall(r'tilepal 0, (.*)',pal); require(rows[10].split(', ')[2]=='GREEN','native grass color')
    for filename,label,role,allowed in [('silver_cave_runtime.asm','JohtoSilverOutside385CBike','JohtoSilverOutside385CRole',{0,3,5,8,9,10,11,22,23,24}),('silver_cave_caves.asm','JohtoSilverCave385CBike','JohtoSilverCave385CRole',{0,3,8,10,14,24})]:
        s=(p/filename).read_text().split(label+'::\n')[1].split('.no\n    and a',1)[0].split('call '+role)[1]
        require('and a ; FLOOR\n    jr z, .yes' in s and {0}|{int(x) for x in re.findall(r'cp (\d+) ;',s)}==allowed,'native bike role set '+label)
    dark=(root/'engine/johto_dark_cave_stage2.asm').read_text()
    manual=dark.split('JohtoFlashEligibility349::')[1].split('\n.supported365\n')[0]
    require('cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID\n    jr z, .supported365' in manual,'manual Flash missing')
    require('cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID\n    jr c, .notSilver385D\n    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1\n    jr c, .silver385C' in dark,'Flash visit family')
    runtime=(root/'engine/johto_pilot_runtime.asm').read_text()
    for needle in ['jp z, .leaveSilver385D','jp z, .silverDark385C','set EVENT_JOHTO_SILVER_FLASH_LIT % 8, a','bit EVENT_JOHTO_SILVER_FLASH_LIT % 8, a','jp .normalPalette349','.unlitSilver385D\n    ld a, 12\n    jp .storePalette349']:
        require(needle in runtime,'lighting path '+needle)
    require(runtime.count('res EVENT_JOHTO_SILVER_FLASH_LIT % 8, a')==2,'fresh/exit lighting reset')
    require('const EVENT_JOHTO_SILVER_FLASH_LIT' in (root/'constants/event_constants.asm').read_text(),'lighting event')
    require('and %11000000' in (root/'data/johto_league_stage/runtime.asm').read_text(),'league must preserve Silver bit')
    return counts

if __name__=='__main__': print('PASS:',check())
