# 40 — Equipment Philosophy, Armor Tiers, Enhancements & Class Lists (AI Reference)

> **Scope:** Load when designing or updating equipment lists, armor/weapon progressions, enhancement scaling, Writs/Decrees gear grants, or adversary combat math.
> **Companion Canon in `AISummary/World/`:** [01_CorePhilosophy.md](01_CorePhilosophy.md) (materials & atmospheric decay), [02_History.md](02_History.md) (cartridge arms race), [04_SpireStructureAndLaws.md](04_SpireStructureAndLaws.md) (Spire weapon/armor laws & Arms Bunkers), [06_SocialStatus.md](06_SocialStatus.md) (Group Stewardship, Unit pricing, `Item / Quality` & Writs/Decrees).
> **Rules Implementation:** `Rules/04_EquipmentAndTech/` (`EquipmentCatalog.md`, `EquipmentLists/ItemList_01..10.md`, `Bombardier.md`, `RangedWeapons.md`, `NeitherTeck/`, `SocialClassEquipment/`).

---

## 1. Core Equipment Design Direction `[DESIGN DIRECTION — ACTIVE]`

### A. Vertical Math vs. Horizontal Privilege Split
- **Enhancements = Player-Level Driven (Not Status Driven):**
  - Fundamental combat enhancements (`+1`, `Striking`, `+1 Armor`, `Resilient`, `+2`, plus level-gated enhancement progression) scale strictly off **Player Level**, with **more weight placed on enhancements available by level**.
  - Keeps raw offense and raw defense tightly clustered across mixed-status parties, removes "pay-to-win Status tax" at character creation, and aligns cleanly with level-scaled encounters.
- **5 Social Standing Breaks = Variety, Modifications, Consumables & `Other` Flexibility:**
  - Rather than creating unplayable vertical AC/attack gaps, the **5 status breaks** govern **horizontal power and uniqueness**:
    1. **Base Armor Chassis & Legality** (starting armor access before Writs).
    2. **Armor & Weapon Modification Menu** (same core level enhancement math, but higher status breaks choose from a wider menu of specialized modifications—e.g., *Neither-Sealed*, *Silent/Dampened*, *Concealed Salon Weave*, *Quick-Release*, *Shock-Grounded*—while low status gets crude/noisy/jury-rigged versions).
    3. **Consumables & `Other` Apparatus:** The largest mechanical gap between low and high status lives here—more tactical answers, flexibility, and unique effects rather than inflated raw AC/attack.
    4. **Social Friction, Replacement & Upkeep:** Lower breaks feel genuine hardship in maintenance, visible cobbling, and Spire ward scrutiny.

### B. Base Equipment Access: Round-Down-to-10, Shoddy (`0–20`) & Armor Ladder
- **Equipment Status Rounding Rule:** For all equipment lists, **round current Status DOWN to the nearest 10** (`0, 10, 20, 30, 40, 50, 60, 70, 80, 90` — e.g., Status `65` → `60`, Status `28` → `20`).
- **Low Status (`0–20`) Uses ORC `Shoddy` Rules (`[PC1 p.269]`):**
  - Base items at Status **`0`, `10`, and `20`** are **Shoddy** (`–2` item penalty to checks/AC, half HP/BT) and severely restricted in chassis (no Heavy Armour), making very low status genuinely harsh using 100% standard ORC rules.
  - Status **`30` through `90`** uses normal (non-shoddy) equipment, separating out armor types, weapon tiers, and modifications cleanly.
- **Expandable Vertical Table Schema (Per Grouping):** Each of the 5 groupings uses a dedicated row-per-item table sorted by Status (`0..90`) so lists can grow indefinitely without breaking layout (e.g., Weapons: `Status | Weapon | Damage | Hands | Group | Traits`; Armour: `Status | Armour | AC | Dex Cap | Check | Speed | Str | Bulk | Group | Traits`).
- **ORC-Grounded Armor Separation (`[PC1 p.275]` + Setting Fill-Ins Where Missing):**
  - **Status `0–20` (Shoddy / Very Limited):** Shoddy Padded, Shoddy Leather, Shoddy Hide; **no Heavy Armour**.
  - **Status `30–40` (Working / Enlisted):** Studded Leather (`+2/+3`), Scale Mail (`+3/+2`), Chain Mail (`+4/+1`, *Noisy/Flexible*); **Splint Mail** (`+5/+1`, *Noisy*, no Bulwark) *(or Heavy Armour gated starting at `50`)*.
  - **Status `50–70` (Guild / Factor / Standard Noble):** Chain Shirt (`+2/+3`, *Flexible*), **Breastplate** (`+4/+1`, quiet), **Half Plate** (`+5/+1`, articulated), Tailored Armored Frock Coat (`+1/+3`, *Concealable*).
  - **Status `80–90` (Wall Merchant / Great House):** **Tailored Salon Weave** (`+2/+3`, *Comfort/Concealable*), **Bespoke Cuirass** (`+4/+1`, *Comfort*, `–1` Bulk), **Full Plate** (`+6/+0`, **Bulwark** `+3` Reflex vs. dmg).
