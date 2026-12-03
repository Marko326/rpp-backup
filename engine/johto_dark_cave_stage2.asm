; REF-349 stage2. Each Gold collision quadrant maps to a byte in 40x36.
; Role bytes: floor0 wall1 water2 up-wall3 hop-down4 hop-left5 carpet6 cave7.
; Always use stable ID190 in dispatching; other Johto maps stay unchanged.
; Input B=Y, C=X; result A=role (out of bounds => 1 WALL). BC/DE unchanged.
JohtoDarkCaveRoleAt::
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jp z, JohtoWhirlNWRoleAt376G
    cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    jp z, JohtoWhirlNERoleAt376H
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jp z, JohtoWhirlSWRoleAt376H
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jp z, JohtoWhirlSERoleAt376H
    cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
    jp z, JohtoWhirlCaveRoleAt376I
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jp z, JohtoWhirlB1FRoleAt376I
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jp z, JohtoWhirlB2FRoleAt376J
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jp z, JohtoWhirlLugiaRoleAt376K
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jp z, .blackthorn
    ld a, b
    cp 36
    jr nc, .wall
    ld a, c
    cp 40
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    add hl, hl
    add hl, hl ; y*8
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl ; y*32
    add hl, de ; y*40
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoDarkCaveGoldRoles
    add hl, de
    ld a, [hl]
    pop de
    ret
.blackthorn
    ld a, b
    cp 36
    jr nc, .wall
    ld a, c
    cp 30
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl ; 2y
    ld d, h
    ld e, l
    add hl, hl ; 4y
    add hl, de ; 6y
    ld d, h
    ld e, l ; preserve 6y
    add hl, hl ; 12y
    add hl, hl ; 24y
    add hl, de ; 30y (LR35902 has no SBC HL,DE)
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoDarkCaveBlackthornGoldRoles
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret

; Look at target cell of current facing, including guarded bounds.
; Preserves BC, DE, HL (the caller may be in a different ROM Bank).
JohtoDarkCaveRoleAhead::
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .up
    cp PLAYER_DIR_DOWN
    jr z, .down
    cp PLAYER_DIR_LEFT
    jr z, .left
    cp PLAYER_DIR_RIGHT
    jr nz, .invalid
    inc c
    jr .probe
.up
    dec b
    jr .probe
.down
    inc b
    jr .probe
.left
    dec c
.probe
    call JohtoDarkCaveRoleAt
    jr .done
.invalid
    ld a, 1
.done
    pop hl
    pop bc
    ret

; Gold BikeFunction allows CAVE + FLOOR_TILE permission. The Gold
; collision low nibble is FLOOR for both FLOOR ($00) and WARP_CARPET_DOWN
; ($70), but not WATER, WALL, HOP, UP_WALL or the open CAVE transfer tile (role 7).
; Carry=allowed, A/BC/HL preserved only as needed by the caller; the ROMX
; bank trampoline preserves flags so IsBikeRidingAllowed can return Carry.
JohtoDarkCaveBikeFloorAllowed349::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .deny
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .deny
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jr nz, .deny
.supported365
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoDarkCaveRoleAt
    pop hl
    pop bc
    and a ; role 0 = Gold FLOOR
    jr z, .allowed
    cp 6 ; WARP_CARPET_DOWN ($70) is also Gold FLOOR permission
    jr z, .allowed
.deny
    and a ; carry clear
    ret
.allowed
    scf
    ret

; Facing north FROM an UP_WALL is forbidden; entering it from above
; (DOWN) is also forbidden. HOPs work only via HandleLedges on takeoff.
; Output E=0 pass / 1 block; preserve BC and HL through callab.
JohtoDarkCaveLandDecision::
    ld e, 1
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr nz, .target
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoDarkCaveRoleAt
    pop hl
    pop bc
    cp 3
    ret z
.target
    call JohtoDarkCaveRoleAhead
    cp 1 ; wall
    ret z
    cp 9 ; WATERFALL
    jr nz, .notWaterfall376J
    call JohtoWhirlWaterfallEntry376J
    ret nc
    jp .pass
