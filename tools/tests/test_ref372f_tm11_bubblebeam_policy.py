#!/usr/bin/env python3
"""REF-372 BubbleBeam TM11 compatibility and Misty dialogue restore.
  python tools/tests/test_ref372f_tm11_bubblebeam_policy.py --red-root /path/to/red --gold-root /path/to/gold
"""
from pathlib import Path
import argparse,re,sys
from ref372_policy_version import version_at_least, current_dev_label
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_ref372c_tm12_gold_policy import load_species, evolution_edges, RED_TM12, NEW_TM12, species_stats
from test_ref372d_whirlwind_levelup_policy import WHIRLWIND_LEVELS
from test_ref372e_tm34_bide_policy import OLD_BIDE, NEW_BIDE, parse as parse_evos

RED_TM11=set('ARTICUNO BLASTOISE CHANSEY CLEFABLE CLEFAIRY CLOYSTER CUBONE DEWGONG DRAGONAIR DRAGONITE DRATINI GOLDEEN GOLDUCK GYARADOS HORSEA JIGGLYPUFF JYNX KABUTO KABUTOPS KANGASKHAN KINGLER KRABBY LAPRAS LICKITUNG MAROWAK MEOWTH MEW MEWTWO NIDOKING NIDOQUEEN NIDORINA NIDORINO OMANYTE OMASTAR PERSIAN POLIWAG POLIWHIRL POLIWRATH PSYDUCK RATICATE RATTATA RHYDON SEADRA SEAKING SEEL SHELLDER SLOWBRO SLOWPOKE SNORLAX SQUIRTLE STARMIE STARYU TENTACOOL TENTACRUEL VAPOREON WARTORTLE WIGGLYTUFF'.split())
NEW_TM11=set('BLISSEY KINGDRA LICKILICKY POLITOED RHYPERIOR SLOWKING'.split())
assert len(RED_TM11)==57 and len(NEW_TM11)==6

def machine_learners(root,species,number):
    found=set()
    paths={re.sub('[^A-Z0-9]','',p.stem.upper()):p for p in (root/'data/baseStats').glob('*.asm')}
    for name in species:
        p=paths.get(re.sub('[^A-Z0-9]','',name));assert p,name
        tokens=[int(x) for line in p.read_text().splitlines() if line.strip().startswith('tmlearn ') for x in re.findall(r'\b\d+\b',line.split(';')[0])]

        if number in tokens:found.add(name)
    return found

def check_gold_source(gold_root,new_species):
    src=(gold_root/'data/pokemon/evos_attacks.asm').read_text()
    egg=(gold_root/'data/pokemon/egg_moves.asm').read_text()
    defs=re.findall(r'(?m)^([A-Za-z0-9]+)EvosAttacks:\s*\n(.*?)(?=^[A-Za-z0-9]+EvosAttacks:|\Z)',src,re.S)
    assert len(defs)==251
    gold={re.sub('[^A-Z0-9]','',name.upper()):body for name,body in defs}
    newer_native=[n for n in new_species if re.sub('[^A-Z0-9]','',n) in gold and re.search(r'\bBUBBLEBEAM\b',gold[re.sub('[^A-Z0-9]','',n)])]
    assert newer_native==[],('Gold Gen II native BubbleBeam level-up unexpected',newer_native)
    assert 'BUBBLEBEAM' in egg,'Gold BubbleBeam egg move references lost'
    tms=re.findall(r'(?m)^\s*add_tm\s+(\w+)',(gold_root/'constants/item_constants.asm').read_text())
    assert tms[10]=='SUNNY_DAY','Gen II TM11 is Sunny Day; cannot copy machine bit as BubbleBeam grant'

def check_red_source(red_root,first):
    paths={re.sub('[^A-Z0-9]','',p.stem.upper()):p for p in (red_root/'data/pokemon/base_stats').glob('*.asm')}
    found=set()
    for name in first:
        p=paths.get(re.sub('[^A-Z0-9]','',name));assert p,name
        match=re.search(r'(?ms)\btmhm\s+(.*?)(?=^\s*; end)',p.read_text());assert match,name
        if re.search(r'\bBUBBLEBEAM\b',match.group(1)):found.add(name)
    assert found==RED_TM11,('US Red original BubbleBeam 57 changed',sorted(found^RED_TM11))

