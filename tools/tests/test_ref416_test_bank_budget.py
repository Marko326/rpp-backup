"""TEST-only section budget and far-tail ABI checks; not an RGBDS build."""
from pathlib import Path
import re
# Upper bound for these two TEST-only blocks. No actual assembler invoked.
R=set('a b c d e h l [hl] [hli] [hld] [de] [bc]'.split()); PAIR={'bc','de','hl','sp'}
def estimate(s):
 n=0
 for line in s.splitlines():
  s=line.split(';',1)[0].strip()
  if not s or s.startswith(('ASSERT ','IF ','ENDC','PUSHS','POPS','SECTION ')):continue
  if ':' in s and re.match(r'^\.?\w+:',s):s=re.sub(r'^\.?\w+::?\s*','',s)
  if not s or re.fullmatch(r'\.\w+',s):continue
  op,*args=s.split(None,1); a=args[0] if args else ''
  if op=='dw':
   n+=2*len(a.split(','));continue
  if op=='db':
   if re.fullmatch(r'"[^"]*"',a): n+=len(a)-2
   else: n+=len(a.split(','))
   continue
  a=a.replace(' ','')
  if op in ('call','jp','coord','lb'):k=3
  elif op in ('callba','callab','predef'):k=6
  elif op in ('jpba','jpab'):k=8
  elif op in ('jr','bit','set','res','ldh','swap','srl','sla'):k=2
  elif op in ('ret','scf','push','pop','inc','dec'):k=1
  elif op in ('and','or','xor','cp','sub'):k=1 if a in R else 2
  elif op=='add':k=1 if a.split(',')[-1] in R|PAIR else 2
  elif op=='ld':
   d,v=a.split(',');k=2 if v.startswith('sp+') else 1 if d in R and v in R else 3 if d in PAIR or d.startswith('[') or v.startswith('[') else 2
  else:raise ValueError(s)
  n+=k
 return n

ROOT=Path(__file__).resolve().parents[2]

def test_test_ui_budget_from_416j_red_map():
    create=(ROOT/'engine/species_create.asm').read_text()
    preview=(ROOT/'engine/species_native_catalog.asm').read_text()
    assert create.count('IF DEF(BATTLE_TEST_BUILD)')==1
    assert preview.count('IF DEF(BATTLE_TEST_BUILD)')==1
    test=create.split('IF DEF(BATTLE_TEST_BUILD)',1)[1]
    resident,other=test.split('PUSHS',1)
    moved,tail=other.split('POPS',1)
    assert tail.strip()=='ENDC'
    assert 'SECTION "Staged Creation Test UI 416K", ROMX, BANK[$73]' in moved
    assert 'DrawStagedCreationFields416K::' not in resident
    # 416J ordinary Red real MAP: $70 used $3c36, slack $03ca.
    # Only these two IF blocks are present inside the codec section.
    main=(ROOT/'main.asm').read_text().split('SECTION "Species Identity Codec 414A"',1)[1].split('\nSECTION ',1)[0]
    includes=re.findall(r'INCLUDE "([^"]+)"',main)
    assert {f for f in includes if 'BATTLE_TEST_BUILD' in (ROOT/f).read_text()}=={'engine/species_create.asm','engine/species_native_catalog.asm'}
    # 416L ordinary growth relative to the actual 416J module spans.
    consumers=estimate((ROOT/'engine/species_battle_consumers.asm').read_text())
    identity=estimate((ROOT/'engine/species_battle_identity.asm').read_text())
    growth=max(0,consumers-340)+max(0,identity-388)
    assert 0x03ca-growth-estimate(resident)-estimate(preview.split('IF DEF(BATTLE_TEST_BUILD)',1)[1])>=128
    assert consumers <= 0x1c0 and identity <= 0x200
    assert estimate(moved)<512


def test_far_tail_keeps_catalog_pointer_local_and_draw_calls_safe():
    s=(ROOT/'engine/species_create.asm').read_text()
    resident,moved=s.split('PUSHS',1)
    render=resident.split('RenderStagedCreationTest414P::',1)[1]
    assert 'call BuildStagedMon414P\n    jp c,.bad' in render
    assert 'call StagedSpeciesNameLocation414J' in render
    assert 'call PrintStagedPreviewWord414K\n' in render
    assert 'jpba DrawStagedCreationFields416K\n.bad\n    jpba DrawStagedCreationError416K' in render
    assert set(re.findall(r'^\s*(?:call|jp|jr) (\w+)\s*$',moved,re.M))=={'PlaceString','PrintNumber','PrintStagedCreationMove414P','FinishStagedCreationDraw416K','Delay3','GBPalNormal','GetMoveName','DrawStagedCreationFieldsBody416R'}
    for label in ('PlaceString','PrintNumber','GetMoveName','Delay3','GBPalNormal'):
        assert f'ASSERT BANK({label}) == 0' in moved
    assert 'ld a,1\n    ld [H_AUTOBGTRANSFERENABLED],a\n    call Delay3\n    jp GBPalNormal' in moved
    # Four moves and PP are still rendered; no new persistent write.
    assert moved.count('call PrintStagedCreationMove414P')==4
    assert 'call BuildStagedMon414P' not in moved


def test_combined_bank70_budget_from_416r_red_map():
    # Latest actual 416R TEST Red MAP had 144 bytes free in $70.
    # Include every changed $70 module since that MAP.
    # Keep 128 bytes of the measured slack as an explicit estimate floor.
    spans={'species_battle_identity':402,'species_wild_enemy':352,'species_party_summary':124,'species_battle_runtime':504}
    growth=sum(estimate((ROOT/'engine'/f'{name}.asm').read_text())-base
               for name,base in spans.items())
    assert 144-growth >= 128