.notWaterfall376J
    ; REF-365: Gold role7 is the exact Violet->Blackthorn STEP_IN cave door.
    cp 2 ; water must be entered through Surf field move
    jr nz, .directional
    ld a, [wWalkBikeSurfState]
    cp 2
    ret nz
    jr .pass
.directional
    cp 3 ; UP_WALL: cannot enter from north
    jr nz, .downHop
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret z
    jr .pass
.downHop
    cp 4
    jr nz, .leftHop
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret z
    jr .pass
.leftHop
    cp 5
    jr nz, .rightHop376I
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_RIGHT
    ret z
    jr .pass
.rightHop376I
    cp 10
    jr nz, .downRight376I
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_LEFT
    ret z
    jr .pass
.downRight376I
    cp 12
    jr nz, .pass
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_LEFT
    ret z
    cp PLAYER_DIR_UP
    ret z
.pass
    ld e, 0
    ret

; Carry = water immediately ahead. IsSurfTile can safely invoke this from
; any map; the identity check prevents broadening Kanto or other caves.
JohtoDarkCaveWaterAhead::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .no
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .no
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jr nz, .no
.supported365
    call JohtoDarkCaveRoleAhead
    cp 2
    jr nz, .no
    scf
    ret
.no
    and a
    ret

; Surf movement enters here only for the Dark Cave tileset. Keep it
; stable-map-scoped: a future Blackthorn-side map has a DIFFERENT 15x18
; role grid and must never read Violet's 40x36 table by accident.
; E=2 WATER, E=0 Gold-legal LAND shore, E=1 blocked.
JohtoDarkCaveSurfDecision::
    ld e, 1
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    ret nz
.supported365
    call JohtoDarkCaveRoleAhead
    cp 2
    jr z, .water376J
    cp 9
    jr nz, .shore
    call JohtoWhirlWaterfallEntry376J
    ret nc
.water376J
    ld e, 2
    ret
.shore
    cp 0 ; FLOOR is LAND_TILE in Gold
    jr z, .land
    cp 6 ; the exit carpet is passable land, but not WATER
    jr z, .land
    cp 3 ; UP_WALL is land only from permitted directions
    jr z, .upWall
    cp 4 ; HOP_DOWN is land unless moving against the ledge
    jr z, .hopDown
    cp 5 ; HOP_LEFT is land unless moving against the ledge
    jr z, .hopLeft
    ret ; WALL and open CAVE transfer tile are not shoreline
.upWall
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_DOWN
    ret z
    jr .land
.hopDown
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    ret z
    jr .land
.hopLeft
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_RIGHT
    ret z
.land
    ld e, 0
    ret


; Carry=1: party Surf is badge-authorized. Carry=0: denied.
; Gold requires Fog Badge (Johto bit3); Soul Badge remains a documented
; temporary compatibility fallback for existing RPP saves without Johto gyms.
; All non-Dark-Cave maps retain their original Soul Badge requirement.
; The RST $18/callab trampoline preserves Carry through bank restoration.
JohtoSurfBadgeAllowed349::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .legacy
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .legacy
    ; REF-374V: Gold Fog Badge permits Surf in the live cave tilesets:
    ; Union/Slowpoke and Dark Cave/Mount Mortar. Do not require a Kanto
    ; Soul Badge on these caves. Other maps keep the existing legacy gate.
    ld a, [wCurLocalMapID]
    cp JOHTO_ROUTE_28_LOCAL_ID
    jr z, .johtoCave
    cp JOHTO_SILVER_CAVE_OUTSIDE_LOCAL_ID
    jr z, .johtoCave
    cp JOHTO_SILVER_CAVE_ROOM_2_LOCAL_ID
    jr z, .johtoCave
    cp JOHTO_DRAGONS_DEN_B1F_LOCAL_ID
    jr z, .johtoCave
    ld a, [wCurMapTileset]
    cp JOHTO_UNION_CAVE
    jr z, .johtoCave
    cp JOHTO_DARK_CAVE
    jr nz, .legacy
.johtoCave
    ld a, [wObtainedJohtoBadges]
    bit 3, a ; Fog Badge
    jr nz, .allowed
