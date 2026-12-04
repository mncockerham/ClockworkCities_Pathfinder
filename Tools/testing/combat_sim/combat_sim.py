"""
Clockwork Cities Pathfinder — Combat & Environmental Simulator
Runs N-iteration Monte Carlo combat simulations across all 4 combat environments:
  1. Civil   (civil_spire)
  2. High    (high_radiant)
  3. Low     (low_radiant)
  4. Neither (the_neither)

Outputs:
  - Concise environmental table with percentage outcomes relative to Character A.
  - Calculated Tier rating (S / A / B / C / D) per environment based on win rate.
"""

import json
import random
import sys
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

def roll_dice(dice_str: str) -> int:
    """Parses '2d6', '1d8', '3d10' etc. and returns sum."""
    if not dice_str or 'd' not in dice_str:
        return 0
    parts = dice_str.lower().split('d')
    num = int(parts[0]) if parts[0] else 1
    sides = int(parts[1])
    return sum(random.randint(1, sides) for _ in range(num))

@dataclass
class Weapon:
    name: str
    attack_bonus: int
    damage_dice: str
    flat_damage: int
    damage_type: str
    range_ft: int
    ap_cost: int
    traits: List[str]
    allowed_environments: List[str]
    ammo_capacity: int = 999
    reload_actions: int = 1
    save_type: Optional[str] = None  # 'ref', 'fort', 'will'
    save_dc: Optional[int] = None
    save_damage_dice: Optional[str] = None
    save_flat_damage: Optional[int] = None
    action_cost: int = 1
    cooldown_rounds: int = 0
    is_bombardier: bool = False
    burst_radius_ft: int = 0
    throw_bonus: int = 0
    template_area: int = 0  # 0 (1 Sq), 1 (9 Sqs), 3 (37 Sqs), 5 (81 Sqs)
    is_neither_fire: bool = False

MOUNT_CATALOG: Dict[str, Dict[str, Any]] = {
    "spire_horse": {
        "display": "Spire Warhorse",
        "tier": 1,
        "speed": 45,
        "base_hp_ancestry": 8,
        "base_con": 2,
        "hp_mult": 1.0,
        "base_dice": 1,
        "die_sides": 8,
        "damage_type": "B",
        "charge_bonus_per_die": 2,
        "ignore_res": 0,
        "ranged_ac_bonus": 0,
    },
    "outland_stallion": {
        "display": "Outland Badlands Stallion",
        "tier": 2,
        "speed": 40,
        "base_hp_ancestry": 8,
        "base_con": 3,
        "hp_mult": 2.0,
        "base_dice": 2,
        "die_sides": 8,
        "damage_type": "B",
        "charge_bonus_per_die": 2,
        "ignore_res": 0,
        "ranged_ac_bonus": 0,
    },
    "dire_boar": {
        "display": "Neither-Hardened Dire Boar",
        "tier": 2,
        "speed": 35,
        "base_hp_ancestry": 10,
        "base_con": 3,
        "hp_mult": 2.0,
        "base_dice": 2,
        "die_sides": 8,
        "damage_type": "P",
        "charge_bonus_per_die": 1,
        "ignore_res": 0,
        "ranged_ac_bonus": 1,
    },
    "titan_boar": {
        "display": "Iron-Hide Titan-Boar",
        "tier": 3,
        "speed": 35,
        "base_hp_ancestry": 10,
        "base_con": 4,
        "hp_mult": 2.4,
        "base_dice": 3,
        "die_sides": 8,
        "damage_type": "P",
        "charge_bonus_per_die": 1,
        "ignore_res": 5,
        "ranged_ac_bonus": 1,
    },
    "clockwork_horse": {
        "display": "Clockwork Horse",
        "tier": 2,
        "speed": 40,
        "base_hp_ancestry": 10,
        "base_con": 3,
        "hp_mult": 2.0,
        "base_dice": 2,
        "die_sides": 8,
        "damage_type": "B",
        "charge_bonus_per_die": 2,
        "ignore_res": 0,
        "ranged_ac_bonus": 0,
    },
}


