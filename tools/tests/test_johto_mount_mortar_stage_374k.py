from pathlib import Path
import sys
import os
import re
from tools.rpp_version import replace_active_db
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from johto_mount_mortar_stage_374k_audit import audit

def test_stage_gold_exact_and_reviewed_l_lifecycle():
    gold = os.environ.get("GOLD_SOURCE_ROOT") or os.environ.get("JOHTO_GOLD_SOURCE")
    assert not audit(ROOT, Path(gold) if gold else None)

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
    text=(ROOT/path).read_text()
    s,n=re.subn(r'(?m)^ASSERT NUM_JOHTO_ACTIVE_MAPS == ([0-9]+)$',lambda m:f'ASSERT NUM_JOHTO_ACTIVE_MAPS == {int(m[1])+1}',text)
    assert n==1
    assert s!=(ROOT/path).read_text()
    assert audit(ROOT,overrides={path:s})


def test_rejects_wrong_exterior_coordinate_with_correct_comment():
    path='data/johto_east_runtime_300.asm'
    text=(ROOT/path).read_text()
    old='db 5, 10, 0, JOHTO_REGISTERED_WARP_SELECTOR'
    assert text.count(old)==1
    assert 'L Route42 must add exactly three Gold exterior mouths' in audit(ROOT,overrides={path:text.replace(old,'db 5, 11, 0, JOHTO_REGISTERED_WARP_SELECTOR')})


def test_rejects_legal_pre_activation_version_on_live_runtime():
    path='data/game_version.asm'
    text=(ROOT/path).read_text()
    bad=replace_active_db(text,'db "REF-374J@"')
    assert 'K stage may not silently enable live routes' in audit(ROOT,overrides={path:bad})


def test_rejects_missing_descriptor_despite_unchanged_count():
    path='data/johto_pilot_source_resources.asm'
    text=(ROOT/path).read_text()
    old='db MAP_REGION_JOHTO, JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID, 20, 18'
    assert text.count(old)==1
    assert 'active source/runtime descriptor count or identity mismatch' in audit(ROOT,overrides={path:text.replace(old,'; '+old)})


def test_active_count_contract_allows_consistent_appended_descriptor():
    # Synthetic in-memory table extension, not a new game map or resource.
    from johto_mount_mortar_stage_374k_audit import active_table_contract
    paths=['constants/region_map_constants.asm','data/johto_stable_id_slots.asm',
           'data/johto_pilot_runtime_assets.asm','data/johto_pilot_source_resources.asm']
    overrides={p:(ROOT/p).read_text() for p in paths}
    count,issues=active_table_contract(lambda p:overrides[p],74)
    assert not issues
    for p,pattern in [(paths[0],r'(?m)^(DEF NUM_JOHTO_ACTIVE_MAPS EQU )([0-9]+)$'),
                      (paths[1],r'(?m)^(ASSERT NUM_JOHTO_ACTIVE_MAPS == )([0-9]+)(?=\s*(?:;[^\n]*)?$)'),
                      (paths[2],r'(?m)^(ASSERT NUM_JOHTO_ACTIVE_MAPS == )([0-9]+)(?=\s*(?:;[^\n]*)?$)'),
                      (paths[3],r'(?m)^(DEF JOHTO_PILOT_SOURCE_COUNT EQU )([0-9]+)$')]:
        overrides[p],n=re.subn(pattern,lambda m:m[1]+str(count+1),overrides[p])
        assert n==1
    source='    db MAP_REGION_JOHTO, JOHTO_SYNTHETIC_FUTURE_LOCAL_ID, 5, 5\n    dw SyntheticBlocks\n    db BANK(SyntheticBlocks)\n'
    runtime='SyntheticDescriptor::\n    db JOHTO_SYNTHETIC_FUTURE_LOCAL_ID, JOHTO_DARK_CAVE, 5, 5\n    dw SyntheticBlocks\n    db BANK(SyntheticBlocks)\n'
    overrides[paths[3]]=overrides[paths[3]].replace('JohtoPilotSourceRecordsEnd::',source+'JohtoPilotSourceRecordsEnd::')
    overrides[paths[2]]=overrides[paths[2]].replace('JohtoPilotRuntimeResourceDescriptorsEnd::',runtime+'JohtoPilotRuntimeResourceDescriptorsEnd::')
    new_count,issues=active_table_contract(lambda p:overrides[p],74)
    assert new_count==count+1 and not issues
    overrides[paths[2]]=overrides[paths[2]].replace('JOHTO_SYNTHETIC_FUTURE_LOCAL_ID','JOHTO_WRONG_LOCAL_ID')
    assert 'active source/runtime descriptor count or identity mismatch' in active_table_contract(lambda p:overrides[p],74)[1]



def test_active_table_rejects_conditional_disabled_matching_rows():
    from johto_mount_mortar_stage_374k_audit import active_table_contract
    src='data/johto_pilot_source_resources.asm'
    runtime='data/johto_pilot_runtime_assets.asm'
    overrides={p:(ROOT/p).read_text() for p in (src,runtime)}
    def read(p):
        return overrides[p] if p in overrides else (ROOT/p).read_text()
    assert not active_table_contract(read,74)[1]
    # Disable the same last record in both tables; their regex row counts
    # and identities still agree, but the assembler would omit the record.
    for p,end in [(src,'JohtoPilotSourceRecordsEnd::'),(runtime,'JohtoPilotRuntimeResourceDescriptorsEnd::')]:
        text=overrides[p]
        start=text.index('    db MAP_REGION_JOHTO, JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID,') if p==src else text.index('JohtoWhirlLugiaRuntimeDescriptor376K::')
        stop=text.index(end,start)
        overrides[p]=text[:start]+'IF 0\n'+text[start:stop]+'ENDC\n'+text[stop:]
    issues=active_table_contract(read,74)[1]
    assert 'source active descriptor record syntax/size mismatch' in issues
    assert 'runtime active descriptor record syntax/size mismatch' in issues


def test_active_table_rejects_extra_bytes_and_mismatched_bank():
    from johto_mount_mortar_stage_374k_audit import active_table_contract
    path='data/johto_pilot_runtime_assets.asm'
    text=(ROOT/path).read_text()
    def check(damaged):
        assert damaged!=text
        return active_table_contract(lambda p:damaged if p==path else (ROOT/p).read_text(),74)[1]
    assert not active_table_contract(lambda p:(ROOT/p).read_text(),74)[1]
    assert 'runtime active descriptor record syntax/size mismatch' in check(text.replace('JohtoPilotRuntimeResourceDescriptorsEnd::','    db 0\nJohtoPilotRuntimeResourceDescriptorsEnd::'))
    assert 'runtime active descriptor record syntax/size mismatch' in check(text.replace('db BANK(JohtoWhirlLugiaRuntimeBlocks376K)','db BANK(JohtoPilotNewBarkRuntimeBlocks)',1))
