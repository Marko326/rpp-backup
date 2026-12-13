#!/usr/bin/env python3
"""Read-only preflight for ROM0-bound Johto Surf code and shared collision tables.

This is NOT a linker or exact free-space calculation. The included MAP may be
from a previous build and cannot certify the present source's linkability.
"""
from __future__ import annotations
try:
    from .rpp_version import active_label, version_at_least
except ImportError:  # direct CLI execution
    from rpp_version import active_label, version_at_least
import argparse
import hashlib
import json
import re
from pathlib import Path
try:
    from johto_surf_preflight import routine, shore_branch_valid, dispatcher_contract_ok
except ImportError:
    from tools.johto_surf_preflight import routine, shore_branch_valid, dispatcher_contract_ok

# Measured from the last user-submitted pre-relocation source, not a compiled ROM.
PREVIOUS_ROM0_INLINE_SURF_ESTIMATE = 196
MAX_ROM0_SURF_GATEWAY_BYTES = 40


def code_lines(source: str):
    for line in source.splitlines():
        code = line.split(';', 1)[0].strip()
        if code and not code.startswith('.'):
            yield code


def gateway_estimate(block: str) -> int:
    """Size precisely for the deliberately limited ROM0 Surf gateway subset."""
    a = block.find('callab JohtoOverworldSurfDecision')
    fallback = re.search(r'(?m)^\.legacySurfTile$', block[a:]) if a >= 0 else None
    if not fallback:
        raise ValueError('missing banked Surf call or legacy fallback label')
    b = a + fallback.start()
    size = 0
    for code in code_lines(block[a:b]):
        op = code.split(maxsplit=1)[0]
        if op == 'callab':
            size += 6  # ld hl,imm16; ld b,imm8; rst $18
        elif op == 'jp':
            size += 3
        elif op == 'jr':
            size += 2
        elif code == 'ld c, a':
            size += 1
        elif code.startswith('ld a, ['):
            size += 3
        else:
            raise ValueError('unmeasured new instruction in ROM0 Surf gateway: ' + code)
    return size


def source_version(project: Path) -> str:
    """Read the actual db literal, not comments or document version headings."""
    text = (project / 'data/game_version.asm').read_text(encoding='utf8')
    return active_label(text).removesuffix('@')


def map_version_record(path: Path) -> tuple[str, str]:
    """RPP's exported version note must identify the actual Red MAP entry."""
    text = path.read_text(encoding='utf-8-sig')
    current = re.findall(r'^当前版本[：:]\s*(REF-\d+[A-Z]?)@?\s*$', text, re.M)
    red = re.findall(r'^\s*-\s+patches/rppred\.map[：:]\s*(REF-\d+[A-Z]?)@?(?:\s*[（(][^\n]*[）)])?\s*$', text, re.M)
    if len(current) != 1 or len(red) != 1:
        raise ValueError('version note needs one current version and one patches/rppred.map version')
    return current[0], red[0]


def build_fingerprint(project: Path, map_path: Path) -> dict:
    """Owner-side reproducibility record, not an attestation of linker execution.

    Hash runtime sources/assets plus the build scripts. Exclude generated gfx,
    ROM/MAP outputs, audit scripts and export metadata. Record only immediately
    after a successful clean owner build; never retrofit this to an old MAP.
    """
    suffixes = {'.asm', '.png', '.blk', '.bin', '.bst', '.tilecoll', '.kmp', '.link'}
    dirs = ('audio', 'color', 'constants', 'crysaudio', 'data', 'engine', 'gfx',
            'home', 'macros', 'maps', 'scripts', 'text', 'pic')
    paths = {p for p in project.iterdir() if p.is_file() and p.suffix in suffixes}
    for dirname in dirs:
        paths.update(p for p in (project / dirname).rglob('*') if p.is_file() and p.suffix in suffixes | {'.map'})
    for rel in ('Makefile', '.rgbds-version', 'tools/Makefile', 'tools/common.h',
                'tools/gfx.c', 'tools/scan_includes.c', 'tools/pkmncompress.c'):
        if (project / rel).is_file():
            paths.add(project / rel)
    digest = hashlib.sha256()
    for path in sorted(paths, key=lambda p: p.relative_to(project).as_posix()):
        digest.update(path.relative_to(project).as_posix().encode('utf8') + b'\0')
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return {'schema': 1, 'target': 'red', 'version': source_version(project),
            'source_file_count': len(paths), 'source_sha256': digest.hexdigest(),
            'map_sha256': hashlib.sha256(map_path.read_bytes()).hexdigest()}


