#!/usr/bin/env python3
"""
Clockwork Cities (E10 + Capstone Mastery) — 15-Class Roster & Capstone Generator

Generates:
  1. Missing Core Classes: Marksman & WarRider (Levels 1, 3, 4, 5, 10)
  2. Level 10 Capstone Mastery (*_lv10_capstone.json) templates for ALL 15 Core Classes
     following Rules/01_CharacterCreation/createacharacter.md Step 9 (E10 horizontal capstones).

Run:
  python Tools/testing/combat_sim/generate_e10_roster.py
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any, Dict, List

SIM_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = SIM_DIR / "templates"

ALL_15_CORE_CLASSES = [
    "chirurgeon",
    "clockworkengineer",
    "clockworkrifleman",
    "greymarketeer",
    "marksman",
    "merchant",
    "noble",
    "officer",
    "pugilist",
    "rake",
    "scholar",
    "scout",
    "soldier",
    "survivor",
    "warrider",
]


def _bump_damage_dice(dice_str: str, max_dice: int = 3) -> str:
    """Bump weapon dice by +1 die up to max_dice (E10 Item Lv 11-12 Relic Calibration = +2 Greater Striking)."""
    m = re.match(r"^(\d+)d(\d+)$", dice_str or "")
    if not m:
        return dice_str
    n, sides = int(m.group(1)), int(m.group(2))
    if n < max_dice:
        return f"{n + 1}d{sides}"
    return dice_str


def build_marksman_templates() -> List[tuple[str, Dict[str, Any]]]:
    """Build Marksman (Longbowman Creed, Tier 0 / 0-AP Martial) for Levels 1, 3, 4, 5, 10."""
    specs = [
        # lvl, hp, ac, fort, ref, will, perc, bow_atk, bow_dice, bow_flat, dagger_atk, dagger_flat, bodkin_pen, map_step, ap
        (1,  20, 18,  7,  9,  4,  7,  9, "1d8", 3,  7, 1, 3, 1, 0),
        (3,  44, 20,  9, 11,  6, 11, 11, "1d8", 3,  9, 1, 3, 1, 0),
        (4,  56, 21, 10, 12,  7, 12, 13, "2d8", 3, 10, 1, 3, 1, 0),
        (5,  68, 22, 12, 14,  8, 13, 16, "2d8", 4, 13, 2, 3, 1, 0),
        (10, 138, 29, 18, 22, 16, 19, 22, "2d8", 7, 18, 4, 6, 2, 1),
    ]
    out = []
    for lvl, hp, ac, fort, ref, will, perc, bow_atk, bow_dice, bow_flat, dag_atk, dag_flat, pen, map_step, ap in specs:
        bow_name = "Compound Longbow (Tempered Bodkin)" if lvl < 4 else (
            "+1 Striking Compound Longbow" if lvl < 10 else "+2 Striking Compound Longbow"
        )
        tpl = {
            "name": f"Marksman (Lv{lvl})",
            "archetype": "Marksman",
            "entity_type": "pc",
            "level": lvl,
            "capstone_milestones": 0,
            "hp": hp,
            "ac": ac,
            "fort": fort,
            "ref": ref,
            "will": will,
            "perception": perc,
            "speed": 25,
            "max_ap": ap,
            "status": 25,
            "civil_spire_legal": False,
            "civil_ac_penalty": -2,
            "unarmed_damage_dice": "1d4",
            "unarmed_bonus": dag_atk,
            "unarmed_flat_dmg": dag_flat,
            "unarmed_traits": ["agile", "finesse", "nonlethal"],
            "weapons": [
                {
                    "name": bow_name,
                    "attack_bonus": bow_atk,
                    "damage_dice": bow_dice,
                    "flat_damage": bow_flat,
                    "damage_type": "P",
                    "range": 100,
                    "ap_cost": 0,
                    "traits": ["deadly_d10", "propulsive", "two_hand"],
                    "allowed_environments": ["high_radiant", "low_radiant", "the_neither", "wilderness"],
                },
                {
                    "name": "Utility Knife (Civil 1d4)",
                    "attack_bonus": dag_atk,
                    "damage_dice": "1d4",
                    "flat_damage": dag_flat,
                    "damage_type": "P",
                    "range": 0,
                    "ap_cost": 0,
                    "traits": ["agile", "finesse", "versatile_s"],
                    "allowed_environments": ["civil_spire", "high_radiant", "low_radiant", "the_neither", "wilderness"],
                },
            ],
            "abilities": {
                "rapid_twin_shot": True,
                "reduced_bow_map": map_step,
                "ignore_physical_resistance": pen,
            },
        }
        out.append((f"marksman_lv{lvl}.json", tpl))
    return out


def build_warrider_templates() -> List[tuple[str, Dict[str, Any]]]:
    """Build unified WarRider templates (Levels 1, 3, 4, 5, 10).
    Stores base on-foot attack proficiency (Trained Lv1-4, Expert Lv5-10, Master Capstone).
    When simulated with --mount / --mount_a / --mount_b, combat_sim.py automatically applies
    WarRider's level-scaled Bonded War-Mount (Young/Mature/Incredible/Specialized),
    +2 Mounted Weapon Expertise, Saddleborn Reflexes, 0-action Instinctive Spur, and
    Capstone Cuirassier's Bastion.
    """
    specs = [
        # lvl, hp, ac, fort, ref, will, perc, atk_foot, dice, flat, dag_atk, dag_flat, sh_hp, sh_hard, ap
        (1,  20, 18,  7,  7,  4,  7,  6, "1d8", 4,  6, 3, 20,  5, 0),
        (3,  44, 20,  9,  9,  7,  9,  8, "1d8", 4,  8, 3, 28,  6, 0),
        (4,  56, 21, 10, 10,  8, 10, 10, "2d8", 4,  9, 3, 36,  7, 0),
        (5,  68, 22, 12, 11,  9, 11, 13, "2d8", 5, 12, 4, 40,  8, 0),
        (10, 148, 30, 20, 18, 16, 19, 19, "2d8", 7, 18, 5, 64, 10, 1),
    ]
    out = []
    for lvl, hp, ac, fort, ref, will, perc, atk, dice, flat, d_atk, d_flat, sh_hp, sh_hard, ap in specs:
        weap_name = "Cavalry Lance / Sabre" if lvl < 4 else (
            "+1 Striking Cavalry Lance / Sabre" if lvl < 10 else "+2 Striking Cavalry Lance / Sabre"
        )
        tpl = {
            "name": f"WarRider (Lv{lvl})",
            "archetype": "WarRider",
            "entity_type": "pc",
            "level": lvl,
            "capstone_milestones": 0,
            "hp": hp,
            "ac": ac,
            "fort": fort,
            "ref": ref,
            "will": will,
            "perception": perc,
            "speed": 25,
            "max_ap": ap,
            "status": 40,
            "civil_spire_legal": False,
            "civil_ac_penalty": -4,
            "unarmed_damage_dice": "1d4",
            "unarmed_bonus": d_atk,
            "unarmed_flat_dmg": d_flat,
            "unarmed_traits": ["agile", "nonlethal"],
            "weapons": [
                {
                    "name": weap_name,
                    "attack_bonus": atk,
                    "damage_dice": dice,
                    "flat_damage": flat,
                    "damage_type": "P",
                    "range": 0,
                    "ap_cost": 0,
                    "traits": ["deadly_d8", "versatile_s"],
                    "allowed_environments": ["high_radiant", "low_radiant", "the_neither", "wilderness"],
                },
                {
                    "name": "Utility Knife (Civil 1d4)",
                    "attack_bonus": d_atk,
                    "damage_dice": "1d4",
                    "flat_damage": d_flat,
                    "damage_type": "P",
                    "range": 0,
                    "ap_cost": 0,
                    "traits": ["agile", "versatile_s"],
                    "allowed_environments": ["civil_spire", "high_radiant", "low_radiant", "the_neither", "wilderness"],
                },
            ],
            "abilities": {
                "shield_block": True,
                "shield_hp": sh_hp,
                "shield_hardness": sh_hard,
            },
        }
        out.append((f"warrider_lv{lvl}.json", tpl))
    return out


# Class-specific E10 Capstone Mastery horizontal profiles (4 milestones at Level 10, zero vertical HP inflation)
CAPSTONE_PROFILES: Dict[str, Dict[str, Any]] = {
    "chirurgeon": {
        "ac_bonus": 2, "save_bumps": {"will": 2, "ref": 2}, "ap_bonus": 2, "atk_bonus": 1, "flat_bonus": 2,
        "extra_abilities": {"fast_healing": 6, "start_combat_temp_hp": 15},
        "features": ["Veteran Defensive Polish (Unarmored Expert)", "Relic Surgical Rig (+2 AP)", "Capstone: Galvanic Ward Surge", "Institutional Medical Mastery"],
    },
    "clockworkengineer": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "ref": 2}, "ap_bonus": 2, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"start_combat_temp_hp": 25, "ignore_physical_resistance": 5},
        "features": ["Veteran Defensive Polish (Medium Armor Expert)", "Relic Calibration: Era 1 Overdrive Core (+2 AP)", "Capstone: Deflective Mesh + Boost Modulation", "Guild Master Charter"],
    },
    "clockworkrifleman": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "will": 2}, "ap_bonus": 1, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"ignore_physical_resistance": 5},
        "features": ["Veteran Defensive Polish (Armor Expert)", "Capstone: Legendary Cartridge Marksmanship (+2 Atk)", "Relic Calibration: Item Lv 12 Masterwork Barrel", "Military Snipers Commendation"],
    },
    "greymarketeer": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "will": 2}, "ap_bonus": 1, "atk_bonus": 1, "flat_bonus": 3,
        "retainer_bonus": 1,
        "extra_abilities": {"start_combat_temp_hp": 10},
        "features": ["Veteran Defensive Polish (Light Armor Expert)", "Institutional Mastery (+1 Syndicate Retainer)", "Capstone: Master Fence & Counter-Ambush", "Relic Calibration: Concealed Vault Kit"],
    },
    "marksman": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "ref": 2}, "ap_bonus": 0, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"ignore_physical_resistance": 10, "reduced_bow_map": 2, "rapid_twin_shot": True},
        "features": ["Veteran Defensive Polish (Armor Expert + Juggernaut)", "Capstone: Bow & Crossbow Legend (+2 Atk, Greater Spec)", "Capstone: Unbroken Hail & Supreme Fletcher (AP 10)", "Relic Calibration: Era 1 Steel-Prod Bow"],
    },
    "merchant": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "ref": 2}, "ap_bonus": 1, "atk_bonus": 1, "flat_bonus": 2,
        "retainer_bonus": 1,
        "extra_abilities": {"start_combat_temp_hp": 12},
        "features": ["Veteran Defensive Polish", "Institutional Mastery (+1 Armed Retainer, Wall Syndicate)", "Relic Calibration: Royal Decree Ordnance Pack", "Capstone: Lucrative Directive"],
    },
    "noble": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "ref": 2}, "ap_bonus": 1, "atk_bonus": 2, "flat_bonus": 3,
        "retainer_bonus": 1,
        "extra_abilities": {"start_combat_temp_hp": 12},
        "features": ["Veteran Defensive Polish", "Institutional Mastery (+1 Household Retainer)", "Capstone: Sovereign Duelist", "Relic Calibration: Masterwork Aither Regalia"],
    },
    "officer": {
        "ac_bonus": 2, "save_bumps": {"ref": 2, "will": 2}, "ap_bonus": 1, "atk_bonus": 2, "flat_bonus": 3,
        "retainer_bonus": 1,
        "extra_abilities": {"start_combat_temp_hp": 15},
        "features": ["Veteran Defensive Polish (Armor Expert)", "Institutional Mastery (+1 Sworn Escort Retainer)", "Capstone: Supreme Battlefield Command", "Relic Calibration: Regimental Decree Arms"],
    },
    "pugilist": {
        "ac_bonus": 2, "save_bumps": {"will": 2, "fort": 2}, "ap_bonus": 1, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"damage_resistance_physical": 5, "start_combat_temp_hp": 15},
        "features": ["Veteran Defensive Polish (Unarmored Master)", "Capstone: Iron-Knuckle Mastery (+2 Atk, Phys Res 5)", "Relic Calibration: Mitheral-Weighted Wraps", "Underworld Champion Renown"],
    },
    "rake": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "will": 2}, "ap_bonus": 0, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"quickened_strike": True},
        "features": ["Veteran Defensive Polish (Light Armor Expert)", "Capstone: Duelist's Flourish (Quickened Strike)", "Relic Calibration: Masterwork Salon Blade", "High Society Infamy"],
    },
    "scholar": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "ref": 2}, "ap_bonus": 2, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"ignore_physical_resistance": 10, "start_combat_temp_hp": 15},
        "features": ["Veteran Defensive Polish", "Relic Calibration: Era 1 Analytical Telemetry Core (+2 AP)", "Capstone: Structural Weakness Bypass (10 Res)", "Collegium Fellow Chair"],
    },
    "scout": {
        "ac_bonus": 2, "save_bumps": {"will": 2, "ref": 2}, "ap_bonus": 0, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"ignore_physical_resistance": 5, "rapid_twin_shot": True},
        "features": ["Veteran Defensive Polish (Armor Expert)", "Capstone: Apex Outland Hunter (+2 Atk, Twin Shot)", "Relic Calibration: Mitheral-Limb Warbow", "Frontier Ranger Charter"],
    },
    "soldier": {
        "ac_bonus": 2, "save_bumps": {"ref": 2, "will": 2}, "ap_bonus": 0, "atk_bonus": 2, "flat_bonus": 4,
        "extra_abilities": {"damage_resistance_physical": 5, "start_combat_temp_hp": 20},
        "features": ["Veteran Defensive Polish (Heavy Armor Master)", "Capstone: Legendary Weapon Mastery (+2 Atk, Greater Spec)", "Capstone: Savage Onslaught (+20 Temp HP, Phys Res 5)", "Relic Calibration: Item Lv 12 Mitheral Plate"],
    },
    "survivor": {
        "ac_bonus": 2, "save_bumps": {"fort": 2, "will": 2}, "ap_bonus": 0, "atk_bonus": 2, "flat_bonus": 4,
        "extra_abilities": {"ignore_physical_resistance": 5, "start_combat_temp_hp": 15},
        "features": ["Veteran Defensive Polish (Light Armor Master)", "Capstone: Master Opportunist (+2 Atk, +4 Precision)", "Relic Calibration: Concealed Mitheral Stiletto", "Warrens Legend"],
    },
    "warrider": {
        "ac_bonus": 2, "save_bumps": {"ref": 2, "will": 2}, "ap_bonus": 0, "atk_bonus": 2, "flat_bonus": 3,
        "extra_abilities": {"start_combat_temp_hp": 15},
        "features": ["Veteran Defensive Polish (Heavy Armor Expert + Saddle Evasion)", "Capstone: Weapon Mastery (+2 Mounted Doctrine Legend) & Cuirassier Bastion", "Capstone: Specialized Bonded War-Mount & Supreme Cavalier", "Relic Calibration: Item Lv 12 Mitheral Lance/Sabre & Heavy Shield"],
    },
}


def build_capstone_from_lv10(cls_key: str) -> Dict[str, Any]:
    lv10_path = TEMPLATES_DIR / f"{cls_key}_lv10.json"
    base = json.loads(lv10_path.read_text(encoding="utf-8"))
    prof = CAPSTONE_PROFILES[cls_key]

    cap = copy.deepcopy(base)
    cap["name"] = f"{base['archetype']} (Lv10 Capstone)"
    cap["entity_type"] = "pc"
    cap["level"] = 10
    cap["capstone_milestones"] = 4
    cap["capstone_features"] = prof["features"]

    # Veteran Defensive Polish (AC + lagging saves; HP remains capped at Level 10!)
    cap["ac"] = base["ac"] + prof["ac_bonus"]
    if "outland_ac" in cap:
        cap["outland_ac"] = cap["outland_ac"] + prof["ac_bonus"]
    for save_k, bump in prof["save_bumps"].items():
        cap[save_k] = base[save_k] + bump

    # Relic Calibration AP bump if applicable
    cap["max_ap"] = base["max_ap"] + prof.get("ap_bonus", 0)

    # Weapon Mastery / Relic Calibration on non-civil weapons (Civil Spire 1d4/1d6 laws remain respected!)
    atk_b = prof.get("atk_bonus", 0)
    flat_b = prof.get("flat_bonus", 0)
    cap["unarmed_bonus"] = base["unarmed_bonus"] + atk_b
    cap["unarmed_flat_dmg"] = base["unarmed_flat_dmg"] + (flat_b if cls_key == "pugilist" else min(2, flat_b))

    for w_list_key in ("weapons", "outland_weapons"):
        if w_list_key not in cap:
            continue
        for w in cap[w_list_key]:
            if w.get("save_type") and w.get("save_dc"):
                w["save_dc"] += 2
            else:
                w["attack_bonus"] = w.get("attack_bonus", 0) + atk_b
                w["flat_damage"] = w.get("flat_damage", 0) + flat_b
                # Never inflate Civil Spire 1d4/1d6 mundane weapons' dice!
                is_civil_only = w.get("allowed_environments") == ["civil_spire"] or "Civil 1d" in w.get("name", "")
                if not is_civil_only and w.get("damage_dice"):
                    w["damage_dice"] = _bump_damage_dice(w["damage_dice"], max_dice=3)
                    if "+2 Striking" in w.get("name", "") and "Greater" not in w.get("name", ""):
                        w["name"] = w["name"].replace("+2 Striking", "+2 Greater Striking")

    # Abilities & Capstone horizontal perks
    ab = cap.setdefault("abilities", {})
    for k, v in prof.get("extra_abilities", {}).items():
        if isinstance(v, int) and isinstance(ab.get(k), int):
            ab[k] = max(ab[k], v)
        else:
            ab[k] = v

    if prof.get("retainer_bonus") and ab.get("armed_retainers"):
        ab["retainer_count"] = ab.get("retainer_count", 2) + prof["retainer_bonus"]
        ab["retainer_hp"] = ab.get("retainer_hp", 40) + 15
        ab["retainer_attack"] = ab.get("retainer_attack", 14) + 2

    if "mount_bonus" in prof and isinstance(ab.get("bonded_mount"), dict):
        mb = prof["mount_bonus"]
        ab["bonded_mount"]["hp"] += mb["hp"]
        ab["bonded_mount"]["attack"] += mb["attack"]
        ab["bonded_mount"]["flat_damage"] += mb["flat_damage"]
        if mb.get("bump_dice"):
            ab["bonded_mount"]["damage_dice"] = _bump_damage_dice(ab["bonded_mount"]["damage_dice"], max_dice=5)

    return cap


def main() -> None:
    TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    written = 0

    for fname, data in build_marksman_templates() + build_warrider_templates():
        (TEMPLATES_DIR / fname).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        written += 1

    for cls_key in ALL_15_CORE_CLASSES:
        cap_data = build_capstone_from_lv10(cls_key)
        out_path = TEMPLATES_DIR / f"{cls_key}_lv10_capstone.json"
        out_path.write_text(json.dumps(cap_data, indent=2) + "\n", encoding="utf-8")
        written += 1

    print(f"[OK] Generated {written} E10 templates (Marksman Lv1-10, unified WarRider Lv1-10, and all 15 Capstone profiles).")


if __name__ == "__main__":
    main()
