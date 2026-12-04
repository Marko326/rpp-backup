"""All 38 explicit Johto Dig/Rope payloads; independent reference + runtime assets.
Static contracts, not execution of a Game Boy ROM.
"""
from pathlib import Path
import os,re,json
import pytest
ROOT=Path(__file__).resolve().parents[2]
COMMON='engine/johto_escape_374g.asm'
DARK='engine/johto_dark_cave_stage2.asm'
ICE='engine/johto_ice_path_escape_368d.asm'
# payload label, original map, map constant, entrance x/y, landing x/y, original target
ROWS=[
(COMMON,'rocketData391A','MahoganyTown','MAHOGANY_TOWN',11,7,11,8,'MAHOGANY_MART_1F'),
(COMMON,'alphData109390A','RuinsOfAlphOutside','RUINS_OF_ALPH_OUTSIDE',14,7,14,8,'RUINS_OF_ALPH_KABUTO_CHAMBER'),
(COMMON,'alphData110390A','RuinsOfAlphOutside','RUINS_OF_ALPH_OUTSIDE',2,29,2,30,'RUINS_OF_ALPH_OMANYTE_CHAMBER'),
(COMMON,'alphData111390A','RuinsOfAlphOutside','RUINS_OF_ALPH_OUTSIDE',16,33,16,34,'RUINS_OF_ALPH_AERODACTYL_CHAMBER'),
(COMMON,'alphData112390A','RuinsOfAlphOutside','RUINS_OF_ALPH_OUTSIDE',2,17,3,18,'RUINS_OF_ALPH_HO_OH_CHAMBER'),
(COMMON,'alphData113390A','RuinsOfAlphOutside','RUINS_OF_ALPH_OUTSIDE',10,13,10,14,'RUINS_OF_ALPH_INNER_CHAMBER'),
(COMMON,'lighthouseData389A','OlivineCity','OLIVINE_CITY',29,27,29,28,'OLIVINE_LIGHTHOUSE_1F'),
(COMMON,'tinData388A','EcruteakCity','ECRUTEAK_CITY',37,7,37,8,'TIN_TOWER_1F'),
(COMMON,'sproutData387A','VioletCity','VIOLET_CITY',23,5,23,6,'SPROUT_TOWER_1F'),
(COMMON,'silverData385C','SilverCaveOutside','SILVER_CAVE_OUTSIDE',18,11,18,12,'SILVER_CAVE_ROOM_1'),
(COMMON,'tohjoWestData380C','Route27','ROUTE_27',26,5,26,6,'TOHJO_FALLS'),
(COMMON,'tohjoEastData380C','Route27','ROUTE_27',36,5,36,6,'TOHJO_FALLS'),
(COMMON,'victoryData383C','Route26','ROUTE_26',7,5,7,6,'VICTORY_ROAD_GATE'),
(COMMON,'victoryNorthData383E','Route23','ROUTE_23',9,13,9,13,'VICTORY_ROAD'),
(COMMON,'victoryNorthRightData383F','Route23','ROUTE_23',10,13,10,13,'VICTORY_ROAD'),
(COMMON,'dragonData379B','BlackthornCity','BLACKTHORN_CITY',20,1,20,2,'DRAGONS_DEN_1F'),
(COMMON,'mortarWestData','Route42','ROUTE_42',10,5,10,6,'MOUNT_MORTAR_1F_OUTSIDE'),
(COMMON,'mortarCenterData','Route42','ROUTE_42',28,9,28,10,'MOUNT_MORTAR_1F_OUTSIDE'),
(COMMON,'mortarEastData','Route42','ROUTE_42',46,7,46,8,'MOUNT_MORTAR_1F_OUTSIDE'),
(COMMON,'route32Data','Route32','ROUTE_32',6,79,6,80,'UNION_CAVE_1F'),
(COMMON,'route33Data','Route33','ROUTE_33',11,9,11,10,'UNION_CAVE_1F'),
(COMMON,'ruinsNorthData','RuinsOfAlphOutside','RUINS_OF_ALPH_OUTSIDE',6,19,6,20,'UNION_CAVE_B1F'),
(COMMON,'ruinsSouthData','RuinsOfAlphOutside','RUINS_OF_ALPH_OUTSIDE',6,27,6,28,'UNION_CAVE_B1F'),
(COMMON,'azaleaIlexData','AzaleaTown','AZALEA_TOWN',2,10,2,10,'ILEX_FOREST_AZALEA_GATE'),
(COMMON,'azaleaIlexData','AzaleaTown','AZALEA_TOWN',2,11,2,11,'ILEX_FOREST_AZALEA_GATE'),
(COMMON,'route34Data','Route34','ROUTE_34',13,37,13,37,'ROUTE_34_ILEX_FOREST_GATE'),
(COMMON,'route34Data','Route34','ROUTE_34',14,37,14,37,'ROUTE_34_ILEX_FOREST_GATE'),
(COMMON,'azaleaWellData','AzaleaTown','AZALEA_TOWN',31,7,31,8,'SLOWPOKE_WELL_B1F'),
(COMMON,'ecruteakData','EcruteakCity','ECRUTEAK_CITY',5,5,5,6,'BURNED_TOWER_1F'),
(COMMON,'whirlLandings376M','Route41','ROUTE_41',12,17,12,18,'WHIRL_ISLAND_NW'),
(COMMON,'whirlLandings376M','Route41','ROUTE_41',36,19,36,20,'WHIRL_ISLAND_NE'),
(COMMON,'whirlLandings376M','Route41','ROUTE_41',12,37,12,38,'WHIRL_ISLAND_SW'),
(COMMON,'whirlLandings376M','Route41','ROUTE_41',36,45,36,46,'WHIRL_ISLAND_SE'),
(DARK,'route31Data','Route31','ROUTE_31',34,5,34,6,'DARK_CAVE_VIOLET_ENTRANCE'),
(DARK,'route46Data','Route46','ROUTE_46',14,5,14,6,'DARK_CAVE_VIOLET_ENTRANCE'),
(DARK,'route45Data','Route45','ROUTE_45',2,5,2,6,'DARK_CAVE_BLACKTHORN_ENTRANCE'),
(ICE,'route44Data','Route44','ROUTE_44',56,7,56,8,'ICE_PATH_1F'),
(ICE,'blackthornData','BlackthornCity','BLACKTHORN_CITY',36,9,36,10,'ICE_PATH_1F'),
]
WIDTHS=dict(re.findall(r'DEF\s+(\w+_WIDTH)\s+EQU\s+(\d+)',(ROOT/'constants/region_map_constants.asm').read_text()))

