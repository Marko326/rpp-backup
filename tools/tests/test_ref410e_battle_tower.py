import os, shutil, sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_battle_tower_410e_audit import ROOT, audit

FILES=('maps/johto_pilot/Route40.runtime.blk','maps/johto_pilot/Route40.gold.blk','maps/johto_pilot/Route40.roles.bin','docs/REF410A_BATTLE_TOWER_PREFLIGHT.json','data/johto_battle_tower_stage/runtime/manifest.json','data/johto_west_sea_runtime_299.asm','color/vblank.asm')

def test_crystal_route40_recorded_hashes():
    r=audit(ROOT)
    assert r['status']=='PASS_STATIC_RECORDED_HASHES' and not r['reference_replayed']
    assert r['changed_vs_gold']==34 and r['water_cells']==430
    assert r['rocks']==[(7,11),(6,9),(7,8)] and r['animation_guard']=='tileset-specific'

def test_original_reference_replay():
    ref=os.environ.get('RPP_MAP_REFERENCE_ROOT')
    if not ref: pytest.skip('Gold/Crystal verified reference root required')
    r=audit(ROOT,Path(ref))
    assert r['status']=='PASS_STATIC_REFERENCE' and r['reference_replayed']

@pytest.mark.parametrize('bad', ['layout','collision','animation'])
def test_mutation_rejected(tmp_path,bad):
    for name in FILES:
        target=tmp_path/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,target)
    if bad=='animation':
        p=tmp_path/'color/vblank.asm'; p.write_text(p.read_text().replace('jr z, .afterSea376D','jr nz, .afterSea376D',1))
    else:
        p=tmp_path/('maps/johto_pilot/Route40.runtime.blk' if bad=='layout' else 'maps/johto_pilot/Route40.roles.bin'); b=bytearray(p.read_bytes());b[0]^=1;p.write_bytes(b)
    with pytest.raises(AssertionError): audit(tmp_path)
