"""Original dual-version offline data and picture capacity checks."""
from io import BytesIO
import json
import re
import shutil
import subprocess
from pathlib import Path
import pytest
from PIL import Image
from test_ref414_native_catalog import ROOT, planar2bpp, transpose
from import_johto_species_416n import flags, mapped, move_symbols, sha, normal_colors, grayscale, SAMPLES, candidate_tutor_flags

MANIFEST=ROOT/'data/species_import_416n.json'


def check_records(doc):
    plan=json.loads((ROOT/'tools/ref414c_johto_species_plan.json').read_text())
    planned=[x for x in plan['johto'] if x['status']=='proposed_unregistered']
    rows=doc['species']; assert len(rows)==65 and doc['schema']==2
    assert [(r['species'],r['identity'],r['national_dex'],r['dense_ordinal']) for r in rows]==[(r['species'],r['identity'],r['national_dex'],r['dense_ordinal']) for r in planned]
    assert {r['identity'] for r in rows}==set(range(209,250))|set(range(257,281))
    assert {r['species'] for r in rows if r['status']=='existing_native_sample'}==SAMPLES
    symbols=move_symbols(ROOT)
    tm=re.findall(r'^\s*db\s+(\w+)',(ROOT/'data/tms.asm').read_text(),re.M)
    tutor=re.findall(r'^\s*db\s+(\w+)',(ROOT/'data/move_tutors.asm').read_text(),re.M)
    cry=(ROOT/'crysaudio/cry_pointers.asm').read_text()
    type_symbols=set(re.findall(r'^([A-Z_]+)\s+EQU', (ROOT/'constants/type_constants.asm').read_text(),re.M))
    paths=set(); differences=[]
    for r in rows:
        assert r['name'].replace('-','').replace(' ','')==r['species'].replace('_','')
        assert r['reference_base_path'] in doc['source_sha256']
        stats=r['reference_stats']; assert len(stats)==6 and all(1<=x<=255 for x in stats.values())
        assert r['candidate_rpp_five_stats']==[stats[k] for k in ('hp','attack','defense','speed','sp_attack')]
        assert set(r['candidate_rpp_types'])<=type_symbols and 'FAIRY' not in r['candidate_rpp_types']
        assert all(0<=x<=255 for x in (r['reference_catch_rate'],r['reference_base_exp']))
        for x in r['reference_learnset']:
            assert 1<=x['level']<=100 and x['rpp_symbol']==mapped(x['source_move'],symbols)
        allowed={mapped(x,symbols) for x in r['reference_tmhm']}-{None}
        assert r['candidate_rpp_tmhm_flags']==flags(allowed,tm,7)
        assert r['candidate_rpp_tutor_flags']==candidate_tutor_flags(allowed,tutor,r['species'])
        assert not r['candidate_rpp_tutor_flags'][0]&8
        for evo in r['reference_evolutions']:
            assert evo['planned_identity']==next((x['identity'] for x in plan['johto'] if x['species']==evo['target_species']),None)
        wave=r['reference_cry']['waveform_index']; assert f'BANK(Cry_{wave:02X}), Cry_{wave:02X}' in cry
        for colors in r['reference_palettes_rgb555'].values():
            assert len(colors)==4 and colors[0]==0x7fff and colors[-1]==0 and all(0<=x<=0x7fff for x in colors)
        for v in ('gold','silver'):
            dex=r['reference_dex'][v]; assert dex['source_path'] in doc['source_sha256'] and f'/{v}/' in dex['source_path']
            assert dex['category'] and dex['source'].endswith('@"')
        assert set(r['pictures'])=={'front_gold','front_silver','back'}
        for facing,p in r['pictures'].items():
            paths.add(p['path']); assert p['reference_source'] in doc['source_sha256']
            with Image.open(ROOT/p['path']) as im:
                assert im.mode=='L' and im.size==tuple(p['size'])
                assert im.width==im.height and im.width in ((48,) if facing=='back' else (40,48,56))
                assert set(im.tobytes())<={0,85,170,255} and sha(im.tobytes())==p['pixel_sha256']
            if r['species'] in SAMPLES:
                assert p['path'] not in {f'pic/bmon/{r["species"].lower()}.png',f'pic/monback/{r["species"].lower()}.png'}
        a,b=r['pictures']['front_gold'],r['pictures']['front_silver']
        assert a['size']==b['size'] and (a['path']==b['path'])==(a['pixel_sha256']==b['pixel_sha256'])
        if a['path']!=b['path']: differences.append(r['species'])
    assert len(paths)==187 and len(differences)==57
    assert sum(len(r['reference_learnset']) for r in rows)==570
    assert sum(m['rpp_symbol'] is None for r in rows for m in r['reference_learnset'])==107
    assert sum(len(r['reference_evolutions']) for r in rows)==26
    assert 'species_import_416n.json' not in (ROOT/'main.asm').read_text()
    assert 'SPECIES_IDENTITY_NATIVE_LOW_COUNT EQU 1' in (ROOT/'constants/pokemon_constants.asm').read_text()
    assert all(p.replace('.png','.pic') not in (ROOT/'data/species_native_pictures_samples.asm').read_text() for p in paths)