.legacy
    ld a, [wObtainedKantoBadges]
    bit 4, a ; Soul Badge compatibility fallback
    jr nz, .allowed
    and a
    ret
.allowed
    scf
    ret

; REF-375N: Let's Go-style optional Flash on entering a dark cave.
; LoadMapHeader only prepares a pending question: the map and text Window are
; not ready there. The first normal map-name-sign update owns the prompt.
; wFlashCaveVisitState: bits 0-5 = 1 Rock Tunnel, 2 Dark Cave,
; 3 Mt. Mortar; bit 6 = prepared sign, bit 7 = pending normal-frame prompt.
; Same cave/other floor, battle or menu re-entry must not re-prompt.
TryAutoFlashBeforeMapPalette375N::
    call GetFlashCaveGroup375N
    and a
    jr nz, .inside
    ld [wFlashCaveVisitState], a ; an outdoor/other map ends this cave visit
    ret
.inside
    ld b, a
    ld a, [wFlashCaveVisitState]
    and $3f ; low six bits = cave family; bit 6 is transient sign handoff
    cp b
    ret z ; already asked (or scheduled) for this cave group
    ld a, b
    ld [wFlashCaveVisitState], a ; no prompt unless all gates succeed
    cp 1
    jr z, .kanto
    ld a, [wMapPalOffset]
    cp 12 ; unlit Gold Johto cave BG
    ret nz
    jr .party
.kanto
    ld a, [wMapPalOffset]
    cp 6 ; original Rock Tunnel unlit palette
    ret nz
    ld a, [wObtainedKantoBadges]
    bit 0, a ; Boulder Badge for automatic Kanto question
    ret z
.party
    call FindFlashPartyMonIndex375N
    ret nc
    ld hl, wFlashCaveVisitState
    set 7, [hl] ; defer text until real overworld frames, not LoadMapHeader
    ret

; Resolve the actual cave family, independent of current lighting.
; Leaving a family clears the one-visit question, even on No.
GetFlashCaveGroup375N::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .kanto
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .none
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jr c, .notSilver385D
    cp JOHTO_SILVER_CAVE_ITEM_ROOMS_LOCAL_ID + 1
    jr c, .silver385C
.notSilver385D
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jr z, .whirl376G
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jr z, .darkCave
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jr z, .darkCave
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .mortar
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jr z, .mortar
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jr z, .mortar
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jr z, .mortar
.none
    xor a
    ret
.silver385C
    ld a, 5
    ret
.darkCave
    ld a, 2
    ret
.mortar
    ld a, 3
    ret
.whirl376G
    ld a, 4
    ret
.kanto
    cp ROCK_TUNNEL_1
    jr z, .rockTunnel
    cp ROCK_TUNNEL_2
    jr nz, .none
.rockTunnel
    ld a, 1
    ret

; Find the first actual Flash move without touching wWhichPokemon,
; wWhichTrade, or the START/Party menu selection. A=index, carry=found.
FindFlashPartyMonIndex375N::
    ld a, [wPartyCount]
    and a
    ret z
    cp PARTY_LENGTH + 1 ; do not walk beyond the six party structures
    jr nc, .notFound
    ld b, a
    ld hl, wPartyMon1Moves
.nextPokemon
    ld c, NUM_MOVES
.nextMove
    ld a, [hli]
    cp FLASH
    jr z, .found
    dec c
    jr nz, .nextMove
    ld de, wPartyMon2 - wPartyMon1 - NUM_MOVES
    add hl, de
    dec b
    jr nz, .nextPokemon
.notFound
    and a ; clear carry
    ret
.found
    ld a, [wPartyCount]
    sub b ; zero-based index of the Pokemon that actually knows Flash
    scf
    ret

