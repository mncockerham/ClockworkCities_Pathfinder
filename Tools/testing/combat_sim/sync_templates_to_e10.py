#!/usr/bin/env python3
"""
Clockwork Cities (E10 + Capstone Mastery) — Full Template Synchronization & Audit Tool

Brings ALL existing templates in Tools/testing/combat_sim/templates/ into strict alignment
with current E10 canon:
  1. Weapon Dice & E10 Retail Striking Cap:
     - Lv 1-3: 1 weapon die (no Striking rune yet)
     - Lv 4-10 (Standard Retail): 2 weapon dice (+1/+2 Striking; Item Lv <= 10 cap)
     - Lv 10 Capstone: 3 weapon dice (+2 Greater Striking; Item Lv 11-12 Relic)
  2. Canonical Active Surge AP Pools (AISummary/10_Magic.md + createacharacter.md):
     - AP = INT Mod + Class Base AP + Level Scaling (with pulse-test variant floor preserved)
     - Scholar Arc Resonator uses tagged 2 AP cost per 10_Magic.md
  3. Canonical HP Fixes:
     - Officer updated from 8+CON to 10+CON (Classes/Core/Officer.md)
     - Scholar pulse variants Lv5 HP aligned to 53 HP (matching scholar_lv5.json)
  4. Canonical 0-100 Social Status Scale (AISummary/World/06_SocialStatus.md)
  5. Civil Spire Weapon Law Compliance:
     - Fixes illegal 2d6/3d6 clubs/shortswords in civil_spire on Soldier variants

Run:
  python Tools/testing/combat_sim/sync_templates_to_e10.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, Tuple

SIM_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = SIM_DIR / "templates"

DICE_RE = re.compile(r"^(\d+)d(\d+)$")

# Canonical 0-100 Social Status baselines per archetype
STATUS_0_100: Dict[str, int] = {
    "Chirurgeon": 48,
    "ClockworkEngineer": 38,
    "ClockworkRifleman": 32,
    "GreyMarketeer": 25,
    "Marksman": 25,
    "Merchant": 82,
    "Merchant_Fortitude": 82,
    "Merchant_NeitherFire": 82,
    "Merchant_Reflex": 82,
    "Merchant_Will": 82,
    "Noble": 70,
    "Noble_Clockworkrifleman": 72,
    "Noble_Pugilist": 72,
    "Noble_Scout": 72,
    "Noble_Soldier": 72,
    "Noble_Survivor": 72,
    "Officer": 45,
    "Pugilist": 10,
    "Rake": 66,
    "Scholar": 55,
    "Scout": 18,
    "Soldier": 30,
    "Soldier_Guard": 35,
    "Survivor": 0,
    "WarRider": 40,
    "WarRider_Dismounted": 40,
}

# Canonical Officer HP (10 + CON per Classes/Core/Officer.md: 8 ancestry + Lv*(10+2), +1 CON at Lv5/10)
OFFICER_HP: Dict[int, int] = {
    1: 20,
    3: 44,
    4: 56,
    5: 68,
    10: 138,
}


def canonical_ap(arch: str, level: int, capstone: int, is_pulse_variant: bool) -> int:
    """Compute canonical Active Surge AP per AISummary/10_Magic.md."""
    base_arch = arch.replace("Noble_", "").replace("Soldier_Guard", "Soldier").replace("WarRider_Dismounted", "WarRider")
    if base_arch.startswith("Merchant"):
        base_arch = "Merchant"
    if base_arch.lower() == "clockworkrifleman":
        base_arch = "ClockworkRifleman"

    # INT modifier typical build assumption (Lv1-4 -> Lv5-9 -> Lv10)
    if base_arch == "ClockworkEngineer":
        # Tier 3: +2 Base, +1 at Lv 4, 8, 10; INT +4 -> +5 at Lv10
        int_mod = 4 if level < 10 else 5
        ap = int_mod + 2 + (1 if level >= 4 else 0) + (1 if level >= 8 else 0) + (1 if level >= 10 else 0)
        if capstone > 0:
            ap += 2
        return ap
    if base_arch in ("Scholar", "Chirurgeon"):
        # Tier 2 (INT-primary): +1 Base, +1 at Lv 5, 10; INT +4 -> +5 at Lv10
        int_mod = 4 if level < 10 else 5
        ap = int_mod + 1 + (1 if level >= 5 else 0) + (1 if level >= 10 else 0)
        if capstone > 0:
            ap += 2
        return ap
    if base_arch in ("ClockworkRifleman", "GreyMarketeer"):
        # Tier 2 (DEX-primary): +1 Base, +1 at Lv 5, 10; INT +1 -> +2 at Lv5+
        int_mod = 1 if level < 5 else 2
        ap = int_mod + 1 + (1 if level >= 5 else 0) + (1 if level >= 10 else 0)
        if capstone > 0:
            ap += 1
        return ap
    if base_arch in ("Merchant", "Noble"):
        # Influence: +1 Base, +1 at Lv 6, 10; INT +1 -> +2 at Lv5+
        int_mod = 1 if level < 5 else 2
        ap = int_mod + 1 + (1 if level >= 6 else 0) + (1 if level >= 10 else 0)
        if capstone > 0:
            ap += 1
        return ap
    if base_arch in ("Officer", "Scout", "Survivor"):
        # Tier 1 Tactical Operatives: +0 Base, +1 at Lv 6, 10; INT +1
        int_mod = 1
        ap = int_mod + (1 if level >= 6 else 0) + (1 if level >= 10 else 0)
        if capstone > 0:
            ap += 1
        return ap
    # Tier 0 Dedicated Martials (Soldier, Pugilist, Rake, Marksman, WarRider): +0 Base, +1 at Lv 10
    ap = 1 if level >= 10 else 0
    # Pulse-test variants assume the AP Battery Surge Edge (+1 AP) + INT +1 so harmonic pulse tests operate
    if is_pulse_variant:
        ap = max(ap, 2)
    return ap


def is_spell_or_ordnance(w: Dict[str, Any]) -> bool:
    name_l = w.get("name", "").lower()
    traits = {t.lower() for t in w.get("traits", [])}
    return (
        bool(w.get("save_type"))
        or bool(w.get("is_bombardier"))
        or bool(w.get("is_neither_fire"))
        or "bombardier" in traits
        or "neither_fire" in traits
        or "reaction manifold" in name_l
        or "neither fire" in name_l
        or "breaching charge" in name_l
        or "one-inch punch" in name_l
        or "acid phial" in name_l
    )


def is_civil_mundane_weapon(w: Dict[str, Any]) -> bool:
    name_l = w.get("name", "").lower()
    envs = w.get("allowed_environments", [])
    return (
        envs == ["civil_spire"]
        or "civil 1d4" in name_l
        or "civil 1d6" in name_l
        or "utility knife" in name_l
        or "utility dagger" in name_l
        or "surgical scalpel" in name_l
        or "black-market stiletto" in name_l
        or "fair steel noble dueling" in name_l
        or "fair steel salon rapier" in name_l
        or "base unmodified shortsword" in name_l
    )


def clamp_weapon_dice(dice_str: str, target_dice: int) -> str:
    m = DICE_RE.match(dice_str or "")
    if not m:
        return dice_str
    sides = int(m.group(2))
    return f"{target_dice}d{sides}"


def sync_template(path: Path) -> Tuple[bool, list[str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    changes: list[str] = []

    arch = data["archetype"]
    level = data["level"]
    capstone = data.get("capstone_milestones", 0)
    is_pulse = any(k in path.stem.lower() for k in ("pulse", "anchor"))

    # Ensure entity_type is explicitly tagged
    if data.get("entity_type") != "pc":
        data["entity_type"] = "pc"
        changes.append("entity_type=pc")

    # 1. Canonical 0-100 Social Status
    if arch in STATUS_0_100 and data.get("status") != STATUS_0_100[arch]:
        old_s = data.get("status")
        data["status"] = STATUS_0_100[arch]
        changes.append(f"status {old_s}->{data['status']}")

    # 2. Canonical HP fixes
    if arch == "Officer" and level in OFFICER_HP and data["hp"] != OFFICER_HP[level]:
        old_hp = data["hp"]
        data["hp"] = OFFICER_HP[level]
        changes.append(f"Officer HP {old_hp}->{data['hp']}")
    if arch == "Scholar" and level == 5 and data["hp"] == 43:
        data["hp"] = 53
        changes.append("Scholar Lv5 HP 43->53")

    # 3. Canonical Active Surge AP pools
    new_ap = canonical_ap(arch, level, capstone, is_pulse)
    if data.get("max_ap") != new_ap:
        old_ap = data.get("max_ap")
        data["max_ap"] = new_ap
        changes.append(f"max_ap {old_ap}->{new_ap}")

    # 4. E10 Weapon Dice & Striking Cap (Lv1-3 => 1 die, Lv4-10 => 2 dice, Cap10 => 3 dice)
    target_dice = 1 if level <= 3 else (3 if capstone > 0 else 2)

    for wlist_key in ("weapons", "outland_weapons"):
        if wlist_key not in data:
            continue
        weapons = data[wlist_key]
        has_civil_knife = any("civil_spire" in w.get("allowed_environments", []) and w.get("damage_dice", "").startswith(("1d4", "1d6")) for w in weapons)
        for w in weapons:
            # Tagged Scholar Arc Resonator uses 2 AP per 10_Magic.md
            if arch == "Scholar" and "arc resonator" in w.get("name", "").lower() and w.get("ap_cost", 0) == 3:
                w["ap_cost"] = 2
                changes.append("Scholar Arc Resonator ap_cost 3->2 (tagged)")

            # Fix illegal Heavy Wrench / Club or >1d6 Shortsword in civil_spire
            if "civil_spire" in w.get("allowed_environments", []):
                if arch != "Pugilist" and not is_spell_or_ordnance(w):
                    dice = w.get("damage_dice", "")
                    if "wrench" in w.get("name", "").lower() or "club" in w.get("name", "").lower():
                        w["name"] = "Utility Knife (Civil 1d4)"
                        w["damage_dice"] = "1d4"
                        w["damage_type"] = "P"
                        w["traits"] = ["agile", "versatile_s"]
                        w["allowed_environments"] = ["civil_spire"]
                        has_civil_knife = True
                        changes.append("Civil Spire illegal club -> Utility Knife (Civil 1d4)")
                        continue
                    if not dice.startswith(("1d4", "1d6")):
                        # Remove civil_spire from illegal multi-die weapon
                        w["allowed_environments"] = [e for e in w["allowed_environments"] if e != "civil_spire"]
                        changes.append(f"Removed civil_spire from {w['name']} ({dice})")

            if is_spell_or_ordnance(w) or is_civil_mundane_weapon(w):
                continue

            old_dice = w.get("damage_dice", "")
            new_dice = clamp_weapon_dice(old_dice, target_dice)
            if new_dice != old_dice:
                w["damage_dice"] = new_dice
                changes.append(f"{w['name']} dice {old_dice}->{new_dice}")

            # Fix "+2 Greater Striking" label on non-capstone Lv10 retail gear
            if capstone == 0 and "+2 Greater Striking" in w.get("name", ""):
                w["name"] = w["name"].replace("+2 Greater Striking", "+2 Striking")
                changes.append("label Greater Striking -> +2 Striking (E10 retail cap)")

        # Ensure Soldier variants stripped of illegal civil weapon still carry a legal 1d4 knife
        if wlist_key == "weapons" and not has_civil_knife and not data.get("civil_spire_legal", False):
            if arch == "Soldier" and any("Removed civil_spire" in c for c in changes):
                weapons.append({
                    "name": "Utility Knife (Civil 1d4)",
                    "attack_bonus": max(5, data.get("unarmed_bonus", 10)),
                    "damage_dice": "1d4",
                    "flat_damage": data.get("unarmed_flat_dmg", 4),
                    "damage_type": "P",
                    "range": 0,
                    "ap_cost": 0,
                    "traits": ["agile", "versatile_s"],
                    "allowed_environments": ["civil_spire"],
                })
                changes.append("Added legal Utility Knife (Civil 1d4)")

    # Unarmed dice for Pugilist follows E10 handwraps cap (Lv1-3=1d6, Lv4-10=2d6, Cap10=3d6)
    if arch == "Pugilist":
        old_u = data.get("unarmed_damage_dice", "1d6")
        new_u = f"{target_dice}d6"
        if old_u != new_u:
            data["unarmed_damage_dice"] = new_u
            changes.append(f"Pugilist unarmed {old_u}->{new_u}")
        for w in data.get("weapons", []):
            if "bare-knuckle" in w.get("name", "").lower() or "brass knuc" in w.get("name", "").lower():
                if w.get("damage_dice") != new_u:
                    w["damage_dice"] = new_u
                    changes.append(f"{w['name']} -> {new_u}")
    else:
        # Non-Pugilist unarmed stays 1d4 (no 2d4 Striking unarmed bloat on non-monk classes at Lv10)
        if data.get("unarmed_damage_dice") == "2d4" and capstone == 0:
            data["unarmed_damage_dice"] = "1d4"
            changes.append("unarmed 2d4->1d4")

    if changes:
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        return True, changes
    return False, []


def main() -> None:
    updated_files = 0
    total_changes = 0
    for p in sorted(TEMPLATES_DIR.glob("*.json")):
        changed, notes = sync_template(p)
        if changed:
            updated_files += 1
            total_changes += len(notes)
    print(f"[OK] Synchronized {updated_files} template file(s) with {total_changes} E10 stat/law/AP/status updates.")


if __name__ == "__main__":
    main()
