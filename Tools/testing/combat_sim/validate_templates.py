"""
Template Validator Script for Clockwork Cities Combat Simulator (E10 + Capstone Edition)
Scans all JSON files in templates/ and creatures/ to ensure schema compliance,
E10 level caps (PC/NPC Lv 1-10 + Capstone Mastery; Creatures Lv 1-14 PL+4 cap),
valid dice strings, environment tagging, and attribute bounds.
"""

import json
import re
import sys
from pathlib import Path

DICE_REGEX = re.compile(r"^[0-9]+d[0-9]+$")
ALLOWED_ENVS = {"civil_spire", "high_radiant", "low_radiant", "the_neither", "wilderness"}
REQUIRED_FIELDS = [
    "name", "archetype", "level", "hp", "ac", "fort", "ref", "will",
    "speed", "max_ap", "status", "civil_spire_legal", "civil_ac_penalty",
    "unarmed_damage_dice", "unarmed_bonus", "unarmed_flat_dmg",
    "weapons", "abilities"
]

E10_PC_MAX_LEVEL = 10
E10_CREATURE_MAX_LEVEL = 14


def validate_file(path: Path, is_creature: bool = False) -> list:
    errors = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        return [f"JSON Parse Error: {e}"]

    # Required top-level fields
    for field in REQUIRED_FIELDS:
        if field not in data:
            errors.append(f"Missing required field: '{field}'")

    # E10 level cap & Capstone validation
    entity_type = data.get("entity_type", "creature" if is_creature else "pc")
    max_lvl = E10_CREATURE_MAX_LEVEL if (is_creature or entity_type == "creature") else E10_PC_MAX_LEVEL
    lvl = data.get("level")
    if lvl is not None:
        if not isinstance(lvl, int) or not (1 <= lvl <= max_lvl):
            kind = "Creature/Adversary" if max_lvl == E10_CREATURE_MAX_LEVEL else "PC/NPC (E10)"
            errors.append(f"{kind} level must be 1-{max_lvl}, got {lvl}")

    capstone = data.get("capstone_milestones", 0)
    if capstone is not None:
        if not isinstance(capstone, int) or not (0 <= capstone <= 6):
            errors.append(f"capstone_milestones must be 0-6, got {capstone}")
        elif capstone > 0 and lvl != 10:
            errors.append(f"capstone_milestones ({capstone}) only valid at Level 10, got level {lvl}")

    if "hp" in data and data["hp"] <= 0:
        errors.append(f"HP must be > 0, got {data['hp']}")
    if "ac" in data and data["ac"] < 10:
        errors.append(f"AC must be >= 10, got {data['ac']}")
    if "speed" in data and data["speed"] <= 0:
        errors.append(f"Speed must be > 0, got {data['speed']}")

    # Unarmed dice format
    if "unarmed_damage_dice" in data and not DICE_REGEX.match(data["unarmed_damage_dice"]):
        errors.append(f"Invalid unarmed dice format: '{data['unarmed_damage_dice']}'")

    # Weapons validation
    weapons = data.get("weapons", [])
    if not isinstance(weapons, list):
        errors.append("'weapons' must be a list")
    else:
        for idx, w in enumerate(weapons):
            w_name = w.get("name", f"Weapon #{idx}")
            if "damage_dice" in w and not DICE_REGEX.match(w["damage_dice"]):
                errors.append(f"{w_name}: Invalid damage dice '{w['damage_dice']}'")
            if w.get("save_damage_dice") and not DICE_REGEX.match(w["save_damage_dice"]):
                errors.append(f"{w_name}: Invalid save_damage_dice '{w['save_damage_dice']}'")
            envs = w.get("allowed_environments", [])
            for env in envs:
                if env not in ALLOWED_ENVS:
                    errors.append(f"{w_name}: Unknown environment '{env}'")
            # Enforce Spire Weapon Law on PC templates (only 1d4 knife or 1d6 mundane dueling blade in civil_spire; Pugilist fists exempt)
            if not is_creature and entity_type == "pc" and "civil_spire" in envs:
                arch = data.get("archetype", "")
                dice = w.get("damage_dice", "")
                if arch != "Pugilist" and not w.get("save_type") and not w.get("is_bombardier"):
                    if dice and not dice.startswith(("1d4", "1d6")):
                        errors.append(f"{w_name}: Civil Spire weapon law violation ({dice}; max 1d4 knife or 1d6 mundane dueling blade)")

    # Bonded mount validation (WarRider)
    mount = data.get("abilities", {}).get("bonded_mount")
    if isinstance(mount, dict):
        if mount.get("hp", 0) <= 0:
            errors.append("abilities.bonded_mount.hp must be > 0")
        m_dice = mount.get("damage_dice", "")
        if m_dice and not DICE_REGEX.match(m_dice):
            errors.append(f"abilities.bonded_mount.damage_dice invalid: '{m_dice}'")

    return errors


def main():
    root = Path(__file__).resolve().parent
    targets = [
        (root / "templates", False),
        (root / "creatures", True),
    ]

    total_files = 0
    passed = 0
    failed = 0

    print("=" * 65)
    print("VALIDATING COMBAT SIMULATOR TEMPLATES (E10 + CAPSTONE)")
    print("=" * 65)

    for d, is_creature in targets:
        if not d.exists():
            continue
        for p in sorted(d.glob("*.json")):
            total_files += 1
            errs = validate_file(p, is_creature=is_creature)
            if errs:
                failed += 1
                print(f"[FAIL] {d.name}/{p.name}:")
                for err in errs:
                    print(f"       - {err}")
            else:
                passed += 1

    print("-" * 65)
    print(f"Total Scanned: {total_files} | Passed: {passed} | Failed: {failed}")
    if failed == 0:
        print("ALL TEMPLATES VALIDATED SUCCESSFULLY!")
    print("=" * 65)
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
