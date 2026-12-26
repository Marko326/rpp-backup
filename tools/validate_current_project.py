#!/usr/bin/env python3
"""Current maintained source gate: static ASM checks, migration audit and all tests.

This does NOT assemble/link a ROM or substitute for device acceptance. Older
DEV/REF milestone scripts can still be run separately for targeted diagnosis;
this is the preferred single entrypoint for a received project archive.

Usage:
    python tools/validate_current_project.py
    python tools/validate_current_project.py --gold-root /path/to/pokegold-master
    python tools/validate_current_project.py --historical --diagnose --timeout-seconds 120
"""
from __future__ import annotations
try:
    from .rpp_version import active_label, canonical_matches
except ImportError:  # direct CLI execution
    from rpp_version import active_label, canonical_matches

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import os
from pathlib import Path
import subprocess
import sys
import signal
import time

ROOT = Path(__file__).resolve().parents[1]


def run_command(label: str, command: list[str], env: dict[str, str],
                timeout: float | None = None) -> tuple[str, int, str]:
    """Capture one independent gate, preserving failures and timeout output."""
    started = time.monotonic()
    try:
        with subprocess.Popen(command, cwd=ROOT, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, errors='replace',
                              start_new_session=(os.name == 'posix' and timeout is not None)) as process:
            try:
                output, _ = process.communicate(timeout=timeout)
                code = process.returncode
            except subprocess.TimeoutExpired:
                if os.name == 'posix':
                    try:
                        os.killpg(process.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                else:
                    process.kill()
                output, _ = process.communicate()
                code = 124
                output += f'\n[TIMEOUT] exceeded {timeout:g}s; partial results only\n'
        return label, code, output + f'\n[EXIT {code}] elapsed {time.monotonic()-started:.2f}s\n'
    except OSError as exc:
        return label, 127, f'{exc}\n[EXIT 127] elapsed {time.monotonic()-started:.2f}s'


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gold-root', type=Path,
                        help='optional original pokegold-master tree; strengthens the Gold source audit')
    parser.add_argument('--reference-root', type=Path,
                        help='verified Gold/Crystal reference pack root; enables both editions for source checks')
    parser.add_argument('--historical', action='store_true',
                        help='run the preserved historical milestone source gates (known incompatible with the released build)')
    parser.add_argument('--full-pytest', action='store_true',
                        help='run every historical test file instead of the maintained current set')
    parser.add_argument('--skip-pytest', action='store_true',
                        help='only run static and migration checks')
    parser.add_argument('--diagnose', action='store_true',
                        help='continue after failed source checks; report every group and return nonzero on any failure')
    parser.add_argument('--timeout-seconds', type=float,
                        help='per source check / pytest group timeout; diagnose defaults to 180s')
    parser.add_argument('--jobs', type=int, default=4,
                        help='parallel pytest groups (1-4, default 4)')
    args = parser.parse_args(argv)
    if args.timeout_seconds is not None and not (0 < args.timeout_seconds < float('inf')):
        parser.error('--timeout-seconds must be positive and finite')
    timeout = args.timeout_seconds if args.timeout_seconds is not None else (180 if args.diagnose else None)
    def execute(label, command, env):
        return run_command(label, command, env, timeout=timeout) if timeout is not None else run_command(label, command, env)
    if not 1 <= args.jobs <= 4:
        parser.error('--jobs must be from 1 to 4')
    if sys.flags.optimize:
        print('[FAIL] optimized Python disables audit assertions; run without -O', file=sys.stderr)
        return 1
    try:
        version_source = (ROOT / 'data/game_version.asm').read_text()
        if not canonical_matches(version_source):
            raise ValueError('canonical version must exactly match the active DB')
        current_version = active_label(version_source, require_structure=True)
    except (OSError, ValueError) as exc:
        print(f'[FAIL] invalid project identity: {exc}', file=sys.stderr)
        return 1
    env = os.environ.copy()
    if timeout is not None:
        env['PYTHONUNBUFFERED'] = '1'
    if args.reference_root:
        reference = args.reference_root.resolve()
        if not all((reference / edition / 'maps').is_dir() for edition in ('gold', 'crystal')):
            parser.error('--reference-root must contain gold/maps and crystal/maps')
        if args.gold_root and args.gold_root.resolve() != reference / 'gold':
            parser.error('--gold-root conflicts with --reference-root/gold')
        args.gold_root = reference / 'gold'
        env['RPP_MAP_REFERENCE_ROOT'] = str(reference)
        env['CRYSTAL_SOURCE_ROOT'] = str(reference / 'crystal')
    if args.gold_root:
        if not args.gold_root.is_dir():
            parser.error(f'--gold-root does not exist: {args.gold_root}')
        env['GOLD_SOURCE_ROOT'] = str(args.gold_root.resolve())
        # Some historical Gold-backed tests use the older Johto-specific name.
        # Export both aliases so --gold-root actually enables, rather than skips,
        # every relevant source/warp/collision test in the grouped pytest run.
        env['JOHTO_GOLD_SOURCE'] = str(args.gold_root.resolve())
    historical_checks = [
        ('REF-374Z Mt Mortar 1F Inside/Outside +1 column; other floors centered',
         [sys.executable, 'tools/johto_mortar_fixed_column_374y_audit.py', '--root', '.']),
        ('REF-374X Mt Mortar one-line full Inside/Outside names and generic centered fallback',
         [sys.executable, 'tools/johto_mortar_single_line_374x_audit.py', '--root', '.']),
        ('REF-374W Mt Mortar original Route42 Dig/Rope source and single-row region signs',
         [sys.executable, 'tools/johto_mortar_escape_sign_374w_audit.py', '--root', '.']),
        ('REF-374V Mount Mortar Strength boulders / Surf and badges',
         [sys.executable, 'tools/johto_mortar_field_moves_374v_audit.py', '--root', '.']),
        ('REF-374U Mt Mortar all ten Gold ladders four-direction source-execution gate',
         [sys.executable, 'tools/johto_mortar_all_ladders_374u_audit.py', '--root', '.']),
        ('REF-374T Gold cave perimeter dimensions and negative edge regression',
         [sys.executable, 'tools/johto_cave_edge_profiles_374t_audit.py', '--root', '.']),
        ('REF-374S Mt Mortar 1FInside 54-cell south boundary and video-log floor traces',
         [sys.executable, 'tools/johto_mortar_south_boundary_374s_audit.py', '--root', '.']),
        ('REF-374R Mt Mortar west-side entry reachability and physical-map-change sign',
         [sys.executable, 'tools/johto_mortar_west_route_sign_374r_audit.py', '--root', '.']),
        ('REF-374Q Mt Mortar Cave return step + exact carpets / Kanto separation',
         [sys.executable, 'tools/johto_mortar_return_374q_audit.py', '--root', '.']),
        ('REF-374P Mount Mortar Gold stair actual STEP_ON warp dispatch',
         [sys.executable, 'tools/johto_mortar_warp_activation_374p_audit.py']),
        ('REF-374O Mount Mortar B1F and 2F Gold deep-floor safety',
         [sys.executable, 'tools/johto_mount_mortar_deep_374o_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('REF-374N Mount Mortar inner 1F four-way safety',
         [sys.executable, 'tools/johto_mount_mortar_inside_374n_audit.py', '--root', '.']),
        ('REF-374M Mt Mortar name + native Johto cave floors + scoped water and waterfall',
         [sys.executable, 'tools/johto_mortar_name_water_374m_audit.py', '--root', '.']),
        ('REF-374L Mount Mortar 1F Outside 3-way safe activation',
         [sys.executable, 'tools/johto_mount_mortar_stage_374l_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('REF-374K Mount Mortar Gold geometry / stage lifecycle',
         [sys.executable, 'tools/johto_mount_mortar_stage_374k_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('REF-374J Ice Path 1F two-cell ledge / no extra scripted walk',
         [sys.executable, 'tools/johto_ice_path_ledge_overstep_374j_audit.py', '--root', '.']),
        ('REF-374I Ice Path Gold ledge -> uninterrupted ICE glide',
         [sys.executable, 'tools/johto_ice_path_ledge_slide_374i_audit.py', '--root', '.']),
        ('REF-374H ESCAPE-01 ROMX Bankswitch entrance-ID ABI',
         [sys.executable, 'tools/johto_escape_374h_bank_abi_audit.py', '--root', '.']),
        ('REF-374G ESCAPE-01 eight-map safe Dig / Escape Rope',
         [sys.executable, 'tools/johto_escape_374g_audit.py', '--root', '.']),
        # The Fly permission check must run before historical migration gates
        # that still freeze older development labels and map counts.
        ('REF-374F Fly outdoor-only permission for 70 Johto maps',
         [sys.executable, 'tools/johto_fly_environment_374f_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('REF-374E Gold Dark Cave rock / yellow exit palette isolation',
         [sys.executable, 'tools/johto_dark_cave_gold_dark_374e_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('ASM local-symbol preflight', [sys.executable, 'tools/asm_symbol_preflight.py']),
        ('REF-374D Burned Tower B1F bike Gold FLOOR role gate',
         [sys.executable, 'tools/johto_burned_tower_bike_374d_audit.py', '--root', '.', '--gold-root', str(args.gold_root.resolve())] if args.gold_root else
         [sys.executable, 'tools/johto_burned_tower_bike_374d_audit.py', '--root', '.']),
        # Current shake guards run before frozen milestone contracts that can
        # stop the full gate on obsolete map-count / version expectations.
        ('REF-373O Rock Smash live BG margin gate',
         [sys.executable, 'tools/verify_ref373o_dynamic_shake_guard.py']),
        ('REF-374C Route40 / Burned Tower Gold smash-rock activation gate',
         [sys.executable, 'tools/johto_smash_rock_additions_374c_audit.py', '--root', '.']),
        ('REF-374B five-floor Gold ledge / air-wall regression gate',
         [sys.executable, 'tools/johto_ice_path_air_wall_374b_audit.py', '--root', '.']),
        ('REF-374A Burned Tower / Ice Path fall-quake live BG margin gate',
         [sys.executable, 'tools/johto_fall_shake_margin_374a_audit.py']),
        ('active table-length preflight', [sys.executable, 'tools/johto_table_assert_preflight.py', '--root', '.']),
        # Hard gate for newly enabled maps, source Warp object ordinals,
        # end-to-end arrival movement and field move public-entry dispatch.
        ('warp / field-entry activation gate',
         [sys.executable, 'tools/johto_warp_field_entry_gate.py', '--root', '.']),
        # REF-367H: active Ice Path tileset ID41 must have runtime CGB palette
        # tables and a real name-sign dispatcher. Run before legacy milestone
        # audits which may stop early on obsolete 65-map/168-Warp contracts.
        ('Ice Path 1F live graphics / palette / name-sign gate',
         [sys.executable, 'tools/johto_ice_path_1f_367e_audit.py', '--root', '.']),
        ('Ice Path B1F live stairs / cave safety gate',
         [sys.executable, 'tools/johto_ice_path_b1f_367k_audit.py', '--root', '.']),
        ('Ice Path B2F Mahogany sole stair / arrival-only pit / walk gate',
         [sys.executable, 'tools/johto_ice_path_b2f_mahogany_368a_audit.py', '--root', '.']),
        ('Ice Path B3F Gold fourth floor / two open reciprocal stair gate',
         [sys.executable, 'tools/johto_ice_path_b3f_368b_audit.py', '--root', '.']),
        ('Ice Path B2F Blackthorn Gold stairs / directed hop / source gate',
         [sys.executable, 'tools/johto_ice_path_b2f_blackthorn_368c_audit.py', '--root', '.']),
        ('Ice Path REF368D Gold stair / both ledges / bicycle / rope gate',
         [sys.executable, 'tools/johto_ice_path_stair_ledge_368d_audit.py', '--root', '.']),
        ('Ice Path REF368E five-floor bicycle item / SELECT / mounted-transfer gate',
         [sys.executable, 'tools/johto_ice_path_bicycle_368e_audit.py', '--root', '.']),
        ('Johto Gold Strength asynchronous dust / quiet Kanto gate',
         [sys.executable, 'tools/johto_strength_gold_dust_369l_audit.py', '--root', '.']),
        ('REF-369N Gold 2x2 dust / OAM capacity / quiet Kanto',
         [sys.executable, 'tools/johto_gold_dust_quadrants_369n_audit.py', '--root', '.']),
        ('REF-369M Gold dust palette / local Ice Path 2px quake / Kanto isolation',
         [sys.executable, 'tools/johto_ice_path_gold_visual_369m_audit.py', '--root', '.']),
        ('REF369O actual movement completion / Gold push SFX gate',
         [sys.executable, 'tools/johto_strength_push_drop_369o_audit.py', '--root', '.']),
        ('REF369P dialogue and START dust cleanup gate',
         [sys.executable, 'tools/johto_ice_path_text_dust_369p_audit.py', '--root', '.']),
        ('REF369Q accepted-boulder tracking gate',
         [sys.executable, 'tools/johto_gold_dust_tracking_369q_audit.py', '--root', '.']),
        ('REF369R two-slot post-hide smoke gate',
         [sys.executable, 'tools/johto_gold_dust_lifecycle_369r_audit.py', '--root', '.']),
        ('REF369S Gold Ice Path 4 player PIT / receive-only safe arrival gate',
         [sys.executable, 'tools/johto_ice_path_player_fall_369s_audit.py', '--root', '.']),
        ('REF369T Ice Path standard cave fade / early B2F stone hide / Gold fast slide',
         [sys.executable, 'tools/johto_ice_path_pit_fade_sprite_slide_369t_audit.py', '--root', '.']),
        ('REF369U common black pit fall / Gold cave rock palette / B2F first-frame sprites',
         [sys.executable, 'tools/johto_ice_path_pit_arrival_visual_369u_audit.py', '--root', '.']),
        ('REF-369V silent PIT/no pre-render regression',
         [sys.executable, 'tools/johto_pit_silent_transition_369v_audit.py']),
        ('Ice Path REF369B save-event ownership / one-time migration gate',
         [sys.executable, 'tools/johto_ice_path_save_flag_audit_369b.py', '--root', '.']),
        ('Ice Path REF369E hidden stone Sprite-ID safety / menu return gate',
         [sys.executable, 'tools/johto_ice_path_sprite_hide_369e_audit.py', '--root', '.']),
        ('Ice Path REF369F Gold five-map perimeter / border block gate',
         [sys.executable, 'tools/johto_ice_path_border_369f_audit.py', '--root', '.']),
        ('Ice Path REF369G Gold boulder drop feedback / one-shot gate',
         [sys.executable, 'tools/johto_ice_path_boulder_fall_369g_audit.py', '--root', '.']),
        ('Ice Path REF369J immediate boulder disappear before quake / OAM gate',
         [sys.executable, 'tools/johto_ice_path_immediate_disappear_369j_audit.py', '--root', '.']),
        ('Ice Path REF369H B1F push-target coordinates / fixed-wall gate',
         [sys.executable, 'tools/johto_ice_path_boulder_target_369h_audit.py', '--root', '.']),
        ('Ice Path REF369B WIP Strength boulders / saved PIT landing gate',
         [sys.executable, 'tools/johto_ice_path_strength_pit_369b_audit.py', '--root', '.']),
        ('Ice Path REF368F live slide step/input/bank-safety gate',
         [sys.executable, 'tools/johto_ice_path_slide_368f_audit.py', '--root', '.']),
        ('active map name-sign contract',
         [sys.executable, 'tools/johto_map_name_sign_audit.py', '--project', '.']),
        ('Dark Cave Gold field-move audit',
         [sys.executable, 'tools/johto_dark_cave_365_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        # Gold ICE stage: original five source maps remain exact; native
        # dormant controller is still unlinked, live REF368F slide has its own
        # separate real-step/joypad gate; player PIT is now enabled by REF369S exact one-way Gold routes; boulder dropping has a separate gate.
        ('Ice Path Gold source-staging gate',
         [sys.executable, 'tools/johto_ice_path_367_stage_audit.py', '--root', '.']),
        ('Ice Path directional movement and Strength/PIT reference gate',
         [sys.executable, 'tools/johto_ice_path_367_movement.py', '--root', '.']),
        ('Ice Path native Gold ice / PIT branch-level audit',
         [sys.executable, 'tools/johto_ice_path_367_native_audit.py', '--root', '.']),
        ('Ice Path dormant native slide-heading state audit',
         [sys.executable, 'tools/johto_ice_path_367_slide_audit.py', '--root', '.']),
        ('current migration audit', [sys.executable, 'tools/johto_pilot_migration_audit.py', '--project', '.'] +
            (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
    ]
    # Released REF-374 uses 74 active maps and an enabled Waterfall. Keep the
    # old 374K/374V milestone contracts callable in --historical mode, but do
    # not let contradictory staged/disabled-feature expectations block current
    # geometry, Field Move and data audits.
    active_checks = [
        ('Complete species identity source audit', [sys.executable, 'tools/ref414_species_identity_audit.py']),
        ('Complete species metadata source audit', [sys.executable, 'tools/ref414_species_metadata_audit.py']),
        ('Complete species native source audit', [sys.executable, 'tools/ref414_species_native_audit.py']),
        ('Complete species storage source audit', [sys.executable, 'tools/ref414_species_storage_audit.py']),
        ('Gold contest park identity, blocked ingress and returns', [sys.executable, 'tools/johto_park_contest_407a.py']),
        ('Gold Violet interiors and live arrival grids', [sys.executable, 'tools/johto_violet_399a.py']),
        ('Lake of Rage terrain, seams and directional door preservation', [sys.executable, 'tools/johto_lake_of_rage_321_audit.py']),
        ('Gold Blackthorn interiors and descriptor bank', [sys.executable, 'tools/johto_blackthorn_406a.py']),
        ('Gold Mahogany and Lake of Rage interiors', [sys.executable, 'tools/johto_mahogany_405a.py']),
        ('Gold Cianwood interiors', [sys.executable, 'tools/johto_cianwood_404a.py']),
        ('Gold Olivine and Route39 interiors', [sys.executable, 'tools/johto_olivine_403a.py']),
        ('Gold Ecruteak interiors and stage hops', [sys.executable, 'tools/johto_ecruteak_402a.py']),
        ('Gold Goldenrod city interiors and Day Care side doors', [sys.executable, 'tools/johto_goldenrod_city_401a.py']),
        ('Gold Azalea interiors and live arrival grids', [sys.executable, 'tools/johto_azalea_400a.py']),
        ('Gold Cherrygrove interiors and live arrival grids', [sys.executable, 'tools/johto_cherrygrove_398a.py']),
        ('Gold New Bark indoor resources and live arrival grids', [sys.executable, 'tools/johto_new_bark_397a.py']),
        ('Crystal Battle Tower static runtime', [sys.executable, 'tools/johto_battle_tower_410c.py']),
        ('Crystal Route40 and Tower animation isolation', [sys.executable, 'tools/johto_battle_tower_410e_audit.py']),
        ('Crystal Tower complete indoor geometry and eventless Warp', [sys.executable, 'tools/johto_battle_tower_411a.py']),
        ('Crystal Tower paired sprite startup and gate bicycle', [sys.executable, 'tools/johto_tower_guide_411e.py']),
        ('Crystal Seer house Gold resource priority', [sys.executable, 'tools/johto_seer_409c.py']),
        ('Crystal department roof isolated resources and stairs', [sys.executable, 'tools/johto_dept_roof_409a.py']),
        ('Goldenrod Dept Store stairs and dynamic elevator', [sys.executable, 'tools/johto_dept_store_394a.py']),
        ('Gold ports and Fast Ship routes', [sys.executable, 'tools/johto_fast_ship_395a.py']),
        ('Gold gym resources, movement, Cianwood and Blackthorn Strength', [sys.executable, 'tools/johto_gyms_396a.py']),
        ('Gold/Crystal map BG palette families and live selection', [sys.executable, 'tools/johto_palette_393b.py']),
        ('Rocket original geometry and one-way panel', [sys.executable, 'tools/johto_rocket_391a.py']),
        ('Goldenrod Underground original geometry and door policies', [sys.executable, 'tools/johto_underground_393a.py']),
        ('Radio Tower original geometry and shutter', [sys.executable, 'tools/johto_radio_392a.py']),
        ('Alph original geometry and unsolved puzzle routing', [sys.executable, 'tools/johto_alph_390a.py']),
        ('Crystal Alph offline resource compaction and closed-entry scope', [sys.executable, 'tools/johto_alph_crystal_409e.py']),
        ('Crystal Alph puzzle-state and hidden-room preflight', [sys.executable, 'tools/johto_alph_crystal_412a.py']),
        ('Crystal Alph hidden-room runtime and directed physical routes', [sys.executable, 'tools/johto_alph_crystal_412b.py']),
        ('Gold shared Center 2F original assets and return contract', [sys.executable, 'tools/johto_pokecenter_413a.py']),
        ('Gold shared Center 2F linked runtime and dynamic return', [sys.executable, 'tools/johto_pokecenter_413b.py']),
        ('Fixed 96-slot PNG source and generated atlas contract', [sys.executable, 'tools/johto_png_atlas_audit.py']),
        ('Lighthouse original geometry and runtime inventory', [sys.executable, 'tools/johto_lighthouse_389a.py']),
        ('Tin Tower original geometry and runtime inventory', [sys.executable, 'tools/johto_tin_tower_388_source.py']),
        ('Sprout Tower native geometry, Warp and animation', [sys.executable, 'tools/johto_sprout_tower_387a.py']),
        ('Silver Cave shared grass / bike / Flash alignment', [sys.executable, 'tools/johto_silver_cave_385d_alignment.py']),
        ('Silver Cave live activation / registered arrivals / Field Moves', [sys.executable, 'tools/johto_silver_cave_385c_live.py']),
        ('Silver Cave native field geometry (frozen)', [sys.executable, 'tools/johto_silver_cave_385b_geometry.py', '--root', '.']),
        ('Silver Cave family Gold/Crystal source and candidate seam geometry',
         [sys.executable, 'tools/johto_silver_cave_385a_stage.py', '--root', '.']),
        ('League entry scenes / shutters / room signs', [sys.executable, 'tools/johto_league_384g_entry_audit.py', '--root', '.']),
        ('League physical rooms and reciprocal exits', [sys.executable, 'tools/johto_league_384e_audit.py', '--root', '.']),
        ('Will room Gold/Crystal door-state source stage',
         [sys.executable, 'tools/johto_wills_room_384d_stage.py', '--root', '.']),
        ('Indigo Plateau active runtime and closed stairs',
         [sys.executable, 'tools/johto_indigo_plateau_384b_runtime.py', '--root', '.']),
        ('Indigo Plateau Gold/Crystal lobby source stage',
         [sys.executable, 'tools/johto_indigo_plateau_384a_stage.py', '--root', '.']),
        ('Johto Town Map slot mapping / legend dimensions / unique anchors',
         [sys.executable, 'tools/johto_pilot_migration_audit.py', '--project', '.', '--town-map-only']),
        ('Burned Tower B1F bike guard / negative mutations',
         [sys.executable, 'tools/johto_burned_tower_bike_374d_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('Victory Road active runtime and closed Kanto exits',
         [sys.executable, 'tools/johto_victory_road_383b_runtime.py', '--root', '.']),
        ('Victory Road Gold/Crystal physical source stage',
         [sys.executable, 'tools/johto_victory_road_383a_stage.py', '--root', '.']),
        ('Crystal Route26 family active source and original topology',
         [sys.executable, 'tools/johto_route26_381a_stage.py', '--root', '.']),
        ('Crystal Route26 family runtime format, collision and connected seam geometry',
         [sys.executable, 'tools/johto_route26_381b_runtime.py', '--root', '.']),
        ('Crystal Route27 family active source resources / Bank $42 relocation',
         [sys.executable, 'tools/johto_route27_380a_stage.py', '--root', '.']),
        ('Dragon Den Gold physical resources and runtime activation',
         [sys.executable, 'tools/johto_dragons_den_379a_stage.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('REF-376M Whirl Islands cave-mouth arrival / waterfall animation stage',
         [sys.executable, 'tools/johto_whirl_islands_stage_376f.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('REF-376E Route41 Whirlpool / A and Party / live collision / bank budget',
         [sys.executable, 'tools/johto_whirlpool_376a_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('Mt Mortar 1F fixed sign columns', [sys.executable, 'tools/johto_mortar_fixed_column_374y_audit.py', '--root', '.']),
        ('Mt Mortar full one-line signs', [sys.executable, 'tools/johto_mortar_single_line_374x_audit.py', '--root', '.']),
        ('Mt Mortar three source anchors / escape / signs', [sys.executable, 'tools/johto_mortar_escape_sign_374w_audit.py', '--root', '.']),
        ('Mt Mortar Gold ten-ladder directions', [sys.executable, 'tools/johto_mortar_all_ladders_374u_audit.py', '--root', '.']),
        ('Mt Mortar and adjacent cave finite edges', [sys.executable, 'tools/johto_cave_edge_profiles_374t_audit.py', '--root', '.']),
        ('Mt Mortar south boundary', [sys.executable, 'tools/johto_mortar_south_boundary_374s_audit.py', '--root', '.']),
        ('Mt Mortar western source / physical sign', [sys.executable, 'tools/johto_mortar_west_route_sign_374r_audit.py', '--root', '.']),
        ('Mt Mortar return steps / carpets', [sys.executable, 'tools/johto_mortar_return_374q_audit.py', '--root', '.']),
        ('Mt Mortar Gold source resources and activation lifecycle',
         [sys.executable, 'tools/johto_mount_mortar_stage_374k_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('Mt Mortar Gold deep-floor safety',
         [sys.executable, 'tools/johto_mount_mortar_deep_374o_audit.py', '--root', '.'] +
         (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])),
        ('Mt Mortar stair STEP_ON dispatch', [sys.executable, 'tools/johto_mortar_warp_activation_374p_audit.py']),
        ('Dig/Escape Rope bank ABI', [sys.executable, 'tools/johto_escape_374h_bank_abi_audit.py', '--root', '.']),
        ('Dig/Escape Rope registered destinations', [sys.executable, 'tools/johto_escape_374g_audit.py', '--root', '.']),
        ('Mt Mortar tile animation / map identity', [sys.executable, 'tools/johto_mortar_name_water_374m_audit.py', '--root', '.']),
        ('REF-375 Flash Yes/No / cave visit / map-sign order',
         [sys.executable, 'tools/johto_auto_flash_375n_audit.py', '--root', '.']),
        ('Johto Gold Strength effects / Kanto isolation', [sys.executable, 'tools/johto_strength_gold_dust_369l_audit.py', '--root', '.']),
        ('ASM local-symbol preflight', [sys.executable, 'tools/asm_symbol_preflight.py']),
        ('active map table-length preflight', [sys.executable, 'tools/johto_table_assert_preflight.py', '--root', '.']),
        ('Warp / Field Move public entry', [sys.executable, 'tools/johto_warp_field_entry_gate.py', '--root', '.']),
        ('active map sign / SAVE location contracts', [sys.executable, 'tools/johto_map_name_sign_audit.py', '--project', '.']),
        ('all-map sign transition inventory / local return regression', [sys.executable, 'tools/map_sign_transition_413e.py']),
        ('ROM0 relief / capacity evidence', [sys.executable, 'tools/johto_rom0_space_preflight.py', '--root', '.']),
    ]
    active_checks.append(('all registered Johto Gold seam geometry / viewport bounds',
        [sys.executable, 'tools/johto_active_seam_coverage_gate_291.py', '--geometry'] +
        (['--gold-root', str(args.gold_root.resolve())] if args.gold_root else [])))
    if args.gold_root:
        active_checks.append(('all active Gold map borders',
            [sys.executable, 'tools/johto_gold_outdoor_border_audit_339.py', '--gold-root', str(args.gold_root.resolve())]))
    checks = historical_checks if args.historical else active_checks
    print(f'Mode: {"historical milestone" if args.historical else "current " + current_version} '
          f'({len(checks)} source checks); legacy milestones remain available via --historical', flush=True)
    source_codes = []
    for label, command in checks:
        name, code, output = execute(label, command, env)
        source_codes.append(code)
        print(f'[{"PASS" if code == 0 else "FAIL"}] {name}', flush=True)
        print(output.rstrip(), flush=True)
        if code and not args.diagnose:
            print('Source gate failed; remaining checks were not reported as passing.', file=sys.stderr)
            return 1
    print(f'Source checks: {source_codes.count(0)}/{len(checks)} passed; '
          f'{sum(code != 0 for code in source_codes)} failed (including {source_codes.count(124)} timed out)', flush=True)
    failed = any(source_codes)
    if not args.skip_pytest:
        current_names = (
            'test_ref375a_mortar_flash.py',
            'test_ref375b_mortar_waterfall.py',
            'test_ref375c_mortar_waterfall_current_party.py',
            'test_ref375d_mortar_waterfall_party_return.py',
            'test_ref375e_mortar_waterfall_text_warp.py',
            'test_ref375h_mortar_waterfall_visual_restore.py',
            'test_ref375i_waterfall_outline_stability.py',
            'test_ref375j_gold_waterfall_buffered.py',
            'test_ref375k_waterfall_vblank_safety.py',
            'test_ref375l_mortar_landmark.py',
            'test_ref375m_waterfall_success_text.py',
            'test_ref375n_auto_flash.py',
            'test_ref375r_flash_ui_palette.py',
            'test_ref375s_flash_white_peak.py',
            'test_ref376a_whirlpool.py',
            'test_ref376o_rom0.py',
            'test_ref377a_surf_speed.py',
            'test_rpp_version.py',
            'test_johto_audit_phase.py',
            'test_ref376b_visual.py',
            'test_ref376f_whirl_islands_stage.py',
            'test_ref379a_dragons_den_stage.py',
            'test_ref380a_route27_stage.py',
            'test_ref381a_route26_stage.py',
            'test_ref381b_route26_runtime.py',
            'test_ref381c_route26_policy.py',
            'test_ref381e_route26_live.py',
            'test_ref382a_menu_palette_priority.py',
            'test_ref383a_victory_road_stage.py',
            'test_ref383b_victory_road_runtime.py',
            'test_ref383c_victory_road_live.py',
            'test_ref383e_route23_live.py',
            'test_ref383f_escape_landings.py',
            'test_ref383h_town_map.py',
            'test_ref383i_town_map_art.py',
            'test_ref384a_indigo_plateau_stage.py',
            'test_ref384b_indigo_plateau_runtime.py',
            'test_ref384c_indigo_plateau_live.py',
            'test_ref384d_wills_room_stage.py',
            'test_ref384e_league_live.py',
            'test_ref384g_league_entry.py',
            'test_ref387a_sprout_tower.py',
            'test_ref388_tin_tower_source.py',
            'test_ref397a_new_bark.py',
            'test_ref398a_cherrygrove.py',
            'test_ref399a_violet.py',
            'test_ref400a_azalea.py',
            'test_ref401a_goldenrod.py',
            'test_ref402a_ecruteak.py',
            'test_ref403a_olivine.py',
            'test_ref404a_cianwood.py',
            'test_ref410c_tower.py',
            'test_ref410e_battle_tower.py',
            'test_ref411a_tower.py',
            'test_ref411c_tower_guide.py',
            'test_ref411e_tower_guide.py',
            'test_ref409c_seer.py',
            'test_ref405a_mahogany.py',
            'test_ref406a_blackthorn.py',
            'test_ref407a_park_contest.py',
            'test_ref409a_dept_roof.py',
            'test_ref394a_dept_store.py',
            'test_johto_lake_of_rage_321.py',
            'test_ref396a_gyms.py',
            'test_ref396d_blackthorn_strength.py',
            'test_ref389a_lighthouse.py',
            'test_ref390a_alph.py',
            'test_ref409e_alph_crystal_stage.py',
            'test_ref412a_alph_preflight.py',
            'test_ref412b_alph_runtime.py',
            'test_ref413a_pokecenter_preflight.py',
            'test_ref413b_pokecenter_runtime.py',
            'test_ref413d_png_sources.py',
            'test_ref391a_rocket.py',
            'test_ref392a_radio.py',
            'test_ref393a_underground.py',
            'test_ref393b_palette.py',
            'test_ref385a_silver_cave_stage.py',
            'test_ref385b_silver_geometry.py',
            'test_ref385c_silver_live.py',
            'test_ref385d_silver_alignment.py',
            'test_ref385f_silver_waterfall_current.py',
            'test_johto_active_seam_coverage_gate_291.py',
            'test_johto_gold_outdoor_border_audit_339.py',
            'test_johto_mortar_fixed_column_374y.py',
            # Older live contracts restored to the maintained gate after
            # removing their fixed historical version dependencies.
            'test_johto_cave_edge_profiles_374t.py',
            'test_johto_dark_cave_365.py',
            'test_johto_rom0_space_preflight_262.py',
            'test_johto_ice_path_air_wall_374b.py',
            'test_johto_ice_path_ledge_slide_374i.py',
            'test_johto_ice_path_ledge_overstep_374j.py',
            'test_johto_fly_environment_374f.py',
            'test_johto_ice_path_border_369f.py',
            'test_johto_ice_path_boulder_fall_369g.py',
            'test_johto_ice_path_boulder_quiet_369k.py',
            'test_johto_ice_path_immediate_disappear_369j.py',
            'test_johto_ice_path_pit_arrival_visual_369u.py',
            'test_johto_ice_path_pit_fade_sprite_slide_369t.py',
            'test_johto_ice_path_player_fall_369s.py',
            'test_johto_ice_path_save_flags_369b.py',
            'test_johto_ice_path_text_dust_369p.py',
            'test_johto_gold_dust_lifecycle_369r.py',
            'test_johto_strength_push_drop_369o.py',
            'test_johto_ice_path_slide_368f.py',
            'test_johto_smash_rock_additions_374c.py',
            'test_doorway_cgb_rgb555_fade_351b.py',
            'test_doorway_fast_copy_351c.py',
            'test_doorway_lcdon_copy_pair_351a.py',
            'test_ref363_both_trainer_atomic_exit.py',
            'test_live_legacy_audits.py',
            'test_johto_mortar_single_line_374x.py',
            'test_johto_mortar_escape_sign_374w.py',
            'test_johto_mortar_all_ladders_374u.py',
            'test_johto_mount_mortar_stage_374k.py',
            'test_johto_mount_mortar_deep_374o.py',
            'test_johto_mortar_return_374q.py',
            'test_johto_mortar_warp_activation_374p.py',
            'test_johto_mortar_south_boundary_374s.py',
            'test_johto_mortar_west_route_sign_374r.py',
            'test_johto_mortar_name_water_374m.py',
            'test_johto_save_location_name.py',
            'test_johto_map_name_sign_258.py',
            'test_johto_map_name_sign_policy_408.py',
            'test_map_sign_transition_413e.py',
            'test_johto_warp_field_entry_gate.py',
            'test_ref374_current_tool_gate.py',
            # REF-415: keep every accepted species contract mandatory.
            'test_ref414_battle_identity.py',
            'test_ref414_battle_runtime.py',
            'test_ref414_box_snapshot.py',
            'test_ref414_creation.py',
            'test_ref414_daycare_snapshot.py',
            'test_ref414_daycare_transfer.py',
            'test_ref414_dex_metadata_live.py',
            'test_ref414_dex_snapshot.py',
            'test_ref414_high_snapshot.py',
            'test_ref414_live_transfer.py',
            'test_ref414_national_dex.py',
            'test_ref414_native_catalog.py',
            'test_ref414_native_runtime.py',
            'test_ref414_party_admission.py',
            'test_ref414_party_snapshot.py',
            'test_ref414_prepared_transfer.py',
            'test_ref414_preview_repair.py',
            'test_ref414_species_identity.py',
            'test_ref414_species_metadata.py',
            'test_ref414_species_native.py',
            'test_ref414_species_storage.py',
            'test_ref414_staged_catalog_window.py',
            'test_ref415_battle_consumers.py',
            'test_ref415_boundaries.py',
            'test_ref415_box_persistence.py',
            'test_ref415_capture.py',
            'test_ref415_capture_ui.py',
            'test_ref415_daycare.py',
            'test_ref415_detail_transition.py',
            'test_ref415_dex_navigation.py',
            'test_ref415_evolution.py',
            'test_ref415_items.py',
            'test_ref415_live_national_menu.py',
            'test_ref415_live_read.py',
            'test_ref415_live_write.py',
            'test_ref415_national_rows.py',
            'test_ref415_national_status.py',
            'test_ref415_party_persistence.py',
            'test_ref415_party_summary.py',
            'test_ref415_relearn.py',
            'test_ref415_relearn_shared.py',
            'test_ref415_shared_native_header.py',
            'test_ref415_shared_palette.py',
            'test_ref415_shared_picture.py',
            'test_ref415_shared_roster_dex.py',
            'test_ref415_wild_enemy.py',
            'test_ref416_battle_display.py',
            'test_ref416_battle_headers.py',
            'test_ref416_battle_picture_palette.py',
            'test_ref416_legacy_route.py',
            'test_ref416_low_creation.py',
            'test_ref416_low_gender_transform.py',
            'test_ref416_gold_silver_import.py',
            'test_ref416_johto_runtime.py',
            'test_ref416_johto_construction.py',
            'test_ref416_native_low.py',
            'test_ref416_picture_bank.py',
            'test_ref416_preview_low.py',
            'test_ref416_rom0_screen_copy.py',
            'test_ref416_selected_native.py',
            'test_ref416_test_bank_budget.py',
            'test_ref364_pokedex_habitat_buffer.py',
        )
        missing = [name for name in current_names if not (ROOT / 'tools/tests' / name).is_file()]
        if missing:
            print('[FAIL] missing required current tests: ' + ', '.join(missing), file=sys.stderr)
            return 1
        paths = (ROOT / 'tools/tests').glob('test_*.py') if (args.historical or args.full_pytest) else (
            p for pattern in current_names for p in (ROOT / 'tools/tests').glob(pattern))
        test_files = sorted(set(str(p.relative_to(ROOT)) for p in paths))
        if not test_files:
            print('[FAIL] No pytest test files found', file=sys.stderr)
            return 1
        # Group independently to keep individual pytest processes bounded.
        groups = [test_files[i:i + 19] for i in range(0, len(test_files), 19)]
        print(f'Pytest selected {len(test_files)} files in {len(groups)} groups; '
              f'jobs={args.jobs}, timeout={timeout if timeout is not None else "none"}', flush=True)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures = {
                pool.submit(execute, f'pytest group {idx + 1}/{len(groups)} ({len(files)} files)',
                            [sys.executable, '-m', 'pytest', '-q', '--tb=short', *files], env): idx
                for idx, files in enumerate(groups)
            }
            group_codes = []
            for future in as_completed(futures):
                name, code, output = future.result()
                group_codes.append(code)
                print(f'[{"PASS" if code == 0 else "FAIL"}] {name}', flush=True)
                print(output.rstrip(), flush=True)
        print(f'Pytest groups: {group_codes.count(0)}/{len(groups)} passed; '
              f'{sum(code != 0 for code in group_codes)} failed (including {group_codes.count(124)} timed out). '
              'Individual pytest summaries above describe executed tests; timeouts are incomplete.', flush=True)
        failed |= any(group_codes)
    if failed:
        print('FAIL: at least one source check or pytest group failed', file=sys.stderr)
        return 1
    print('PASS: source/test checks only; ROM link, fresh MAP, and device test remain required.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
