#!/usr/bin/env python3
"""
Clockwork Cities — Playtest Encounter & Current-Rules Combat Validator

Runs Monte Carlo simulations of the 12 new playtest encounters
(rpg_developer/play_test/00_Playtest_Encounters_Lv2_and_Lv6.txt) against
balanced 4-PC parties built with the CURRENT ruleset:
  - 8 base HP across all heritages (+2 Orc Cellular Density)
  - 12-Point Edge budget (2-pt Bonus Feat Edge removed)
  - Quality = Equipment Type / Item = Enhancements (+1, +1 Striking, +1 Armor)
  - 3-Tier Wound Threshold tracking (Regular / Critical / Mortal)

Usage:
  python Tools/testing/combat_sim/run_playtest_validation.py --iters 100
"""

from __future__ import annotations

import argparse
import json
import random
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple

from run_group_combat_sim import GroupCombatSim

# ---------------------------------------------------------------------------
# CURRENT-RULES 4-PC PLAYTEST PARTIES (Lv 2 & Lv 6)
# Matching rpg_developer/play_test/: Soldier, Clockwork Rifleman, Chirurgeon, Noble
# ---------------------------------------------------------------------------
PARTY_LV2: List[Dict] = [
    {
        "name": "Soldier (Lv2)",
        "archetype": "Soldier",
        "level": 2,
        "hp": 36,
        "ac": 17,
        "fort": 9,
        "ref": 7,
        "will": 5,
        "speed": 25,
        "max_ap": 0,
        "status": 30,
        "civil_spire_legal": False,
        "civil_ac_penalty": -2,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 10,
        "unarmed_flat_dmg": 4,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "+1 Broadsword (Q2)", "attack_bonus": 11, "damage_dice": "1d8", "flat_damage": 4, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["versatile_p"], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "Shortbow (Q1)", "attack_bonus": 7, "damage_dice": "1d6", "flat_damage": 0, "damage_type": "P", "range": 60, "ap_cost": 0, "traits": ["closing_shot"], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "Utility Knife", "attack_bonus": 10, "damage_dice": "1d4", "flat_damage": 4, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ["civil_spire"]},
        ],
        "abilities": {"shield_block": True, "shield_hardness": 3, "shield_hp": 12, "shield_raised_ac_bonus": 1},
        "entity_type": "pc",
    },
    {
        "name": "Clockwork Rifleman (Lv2)",
        "archetype": "Clockwork Rifleman",
        "level": 2,
        "hp": 30,
        "ac": 18,
        "fort": 8,
        "ref": 10,
        "will": 5,
        "speed": 25,
        "max_ap": 4,
        "status": 40,
        "civil_spire_legal": False,
        "civil_ac_penalty": -2,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 8,
        "unarmed_flat_dmg": 0,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "+1 Service Arc Rifle (Q6)", "attack_bonus": 11, "damage_dice": "1d10", "flat_damage": 1, "damage_type": "E", "range": 70, "ap_cost": 2, "traits": ["fatal_d12"], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "Standard Crossbow (Q3)", "attack_bonus": 10, "damage_dice": "1d8", "flat_damage": 0, "damage_type": "P", "range": 120, "ap_cost": 0, "traits": [], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "Utility Knife", "attack_bonus": 8, "damage_dice": "1d4", "flat_damage": 0, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ["civil_spire"]},
        ],
        "abilities": {},
        "entity_type": "pc",
    },
    {
        "name": "Chirurgeon (Lv2)",
        "archetype": "Chirurgeon",
        "level": 2,
        "hp": 30,
        "ac": 18,
        "fort": 8,
        "ref": 8,
        "will": 5,
        "speed": 25,
        "max_ap": 5,
        "status": 40,
        "civil_spire_legal": True,
        "civil_ac_penalty": 0,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 6,
        "unarmed_flat_dmg": 0,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "Acid Vial (0 AP)", "attack_bonus": 6, "damage_dice": "1d6", "flat_damage": 1, "damage_type": "A", "range": 20, "ap_cost": 0, "traits": [], "allowed_environments": ["high_radiant", "low_radiant", "the_neither", "civil_spire"]},
            {"name": "Scalpel", "attack_bonus": 6, "damage_dice": "1d4", "flat_damage": 0, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ["civil_spire", "high_radiant", "low_radiant", "the_neither"]},
        ],
        "abilities": {"chirurgeon_drone": True, "int_mod": 4, "wis_mod": 1, "drone_interceptions": 4},
        "entity_type": "pc",
    },
    {
        "name": "Noble (Lv2)",
        "archetype": "Noble",
        "level": 2,
        "hp": 28,
        "ac": 18,
        "fort": 5,
        "ref": 6,
        "will": 6,
        "speed": 25,
        "max_ap": 3,
        "status": 70,
        "civil_spire_legal": True,
        "civil_ac_penalty": 0,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 6,
        "unarmed_flat_dmg": 0,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "Fair Steel Rapier", "attack_bonus": 6, "damage_dice": "1d6", "flat_damage": 0, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d8"], "allowed_environments": ["civil_spire", "high_radiant", "low_radiant", "the_neither"]},
            {"name": "Commercial Vitriol Ampoule", "attack_bonus": 6, "damage_dice": "1d6", "flat_damage": 1, "damage_type": "A", "range": 20, "ap_cost": 0, "traits": [], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
        ],
        "abilities": {"directive_bonus": 1},
        "entity_type": "pc",
    },
]