def get_payloads(file,label):
    text=(ROOT/file).read_text()
    # labels are unique in each escape implementation except local labels in other routines
    if file==DARK:text=text.split('JohtoDarkCaveApplyEscape365::',1)[1].split('JohtoStrengthBadgeAllowed374V::',1)[0]
    return re.findall(r'^\s*FLYWARP_DATA\s+(\w+),\s*(\d+),\s*(\d+)',text.split('\n.'+label+'\n',1)[1].split('\n.',1)[0],re.M)

def test_every_explicit_payload_covered():
    expected={(f,l) for f,l,*_ in ROWS}
    assert sum(len(get_payloads(f,l)) for f,l in expected)==len(ROWS)==38
    for f in (COMMON,DARK,ICE):
        assert len(re.findall(r'^\s*FLYWARP_DATA\s+', (ROOT/f).read_text(),re.M))==sum(r[0]==f for r in ROWS)

@pytest.mark.parametrize('file,label,name,const,ix,iy,x,y,target',ROWS)
def test_reference_and_runtime_landing(file,label,name,const,ix,iy,x,y,target):
    vals=get_payloads(file,label)
    payloads=[(int(WIDTHS.get(w,w)),int(px),int(py)) for w,py,px in vals]
    carpet = name in ('Route23', 'Route34') or (name=='AzaleaTown' and ix==2)
    if label == "alphData112390A":
        # Ho-Oh door opens onto a south ledge; fixed escape uses adjacent floor.
        assert (ix,iy,x,y)==(2,17,3,18)
    else:
        assert (x,y)==((ix,iy) if carpet else (ix,iy+1))
    widths={w for w,px,py in payloads if (px,py)==(x,y)}
    assert len(widths)==1
    w=widths.pop()
    # Inspect actual runtime floor representations, not just hard-coded points.
    if name == 'SilverCaveOutside':
        d=ROOT/'data/johto_silver_cave_stage'
        g=(d/f'{name}.gold_roles.bin').read_bytes()
        assert g[y*2*w+x]==0
        runtime=(d/f'{name}.gold.blk').read_bytes()
    elif name in ('Route23','Route26','Route27'):
        d=ROOT/f'data/johto_{name.lower()}_stage'
        if name=='Route23':
            g=(d/'Route23.gold_roles.bin').read_bytes();mask=(d/'Route23.move_masks.bin').read_bytes()
            assert g[y*2*w+x]==3 and mask[y*2*w+x]&8 and not mask[y*2*w+x]&4
            runtime=(d/'Route23.gold.blk').read_bytes()
        else:
            g=(d/f'{name}.crystal_roles.bin').read_bytes();assert g[y*2*w+x]==0
            runtime=(d/f'{name}.runtime.blk').read_bytes()
            source=(d/f'{name}.crystal.blk').read_bytes()
            assert runtime[y//2*w+x//2]==source[y//2*w+x//2]
    else:
        d=ROOT/'maps/johto_pilot';runtime=(d/f'{name}.runtime.blk').read_bytes()
        grid=d/f'{name}.roles.bin'
        if not grid.exists():grid=d/f'{name}.blocked_mask.bin'
        if grid.exists():assert grid.read_bytes()[y*2*w+x]==0
        else:
            # Legacy Johto native outdoor tile collision uses bottom-left tile of the quadrant.
            blocks=(ROOT/'gfx/blocksets/johto.bst').read_bytes();tile=blocks[runtime[y//2*w+x//2]*16+y%2*8+x%2*2+4]
            assert tile in (ROOT/'gfx/tilesets/johto.tilecoll').read_bytes().split(b'\xff')[0]
    h=len(runtime)//w
    assert len(runtime)==w*h and 0<=x<2*w and 0<=y<2*h
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref:pytest.skip('runtime checks passed; independent reference unavailable')
    for ed in ('gold','crystal'):
        p=Path(ref)/ed
        dims=re.search(r'map_const\s+'+const+r',\s*(\d+),\s*(\d+)',(p/'constants/map_constants.asm').read_text())
        assert tuple(map(int,dims.groups()))==(w,h)
        events=(p/'maps'/f'{name}.asm').read_text()
        assert re.search(r'warp_event\s+'+str(ix)+r',\s*'+str(iy)+r',\s*'+target+r'\s*,',events)
        if not carpet: assert not re.search(r'warp_event\s+'+str(x)+r',\s*'+str(y)+r',',events)
        ts=re.search(r'^\s*map '+name+r', TILESET_(\w+)',(p/'data/maps/maps.asm').read_text(),re.M).group(1).lower()
        roles=[tuple(t.strip() for t in s.split(',')) for s in re.findall(r'^\s*tilecoll\s+([^;\n]+)',(p/'data/tilesets'/f'{ts}_collision.asm').read_text(),re.M)]
        source=(p/'maps'/f'{name}.blk').read_bytes()
        role=roles[source[y//2*w+x//2]][y%2*2+x%2]
        # Three established southward ledge landings are runtime-walkable
        # and already match ordinary cave exit behavior; do not move them.
        assert role==('WARP_CARPET_LEFT' if carpet and name=='AzaleaTown' else 'WARP_CARPET_DOWN' if carpet else 'HOP_DOWN' if (name,x,y) in {('Route44',56,8),('BlackthornCity',36,10),('Route32',6,80)} else 'FLOOR')


def test_original_dig_warp_and_ilex_lane():
    s=(ROOT/COMMON).read_text()
    for source,target,code in [('AZALEA_TOWN','ILEX_AZALEA_GATE','$10'),('ROUTE_34','ROUTE34_ILEX_GATE','$20')]:
        assert 'cp JOHTO_'+target+'_LOCAL_ID\n    jp z, .ilexOutdoor' in s
        assert 'cp JOHTO_'+source+'_LOCAL_ID\n    ret nz\n    ld b, '+code in s
    assert 'cp 2\n    ret nc\n    add a, a\n    add a, a\n    or $08' in s
    assert 'and $f3\n    or c\n    ld [hl], a\n    jp .storeIlexB' in s
    assert 'bit 3, a\n    ret nz\n    ld a, d' in s
    assert 'and $0c\n    cp $0c' in s and 'ld de, 6\n    add hl, de' in s
    for old in range(256):
        for lane in (0,1):
            new=(old&0xf3)|8|(lane*4)
            assert (new&0xf3)==(old&0xf3)
            assert ((new&12)==12)==bool(lane)
    # Stationary carpet: entry rebuilds standing flag; outward collision
    # is the only route back into the cave/gate. Ordinary step away is legal.
    clear=(ROOT/'engine/overworld/clear_variables.asm').read_text()
    assert 'cp JOHTO_ROUTE23\n    jr z, .arm380D' in clear
    assert 'callba IsPlayerStandingOnWarp' in clear
    home=(ROOT/'home/overworld.asm').read_text()
    for sym in ('JOHTO_AZALEA_TOWN_LOCAL_ID','JOHTO_ROUTE_34_LOCAL_ID'):
        assert 'cp '+sym+'\n    jr z,.armJohtoCarpetArrival' in home
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref: pytest.skip('independent original field-move source unavailable')
    for ed,warpfile in [('gold','home/map.asm'),('crystal','engine/overworld/warp_connection.asm')]:
        p=Path(ref)/ed
        warp=(p/warpfile).read_text()
        assert 'call CheckOutdoorMap\n\tret nz' in warp and 'call CheckIndoorMap\n\tret nz' in warp
        assert 'ld a, [wPrevWarp]\n\tld [wDigWarpNumber], a' in warp
        field=(p/'engine/events/overworld.asm').read_text()
        assert 'ld hl, wDigWarpNumber\n\tld de, wNextWarp' in field
        assert 'newloadmap MAPSETUP_DOOR' in field
        maps=(p/'data/maps/maps.asm').read_text()
        assert 'map IlexForest, TILESET_FOREST, CAVE,' in maps
        assert 'map IlexForestAzaleaGate, TILESET_GATE, GATE,' in maps
        assert 'map Route34IlexForestGate, TILESET_GATE, GATE,' in maps
        movement=(p/'engine/overworld/player_movement.asm').read_text()
        block=movement.split('\n.warps\n',1)[1].split('\n.no_walk',1)[0]
        assert 'cp COLL_DOOR' in block and 'cp COLL_CAVE' in block and 'ld a, DOWN' in block
        assert 'WARP_CARPET' not in block