- **Writs & Decrees Equalize Baseline Armor:**
  - A simple **Armor Writ / Decree** issued to a low-status PC immediately elevates their equipment tier (removing `Shoddy` and matching higher-status baseline armour) and can be granted symmetrically to both characters.
  - High-status PCs retain their advantage via **broader armor modification choices**, salon legality, Consumables, and `Other` items.

### C. Weapons: Status-Gated & Themed (Safe Because PF2e Weapon Math Is Tight)
- **Why Status-Gating Weapons Works Without Breaking Balance (Lv 5 `+1 Striking`, `+4` STR):**
  - Simple/cheap 1H (`Spear`/`Club`/`Hatchet`, `2d6+4`): **11.0** avg hit / **22.0** crit.
  - Dueling 1H (`Rapier`, `2d6+4, Deadly d8`): **11.0** avg hit / **26.5** crit.
  - Best martial 1H (`Longsword`/`Battle Axe`, `2d8+4`): **13.0** avg hit / **26.0** crit.
  - Precisely **because** the raw damage spread between a lower-tier weapon (e.g., *Light Pick* / *Club* / *Spear*) and a higher-tier martial weapon (*Longsword*) is only **~0–2 damage per hit**, **weapons CAN be cleanly gated and themed by Social Status** without making low-status characters non-viable.
- **What Actually Drives Matchup Outcomes:** Between comparable combatants (e.g., a Lv 6 Soldier in Chain Mail + Shield + Light Pick vs. a Lv 7 Soldier or a Lv 8 Noble in Full Plate + Shield + Longsword), outcomes are driven primarily by **level (HP pool & proficiency), feats, armor tier, and tactics**—allowing weapon choice to serve as a strong, visible **Social Status and class-identity marker** rather than a runaway math wall.
- **Additional Status/Access Markers on Weapons:** Beyond base weapon availability by Status, higher standing unlocks **Unit finish/prestige**, **Spire Sword Rights / Fair Steel dueling blades** (Hardness 9–10), **complex industrial arms** (repeating crossbows, Neither cartridge guns), and **wider modification menus** on level-driven enhancements.

