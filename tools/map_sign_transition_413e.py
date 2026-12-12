#!/usr/bin/env python3
"""Source-level name-sign transition inventory. Not an emulator.

Registered Warp records include TEST/dormant/arrival topology, not proof of
reachability. Legacy $ff returns use possible outdoor anchors from the static
map graph, not a saved-game trace. Scripted/non-map travel is not invented.
"""
from pathlib import Path
from collections import defaultdict, Counter
import re,json
from johto_map_name_sign_audit import section, audit as audit_names, ALPH_HIDDEN_NAMES_413G
from johto_warp_field_entry_gate import registered_routes
from johto_pokecenter_413b import PARENT_SYMBOLS, symbol
ROOT=Path(__file__).resolve().parents[1]
CONTRACT='tools/map_sign_transition_413e_contract.json'
SIGN='engine/overworld/map_name_sign.asm'

def need(ok,msg):
    if not ok: raise ValueError(msg)

def clean(s):
    return '\n'.join(x.split(';',1)[0].strip() for x in s.splitlines() if x.split(';',1)[0].strip())

def pairs(s,start,end):
    return set(re.findall(r'(?m)^\s*db\s+(\w+),\s*(\w+)\s*$',section(s,start,end)))

def legacy_inventory(root):
    defs=re.findall(r'^\s*mapconst\s+(\w+),\s*(\d+),\s*(\d+)',(root/'constants/map_constants.asm').read_text(),re.M)
    ptr=re.findall(r'^\s*dw\s+(\w+_h)\b',(root/'data/map_header_pointers.asm').read_text(),re.M)
    need(len(ptr)==len(defs),'legacy header cardinality')
    hdr={};objects={}
    for p in (root/'data/mapHeaders').glob('*.asm'):
        s=p.read_text();h=re.search(r'^(\w+_h):',s,re.M)
        if h: hdr[h[1]]=s
    for p in (root/'data/mapObjects').glob('*.asm'):
        s=p.read_text();o=re.search(r'^(\w+Object):',s,re.M)
        if o:objects[o[1]]=s
    names=[v[0] for v in defs];live={k for k,h,w in defs if int(h)*int(w)>0};outside=set();warps=[];connections=[]
    for i,(k,h,w) in enumerate(defs):
        if k not in live:continue
        s=hdr[ptr[i]];tile=re.search(r'^\s*db\s+(\$?[\w]+)\s*(?:;[^\n]*)?$',s,re.M)[1]
        if tile.upper() in ('OVERWORLD','PLATEAU','0','00','$0','$00'):outside.add(k)
        o=re.findall(r'^\s*dw\s+(\w+Object)\b',s,re.M)[-1];b=objects[o]
        a=re.search(r'^\s*db\s+([^;\n]+);\s*warps\b',b,re.M|re.I);need(a is not None,'legacy warp count '+k)
        n=int(a[1].strip().replace('$','0x'),0);rows=clean(b[a.end():]).splitlines()[:n]
        need(len(rows)==n and all(x.startswith('db ') and len(x.split(','))==4 for x in rows),'legacy warp row '+k)
        for j,x in enumerate(rows):
            dst=x.split(',')[-1].strip();dst=dst.upper() if not dst.startswith('$') else dst.lower()
            if dst.startswith('$') and dst!='$ff':dst=names[int(dst[1:],16)]
            need(dst=='$ff' or dst in names,'legacy destination '+k+' '+dst)
            warps.append((k,str(j),dst))
        for d,src,dst in re.findall(r'^\s*(NORTH|SOUTH|EAST|WEST)_MAP_CONNECTION\s+(\w+),\s*(\w+)',s,re.M):
            # Some legacy map header aliases are unused. Record source slot,
            # rather than assuming its nominal label is the physical map.
            need(dst in names,'legacy connection target '+dst);connections.append((k,d,dst))
    return names,live,outside,warps,connections

