#!/usr/bin/env python3
"""REF-374G ESCAPE-01 structural / source-route / flag-mask checks (not an emulator)."""
from __future__ import annotations
try:
    from .rpp_version import version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import version_at_least
import argparse
from pathlib import Path
import re

MAPS = (
    'JOHTO_ILEX_FOREST_LOCAL_ID',
    'JOHTO_UNION_CAVE_1F_LOCAL_ID', 'JOHTO_UNION_CAVE_B1F_LOCAL_ID',
    'JOHTO_UNION_CAVE_B2F_LOCAL_ID',
    'JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID', 'JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID',
    'JOHTO_BURNED_TOWER_1F_LOCAL_ID', 'JOHTO_BURNED_TOWER_B1F_LOCAL_ID',
)
ENTRIES = {
    ('JOHTO_ILEX_AZALEA_GATE_LOCAL_ID', 'JOHTO_ILEX_FOREST_LOCAL_ID'),
    ('JOHTO_ROUTE34_ILEX_GATE_LOCAL_ID', 'JOHTO_ILEX_FOREST_LOCAL_ID'),
    ('JOHTO_ROUTE_32_LOCAL_ID', 'JOHTO_UNION_CAVE_1F_LOCAL_ID'),
    ('JOHTO_ROUTE_33_LOCAL_ID', 'JOHTO_UNION_CAVE_1F_LOCAL_ID'),
    ('JOHTO_RUINS_OF_ALPH_LOCAL_ID', 'JOHTO_UNION_CAVE_B1F_LOCAL_ID'),
    ('JOHTO_AZALEA_TOWN_LOCAL_ID', 'JOHTO_SLOWPOKE_WELL_B1F_LOCAL_ID'),
    ('JOHTO_ECRUTEAK_CITY_LOCAL_ID', 'JOHTO_BURNED_TOWER_1F_LOCAL_ID'),
}
EVENTS = ['MAGIC_A','MAGIC_B','UNION_A','UNION_B','UNION_C','ILEX_A','ILEX_B','WELL','TOWER']
COORDS = [
    'JOHTO_ROUTE_32_WIDTH, 80, 6', 'JOHTO_ROUTE_33_WIDTH, 10, 11',
    'JOHTO_RUINS_OF_ALPH_WIDTH, 20, 6', 'JOHTO_RUINS_OF_ALPH_WIDTH, 28, 6',
    'JOHTO_SOUTH_AZALEATOWN_WIDTH, 10, 2', 'JOHTO_SOUTH_AZALEATOWN_WIDTH, 11, 2',
    'JOHTO_SOUTH_ROUTE34_WIDTH, 37, 13', 'JOHTO_SOUTH_ROUTE34_WIDTH, 37, 14',
    'JOHTO_SOUTH_AZALEATOWN_WIDTH, 8, 31', 'JOHTO_ECRUTEAK_WIDTH, 6, 5'
]