; Called ONLY from the regular per-frame map-sign update. On a warp pad,
; PrimeMapNameSignForWarpPad deliberately waits until after the arrival anim.
; Yes: say which Pokemon used Flash, then rebuild both DMG and CGB palettes.
; No: keep dark and hand the same original map-sign logic back to the caller.
JohtoFlashEntryPrompt375N::
    ld a, [wFlashCaveVisitState]
    bit 7, a
    ret z
    res 7, a
    ld [wFlashCaveVisitState], a ; consume even if the player answers No
    callab Text2_EnterTheText
    ld hl, .question
    call PrintTextAndYesNoChoice
    jr nz, .close
    call FindFlashPartyMonIndex375N
    jr nc, .close ; party may have changed: fail closed
    ld hl, wPartyMonNicks
    call GetPartyMonName ; copies the selected nickname into wcd6d
    ld hl, .used
    call PrintText
    ; PrintText returns after displaying the final glyph. Do not require a
    ; second A/B press: play Gold's Flash sweep straight after the sentence.
    ; Gold 1.01: the SFX_FLASH sweep finishes before BlindingFlash.
    ; Use the existing Gen-II audio bridge; never replace the map's BGM.
    call WaitForSoundToFinish
    ld a, GSSFX_FLASH
    call PlaySound
    call WaitForSoundToFinish
    ; REF-375S: let the used-Flash text fade out with Gold's original
    ; white-out instead of abruptly hiding Window on its first stage.
    ; Only at COMPLETE white (rBGP=$00) replace the Window with the name
    ; sign, so its tile/attribute handoff cannot flash an intermediate box.
    ; The prepared sign then fades in together with the lit cave rather
    ; than popping up after the scene has already returned to full color.
    call GBFadeOutToWhite
    xor a
    ld [wMapPalOffset], a
    ld b, SET_PAL_OVERWORLD
    call RunPaletteCommand
    callab FlashPromptPrepareMapNameSign375Q
    call GBFadeInFromWhite
    jr .closePrepared
.close
    ; No: keep the Q/R immediate sign replacement without a white-out.
    ; The sign helper never enters the outer UpdateMapNameSign prompt again.
    callab FlashPromptPrepareMapNameSign375Q
.closePrepared
    ; Keep the original non-returning HOME close and its ROM-bank stack ABI.
    ; The one-shot bit 6 omits Window hide only if the sign was prepared.
    ld a, [H_LOADEDROMBANK]
    push af
    jp CloseTextDisplay
.question
    text "It's pitch-black!"
    line "Use Flash?@@"
.used
    TX_RAM wcd6d
    text " used"
    line "Flash!@@"

; Field Flash eligibility shared by Johto and Kanto.
; Only unlit caves can use Flash. Region-specific badge rules are unchanged:
; Johto Dark Cave + all four Gold Mt.Mortar maps: Zephyr Badge or legacy
; Boulder fallback; Kanto Rock Tunnel 1F/B1F: original Boulder Badge only.
; Checking both the cave identity and its dark palette avoids consuming Flash
; on a normal map, in an already-lit cave, or on another palette effect.
; This is in ROMX because the Bank $04 START menu Flash caller is tight.
; E=0 usable; E=1 blocked, with failure text already printed.
JohtoFlashEligibility349::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .checkKantoCave
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .checkKantoCave
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jr z, .supported365
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jr nz, .notDark
.supported365
    ld a, [wMapPalOffset]
    cp 12 ; Johto unlit Dark Cave BG / visible OBJ
    jr nz, .notDark
    ; Gold requires Zephyr Badge. Keep the original Boulder fallback for
    ; existing saves until Johto Gyms become fully available.
    ld a, [wObtainedJohtoBadges]
    bit 0, a ; Zephyr Badge
    jr nz, .allowed
    jr .legacyBadge
.checkKantoCave
    ld a, [wCurMap]
    cp ROCK_TUNNEL_1
    jr z, .checkKantoDarkPalette
    cp ROCK_TUNNEL_2
    jr nz, .notDark
.checkKantoDarkPalette
    ld a, [wMapPalOffset]
    cp 6 ; Kanto unlit Rock Tunnel BG / OBJ
    jr nz, .notDark
.legacyBadge
    ld a, [wObtainedKantoBadges]
    bit 0, a ; original RBY Boulder Badge
    jr z, .missingBadge
.allowed
    ld e, 0
    ret