def identity_model(root,sign):
    r=section(sign,'.ResolvePhysicalLandmark','.resolveLegacyLandmark')
    dispatch=dict(re.findall(r'(?m)^\s*cp\s+(JOHTO_\w+_LOCAL_ID)\s*\n\s*j[pr] z,\s*(\.johto\w+)\b',r))
    handlers=dict(re.findall(r'(?ms)^(\.johto\w+)\n(.*?)(?=^\.\w+\s*$|\Z)',clean(r)))
    def jkey(target):
        body=handlers[target];label=re.search(r'^ld hl, (\S+)',body,re.M)[1];floor=re.search(r'^ld b, (.+)$',body,re.M)
        return (label,tag(floor[1]) if floor else 0)
    def tag(s):
        s=s.strip()
        if s.startswith('$'):return int(s[1:],16)
        if s.startswith('MAP_NAME_SIGN_BASEMENT | '):return 128+int(s.split('|')[1])
        if s.startswith('MAP_NAME_SIGN_'):return s
        return int(s)
    j={k:jkey(v) for k,v in dispatch.items()}
    jneutral=set(re.findall(r'(?m)^\s*cp\s+(JOHTO_\w+_LOCAL_ID)\s*\n\s*ret z',section(sign,'.IsNeutralMap','.legacyNeutralMap')))
    names,live,outside,kw,kc=legacy_inventory(root)
    town=(root/'data/town_map_entries.asm').read_text();ex=re.findall(r'^\s*EMAP\s+[^,]+,[^,]+,\s*(\w+)',town,re.M);ins=re.findall(r'^\s*IMAP\s+(\w+),[^,]+,[^,]+,\s*(\w+)',town,re.M)
    idx={k:i for i,k in enumerate(names)}
    def townkey(k):
        i=idx[k]
        if i<len(ex):return ex[i]
        if k=='TRADE_CENTER':return 'TradeCenterName'
        if k=='COLOSSEUM':return 'ColosseumName' # level-50 is scripted variant, no static Warp
        if k=='CELADON_MART_ROOF':return 'CeladonDeptRoofName'
        for end,label in ins:
            if i<=idx[end]:return label
        return 'AreaUnknownText'
    floors={k:(name,tag(f)) for k,f,name in re.findall(r'(?m)^\s*db\s+(\w+),\s*([^;\n]+)(?:;[^\n]*)?\n\s*dw\s+(\.?\w+)',section(sign,'.KnownFloorMapList','.IsNeutralMap'))}
    kcode=section(sign,'.resolveLegacyLandmark','.ResolveKnownFloor');kdispatch=dict(re.findall(r'(?m)^\s*cp\s+(\w+)\s*\n\s*j[pr] z,\s*(\.\w+)',kcode));kbodies=dict(re.findall(r'(?ms)^(\.\w+)\n(.*?)(?=^\.\w+\s*$|\Z)',clean(kcode)))
    k={}
    for n in live:
        if n in floors:k[n]=floors[n];continue
        if n not in kdispatch:k[n]=(townkey(n),0);continue
        b=kbodies[kdispatch[n]];hl=re.search(r'^ld hl, (\S+)',b,re.M);e=re.search(r'^ld e, (\w+)',b,re.M);f=re.search(r'^ld b, (.+)$',b,re.M)
        need(hl is not None or e is not None,'legacy name resolver '+n)
        k[n]=(hl[1] if hl else townkey(e[1]),tag(f[1]) if f else 0)
    kn=set(x.strip() for row in re.findall(r'^db (.+)$',clean(section(sign,'.NeutralMapList','.CopyMapNameToBuffer')),re.M) for x in row.split(',') if x.strip()!='$ff')
    return j,jneutral,k,kn,kw,kc,outside

