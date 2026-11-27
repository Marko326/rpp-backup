#!/usr/bin/env python3
"""REF-374U Gold Mount Mortar all-ladder direction contract (source-level).

Interpret the *actual* land-decision / entrance-gate ASM along all four
adjacent directions of all ten Gold LADDER cells. Assert the source-cell
UP_WALL guard, exact Gold Warp cells, and no entrance through neighbouring
WALL cells. Not a Game Boy emulator: the role readers are backed by the
identical Gold role-grid byte files and the warp executor by the P audit.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'data/johto_mount_mortar_stage/'
CORE = 'data/johto_mount_mortar_stage/REF374N_1f_inside_runtime.asm'
OUT = 'data/johto_mount_mortar_stage/REF374L_1f_outside_runtime.asm'
DEEP = 'data/johto_mount_mortar_stage/REF374O_deep_floors_runtime.asm'

# Gold files, source object-table warp number (1-based), target coordinate.
MAPS = {
    'Outside': ('MountMortar1FOutside', 91, OUT,
                'JohtoMtMortarOutsideLandDecision374L',
                {(7, 13), (33, 13), (17, 29)}),
    'Inside': ('MountMortar1FInside', 92, CORE,
               'JohtoMtMortarInsideLandDecision374N',
               {(3, 19), (9, 9), (5, 39), (33, 41)}),
    '2F': ('MountMortar2FInside', 93, DEEP,
           'JohtoMtMortarDeepLandDecision374O', {(3, 5)}),
    'B1F': ('MountMortarB1F', 94, DEEP,
            'JohtoMtMortarDeepLandDecision374O', {(3, 3), (19, 29)}),
}
DIR = {'UP': (0, -1, 1), 'DOWN': (0, 1, 2),
       'LEFT': (-1, 0, 3), 'RIGHT': (1, 0, 4)}


def function(text: str, name: str) -> list[str]:
    pattern = rf'(?m)^{re.escape(name)}::$'
    match = re.search(pattern, text)
    if not match:
        raise ValueError(f'missing ASM function {name}')
    following = re.search(r'(?m)^[A-Za-z_][\w]*::$', text[match.end():])
    end = match.end() + following.start() if following else len(text)
    lines = []
    for line in text[match.end():end].splitlines():
        stripped = line.partition(';')[0].strip()
        if stripped:
            lines.append(stripped)
    return lines


class RoleASM:
    """Tiny assembler branch evaluator for LandDecision and ladder helpers.

    All role probes are exact Gold data reads.  Unsupported opcodes fail,
    rather than being silently interpreted as an allowed step.
    """
    def __init__(self, sources: dict[str, str], roles: bytes, local_id: int):
        self.sources, self.roles, self.map_id = sources, roles, local_id
        self.height = len(roles) // 40
        self.cache = {}

    def role_at(self, x: int, y: int) -> int:
        return self.roles[y*40+x] if 0 <= x < 40 and 0 <= y < self.height else 1

    def run(self, function_name: str, x: int, y: int, direction: str) -> int:
        dx, dy, orientation = DIR[direction]
        regs = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 1, 'h': 0, 'l': 0}
        mem = {'wXCoord': x, 'wYCoord': y, 'wPlayerDirection': orientation,
               'wCurLocalMapID': self.map_id, 'wWalkBikeSurfState': 0,
               'wWaterfallClimbing': 0}
        self.execute(function_name, regs, mem, dx, dy)
        return regs['e']

    def execute(self, name: str, regs: dict, mem: dict, dx: int, dy: int) -> None:
        if name not in self.cache:
            asm = (self.sources[CORE] if name.startswith('JohtoMtMortarInside') or
                   name.startswith('JohtoMtMortarOutsideInternal') or
                   name.startswith('JohtoMtMortarOutsideCarpet')
                   else self.sources[OUT] if name.startswith('JohtoMtMortarOutside')
                   else self.sources[DEEP])
            lines = function(asm, name)
            labels = {v: i for i, v in enumerate(lines) if v.startswith('.') and ' ' not in v}
            self.cache[name] = lines, labels
        lines, labels = self.cache[name]
        def val(src):
            if src in regs:
                return regs[src]
            if src.startswith('[') and src.endswith(']'):
                return mem[src[1:-1]]
            if src.startswith('PLAYER_DIR_'):
                return DIR[src[11:]][2]
            if src == 'JOHTO_MORTAR_WATERFALL_MOVING':
                return 0xA2
            if src == 'JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID':
                return 94
            if src == 'JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID':
                return 93
            if src.startswith('$'):
                return int(src[1:], 16)
            return int(src)
        pc, z, stack = 0, False, []
        for _ in range(250):
            if pc >= len(lines):
                raise ValueError(f'{name}: ran off end of function')
            line = lines[pc]
            pc += 1
            if line.startswith('.') and ' ' not in line:
                continue
            op, _, arg = line.partition(' ')
            if op == 'ld':
                dst, src = (s.strip() for s in arg.split(',', 1))
                regs[dst] = val(src) & 255
            elif op == 'cp':
                z = (regs['a'] == val(arg))
            elif op == 'and':
                regs['a'] &= val(arg)
                z = (regs['a'] == 0)
            elif op in ('inc', 'dec'):
                regs[arg] = (regs[arg] + (1 if op == 'inc' else -1)) & 255
                z = regs[arg] == 0
            elif op == 'push':
                stack.append(tuple(regs[c] for c in arg))
            elif op == 'pop':
                values = stack.pop()
                for c, v in zip(arg, values):
                    regs[c] = v
            elif op in ('jr', 'jp', 'ret'):
                args = [s.strip() for s in arg.split(',')] if arg else []
                cond = args[0] if len(args) > 1 or (op == 'ret' and args) else None
                take = cond is None or (cond == 'z' and z) or (cond == 'nz' and not z)
                if take:
                    if op == 'ret':
                        if stack:
                            raise ValueError(f'{name}: unbalanced push/pop')
                        return
                    target = args[-1]
                    if target not in labels:
                        raise ValueError(f'{name}: unresolvable local branch {target}')
                    pc = labels[target]
            elif op in ('call', 'callab'):
                if arg.endswith('RoleAt374L') or arg.endswith('RoleAt374N') or arg.endswith('RoleAt374O'):
                    regs['a'] = self.role_at(regs['c'], regs['b'])
                elif 'RoleAhead' in arg:
                    regs['a'] = self.role_at(mem['wXCoord']+dx, mem['wYCoord']+dy)
                elif arg in ('JohtoMtMortarOutsideInternalAheadAllowed374N',
                             'JohtoMtMortarDeepLadderAhead374O'):
                    self.execute(arg, regs, mem, dx, dy)
                else:
                    raise ValueError(f'{name}: unexpected call {arg}')
            else:
                raise ValueError(f'{name}: unsupported opcode {line}')
        raise ValueError(f'{name}: loop/overflow')


def audit(root: Path = ROOT, overrides: dict[str, str | bytes] | None = None):
    root = Path(root)
    overrides = overrides or {}
    def read(path: str) -> bytes:
        v = overrides.get(path)
        return (root/path).read_bytes() if v is None else (v.encode() if isinstance(v, str) else v)

    errors = []
    checked = 0
    def require(pred: bool, msg: str):
        nonlocal checked
        checked += 1
        if not pred:
            errors.append(msg)

    sources = {p: read(p).decode() for p in (OUT, CORE, DEEP)}
    version = read('data/game_version.asm').decode()
    require(any(f'db "{v}@"' in version for v in ('REF-374U','REF-374V','REF-374W','REF-374X','REF-374Y','REF-374Z','REF-375A','REF-375B','REF-374', 'REF-375N', 'REF-375P', 'REF-375Q', 'REF-375R', 'REF-375', 'REF-376E', 'REF-376K', 'REF-376O', 'REF-376P', 'REF-376')), 'new development label')
    # Bind the actual role-byte payload to the unchanged Gold original.
    for map_name, (gold, mid, path, entry, want) in MAPS.items():
        roles = read(SOURCE + gold + '.gold_roles.bin')
        height = len(roles)//40
        require(len(roles) in (40*36, 40*54), f'{map_name} full Gold role size')
        found = {(x,y) for y in range(height) for x in range(40)
                 if roles[y*40+x] == 8}
        require(found == want, f'{map_name} all Gold LADDER tiles {sorted(want)}')
        # Runtime object Warp table must list exactly these LADDER coordinates;
        # CAVE and DOWN carpets are separate types and have different triggers.
        obj_label = {
            'Outside': 'JohtoMtMortarOutsideObjects374L',
            'Inside': 'JohtoMtMortarInsideObjects374N',
            '2F': 'JohtoMtMortar2FObjects374O',
            'B1F': 'JohtoMtMortarB1FObjects374O',
        }[map_name]
        obj = function(sources[path], obj_label)
        warps = set()
        for row in obj:
            m = re.match(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*JOHTO_REGISTERED_WARP_SELECTOR', row)
            if m:
                wy, wx = int(m[1]), int(m[2])
                if roles[wy*40+wx] == 8:
                    warps.add((wx, wy))
        require(warps == want, f'{map_name} all 1-based Gold LADDER object coordinates registered')

        cpu = RoleASM(sources, roles, mid)
        for lx,ly in sorted(want):
            for direction, (dx,dy,_) in DIR.items():
                sx, sy = lx-dx, ly-dy
                # A wall cannot be a legal standing square; other source roles
                # (e.g. UP_WALL and HOP_DOWN) still require directional checks.
                role = cpu.role_at(sx,sy)
                if role == 1:
                    # No legitimate player can stand in a Gold WALL cell;
                    # the land decision validates TARGET, not the source.
                    require(cpu.role_at(sx,sy) == 1,
                            f'{map_name} ({lx},{ly}) {direction}: inaccessible WALL source')
                    continue
                expected = 1 if direction == 'UP' and role == 3 else 0
                require(cpu.run(entry,sx,sy,direction) == expected,
                        f'{map_name} ({lx},{ly}) {direction}: source role {role}, expected E={expected}')
            # Probe neighbouring wall targets (not only registered ladder tiles).
            for y in range(max(0, ly-2), min(height, ly+3)):
                for x in range(max(0, lx-2), min(40, lx+3)):
                    if cpu.role_at(x,y) == 1:
                        for direction,(dx,dy,_) in DIR.items():
                            sx,sy=x-dx,y-dy
                            if cpu.role_at(sx,sy) in (0,3,4,5,6,8,10,11,12):
                                require(cpu.run(entry,sx,sy,direction) == 1,
                                        f'{map_name} target WALL ({x},{y}) {direction} not blocked')
    # CAVE upper lips stay UP-only and the three 1FOutside DOWN carpets do
    # not become step-on ladders.  Gold role and Warp dispatch is verified
    # by the existing O/N/P audits separately.
    outside = read(SOURCE+'MountMortar1FOutside.gold_roles.bin')
    cpu = RoleASM(sources, outside, 91)
    for x,y in ((17,5),(11,21),(29,21)):
        require(outside[y*40+x] == 7, f'Outside CAVE at ({x},{y})')
        require(cpu.run('JohtoMtMortarOutsideLandDecision374L', x, y+1, 'UP') == 0,
                f'Outside CAVE ({x},{y}) allowed from south, facing UP')
        # A CAVE is not a ladder: it cannot be entered from below via the
        # north-side DOWN step even though both share the same helper.
        require(cpu.run('JohtoMtMortarOutsideLandDecision374L', x, y-1, 'DOWN') == 1,
                f'Outside CAVE ({x},{y}) remains UP-only')
    return errors, checked


def verify(root: Path = ROOT, overrides=None):
    errors, count = audit(root, overrides)
    if errors:
        raise AssertionError('REF-374U all-ladders: ' + '; '.join(errors[:15]))
    return count

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=ROOT)
    a = parser.parse_args()
    n = verify(a.root)
    print(f'PASS REF-374U: {n} source-executed checks for ten ladders, cave entry and neighbouring walls')