def inspect(project: Path, require_fresh_map: bool = False, minimum_rom0_slack: int = 64,
            version_record: Path | None = None, fingerprint_record: Path | None = None,
            *, require_map_layout: bool = False) -> dict:
    strict_layout = require_fresh_map or require_map_layout
    project = Path(project)
    issues = []
    warnings = []
    metrics = {}
    files = ('home/overworld.asm', 'home.asm', 'main.asm',
             'engine/johto_violet_field_skills.asm', 'macros/asm_macros.asm')
    try:
        sources = {name: (project/name).read_text(encoding='utf8') for name in files}
    except OSError as exc:
        return {'status': 'FAIL', 'issues': [str(exc)], 'warnings': [], 'metrics': {}}
    overworld = sources['home/overworld.asm']
    try:
        block = routine(overworld, 'CollisionCheckOnWater')
        current_size = gateway_estimate(block)
        metrics['rom0_gateway_bytes'] = current_size
        metrics['previous_inline_bytes_estimate'] = PREVIOUS_ROM0_INLINE_SURF_ESTIMATE
        metrics['estimated_rom0_bytes_released'] = PREVIOUS_ROM0_INLINE_SURF_ESTIMATE - current_size
        if current_size > MAX_ROM0_SURF_GATEWAY_BYTES:
            issues.append(f'ROM0 Surf gateway grew to {current_size} bytes (limit {MAX_ROM0_SURF_GATEWAY_BYTES})')
        if not shore_branch_valid(overworld, 'JohtoOverworldSurfDecision'):
            issues.append('ROM0 Surf branch/shore C register restore or C/Z routing is wrong')
        if any(re.search(r'\bcallab Johto\w+WaterAhead\b', line) for line in block.splitlines()):
            issues.append('old inline ROM0 Johto Surf water calls reintroduced')
    except ValueError as exc:
        issues.append(str(exc))
    main = sources['main.asm']
    if not re.search(r'SECTION "Johto Violet Field Skills", ROMX, BANK\[\$48\]\s*\nINCLUDE "engine/johto_violet_field_skills.asm"', main):
        issues.append('banked Surf helper must remain in available fixed ROMX Bank $48')
    field = sources['engine/johto_violet_field_skills.asm']
    if not dispatcher_contract_ok(field):
        issues.append('banked Surf dispatcher four-way flag contract is incomplete')
    try:
        banked = routine(field, 'JohtoOverworldSurfDecision')
        for name in ('Violet', 'NewBark', 'Cherrygrove', 'Route30', 'Route31', 'Route32', 'Ruins', 'UnionCave'):
            if not re.search(rf'(?m)^call Johto{name}WaterAhead$', banked):
                issues.append(f'banked Surf dispatcher missing Gold water check: {name}')
        if not re.search(r'(?m)^call JohtoCherrygroveShoreFloorAhead$', banked):
            issues.append('banked Surf dispatcher missing Cherrygrove shore FLOOR exception')
        if not re.search(r'(?m)^cp JOHTO_PILOT$', banked) or not re.search(r'(?m)^cp MAP_REGION_JOHTO$',banked):
            issues.append('banked Surf dispatcher missing tileset/region guards')
    except ValueError as exc:
        issues.append(str(exc))
    home = sources['home.asm']
    for name, path, size in (('JohtoPilot_Coll','johto.tilecoll',8),
                             ('JohtoHouse_Coll','johto_house.tilecoll',4),
                             ('JohtoUnionCave_Coll','johto_union_cave.tilecoll',21)):
        if f'{name}:: INCBIN "gfx/tilesets/{path}"' not in home or f'ASSERT {name}End - {name} == {size}' not in home:
            issues.append(f'{name} must keep its {size} bytes of unbanked collision data in ROM0')
    wrapper = sources['macros/asm_macros.asm']
    if not re.search(r'callab: MACRO\s+ld hl, \\1\s+ld b, BANK\(\\1\)\s+rst \$18', wrapper):
        issues.append('callab no longer matches assessed ROM0 6-byte call ABI')
    if not re.search(r'Bankswitch::(?s:.*?)\.Return\s+pop bc\s+ld a,b\s+ld \[H_LOADEDROMBANK\],a\s+ld \[MBC1RomBank\],a\s+ret', home):
        issues.append('Bankswitch must preserve C/Z flags during bank restoration')
    # REF-376O preserves the original HOME entry and moves only the middle
    # of GetMonHeader, after BANK(BaseStats) is already selected. Do not use
    # callab here: its clobbers would change the public ABI.
    version_file = project / 'data/game_version.asm'
    relocation = (version_file.is_file() and version_at_least(version_file.read_text(), 'REF-376O')) or 'GetMonHeaderBanked376O' in home
    if relocation:
        def clean(text):
            return '\n'.join(code_lines_with_labels(text))
        def code_lines_with_labels(text):
            return [line.split(';', 1)[0].strip() for line in text.splitlines()
                    if line.split(';', 1)[0].strip()]
        try:
            wrapper_code = clean(home.split('GetMonHeader::', 1)[1].split('GetPartyMonName2::', 1)[0])
            expected = ('ld a,[H_LOADEDROMBANK]\npush af\nld a,BANK(BaseStats)\n'
                        'ld [H_LOADEDROMBANK],a\nld [MBC1RomBank],a\n'
                        'call GetMonHeaderBanked376O\npop af\nld [H_LOADEDROMBANK],a\n'
                        'ld [MBC1RomBank],a\nret')
            if wrapper_code != expected:
                issues.append('GetMonHeader HOME gateway must select and restore the bank and AF with the original ABI')
            decoder = (project / 'engine/compact_mon_header.asm').read_text()
            body = clean(decoder.split('GetMonHeaderBanked376O::', 1)[1].split('ASSERT BANK(GetMonHeaderBanked376O)', 1)[0])
            # Hash of the comment-free, label-preserving REF-376N middle body;
            # the only additional instruction allowed is its new final RET.
            frozen = '93671311b45cd0ae7d826e6f3a4ea8d1945d40b9f75b9497db44d1ef917bb000'
            # 414H routes ordinary base rows through the full-identity metadata bridge.
            checked_414h = 'f2149cf92d3e2b02195fe4d05a74c9044082bf7491f44910acc0ec3d1d877472'
            if not body.endswith('\nret') or hashlib.sha256(body[:-4].encode()).hexdigest() not in (frozen, checked_414h):
                issues.append('GetMonHeader banked decoder differs from frozen original middle body')
            if ('ASSERT BANK(GetMonHeaderBanked376O) == BANK(BaseStats)' not in decoder or
                    not re.search(r'SECTION "bank30",ROMX,BANK\[\$30\]\s*\n\s*BaseStats: INCLUDE "data/base_stats.asm"(?:(?!SECTION).)*?INCLUDE "engine/compact_mon_header.asm"', main, re.S)):
                issues.append('GetMonHeader decoder must share the fixed BaseStats bank $30')
            predef = clean((project / 'home/predef.asm').read_text())
            if '.done\npop af\nld [H_LOADEDROMBANK], a\nld [MBC1RomBank], a\nret' not in predef:
                issues.append('Predef must restore selected bank before returning to banked decoder')
            metrics['ref376o_decoder_relocation'] = True
        except (OSError, IndexError) as exc:
            issues.append('GetMonHeader relocation source missing: ' + str(exc))
    # The attached MAP is a prior successful link, NOT a result from the
    # current sources. Detect its old local-label layout before trusting slack.
    map_path = project / 'patches/rppred.map'
    if map_path.exists():
        map_text = map_path.read_text(encoding='utf8', errors='replace')
        rom0 = re.search(r'ROM0 bank #0:(.*?)(?=ROMX bank #1:)', map_text, re.S)
        if rom0:
            old_labels = ('CollisionCheckOnWater.checkNewBarkSurf',
                          'CollisionCheckOnWater.checkRoute32Surf')
            new_label = 'CollisionCheckOnWater.johtoSurfNotWater'
            stale = (any(label in rom0.group(1) for label in old_labels)
                     or new_label not in rom0.group(1))
            if relocation:
                bank30 = re.search(r'(?ms)^ROMX bank #48:(.*?)(?=^ROMX bank #|^WRAM|\Z)', map_text)
                marker = bool(bank30 and re.search(r'(?m)^\s+\$[0-9a-fA-F]+ = GetMonHeaderBanked376O\s*$', bank30.group(1)))
                metrics['map_ref376o_decoder_in_bank30'] = marker
                stale |= not marker
            metrics['rom0_map_is_from_new_dispatcher'] = not stale
            m = re.search(r'SLACK: \$([0-9a-fA-F]+)', rom0.group(1))
            if m:
                slack = int(m.group(1), 16)
                metrics['map_rom0_slack_bytes'] = slack
                metrics['map_rom0_minimum_required_bytes'] = minimum_rom0_slack
                if stale:
                    metrics['previous_map_rom0_slack_bytes'] = slack
                    warnings.append(f'old MAP ROM0 slack {slack} B is stale: no evidence of this source linking')
                elif slack < minimum_rom0_slack:
                    # Source-only audit may be run on a delivered ZIP containing
                    # a MAP from a *previous* successful link. A matching set
                    # of labels is not proof that this MAP was built from the
                    # present sources. The strict owner-build gate still FAILS.
                    # Here we make the capacity deficit visible as a warning;
                    # --require-fresh-map refuses it without exception.
                    shortage = (f'MAP ROM0 slack {slack} B below safety minimum '
                                f'{minimum_rom0_slack} B')
                    if strict_layout:
                        issues.append(shortage)
                    else:
                        warnings.append(shortage + '; source-only audit cannot certify build')
            elif strict_layout:
                issues.append('MAP has no parseable ROM0 SLACK')
            if stale and strict_layout:
                issues.append('MAP lacks current relocation evidence; obtain a fresh user-side link')
        elif strict_layout:
            issues.append('MAP lacks ROM0 bank section')
    elif strict_layout:
        issues.append('no MAP supplied: user-side linking is required')
    # Layout compatibility and freshness are independent. A version mismatch
    # must fail strict mode even if old/new symbol addresses are identical.
    if map_path.exists():
        record = Path(version_record) if version_record is not None else project / 'patches/RPP_MAP_版本说明.md'
        try:
            actual = source_version(project)
            note_version, map_version = map_version_record(record)
            metrics.update(source_version=actual, map_record_current_version=note_version,
                           map_record_red_version=map_version)
            if actual != note_version or actual != map_version:
                raise ValueError(f'MAP version mismatch: source {actual}, note {note_version}, Red MAP {map_version}')
            metrics['map_version_matches_source'] = True
        except (OSError, UnicodeError, ValueError) as exc:
            metrics['map_version_matches_source'] = False
            message = 'MAP version evidence missing or invalid: ' + str(exc)
            (issues if strict_layout else warnings).append(message)
        if fingerprint_record is not None:
            try:
                recorded = json.loads(Path(fingerprint_record).read_text(encoding='utf8'))
                expected_record = build_fingerprint(project, map_path)
                if recorded != expected_record:
                    raise ValueError('source or Red MAP fingerprint mismatch')
                metrics['map_build_fingerprint_matches'] = True
            except (OSError, UnicodeError, ValueError) as exc:
                metrics['map_build_fingerprint_matches'] = False
                issues.append('MAP build fingerprint invalid: ' + str(exc))
        else:
            metrics['map_build_fingerprint_matches'] = False
            message = 'No owner-build fingerprint: version metadata and layout cannot prove same-version source freshness'
            (issues if require_fresh_map else warnings).append(message)
    elif fingerprint_record is not None:
        issues.append('MAP build fingerprint supplied without MAP')
    warnings.append('STATIC ONLY: user-side rgblink + freshly generated MAP required for ROM0 capacity acceptance')
    return {'status':'PASS_STATIC_ONLY' if not issues else 'FAIL',
            'issues':issues,'warnings':warnings,'metrics':metrics}


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--require-fresh-map', action='store_true',
                        help='require matching owner-build fingerprint, MAP layout, version record and 64B capacity policy')
    parser.add_argument('--map-version-record', type=Path, help='RPP MAP export note (default patches/RPP_MAP_版本说明.md)')
    parser.add_argument('--build-fingerprint', type=Path, help='verify owner-build SHA256 record (required for --require-fresh-map)')
    parser.add_argument('--record-build-fingerprint', type=Path, help='capture record immediately after successful owner build; not retrospective proof')
    args=parser.parse_args()
    if args.record_build_fingerprint and args.build_fingerprint:
        parser.error('record and verification are separate operations')
    if args.record_build_fingerprint and args.require_fresh_map:
        parser.error('recording a fingerprint is not verification; use separate commands')
    result=inspect(args.root, require_fresh_map=args.require_fresh_map,
                   require_map_layout=bool(args.record_build_fingerprint),
                   version_record=args.map_version_record, fingerprint_record=args.build_fingerprint)
    if args.record_build_fingerprint and result['status'] == 'PASS_STATIC_ONLY':
        record = build_fingerprint(args.root, args.root / 'patches/rppred.map')
        # Never overwrite an older record to make a mismatch disappear.
        with args.record_build_fingerprint.open('x', encoding='utf8') as out:
            json.dump(record, out, indent=2, ensure_ascii=False)
            out.write('\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result['status']=='PASS_STATIC_ONLY' else 1


if __name__=='__main__':
    raise SystemExit(main())