def build_mount_profile(mount_key: Optional[str], rider_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Build mount stats for any rider, applying WarRider's Bonded War-Mount scaling by level."""
    if not mount_key or mount_key == "none":
        return None
    spec = MOUNT_CATALOG.get(mount_key)
    if not spec:
        raise ValueError(f"Unknown mount '{mount_key}'. Choices: {sorted(MOUNT_CATALOG.keys())}")

    lvl = rider_data.get("level", 1)
    capstone = rider_data.get("capstone_milestones", 0)
    is_warrider = "warrider" in rider_data.get("archetype", "").lower()

    if is_warrider:
        # Bonded War-Mount scales cleanly with WarRider level (Young 1-3, Mature 4-7, Incredible 8-10, Specialized Cap)
        stage = "Specialized" if capstone > 0 else ("Incredible" if lvl >= 8 else ("Mature" if lvl >= 4 else "Young"))
        dice_bonus = 2 if capstone > 0 else (1 if lvl >= 4 else 0)
        eff_lvl = lvl
        atk = 6 + lvl + (2 if lvl >= 4 else 0) + (2 if lvl >= 8 else 0) + (2 if capstone > 0 else 0)
        flat = 3 + (lvl // 2) + (2 if capstone > 0 else 0)
        m_ref = 5 + lvl + (2 if lvl >= 4 else 0) + (2 if lvl >= 8 else 0)
    else:
        # Standard war-trained mount available to any class (scales slowly with mount tier, no companion feats)
        stage = "War-Trained"
        dice_bonus = 1 if (mount_key == "clockwork_horse" and lvl >= 8) else 0
        eff_lvl = max(1, min(lvl, 2 + (lvl // 2)))
        atk = 6 + eff_lvl
        flat = 2 + (eff_lvl // 2)
        m_ref = 4 + eff_lvl

    base_hp = spec["base_hp_ancestry"] + (6 + spec["base_con"]) * eff_lvl
    hp = max(12, int(base_hp * spec["hp_mult"]))
    dice_count = spec["base_dice"] + dice_bonus

    return {
        "key": mount_key,
        "name": f"{spec['display']} ({stage})",
        "is_bonded": is_warrider,
        "stage": stage,
        "hp": hp,
        "speed": spec["speed"] + (5 if (is_warrider and lvl >= 8) else 0),
        "attack": atk,
        "damage_dice": f"{dice_count}d{spec['die_sides']}",
        "flat_damage": flat,
        "damage_type": spec["damage_type"],
        "ref": m_ref,
        "charge_bonus_per_die": spec["charge_bonus_per_die"],
        "ignore_res": spec["ignore_res"] if (is_warrider and lvl >= 4) else 0,
        "ranged_ac_bonus": spec["ranged_ac_bonus"],
    }


@dataclass
class CombatantState:
    data: Dict[str, Any]
    current_hp: int
    max_hp: int
    temp_hp: int
    ac: int
    current_ap: int
    max_ap: int
    pos: int  # distance in feet
    retainers_hp: List[int] = field(default_factory=list)
    shield_hp: int = 0
    shield_raised: bool = False
    ammo_remaining: Dict[str, int] = field(default_factory=dict)
    save_ability_cooldowns: Dict[str, int] = field(default_factory=dict)
    active_weapon_is_two_handed: bool = False
    mount_profile: Optional[Dict[str, Any]] = None
    mount_hp: int = 0
    mounted_charge_active: bool = False
    fled: bool = False

class Simulator:
    def __init__(
        self,
        char_a_path: str,
        char_b_path: str,
        initial_distance: int = 40,
        mount_a: Optional[str] = None,
        mount_b: Optional[str] = None,
    ):
        with open(char_a_path, 'r') as f:
            self.raw_a = json.load(f)
        with open(char_b_path, 'r') as f:
            self.raw_b = json.load(f)
        self.initial_dist = initial_distance
        self.mount_a = mount_a if mount_a and mount_a != "none" else None
        self.mount_b = mount_b if mount_b and mount_b != "none" else None

    def _setup_combatant(self, raw: Dict[str, Any], env: str, start_pos: int, mount_key: Optional[str] = None) -> CombatantState:
        ac = raw.get("outland_ac", raw["ac"]) if env != "civil_spire" else raw["ac"]
        if env == "civil_spire":
            if not raw.get("civil_spire_legal", False):
                ac += raw.get("civil_ac_penalty", -4)

        max_hp = raw["hp"]
        temp_hp = 0
        abilities = dict(raw.get("abilities", {}))
        if env != "civil_spire" and "outland_abilities" in raw:
            abilities.update(raw["outland_abilities"])

        # Radiant Barrier
        if abilities.get("radiant_barrier", False):
            if env == "high_radiant":
                temp_hp += abilities.get("barrier_temp_hp_high", 15)
            elif env == "low_radiant":
                temp_hp += abilities.get("barrier_temp_hp_low", 8)

        retainers_hp = []
        if abilities.get("armed_retainers", False):
            count = abilities.get("retainer_count", 2)
            ret_hp = abilities.get("retainer_hp", 25)
            retainers_hp = [ret_hp for _ in range(count)]

        shield_hp = abilities.get("shield_hp", 0) if env != "civil_spire" else 0
        mount_profile = None
        mount_hp = 0
        if env != "civil_spire":
            if mount_key:
                mount_profile = build_mount_profile(mount_key, raw)
            elif isinstance(abilities.get("bonded_mount"), dict):
                mount_profile = dict(abilities["bonded_mount"])
                mount_profile.setdefault("is_bonded", True)
            if mount_profile:
                mount_hp = mount_profile.get("hp", 0)
        temp_hp += abilities.get("start_combat_temp_hp", 0)

        # Ammo tracking & Grenade charges
        ammo = {}
        for w in raw.get("weapons", []):
            if "cartridge" in w.get("traits", []):
                ammo[w["name"]] = w.get("ammo_capacity", 6)
            elif w.get("is_bombardier", False) or "bombardier" in w.get("traits", []):
                ammo[w["name"]] = w.get("ammo_capacity", 3)

        return CombatantState(
            data=raw,
            current_hp=max_hp,
            max_hp=max_hp,
            temp_hp=temp_hp,
            ac=ac,
            current_ap=raw["max_ap"],
            max_ap=raw["max_ap"],
            pos=start_pos,
            retainers_hp=retainers_hp,
            shield_hp=shield_hp,
            shield_raised=False,
            ammo_remaining=ammo,
            mount_profile=mount_profile,
            mount_hp=mount_hp,
            mounted_charge_active=False,
            fled=False
        )

    def _get_usable_weapons(self, state: CombatantState, env: str) -> List[Weapon]:
        usable = []
        if env != "civil_spire" and "outland_weapons" in state.data:
            raw_weapons = state.data["outland_weapons"]
        else:
            raw_weapons = state.data.get("weapons", [])
        for w in raw_weapons:
            allowed = w.get("allowed_environments", [])
            if env in allowed:
                if env == "civil_spire" and "cartridge" in w.get("traits", []):
                    continue
                if env == "the_neither" and "radiant" in w.get("traits", []):
                    continue
                if "cartridge" in w.get("traits", []):
                    if state.ammo_remaining.get(w["name"], 0) <= 0:
                        continue
                usable.append(Weapon(
                    name=w["name"],
                    attack_bonus=w.get("attack_bonus", 0),
                    damage_dice=w.get("damage_dice", "0d0"),
                    flat_damage=w.get("flat_damage", 0),
                    damage_type=w.get("damage_type", "B"),
                    range_ft=w.get("range", 0),
                    ap_cost=w.get("ap_cost", 0),
                    traits=w.get("traits", []),
                    allowed_environments=allowed,
                    ammo_capacity=w.get("ammo_capacity", 999),
                    reload_actions=w.get("reload_actions", 1),
                    save_type=w.get("save_type"),
                    save_dc=w.get("save_dc"),
                    save_damage_dice=w.get("save_damage_dice"),
                    save_flat_damage=w.get("save_flat_damage"),
                    action_cost=w.get("action_cost", 2 if (w.get("save_type") or w.get("is_bombardier") or "bombardier" in w.get("traits", [])) else 1),
                    cooldown_rounds=w.get("cooldown_rounds", 0),
                    is_bombardier=bool(w.get("is_bombardier", False) or "bombardier" in w.get("traits", [])),
                    burst_radius_ft=w.get("burst_radius_ft", 0 if w.get("template_area", 0) == 0 else (5 if w.get("template_area") == 1 else (15 if w.get("template_area") == 3 else 25))),
                    throw_bonus=w.get("throw_bonus", state.data.get("abilities", {}).get("bombardier_throw_bonus", 3 if (w.get("is_bombardier") or "bombardier" in w.get("traits", [])) else 0)),
                    template_area=w.get("template_area", 0 if w.get("burst_radius_ft", 0) == 0 else (1 if w.get("burst_radius_ft") <= 5 else (3 if w.get("burst_radius_ft") <= 15 else 5))),
                    is_neither_fire=bool(w.get("is_neither_fire", False) or "neither_fire" in w.get("traits", []) or (w.get("save_type") is None and w.get("damage_type") == "Neither Fire"))
                ))
        return usable

    def _apply_damage(self, target: CombatantState, damage: int, is_physical: bool = True, damage_type: str = "B", ignore_res: int = 0):
        abilities = target.data.get("abilities", {})
        if "electricity" in damage_type.lower() and abilities.get("damage_immunity_electricity", False):
            return

        phys_res = abilities.get("damage_resistance_physical", 0)
        # WarRider Capstone Cuirassier's Bastion: physical resistance while mounted
        if target.mount_profile and target.mount_hp > 0 and target.mount_profile.get("is_bonded", False):
            if target.data.get("capstone_milestones", 0) > 0:
                phys_res = max(phys_res, target.data.get("level", 10) // 2)
        # Clockwork Construct Armor: full Hardness above 50% HP, halved once cracked (<=50% HP)
        construct_h = abilities.get("construct_armor_hardness", 0)
        if construct_h > 0:
            eff_h = construct_h if target.current_hp > (target.max_hp // 2) else (construct_h // 2)
            phys_res = max(phys_res, eff_h)

        if is_physical and phys_res > 0:
            effective_res = max(0, phys_res - ignore_res)
            damage = max(0, damage - effective_res)

        if target.shield_raised and target.shield_hp > 0:
            hardness = abilities.get("shield_hardness", 5)
            eff_hardness = max(0, hardness - ignore_res)
            blocked = min(damage, eff_hardness)
            excess = damage - blocked
            damage = excess
            target.shield_hp = max(0, target.shield_hp - excess)
            target.shield_raised = False

        if damage <= 0:
            return

        if target.temp_hp > 0:
            if target.temp_hp >= damage:
                target.temp_hp -= damage
                damage = 0
            else:
                damage -= target.temp_hp
                target.temp_hp = 0

        target.current_hp = max(0, target.current_hp - damage)
        if target.current_hp > 0 and abilities.get("flee_at_50_hp", False):
            if target.current_hp <= (target.max_hp // 2):
                target.fled = True

    def _execute_strike(self, attacker: CombatantState, defender: CombatantState, weapon: Weapon, map_penalty: int) -> int:
        d20 = random.randint(1, 20)
        atk_abilities = attacker.data.get("abilities", {})
        def_abilities = defender.data.get("abilities", {})

        frenzy_atk = 2 if (atk_abilities.get("cognitive_frenzy", False) and attacker.current_hp <= (attacker.max_hp // 2)) else 0
        # WarRider Mounted Weapon Expertise: +2 attack bonus while mounted with Doctrine weapons
        mounted_atk = 0
        if (attacker.mount_profile and attacker.mount_hp > 0
                and attacker.mount_profile.get("is_bonded", False)
                and weapon.name != attacker.mount_profile.get("name")):
            mounted_atk = 2
            # Cavalcade Charge: +1 circumstance bonus on charge strike
            if attacker.mounted_charge_active:
                mounted_atk += 1
        attack_roll = d20 + weapon.attack_bonus + frenzy_atk + mounted_atk + map_penalty

        # Physical Strike targeting AC.
        # Pulse devices are pure non-physical harmonic resonators protecting saving throws (Fort, Ref, Will).
        # They grant 0 AC bonus and do not trigger or drain AP on standard physical AC strikes.
        effective_ac = defender.ac + (2 if defender.shield_raised else 0)
        if defender.mount_profile and defender.mount_hp > 0 and weapon.range_ft > 0:
            effective_ac += defender.mount_profile.get("ranged_ac_bonus", 0)
        if def_abilities.get("cognitive_frenzy", False) and defender.current_hp <= (defender.max_hp // 2):
            effective_ac -= 2
        if def_abilities.get("construct_armor_hardness", 0) > 0 and defender.current_hp <= (defender.max_hp // 2):
            effective_ac -= 2

        diff = attack_roll - effective_ac
        is_crit = False
        is_hit = False

        if diff >= 10 or d20 == 20:
            if d20 == 1:
                is_hit = True
            else:
                is_crit = True
                is_hit = True
        elif diff >= 0:
            if d20 == 1:
                is_hit = False
            else:
                is_hit = True
        else:
            if d20 == 20:
                is_hit = True
            else:
                is_hit = False

        # Reactive AC Boost (e.g. Arc Deflection Screen: 2 AP for +3 AC)
        # Tactical Rigs rule: Defender decides to trigger after knowing if the attack hit or critically hit.
        deflect_cfg = defender.data.get("abilities", {}).get("arc_deflection_screen", False)
        if deflect_cfg and is_hit:
            ap_cost = defender.data.get("abilities", {}).get("deflection_ap_cost", 2)
            ac_bonus = defender.data.get("abilities", {}).get("deflection_ac_bonus", 3)
            if defender.current_ap >= ap_cost:
                new_diff = attack_roll - (effective_ac + ac_bonus)
                new_crit = False
                new_hit = False
                if new_diff >= 10 or d20 == 20:
                    if d20 == 1:
                        new_hit = True
                    else:
                        new_crit = True
                        new_hit = True
                elif new_diff >= 0:
                    if d20 == 1:
                        new_hit = False
                    else:
                        new_hit = True
                else:
                    if d20 == 20:
                        new_hit = True
                    else:
                        new_hit = False

                # Trigger if spending AP turns a Hit into a Miss, or a Crit into a Normal Hit!
                if (is_hit and not new_hit) or (is_crit and not new_crit):
                    defender.current_ap -= ap_cost
                    is_hit = new_hit
                    is_crit = new_crit

        if not is_hit:
            return 0

        base_dmg = roll_dice(weapon.damage_dice) + weapon.flat_damage

        # Mounted Charge Support / Jousting bonus (+charge_bonus_per_die when mount moved 10+ ft this turn)
        if (attacker.mounted_charge_active and weapon.range_ft == 0
                and attacker.mount_profile and attacker.mount_hp > 0
                and weapon.name != attacker.mount_profile.get("name")):
            die_n = int(weapon.damage_dice.lower().split("d")[0]) if "d" in weapon.damage_dice.lower() else 1
            base_dmg += die_n * attacker.mount_profile.get("charge_bonus_per_die", 2)
            attacker.mounted_charge_active = False

        # Clockwork Rifleman Ballistic Tuning & Lethal Precision:
        # Intimate understanding of cartridge propellant profiles and lethal marksmanship.
        # Tabletop Rule: Precision damage strictly requires firing at targets 15+ ft away.
        # SIMULATION NOTE ON OVER-PERFORMANCE:
        # This class intentionally tests OVER-LEVEL in the 1v1 combat simulator because the
        # engine assumes ideal party positioning (precision damage applied at any range) and
        # 40-60 ft starting distances. In actual play, Riflemen have acute issues with shorter
        # starting ranges, tight corners, and confined interior spaces (<15 ft) where enemies
        # close immediately and suppress their precision damage bonus.
        is_rifleman = ('rifleman' in attacker.data.get('name', '').lower() or
                       'rifleman' in attacker.data.get('archetype', '').lower())
        if is_rifleman and 'cartridge' in weapon.traits:
            lvl = attacker.data.get('level', 1)
            # E10 scaling: +1d6 Lv1-4, +2d6 Lv5-9, +3d6 Lv10 (+Capstone)
            dice_count = 1 if lvl < 5 else (2 if lvl < 10 else 3)
            base_dmg += roll_dice(f'{dice_count}d6')

        # Scholar Calculated Strike:
        # Precision damage from analytical assessment of physical/structural weak points.
        is_scholar = ('scholar' in attacker.data.get('name', '').lower() or
                      'scholar' in attacker.data.get('archetype', '').lower())
        if is_scholar and attacker.data.get('abilities', {}).get('calculated_strike', False):
            calc_ap = attacker.data.get('abilities', {}).get('calculated_strike_ap_cost', 1)
            if attacker.current_ap >= calc_ap:
                attacker.current_ap -= calc_ap
                lvl = attacker.data.get('level', 1)
                dice_count = 1 if lvl < 5 else (2 if lvl < 10 else 3)
                base_dmg += roll_dice(f'{dice_count}d6')
        if is_crit:
            total_dmg = base_dmg * 2
            for t in weapon.traits:
                if t.startswith("fatal_"):
                    fatal_die = t.replace("fatal_", "1")
                    total_dmg += roll_dice(fatal_die)
                elif t.startswith("deadly_"):
                    deadly_die = t.replace("deadly_", "1")
                    total_dmg += roll_dice(deadly_die)
        else:
            total_dmg = base_dmg

        if defender.retainers_hp:
            retainer_idx = 0
            intercept = min(defender.retainers_hp[retainer_idx], total_dmg // 2)
            defender.retainers_hp[retainer_idx] -= intercept
            total_dmg -= intercept
            if defender.retainers_hp[retainer_idx] <= 0:
                defender.retainers_hp.pop(0)

        is_phys = weapon.damage_type in ["B", "P", "S", "P/Electricity"]
        ignore_res = atk_abilities.get("ignore_physical_resistance", 0)
        if attacker.mount_profile and attacker.mount_hp > 0:
            ignore_res = max(ignore_res, attacker.mount_profile.get("ignore_res", 0))
        self._apply_damage(defender, total_dmg, is_phys, weapon.damage_type, ignore_res)

        # Spire Vampire Blood Siphon self-heal on melee hit
        siphon = atk_abilities.get("blood_siphon_heal", 0)
        if siphon > 0 and weapon.range_ft == 0 and total_dmg > 0:
            attacker.current_hp = min(attacker.max_hp, attacker.current_hp + siphon)

        return total_dmg

    def _execute_save_ability(self, attacker: CombatantState, defender: CombatantState, weapon: Weapon, dist_to_detonation: int = 0) -> int:
        """Executes a saving throw ability (PF2e standard 4 degrees: Crit Success, Success, Failure, Crit Failure)."""
        save_type = (weapon.save_type or "ref").lower()

        # Reactive Pulse Defense activation on save
        bonus = 0
        pulse_dr = 0
        pulse_cfg = defender.data.get("abilities", {}).get("pulse_defense")
        has_shield = defender.data.get("abilities", {}).get("shield_block", False) or defender.shield_hp > 0
        is_two_handed = defender.active_weapon_is_two_handed

        if pulse_cfg and isinstance(pulse_cfg, dict) and not has_shield and not is_two_handed:
            env = getattr(self, "_current_env", "")
            if env != "civil_spire" or pulse_cfg.get("civil_spire_legal", False):
                ap_cost = max(1, pulse_cfg.get("ap_cost", 1))
                if defender.current_ap >= ap_cost:
                    defender.current_ap -= ap_cost
                    if save_type in ["ref", "dex"]:
                        bonus = pulse_cfg.get("ref_bonus", 0)
                        pulse_dr = pulse_cfg.get("ref_dr", pulse_cfg.get("damage_reduction", 0) if pulse_cfg.get("ref_bonus", 0) > 0 else 0)
                    elif save_type in ["fort", "con"]:
                        bonus = pulse_cfg.get("fort_bonus", 0)
                        pulse_dr = pulse_cfg.get("fort_dr", pulse_cfg.get("damage_reduction", 0) if pulse_cfg.get("fort_bonus", 0) > 0 else 0)
                    elif save_type == "will":
                        bonus = pulse_cfg.get("will_bonus", 0)
                        pulse_dr = pulse_cfg.get("will_dr", pulse_cfg.get("damage_reduction", 0) if pulse_cfg.get("will_bonus", 0) > 0 else 0)

        if save_type in ["ref", "dex"]:
            base_ref = defender.data.get("ref", 10)
            # Mounted Reflex rule: standard riders use WORSE of rider/mount Ref (PC1 p.430);
            # WarRiders (Saddleborn Reflexes) use HIGHER of rider/mount Ref!
            if defender.mount_profile and defender.mount_hp > 0 and "ref" in defender.mount_profile:
                m_ref = defender.mount_profile["ref"]
                if defender.mount_profile.get("is_bonded", False):
                    base_ref = max(base_ref, m_ref)
                else:
                    base_ref = min(base_ref, m_ref)
            save_mod = base_ref + bonus
        elif save_type in ["fort", "con"]:
            save_mod = defender.data.get("fort", 10) + bonus
        elif save_type == "will":
            save_mod = defender.data.get("will", 10) + bonus
        else:
            save_mod = 10 + bonus

        dc = weapon.save_dc if weapon.save_dc is not None else (10 + attacker.data.get("level", 1) + 4)
        d20 = random.randint(1, 20)
        total_roll = d20 + save_mod
        diff = total_roll - dc

        # Degree of success determination
        # >= 10: Crit Success; >= 0: Success; < 0: Failure; <= -10: Crit Failure
        if diff >= 10:
            degree = 3  # Crit Success
        elif diff >= 0:
            degree = 2  # Success
        elif diff <= -10:
            degree = 0  # Crit Failure
        else:
            degree = 1  # Failure

        # Natural 20 increases degree by 1 step; Natural 1 decreases by 1 step
        if d20 == 20:
            degree = min(3, degree + 1)
        elif d20 == 1:
            degree = max(0, degree - 1)

        dice_str = weapon.save_damage_dice or weapon.damage_dice
        flat_val = weapon.save_flat_damage if weapon.save_flat_damage is not None else weapon.flat_damage
        base_dmg = roll_dice(dice_str) + flat_val

        # Pathfinder 2e Save Damage Logic:
        # Crit Success (3): No damage (0)
        # Success (2): Half damage (base_dmg // 2)
        # Failure (1): Full damage (base_dmg)
        # Crit Failure (0): Double damage (base_dmg * 2)
        if degree == 3:
            total_dmg = 0
        elif degree == 2:
            total_dmg = base_dmg // 2
        elif degree == 1:
            total_dmg = base_dmg
        else:
            total_dmg = base_dmg * 2

        # Apply targeted pulse damage reduction if active for this save type
        if pulse_dr > 0 and total_dmg > 0:
            total_dmg = max(0, total_dmg - pulse_dr)

        # Retainers intercept 50% of incoming damage
        if defender.retainers_hp and total_dmg > 0:
            retainer_idx = 0
            intercept = min(defender.retainers_hp[retainer_idx], total_dmg // 2)
            defender.retainers_hp[retainer_idx] -= intercept
            total_dmg -= intercept
            if defender.retainers_hp[retainer_idx] <= 0:
                defender.retainers_hp.pop(0)

        is_phys = weapon.damage_type in ["B", "P", "S"]
        self._apply_damage(defender, total_dmg, is_phys, weapon.damage_type)
        return total_dmg

    def _execute_bombardier_toss(self, attacker: CombatantState, defender: CombatantState, weapon: Weapon) -> int:
        """
        Executes a 2-Action Bombardier grenade attack for testing:
          - Testing assumption: Attacks are treated as Template 0 (direct target lock / optimal placement).
          - Attacker is immune to splash damage (no self/friendly fire).
          - Yields the class's intended baseline single-target damage profile.
        """
        # Decrement ammo charge (dispenser ready payload storage)
        if attacker.ammo_remaining.get(weapon.name, 0) > 0:
            attacker.ammo_remaining[weapon.name] -= 1

        thrown_dist = abs(attacker.pos - defender.pos)
        base_range = max(5, weapon.range_ft or 15)

        # Range increment penalty (-2 per increment beyond 1st)
        range_penalty = 0
        if thrown_dist > base_range:
            increment_idx = (thrown_dist - 1) // base_range
            range_penalty = min(8, increment_idx * 2)

        d20_throw = random.randint(1, 20)
        toss_roll = d20_throw + weapon.throw_bonus - range_penalty

        # Testing assumption: Template 0 delivery; attacker is immune to splash.
        # Direct hit if toss_roll >= 10, else scatter test.
        if toss_roll >= 10:
            hit = True
        else:
            miss_points = 10 - toss_roll
            # Grazing/optimal radius connection unless severe miss (>3 below DC)
            hit = random.choice([True, False]) if miss_points > 3 else True

        if not hit:
            return 0

        # Apply payload to defender
        if weapon.is_neither_fire or weapon.save_type is None:
            dice_str = weapon.save_damage_dice or weapon.damage_dice
            flat_val = weapon.save_flat_damage if weapon.save_flat_damage is not None else weapon.flat_damage
            dmg = roll_dice(dice_str) + flat_val

            # Retainers intercept 50%
            if defender.retainers_hp and dmg > 0:
                intercept = min(defender.retainers_hp[0], dmg // 2)
                defender.retainers_hp[0] -= intercept
                dmg -= intercept
                if defender.retainers_hp[0] <= 0:
                    defender.retainers_hp.pop(0)

            is_phys = weapon.damage_type in ["B", "P", "S"]
            self._apply_damage(defender, dmg, is_phys)
            return dmg
        else:
            return self._execute_save_ability(attacker, defender, weapon, 0)

    def _combatant_turn(self, active: CombatantState, passive: CombatantState, env: str):
        abilities = active.data.get("abilities", {})
        actions = 4 if abilities.get("quickened_strike", False) else 3
        map_count = 0
        active.mounted_charge_active = False
        dist = abs(active.pos - passive.pos)
        mount_cfg = active.mount_profile if (env != "civil_spire" and active.mount_hp > 0) else None
        speed = mount_cfg.get("speed", active.data.get("speed", 25)) if isinstance(mount_cfg, dict) else active.data.get("speed", 25)

        # Start-of-turn Fast Healing (Juggernaut / Vampire Patriarch / Sovereign Warden)
        fh = abilities.get("fast_healing", 0)
        if fh > 0 and active.current_hp > 0:
            active.current_hp = min(active.max_hp, active.current_hp + fh)

        # AP is personal biological/neurological throughput and recharges unconditionally each turn in ALL environments.
        # (The environmental radiant level governs energy throughput/damage, not the character's personal AP pool).
        active.current_ap = active.max_ap

        # Universal Mounted Combat Economy (WarRider Bonded Mount vs Standard War-Trained Mount)
        # - WarRider (Instinctive Spur): 0 actions for 1 free mount Stride/Support (shared MAP if mount Strikes)
        # - Any other class (Command an Animal): 1 action grants mount 2 actions (Stride/Kite or Support + shared-MAP Strike)
        mount_followup_weapon: Optional[Weapon] = None
        if isinstance(mount_cfg, dict) and active.mount_hp > 0:
            is_bonded = mount_cfg.get("is_bonded", False)
            usable_now = self._get_usable_weapons(active, env)
            ranged_weapons = [w for w in usable_now if w.range_ft >= 15]
            has_ranged_now = len(ranged_weapons) > 0
            best_ranged_range = max((w.range_ft for w in ranged_weapons), default=0)
            if has_ranged_now and dist > best_ranged_range:
                # Close to optimal ranged/bombardier distance (never needlessly into 5-ft melee!)
                if is_bonded:
                    dist = max(best_ranged_range, dist - speed)
                    active.pos = dist
                elif actions >= 1:
                    actions -= 1
                    dist = max(best_ranged_range, dist - speed * 2)
                    active.pos = dist
            elif has_ranged_now and dist <= 10:
                # Mounted ranged kiting: pull back out of melee range (WarRider 0-action Spur; others 1-action Command)
                target_dist = min(60, max(20, best_ranged_range))
                if is_bonded:
                    dist = min(target_dist, dist + speed)
                    active.pos = dist
                elif actions >= 1:
                    actions -= 1
                    dist = min(target_dist, dist + speed)
                    active.pos = dist
            elif not has_ranged_now and dist > 5:
                if is_bonded:
                    # Free Instinctive Spur Stride (0 rider actions!) -> enables Cavalcade Charge + Support
                    moved = min(dist - 5, speed)
                    dist = max(5, dist - speed)
                    active.pos = dist
                    if moved >= 10:
                        active.mounted_charge_active = True
                elif actions >= 1:
                    # Standard Rider spends 1 action to Command mount (mount gets 2 Strides -> closes up to 2x speed!)
                    actions -= 1
                    moved = min(dist - 5, speed * 2)
                    dist = max(5, dist - speed * 2)
                    active.pos = dist
                    if moved >= 10:
                        active.mounted_charge_active = True
            elif not has_ranged_now and dist <= 5:
                if is_bonded:
                    # WarRider Bonded Mount: free Instinctive Spur grants Charge Support at Lv4+
                    # and queues a shared-MAP follow-up Strike at Lv4+ (0 rider actions!)
                    active.mounted_charge_active = True
                    if active.data.get("level", 1) >= 4 and mount_cfg.get("attack", 0) > 0:
                        mount_followup_weapon = Weapon(
                            name=mount_cfg["name"],
                            attack_bonus=mount_cfg["attack"],
                            damage_dice=mount_cfg["damage_dice"],
                            flat_damage=mount_cfg["flat_damage"],
                            damage_type=mount_cfg.get("damage_type", "B"),
                            range_ft=0,
                            ap_cost=0,
                            traits=[],
                            allowed_environments=["high_radiant", "low_radiant", "the_neither", "wilderness"],
                        )
                elif actions >= 1:
                    # Standard Rider (non-WarRider): 1 action Command -> Support (+charge_bonus_per_die) + shared-MAP mount Strike
                    actions -= 1
                    active.mounted_charge_active = True
                    mount_followup_weapon = Weapon(
                        name=mount_cfg["name"],
                        attack_bonus=mount_cfg["attack"],
                        damage_dice=mount_cfg["damage_dice"],
                        flat_damage=mount_cfg["flat_damage"],
                        damage_type=mount_cfg.get("damage_type", "B"),
                        range_ft=0,
                        ap_cost=0,
                        traits=[],
                        allowed_environments=["high_radiant", "low_radiant", "the_neither", "wilderness"],
                    )

        # Retainer Attacks
        if active.retainers_hp:
            for _ in active.retainers_hp:
                ret_roll = random.randint(1, 20) + active.data["abilities"].get("retainer_attack", 9)
                if ret_roll >= passive.ac:
                    ret_dmg = roll_dice(active.data["abilities"].get("retainer_damage_dice", "1d8")) + active.data["abilities"].get("retainer_flat_damage", 3)
                    self._apply_damage(passive, ret_dmg, True)
                if passive.current_hp <= 0 or passive.fled:
                    return

        # Decrement cooldowns at start of turn
        for k in list(active.save_ability_cooldowns.keys()):
            if active.save_ability_cooldowns[k] > 0:
                active.save_ability_cooldowns[k] -= 1

        weapons = self._get_usable_weapons(active, env)

        # 1. Check for Bombardier 2-Action munitions attacks
        bombardier_weapons = [
            w for w in weapons 
            if w.is_bombardier and actions >= 2 and (active.ammo_remaining.get(w.name, 1) > 0)
        ]
        if bombardier_weapons and actions >= 2:
            # Tactical choice against target's defense:
            # - Assumed Template 0 and splash immunity: optimal single-target damage choice.
            # - If target has high defense/saves, Neither Fire is ideal.
            # - If target has a weak save type, target that save.
            def _eval_weapon_preference(w: Weapon) -> float:
                st = (w.save_type or "ref").lower()
                save_val = passive.data.get("ref" if st in ["ref", "dex"] else ("fort" if st in ["fort", "con"] else "will"), 10)
                if w.is_neither_fire or w.save_type is None:
                    return 14.0
                return float(18 - save_val)

            bw = max(bombardier_weapons, key=_eval_weapon_preference)
            # Close distance if beyond range
            while dist > bw.range_ft and actions >= 3:
                dist = max(bw.range_ft, dist - speed)
                active.pos = dist
                actions -= 1

            if dist <= bw.range_ft and actions >= 2:
                actions -= 2
                self._execute_bombardier_toss(active, passive, bw)
                if passive.current_hp <= 0 or passive.fled:
                    return

        # 2. Check for Save-based special breath/emitter abilities (Acid Spitter, Spore Sprayer, Disorientor)
        save_weapons = [w for w in weapons if w.save_type and not w.is_bombardier and (w.range_ft == 0 or w.range_ft >= dist)]
        for sw in save_weapons:
            cost = sw.action_cost
            cd = active.save_ability_cooldowns.get(sw.name, 0)
            if actions >= cost and cd == 0:
                actions -= cost
                self._execute_save_ability(active, passive, sw)
                active.save_ability_cooldowns[sw.name] = sw.cooldown_rounds
                if passive.current_hp <= 0:
                    return

        if abilities.get("shield_block", False) and active.shield_hp > 0 and actions >= 1 and not active.shield_raised:
            if dist <= 30:
                active.shield_raised = True
                actions -= 1

        # Standard strike weapons (exclude save abilities and bombardier for standard MAP strikes)
        strike_weapons = [w for w in weapons if not w.save_type and not w.is_bombardier]
        best_melee = [w for w in strike_weapons if w.range_ft == 0]
        best_ranged = [w for w in strike_weapons if w.range_ft >= dist]

        chosen_weapon = None
        if best_ranged:
            chosen_weapon = max(best_ranged, key=lambda w: w.attack_bonus)
        elif best_melee:
            chosen_weapon = max(best_melee, key=lambda w: w.attack_bonus)

        # Track whether active weapon is a two-handed weapon or rifle (which occupies both hands)
        if chosen_weapon:
            w_name_lower = chosen_weapon.name.lower()
            w_traits = [t.lower() for t in chosen_weapon.traits]
            is_2h = ("two-hand" in w_traits or "two_hand" in w_traits or
                     "greatsword" in w_name_lower or "rifle" in w_name_lower or
                     "longbow" in w_name_lower or "heavy crossbow" in w_name_lower)
            active.active_weapon_is_two_handed = is_2h
        else:
            active.active_weapon_is_two_handed = False

        while dist > 5 and chosen_weapon and chosen_weapon.range_ft == 0 and actions >= 1:
            dist = max(5, dist - speed)
            active.pos = dist
            actions -= 1

        if not chosen_weapon:
            chosen_weapon = Weapon(
                name="Fist",
                attack_bonus=active.data.get("unarmed_bonus", 10),
                damage_dice=active.data.get("unarmed_damage_dice", "1d4"),
                flat_damage=active.data.get("unarmed_flat_dmg", 0),
                damage_type="B",
                range_ft=0,
                ap_cost=0,
                traits=active.data.get("unarmed_traits", ["agile", "nonlethal"]),
                allowed_environments=["civil_spire", "high_radiant", "low_radiant", "the_neither"]
            )
            while dist > 5 and actions >= 1:
                dist = max(5, dist - speed)
                active.pos = dist
                actions -= 1

        if abilities.get("flurry_of_blows", False) and dist <= 5 and actions >= 1:
            actions -= 1
            self._execute_strike(active, passive, chosen_weapon, 0)
            if passive.current_hp <= 0 or passive.fled:
                return
            map_penalty = -4 if "agile" in chosen_weapon.traits else -5
            self._execute_strike(active, passive, chosen_weapon, map_penalty)
            if passive.current_hp <= 0 or passive.fled:
                return
            map_count += 2

        # Marksman Rapid Twin-Shaft: 1 action for 2 ranged bow/repeating-crossbow shots
        if (abilities.get("rapid_twin_shot", False) and chosen_weapon.range_ft >= dist
                and chosen_weapon.range_ft > 0 and actions >= 1):
            bow_map_step = abilities.get("reduced_bow_map", 0)
            second_map = -3 if bow_map_step >= 2 else (-4 if (bow_map_step == 1 or "agile" in chosen_weapon.traits) else -5)
            actions -= 1
            self._execute_strike(active, passive, chosen_weapon, 0)
            if passive.current_hp <= 0 or passive.fled:
                return
            self._execute_strike(active, passive, chosen_weapon, second_map)
            if passive.current_hp <= 0 or passive.fled:
                return
            map_count += 2

        while actions >= 1 and passive.current_hp > 0 and not passive.fled:
            if chosen_weapon.range_ft > 0 and dist > chosen_weapon.range_ft:
                dist = max(chosen_weapon.range_ft, dist - speed)
                active.pos = dist
                actions -= 1
                continue

            if chosen_weapon.range_ft == 0 and dist > 5:
                dist = max(5, dist - speed)
                active.pos = dist
                actions -= 1
                continue

            if chosen_weapon.ap_cost > 0:
                if active.current_ap < chosen_weapon.ap_cost:
                    fallbacks = [w for w in weapons if w.ap_cost == 0 and not w.is_bombardier]
                    if fallbacks:
                        chosen_weapon = fallbacks[0]
                    else:
                        break
                else:
                    active.current_ap -= chosen_weapon.ap_cost

            if "cartridge" in chosen_weapon.traits:
                if active.ammo_remaining.get(chosen_weapon.name, 0) <= 0:
                    if actions >= chosen_weapon.reload_actions:
                        actions -= chosen_weapon.reload_actions
                        active.ammo_remaining[chosen_weapon.name] = chosen_weapon.ammo_capacity
                        continue
                    else:
                        break
                active.ammo_remaining[chosen_weapon.name] -= 1

            bow_map_step = abilities.get("reduced_bow_map", 0) if chosen_weapon.range_ft > 0 else 0
            if map_count == 0:
                penalty = 0
            elif map_count == 1:
                penalty = -3 if bow_map_step >= 2 else (-4 if (bow_map_step == 1 or "agile" in chosen_weapon.traits) else -5)
            else:
                penalty = -6 if bow_map_step >= 2 else (-8 if (bow_map_step == 1 or "agile" in chosen_weapon.traits) else -10)

            self._execute_strike(active, passive, chosen_weapon, penalty)
            map_count += 1
            actions -= 1

            # Execute queued mounted follow-up Strike right after rider's first 0-MAP Strike (exact shared MAP: 0 -> -5 -> -10)
            if mount_followup_weapon is not None and dist <= 5 and passive.current_hp > 0 and not passive.fled:
                m_pen = -5 if map_count == 1 else -10
                self._execute_strike(active, passive, mount_followup_weapon, m_pen)
                map_count += 1
                mount_followup_weapon = None

    def run_single_battle(self, env: str) -> str:
        self._current_env = env
        cA = self._setup_combatant(self.raw_a, env, 0, self.mount_a)
        cB = self._setup_combatant(self.raw_b, env, self.initial_dist, self.mount_b)

        init_a = random.randint(1, 20) + self.raw_a.get("perception", 10)
        init_b = random.randint(1, 20) + self.raw_b.get("perception", 10)

        turn = 0
        a_first = init_a >= init_b

        while cA.current_hp > 0 and cB.current_hp > 0 and not cA.fled and not cB.fled and turn < 30:
            turn += 1
            if a_first:
                self._combatant_turn(cA, cB, env)
                if cB.current_hp <= 0 or cB.fled:
                    break
                self._combatant_turn(cB, cA, env)
            else:
                self._combatant_turn(cB, cA, env)
                if cA.current_hp <= 0 or cA.fled:
                    break
                self._combatant_turn(cA, cB, env)

        hp_pct_a = cA.current_hp / cA.max_hp
        hp_pct_b = cB.current_hp / cB.max_hp

        if (cA.current_hp > 0 and not cA.fled) and (cB.current_hp <= 0 or cB.fled):
            if hp_pct_a > 0.60:
                outcome = "Clear Win"
            elif hp_pct_a >= 0.35:
                outcome = "Mod Win"
            elif hp_pct_a >= 0.10:
                outcome = "Close Win"
            else:
                outcome = "Too Close"
        elif (cB.current_hp > 0 and not cB.fled) and (cA.current_hp <= 0 or cA.fled):
            if hp_pct_b > 0.60:
                outcome = "Clear Def"
            elif hp_pct_b >= 0.35:
                outcome = "Major Def"
            elif hp_pct_b >= 0.10:
                outcome = "Minor Def"
            else:
                outcome = "Too Close"
        else:
            outcome = "Too Close"

        return outcome, turn

    def run_environment_suite(self, iterations: int = 100) -> Dict[str, Any]:
        envs = [
            ("Civil", "civil_spire"),
            ("High", "high_radiant"),
            ("Low", "low_radiant"),
            ("Neither", "the_neither")
        ]
        
        results = {}
        tiers = {}
        round_stats = {}

        for label, env_key in envs:
            counts = {
                "Clear Win": 0, "Mod Win": 0, "Close Win": 0,
                "Too Close": 0,
                "Minor Def": 0, "Major Def": 0, "Clear Def": 0
            }
            wins_a = 0
            rounds_list = []

            for _ in range(iterations):
                outcome, r_turns = self.run_single_battle(env_key)
                counts[outcome] += 1
                rounds_list.append(r_turns)
                if "Win" in outcome:
                    wins_a += 1

            # Convert to percentages
            pcts = {k: round((v / iterations) * 100) for k, v in counts.items()}
            results[label] = pcts

            # Calculate Round Statistics
            avg_rnd = round(sum(rounds_list) / len(rounds_list), 1) if rounds_list else 0.0
            min_rnd = min(rounds_list) if rounds_list else 0
            max_rnd = max(rounds_list) if rounds_list else 0
            round_stats[label] = {
                "avg": avg_rnd,
                "min": min_rnd,
                "max": max_rnd
            }

            # Calculate Tier Rating based on win rate & clear dominance
            win_pct = (wins_a / iterations) * 100
            clear_pct = pcts["Clear Win"]
            
            if win_pct >= 85 and clear_pct >= 50:
                tier_a = "S"
            elif win_pct >= 65:
                tier_a = "A"
            elif win_pct >= 40:
                tier_a = "B"
            elif win_pct >= 20:
                tier_a = "C"
            else:
                tier_a = "D"

            # Inverse for B
            win_pct_b = 100 - win_pct - (pcts["Too Close"])
            clear_pct_b = pcts["Clear Def"]
            if win_pct_b >= 85 and clear_pct_b >= 50:
                tier_b = "S"
            elif win_pct_b >= 65:
                tier_b = "A"
            elif win_pct_b >= 40:
                tier_b = "B"
            elif win_pct_b >= 20:
                tier_b = "C"
            else:
                tier_b = "D"

            tiers[label] = (tier_a, tier_b)

        mount_a_lbl = f" [{MOUNT_CATALOG[self.mount_a]['display']}]" if self.mount_a else ""
        mount_b_lbl = f" [{MOUNT_CATALOG[self.mount_b]['display']}]" if self.mount_b else ""
        return {
            "char_a": self.raw_a["name"] + mount_a_lbl,
            "char_b": self.raw_b["name"] + mount_b_lbl,
            "iterations": iterations,
            "results": results,
            "tiers": tiers,
            "round_stats": round_stats
        }

def print_clean_report(suite: Dict[str, Any]):
    char_a = suite["char_a"]
    char_b = suite["char_b"]
    iters = suite["iterations"]
    
    envs = [e for e in ["Civil", "High", "Low", "Neither"] if e in suite["results"]]
    
    print()
    print("=" * 68)
    print(f"COMBAT SUITE REPORT: {char_a.upper()} vs {char_b.upper()}")
    print(f"Iterations: {iters} per environment | Outcomes relative to {char_a}")
    print("=" * 68)
    
    # Environments on top header
    hdr = f"{'Outcome Category':<20} | " + " | ".join([f"{e:>9}" for e in envs])
    print(hdr)
    print("-" * 20 + "-+-" + "-+-".join(["-" * 9 for _ in envs]))
    
    rows = [
        ("Clear Win (>60%)", "Clear Win"),
        ("Mod Win (35-60%)", "Mod Win"),
        ("Close Win (10-35%)", "Close Win"),
        ("Too Close (<10%)", "Too Close"),
        ("Minor Def (10-35%)", "Minor Def"),
        ("Major Def (35-60%)", "Major Def"),
        ("Clear Def (>60%)", "Clear Def")
    ]
    
    for row_label, key in rows:
        row_vals = " | ".join([f"{suite['results'][e][key]:>8}%" for e in envs])
        print(f"{row_label:<20} | {row_vals}")
        
    print("-" * 20 + "-+-" + "-+-".join(["-" * 9 for _ in envs]))
    
    # Win rate summary row
    total_wins = []
    for e in envs:
        w_pct = suite['results'][e]['Clear Win'] + suite['results'][e]['Mod Win'] + suite['results'][e]['Close Win']
        total_wins.append(f"{w_pct:>8}%")
    print(f"{'TOTAL WIN RATE':<20} | " + " | ".join(total_wins))
    
    # Tier summary rows (capped for clean alignment)
    def format_tier_label(name: str) -> str:
        base = name.split()[0] if len(name) > 13 else name
        label = f"{base} Tier"
        return f"{label:<20}"

    tier_vals_a = " | ".join([f"{'Tier ' + suite['tiers'][e][0]:>9}" for e in envs])
    tier_vals_b = " | ".join([f"{'Tier ' + suite['tiers'][e][1]:>9}" for e in envs])

    print(f"{format_tier_label(char_a)} | {tier_vals_a}")
    print(f"{format_tier_label(char_b)} | {tier_vals_b}")

    # Round statistics rows
    if "round_stats" in suite:
        print("-" * 20 + "-+-" + "-+-".join(["-" * 9 for _ in envs]))
        avg_rnds = " | ".join([f"{suite['round_stats'][e]['avg']:>9}" for e in envs])
        min_rnds = " | ".join([f"{suite['round_stats'][e]['min']:>9}" for e in envs])
        max_rnds = " | ".join([f"{suite['round_stats'][e]['max']:>9}" for e in envs])
        print(f"{'Average Rounds':<20} | {avg_rnds}")
        print(f"{'Min Rounds':<20} | {min_rnds}")
        print(f"{'Max Rounds':<20} | {max_rnds}")

    print("=" * 68)
    print()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Clockwork Cities Full Environment Combat Simulator")
    mount_choices = ["none"] + sorted(MOUNT_CATALOG.keys())
    parser.add_argument("--char_a", type=str, required=True, help="Path to Character A JSON")
    parser.add_argument("--char_b", type=str, required=True, help="Path to Character B JSON")
    parser.add_argument("--env", type=str, default="all", choices=["all", "civil_spire", "high_radiant", "low_radiant", "the_neither"], help="Environment to test (default: all)")
    parser.add_argument("--iters", type=int, default=100, help="Number of matches per environment")
    parser.add_argument("--dist", type=int, default=40, help="Initial distance in feet")
    parser.add_argument("--mount", type=str, default="none", choices=mount_choices, help="Mount applied to BOTH sides unless overridden by --mount_a / --mount_b")
    parser.add_argument("--mount_a", type=str, default=None, choices=mount_choices, help="Mount for Character A (overrides --mount; supports mounted vs unmounted)")
    parser.add_argument("--mount_b", type=str, default=None, choices=mount_choices, help="Mount for Character B (overrides --mount; supports mounted vs unmounted)")
    args = parser.parse_args()

    eff_mount_a = args.mount_a if args.mount_a is not None else args.mount
    eff_mount_b = args.mount_b if args.mount_b is not None else args.mount
    sim = Simulator(args.char_a, args.char_b, args.dist, mount_a=eff_mount_a, mount_b=eff_mount_b)
    if args.env == "all":
        suite_data = sim.run_environment_suite(args.iters)
        print_clean_report(suite_data)
    else:
        # Run single environment and print focused table
        env_map = {
            "civil_spire": "Civil",
            "high_radiant": "High",
            "low_radiant": "Low",
            "the_neither": "Neither"
        }
        label = env_map[args.env]
        counts = {
            "Clear Win": 0, "Mod Win": 0, "Close Win": 0,
            "Too Close": 0,
            "Minor Def": 0, "Major Def": 0, "Clear Def": 0
        }
        wins_a = 0
        rounds_list = []
        for _ in range(args.iters):
            outcome, r_turns = sim.run_single_battle(args.env)
            counts[outcome] += 1
            rounds_list.append(r_turns)
            if "Win" in outcome:
                wins_a += 1
        pcts = {k: round((v / args.iters) * 100) for k, v in counts.items()}
        win_pct = (wins_a / args.iters) * 100
        clear_pct = pcts["Clear Win"]
        tier_a = "S" if (win_pct >= 85 and clear_pct >= 50) else ("A" if win_pct >= 65 else ("B" if win_pct >= 40 else ("C" if win_pct >= 20 else "D")))
        win_pct_b = 100 - win_pct - pcts["Too Close"]
        clear_pct_b = pcts["Clear Def"]
        tier_b = "S" if (win_pct_b >= 85 and clear_pct_b >= 50) else ("A" if win_pct_b >= 65 else ("B" if win_pct_b >= 40 else ("C" if win_pct_b >= 20 else "D")))

        mount_a_lbl = f" [{MOUNT_CATALOG[sim.mount_a]['display']}]" if sim.mount_a else ""
        mount_b_lbl = f" [{MOUNT_CATALOG[sim.mount_b]['display']}]" if sim.mount_b else ""
        suite_data = {
            "char_a": sim.raw_a["name"] + mount_a_lbl,
            "char_b": sim.raw_b["name"] + mount_b_lbl,
            "iterations": args.iters,
            "results": {label: pcts},
            "tiers": {label: (tier_a, tier_b)},
            "round_stats": {
                label: {
                    "avg": round(sum(rounds_list) / len(rounds_list), 1) if rounds_list else 0.0,
                    "min": min(rounds_list) if rounds_list else 0,
                    "max": max(rounds_list) if rounds_list else 0,
                }
            },
        }
        print_clean_report(suite_data)