def audit(root: Path) -> list[str]:
    read = lambda name: (root/name).read_text()
    code=read('engine/johto_escape_374g.asm')
    constants=read('constants/event_constants.asm')
    runtime=read('engine/johto_pilot_runtime.asm')
    helper=read('engine/fly_town_map_helpers.asm')
    items=read('engine/items/items.asm')
    main=read('main.asm')
    errors=[]
    ck=lambda ok,desc: errors.append(desc) if not ok else None
    ck('INCLUDE "engine/johto_escape_374g.asm"' in main,'floating ROMX helper not included')
    ck('SECTION "REF374G Johto Eight-Map Escape", ROMX' in code,'escape helper no ROMX section')
    ck(version_at_least(read('data/game_version.asm'), 'REF-374G'), 'wrong development version')
    for name in EVENTS:
        sym='EVENT_JOHTO_ESCAPE_'+name
        ck(re.search(r'(?m)^\s*const '+sym+r'\s',constants) is not None,'unreserved '+sym)
    for sym,expected in [('MAGIC_A',6),('MAGIC_B',0),('UNION_A',1),('UNION_B',2),('UNION_C',3),('ILEX_A',4),('ILEX_B',5),('WELL',6),('TOWER',7)]:
        ck(f'ASSERT (EVENT_JOHTO_ESCAPE_{sym} % 8) == {expected}' in code,'wrong event slot '+sym)
    ck('push hl\n    push bc\n    push de\n    ld d, c\n    ld e, [hl]\n    callab JohtoEscapeRememberOutdoorSource374G\n    pop de\n    pop bc\n    pop hl' in runtime,
       'registered warp must pass source D / target E and restore DE, BC, HL')
    ck('callab JohtoEscapeIsTarget374G' in items and 'callab JohtoEscapeAllowed374G' in items,
       'Dig/Rope eligibility does not use safe map/anchor check')
    ck('ld a, [wCurMapTileset]\n\tld b,a' in items,'Kanto tileset eligibility overwritten')
    special=helper.split('TryLoadSpecialFlyWarpData::',1)[-1].split('SpecialFlyWarpData:',1)[0]
    ck('callab JohtoEscapeIsTarget374G' in special and
       'callab JohtoEscapeAllowed374G' in special and
       'jp nc, SoftReset' in special and
       'callab JohtoEscapeApply374G' in special and
       special.index('callab JohtoEscapeIsTarget374G') < special.index('callab JohtoIcePathEscapeAllowed368D'),
       'special-warp fails open or has wrong dispatch')
    ck('callab JohtoDarkCaveEscapeAllowed365' in items and 'callab JohtoIcePathEscapeAllowed368D' in items and
       'callab JohtoDarkCaveApplyEscape365' in special and 'callab JohtoIcePathApplyEscape368D' in special,
       'existing Dark Cave / Ice Path Dig route damaged')
    ismap=code.split('JohtoEscapeIsTarget374G::',1)[-1].split('JohtoEscapeAllowed374G::',1)[0]
    for sym in MAPS:
        ck('cp '+sym in ismap,'target map omitted: '+sym)
    ck('cp JOHTO_RUNTIME_MAP_HANDLE' in ismap and 'cp MAP_REGION_JOHTO' in ismap,
       'Kanto / bad-map isolation missing')
    remember=code.split('JohtoEscapeRememberOutdoorSource374G::',1)[-1].split('JohtoEscapeIsTarget374G::',1)[0]
    ck('ld a, c' not in remember and remember.count('ld a, d') == 8,
       'entry helper reads volatile C instead of Bankswitch-safe D')
    for src, dst in ENTRIES:
        ck('cp '+src in remember and 'cp '+dst in remember,'outdoor origin missing: '+src)
        ck(f'db MAP_REGION_JOHTO, {src}, ' in runtime and f'MAP_REGION_JOHTO, {dst}' in runtime,
           'registered outdoor warp missing: '+src+' -> '+dst)
    ck('ld a, [wWarpedFromWhichWarp]' in remember and
       'cp 3 ; Ruins outside north' in remember and 'cp 4 ; Ruins outside south' in remember,
       'Ruins two independent mouths collapsed')
    ck('and $cf' in remember and 'and $f1' in remember and 'and $bf' in remember and 'and $7f' in remember,
       'save bit-group writes no longer preserve other events')
    ck('set 6, [hl]' in remember and 'set 0, [hl]' in remember and
       'JOHTO_ESCAPE_MAGIC_A_BYTE' in remember and 'JOHTO_ESCAPE_MAGIC_B_BYTE' in remember,
       'fresh valid-entrance save signatures missing')
    ck('ret z ; the old exterior is authoritative on return stairs' in remember and
       'cp JOHTO_SLOWPOKE_WELL_B2F_LOCAL_ID\n    ret z' in remember and
       'cp JOHTO_BURNED_TOWER_B1F_LOCAL_ID\n    ret z' in remember,
       'internal stair/return overwrites outdoor source')
    allowed=code.split('JohtoEscapeAllowed374G::',1)[-1].split('JohtoEscapeApply374G::',1)[0]
    ck('call JohtoEscapeIsTarget374G' in allowed and 'bit 6, a' in allowed and 'bit 0, a' in allowed,
       'old save or out-of-scope map can pass without signature')
    ck('and $0e' in allowed and 'cp $0a' in allowed and 'and $30' in allowed and
       'cp $10' in allowed and 'cp $20' in allowed and
       'and $40' in allowed and 'and $80' in allowed,
       'invalid/zero entrance not rejected')
    apply=code.split('JohtoEscapeApply374G::',1)[-1]
    ck('call JohtoEscapeAllowed374G' in apply and 'jp nc, SoftReset' in apply,
       'invalid midway state falls to last center')
    ck(apply.count('FLYWARP_DATA ') == len(COORDS) + 3 + 4 + 1 + 2 + 3 + 1 + 1 + 1 + 1 + 5 + 1,'wrong landing count')
    ck('FLYWARP_DATA 10, 6, 7' in apply and 'FLYWARP_DATA 10, 13, 9' in apply and 'FLYWARP_DATA 10, 13, 10' in apply and 'ld a, JOHTO_ROUTE_26_LOCAL_ID' in apply and 'ld a, JOHTO_ROUTE_23_LOCAL_ID' in apply and 'and $3f\n    or b\n    ld [hl], a' in code, 'Victory Road three outdoor landings and save-bit isolation')
    ck('FLYWARP_DATA JOHTO_VIOLET_CITY_WIDTH, 6, 23' in apply and '.sprout387A\n    ld a, JOHTO_VIOLET_CITY_LOCAL_ID\n    ld hl, .sproutData387A\n    jp .land' in apply, 'Sprout Tower safe landing')
    ck('FLYWARP_DATA JOHTO_ECRUTEAK_WIDTH, 8, 37' in apply and '.tin388A\n    ld a, JOHTO_ECRUTEAK_CITY_LOCAL_ID\n    ld hl, .tinData388A\n    jp .land' in apply, 'Tin Tower safe landing')
    ck('FLYWARP_DATA JOHTO_OLIVINE_CITY_WIDTH, 28, 29' in apply and '.lighthouse389A\n    ld a, JOHTO_OLIVINE_CITY_LOCAL_ID\n    ld hl, .lighthouseData389A\n    jp .land' in apply, 'Lighthouse safe landing')
    ck('FLYWARP_DATA JOHTO_BLACKTHORN_CITY_WIDTH, 2, 20' in apply, 'Dragon Den safe landing')
    for coord in ('40, 6, 26', '40, 6, 36'):
        ck('FLYWARP_DATA '+coord in apply, 'Tohjo exact landing '+coord)
    ck('and $c7\n    or b\n    ld [hl], a' in code and 'and $38\n    cp $28\n    jr z, .allow\n    cp $30\n    jr nz, .deny' in code, 'Tohjo invalid origin or unrelated bits modified')
    for coord in COORDS:
        ck('FLYWARP_DATA '+coord in apply,'missing / changed safe landing '+coord)
    ck('ld [wCurLocalMapID], a' in apply and 'ld [wDestinationMap], a' in apply and
       'ld [wCurRegion], a' in apply and 'ld c, 6' in apply,
       'special warp region/local/position payload incomplete')
    # Verify all user-specified role-grid landings actually are FLOOR (0).
    for map_name,width,x,y in [('AzaleaTown',40,2,10),('AzaleaTown',40,2,11),('AzaleaTown',40,31,8),
                               ('Route34',20,13,37),('Route34',20,14,37),('Route33',20,11,10),('EcruteakCity',40,5,6),
                               ('BlackthornCity',40,20,2),('EcruteakCity',40,37,8),('OlivineCity',40,29,28)]:
        fp=root/f'maps/johto_pilot/{map_name}.roles.bin'
        if not fp.exists():fp=root/f'maps/johto_pilot/{map_name}.blocked_mask.bin'
        roles=fp.read_bytes()
        ck(y*width+x<len(roles) and roles[y*width+x]==0,'unsafe landing role '+map_name+f' ({x},{y})')
    return errors

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',default='.')
    a=p.parse_args();errors=audit(Path(a.root))
    for e in errors: print('FAIL',e)
    if errors:raise SystemExit(1)
    print('PASS REF-374G ESCAPE-01: 8 maps, 10 safe landings, 9 reserved flags, 2 signatures, correct special warp')
