"""All-map popup transition regression, including negative injections."""
from pathlib import Path
import sys
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from map_sign_transition_413e import audit, inventory, SIGN

def test_all_map_transition_snapshot():
    r=audit(ROOT)
    assert (r['johto_maps'],r['johto_warps'],r['johto_connections'],r['dynamic_center_returns'])==(244,835,58,12)
    assert r['legacy_maps']==241 and r['cases']==1966
    assert len(r['unresolved_legacy_rows'])==7

@pytest.mark.parametrize('old,new,reason',[
    ('cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID\n    jp z, .johtoAlphKabuto393C',
     'cp JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID\n    jp z, .johtoRuins','Alph room entry'),
    ('cp JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID\n    jp z, .johtoDept150394A',
     'cp JOHTO_GOLDENROD_DEPT_STORE_2F_LOCAL_ID\n    jp z, .johtoDept149394A','new place/floor'),
])
def test_identity_policy_fault_injection(old,new,reason):
    source=(ROOT/SIGN).read_text();assert old in source
    with pytest.raises(ValueError,match=reason):inventory(ROOT,source.replace(old,new,1))

def test_missing_return_changes_matrix():
    source=(ROOT/SIGN).read_text();before=inventory(ROOT,source)
    needle='\tdb MUSEUM_1F, PEWTER_CITY\n';assert needle in source
    after=inventory(ROOT,source.replace(needle,''))
    a={tuple(x[:4]):x[-1] for x in before['cases']};b={tuple(x[:4]):x[-1] for x in after['cases']}
    changed=[k for k in a if a[k]!=b[k]]
    assert len(changed)==4 and all(k[1]=='MUSEUM_1F' and a[k]=='silent' and b[k]=='show' for k in changed)


def test_missing_alph_return_fails():
    source=(ROOT/SIGN).read_text()
    needle='\tdb JOHTO_RUINS_OF_ALPH_KABUTO_CHAMBER_LOCAL_ID, JOHTO_RUINS_OF_ALPH_LOCAL_ID\n'
    assert needle in source
    with pytest.raises(ValueError,match='Alph outdoor return'):
        inventory(ROOT,source.replace(needle,''))


@pytest.mark.parametrize('family', ['KABUTO', 'OMANYTE', 'AERODACTYL', 'HO_OH'])
def test_hidden_room_names_are_distinct(family):
    source=(ROOT/SIGN).read_text()
    item=f'JOHTO_RUINS_OF_ALPH_{family}_ITEM_ROOM_LOCAL_ID'
    word=f'JOHTO_RUINS_OF_ALPH_{family}_WORD_ROOM_LOCAL_ID'
    rows=inventory(ROOT)['cases']
    assert [r[-1] for r in rows if r[1]==item and r[3]==word]==['show','show']
    needle=f'cp {word}\n    jp z, .johtoAlphWord413G'
    assert needle in source
    with pytest.raises(ValueError, match='Alph hidden room entry'):
        inventory(ROOT,source.replace(needle,f'cp {word}\n    jp z, .johtoAlphItem413G',1))
    needle=f'\tdb {word}, JOHTO_RUINS_OF_ALPH_LOCAL_ID\n'
    assert needle in source
    with pytest.raises(ValueError, match='Alph hidden outdoor return'):
        inventory(ROOT,source.replace(needle,'',1))