.missingBadge
    ld hl, .badgeText
    call PrintText
    ld e, 1
    ret
.notDark
    ld hl, .notDarkText
    call PrintText
    ; Do not return to the Party menu until the player acknowledges the
    ; failure with a fresh A press.  The text's plain @@ terminator does
    ; not wait by itself, so Party would otherwise replace it immediately.
    call WaitForFlashAOnly349
    ld e, 1
    ret
.badgeText
    TX_FAR _NewBadgeRequiredText
    db "@"
.notDarkText
    text "It's not dark here.@@"

; Requiring release first prevents the A used to select FLASH from also
; dismissing the error.  Unlike the standard A/B text prompt this is A-only.
; Keep this in ROMX rather than growing the near-full Bank $04 field menu.
WaitForFlashAOnly349::
    ld a, "▼"
    Coorda 18, 16
.waitForRelease
    call DelayFrame
    call Joypad
    ld a, [hJoyHeld]
    and A_BUTTON
    jr nz, .waitForRelease
.waitForNewA
    call DelayFrame
    call Joypad
    ld a, [hJoyPressed]
    and A_BUTTON
    jr z, .waitForNewA
    ld a, " "
    Coorda 18, 16
    ret

; Called by LoadMapData after the destination tile/palette upload. An unlit
; Dark Cave or Mt.Mortar exit holds offset 12 through the old scene's fade, then clears it.
; With LCD-on safe loading, keep the target hidden (black) until player sprite
; graphics finish; OverworldLoop restores BGP/OBP from the final offset.
; LCD-off callers retain the original immediate palette restore.
JohtoDarkCavePreLCDPalette349::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    ret nz
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    ret nz
    ld a, [wMapPalOffset]
    cp 12 ; FadePalJohtoDark349
    ret nz
    ld a, [wCurLocalMapID]
    cp JOHTO_SILVER_CAVE_ROOM_1_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_NW_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_CAVE_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_LUGIA_CHAMBER_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_NE_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_SW_LOCAL_ID
    jr z, .apply
    cp JOHTO_WHIRL_ISLAND_SE_LOCAL_ID
    jr z, .apply
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jr z, .apply
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jr z, .apply
    cp JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID
    jr z, .apply
    cp JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID
    jr z, .apply
    cp JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID
    jr z, .apply
    cp JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID
    jr z, .apply
    ; Deferred exit clear: the new outdoor map is now in VRAM, LCD still off.
    xor a
    ld [wMapPalOffset], a
.apply
    ldh a, [hMapLoadVRAMSafeFlag]
    and a
    ret nz ; stay black until LoadPlayerSpriteGraphics completes
    jp LoadGBPal

; REF-365 safe Dig/Escape Rope uses two SAVE-BACKED unused event bits.
; 00 means uninitialized (deny old saves), 01 Route31, 10 Route46, 11 Route45.
; No WRAM layout change and no modification to other event bits.
DEF JOHTO_DARK_CAVE_ANCHOR_BYTE EQU EVENT_9D6 / 8
ASSERT (EVENT_9D6 % 8) == 6
ASSERT (EVENT_9D7 % 8) == 7
JohtoDarkCaveRememberOutdoorSource365::
    ; E = source stable ID, preserve BC/HL at the calling side.
    ld a, e
    cp JOHTO_ROUTE_31_LOCAL_ID
    jr z, .route31
    cp JOHTO_ROUTE_46_LOCAL_ID
    jr z, .route46
    cp JOHTO_ROUTE_45_LOCAL_ID
    ret nz ; interior transfer MUST NOT rewrite the outdoor anchor
    ld b, $c0
    jr .save
.route31
    ld b, $40
    jr .save
.route46
    ld b, $80
.save
    ld hl, wEventFlags + JOHTO_DARK_CAVE_ANCHOR_BYTE
    ld a, [hl]
    and $3f
    or b
    ld [hl], a
    ret

JohtoDarkCaveEscapeAllowed365::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .deny
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .deny
    ld a, [wCurLocalMapID]
    cp JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID
    jr z, .checkAnchor
    cp JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID
    jr nz, .deny
