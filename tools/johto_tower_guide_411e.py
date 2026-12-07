#!/usr/bin/env python3
"""Execute the actual small 411E sprite-init ASM subset, not the GB CPU.
Checks map-relative projection, initialized sprite state, call order and gate
bike dispatch. Existing path audit covers collision/route endpoints separately.
"""
import json
import re
from pathlib import Path
from johto_tower_guide_411c import ROOT, ST, audit as audit_paths

GATE='JOHTO_ROUTE_40_BATTLE_TOWER_GATE_LOCAL_ID'
CASES=(('lobby', (7,7),(7,6),0xd0,(64,44)),
       ('elevator entry',(1,3),(1,2),0xd3,(64,44)),
       ('elevator exit',(1,2),(2,2),0xd0,(80,60)),
       ('hallway entry',(11,1),(11,2),0xd0,(64,76)))
ZERO_FIELDS=('Sprite01YStepVector','Sprite01XStepVector','Sprite01IntraAnimFrameCounter',
             'Sprite01AnimFrameCounter','hSpriteAnimFrameCounter')

def instructions(s):
    return [ln.split(';',1)[0].strip() for ln in s.splitlines() if ln.split(';',1)[0].strip()]

def execute_init(body, initial):
    """Fail closed on unknown instructions; use LR35902 8-bit arithmetic."""
    mem=dict(initial); r={'a':0,'b':0}
    def value(arg):
        if arg in r:return r[arg]
        if arg.startswith('['):return mem[arg[1:-1]]
        return int(arg.replace('$','0x'),0)
    for ins in instructions(body):
        op,*parts=ins.split(None,1);arg=parts[0] if parts else ''
        if op=='ld':
            dst,src=arg.split(', ');v=value(src)
            if dst in r:r[dst]=v
            elif dst.startswith('['):mem[dst[1:-1]]=v
            else:raise AssertionError(ins)
        elif op=='sub':r['a']=(r['a']-value(arg))&255
        elif op=='add':r['a']=(r['a']+value(arg))&255
        elif op=='and':r['a']&=value(arg)
        elif ins=='xor a':r['a']=0
        elif ins=='swap a':r['a']=((r['a']<<4)|(r['a']>>4))&255
        elif ins=='dec a':r['a']=(r['a']-1)&255
        elif ins=='ret':return mem
        else:raise AssertionError('unsupported ASM '+ins)
    raise AssertionError('initializer did not return')

def audit_init(code):
    start=code.split('JohtoTowerGuideStartPair:\n',1)[1].split('JohtoTowerGuideInitPairSprite:\n',1)[0]
    seq=instructions(start)
    assert seq[:8]==['ld a, [Sprite01SpriteImageBaseOffset]','and a','jp z, JohtoTowerGuideAbort',
                     'push hl','push de','call JohtoTowerGuideInitPairSprite','pop de','pop hl'], 'actor init and register preservation must precede buffer setup'
    assert seq.index('call JohtoTowerGuideInitPairSprite') < seq.index('ld [wNPCMovementScriptSpriteOffset], a')
    assert seq.index('call JohtoTowerGuideInitPairSprite') < seq.index('call DecodeRLEList')
    body=code.split('JohtoTowerGuideInitPairSprite:\n',1)[1].split('JohtoTowerGuidePairReady:',1)[0]
    results={}
    for name,p,n,standing,xy in CASES:
        # A newly loaded actor has zero pixels; subsequent starts can have stale values.
        for garbage in (0,0xff,0x53):
            for slot in (2,4):
                mem={k:garbage for k in ZERO_FIELDS+('Sprite01YPixels','Sprite01XPixels','Sprite01FacingDirection','Sprite01SpriteImageIdx','Sprite01MovementStatus','Sprite01YDisplacement','Sprite01XDisplacement')}
                mem.update(wXCoord=p[0],wYCoord=p[1],Sprite01MapX=n[0]+4,Sprite01MapY=n[1]+4,wMapSpriteData=standing,Sprite01SpriteImageBaseOffset=slot)
                got=execute_init(body,mem)
                face=(standing&3)*4
                assert (got['Sprite01XPixels'],got['Sprite01YPixels'])==xy,(name,'screen start',got)
                assert all(got[k]==0 for k in ZERO_FIELDS),(name,'stale animation')
                assert got['Sprite01FacingDirection']==face and got['Sprite01SpriteImageIdx']==(slot-1)*16+face,name
                assert got['Sprite01MovementStatus']==1 and got['Sprite01YDisplacement']==got['Sprite01XDisplacement']==8,name
                assert all(got[k]==mem[k] for k in ('wXCoord','wYCoord','Sprite01MapX','Sprite01MapY','Sprite01SpriteImageBaseOffset','wMapSpriteData')),name
        results[name]=xy
    return results

