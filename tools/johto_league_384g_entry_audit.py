#!/usr/bin/env python3
"""REF-384H source/model gate: native entry/locked shutters, saved scenes and popup."""
from pathlib import Path
import argparse, json, os, re
from johto_league_384e_audit import ROOT, STAGE, req, masks, reach

ROOMS = [('WillsRoom','WILLS_ROOM','Will',"Will's Room"),
         ('KogasRoom','KOGAS_ROOM','Koga',"Koga's Room"),
         ('BrunosRoom','BRUNOS_ROOM','Bruno',"Bruno's Room"),
         ('KarensRoom','KARENS_ROOM','Karen',"Karen's Room"),
         ('LancesRoom','LANCES_ROOM','Lance',"Lance's Room"),
         ('HallOfFame','HALL_OF_FAME','Hall','Hall of Fame')]

def check_room(root, m, reference=None):
    stage=root/STAGE; n=m['name']; h=m['height']*2; hall=n=='HallOfFame'; lance=n=='LancesRoom'
    open_mask=(stage/f'{n}.gold.{"masks.bin" if hall else "entry_384h_masks.bin"}').read_bytes()
    gate_y=22 if lance else 14; endpoint=h-1-(8 if hall else 4)
    south=[(v['x'],v['y']) for v in m['warps'] if v['y']==h-1]
    north=[(v['x'],v['y']) for v in m['warps'] if v['y']!=h-1]
    req(len(south)==(1 if n=='WillsRoom' else 2),'south lane count '+n)
    for x,y in south:
        for i in range(8 if hall else 4):
            req(open_mask[(y-i)*10+x]&8,'blocked forced UP step '+n)
        req((x,endpoint) in reach(open_mask,10,(x,y)),'unreachable scene endpoint '+n)
    if not hall:
        block=(stage/f'{n}.gold.original.blk').read_bytes(); i=gate_y//2*5+2
        req(block[i]==(0x3f if lance else 0x2d),'native open shutter '+n)
        req(block[2 if lance else 7]==(0x37 if lance else 0x22),'native closed north shutter '+n)
        closed=bytearray(block);closed[i]=0x34 if lance else 0x2a
        coll=(stage/f"{m['tileset']}.gold_collision.asm").read_text()
        rows=[tuple(v.strip() for v in line.split(',')) for line in re.findall(r'^\s*tilecoll\s+([^;\n]+)',coll,re.M)]
        allowed={'FLOOR','LADDER','WARP_CARPET_DOWN'}
        def model(blocks):
            grid=bytes(int(rows[blocks[y//2*5+x//2]][y%2*2+x%2] in allowed) for y in range(h) for x in range(10))
            return masks(grid,10,h,{1})
        req(open_mask==model(block),'entry shutter collision '+n)
        actual=(stage/f'{n}.gold.locked_384h_masks.bin').read_bytes()
        req(actual==model(closed),'closed shutter collision '+n)
        for x,y in south:
            before=reach(open_mask,10,(x,endpoint));seen=reach(actual,10,(x,endpoint))
            req(all(p in before for p in south),'initial south shutter blocked '+n)
            req(not any(p in before for p in north),'north shutter opens before battle '+n)
            req(not any(p in seen for p in south+north),'closed shutter leaks '+n)
            req(all((lane,gate_y-1) in seen for lane in (4,5)),'cannot approach shutter '+n)
    if reference:
        for ed in ('gold','crystal'):
            src=(Path(reference)/ed/'maps'/f'{n}.asm').read_text()
            if hall:
                req('HallOfFame_WalkUpWithLance:\n'+'\tstep UP\n'*8+'\tstep RIGHT' in src,'original Hall escort '+ed)
            else:
                req(f'{n}_EnterMovement:\n'+'\tstep UP\n'*4+'\tstep_end' in src,'original entry movement '+n+' '+ed)
                script=src.split(f'{n}DoorLocksBehindYouScript:',1)[1].split('\n\n',1)[0]
                req('playsound SFX_STRENGTH\n\tearthquake 80\n\tchangeblock 4, '+str(gate_y)+(', $34' if lance else ', $2a') in script,'original shutter scene '+n+' '+ed)
                event=n.removesuffix('Room').upper()+'_ROOM_ENTRANCE_CLOSED'
                req('setevent EVENT_'+event in script,'original saved entrance '+n+' '+ed)
                req(('waitsfx' in script)==(not lance),'original sound completion '+n+' '+ed)
    return len(south)

def check_wiring(root):
    text=(root/STAGE/'runtime.asm').read_text()
    arm=text.split('JohtoLeagueArmEntry384G::',1)[1].split('JohtoLeagueEntryScene384G:',1)[0]
    scene=text.split('JohtoLeagueEntryScene384G:',1)[1].split('JohtoLeagueGateInfo384G:',1)[0]
    land=text.split('JohtoLeagueLand384E::',1)[1].split('JohtoLeagueMasks384E:',1)[0]
    gate=text.split('JohtoLeagueGateInfo384G:',1)[1].split('JohtoLeagueLand384E::',1)[0]
    for token in ('res 3, [hl]','res 4, [hl]','ld a, [wd736]\n    bit 0, a','ret z','dec b','cp b','cp 5','cp 4','set 4, [hl]'):
        req(token in arm,'entry arming '+token)
    for token in ('bit 3, [hl]','bit 4, [hl]','res 4, [hl]','set 3, [hl]','ld b, 4','ld b, 8','ld a, D_UP','ld [wSimulatedJoypadStatesIndex], a','call StartSimulatingJoypadStates','ld [wJoyIgnore], a','ld a, [wSimulatedJoypadStatesIndex]\n    and a\n    ret nz','res 3, [hl]','jp z, JohtoLeagueMarkEntry384H ; no shutter','cp b\n    ret nz','callab RockSmashPrepareVerticalMargins373O','ld a, GSSFX_BURNED_TOWER_STRENGTH','callab JohtoIcePathGoldQuake369M','ld a, d ; native closed metatile','call JohtoLeagueMarkEntry384H','jp WaitForSoundToFinish','ret z ; no held-key gate reopening'):
        req(token in scene,'entry scene '+token)
    req(scene.index('callab JohtoIcePathGoldQuake369M')<scene.index('ld a, d ; native closed metatile'),'quake/close ordering')
    for token in ('(MAP_BORDER + 7) * (5 + 2 * MAP_BORDER) + MAP_BORDER + 2','(MAP_BORDER + 11) * (5 + 2 * MAP_BORDER) + MAP_BORDER + 2','ld d, $2a','ld e, $2d','ld d, $34','ld e, $3f','lb bc, 7, 2','lb bc, 11, 2','predef ReplaceTileBlock'):
        req(token in gate,'shutter block '+token)
    req('ld a, [hl]\n    cp d\n    ld bc, JohtoLeagueMasks384E\n    jr nz, .maskTable\n    ld bc, JohtoLeagueClosedMasks384G' in land,'dynamic shutter collision selection')
    req('cp 5\n    ld bc, JohtoLeagueMasks384E\n    jr z, .maskTable' in land,'Hall must not index closed table')
    clear=(root/'engine/overworld/clear_variables.asm').read_text()
    for tileset in ('JOHTO_ELITE_FOUR_ROOM','JOHTO_CHAMPIONS_ROOM','JOHTO_HALL_OF_FAME'):
        req(f'cp {tileset}\n    jr z, .armLeague384G' in clear,'entry hookup '+tileset)
    req('.armLeague384G\n    callab JohtoLeagueArmEntry384G\n    jr .arm380D' in clear,'entry before carpet arming')
    home=(root/'home/overworld.asm').read_text()
    req('call LoadMapData\n\tcallba ClearVariablesOnEnterMap' in home,'entry after map load')
    req('call RunMapScript\n\tcall Joypad' in home,'script before joypad sample')
    req('jp nz,.moveAhead' in home,'scene only at step boundary')
    sign=(root/'engine/overworld/map_name_sign.asm').read_text()
    for _,key,short,name in ROOMS:
        req(len(name)<=18,'popup width '+name)
        req(f'cp JOHTO_{key}_LOCAL_ID\n    jp z, .johtoLeague{short}384G' in sign,'physical popup dispatch '+name)
        req(f'.johtoLeague{short}384G\n    ld hl, .JohtoLeague{short}384GName\n    ld b, 0\n    ret' in sign,'physical popup pointer '+name)
        req(f'.JohtoLeague{short}384GName: db "{name}@"' in sign,'popup name '+name)
    req('cp JOHTO_INDIGO_PLATEAU_POKECENTER_1F_LOCAL_ID\n    jp z, .johtoIndigo384C' in sign,'lobby popup identity')
    req('jp JohtoLeagueEntryScene384G' in text,'map script hookup')
    req('.checkReturn' not in scene and 'and D_DOWN' not in scene and 'ld a, e ; original open metatile' not in scene,'manual shutter reopening forbidden')
    req('call JohtoLeagueSceneBit384H\n    ld a, [hl]\n    and c\n    ret nz' in arm,'one-time persistent entry guard')
    req(scene.index('call JohtoLeagueMarkEntry384H')<scene.index('call JohtoLeagueReplaceGate384G'),'save shutter before redraw')
    restore=text.split('JohtoLeagueRestoreGates384H::',1)[1].split('JohtoLeagueArmEntry384G::',1)[0]
    req('cp MAP_REGION_JOHTO\n    ret nz' in restore and 'cp 5\n    ret nc' in restore and 'and c\n    ret z\n    call JohtoLeagueGateInfo384G\n    ld [hl], d' in restore,'restore persistent shutter before view')
    req('or c\n    ld [hl], a' in text.split('JohtoLeagueMarkEntry384H:',1)[1].split('JohtoLeagueReset384H::',1)[0],'persist entrance bit')
    req('and %11000000\n    ld [hl], a' in text.split('JohtoLeagueReset384H::',1)[1].split('JohtoLeagueRestoreGates384H::',1)[0],'reset only owned event bits')
    req('cp JOHTO_INDIGO_PLATEAU\n    jr z, .resetLeague384H' in clear and '.resetLeague384H\n    callab JohtoLeagueReset384H\n    jr .arm380D' in clear,'lobby reset hookup')
    roof=(root/'engine/johto_south_roofs_269.asm').read_text()
    req('callab JohtoLeagueRestoreGates384H\n    jp JohtoSouthRoofAfterTilesetLoad' in roof,'pre-view shutter restore hook')
    req('call LoadTileBlockMap\n\tcall LoadTilesetTilePatternData\n\tcall LoadCurrentMapView' in home and 'callba JohtoSouthTilesetGfxFinalizer270' in home,'restore after block load before draw')
    events=(root/'constants/event_constants.asm').read_text()
    for i,key in enumerate(('WILL','KOGA','BRUNO','KAREN','LANCE','HALL')):
        req(re.search(r'const EVENT_JOHTO_LEAGUE_'+key+r'_ENTRY_DONE\s+; current '+f'{8+i:03X}',events),'scene event ownership '+key)
    for n,_,_,_ in ROOMS[:5]:
        req(f'Johto{n}384EBlocks:: INCBIN "data/johto_league_stage/{n}.gold.original.blk"' in text,'live native north shutter '+n)
        req(f'Johto{n}384EMasks:: INCBIN "data/johto_league_stage/{n}.gold.entry_384h_masks.bin"' in text and f'Johto{n}ClosedMasks384G:: INCBIN "data/johto_league_stage/{n}.gold.locked_384h_masks.bin"' in text,'live entry/locked masks '+n)


def audit(root=ROOT,reference=None):
    root=Path(root);c=json.loads((root/STAGE/'source_contract.json').read_text());check_wiring(root)
    return sum(check_room(root,m,reference) for m in c['rooms'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--reference-root',default=os.environ.get('RPP_MAP_REFERENCE_ROOT'));a=p.parse_args()
    print(f'PASS: {audit(a.root,a.reference_root)} entry lanes; five native locked rooms, persistent scenes, six distinct bottom signs')
