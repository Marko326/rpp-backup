from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_mount_mortar_stage_374k_audit import audit

def test_stage_gold_exact_and_reviewed_l_lifecycle():
    assert not audit(ROOT)

def test_mutated_gold_layout_is_rejected():
    path='data/johto_mount_mortar_stage/MountMortar1FOutside.gold.blk'
    b=bytearray((ROOT/path).read_bytes());b[5]^=1
    assert audit(ROOT,overrides={path:bytes(b)})

def test_mutated_warp_role_is_rejected():
    path='data/johto_mount_mortar_stage/MountMortar1FOutside.gold_roles.bin'
    b=bytearray((ROOT/path).read_bytes());b[33*40+3]=1
    assert audit(ROOT,overrides={path:bytes(b)})

def test_accidental_open_route42_rejected():
    path='data/johto_east_runtime_300.asm'
    s=(ROOT/path).read_text().replace('db 5 ; west gate plus all 3 exact Gold Mount Mortar mouths','db 6 ; extra unauthorized cave mouth')
    assert audit(ROOT,overrides={path:s})

def test_premature_active_registration_rejected():
    path='data/johto_stable_id_slots.asm'
    s=(ROOT/path).read_text().replace('ASSERT NUM_JOHTO_ACTIVE_MAPS == 74','ASSERT NUM_JOHTO_ACTIVE_MAPS == 75',1)
    assert s!=(ROOT/path).read_text()
    assert audit(ROOT,overrides={path:s})