### D. Long-Term Sheet Architecture: Class Base Gear + 4 Role Enhancement Sheets `[TARGET ARCHITECTURE]`
To avoid overloading individual class sheets and eliminate `15×` maintenance drift, equipment is split into **two clean layers**, both organized into the same **5 groupings**:
- **The 5 Equipment Groupings:**
  1. **`Weapons`** — Melee and ranged weapons (class-specific weapons like Marksman ranged options live directly here).
  2. **`Armour`** — Worn armor chassis by Social Status + armor enhancements & modifications.
  3. **`Defence`** — Shields and reactive defense devices (cleanly separated from worn `Armour`; makes the *Shield OR Reactive Defense* Third-Item rule explicit).
  4. **`Other`** — Utility apparatuses, rigs, save-boosters, and specialty gear.
  5. **`Consumables`** — Biochemical serums, tactical vials, flares, and disposable tools.
  *(No separate `Class Other` category is needed—class-specific options live directly inside that class's 5 groupings.)*

- **Layer 1 — Class Base Gear Sheets (1 Compact Sheet per Core Class):**
  - Lists **Base Items only** across the 5 groupings, sorted by Status (`0, 10, 20 ... 90`, with `0–20` `Shoddy`).
  - Stays lean and readable on a single reference sheet per class.

- **Layer 2 — 4 Shared Role Enhancement Sheets (by Level & Social Status):**
  - Instead of duplicating enhancements across 15 classes, enhancements and modifications live on **4 Role Enhancement Sheets**:
    1. **`Martial`** (*Soldier, Marksman, WarRider, Pugilist, Officer*)
    2. **`Scout`** (*Rake, Scout, Survivor, Clockwork Rifleman*)
    3. **`Support`** (*Clockwork Engineer, Chirurgeon, Scholar*)
    4. **`Influence`** (*Noble, Merchant, Grey Marketeer*)
  - Each Role Enhancement Sheet is broken down by the same 5 groupings (`Weapons`, `Armour`, `Defence`, `Other`, `Consumables`) showing unlocks by **Level (`1–10`)** and **Min Status (`30–90`)**.

- **Modification Cap & Stepped Thematic Damage Progression:**
  - **Slots per Item:** Every eligible item takes its highest unlocked **Core Enhancement** (`+1`, `Striking`, `+1 Armour`, `Resilient`, `+2`) **plus up to `1` Modification at Levels `2–5`, expanding to `2` Modifications at Levels `6–10`**.
  - **Max `1` Damage-Adding Mod per Weapon (Stepped Tiers):** Early levels unlock compact thematic damage mods (**Lv 3 = `+1` damage**, e.g., *Viper* `+1` Poison / *Spark-Needle* `+1` Elec / *Ember-Flint* `+1` Fire; **Lv 6 = `+2` damage**, e.g., *Everburn* `+2` Fire / *Venom-Feed* `+2` Poison / *Voltaic Coil* `+2` Elec) before stepping up to full **Lv 8 `+1d6` Elemental Clockwork Modules** (+ crit effects). A new damage mod replaces the prior tier rather than stacking, eliminating dead levels (`Lv 3, 6, 7, 9`) without inflating math.
- **Core Balance Invariant (`Status 40 == Status 90` Raw Potential):**
  - At every character level, **Status 40 options MUST match Status 90 in raw combat potential** (same core `+1` / `Striking` / `+1 Armour` / `Resilient` / `+2` and stepped `+1` / `+2` / `+1d6` damage ceiling).
  - **Status 90's Advantage = Breadth, Not Raw Numbers:** Higher Status unlocks **more options** (wider menus of armor/weapon modifications, specialized utility, concealment/comfort, Consumables, and `Other` effects)—never runaway vertical stat inflation over Status 40.
  - *(Very low Status `0–20` remains intentionally harsh/`Shoddy` at baseline until bridged by a Writ or Decree).*
- **Single-Source-of-Truth / Anti-Drift Rule (No Repeated Rules Prose):**
  - **General equipment & area-use rules** (Status round-down-to-10, `0–20` Shoddy, Spire carry laws, Fair Steel / dueling sword rules, Shield vs. Reactive Defense, Mod-slot cap, Writs/Decrees) live **once** in the general Status / Equipment Rules and Class Description—**never repeated** inside individual class gear or role enhancement sheets.

### E. Adversary Design & Defensive Creep Calibration
- **PC-Class Adversaries (Not Bound by Traditional PF2e Monster Builds):** A large share of foes are built using **Core Classes** and the same Social Status gear rules (symmetric world logic: Warrens vs. Warrens is even; Warrens vs. Great House is intentionally lopsided until out-tacticked).
- **Expected Enemy Attack Bonus Bump:** Because Clockwork Cities parties stack defense faster than standard PF2e (Writs/Decrees, Noble/Merchant/Grey Marketeer Directives, Soldier *Sharing Shield Defense*, Engineer *Deflection Flare*, *Jitter Shunt*, *Predictive Counter-Measure*), **creatures and elite adversaries will generally receive a calibrated attack bonus bump** (`+1` to `+2`, or via enemy Directives/tactics). Equalizing baseline armor via Writs prevents low-status PCs from getting double-penalized by this bump.

---

## 2. Consolidated Setting Equipment Canon (From `AISummary/World/`) `[CANON]`

- **Rare Materials & Clockwork Parts (Replaces Magic Runes — `01_CorePhilosophy.md`):**
  - `+1` Tier: *Ebon Leather*, *Niracrest Metal*, *Niracrest Weave*.
  - `+2` Tier: *Gildrod Leather*, *Mitheral Metal*, *Mitheral Weave*.
  - `+3` to `+5` / Relic Tier (`Item Lv 11–12`, outside retail): Era 1 alloys, deep-abyss carapaces, sky-iron.
  - **Clockwork Parts (Property Runes):** Phosphorus strike chambers (*flaming*), endothermic siphon valves (*frost*), piezo-capacitive studs (*shock*), pneumatic reels (*returning*), articulated chassis (*shifting*), inertia buffers (*fortifying*).
  - **Atmospheric Decay:** Neither gear in Aither loses clockwork function immediately and leaches `–1`/wk–mo; Elven gear in Zone/Neither degrades `–1`/day (hermetic canisters in Zone slow to 2-in-6/mo). Gunpowder fails outside Aither (`d10` check; 20%/day spontaneous detonation unless insulated).
- **Neither Cartridge Weapons & Monopoly (`02_History.md`, `04_SpireStructureAndLaws.md`):**
  - Non-projectile energy arms powered by rechargeable catalytic cartridges (~20× civil cell density). Permanent charging dynamos exist only in Spires, Dwarven/Deep One cities, and major frontier hubs.
  - Inside Spires: unloaded chassis may stay with owners; **charged cartridges & radiant converters** stay locked in **6 Arms Bunkers** unless checked out with warrants, **King's Rite** (Great Houses/high nobles/Wall Merchants/ministers), or **Ward-Level Rite** (swords/crossbows).
- **Spire Weapon & Armor Laws (`04_SpireStructureAndLaws.md`):**
  - **Free Citizens:** Unarmed + mundane `1d4` utility knives only (no runes/exotic alloys/mods; concealed arms = insurrection / syndicate annihilation).
  - **Sword Rights (`Status 65+` Standard Nobles, `80+` Wall Merchants, `85+` Great Nobles):** Mundane `1d6` **Fair Steel** dueling blade (almost exclusively **rapiers**; zero runes/alloys/mods). On-duty livery **Retainers** may carry any mundane `1d6` weapon *except* a rapier. Lesser Nobles (`55–65`) have **no** Sword Rights.
  - **Civilian Spire Armor:** Padded or Leather styled as clothing (concealed weave over-garments permitted; visible combat rigs banned). Heavier armor/peace-bonded arms allowed only while transiting directly to an exit. **Outside Outer Walls:** Spire weapon/armor laws do **not** apply.
- **Group Stewardship, Unit Pricing & Writs (`06_SocialStatus.md`):**
  - **No Personal Ownership:** All slotted gear belongs to the sponsoring group; refreshed automatically in downtime. `Share` is discretionary prestige/bribe cash (`Share` firewall: Spire `List` buys turn into the house; enhancements cost `×3`).
  - **Unit Pricing:** Mundane gear priced at `1` coin of local ward currency across 3 visual grades (*Struggling 5× down*, *Ward Standard 1×*, *Flaunting 10× up*).
  - **Writs & Decrees:** *Group Writ* (internal grant, revocable by group), *Decree* (external group grant, hierarchical diplomatic rules), *Royal Decree* (Crown apex, `Item 11–12` relics). 3 tiers: *Lesser* (no auto-replace), *Standard* (auto-replaced), *Greater* (unique item with `gp` fallback).

---

## 3. Prototypes & Open Development Items `[PAUSED PENDING PLAYTEST]`
- **Existing Prototypes (`Rules/_drafts/`):**
  - Class Base-Gear Sheets: `Equipment_Soldier.md`, `Equipment_Noble.md`.
  - Role Enhancement Sheets: `Enhancements_Martial.md`, `Enhancements_Influence.md`.
- **Paused Rollout:** Hold off on generating the remaining 13 Class Base-Gear sheets and the `Scout` / `Support` Role Enhancement sheets until live playtesting validates the layout, pacing, and balance.
- **Open Tuning Items After Playtesting:**
  1. **Modification & Stepped-Damage Tuning:** Verify the `1` mod (Lv `2–5`) / `2` mods (Lv `6–10`) cap and `+1` (Lv 3) → `+2` (Lv 6) → `+1d6` (Lv 8) weapon damage curve across the 5 status breaks.
  2. **Splint vs. Half Plate Split:** Lock in whether Heavy Armour starts at Status `40` (Splint with `Noisy`) or Status `50–70` (Splint & Half Plate together).
  3. **Slot Counts & Consumable Budgets:** Confirm how many `Other` and `Consumables` picks each class/status gets per level on the character sheet.
  4. **Adversary Attack Bump Calibration:** Playtest `+1` / `+2` creature attack scaling against Writ-equalized Lv 2 and Lv 6 parties with active Directives and reaction AC defenses.
