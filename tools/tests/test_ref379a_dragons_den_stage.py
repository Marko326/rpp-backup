from pathlib import Path
import os
import pytest
from tools.johto_dragons_den_379a_stage import audit, STAGE, CONTRACT

ROOT = Path(__file__).resolve().parents[2]


def test_frozen_resources():
    assert not audit(ROOT)


def test_independent_gold():
    gold = os.environ.get('GOLD_SOURCE_ROOT')
    if not gold:
        pytest.skip('Gold source not supplied')
    assert not audit(ROOT, Path(gold))


@pytest.mark.parametrize('name', ['DragonsDen1F', 'DragonsDenB1F'])
@pytest.mark.parametrize('suffix', ['.gold.blk', '.gold_roles.bin'])
def test_corrupt_physical_data(name, suffix):
    p = STAGE / (name + suffix)
    b = (ROOT / p).read_bytes()
    assert any('original' in e for e in audit(ROOT, overrides={str(p): bytes([b[0]^1])+b[1:]}))


def test_corrupt_manifest():
    s = (ROOT / CONTRACT).read_text().replace('PALETTE_NITE', 'PALETTE_DARK')
    assert 'frozen Dragon Den Gold contract drift' in audit(ROOT, overrides={str(CONTRACT): s})


def test_missing_activation():
    p = 'data/johto_stable_id_slots.asm'
    lines = (ROOT / p).read_text().splitlines()
    i = next(i for i, l in enumerate(lines) if '; $60-$6f' in l)
    row, comment = lines[i].split(';', 1)
    cells = row.strip()[3:].split(',')
    cells[4] = ' JOHTO_INVALID_ACTIVE_SLOT'
    lines[i] = '\tdb ' + ','.join(cells) + ' ;' + comment
    assert 'DRAGONS_DEN_1F missing active slot' in audit(ROOT, overrides={p:'\n'.join(lines)})


def test_missing_route():
    p = 'engine/johto_pilot_runtime.asm'
    s = (ROOT / p).read_text().replace('    db MAP_REGION_JOHTO, JOHTO_BLACKTHORN_CITY_LOCAL_ID, 2, MAP_REGION_JOHTO, JOHTO_DRAGONS_DEN_1F_LOCAL_ID\n','',1)
    assert 'Dragon Den exact directed routes' in audit(ROOT, overrides={p:s})


def test_wrong_town_warp():
    p = 'data/johto_blackthorn_runtime_326.asm'
    s = (ROOT / p).read_text().replace('db 1, 20, 0, JOHTO_REGISTERED_WARP_SELECTOR','db 1, 21, 0, JOHTO_REGISTERED_WARP_SELECTOR',1)
    assert 'Blackthorn exact entrance ordinal' in audit(ROOT, overrides={p:s})


@pytest.mark.parametrize('path,old,new', [
    ('engine/johto_violet_field_skills.asm','callab JohtoDragonsDenWaterAhead379B','nop'),
    ('engine/overworld/johto_whirlpool_376a.asm','db 10, 20','db 11, 20'),
    ('engine/johto_escape_374g.asm','FLYWARP_DATA JOHTO_BLACKTHORN_CITY_WIDTH, 2, 20','FLYWARP_DATA JOHTO_BLACKTHORN_CITY_WIDTH, 1, 20'),
    ('engine/johto_pilot_runtime.asm','jp z, JohtoDragonsDenDownCarpet379B','jp nz, JohtoDragonsDenDownCarpet379B'),
])
def test_live_hook_corruption(path,old,new):
    text=(ROOT/path).read_text()
    assert old in text
    assert audit(ROOT, overrides={path:text.replace(old,new)})


def test_crystal_asset_and_shrine_exit_corruption():
    p=STAGE/'DragonsDenB1F.crystal_roles.bin'
    b=(ROOT/p).read_bytes()
    assert any('Crystal asset drift' in e for e in audit(ROOT, overrides={str(p):bytes([b[0]^1])+b[1:]}))
    p=STAGE/'REF379C_DragonShrine_runtime.asm'
    s=(ROOT/p).read_text().replace('db 9, 5, 1,','db 8, 5, 1,')
    assert 'Crystal shrine exit carpets' in audit(ROOT, overrides={str(p):s})


def test_warp_lookup_uses_full_table_end():
    text=(ROOT/'engine/johto_pilot_runtime.asm').read_text()
    from tools.johto_warp_field_entry_gate import registered_routes
    assert len(registered_routes(text)) == 264
    lookup=text.split('JohtoPilotResolveRegisteredWarp::',1)[1].split('JohtoPilotMapProfiles::',1)[0]
    assert 'ld d, JOHTO_REGISTERED_WARP_COUNT' not in lookup
    assert 'ld a, h\n    cp HIGH(JohtoRegisteredWarpRoutesEnd)' in lookup
    assert 'ld a, l\n    cp LOW(JohtoRegisteredWarpRoutesEnd)\n    jp z, SoftReset' in lookup
    assert '.skipFour\n    inc hl ; source ID\n.skipThree\n    inc hl ; ordinal\n    inc hl ; dest region\n    inc hl ; dest ID\n    jp .loop' in lookup
