"""REF-375A Flash-only cave integration static and mutation guards.

This is a source-level review, not a linked-ROM or runtime-lighting test.
"""
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
IDS = (
    "JOHTO_MOUNT_MORTAR_1F_OUTSIDE_LOCAL_ID",
    "JOHTO_MOUNT_MORTAR_1F_INSIDE_LOCAL_ID",
    "JOHTO_MOUNT_MORTAR_2F_INSIDE_LOCAL_ID",
    "JOHTO_MOUNT_MORTAR_B1F_LOCAL_ID",
)
DARK_CAVE_IDS = (
    "JOHTO_DARK_CAVE_VIOLET_ENTRANCE_LOCAL_ID",
    "JOHTO_DARK_CAVE_BLACKTHORN_ENTRANCE_LOCAL_ID",
)


def source(path):
    return (ROOT / path).read_text()


def scopes():
    flash = source("engine/johto_dark_cave_stage2.asm")
    runtime = source("engine/johto_pilot_runtime.asm")
    return {
        "BG": source("color/loadpalettes.asm").split("ApplyJohtoUnlitDarkCaveBGP374E:", 1)[1].split("; Gold gfx/tilesets/roofs.pal", 1)[0],
        "OBJ": source("color/sprites.asm").split("ApplyJohtoUnlitDarkCaveRockPalette374E:", 1)[1].split("LoadAttackSpritePalettes:", 1)[0],
        "flash": flash.split("JohtoFlashEligibility349::", 1)[1].split("WaitForFlashAOnly349::", 1)[0],
        "preLCD": flash.split("JohtoDarkCavePreLCDPalette349::", 1)[1].split("; REF-365 safe Dig/Escape Rope", 1)[0],
        "transition": runtime.split("; REF-349 video: keep a dedicated dark record", 1)[1].split("    ld e, JOHTO_RUNTIME_MAP_HANDLE\n    ret", 1)[0],
    }


def validate(s):
    errors = []
    for section, body in s.items():
        for ident in IDS + DARK_CAVE_IDS:
            minimum = 3 if section == "transition" else 1
            if body.count("cp " + ident) < minimum:
                errors.append(f"{section}: incomplete {ident}")
    for section in ("BG", "OBJ", "flash", "preLCD"):
        if "wMapPalOffset" not in s[section] or "cp 12" not in s[section]:
            errors.append(section + ": no unlit guard")
    if "cp MAP_REGION_JOHTO" not in s["BG"] or "cp MAP_REGION_JOHTO" not in s["OBJ"]:
        errors.append("color: unscoped region")
    if "bit 0, a ; Zephyr Badge" not in s["flash"] or "cp ROCK_TUNNEL_1" not in s["flash"]:
        errors.append("flash: badge/Kanto regression")
    for name in (".arriveDark365", ".carryDark365", ".copyDark365", ".normalPalette349"):
        if name not in s["transition"]:
            errors.append("transition: missing " + name)
    if "ld a, 12 ; fresh entry" not in s["transition"]:
        errors.append("transition: no fresh darkness")
    if "ld a, [wMapPalOffset]\n    jr .storePalette349" not in s["transition"]:
        errors.append("transition: cross-floor state not carried")
    if "xor a\n.storePalette349" not in s["transition"]:
        errors.append("transition: no outdoor reset")
    return errors


def test_flash_only_all_four_maps_and_dark_cave_unchanged():
    assert validate(scopes()) == []
    version = source("data/game_version.asm")
    assert any(f'db "{v}"' in version for v in ("REF-375A@", "REF-375B@", "REF-375C@", "REF-375D@", "REF-375E@", "REF-375F@", "REF-375G@", "REF-375H@", "REF-375I@", "REF-375J@", "REF-375K@", "REF-375L@", "REF-374@", "REF-375N@", "REF-375R@", "REF-375@", "REF-376K@", "REF-376O@", "REF-376P@", "REF-376@"))
    # Freeze the original Flash-only stage without forbidding the next milestone.
    if 'db "REF-375A@"' in version:
        assert "JOHTO_MORTAR_WATERFALL_ARMED" not in source("constants/johto_fixed_map_ids.asm")
        assert "dw .surf ; Unused" in source("engine/menu/start_sub_menus.asm")


@pytest.mark.parametrize("section", ["BG", "OBJ", "flash", "preLCD", "transition"])
@pytest.mark.parametrize("ident", IDS)
def test_missing_mortar_floor_is_detected(section, ident):
    s = scopes()
    assert "cp " + ident in s[section]
    s[section] = s[section].replace("cp " + ident, "cp JOHTO_MISSING_MAP_ID", 1)
    assert validate(s)


@pytest.mark.parametrize("section", ["BG", "OBJ", "flash", "preLCD"])
def test_lit_cave_guard_cannot_be_removed(section):
    s = scopes()
    assert "cp 12" in s[section]
    s[section] = s[section].replace("cp 12", "cp 0", 1)
    assert validate(s)
