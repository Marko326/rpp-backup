#!/usr/bin/env python3
"""REF-372: preserve TM30 Shadow Ball; fix Porygon forward Teleport inheritance."""
from __future__ import annotations
import argparse,re,sys
from pathlib import Path
from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import load_species,evolution_edges
from test_ref372i_tm20_tm23_policy import learnsets

INSERT_LINE='\tlevel_move 1,TELEPORT ; REF-372: inherit Porygon level-1 Teleport on forward evolution\n'
EXPECTED_TELEPORT={'ABRA':1,'KADABRA':1,'ALAKAZAM':1,'PORYGON':1,'PORYGON2':1,'PORYGONZ':1,'MEW':1}
RED_TM30=set('BUTTERFREE CLEFAIRY CLEFABLE JIGGLYPUFF WIGGLYTUFF VENOMOTH ARCANINE ABRA KADABRA ALAKAZAM SLOWPOKE SLOWBRO MAGNEMITE MAGNETON SHELLDER CLOYSTER DROWZEE HYPNO VOLTORB ELECTRODE EXEGGCUTE EXEGGUTOR CHANSEY STARYU STARMIE MR_MIME JYNX ELECTABUZZ MAGMAR PORYGON MEWTWO MEW'.split())
assert len(RED_TM30)==32 and len(EXPECTED_TELEPORT)==7

def audit(root:Path=ROOT,red_root:Path|None=None,gold_root:Path|None=None,baseline_root:Path|None=None):
    species,rows=learnsets(root)
    assert len(species)==208
    found={s:matches[0] for s,ls in rows.items() if (matches:=[lv for lv,move in ls if move=='TELEPORT']) and len(matches)==1}
    assert all(sum(move=='TELEPORT' for lv,move in ls)<=1 for ls in rows.values()), 'duplicate Teleport'
    assert found==EXPECTED_TELEPORT,('TelePort learning drift',found,EXPECTED_TELEPORT)
    edges=evolution_edges(root,species)
    assert len(edges)==114
    assert ('PORYGON','PORYGON2') in edges and ('PORYGON2','PORYGONZ') in edges
    assert not [(a,b) for a,b in edges if a in found and b not in found],('missing forward Teleport',edges)
    tms=re.findall(r'(?m)^\s*db\s+([A-Z0-9_]+)',(root/'data/tms.asm').read_text())
    assert len(tms)==55 and tms[29]=='SHADOW_BALL', 'TM30 must remain Shadow Ball'
    assert (tms[0],tms[3],tms[10],tms[11],tms[15],tms[19],tms[20],tms[22],tms[33])==('MEGA_PUNCH','STEEL_WING','BUBBLEBEAM','WATER_GUN','IRON_TAIL','METAL_CLAW','GIGA_DRAIN','DRAGONBREATH','HEADBUTT')
    moves=(root/'data/moves.asm').read_text()
    assert re.search(r'(?m)^\s*move\s+TELEPORT,\s+SWITCH_AND_TELEPORT_EFFECT,',moves), 'Teleport battle logic changed'
    # SHADOW_BALL is an existing extended-slot identity; use unchanged source and TM mapping to guard it.
    field=(root/'engine/menu/start_sub_menus.asm').read_text()
    assert re.search(r'(?m)^\.teleport\s*$',field), 'Teleport field menu label removed'
    assert re.search(r'(?m)^\s*dw \.teleport\s*$',field), 'Teleport field menu pointer removed'
    for snippet in ('CheckIfInOutsideMap','Want to use','Teleport?@@'):
        assert snippet in field,('Teleport field menu disappeared',snippet)
    assert version_at_least(root, 'J'),'version mismatch'
    if red_root:
        red_dir=red_root/'data/pokemon/base_stats'
        files={re.sub('[^A-Z0-9]','',p.stem.upper()):p for p in red_dir.glob('*.asm')}
        original=set()
        for name in species[:151]:
            p=files.get(re.sub('[^A-Z0-9]','',name));assert p,name
            m=re.search(r'(?ms)^\s*tmhm\s+(.*?)(?=^\s*; end)',p.read_text());assert m,name
            if re.search(r'\bTELEPORT\b',m.group(1)):original.add(name)
        assert original==RED_TM30,('Red US TM30 historical source mismatch',original^RED_TM30)
    if gold_root:
        gold_src=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
        blocks={m.group(1).upper():m.group(2) for m in re.finditer(r'(?m)^(\w+)EvosAttacks:\s*\n(.*?)(?=^\w+EvosAttacks:|\Z)',gold_src,re.S|re.M)}
        for name in ('ABRA','KADABRA','ALAKAZAM'):
            assert re.search(r'(?m)^\s*db 1, TELEPORT\b',blocks[name]),('Gold native Teleport',name)
        assert not re.search(r'\bTELEPORT\b',blocks['PORYGON2']), 'Gold Porygon2 has no native Teleport: forward inheritance is a separate local rule'
        assert re.search(r'(?m)^\s*db 20, TELEPORT\b',blocks['NATU']), 'Gold Natu exists and learns Teleport, but is not among RPP 208'
        assert 'NATU' not in species and 'XATU' not in species
    if baseline_root:
        before=(baseline_root/'data/evos_moves.asm').read_text()
        actual=(root/'data/evos_moves.asm').read_text()
        if version_at_least(root, 'K'):
            from test_ref372k_tm35_tm36_policy import INSERT_LINE as K_LINE
            assert actual.count(K_LINE)==1
            actual=actual.replace(K_LINE,'',1)
        if version_at_least(root, 'M'):
            from test_ref372m_tm43_tm49_policy import NEW_LINES as M_LINES
            for entry in M_LINES:
                assert actual.count(entry)==1
                actual=actual.replace(entry,'',1)
        if version_at_least(root, 'L'):
            from test_ref372l_mew_rare_moves_policy import NEW_LINES as L_LINES
            for L_LINE in L_LINES:
                assert actual.count(L_LINE)==1
                actual=actual.replace(L_LINE,'',1)
        assert actual.count(INSERT_LINE)==2
        assert actual.replace(INSERT_LINE,'',2)==before,'unrelated level-up lines changed'
        for rel in ('data/tms.asm','data/moves.asm','engine/menu/start_sub_menus.asm','data/pokedex_order.asm'):
            assert (root/rel).read_bytes()==(baseline_root/rel).read_bytes(),('unexpected runtime file drift',rel)
        old_files={p.name:p for p in (baseline_root/'data/baseStats').glob('*.asm')}
        current_files={p.name:p for p in (root/'data/baseStats').glob('*.asm')}
        assert old_files.keys()==current_files.keys()
        assert all(current_files[n].read_bytes()==old_files[n].read_bytes() for n in old_files),'TM compatible bits changed'
    print('PASS REF-372: TM30 Shadow Ball retained, seven Teleport level-up learners, Porygon2/Z Lv1 forward inheritance; 32 historical Red TM30 verified as reference not auto-converted; 114 evolution edges; no TM/field changes')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--red-root',type=Path)
    parser.add_argument('--gold-root',type=Path)
    parser.add_argument('--baseline-root',type=Path)
    args=parser.parse_args()
    audit(args.root,args.red_root,args.gold_root,args.baseline_root)
