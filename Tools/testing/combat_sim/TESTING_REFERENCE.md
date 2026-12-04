# Combat Simulator Testing Architecture & Benchmark Reference

> **Directory:** `Tools/testing/combat_sim/`  
> **Last Updated:** December 2026 (E10 + Capstone Mastery, 15 Core Classes, & Expanded CreatureCodex Roster)

This document records the exact operational rules, architectural extensions, command patterns, and calibrated baseline findings for the **Combat Simulator** (`combat_sim.py`) to streamline future testing cycles.

---

## 1. Core Mechanics & Architecture Codified in `combat_sim.py`

### Primary Balancing Diagnostic: AP Pool vs. Desired Expenditure Ratio
> [!IMPORTANT]
> **First-Line Diagnostic When Class Balance is Off:**
> When balance testing indicates a class is under-performing or over-performing, **the very first metric to audit is the character's AP balance versus their current desired round-to-round expenditures**:
> - **AP is the Primary Balancing Lever:** Because AP is a character's inherent biological/neurological capacity to handle NeitherTeck, moving the AP pool or individual AP costs up or down by even **1 to 2 points** has a massive, non-linear impact on any Neither-based class.
> - **The Expenditure Ratio Audit:**
>   - *Starved (< 1.0 Ratio):* If desired actions (e.g. Strike 3 AP + Reaction 2 AP = 5 AP) exceed available pool (e.g. 4 AP), the class collapses or suffers a 30%+ win rate drop because their action engine stalls.
>   - *Calibrated Sweet Spot (1.0 to 1.3 Ratio):* The player can afford their core offensive loop OR defensive reaction, but cannot spam both every turn without making hard tactical sacrifices.
>   - *Over-Saturated (> 1.5 Ratio):* If a character can comfortably pay for full multi-attack weapon discharges, telemetry buffs, AND reactive deflection shields every single round with AP to spare, the class becomes an unkillable powerhouse.
> - *Rule of Thumb:* Before tweaking base attack bonuses, saving throws, or damage dice, test adjusting **AP pool capacity (+1/-1 AP)** or **ability AP costs**.

### Special Simulator Caveat: Clockwork Rifleman Over-Level Testing
> [!WARNING] Clockwork Rifleman Simulator Calibration Note
> **This class intentionally tests OVER-LEVEL in the 1v1 combat simulator.**
> - **Simulation Assumption:** The 1v1 simulator assumes ideal party positioning and 40–60 ft starting distances, applying the **Cartridge Lethal Precision** bonus (+1d6 to +3d6) across all shots.
> - **Actual Play Vulnerability:** In real tabletop play, the bonus damage strictly requires firing at targets **15+ feet away**. Riflemen suffer acute vulnerabilities when starting in confined interior spaces, tight corners, or against fast ambushers with short starting ranges (<15 ft) where enemies close immediately and suppress their precision damage bonus.

### A. PF2e Saving Throw & Exotic Ability Engine
- **Method:** `Simulator._execute_save_ability(attacker, defender, weapon)`
- **4-Degree PF2e Logic:**
  - `Crit Success (diff >= +10)`: 0 damage.
  - `Success (diff >= 0)`: Half damage (`base_dmg // 2`).
  - `Failure (diff < 0)`: Full damage (`base_dmg`).
  - `Crit Failure (diff <= -10)`: Double damage (`base_dmg * 2`).
  - **Natural 20 / Natural 1:** Shifts degree up or down by 1 step.
- **Weapon Schema Fields:**
  - `save_type`: `'ref'`, `'fort'`, or `'will'` (triggers save resolution instead of AC attack roll).
  - `save_dc`: Integer DC (e.g. DC 20 for Lv 5, DC 26 for Lv 10).
  - `save_damage_dice`: String (e.g. `'3d8'`, `'6d8'`).
  - `save_flat_damage`: Integer flat bonus (e.g. 4, 8).
  - `action_cost`: AP/actions required (typically 2 for area attacks).
  - `cooldown_rounds`: Rounds between uses (0 = spammable every round).