PARTY_LV6: List[Dict] = [
    {
        "name": "Soldier (Lv6)",
        "archetype": "Soldier",
        "level": 6,
        "hp": 104,
        "ac": 25,
        "fort": 14,
        "ref": 12,
        "will": 12,
        "speed": 30,
        "max_ap": 0,
        "status": 30,
        "civil_spire_legal": False,
        "civil_ac_penalty": -4,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 14,
        "unarmed_flat_dmg": 4,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "+1 Striking Broadsword (Q2)", "attack_bonus": 17, "damage_dice": "2d8", "flat_damage": 4, "damage_type": "S", "range": 0, "ap_cost": 0, "traits": ["versatile_p"], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "+1 Striking Hand Crossbow (Q3)", "attack_bonus": 15, "damage_dice": "2d6", "flat_damage": 0, "damage_type": "P", "range": 60, "ap_cost": 0, "traits": ["closing_shot"], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "Utility Knife", "attack_bonus": 14, "damage_dice": "1d4", "flat_damage": 4, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ["civil_spire"]},
        ],
        "abilities": {"shield_block": True, "shield_hardness": 3, "shield_hp": 12, "shield_raised_ac_bonus": 2},
        "entity_type": "pc",
    },
    {
        "name": "Clockwork Rifleman (Lv6)",
        "archetype": "Clockwork Rifleman",
        "level": 6,
        "hp": 86,
        "ac": 24,
        "fort": 13,
        "ref": 14,
        "will": 12,
        "speed": 25,
        "max_ap": 7,
        "status": 40,
        "civil_spire_legal": False,
        "civil_ac_penalty": -2,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 12,
        "unarmed_flat_dmg": 0,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "+1 Striking Heavy Arc Arquebus (Q7)", "attack_bonus": 17, "damage_dice": "2d8", "flat_damage": 2, "damage_type": "E", "range": 150, "ap_cost": 2, "traits": ["fatal_d12"], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "+1 Striking Heavy Crossbow (Q4)", "attack_bonus": 17, "damage_dice": "2d10", "flat_damage": 0, "damage_type": "P", "range": 120, "ap_cost": 0, "traits": [], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
            {"name": "Utility Knife", "attack_bonus": 12, "damage_dice": "1d4", "flat_damage": 0, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ["civil_spire"]},
        ],
        "abilities": {},
        "entity_type": "pc",
    },
    {
        "name": "Chirurgeon (Lv6)",
        "archetype": "Chirurgeon",
        "level": 6,
        "hp": 86,
        "ac": 22,
        "fort": 13,
        "ref": 13,
        "will": 10,
        "speed": 25,
        "max_ap": 6,
        "status": 40,
        "civil_spire_legal": True,
        "civil_ac_penalty": 0,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 11,
        "unarmed_flat_dmg": 0,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "Micro-Drone Solvent Swarm (0 AP)", "attack_bonus": 12, "damage_dice": "2d6", "flat_damage": 2, "damage_type": "A", "range": 30, "ap_cost": 0, "traits": [], "allowed_environments": ["high_radiant", "low_radiant", "the_neither", "civil_spire"]},
            {"name": "+1 Striking Scalpel", "attack_bonus": 12, "damage_dice": "2d4", "flat_damage": 0, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["agile"], "allowed_environments": ["civil_spire", "high_radiant", "low_radiant", "the_neither"]},
        ],
        "abilities": {"chirurgeon_drone": True, "int_mod": 4, "wis_mod": 2, "drone_interceptions": 12},
        "entity_type": "pc",
    },
    {
        "name": "Noble (Lv6)",
        "archetype": "Noble",
        "level": 6,
        "hp": 74,
        "ac": 22,
        "fort": 11,
        "ref": 14,
        "will": 12,
        "speed": 30,
        "max_ap": 5,
        "status": 70,
        "civil_spire_legal": True,
        "civil_ac_penalty": 0,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": 11,
        "unarmed_flat_dmg": 0,
        "unarmed_traits": ["agile", "nonlethal"],
        "weapons": [
            {"name": "+1 Striking Rapier", "attack_bonus": 12, "damage_dice": "2d6", "flat_damage": 0, "damage_type": "P", "range": 0, "ap_cost": 0, "traits": ["deadly_d8"], "allowed_environments": ["civil_spire", "high_radiant", "low_radiant", "the_neither"]},
            {"name": "Commercial Vitriol Ampoule (x2)", "attack_bonus": 12, "damage_dice": "2d6", "flat_damage": 2, "damage_type": "A", "range": 20, "ap_cost": 0, "traits": [], "allowed_environments": ["high_radiant", "low_radiant", "the_neither"]},
        ],
        "abilities": {"directive_bonus": 1},
        "entity_type": "pc",
    },
]


