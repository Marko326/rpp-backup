import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from johto_palette_393b import audit,roster,select_row,ROOT

def test_live_palette_family():
    assert audit(reference=os.environ.get('RPP_MAP_REFERENCE_ROOT'))['active']>=149

def test_shared_graphics_do_not_select_shared_environment():
    ids,_,ts,_=roster(ROOT)
    src=(ROOT/'color/johto_bg_family_393b.asm').read_text()
    research=ids['JOHTO_RUINS_OF_ALPH_RESEARCH_CENTER_LOCAL_ID']
    assert select_row(src,ids,ts,'JOHTO_ALPH_FACILITY',research)=='JOHTO_GATE'
    assert select_row(src,ids,ts,'JOHTO_ALPH_FACILITY',research,region=0)=='JOHTO_ALPH_FACILITY'
    wrong=src.replace('ld e, JOHTO_GATE','ld e, JOHTO_ALPH_RUINS')
    assert select_row(wrong,ids,ts,'JOHTO_ALPH_FACILITY',research)!='JOHTO_GATE'