### B. Neither-Tech Pulse Generators (Harmonic Defense)
- **JSON Object Key:** `abilities.pulse_defense` inside character templates:
  ```json
  "pulse_defense": {
    "name": "Tier 1 Agile Shunt Node",
    "ap_cost": 1,
    "ref_bonus": 3,
    "ref_dr": 2,
    "fort_bonus": 0,
    "fort_dr": 0,
    "will_bonus": 0,
    "will_dr": 0,
    "civil_spire_legal": false
  }
  ```
- **Rules Enforced in Code:**
  1. **Reactive AP Cost (Min 1):** Triggered against incoming saving throw attacks; character must possess unspent AP.
  2. **Zero AC Impact:** Does not alter physical AC or trigger on physical attacks (`B`, `P`, `S`).
  3. **Mutual Shield Exclusion:** Automatically suppressed if `shield_block: true` or `shield_hp > 0`.
  4. **Two-Handed Weapon / Rifle Incompatibility:** Suppressed if `active_weapon_is_two_handed` is true.
  5. **Civil Spire Ban:** Suppressed in `civil_spire` environment unless explicitly marked legal.
  6. **Vector-Specific Damage Reduction (DR):** Pulse DR only applies against the matching save vector (Reflex, Fortitude, or Will). Mismatched saves receive 0 bonus and 0 DR.

---

## 2. E10 + Capstone Progression & Expanded Roster

- **E10 Level Caps (Enforced by `validate_templates.py` & `template_schema.json`):**
  - **PCs / NPCs (`templates/`):** Levels **1–10** vertical cap + **`capstone_milestones` (0–6)** at Level 10 (`*_lv10_capstone.json` for all **15 Core Classes**, including `Marksman` and `WarRider`).
  - **Creatures / Adversaries (`creatures/`):** Levels **1–14** (`PL+4` Campaign Cataclysm cap matching `CreatureCodex/01_CreatureCodex.md §10`; legacy Lv 15 files removed).
- **Engine Mechanics Supported in `combat_sim.py`:**
  - E10 Lv 10 `3d6` precision scaling (`ClockworkRifleman` & `Scholar`), Marksman `rapid_twin_shot` / `reduced_bow_map` / `ignore_physical_resistance`, **Universal Per-Side Mounted Combat** (`--mount`, `--mount_a`, `--mount_b` with `spire_horse`, `outland_stallion`, `dire_boar`, `titan_boar`, `clockwork_horse`; any class gets mount speed, ranged kiting, and 1-action Command Charge Support/Strike with shared MAP; **WarRider** automatically upgrades its Bonded War-Mount by level `Young/Mature/Incredible/Specialized` plus `+2` Mounted Weapon Expertise, 0-action `Instinctive Spur`, `Saddleborn Reflexes`, and Capstone `Cuirassier's Bastion`), Clockwork `construct_armor_hardness` (halves Hardness & –2 AC at ≤50% HP), `fast_healing`, `quickened_strike`, `cognitive_frenzy`, `blood_siphon_heal`, `damage_immunity_electricity`, and native `flee_at_50_hp` (50% Disengagement Rule).

### Creature Template Roster (`Tools/testing/combat_sim/creatures/`)

1. **Physical Wilderness Fauna (`creature_bear_*`, `creature_wolf_pack_*`):** Levels 1, 3, 5, 7, 10 (Berserk & Flee variants).
2. **Exotic Saving Throw Creatures (`creature_acid_spitter_*`, `creature_spore_sprayer_*`, `creature_disorientor_*`, `creature_scorpion_*`):** Levels 1, 3, 5, 7, 10 (Reflex / Fortitude / Will saves).
3. **Expanded CreatureCodex Suite (`codex_*.json`, Levels 1–14, generated by `generate_codex_creatures.py`):**
   - *Aberrant Humans:* Warren Goblin (`Lv1`), Troglodyte (`Lv3`), The Beast (`Lv5`), Spire Vampire (`Lv5`, `Lv7`), Vampire Patriarch (`Lv11`).
   - *Neither Fauna, Saurians & Crucible Bosses:* Badland Slasher (`Lv2`), Neither-Whorl Wolf (`Lv4`), Slag-Shell Clubtail (`Lv6`), Neither Storm Drake (`Lv7`, `Lv9`), Iron-Crest Ceratops (`Lv8`), Bore-Shaft Tunnel Worm (`Lv8`), Cinder-Jaw Apex Tyrant (`Lv10`), Abyssal Bore-Leviathan (`Lv12`), Apex Neither Colossus (`Lv13`), Deep Void Sovereign (`Lv14`).
   - *Clockwork Automatons (Construct Armor):* Clockwork Watchman (`Lv2`), Enforcer Sentinel (`Lv5`), Kiln-Fired Neithercrete Hulk (`Lv9`), Royal Clockwork Colossus (`Lv10`), Mitheral Sovereign Warden (`Lv13`).
   - *Spire Civil & Martial Humanoids (Civil-Spire-Legal):* Ward Constable (`Lv1`), Syndicate Enforcer (`Lv2`), Guild Master Duelist (`Lv4`), King's Guard Footman (`Lv6`), King's Guard Inquisitor (`Lv9`).