def audit(root,red_root=None,gold_root=None):
    species=load_species(root);first=set(species[:151]);later=set(species[151:])
    allowed=machine_learners(root,species,11)
    assert (allowed&first)==RED_TM11,('Gen I BubbleBeam compatibility drift',sorted((allowed&first)^RED_TM11))
    assert (allowed&later)==NEW_TM11,('newer BubbleBeam compatibility drift',sorted((allowed&later)^NEW_TM11))
    assert len(allowed)==63
    edges=evolution_edges(root,species)
    assert not [(a,b) for a,b in edges if a in allowed and b not in allowed], 'forward evolution inheritance broken'
    for name in NEW_TM11:
        assert any(a in RED_TM11|NEW_TM11 and b==name for a,b in edges),(name,'missing inherited predecessor')
    # Do not reverse propagation to babies or grant by Water Pulse, Surf or Water typing.
    for name in ('NIDORAN_F','NIDORAN_M','RHYHORN','TAUROS','CLEFFA','IGGLYBUFF','SMOOCHUM','HAPPINY','MUNCHLAX','LATIAS','LATIOS','CHINCHOU','LANTURN'):
        assert name not in allowed,(name,'unauthorized TM11')
    assert 'CUBONE' in allowed and 'MAROWAK' in allowed
    assert machine_learners(root,species,12)==RED_TM12|NEW_TM12
    machine=[m.group(1) for s in (root/'data/tms.asm').read_text().splitlines() if (m:=re.match(r'^\s*db\s+([A-Z0-9_]+)',s))]
    assert len(machine)>=34 and (machine[3],machine[10],machine[11],machine[33])==('STEEL_WING','BUBBLEBEAM','WATER_GUN','HEADBUTT')
    text=(root/'text/maps/CeruleanGym.asm').read_text()
    assert 'line "BubbleBeam!"' in text and 'line "Water Pulse!"' not in text
    assert '_ReceivedTM11Text' in text and 'EVENT_GOT_TM11' in (root/'scripts/CeruleanGym.asm').read_text()
    assert 'TM_11' in (root/'engine/gym_leader_rewards.asm').read_text() and 'dwEventFlagAddress EVENT_GOT_TM11' in (root/'engine/gym_leader_rewards.asm').read_text()
    s,bide,whirl,blocks=parse_evos(root)
    assert s==species and bide.keys()==OLD_BIDE|set(NEW_BIDE) and whirl==WHIRLWIND_LEVELS
    assert (root/'data/moves.asm').read_text().count('move BUBBLEBEAM')>=2 and 'Water Pulse@' in (root/'text/move_names.asm').read_text()
    expected_wp={'SQUIRTLE': 25, 'WARTORTLE': 28, 'BLASTOISE': 28, 'PSYDUCK': 16, 'GOLDUCK': 16, 'POLIWAG': 31, 'POLIWHIRL': 37, 'POLIWRATH': 37, 'TENTACOOL': 16, 'TENTACRUEL': 16, 'SLOWPOKE': 28, 'SLOWBRO': 28, 'SHELLDER': 32, 'CLOYSTER': 32, 'HORSEA': 46, 'SEADRA': 52, 'GOLDEEN': 16, 'SEAKING': 16, 'LAPRAS': 14, 'VAPOREON': 17, 'KABUTO': 31, 'KABUTOPS': 31, 'POLITOED': 37, 'SLOWKING': 28, 'KINGDRA': 52, 'CHINCHOU': 31, 'LANTURN': 33}
    actual_wp={species[i]:int(lv) for i,(_,body) in enumerate(blocks) for lv,move in re.findall(r'(?m)^\s*level_move\s+(\d+),\s*([A-Z0-9_]+)',body) if move=='WATER_PULSE'}
    assert actual_wp==expected_wp,('Water Pulse level-up drift',actual_wp)
    assert version_at_least(root, 'F')
    if red_root:check_red_source(red_root,first)
    if gold_root:check_gold_source(gold_root,later)
    print('PASS REF-372: TM11 BubbleBeam 57 Red + 6 forward = 63/208; Misty synchronized; TM04/12/34, Whirlwind, Bide, Water Pulse levels intact; evolution valid')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--red-root',type=Path);p.add_argument('--gold-root',type=Path)
    a=p.parse_args();audit(a.root,a.red_root,a.gold_root)