.checkAnchor
    ld a, [wEventFlags + JOHTO_DARK_CAVE_ANCHOR_BYTE]
    and $c0
    jr z, .deny ; old save/invalid origin, never silently heal-center teleport
    scf
    ret
.deny
    and a
    ret

JohtoDarkCaveApplyEscape365::
    ; Called from the SPECIAL Warp resolver after CanUseEscapeRope approved.
    ; Preserve the original exterior entry even after both internal Warps.
    ld a, [wEventFlags + JOHTO_DARK_CAVE_ANCHOR_BYTE]
    and $c0
    cp $40
    jr z, .route31
    cp $80
    jr z, .route46
    ; Valid caller + 2-bit encoding => Route45.
    ld a, JOHTO_ROUTE_45_LOCAL_ID
    ld hl, .route45Data
    jr .land
.route31
    ld a, JOHTO_ROUTE_31_LOCAL_ID
    ld hl, .route31Data
    jr .land
.route46
    ld a, JOHTO_ROUTE_46_LOCAL_ID
    ld hl, .route46Data
.land
    ld [wCurLocalMapID], a
    ld a, JOHTO_RUNTIME_MAP_HANDLE
    ld [wCurMap], a
    ld [wDestinationMap], a
    ld a, MAP_REGION_JOHTO
    ld [wCurRegion], a
    ld de, wCurrentTileBlockMapViewPointer
    ld c, 6
.copy
    ld a, [hli]
    ld [de], a
    inc de
    dec c
    jr nz, .copy
    ret
.route31Data
    FLYWARP_DATA JOHTO_ROUTE_31_WIDTH, 6, 34
.route46Data
    FLYWARP_DATA JOHTO_ROUTE_46_WIDTH, 6, 14
.route45Data
    FLYWARP_DATA JOHTO_ROUTE_45_WIDTH, 6, 2


; REF-374V: Johto Strength needs Gold Plain Badge (bit2); support old RPP
; saves with Rainbow Badge as a compatibility fallback. Kanto remains Rainbow.
; Carry is the farcall-safe yes/no result.
JohtoStrengthBadgeAllowed374V::
    ld a, [wCurMap]
    cp JOHTO_RUNTIME_MAP_HANDLE
    jr nz, .legacy
    ld a, [wCurRegion]
    cp MAP_REGION_JOHTO
    jr nz, .legacy
    ld a, [wObtainedJohtoBadges]
    bit 2, a ; Plain Badge
    jr nz, .allowed
.legacy
    ld a, [wObtainedKantoBadges]
    bit 3, a ; Rainbow Badge
    jr nz, .allowed
    and a
    ret
.allowed
    scf
    ret

; In B=Y,C=X. Out A=role; BC/DE preserved. Only the unopened Lugia chamber cave is WALL.
JohtoWhirlNWRoleAt376G::
    ld a, b
    cp 18
    jr nc, .wall
    ld a, c
    cp 10
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl ; 2Y
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl ; 8Y
    add hl, de ; 10Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlNWGoldRoles376G
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlNWGoldRoles376G::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandNW.gold_roles.bin"
ASSERT @ - JohtoWhirlNWGoldRoles376G == 10 * 18

JohtoWhirlNERoleAt376H::
    ld a, b
    cp 18
    jr nc, .wall
    ld a, c
    cp 20
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl
    add hl, de ; 10Y
    add hl, hl ; 20Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlNEGoldRoles376H
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlNEGoldRoles376H::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandNE.gold_roles.bin"
ASSERT @ - JohtoWhirlNEGoldRoles376H == 20 * 18

JohtoWhirlSWRoleAt376H::
    ld a, b
    cp 18
    jr nc, .wall
    ld a, c
    cp 20
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl
    add hl, de ; 10Y
    add hl, hl ; 20Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlSWGoldRoles376H
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlSWGoldRoles376H::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandSW.gold_roles.bin"
ASSERT @ - JohtoWhirlSWGoldRoles376H == 20 * 18