def audit_bike(root, relief=None):
    root=Path(root)
    text=relief if relief is not None else (root/'home/rom0_relief_349.asm').read_text()
    code=text.split('IsBikeRidingAllowed::',1)[1].split('\n.legacyBike\n',1)[0]
    seq=instructions(code)
    assert seq[:7]==['ld a, [wCurMap]','cp JOHTO_RUNTIME_MAP_HANDLE','jp nz, .legacyBike','ld a, [wCurRegion]','dec a','jp nz, .legacyBike','ld a, [wCurLocalMapID]']
    i=seq.index('cp '+GATE) if 'cp '+GATE in seq else -1
    assert i>6 and seq[i+1]=='jp z, .allowed', 'Crystal gate needs exact stable-ID permission'
    assert text.split('\n.allowed\n',1)[1].startswith('\tscf\n\tret'), 'bike carry return'
    for bad in ('JOHTO_BATTLE_TOWER_1F_LOCAL_ID','JOHTO_BATTLE_TOWER_ELEVATOR_LOCAL_ID','JOHTO_BATTLE_TOWER_HALLWAY_LOCAL_ID','JOHTO_BATTLE_TOWER_BATTLE_ROOM_LOCAL_ID','JOHTO_ROUTE_35_NATIONAL_PARK_GATE_LOCAL_ID','JOHTO_ROUTE_36_NATIONAL_PARK_GATE_LOCAL_ID'):
        assert not re.search(r'cp '+bad+r'\s+(?:jp|jr) z, \.allowed',code),bad
    tiles=(root/'data/bike_riding_tilesets.asm').read_text()
    assert 'JOHTO_GATE' not in tiles and 'JOHTO_PARK_GATE' not in tiles and 'JOHTO_BATTLE_TOWER_LOBBY' not in tiles and 'JOHTO_BATTLE_TOWER_OUTSIDE' in tiles
    c=json.loads((root/'tools/johto_gate_music_bike_contracts.json').read_text())['crystal_fixed_music_gates']
    assert c==[dict(id=GATE,crystal_map='Route40BattleTowerGate',crystal_environment='GATE',bike_allowed=True,music='MUSIC_ROUTE_36',sources=['JOHTO_ROUTE_40_LOCAL_ID','JOHTO_BATTLE_TOWER_OUTSIDE_LOCAL_ID'])]
    rt=(root/'engine/johto_pilot_runtime.asm').read_text()
    sources=set(re.findall(r'db MAP_REGION_JOHTO, (JOHTO_\w+_LOCAL_ID), \d+, MAP_REGION_JOHTO, '+GATE+r'\b',rt))
    assert sources==set(c[0]['sources']),sources
    gsc=(root/'engine/menu/options_menu.asm').read_text()
    assert 'db MUSIC_GBP_GSC_ROUTE36 ; Tower Gate' in gsc and 'db MUSIC_GBP_GSC_BATTLE_TOWER_THEME ; Tower Outside' in gsc
    return True

def audit(root=ROOT):
    root=Path(root)
    pixels=audit_init((root/ST/'guide.asm').read_text())
    audit_bike(root)
    paths=audit_paths(root)
    return pixels, sum(paths.values())

if __name__=='__main__':
    pixels,steps=audit();print('PASS_SOURCE_EXECUTED_INIT',pixels,'paired steps',steps,'Crystal gate bike contract PASS')
