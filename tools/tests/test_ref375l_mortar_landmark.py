"""REF-375L: save/continue/Town Map Mt.Mortar landmark consistency.

Source-only review, not ROM/console validation.  Check all three independent
slot-indexed tables, including the unchanged Route42 slot, with fault probes.
"""
from pathlib import Path
import re
import json
import pytest

ROOT = Path(__file__).resolve().parents[2]


def sources():
    return {
        'runtime': (ROOT / 'engine/johto_pilot_runtime.asm').read_text(),
        'fly': (ROOT / 'engine/fly_town_map_helpers.asm').read_text(),
        'browse': (ROOT / 'engine/johto_pilot_town_map_browse.asm').read_text(),
        'menu': (ROOT / 'engine/menu/main_menu.asm').read_text(),
        'version': (ROOT / 'data/game_version.asm').read_text(),
        'contract': (ROOT / 'tools/johto_map_name_sign_contracts.json').read_text(),
        'audit': (ROOT / 'tools/johto_map_name_sign_audit.py').read_text(),
    }


def issues(s):
    result = []
    profiles = s['runtime'].split('JohtoPilotMapProfiles::', 1)[1].split('JohtoPilotMapProfilesEnd::', 1)[0]
    rows = re.findall(r'^\s*johto_map_profile\s+([01]),\s*(\d+),\s*([^,]+),\s*(\d+)\s*;\s*slot\s*(\d+)', profiles, re.M)
    # Slot 0-4 don't all use explicit comments, so also validate total count.
    all_profiles = re.findall(r'^\s*johto_map_profile\s+([01]),\s*(\d+),\s*([^,]+),\s*(\d+)', profiles, re.M)
    if len(all_profiles) != 82:
        result.append('map profile table length changed')
    else:
        for slot in range(70, 74):
            if all_profiles[slot] != ('0', '33', 'MUSIC_DUNGEON2', '0'):
                result.append(f'wrong Mt.Mortar map profile at {slot}')
        for slot in (35, 36):
            if all_profiles[slot][1] != '32':
                result.append(f'Route42 profile changed at {slot}')
    fly = s['fly']
    entries = fly.split('JohtoPilotTownMapEntries::', 1)[1].split('JohtoPilotTownMapEntriesEnd::', 1)[0]
    town_entries = re.findall(r'^\s*db\s+(\d+),\s*(\d+)[^\n]*\n\s*dw\s+(\w+)', entries, re.M)
    if len(town_entries) != 82:
        result.append('Town Map entry count changed')
    else:
        for slot in range(70, 74):
            if town_entries[slot] != ('60', '92', 'JohtoPilotMtMortarName'):
                result.append(f'wrong Mt.Mortar coordinates/name at {slot}')
        if town_entries[36] != ('60', '100', 'JohtoPilotRoute42Name'):
            result.append('Route42 Town Map entry changed')
    idx = fly.split('JohtoPilotTownMapBrowseIndexBySlot:', 1)[1].split('JohtoPilotTownMapBrowseIndexBySlotEnd:', 1)[0]
    browse_indices = []
    for line in idx.splitlines():
        code = line.split(';', 1)[0].strip()
        if code.startswith('db '):
            browse_indices.extend(int(v.strip()) for v in code[3:].split(','))
    if len(browse_indices) != 82:
        result.append('Town Map browse slot count changed')
    else:
        if browse_indices[70:74] != [33] * 4:
            result.append('Mt.Mortar browse index must be 33 in four slots')
        if browse_indices[35:37] != [32, 32]:
            result.append('Route42 browse slots changed')
    browse = s['browse'].split('JohtoBrowseEntries:', 1)[1].split('JohtoBrowseEntriesEnd:', 1)[0]
    landmarks = re.findall(r'^\s*db\s+(\d+),\s*(\d+)[^\n]*\n\s*dw\s+(\w+)', browse, re.M)
    if len(landmarks) != 45 or landmarks[32:34] != [('60', '100', 'JohtoBrowseRoute42Name'), ('60', '92', 'JohtoBrowseMtMortarName')]:
        result.append('Gold browse landmarks 32/33 no longer match')
    if 'JohtoPilotMtMortarName:: db "Mt.Mortar@"' not in fly:
        result.append('Mt.Mortar display name missing')
    contract = json.loads(s['contract'])
    for item in contract['active_maps'][70:74]:
        if item.get('town_map_name') != 'Mt.Mortar' or item.get('name') != 'Mt.Mortar':
            result.append('map name contract does not match Mt.Mortar')
    if "('Mt.Mortar', 'Route 42')" in s['audit']:
        result.append('obsolete Mt.Mortar exception still present')
    if s['menu'].count('callba GetCurrentMapNameForSaveScreen') != 2:
        result.append('Save/Continue no longer use shared name reader')
    if not any(f'db "{v}"' in s['version'] for v in ('REF-375L@', 'REF-374@', 'REF-375N@', 'REF-375R@', 'REF-375@', 'REF-376E@', 'REF-376K@', 'REF-376O@', 'REF-376P@', 'REF-376@')):
        result.append('developer version missing')
    return result


def test_mt_mortar_profile_and_all_town_map_table_contracts():
    assert not issues(sources()), issues(sources())


@pytest.mark.parametrize('field,old,new', [
    ('runtime', 'johto_map_profile 0, 33, MUSIC_DUNGEON2, 0 ; slot70', 'johto_map_profile 0, 32, MUSIC_DUNGEON2, 0 ; slot70'),
    ('fly', 'db 60,  92 ; slot71 Mount Mortar', 'db 60, 100 ; slot71 Mount Mortar'),
    ('fly', 'db 33 ; slot72 Mount Mortar', 'db 32 ; slot72 Mount Mortar'),
    ('fly', 'JohtoPilotMtMortarName:: db "Mt.Mortar@"', 'JohtoPilotMtMortarName:: db "Route 42@"'),
    ('menu', 'callba GetCurrentMapNameForSaveScreen', 'callba GetMapNameForSaveScreen'),
    ('contract', '"town_map_name": "Mt.Mortar"', '"town_map_name": "Route 42"'),
])
def test_fault_injection_detects_regressions(field, old, new):
    data = sources()
    assert old in data[field], (field, old)
    data[field] = data[field].replace(old, new, 1)
    assert issues(data)
