#!/usr/bin/env python3
"""REF-376B static Route41 Whirlpool source / geometry checks; no ROM build."""
from __future__ import annotations
import argparse
import re
from pathlib import Path

TARGETS = ((22, 12), (42, 24), (6, 30), (28, 48))
ENGINE = 'engine/overworld/johto_whirlpool_376a.asm'
WEST = 'data/johto_west_sea_runtime_299.asm'
FIELD = 'engine/overworld/field_moves.asm'
MENU = 'engine/menu/start_sub_menus.asm'
LOOKUP = 'engine/menu/text_box.asm'
ROLES = 'maps/johto_pilot/Route41.roles.bin'
BLOCKS = 'maps/johto_pilot/Route41.runtime.blk'


def audit(root: Path, gold: Path | None = None, overrides=None) -> list[str]:
    overrides = overrides or {}
    errors = []
    def txt(path):
        return overrides.get(path, (root/path).read_text())
    def raw(path):
        return overrides.get(path, (root/path).read_bytes())
    def need(ok, desc):
        if not ok:
            errors.append(desc)
    def section(s, start, end):
        return s.split(start,1)[-1].split(end,1)[0]
    # Gold quadrants, one guarded write per safe VBlank; retain the original
    # live A/Party/role checks below. The phase is not a saved field.
    # REF-376D: last successful user Red MAP (376A), not a fresh link.
    # $2A: 14819 B contiguous slack; $2C: 185 B slack + 1858 B Move Names.
    # Count each LR35902 instruction as <=3 bytes, including the added hook.
    # This bounds THIS animation delta only, not unrelated future sections.
    text = txt('text.asm')
    need(bool(re.search(r'^MOVE_NAMES\s+EQU \$2A\s*$', text, re.M)) and
         'SECTION "Move Names", ROMX, BANK[MOVE_NAMES]' in text and
         'INCLUDE "text/move_names.asm"' in text, 'Move Names must move from $2C to $2A')
    need('SECTION "bank2C",ROMX,BANK[$2C]' in txt('color/color.asm') and
         'INCLUDE "color/vblank.asm"' in txt('color/color.asm'), 'VBlank must stay in $2C')
    home = txt('home.asm')
    need(bool(re.search(r'ld a,\s*BANK\(MoveNames\)\s*ld \[wPredefBank\],\s*a\s*call GetName', home)), 'GetMoveName dynamic bank ABI')
    need('NamePointers::\n\tdw MonsterNames\n\tdw MoveNames\n\tdw MoveNames' in home and
         'ld a,[wPredefBank]\n\tld [H_LOADEDROMBANK],a\n\tld [MBC1RomBank],a' in home and
         'ld a,[wPredefBank]\n\tld [wcd6d + 2],a' in home, 'GetName pointer / bank metadata ABI')
    need('ld a,[wcd6d + 2]\n\tcall FarCopyData2' in txt('engine/name_compression.asm'), 'packed name far copy bank ABI')
    for path, count in (('engine/battle/primary_type_move.asm',5),('engine/battle/core.asm',1),('engine/battle/bank_e_misc.asm',1)):
        need(len(re.findall(r'ld a,\s*BANK\(MoveNames\)\s*ld \[wPredefBank\],\s*a\s*ld a,\s*MOVE_NAME\s*ld \[wNameListType\],\s*a\s*call GetName',txt(path))) == count, 'dynamic move-name caller ABI: '+path)
    # Raw source character count is an upper bound for the packed ASCII names.
    names = re.findall(r'^\s*db\s+"([^"\n]*)"\s*(?:;[^\n]*)?$', txt('text/move_names.asm'), re.M)
    need(len(names) > 200 and sum(map(len,names)) <= 14819 - 64, 'Move Names exceeds historical $2A budget')
    vb=txt('color/vblank.asm')
    anim=section(vb,'JohtoSeaAnimationMap376D:', '; This is the last vblank')
    code = [line.split(';',1)[0].strip() for line in anim.splitlines()]
    instructions = [line for line in code if line and not line.startswith(('.', 'dw ', 'INCBIN ', 'ASSERT ')) and not line.endswith(':')]
    need(all(line.split()[0] in {'ld','cp','ret','jr','jp','and','xor','inc','sub','add','rrca','swap','dec'} for line in instructions), 'unknown Whirlpool instruction in capacity estimate')
    need(3*len(instructions) + 8 + 256 + 96 + 32 <= 185 + 1858 - 64, 'Whirlpool exceeds historical $2C budget after relocation')
    guard=anim.split('ld a, [rSVBK]',1)[0]
    for token in ('cp JOHTO_PILOT\n    ret nz', 'cp JOHTO_ROUTE_41_LOCAL_ID', 'cp JOHTO_ROUTE_40_LOCAL_ID',
                  'cp JOHTO_CIANWOOD_CITY_LOCAL_ID','cp OUTDOOR', 'ld a, [wIsInBattle]',
                  'ld a, [H_AUTOBGTRANSFERENABLED]', 'cp $90', 'cp $94',
                  'ld a, [rSTAT]\n    and %11\n    cp 1\n    ret nz', 'ld a, [rVBK]\n    and 1\n    ret nz'):
        need(token in guard, 'Whirlpool missing pre-write guard: '+token)
    need('call JohtoSeaAnimationMap376D\n    jr nz, .stockMovingBg376D\n    call JohtoAnimateWhirlpool376B\n    jr .afterSea376D' in vb and
         '.stockMovingBg376D\n    call JohtoSeaRestorePalette376D\n    ld a, [wCurMapTileset]\n    cp JOHTO_TOWER\n    jr nz, .stockTiles387A\n    callab JohtoTowerAnimate387A\n    jr .afterSea376D\n.stockTiles387A\n    call UpdateMovingBgTiles' in vb and
         'jr nz,.mapLoadMovingBg376D' in vb, 'Whirlpool outside protected VBlank hook')
    for token in ('cp 104', 'cp 13', 'sub 13', 'sub 6', 'cp 4', 'rrca\n    rrca\n    and $c0',
                  'and 3 ; Whirlpool repeats every four Gold ticks\n    swap a\n    add b', 'ld b, $10', 'ld [de], a',
                  'dw vTileset + $32 * $10, vTileset + $33 * $10',
                  'dw vTileset + $42 * $10, vTileset + $43 * $10',
                  'ASSERT @ - .frames == 4 * 4 * $10'):
        need(token in anim, 'Whirlpool schedule/copy contract: '+token)
    phase=section(anim,'ld a, 2\n    ld [rSVBK], a','ld a, c\n    ld [rSVBK], a')
    need(phase.count('cp 104') == 2 and 'ld [W2_JohtoWhirlpoolPhase], a' in phase and not re.search(r'^\s*(?:push|pop|call|ret)\b',phase,re.M), 'Whirlpool WRAM2 bank ABI')
    need('W2_JohtoWhirlpoolPhase          EQU $d7a2' in txt('color/wram.asm') and
         'ld [W2_JohtoWhirlpoolPhase], a' in txt('engine/johto_south_roofs_269.asm'), 'Whirlpool phase/reset contract')
    need('gfx/tilesets/whirlpool/%.2bpp: tools/gfx =' in txt('Makefile'), 'Whirlpool source frame trimming not disabled')
    for i in range(1,5):
        asset=f'gfx/tilesets/whirlpool/{i}.png'
        need(f'INCBIN "gfx/tilesets/whirlpool/{i}.2bpp"' in anim, 'Whirlpool quadrant asset missing')
        data=raw(asset)
        need(data[:8]==b'\x89PNG\r\n\x1a\n' and int.from_bytes(data[16:20],'big')==8 and int.from_bytes(data[20:24],'big')==32, 'Whirlpool 8x32 source dimensions')
        if gold: need(data==(gold/asset).read_bytes(), 'Whirlpool source differs from Gold '+asset)
    atlas=raw('gfx/blocksets/johto.bst')
    need({i//16 for i,v in enumerate(atlas) if v in (0x32,0x33,0x42,0x43)}=={7}, 'Whirlpool tiles overlap other block art')
    code, west, field, menu, lookup = map(txt, (ENGINE, WEST, FIELD, MENU, LOOKUP))
    blocks, roles = raw(BLOCKS), raw(ROLES)
    need(len(blocks)==25*27 and len(roles)==50*54, 'Route41 dimensions')
    need(blocks == raw('maps/johto_pilot/Route41.gold.blk'), 'runtime blocks must remain Gold-exact')
    if len(blocks)==675 and len(roles)==2700:
        actual = {(i%25*2,i//25*2) for i,v in enumerate(blocks) if v==7}
        need(actual==set(TARGETS), 'four and only four original $07 blocks')
        for x,y in TARGETS:
            quad = tuple(roles[(y+dy)*50+x+dx] for dy,dx in ((0,0),(0,1),(1,0),(1,1)))
            need(quad==(1,1,2,1), f'initial Whirlpool/Buoy/Water/Buoy at {x},{y}')
            need(3+(y//2+3)*31+x//2 < 0x514, 'live map buffer bounds')
    table = section(code,'\n.targets\n','JohtoWhirlpoolActionTarget376A:')
    pairs = tuple((int(x),int(y)) for x,y in re.findall(r'^\s*db (\d+), (\d+)\s*$',table,re.M))
    need(pairs==TARGETS, 'exact target table')
    for x,y in TARGETS:
        need(f'db {x}, {y}\n    dw wOverworldMap + ({y} / 2 + 3) * (JOHTO_ROUTE_41_WIDTH + 6) + {x} / 2 + 3' in table, f'pointer formula {x},{y}')
    identity = section(code,'JohtoWhirlpoolBlockAhead376A::','\n.targets\n')
    need(all(f'cp {sym}\n    jp nz, .no' in identity for sym in ('JOHTO_RUNTIME_MAP_HANDLE','MAP_REGION_JOHTO')) and 'cp JOHTO_ROUTE_27_LOCAL_ID\n    jr z, .supported379B\n    cp JOHTO_ROUTE_41_LOCAL_ID\n    jr z, .supported379B\n    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID\n    jp nz, .no' in identity, 'map/region identity gate')
    need('db 66, 14\n    dw wOverworldMap + (14 / 2 + 3) * (40 + 6) + 66 / 2 + 3' in identity, 'Route27 exact live target')
    for direction,op in [('UP','dec c'),('DOWN','inc c'),('LEFT','dec b'),('RIGHT','inc b')]:
        need(f'cp PLAYER_DIR_{direction}' in identity and op in identity, f'{direction} target')
    target = section(code,'JohtoWhirlpoolActionTarget376A:','TryJohtoWhirlpool376A::')
    need('cp 2\n    jr nz, .no' in target and 'cp $07\n    jr nz, .no' in target, 'Surf and uncleared-block gates')
    a = section(code,'TryJohtoWhirlpool376A::','JohtoWhirlpoolParty376A::')
    need('ld d, WHIRLPOOL\n    callab HasPartyMove\n    jr nz, .hint' in a, 'A checks actual party move')
    need('call PrintTextAndYesNoChoice\n    jr nz, .closeUnchanged' in a, 'No preserves block')
    need('call JohtoWhirlpoolExecute376D' in a and 'ld [hl], $36' not in a, 'A delegates to unified map execution')
    party = section(code,'JohtoWhirlpoolParty376A::','JohtoWhirlpoolResume376D::')
    need('call JohtoWhirlpoolActionTarget376A\n    jr nc, .invalid' in party and 'ld [wJohtoWhirlpoolPending], a' in party and 'ld [hl], $36' not in party and 'call PlaySound' not in party and 'scf\n    ret' in party, 'Party target and success')
    need(not any(x in party for x in ('callab Text2_EnterTheText','callab Text3_DrakesDeception','call CloseTextDisplay','jp CloseTextDisplay')), 'no nested Party text close')
    resume = section(code,'JohtoWhirlpoolResume376D::','JohtoWhirlpoolExecute376D:')
    execute = section(code,'JohtoWhirlpoolExecute376D:','WantWhirlpool376AText:')
    def ordered(body, tokens):
        pos = 0
        for token in tokens:
            pos = body.find(token, pos)
            if pos < 0: return False
            pos += len(token)
        return True
    need(ordered(resume, ('ld a, [wJohtoWhirlpoolPending]', 'ld [wJohtoWhirlpoolPending], a',
          'cp c', 'call JohtoWhirlpoolActionTarget376A', 'callab RedrawMapView',
          'callab Text2_EnterTheText', 'ld [wWhichPokemon], a', 'call JohtoWhirlpoolExecute376D',
          'ld [hJoyPressed], a', 'ld [hJoyHeld], a', 'ld [hJoyReleased], a')), 'menu one-shot / map restoration / consumed input')
    need(ordered(execute, ('call GetPartyMonName2', 'call PrintText', 'call ManualTextScroll',
          'callab Text3_DrakesDeception', 'call JohtoWhirlpoolActionTarget376A', 'ret nc',
          'ld [hl], $36', 'call LoadCurrentMapView', 'call WaitForSoundToFinish',
          'ld a, GSSFX_WHIRLPOOL', 'call PlaySound', 'call WaitForSoundToFinish',
          'callab RedrawMapView')), 'shared Gold order: close, prepare, wait SFX, publish')
    need(code.count('ld [hl], $36') == 1 and code.count('ld a, GSSFX_WHIRLPOOL') == 1, 'one replacement / sound implementation')
    need('call CloseTextDisplay' not in execute and 'call CloseTextDisplay' not in resume, 'no unsafe HOME text close')
    need('ASSERT wJohtoWhirlpoolPending == $cd55' in txt('wram.asm') and
         'ASSERT wFlashCaveVisitState == $cc95' in txt('wram.asm') and
         ordered(txt('wram.asm'), ('wWhichTrade::', 'wJohtoWhirlpoolPending::', 'wStandingOnWarpPadOrHole::')) and
         ordered(txt('engine/overworld/clear_variables.asm'), ('xor a', 'ld hl, wWhichTrade', 'ld bc, wStandingOnWarpPadOrHole - wWhichTrade', 'call FillMemory')), 'pending reset / no WRAM layout shift')
    need(ordered(txt('engine/johto_ice_path_slide_368f.asm').split('JohtoOverworldInjectSpecialMovement375B::',1)[1], ('cp JOHTO_RUNTIME_MAP_HANDLE', 'cp MAP_REGION_JOHTO', 'cp JOHTO_ROUTE_41_LOCAL_ID', 'ld a, [wJohtoWhirlpoolPending]', 'cp PARTY_LENGTH + 1', 'callab JohtoWhirlpoolResume376D', 'ret c')) and
         ordered(txt('home/overworld.asm'), ('call JoypadOverworld', 'callab JohtoOverworldInjectSpecialMovement375B', 'callba SafariZoneCheck')), 'resume only at existing completed-step boundary')
    need('INCLUDE "engine/overworld/johto_whirlpool_376a.asm"' in txt('main.asm') and
         txt('main.asm').count('INCLUDE "engine/overworld/clear_variables.asm"') == 1 and
         'INCLUDE "engine/overworld/clear_variables.asm"' in txt('main.asm'), 'existing map-entry clear remains linked')
    need('WantWhirlpool376AText:\n    text "Want to use"\n    line "Whirlpool?@@"' in code and 'line "Whirlpool!@@"' in code and 'para "A #mon may be"' in code and 'line "Whirlpool here!@@"' in code and 'text "A whirlpool is in"' not in code, 'RPP title-case and direct prompt dialogue')
    for token in ('cp 104', 'cp 3\n    jp z, .palette', 'cp 5\n    jr z, .flower',
                  'ld de, vTileset + $14 * $10', 'ld de, vTileset + $03 * $10',
                  'ld de, W2_BgPaletteData + PAL_BG_WATER * 8',
                  'ld [W2_BgPaletteDataBuffer + PAL_BG_WATER * 8], a',
                  'ld [W2_BgPaletteDataModified], a', 'ld [W2_ForceBGPUpdate], a',
                  'cp $e4 ; never overlay', 'jp nz, JohtoSeaRestorePalette376D'):
        need(token in anim, 'Gold sea animation / palette staging: '+token)
    need('[rBGPD]' not in anim and 'ld [W2_BgPaletteData + ' not in anim, 'no direct palette hardware / source palette mutation')
    need('gfx/tilesets/johto_sea_anim/%.2bpp: tools/gfx =' in txt('Makefile'), 'Gold sea frame trimming disabled')
    for name, source, height in (('water','water/water',32),('flower1','flower/cgb_1',8),('flower2','flower/cgb_2',8)):
        path = f'gfx/tilesets/johto_sea_anim/{name}.png'
        data = raw(path)
        need(data[:8]==b'\x89PNG\r\n\x1a\n' and int.from_bytes(data[16:20],'big')==8 and int.from_bytes(data[20:24],'big')==height, 'Gold sea frame dimensions: '+name)
        need(f'INCBIN "gfx/tilesets/johto_sea_anim/{name}.2bpp"' in anim, 'Gold sea frame link: '+name)
        if gold: need(data == (gold/f'gfx/tilesets/{source}.png').read_bytes(), 'Gold sea frame differs: '+name)
    role = section(west,'JohtoWestSeaSpatialRoleAhead::','JohtoWestSeaSpatialStep::')
    need(ordered(role, ('cp 1\n    ret nz', 'call JohtoWhirlpoolBlockAhead376A',
          'jr nc, .unchanged376A', 'ld a, [hl]', 'cp $36',
          'jr z, .whirlpoolWater376E', 'cp $07', 'jr nz, .unchanged376A',
          'ld a, [wWalkBikeSurfState]', 'cp 2', 'jr nz, .unchanged376A',
          '.whirlpoolWater376E\n', 'ld e, 2\n    ret')), 'exact live $07 Surf / $36 water role only')
    step = section(txt('engine/johto_ice_path_slide_368f.asm'), 'JohtoIcePathArmAfterStep368F::', 'JohtoIcePathArmAfterLedge374I::')
    need(ordered(step, ('bit 7, a ; scripted movement', 'jr nz, .clear', 'bit 6, a ; jumping',
          'jr nz, .clear', 'cp 2 ; Surf', 'jr z, .surfStep376E', '.surfStep376E\n',
          'ld [wIcePathSlideHeading], a', 'callab JohtoWhirlpoolForceAfterStep376E', 'ret')), 'force only on completed real Surf step')
    need(ordered(txt('home/overworld.asm'), ('call AdvancePlayerSprite', 'ld a,[wWalkCounter]',
          'and a', 'jp nz,CheckMapConnections', 'callab JohtoIcePathArmAfterStep368F')), 'force uses real step completion, not input/arrival')
    force = section(code, 'JohtoWhirlpoolForceAfterStep376E::', 'JohtoWhirlpoolSpinFrames376E:')
    spin = section(code, 'JohtoWhirlpoolSpinFrames376E:', 'ASSERT BANK(')
    need(ordered(force, ('cp JOHTO_RUNTIME_MAP_HANDLE', 'ret nz', 'cp MAP_REGION_JOHTO', 'ret nz',
          'cp JOHTO_ROUTE_27_LOCAL_ID', 'jr z, .supported379B', 'cp JOHTO_ROUTE_41_LOCAL_ID', 'jr z, .supported379B', 'cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID', 'ret nz', 'cp 2', 'ret nz', 'ld a, [wWalkCounter]',
          'and a', 'ret nz', 'ld a, [wCurOpponent]', 'and a', 'ret nz', 'ld a, [wIsInBattle]',
          'and a', 'ret nz', 'ld a, [wXCoord]', 'ld b, a', 'ld a, [wYCoord]', 'ld c, a',
          'call JohtoWhirlpoolBlockAhead376A.find', 'ret nc', 'ld a, [hl]', 'cp $07', 'ret nz',
          'ld a, [wPlayerMovingDirection]')), 'underfoot exact live target and real heading, no battle')
    for direction, facing, reverse, dy, dx in (('RIGHT','RIGHT','LEFT',0,-1), ('DOWN','DOWN','UP',-1,0),
            ('UP','UP','DOWN',1,0), ('LEFT','LEFT','RIGHT',0,1)):
        need(f'cp PLAYER_DIR_{direction}' in force and
             f'ld a, PLAYER_DIR_{reverse}\n    lb bc, SPRITE_FACING_{facing}, SPRITE_FACING_{reverse}\n    lb de, {dy}, {dx}' in force,
             'Gold reverse direction/delta: '+direction)
    need('cp JOHTO_ROUTE_27_LOCAL_ID\n    jr z, .route27Reverse380C' in force and '.route27Reverse380C\n    callab JohtoRoute27FamilyRoleAhead380B\n    jr .reverseRole379B' in force, 'Route27 reverse uses its own live role reader')
    need(ordered(force, ('ld [wPlayerDirection], a', 'call JohtoWestSeaSpatialRoleAhead', 'ld a, e', 'cp 2', 'jp nz, .cancel',
          'ld [wPlayerMovingDirection], a', 'ld [wSpriteStateData1 + 3], a', 'ld [wSpriteStateData1 + 5], a',
          'ld c, 16', 'call JohtoWhirlpoolSpinFrames376E', 'ld a, d', 'ld [wSpriteStateData1 + 3], a',
          'ld a, e', 'ld [wSpriteStateData1 + 5], a', 'ld a, $10', 'ld [wWalkCounter], a',
          'ld c, 8', 'call JohtoWhirlpoolSpinFrames376E', 'ld [wSpriteStateData1 + 3], a',
          'ld [wSpriteStateData1 + 5], a', 'ld c, 16', 'call JohtoWhirlpoolSpinFrames376E',
          'ld a, c', 'ld [wSpriteStateData1 + 9], a', 'ld [wSpriteStateData1 + 2], a',
          'ld [wPlayerLastStopDirection], a', 'ld [wPlayerMovingDirection], a',
          'ld [hJoyHeld], a', 'ld [hJoyPressed], a', 'ld [hJoyReleased], a', 'ret')), 'Gold spin16 / return8 / spin16 / final facing and input')
    need(ordered(spin, ('ld a, [wWalkCounter]', 'and a', 'jr z, .stationary', 'call AdvancePlayerSprite',
          'call AdvancePlayerSprite', '.stationary\n', 'call UpdateSprites', 'ld [wSpriteStateData1 + 9], a',
          'ld [wSpriteStateData1 + 2], a', 'call DelayFrame', 'dec c', 'ret z', 'and 3', 'jr nz, .frame'))
         and spin.count('call AdvancePlayerSprite') == 2 and spin.count('call DelayFrame') == 1,
         'normal camera/coordinate updates, then standing sprite before each VBlank')
    for facing, nxt in (('DOWN','RIGHT'),('RIGHT','UP'),('UP','LEFT')):
        need(f'cp SPRITE_FACING_{facing}\n    jr z, .face{nxt.title()}' in spin and
             f'.face{nxt.title()}\n    ld b, SPRITE_FACING_{nxt}' in spin, 'Gold counterclockwise spin: '+facing)
    need('ld b, SPRITE_FACING_DOWN\n    jr .frame' in spin, 'Gold counterclockwise wrap')
    need(not re.search(r'ld \[w(?:XCoord|YCoord|WalkBikeSurfState|CurMap|JohtoWhirlpoolPending)\],|(?:set|res) 7,|call (?:Joypad|NewBattle|PlaySound|RedrawMapView)', force+spin), 'no teleport, Surf reset, spinner tile flag, input, battle, or sound mutation')
    # Original collision grid remains immutable. Verify both real water approaches
    # for each of the four whirlpools, with all buoy/rock side cells blocked.
    if len(roles)==2700:
        for x,y in TARGETS:
            need(tuple(roles[(y+dy)*50+x+dx] for dx,dy in ((0,-1),(0,1),(-1,0),(1,0))) == (2,2,1,1),
                 f'Route41 water return and blocked side approaches at {x},{y}')
    # Historical successful 376A MAP: $52 has 8192 B slack. This bounded
    # local delta is far smaller; it is not a substitute for a fresh link.
    new_insns = [line.split(';',1)[0].strip() for line in (force+spin).splitlines()]
    new_insns = [line for line in new_insns if line and not line.startswith('.') and not line.endswith(':')]
    need(3*len(new_insns)+64 < 8192, 'forced movement exceeds historical $52 budget')
    need('callab TryJohtoWhirlpool376A\n\tret z\n\tcall TrySurf' in field, 'handled A action stops field dispatch')
    need('dw .whirlpool376A' in menu and 'callba JohtoWhirlpoolParty376A\n\tjp nc,.loop\n\tcall GBPalWhiteOutWithDelay3\n\tjr .goBackToMap' in menu, 'Party menu standard success/failure return')
    need('db WHIRLPOOL, $0B, $09' in lookup and 'db "Whirlpool@"' in lookup and 'cp WHIRLPOOL\n\tjr nz, .lookupFieldMove\n.johtoFieldMove376A\n\tld a, [wCurRegion]\n\tcp MAP_REGION_JOHTO\n\tjr nz, .nextMove' in lookup, 'real move and Johto-only menu visibility')
    need('db 4 ; four original Whirl Islands mouths' in west, 'four original island mouths')
    need('dbw BANK(Sfx_Surf), Sfx_Surf' in txt('crysaudio/rbsfx.asm') and 'const GSSFX_WHIRLPOOL' in txt('constants/music_constants.asm'), 'Gold Surf SFX alias')
    need('INCLUDE "engine/overworld/johto_whirlpool_376a.asm"' in txt('main.asm'), 'runtime link inclusion')
    if gold is not None:
        try:
            from johto_gold_door_audit import GoldCollisionIndex
            from johto_gold_tileset_semantics import collision_rows
        except ImportError:
            from tools.johto_gold_door_audit import GoldCollisionIndex
            from tools.johto_gold_tileset_semantics import collision_rows
        idx=GoldCollisionIndex(gold)
        cells=idx.cells('Route41')
        need({xy for xy,cell in cells.items() if cell['role']=='WHIRLPOOL'}==set(TARGETS), 'Gold original Whirlpool coordinates')
        rows=collision_rows(idx.gold,idx.tilesets['Route41'])
        need(tuple(rows[7])==('WHIRLPOOL','BUOY','WATER','BUOY') and tuple(rows[0x36])==('WATER','BUOY','WATER','BUOY'), 'Gold original $07/$36 quadrant roles')
        need('db WATER_TILE | TALK ; COLL_WHIRLPOOL' in (idx.gold/'data/collision/collision_permissions.asm').read_text(), 'Gold Whirlpool permits water entry')
        forced = (idx.gold/'engine/events/forced_movement.asm').read_text()
        for d,r in (('up','DOWN'),('down','UP'),('left','RIGHT'),('right','LEFT')):
            need(f'.MovementData_{d}:\n\tstep_dig 16\n\tturn_in {r}\n\tstep_dig 16\n\tturn_head {r}' in forced, 'Gold forced sequence '+d)
        need('db  0,  2,  8, 2' in (idx.gold/'engine/overworld/map_objects.asm').read_text(), 'Gold normal step 8 frames / 2px')
        need('db OW_DOWN\n\tdb OW_RIGHT\n\tdb OW_UP\n\tdb OW_LEFT' in (idx.gold/'engine/overworld/map_object_action.asm').read_text(), 'Gold counterclockwise sprite order')
        need('db $07, $36, 0' in (idx.gold/'data/collision/field_move_blocks.asm').read_text(), 'Gold original replacement')
        need('ld de, SFX_SURF' in (idx.gold/'engine/events/field_moves.asm').read_text(), 'Gold original sound')
    return errors

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('.'))
    p.add_argument('--gold-root',type=Path)
    args=p.parse_args()
    errs=audit(args.root,args.gold_root)
    for e in errs:
        print('FAIL',e)
    if not errs:
        print('PASS REF-376E Whirlpool: geometry / forced spin-return / A & Party / closed Warps (static only)')
    raise SystemExit(bool(errs))
