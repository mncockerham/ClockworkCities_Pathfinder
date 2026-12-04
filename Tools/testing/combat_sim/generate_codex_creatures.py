#!/usr/bin/env python3
"""
Clockwork Cities (E10 + Capstone Mastery) — Creature Codex Adversary Generator

Generates 27 iconic adversaries directly from CreatureCodex/01_CreatureCodex.md across
all 4 Codex pillars (Aberrant Humans, Neither Fauna/Saurians, Clockwork Automatons,
and Spire Civil/Martial Humanoids) strictly within the E10 Level 1-14 cap (PL+4 Bosses).

Run:
  python Tools/testing/combat_sim/generate_codex_creatures.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

SIM_DIR = Path(__file__).resolve().parent
CREATURES_DIR = SIM_DIR / "creatures"

ALL_ENVS = ["civil_spire", "high_radiant", "low_radiant", "the_neither", "wilderness"]
OUTLAND_ENVS = ["high_radiant", "low_radiant", "the_neither", "wilderness"]
SPIRE_ENVS = ["civil_spire", "high_radiant", "low_radiant", "the_neither"]


def make_creature(
    fname: str,
    name: str,
    archetype: str,
    level: int,
    hp: int,
    ac: int,
    fort: int,
    ref: int,
    will: int,
    speed: int,
    weapons: List[Dict[str, Any]],
    abilities: Dict[str, Any],
    *,
    perception: int | None = None,
    max_ap: int = 0,
    civil_spire_legal: bool = False,
    civil_ac_penalty: int = 0,
    unarmed_dice: str = "1d4",
    unarmed_bonus: int | None = None,
    unarmed_flat: int = 2,
) -> tuple[str, Dict[str, Any]]:
    perc = perception if perception is not None else (5 + level + (level // 3))
    u_atk = unarmed_bonus if unarmed_bonus is not None else (weapons[0].get("attack_bonus", 6 + level) if weapons else 6 + level)
    return fname, {
        "name": name,
        "archetype": archetype,
        "entity_type": "creature",
        "level": level,
        "hp": hp,
        "ac": ac,
        "fort": fort,
        "ref": ref,
        "will": will,
        "perception": perc,
        "speed": speed,
        "max_ap": max_ap,
        "status": 0,
        "civil_spire_legal": civil_spire_legal,
        "civil_ac_penalty": civil_ac_penalty,
        "unarmed_damage_dice": unarmed_dice,
        "unarmed_bonus": u_atk,
        "unarmed_flat_dmg": unarmed_flat,
        "unarmed_traits": ["agile"],
        "weapons": weapons,
        "abilities": abilities,
    }


def build_codex_roster() -> List[tuple[str, Dict[str, Any]]]:
    roster: List[tuple[str, Dict[str, Any]]] = []

    # =========================================================================
    # 1. ABERRANT HUMAN SUB-TYPES (Codex §2)
    # =========================================================================
    roster.append(make_creature(
        "codex_warren_goblin_lv1.json",
        "Warren Goblin Scrap-Boss (Lv1)", "WarrenGoblin", 1,
        hp=26, ac=17, fort=6, ref=9, will=5, speed=25,
        civil_spire_legal=True,
        weapons=[
            {"name": "Scrap Cleaver", "attack_bonus": 8, "damage_dice": "1d6", "flat_damage": 3, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ALL_ENVS},
            {"name": "Sycelium Neurotoxin Blowgun", "attack_bonus": 0, "damage_dice": "1d6", "flat_damage": 2, "damage_type": "Poison", "range": 30, "ap_cost": 0, "traits": ["poison"], "allowed_environments": ALL_ENVS, "save_type": "fort", "save_dc": 15, "save_damage_dice": "1d6", "save_flat_damage": 2, "action_cost": 2, "cooldown_rounds": 2},
        ],
        abilities={"flee_at_50_hp": True},
    ))

    roster.append(make_creature(
        "codex_troglodyte_stalker_lv3.json",
        "Troglodyte Ambush-Stalker (Lv3)", "Troglodyte", 3,
        hp=46, ac=18, fort=10, ref=10, will=7, speed=25,
        weapons=[
            {"name": "Rending Claws", "attack_bonus": 11, "damage_dice": "1d8", "flat_damage": 5, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": OUTLAND_ENVS},
            {"name": "Nauseating Stench Musk", "attack_bonus": 0, "damage_dice": "2d6", "flat_damage": 3, "damage_type": "Poison", "range": 15, "ap_cost": 0, "traits": ["poison"], "allowed_environments": OUTLAND_ENVS, "save_type": "fort", "save_dc": 18, "save_damage_dice": "2d6", "save_flat_damage": 3, "action_cost": 2, "cooldown_rounds": 2},
        ],
        abilities={"damage_resistance_physical": 2},
    ))

    roster.append(make_creature(
        "codex_the_beast_lv5.json",
        "The Beast — Feral Orc (Lv5)", "TheBeast", 5,
        hp=85, ac=21, fort=15, ref=12, will=9, speed=30,
        weapons=[
            {"name": "Feral Jaws", "attack_bonus": 15, "damage_dice": "2d10", "flat_damage": 7, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d8"], "allowed_environments": ALL_ENVS},
            {"name": "Rending Claws", "attack_bonus": 15, "damage_dice": "2d8", "flat_damage": 6, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ALL_ENVS},
        ],
        abilities={"cognitive_frenzy": True, "damage_resistance_physical": 3},
    ))

    roster.append(make_creature(
        "codex_spire_vampire_lv5.json",
        "Spire Vampire Bravo (Lv5)", "SpireVampire", 5,
        hp=72, ac=22, fort=11, ref=15, will=13, speed=30,
        civil_spire_legal=True,
        weapons=[
            {"name": "Vampiric Claws (Blood Siphon)", "attack_bonus": 15, "damage_dice": "2d6", "flat_damage": 6, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["agile", "finesse"], "allowed_environments": ALL_ENVS},
        ],
        abilities={"quickened_strike": True, "blood_siphon_heal": 5},
    ))

    roster.append(make_creature(
        "codex_spire_vampire_lv7.json",
        "Spire Vampire Enforcer (Lv7)", "SpireVampire", 7,
        hp=115, ac=25, fort=14, ref=18, will=16, speed=35,
        civil_spire_legal=True,
        weapons=[
            {"name": "Vampiric Claws (Blood Siphon)", "attack_bonus": 18, "damage_dice": "2d8", "flat_damage": 8, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["agile", "finesse"], "allowed_environments": ALL_ENVS},
        ],
        abilities={"quickened_strike": True, "blood_siphon_heal": 7, "fast_healing": 5},
    ))

    roster.append(make_creature(
        "codex_vampire_patriarch_lv11.json",
        "Vampire Patriarch (Lv11 PL+1 Boss)", "VampirePatriarch", 11,
        hp=195, ac=31, fort=20, ref=24, will=22, speed=35,
        civil_spire_legal=True,
        weapons=[
            {"name": "Apex Claws & Blood Siphon", "attack_bonus": 24, "damage_dice": "3d8", "flat_damage": 11, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["agile", "finesse", "deadly_d10"], "allowed_environments": ALL_ENVS},
        ],
        abilities={"quickened_strike": True, "blood_siphon_heal": 10, "fast_healing": 10, "damage_resistance_physical": 5},
    ))

    # =========================================================================
    # 2. NEITHER-MUTATED FAUNA, SAURIANS & CRUCIBLE BOSSES (Codex §3 & §10)
    # =========================================================================
    roster.append(make_creature(
        "codex_badland_slasher_lv2.json",
        "Badland Slasher — Raptor (Lv2)", "BadlandSlasher", 2,
        hp=32, ac=18, fort=8, ref=11, will=6, speed=40,
        weapons=[
            {"name": "Sickle Talons", "attack_bonus": 10, "damage_dice": "1d8", "flat_damage": 4, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["agile", "deadly_d8"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"flee_at_50_hp": True},
    ))

    roster.append(make_creature(
        "codex_neither_whorl_wolf_lv4.json",
        "Neither-Whorl Wolf — Gildrod Stalker (Lv4)", "NeitherWhorlWolf", 4,
        hp=60, ac=20, fort=11, ref=13, will=8, speed=40,
        weapons=[
            {"name": "Tearing Jaws", "attack_bonus": 13, "damage_dice": "2d8", "flat_damage": 5, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d8"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"damage_resistance_physical": 2, "flee_at_50_hp": True},
    ))

    roster.append(make_creature(
        "codex_slag_shell_clubtail_lv6.json",
        "Slag-Shell Clubtail — Ankylosaurus (Lv6)", "SlagShellClubtail", 6,
        hp=105, ac=25, fort=17, ref=11, will=11, speed=25,
        weapons=[
            {"name": "Neithercrete Tail Club", "attack_bonus": 16, "damage_dice": "2d10", "flat_damage": 9, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["shove"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"damage_resistance_physical": 6, "flee_at_50_hp": True},
    ))

    roster.append(make_creature(
        "codex_neither_storm_drake_lv7.json",
        "Neither Storm Drake (Lv7)", "NeitherStormDrake", 7,
        hp=115, ac=25, fort=15, ref=18, will=13, speed=45,
        weapons=[
            {"name": "Arc Discharge Breath (40-ft Cone)", "attack_bonus": 0, "damage_dice": "5d10", "flat_damage": 4, "damage_type": "Electricity", "range": 40, "ap_cost": 0, "traits": ["electricity"], "allowed_environments": OUTLAND_ENVS, "save_type": "ref", "save_dc": 24, "save_damage_dice": "5d10", "save_flat_damage": 4, "action_cost": 2, "cooldown_rounds": 2},
            {"name": "Dielectric Fangs", "attack_bonus": 18, "damage_dice": "2d10", "flat_damage": 7, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d10"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"damage_immunity_electricity": True, "flee_at_50_hp": True},
    ))

    roster.append(make_creature(
        "codex_neither_storm_drake_lv9.json",
        "Elder Storm Drake — Zone Skimmer (Lv9)", "NeitherStormDrake", 9,
        hp=155, ac=28, fort=18, ref=21, will=16, speed=50,
        weapons=[
            {"name": "Arc Discharge Breath (40-ft Cone)", "attack_bonus": 0, "damage_dice": "6d12", "flat_damage": 6, "damage_type": "Electricity", "range": 40, "ap_cost": 0, "traits": ["electricity"], "allowed_environments": OUTLAND_ENVS, "save_type": "ref", "save_dc": 27, "save_damage_dice": "6d12", "save_flat_damage": 6, "action_cost": 2, "cooldown_rounds": 2},
            {"name": "Dielectric Fangs", "attack_bonus": 21, "damage_dice": "2d12", "flat_damage": 9, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d10"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"damage_immunity_electricity": True},
    ))

    roster.append(make_creature(
        "codex_iron_crest_ceratops_lv8.json",
        "Iron-Crest Ceratops — Triceratops (Lv8)", "IronCrestCeratops", 8,
        hp=150, ac=26, fort=19, ref=13, will=14, speed=35,
        weapons=[
            {"name": "Three-Horned Gore", "attack_bonus": 19, "damage_dice": "2d12", "flat_damage": 10, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d10"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"damage_resistance_physical": 5, "flee_at_50_hp": True},
    ))

    roster.append(make_creature(
        "codex_bore_shaft_worm_lv8.json",
        "Bore-Shaft Tunnel Worm (Lv8)", "BoreShaftWorm", 8,
        hp=155, ac=26, fort=20, ref=13, will=13, speed=30,
        weapons=[
            {"name": "Rock-Chewing Maw", "attack_bonus": 19, "damage_dice": "2d12", "flat_damage": 11, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d10"], "allowed_environments": OUTLAND_ENVS},
            {"name": "Seismic Collapse Tremor", "attack_bonus": 0, "damage_dice": "4d8", "flat_damage": 6, "damage_type": "B", "range": 20, "ap_cost": 0, "traits": ["earth"], "allowed_environments": OUTLAND_ENVS, "save_type": "ref", "save_dc": 25, "save_damage_dice": "4d8", "save_flat_damage": 6, "action_cost": 2, "cooldown_rounds": 2},
        ],
        abilities={"damage_resistance_physical": 5},
    ))

    roster.append(make_creature(
        "codex_cinder_jaw_tyrant_lv10.json",
        "Cinder-Jaw Apex Tyrant — T-Rex (Lv10)", "CinderJawTyrant", 10,
        hp=195, ac=29, fort=22, ref=17, will=16, speed=40,
        weapons=[
            {"name": "Crushing Apex Jaws", "attack_bonus": 22, "damage_dice": "3d12", "flat_damage": 12, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d12"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"damage_resistance_physical": 5},
    ))

    roster.append(make_creature(
        "codex_abyssal_bore_leviathan_lv12.json",
        "Abyssal Bore-Leviathan (Lv12 PL+2 Boss)", "AbyssalBoreLeviathan", 12,
        hp=265, ac=32, fort=26, ref=18, will=19, speed=35,
        weapons=[
            {"name": "Swallowing Bore-Maw", "attack_bonus": 26, "damage_dice": "3d12", "flat_damage": 15, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d12"], "allowed_environments": OUTLAND_ENVS},
            {"name": "Gallery-Collapsing Quake", "attack_bonus": 0, "damage_dice": "6d10", "flat_damage": 8, "damage_type": "B", "range": 30, "ap_cost": 0, "traits": ["earth"], "allowed_environments": OUTLAND_ENVS, "save_type": "ref", "save_dc": 31, "save_damage_dice": "6d10", "save_flat_damage": 8, "action_cost": 2, "cooldown_rounds": 2},
        ],
        abilities={"damage_resistance_physical": 8, "fast_healing": 8},
    ))

    roster.append(make_creature(
        "codex_neither_colossus_lv13.json",
        "Apex Neither Colossus (Lv13 PL+3 Boss)", "NeitherColossus", 13,
        hp=275, ac=34, fort=27, ref=19, will=21, speed=30,
        weapons=[
            {"name": "Ground-Shaking Slam", "attack_bonus": 27, "damage_dice": "3d12", "flat_damage": 15, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["shove"], "allowed_environments": OUTLAND_ENVS},
            {"name": "Atmospheric Dead-Zone Pulse", "attack_bonus": 0, "damage_dice": "6d10", "flat_damage": 10, "damage_type": "Acid", "range": 45, "ap_cost": 0, "traits": ["neither"], "allowed_environments": OUTLAND_ENVS, "save_type": "fort", "save_dc": 33, "save_damage_dice": "6d10", "save_flat_damage": 10, "action_cost": 2, "cooldown_rounds": 2},
        ],
        abilities={"damage_resistance_physical": 10, "fast_healing": 10},
    ))

    roster.append(make_creature(
        "codex_deep_void_sovereign_lv14.json",
        "Deep Void Sovereign (Lv14 PL+4 Cataclysm)", "DeepVoidSovereign", 14,
        hp=320, ac=36, fort=28, ref=22, will=25, speed=35,
        weapons=[
            {"name": "Abyssal Tendril Crush", "attack_bonus": 29, "damage_dice": "3d12", "flat_damage": 17, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["deadly_d12"], "allowed_environments": OUTLAND_ENVS},
            {"name": "Boiling Steam & Necrotic Surge", "attack_bonus": 0, "damage_dice": "7d10", "flat_damage": 12, "damage_type": "Fire", "range": 50, "ap_cost": 0, "traits": ["neither"], "allowed_environments": OUTLAND_ENVS, "save_type": "fort", "save_dc": 35, "save_damage_dice": "7d10", "save_flat_damage": 12, "action_cost": 2, "cooldown_rounds": 2},
        ],
        abilities={"damage_resistance_physical": 12, "fast_healing": 12},
    ))

    # =========================================================================
    # 3. CLOCKWORK & NEITHERTECK AUTOMATONS (Codex §4 — Construct Armor)
    # =========================================================================
    roster.append(make_creature(
        "codex_clockwork_watchman_lv2.json",
        "Clockwork Parade Watchman (Lv2)", "ClockworkWatchman", 2,
        hp=28, ac=17, fort=9, ref=6, will=6, speed=20,
        civil_spire_legal=True,
        weapons=[
            {"name": "Spring-Loaded Halberd", "attack_bonus": 10, "damage_dice": "1d10", "flat_damage": 4, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["versatile_p"], "allowed_environments": ALL_ENVS},
        ],
        abilities={"construct_armor_hardness": 6},
    ))

    roster.append(make_creature(
        "codex_enforcer_sentinel_lv5.json",
        "Enforcer Clockwork Sentinel (Lv5)", "EnforcerSentinel", 5,
        hp=80, ac=22, fort=14, ref=10, will=10, speed=25,
        civil_spire_legal=True,
        weapons=[
            {"name": "Heavy Steam Piston Cudgel", "attack_bonus": 15, "damage_dice": "2d10", "flat_damage": 6, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["shove"], "allowed_environments": ALL_ENVS},
            {"name": "Forearm Cartridge Carbine", "attack_bonus": 14, "damage_dice": "2d8", "flat_damage": 4, "damage_type": "P", "range": 45, "ap_cost": 0, "traits": ["cartridge"], "ammo_capacity": 6, "reload_actions": 1, "allowed_environments": OUTLAND_ENVS},
            {"name": "Boiling Steam Vent", "attack_bonus": 0, "damage_dice": "2d6", "flat_damage": 4, "damage_type": "Fire", "range": 10, "ap_cost": 0, "traits": ["fire"], "allowed_environments": ALL_ENVS, "save_type": "ref", "save_dc": 21, "save_damage_dice": "2d6", "save_flat_damage": 4, "action_cost": 2, "cooldown_rounds": 2},
        ],
        abilities={"construct_armor_hardness": 8},
    ))

    roster.append(make_creature(
        "codex_neithercrete_hulk_lv9.json",
        "Kiln-Fired Neithercrete Hulk (Lv9)", "NeithercreteHulk", 9,
        hp=165, ac=28, fort=21, ref=14, will=15, speed=20,
        weapons=[
            {"name": "Pneumatic Pile-Driver Fist", "attack_bonus": 21, "damage_dice": "2d12", "flat_damage": 11, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["shove"], "allowed_environments": OUTLAND_ENVS},
        ],
        abilities={"construct_armor_hardness": 10},
    ))

    roster.append(make_creature(
        "codex_clockwork_colossus_lv10.json",
        "Royal Clockwork Colossus (Lv10)", "RoyalClockworkColossus", 10,
        hp=185, ac=30, fort=23, ref=16, will=17, speed=25,
        civil_spire_legal=True,
        weapons=[
            {"name": "Steam Crusher Fist", "attack_bonus": 22, "damage_dice": "3d10", "flat_damage": 12, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["shove"], "allowed_environments": ALL_ENVS},
            {"name": "Dual Rotary Radiant Cannons", "attack_bonus": 21, "damage_dice": "3d10", "flat_damage": 8, "damage_type": "Electricity", "range": 60, "ap_cost": 0, "traits": ["radiant"], "allowed_environments": ["high_radiant", "low_radiant"]},
        ],
        abilities={"construct_armor_hardness": 12},
    ))

    roster.append(make_creature(
        "codex_mitheral_warden_lv13.json",
        "Mitheral Sovereign Warden (Lv13 PL+3 Boss)", "MitheralWarden", 13,
        hp=255, ac=34, fort=26, ref=20, will=21, speed=25,
        civil_spire_legal=True,
        weapons=[
            {"name": "Sovereign Arc-Lance Emitter", "attack_bonus": 27, "damage_dice": "3d12", "flat_damage": 13, "damage_type": "Electricity", "range": 60, "ap_cost": 0, "traits": ["radiant"], "allowed_environments": ["high_radiant", "low_radiant"]},
            {"name": "Mitheral Siege Halberd", "attack_bonus": 27, "damage_dice": "3d12", "flat_damage": 14, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["deadly_d12"], "allowed_environments": ALL_ENVS},
        ],
        abilities={"construct_armor_hardness": 15, "fast_healing": 10},
    ))

    # =========================================================================
    # 4. SPIRE CIVIL & MARTIAL HUMANOIDS (Codex §5 — Civil Spire Legality!)
    # =========================================================================
    roster.append(make_creature(
        "codex_ward_constable_lv1.json",
        "Ward Constable (Lv1)", "WardConstable", 1,
        hp=20, ac=16, fort=7, ref=6, will=6, speed=25,
        civil_spire_legal=True,
        weapons=[
            {"name": "Spire Duty Baton", "attack_bonus": 8, "damage_dice": "1d6", "flat_damage": 3, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["nonlethal"], "allowed_environments": ALL_ENVS},
        ],
        abilities={},
    ))

    roster.append(make_creature(
        "codex_syndicate_enforcer_lv2.json",
        "Syndicate Enforcer (Lv2)", "SyndicateEnforcer", 2,
        hp=32, ac=18, fort=9, ref=8, will=6, speed=25,
        civil_spire_legal=True,
        weapons=[
            {"name": "Brass Knuckledusters", "attack_bonus": 10, "damage_dice": "1d6", "flat_damage": 4, "damage_type": "B", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ALL_ENVS},
            {"name": "Utility Knife (Civil 1d4)", "attack_bonus": 10, "damage_dice": "1d4", "flat_damage": 4, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["agile", "finesse"], "allowed_environments": ALL_ENVS},
        ],
        abilities={"damage_resistance_physical": 2},
    ))

    roster.append(make_creature(
        "codex_guild_duelist_lv4.json",
        "Guild Master Duelist (Lv4)", "GuildDuelist", 4,
        hp=58, ac=22, fort=9, ref=14, will=10, speed=30,
        civil_spire_legal=True,
        weapons=[
            {"name": "Fair Steel Dueling Rapier (Civil 1d6)", "attack_bonus": 14, "damage_dice": "1d6", "flat_damage": 6, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["finesse", "deadly_d8"], "allowed_environments": ALL_ENVS},
        ],
        abilities={},
    ))

    roster.append(make_creature(
        "codex_kings_guard_footman_lv6.json",
        "King's Guard Footman (Lv6)", "KingsGuardFootman", 6,
        hp=98, ac=24, fort=16, ref=13, will=15, speed=25,
        civil_spire_legal=True, max_ap=6,
        weapons=[
            {"name": "King's Pattern Halberd", "attack_bonus": 17, "damage_dice": "2d10", "flat_damage": 8, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["versatile_p"], "allowed_environments": ALL_ENVS},
            {"name": "King's Pattern Arc Carbine", "attack_bonus": 16, "damage_dice": "2d8", "flat_damage": 5, "damage_type": "Electricity", "range": 60, "ap_cost": 1, "traits": ["radiant"], "allowed_environments": ["civil_spire", "high_radiant", "low_radiant"]},
        ],
        abilities={"damage_resistance_physical": 4},
    ))

    roster.append(make_creature(
        "codex_kings_guard_inquisitor_lv9.json",
        "King's Guard Inquisitor (Lv9)", "KingsGuardInquisitor", 9,
        hp=145, ac=29, fort=19, ref=18, will=21, speed=30,
        civil_spire_legal=True, max_ap=10,
        weapons=[
            {"name": "Niracrest Execution Blade", "attack_bonus": 22, "damage_dice": "2d10", "flat_damage": 10, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["deadly_d10"], "allowed_environments": ALL_ENVS},
            {"name": "High-Radiance Suppression Wand", "attack_bonus": 0, "damage_dice": "5d8", "flat_damage": 6, "damage_type": "Electricity", "range": 45, "ap_cost": 2, "traits": ["radiant"], "allowed_environments": ["civil_spire", "high_radiant", "low_radiant"], "save_type": "ref", "save_dc": 27, "save_damage_dice": "5d8", "save_flat_damage": 6, "action_cost": 2, "cooldown_rounds": 1},
        ],
        abilities={"damage_resistance_physical": 5, "arc_deflection_screen": True, "deflection_ap_cost": 2, "deflection_ac_bonus": 3},
    ))

    return roster


def main() -> None:
    CREATURES_DIR.mkdir(parents=True, exist_ok=True)
    roster = build_codex_roster()
    for fname, data in roster:
        (CREATURES_DIR / fname).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Generated {len(roster)} CreatureCodex adversaries (Levels 1-14, E10-compliant).")


if __name__ == "__main__":
    main()