def test_manifest_complete_and_unlinked():
    doc=json.loads(MANIFEST.read_text()); check_records(doc)
    rows={r['species']:r for r in doc['species']}
    assert rows['AMPHAROS']['reference_stats']['defense']==75
    assert rows['NOCTOWL']['reference_stats']['sp_attack']==76
    assert rows['MANTINE']['reference_stats']['hp']==65
    assert rows['SNUBBULL']['reference_types']==['NORMAL','NORMAL']
    assert [(rows[s]['reference_dex']['gold']['height_feet_inches'],rows[s]['reference_dex']['silver']['height_feet_inches']) for s in ('ENTEI','TYRANITAR')]==[(611,607),(607,611)]


def test_reject_duplicate_identity_and_wrong_version():
    doc=json.loads(MANIFEST.read_text()); doc['species'][1]['identity']=209
    with pytest.raises(AssertionError):check_records(doc)
    doc=json.loads(MANIFEST.read_text());doc['species'][0]['reference_dex']['silver']=doc['species'][0]['reference_dex']['gold']
    with pytest.raises(AssertionError):check_records(doc)
    assert mapped('SCARY_FACE',move_symbols(ROOT)) is None
    assert mapped('SOLAR_BEAM',move_symbols(ROOT))=='SOLARBEAM'
    assert mapped('FAINT_ATTACK',move_symbols(ROOT))=='FEINT_ATTACK'


def test_palette_indices_are_not_luminance_order():
    im=Image.frombytes('P',(4,1),bytes([0,1,2,3])); im.putpalette([0,0,0,255,255,255,24,24,24,200,200,200]+[0]*756)
    assert grayscale(im,normal_colors([im])).tobytes()==bytes([0,255,85,170])
    with pytest.raises(ValueError):normal_colors([Image.new('P',(1,1))])


def test_all_187_pictures_compress_roundtrip_and_plan(tmp_path):
    cc=shutil.which('cc')
    if not cc: pytest.skip('C compiler absent')
    exe=tmp_path/'pkmncompress'
    # Host-side asset codec only; no RGBDS, ROM or MAP build.
    subprocess.run([cc,'-O2',str(ROOT/'tools/pkmncompress.c'),'-o',str(exe)],check=True)
    decoder=(ROOT/'tools/pic.py').read_text().replace('from pokemontools import gfx','')
    ns={'__name__':'pic_decoder_test'};exec(compile(decoder,'pic.py','exec'),ns)
    sizes={};rows=json.loads(MANIFEST.read_text())['species']
    for r in rows:
        for p in r['pictures'].values():
            if p['path'] in sizes:continue
            with Image.open(ROOT/p['path']) as im:
                raw=planar2bpp(im);tiles=im.width//8
            a=tmp_path/'sprite.2bpp';b=tmp_path/'sprite.pic';a.write_bytes(raw)
            subprocess.run([str(exe),str(a),str(b)],check=True)
            packed=b.read_bytes();assert packed[0]==tiles*17 and len(packed)<=0x310
            assert bytes(ns['decompress'](BytesIO(packed)))==transpose(raw,tiles,tiles)
            sizes[p['path']]=len(packed)
    assert len(sizes)==187
    # Each build links only one front plus the shared back. Budget the larger
    # version per species; keep 256B reserve in each bank and keep $73 for TEST.
    remaining={0x72:14679-256,0x74:16384-256,0x75:16384-256}
    totals={v:0 for v in ('gold','silver')}
    for r in rows:
        p=r['pictures'];pair={v:sizes[p['front_'+v]['path']]+sizes[p['back']['path']] for v in totals}
        for v in totals:totals[v]+=pair[v]
        cost=max(pair.values());bank=next((b for b,n in remaining.items() if n>=cost),None)
        assert bank is not None,r['species'];remaining[bank]-=cost
    print('187 unique pictures:',sum(sizes.values()),'bytes; per build:',totals,'conservative free incl reserve:',{hex(b):n+256 for b,n in remaining.items()})


def test_surf_hm_is_not_beach_house_tutor_permission():
    doc=json.loads(MANIFEST.read_text()); rows=doc['species']
    tm=re.findall(r'^\s*db\s+(\w+)',(ROOT/'data/tms.asm').read_text(),re.M)
    tutor=re.findall(r'^\s*db\s+(\w+)',(ROOT/'data/move_tutors.asm').read_text(),re.M)
    assert tm[52]=='SURF' and tutor[3]=='SURF'
    swimmers=[r for r in rows if 'SURF' in r['reference_tmhm']]
    assert len(swimmers)==16
    for r in swimmers:
        assert r['candidate_rpp_tmhm_flags'][6]&16
        assert not r['candidate_rpp_tutor_flags'][0]&8
    for species in ('PIKACHU','RAICHU','PICHU'):
        assert candidate_tutor_flags({'SURF'},tutor,species)[0]&8
    bad=json.loads(MANIFEST.read_text())
    next(r for r in bad['species'] if r['species']=='TOTODILE')['candidate_rpp_tutor_flags'][0]|=8
    with pytest.raises(AssertionError):check_records(bad)