JohtoWhirlSERoleAt376H::
    ld a, b
    cp 18
    jr nc, .wall
    ld a, c
    cp 10
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl
    add hl, de ; 10Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlSEGoldRoles376H
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlSEGoldRoles376H::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandSE.gold_roles.bin"
ASSERT @ - JohtoWhirlSEGoldRoles376H == 10 * 18

JohtoWhirlCaveRoleAt376I::
    ld a, b
    cp 18
    jr nc, .wall
    ld a, c
    cp 10
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl
    add hl, de ; 10Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlCaveGoldRoles376I
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlCaveGoldRoles376I::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandCave.gold_roles.bin"
ASSERT @ - JohtoWhirlCaveGoldRoles376I == 10 * 18

JohtoWhirlB1FRoleAt376I::
    ld a, b
    cp 36
    jr nc, .wall
    ld a, c
    cp 40
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    add hl, hl
    add hl, hl ; 8Y
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl ; 32Y
    add hl, de ; 40Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlB1FGoldRoles376I
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlB1FGoldRoles376I::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandB1F.gold_roles.bin"
ASSERT @ - JohtoWhirlB1FGoldRoles376I == 40 * 36

JohtoWhirlB2FRoleAt376J::
    ld a, b
    cp 36
    jr nc, .wall
    ld a, c
    cp 20
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    add hl, hl ; 4Y
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl ; 16Y
    add hl, de ; 20Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlB2FGoldRoles376J
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlB2FGoldRoles376J::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandB2F.gold_roles.bin"
ASSERT @ - JohtoWhirlB2FGoldRoles376J == 20 * 36

; Carry only if entering B2F WATERFALL vertically from WATER/current while surfing.
; Same checked source rule as Mount Mortar; BC, DE and HL preserved.
JohtoWhirlWaterfallEntry376J::
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_B2F_LOCAL_ID
    jr nz, .blocked
    ld a, [wWalkBikeSurfState]
    cp 2
    jr nz, .blocked
    ld a, [wPlayerDirection]
    cp PLAYER_DIR_UP
    jr z, .source
    cp PLAYER_DIR_DOWN
    jr nz, .blocked
.source
    push bc
    push hl
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoWhirlB2FRoleAt376J
    pop hl
    pop bc
    cp 2
    jr z, .allowed
    cp 9
    jr nz, .blocked
.allowed
    scf
    ret
.blocked
    and a
    ret

; RST $18 overwrites A and BC; return Z, not a role in A. The current
; coordinate probe must load B/C AFTER bank switching.
JohtoWhirlB2FWaterfallAhead376J::
    call JohtoDarkCaveRoleAhead
    cp 9
    ret
JohtoWhirlB2FWaterfallCurrent376J::
    ld a, [wYCoord]
    ld b, a
    ld a, [wXCoord]
    ld c, a
    call JohtoWhirlB2FRoleAt376J
    cp 9
    ret

JohtoWhirlLugiaRoleAt376K::
    ld a, b
    cp 18
    jr nc, .wall
    ld a, c
    cp 20
    jr nc, .wall
    push de
    ld l, b
    ld h, 0
    add hl, hl
    add hl, hl ; 4Y
    ld d, h
    ld e, l
    add hl, hl
    add hl, hl ; 16Y
    add hl, de ; 20Y
    ld d, 0
    ld e, c
    add hl, de
    ld de, JohtoWhirlLugiaGoldRoles376K
    add hl, de
    ld a, [hl]
    pop de
    ret
.wall
    ld a, 1
    ret
JohtoWhirlLugiaGoldRoles376K::
    INCBIN "data/johto_whirl_islands_stage/WhirlIslandLugiaChamber.gold_roles.bin"
ASSERT @ - JohtoWhirlLugiaGoldRoles376K == 20 * 18

; REF-376M: same Gold FLOOR-only predicate and farcall DE/E ABI as Mortar.
JohtoWhirlB1FPushFloor376M::
    ld b, d
    ld c, e
    ld e, 1
    ld a, [wCurLocalMapID]
    cp JOHTO_WHIRL_ISLAND_B1F_LOCAL_ID
    ret nz
    call JohtoWhirlB1FRoleAt376I
    and a
    ret nz
    ld e, 0
    ret