def make_foe(name: str, lv: int, hp: int, ac: int, fort: int, ref: int, will: int, speed: int,
             atk: int, dice: str, flat: int, rng: int = 0, hardness: int = 0, ap: int = 0) -> Dict:
    return {
        "name": name,
        "archetype": "Adversary",
        "level": lv,
        "hp": hp,
        "ac": ac,
        "fort": fort,
        "ref": ref,
        "will": will,
        "speed": speed,
        "max_ap": ap,
        "status": 0,
        "civil_spire_legal": True,
        "civil_ac_penalty": 0,
        "unarmed_damage_dice": "1d4",
        "unarmed_bonus": max(1, atk - 2),
        "unarmed_flat_dmg": max(0, flat - 1),
        "unarmed_traits": ["agile"],
        "weapons": [{
            "name": f"{name} Primary",
            "attack_bonus": atk,
            "damage_dice": dice,
            "flat_damage": flat,
            "damage_type": "P",
            "range": rng,
            "ap_cost": 0,
            "traits": [],
            "allowed_environments": ["civil_spire", "high_radiant", "low_radiant", "the_neither"],
        }],
        "abilities": {"hardness": hardness} if hardness else {},
        "entity_type": "creature",
    }


ENCOUNTERS: List[Tuple[str, int, str, List[Dict]]] = [
    # Level 2
    ("L2-C1 Easy   (60 XP) Sump-Drain Scavengers", 2, "the_neither", [
        make_foe("Sump Crawler", 0, 16, 15, 7, 6, 3, 25, 7, "1d6", 2),
    ] * 3),
    ("L2-C2 Medium (80 XP) Fungal Scorpion Nest", 2, "the_neither", [
        make_foe("Fungal Scorpion", 1, 22, 17, 8, 7, 4, 30, 9, "1d6", 3),
        make_foe("Fungal Scorpion", 1, 22, 17, 8, 7, 4, 30, 9, "1d6", 3),
        make_foe("Sump Crawler", 0, 16, 15, 7, 6, 3, 25, 7, "1d6", 2),
    ]),
    ("L2-C3 Hard  (120 XP) Lower Neither Pack-Hunt", 2, "the_neither", [
        make_foe("Neither-Whorl Wolf", 3, 46, 19, 10, 11, 7, 40, 12, "1d10", 5),
        make_foe("Sump-Hound", 1, 20, 16, 7, 8, 4, 35, 8, "1d6", 3),
        make_foe("Sump-Hound", 1, 20, 16, 7, 8, 4, 35, 8, "1d6", 3),
    ]),
    ("L2-B1 Easy   (60 XP) Alleyway Toll-Takers", 2, "civil_spire", [
        make_foe("Slum Cutpurse", 0, 15, 15, 5, 7, 4, 25, 7, "1d4", 2),
    ] * 3),
    ("L2-B2 Medium (80 XP) Peasant-Path Highwaymen", 2, "the_neither", [
        make_foe("Outland Footpad", 1, 21, 17, 7, 7, 5, 25, 8, "1d6", 3),
        make_foe("Outland Footpad", 1, 21, 17, 7, 7, 5, 25, 8, "1d6", 3),
        make_foe("Scrap-Spotter", 0, 14, 15, 5, 7, 6, 25, 7, "1d6", 1, rng=50),
    ]),
    ("L2-B3 Hard  (120 XP) Syndicate Smuggling Crew", 2, "low_radiant", [
        make_foe("Enforcer Captain", 3, 48, 20, 11, 8, 8, 25, 12, "1d8", 5),
        make_foe("Syndicate Cutthroat", 1, 19, 17, 5, 9, 5, 25, 9, "1d6", 3),
        make_foe("Syndicate Cutthroat", 1, 19, 17, 5, 9, 5, 25, 9, "1d6", 3),
    ]),
    # Level 6
    ("L6-C1 Easy   (60 XP) Malfunctioning Vault Patrol", 6, "high_radiant", [
        make_foe("Clockwork Sentinel", 4, 55, 21, 12, 9, 8, 25, 14, "2d6", 5, hardness=5),
        make_foe("Clockwork Sentinel", 4, 55, 21, 12, 9, 8, 25, 14, "2d6", 5, hardness=5),
        make_foe("Maintenance Drone", 2, 28, 18, 8, 10, 5, 25, 10, "1d6", 3, hardness=3),
        make_foe("Maintenance Drone", 2, 28, 18, 8, 10, 5, 25, 10, "1d6", 3, hardness=3),
    ]),
    ("L6-C2 Medium (80 XP) Neither-Fog Hunting Pack", 6, "the_neither", [
        make_foe("Dire Sump-Wolf", 5, 78, 22, 14, 13, 10, 40, 15, "2d8", 7),
        make_foe("Dire Sump-Wolf", 5, 78, 22, 14, 13, 10, 40, 15, "2d8", 7),
        make_foe("Whorl Stalker", 4, 58, 21, 11, 13, 9, 35, 14, "2d6", 5),
    ]),
    ("L6-C3 Hard  (120 XP) Zone-Rim Storm Drake & Pack", 6, "low_radiant", [
        make_foe("Neither Storm Drake", 7, 115, 25, 16, 17, 13, 50, 18, "2d10", 7),
        make_foe("Dire Sump-Wolf", 5, 78, 22, 14, 13, 10, 40, 15, "2d8", 7),
        make_foe("Dire Sump-Wolf", 5, 78, 22, 14, 13, 10, 40, 15, "2d8", 7),
    ]),
    ("L6-B1 Easy   (60 XP) Dockside Hijackers", 6, "high_radiant", [
        make_foe("Outland Raider", 4, 58, 21, 12, 10, 9, 25, 14, "1d8", 6),
    ] * 3),
    ("L6-B2 Medium (80 XP) Rail-Line Brigand Ambush", 6, "low_radiant", [
        make_foe("Brigand Sergeant", 6, 94, 24, 15, 12, 13, 25, 17, "2d10", 7),
        make_foe("Brigand Crossbowman", 4, 52, 21, 10, 13, 9, 25, 14, "1d8", 4, rng=100),
        make_foe("Brigand Crossbowman", 4, 52, 21, 10, 13, 9, 25, 14, "1d8", 4, rng=100),
    ]),
    ("L6-B3 Hard  (120 XP) Rogue Mercenary Kill-Team", 6, "high_radiant", [
        make_foe("Disgraced Rifleman-Capt", 7, 110, 25, 15, 17, 14, 25, 19, "2d10", 5, rng=70, ap=5),
        make_foe("Merc Trench-Breaker", 5, 82, 23, 14, 11, 11, 25, 16, "2d10", 6),
        make_foe("Syndicate Infiltrator", 5, 68, 23, 10, 15, 12, 30, 15, "2d6", 5),
    ]),
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate the 12 Clockwork Cities playtest encounters.")
    parser.add_argument("--iters", type=int, default=100, help="Iterations per encounter (default: 100)")
    parser.add_argument("--seed", type=int, default=42, help="RNG seed for reproducibility")
    parser.add_argument("--no-chirurgeon", action="store_true", help="Disable Chirurgeon drone healing/DR to test raw lethality")
    args = parser.parse_args()
    random.seed(args.seed)

    mode_str = "NO CHIRURGEON HEALING (Raw Lethality)" if args.no_chirurgeon else "WITH CHIRURGEON (Full Party Support)"
    print("=" * 88)
    print(f"  CLOCKWORK CITIES PLAYTEST ENCOUNTER VALIDATION ({args.iters} iters/encounter)")
    print(f"  Party: Soldier + Clockwork Rifleman + Chirurgeon + Noble | {mode_str}")
    print("=" * 88)
    print(f"  {'Encounter':<48} {'Env':<12} {'Win%':>5} {'Rds':>5} {'AvgHP%':>7} {'Crit%':>6}")
    print("  " + "-" * 84)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        party_paths: Dict[int, List[str]] = {2: [], 6: []}
        for lv, party in ((2, PARTY_LV2), (6, PARTY_LV6)):
            for idx, pc in enumerate(party):
                pc_copy = dict(pc)
                if args.no_chirurgeon and pc_copy["archetype"] == "Chirurgeon":
                    pc_copy["archetype"] = "Survivor"
                    pc_copy["abilities"] = {}
                p = tmp_path / f"pc_lv{lv}_{idx}.json"
                p.write_text(json.dumps(pc_copy), encoding="utf-8")
                party_paths[lv].append(str(p))

        for label, lv, env, foes in ENCOUNTERS:
            foe_paths = []
            for idx, f in enumerate(foes):
                p = tmp_path / f"foe_{idx}.json"
                p.write_text(json.dumps(f), encoding="utf-8")
                foe_paths.append(str(p))

            wins = 0
            total_rds = 0
            total_hp_pct = 0.0
            crit_fights = 0
            for _ in range(args.iters):
                sim = GroupCombatSim(party_paths[lv], foe_paths, env=env, initial_distance=40)
                res = sim.run_battle()
                if res["victory"]:
                    wins += 1
                total_rds += res["rounds"]
                hp_pct = 100.0 * max(0.0, res.get("pc_hp_pct", 0.0))
                total_hp_pct += hp_pct
                if hp_pct <= 50.0 or not res["victory"]:
                    crit_fights += 1

            win_rate = 100.0 * wins / args.iters
            avg_rds = total_rds / args.iters
            avg_hp = total_hp_pct / args.iters
            crit_rate = 100.0 * crit_fights / args.iters
            print(f"  {label:<48} {env:<12} {win_rate:>4.0f}% {avg_rds:>5.1f} {avg_hp:>6.1f}% {crit_rate:>5.0f}%")

    print("=" * 88)


if __name__ == "__main__":
    main()