def inventory(root,sign=None,enforce=True):
    root=Path(root);sign=sign if sign is not None else (root/SIGN).read_text();j,jn,k,kn,kw,kc,outside=identity_model(root,sign)
    jr=pairs(sign,'.AreaRoomReturns408B','.AreaRoomReturnsEnd408B')
    kr=pairs(sign,'.LegacyAreaRoomReturns413E','.LegacyAreaRoomReturnsEnd413E') if '.LegacyAreaRoomReturns413E\n' in sign else set()
    # All Johto static registration and connection rows, with dynamic-center context.
    w=[tuple(x.split(',')) for x in registered_routes((root/'engine/johto_pilot_runtime.asm').read_text())]
    cc=section((root/'data/johto_pilot_source_resources.asm').read_text(),'JohtoPilotSourceConnections','JohtoPilotSourceConnectionsEnd')
    conn=re.findall(r'(?m)^\s*db\s+(MAP_REGION_\w+),\s*(\w+),\s*(\w+),\s*(MAP_REGION_\w+),\s*(\w+)',cc)
    family={symbol(n) for n in ('POKECENTER_2F','TRADE_CENTER','COLOSSEUM','TIME_CAPSULE')};parents=tuple(map(symbol,PARENT_SYMBOLS));hall=symbol('POKECENTER_2F')
    keys={**j,**k};neutral=jn|kn;edges=[]
    for p in parents:
        for f in family:keys[f+'@'+p]=j[p]
    for typ,rows in [('J-warp',w),('J-connection',conn)]:
        for a,b,o,c,d in rows:
            if b in family:
                for p in parents:edges.append((typ,b+'@'+p,o,d+'@'+p if d in family else d))
            elif d in family:
                need(b in parents,'unreviewed center parent '+b);edges.append((typ,b,o,d+'@'+b))
            else:edges.append((typ,b,o,d))
    for p in parents:edges.append(('J-dynamic',hall+'@'+p,'0',p))
    # Enumerate possible saved outdoor anchors through explicit indoor routes.
    # This is conservative (includes disabled/object-table rows); not proof of reachability.
    anchors=defaultdict(set)
    for a,o,b in kw:
        if a in outside and b!='$ff':anchors[b].add(a)
    changed=True
    while changed:
        changed=False
        for a,o,b in kw:
            if a in outside or b=='$ff':continue
            old=len(anchors[b]);anchors[b].update(anchors[a]);changed|=len(anchors[b])!=old
    unresolved=[]
    for a,o,b in kw:
        if b=='$ff':
            if not anchors[a]:unresolved.append((a,o));continue
            for parent in sorted(anchors[a]):edges.append(('K-return',a,o,parent))
        elif b in k:edges.append(('K-warp',a,o,b))
        else:unresolved.append((a,o,b))
    for a,o,b in kc:
        if b in k:edges.append(('K-connection',a,o,b))
        else:unresolved.append((a,o,b))
    # The active native IDs use JOHTO_... symbols and never alias Kanto.
    # A neutral chain retains the last effective name and floor, even through
    # multiple gates. Evaluate every statically possible predecessor identity.
    states={n:{key} for n,key in keys.items()};states.update({n:{k.get(n,('.JohtoUnknownName',0))} for n in neutral})
    for a in family:states.pop(a,None)
    for _,a,_,b in edges:need(a in states and b in states,'unclassified transition '+a+' -> '+b)
    changed=True
    while changed:
        changed=False
        for _,a,_,b in edges:
            if b in neutral:
                old=len(states[b]);states[b].update(states[a]);changed|=len(states[b])!=old
    result=[]
    for typ,a,o,b in sorted(edges):
        outcomes=set()
        for old in states[a]:
            if a==b or b in neutral:outcomes.add('silent');continue
            new=keys[b]
            if (a,b) in jr|kr or old==new or new[0] in ('AreaUnknownText','UndergroundPathName','IndigoPlateauName'):outcomes.add('silent')
            else:outcomes.add('show')
        result.append([typ,a,o,b,'+'.join(sorted(outcomes))])
    # Explicit guardrails, independent of the frozen transition snapshot.
    alph={n for n in j if n.startswith('JOHTO_RUINS_OF_ALPH_')}
    alph_out=symbol('RUINS_OF_ALPH')
    alph_rooms={symbol('RUINS_OF_ALPH_'+n) for n in ('RESEARCH_CENTER', 'KABUTO_CHAMBER', 'OMANYTE_CHAMBER', 'AERODACTYL_CHAMBER', 'HO_OH_CHAMBER', 'INNER_CHAMBER')}
    for typ,a,o,b,out in result:
        if enforce and a in alph_rooms | set(ALPH_HIDDEN_NAMES_413G) and b==alph_out:need(out=='silent','Alph outdoor return '+a+' -> '+b)
        if enforce and a==alph_out and b in alph_rooms:need(out=='show','Alph room entry '+a+' -> '+b)
        if enforce and a in alph and b in alph and b!=alph_out:
            need(out==('silent' if keys[a]==keys[b] else 'show'),'Alph interior transition '+a+' -> '+b)
        if enforce and ('@' in a or '@' in b):need(out=='silent','shared center repeated sign')
        if enforce and (a,b) in jr|kr:need(out=='silent','named local return repeated sign')
    if enforce:
        for room in alph_rooms:
            for a,b,want in ((alph_out,room,'show'),(room,alph_out,'silent')):
                got=[out for _,src,_,dst,out in result if (src,dst)==(a,b)]
                need(got and all(x==want for x in got),'Alph direction '+a+' -> '+b)
        # REF-413G: independently require the four actual item->word paths
        # to display a new identity (not merely match a changed snapshot).
        for fossil in ('KABUTO', 'OMANYTE', 'AERODACTYL', 'HO_OH'):
            item = symbol('RUINS_OF_ALPH_' + fossil + '_ITEM_ROOM')
            word = symbol('RUINS_OF_ALPH_' + fossil + '_WORD_ROOM')
            for a,b in ((item,word), (word,symbol('RUINS_OF_ALPH_INNER_CHAMBER'))):
                got=[out for _,src,_,dst,out in result if (src,dst)==(a,b)]
                need(got and all(x=='show' for x in got),'Alph hidden room entry '+a+' -> '+b)
            for room in (item,word):
                need((room,alph_out) in jr,'Alph hidden outdoor return '+room)
        # A real region/floor change remains visible; do not silence all indoor maps.
        witness=[(symbol('UNION_CAVE_B1F'),symbol('RUINS_OF_ALPH')),
                 (symbol('RUINS_OF_ALPH'),symbol('UNION_CAVE_B1F')),
                 (symbol('GOLDENROD_DEPT_STORE_1F'),symbol('GOLDENROD_DEPT_STORE_2F')),
                 (symbol('GOLDENROD_DEPT_STORE_6F'),symbol('GOLDENROD_DEPT_STORE_ROOF')),
                 (symbol('BURNED_TOWER_1F'),symbol('BURNED_TOWER_B1F')),
                 ('CELADON_MART_1','CELADON_MART_2'),('MUSEUM_1F','MUSEUM_2F')]
        for a,b in witness:
            got=[out for _,src,_,dst,out in result if (src,dst)==(a,b)]
            need(got and all(x=='show' for x in got),'meaningful new place/floor suppressed: '+a+' -> '+b)
    return {'johto_maps':len(j)+len(jn)+len(family),'johto_warps':len(w),'johto_connections':len(conn),'dynamic_center_returns':len(parents),'legacy_maps':len(k),'legacy_warp_rows':len(kw),'legacy_connection_rows':len(kc),'unresolved_legacy_rows':[list(x) for x in sorted(unresolved)],'cases':result}

def audit(root=ROOT):
    root=Path(root);report=audit_names(root);need(report['status']=='PASS_STATIC_ONLY',str(report['errors']))
    a=inventory(root);expected=json.loads((root/CONTRACT).read_text());need(a==expected,'transition matrix changed; review source/destination and update explicit contract, never auto-regenerate in gate')
    return {'status':'PASS_STATIC_ONLY',**{k:v for k,v in a.items() if k not in ('cases','unresolved_legacy_rows')},'cases':len(a['cases']),'outcomes':dict(Counter(x[-1] for x in a['cases'])),'unresolved_legacy_rows':a['unresolved_legacy_rows']}
if __name__=='__main__': print(json.dumps(audit(),ensure_ascii=False,indent=2))