---

## 3. Calibrated Benchmark Baselines

### A. The "Encounter Reduction" Rule for Wilderness Exploration
- When evaluating wilderness survival for backline / technical classes (e.g. Scholar, Artisan):
  - **Equal-Level 1v1 Duels (Lv 5 vs Lv 5):** Technical classes win 15% to 35% of fights, lasting ~2.8 to 3.2 rounds.
  - **-2 to -3 Level Reduction (Standard Wilderness Exploration Encounter):**
    - Lv 5 Scholar vs Lv 3 Creature: **92% to 94% win rate** in Flee mode.
    - Lv 10 Scholar vs Lv 7 Creature: **91% to 93% win rate** in Flee mode.
  - *Design Rule:* Always test backline survival with a -2 to -3 level buffer when simulating standard travel hazards, or test in party composition rather than 1v1.

### B. Survival Impact of Pulse Devices
- **Death Round Extension on Loss:** Extends survival by **+0.25 to +0.50 rounds** for squishy classes (Scholar), and **+0.10 to +0.20 rounds** for sturdy classes (Engineer).
- **Win Rate Gain:** Translates to **+3% to +5% win rate** for Scholar, and **+9% to +12% win rate** for Clockwork Engineer against matched threats.
- **Party Multiplier:** In a 4-PC party, a +0.5 round delay before dropping buys **3 to 9 additional ally actions**, turning party wipes into tactical victories.

---

## 4. Key CLI Commands & Validation Scripts

### Run Template Validation
Always run before starting simulations to verify schema compliance:
```powershell
python Tools/testing/combat_sim/validate_templates.py
```

### Standard Head-to-Head Duel (On Foot, Both Mounted, or Mounted vs. Unmounted)
```bash
# On foot
python Tools/testing/combat_sim/combat_sim.py --char_a Tools/testing/combat_sim/templates/scholar_lv5.json --char_b Tools/testing/combat_sim/creatures/creature_acid_spitter_flee_lv5.json --env low_radiant --iters 500

# Mounted vs. Unmounted (Side A mounted, Side B on foot)
python Tools/testing/combat_sim/combat_sim.py --char_a Tools/testing/combat_sim/templates/warrider_lv5.json --char_b Tools/testing/combat_sim/templates/soldier_lv5.json --mount_a outland_stallion --mount_b none --env the_neither --iters 500

# Mounted vs. Mounted (both sides on Outland Stallions — isolates WarRider's bonded mount advantage)
python Tools/testing/combat_sim/combat_sim.py --char_a Tools/testing/combat_sim/templates/warrider_lv5.json --char_b Tools/testing/combat_sim/templates/soldier_lv5.json --mount outland_stallion --env the_neither --iters 500
```

### Batch Audits & Generator Scripts
- `generate_e10_roster.py`: Generates Marksman & WarRider (Lv 1–10) plus Level 10 Capstone Mastery (`*_lv10_capstone.json`) templates for all 15 Core Classes.
- `generate_codex_creatures.py`: Generates all 27 CreatureCodex adversaries (`codex_*.json`, Levels 1–14).
- `run_e10_15class_benchmark.py`: Runs the E10 + Capstone benchmark across all 15 Core Classes vs. CreatureCodex adversaries.
- `generate_save_creatures.py`: Regenerates exotic saving throw creature templates across levels 1, 3, 5, 7, 10.
- `generate_1v1_creatures.py`: Generates physical bear/wolf templates.
- `run_wilderness_gauntlet.py`: Runs multi-thousand battle matrix across classes and environments.

