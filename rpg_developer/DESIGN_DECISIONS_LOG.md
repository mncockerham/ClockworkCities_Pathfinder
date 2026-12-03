# Clockwork Cities Pathfinder — Design Decisions Log

> **Purpose:** Record *why* important mechanical, structural, and setting decisions were made—and which tempting alternatives were rejected—so you don't accidentally undo hard-won fixes or re-debate settled problems after a multi-month break.

---

## How to Add an Entry
Whenever you settle a non-obvious rule debate, add a short row or section below noting:
1. **Decision** (what the canon rule is)
2. **Why** (the table/balance/setting problem it solves)
3. **Rejected Alternative** (what sounded appealing but broke play)
4. **Canonical Files** (where the rule lives)

---

## Core System & Philosophy Decisions

### DD-01: Non-Combat Is Descriptive; Combat Is Prescriptive
- **Decision:** Social status, ward transit, institutional hierarchies, and downtime interactions are **descriptive narrative tools**, whereas combat (action economy, DCs, AC, wound thresholds, ranges) is **exact mechanical math**.
- **Why:** Prevents Spire society and law from turning into a bureaucratic tax code that stalls roleplay, while keeping life-or-death combat fair, transparent, and predictable.
- **Rejected Alternative:** Writing rigid DC tables and bookkeeping rules for every ward toll, salon conversation, and legal interaction.
- **Canonical Files:** `AISummary/00_RulesFoundation.md`, `World/02_WorldAndLaw.md`, `World/03_SocialClasses.md`

### DD-02: Zero Mid-Combat Wound Math (Post-Combat Trauma Application)
- **Decision:** During active combat, players track only two running numbers—**Lethal Damage** and **Nonlethal Damage**. Critical and Mortal wound penalties apply **after combat** (reflecting adrenaline), and `Total HP ≤ 16` uses flat `3 Mortal / 3 Critical` bands instead of `⌊Max HP / 4⌋`.
- **Why:** Eliminates spreadsheet recalculations and shifting condition penalties in the middle of initiative, while ensuring Level 1 characters still have a meaningful Regular HP buffer (e.g., 10 Regular HP at 16 Max HP).
- **Rejected Alternative:** Applying debuffs mid-combat as HP crosses thresholds (slowed down combat and caused death spirals) or applying `⌊HP/4⌋` to low-HP Level 1 casters.
- **Canonical Files:** `AISummary/20_Healing.md`, `Rules/03_CoreSystems/Healing.md`

### DD-03: No Supernatural Magic — Tech + Concoctions Only
- **Decision:** All PF2e spell effects are either replaced by **Clockwork/Neither Technology (Devices)** or **Biomedical Concoctions**, or removed. Neither-tech operates at 100% in the Neither, attenuated (half) in the Zone, and 0% in pure Aither.
- **Why:** Keeps the Victorian steampunk/industrial-alchemy tone intact and creates distinct tactical environments (Saturated Spire/Warrens vs. Low-Radiant Frontier vs. Unpowered Wilderness/Aither) where different classes shine.
- **Rejected Alternative:** Allowing standard PF2e arcane/divine spellcasters alongside steampunk gear (undermined the world's core premise and invalidated technology scarcity).
- **Canonical Files:** `AISummary/10_Magic.md`, `AISummary/30_ClassEnvironments.md`, `Rules/04_EquipmentAndTech/NeitherTeck/`

---

## Class & Balance Decisions

### DD-04: Three-Tier Actor Framework (Core / NPC / Creature)
- **Decision:** `Classes/Core/` classes are used symmetrically by PCs, key NPCs, and humanoid adversaries. `Classes/NPC/` civilian classes are intentionally tuned **a few levels weaker** than Core classes. `CreatureCodex/Templates/` holds modular templates for non-humanoid threats.
- **Why:** Lets GMs populate the world with realistic craftsmen, laborers, and sailors without encouraging players to build underpowered civilian PCs, while keeping full humanoid adversaries cleanly balanced against PCs.
- **Rejected Alternative:** Making Commoner/Laborer fully competitive with Core PC classes (diluted class identity and cluttered player choices).
- **Canonical Files:** `.agents/AGENTS.md`, `AISummary/00_RulesFoundation.md`, `Classes/NPC/`, `CreatureCodex/Templates/`

### DD-05: Chirurgeon Uses Unarmored Caster Chassis + Save-Only Abilities
- **Decision:** The Chirurgeon is trained only in Unarmored Defense and Simple/Unarmed weapons, uses `INT` for AC (Analytical Defense), scales abilities via `INT`/`WIS` multipliers, and triggers Fortitude/Reflex saves rather than weapon attack rolls.
- **Why:** Self-enforcing balance—prevents players from treating the Chirurgeon as a heavy-armored frontline martial with free healing and force fields.
- **Rejected Alternative:** Giving Chirurgeon martial armor/weapon proficiencies (turned it into an unkillable frontliner in `combat_sim` benchmarks).
- **Canonical Files:** `Classes/Core/Chirurgeon.md`, `AISummary/20_Healing.md`

### DD-06: Social Class & Character Class Are Independent (With One Exception)
- **Decision:** Any social class can play any character class, except the **Noble** and **Merchant** classes require matching starting Social Status because their class features represent legal estates, guilds, and cartels.
- **Why:** Encourages rich concepts (e.g., Noble Survivor, Merchant Soldier) without artificial gatekeeping, while preventing nonsensical mechanics like an impoverished outlaw wielding Great House Privy Council privileges.
- **Rejected Alternative:** Restricting character classes to specific social brackets or requiring heavy "justification" essays at character creation.
- **Canonical Files:** `AISummary/00_RulesFoundation.md`, `World/03_SocialClasses.md`, `Rules/01_CharacterCreation/createacharacter.md`

### DD-07: Opportunity Cost Engine for Starting Social Class (Draft — `edges.md`)
- **Decision:** Rather than piling punitive roleplay restrictions onto high-status Nobles/Merchants, draft customization uses a **12-Point Edge Budget** where higher starting Social Class costs more Edge Points.
- **Why:** Complex social restrictions often invite rules-lawyering rather than deterring power-gaming. Hard opportunity cost at character creation makes low-status characters mechanically competitive via extra combat/heritage/skill Edges.
- **Rejected Alternative:** Trying to balance Noble wealth and sword rights purely with narrative drawbacks.
- **Status:** Draft concept in `Rules/_drafts/edges.md` (not yet promoted to core canon).

---

## Setting, Law & Equipment Decisions

### DD-08: Hard Civil Spire Weapon Law (Zero Loopholes)
- **Decision:** Inside Civil Spire wards, civilians may carry only fists and **1d4 mundane knives**. Only Standard Nobles (Status 65+), Wall Merchants, Great Nobles, and their retainers may carry a **1d6 mundane dueling blade**—with **no exotic materials, no runes, and no clockwork mods**.
- **Why:** Keeps urban Spire intrigue tense and distinct from frontier warfare, gives Social Status real teeth, and prevents endless player attempts to smuggle disguised warhammers or clockwork swords into salons.
- **Rejected Alternative:** Allowing class-feat exemptions, disguised cane-swords, or minor clockwork upgrades inside Civil Spire wards.
- **Canonical Files:** `AISummary/00_RulesFoundation.md`, `World/02_WorldAndLaw.md`, `World/03_SocialClasses.md`

### DD-09: Independent Social Skills (`Understanding`) & Roll-Free Specific Play
- **Decision:** Social skills advance on a separate class-tiered track (`7 / 5 / 4 / 3` advancements across Levels 1–10 + Capstone; previously `13 / 10 / 6 / 5` across 1–20) independent of combat/exploration skill increases, with a 4-tier specificity scale (`Broad +0` to `Specific Person +3`). Aligned, reasonable requests to specific contacts require **no d20 roll**; rolls happen only when the Storyteller deems the outcome uncertain or risky (which also triggers an upfront Inquisitive Ripple warning).
- **Why:** Rewards roleplay-focused characters without forcing them to sacrifice combat/utility skills, and prevents absurd dice failures when talking to a trusted contact about routine matters.
- **Rejected Alternative:** Tying all social competence to standard PF2e Diplomacy/Society skill increases and requiring a d20 roll for every social interaction.
- **Canonical Files:** `AISummary/00_RulesFoundation.md`, `Rules/02_SkillsAndFeats/Skills.md`, `Rules/02_SkillsAndFeats/MasterSkillsReference.md`

---

## Repository & Tooling Decisions

### DD-10: Flat 4-Pillar Root Layout + Auto-Discovering Print Builder
- **Decision:** Promoted `World/`, `Classes/`, and `Rules/` directly to the repo root alongside `AISummary/`, `Tools/`, `SourceDocuments/`, `Output/`, and `rpg_developer/`. Underscore folders (`_drafts/`, `_templates/`) are automatically excluded from standard printable DOCX builds.
- **Why:** Supports working on World, Classes, and Rules independently, keeps SVG assets beside the Markdown files that reference them, and lets `Tools/build_printable_books.py` rebuild any single book or all three with zero manual manifest maintenance.
- **Rejected Alternative:** Keeping World lore, Equipment, testing scripts, and drafts all mixed inside `ClockworkPathfinder/Rules/`.
- **Canonical Files:** `.agents/AGENTS.md`, `Tools/build_printable_books.py`, `rpg_developer/DEVELOPER_GUIDE.md`

### DD-11: Downtime Is an Automatic Social-Class Reset (Zero Player Bookkeeping)
- **Decision:** Between adventures, downtime requires **no player interaction**—characters automatically reset to their Social Class & House/Institutional baseline. Surplus transitory goods/coin beyond Social Class expectations are consumed off-screen, while any damaged/destroyed standard gear within Social Class expectations is automatically restored.
- **Why:** Eliminates tedious spreadsheet tracking of rent, taxes, mundane ammo/wardrobe wear, and downtime chores while keeping Social Status meaningful and ensuring players return to every adventure equipped appropriately for their rank.
- **Rejected Alternative:** Requiring players to manually budget monthly upkeep ledgers, track replacement costs for everyday gear, or run separate crafting/income downtime minigames between adventures.
- **Canonical Files:** `Rules/03_CoreSystems/ResourcesAndWealth.md` (§6), `Rules/03_CoreSystems/SocialClassAndCorruptionRules.md`, `AISummary/00_RulesFoundation.md`

### DD-12: Level 10 Vertical Cap + Capstone Mastery (E10 Progression — `NietherTeck10`)
- **Decision:** Vertical character levels cap at **Level 10** (`+10` level-based proficiency ceiling; retail store ceiling at **Item Level 10**; out-of-store Capstone Relics at **Item Levels 11–12**; Creature Codex ceiling at **Level 14**, `PL+4`). Post-Level 10 progression grants **Capstone Mastery Milestones** every 1,000 XP / story arc for horizontal growth (Capstone Feats including up to 2 grounded Lv 12–14 feats, Institutional & Social Mastery, Masterwork/Relic Calibration, or one-time Veteran Defensive Polish). Social Advancements compress to **`7 / 5 / 4 / 3`** across Levels 1–10 so social specialists still reach *Legendary* by Level 9–10.
- **Why:** Preserves grounded Victorian human physicality, keeps Civil Spire law enforcement (Level 5–6 King's Guard squads) and firearms/mega-fauna permanently dangerous, eliminates PF2e Level 13–20 superheroic/rune bloat (*Major Striking*), and keeps long campaigns rewarding via horizontal mastery.
- **Rejected Alternative:** Full 1–20 vertical leveling (rendered Spire constables mathematically irrelevant past Level 11, required inventing pseudo-magical Level 15–20 tech, and strained Active Surge AP math) or a hard dead-stop at Level 10 with no post-cap progression.
- **Canonical Files:** `Rules/01_CharacterCreation/createacharacter.md` (§9), `AISummary/00_RulesFoundation.md`, `AISummary/10_Magic.md`, `Rules/02_SkillsAndFeats/Skills.md`, `Rules/04_EquipmentAndTech/EquipmentCatalog.md`, `CreatureCodex/01_CreatureCodex.md`

### DD-13: Commercial Battle Consumables — Fixed DC 13, 1-Action Throw, Strictly Below Class Power
- **Decision:** Characters (especially wealthy **Nobles**, **Merchants**, and **Grey Marketeers** with high Monthly Spending and `+4/+6/+4` bonus Consumable Slots) can purchase off-the-shelf **Commercial Battle Consumables & Pocket Gadgets** (`EquipmentCatalog.md §8`, `3–10 gp` each, adapting ORC *Player Core*, *Guns & Gears Remastered*, and *Treasure Vault Remastered* items). Every item is strictly **one-and-done**, carries an explicit weight (`lbs` + `Bulk`), costs **`0 AP`** and **`[one-action]` Throw/Deploy** (up to 20 ft, no attack roll), uses a **Fixed DC 13** saving throw (`10 + 1 [Lv 1] + 2 [Trained] + 0 [Attr Mod]`, never scaling with character stats or level), obeys Neither/Zone/Aither environmental limits and Civil Spire contraband laws, and refreshes via Consumable Slots at Downtime.
- **Why:** Gives high-wealth Influence characters a concrete, thematic way to turn Monthly Spending and bonus Consumable Slots into useful field-combat support without overshadowing *Bombardier* (scaling Class DC, multi-square templates, daily rechargeable manifolds), *Chirurgeon* (scaling medical DCs and trauma clearing), or *Clockwork Engineer* gadgets, while keeping mid-combat resolution fast (1 action, fixed DC 13, zero stat math).
- **Rejected Alternative:** Allowing purchased bombs/gadgets to scale off the thrower's Class DC or Dexterity attack bonus (would let wealthy Nobles/Merchants buy their way into matching dedicated technical classes) or allowing permanent multi-adventure stockpiling (prevented by Consumable Slot limits, explicit Bulk/weight, and the Downtime Reset).
- **Canonical Files:** `Rules/04_EquipmentAndTech/EquipmentCatalog.md` (§8), `Rules/03_CoreSystems/ResourcesAndWealth.md` (§2, §6), `Classes/Core/Noble.md`, `Classes/Core/Merchant.md`, `Classes/Core/GreyMarketeer.md`, `AISummary/10_Magic.md`

### DD-14: Four-Category Social Class Equipment Allotment + 3-Tier Group Writs, Royal Decrees & Social Class Rise Gate
- **Decision:** Replaced the overlapping *Personal Property Cap / Citizen Bulwark / Requisitioned Library* split with **four monthly-refreshing stats** set by **Social Class Base** and modified by **Character Class**: **(1) Equipment Budget** (`8–80 gp` total pool across non-Writ slots—capped so even Great House Nobles get at most a slight `+1 Niracrest` bump and never overbuy `100+ gp` `Striking` or `+1 Armor` out of pocket), **(2) Monthly Spending** (`1–75 gp` discretionary cash for buying consumables/bribes; cannot pool with Equipment Budget), **(3) Equipment Slots** (`2–3` base; Martials add `+1/+2` slots & `+5–10 gp` Budget, and *Marksmen*/*Clockwork Riflemen* receive **1 free mundane base ranged weapon** taking `1` slot at `0 gp` against budget while losing `1` slot if they carry no ranged weapons), and **(4) Consumable Slots** (`0–4` base; Influence classes Noble/Merchant/Grey Marketeer add `+50%/+50%/+25%` Monthly Spending and `+4/+6/+4` Consumable Slots). Items exceeding Equipment Budget require either a **Group Writ** (occupies `1 Equipment Slot`, `0 gp` against budget) or a **Royal Decree** (*"In the King's Name"* — sits outside both Budget and Equipment Slots, `0` slots), each issued in **three tiers**: **Lesser** (1 specific item; no replacement if lost/destroyed), **Standard** (normal level-appropriate catalog gear only; auto-replaced if lost/destroyed), and **Greater** (unique or overpowered items carrying a listed `gp` value; if lost/destroyed, converts into a Standard Writ/Decree for any normal item `≤` that `gp` value). Permanently **rising into an unearned Social Class** during play requires concrete in-story justification plus **1 Standard Group Writ** per step up to Status ~35, **1 Standard Royal Decree** per step into University (`45+`)/Lesser Noble (`55+`)/Standard Noble (`65+`), and **1 Greater Royal Decree** into Wall Merchant (`80+`)/Great House (`85+`), with multi-tier leaps holding future earned Writs/Decrees **in escrow** until every crossed rung is paid off.
- **Why:** Prevents high-status PCs from buying endgame runes at Level 1 while ensuring low-status PCs afford functional starting kits; lets Storytellers hand out salvaged trophies (*Lesser*), permanent career upgrades (*Standard*), and one-of-a-kind relics (*Greater*, with safe `gp` fallback insurance if destroyed without duplicating unique artifacts); and sets a clear mechanical + narrative bar for climbing Spire social class.
- **Rejected Alternative:** Uncapped `6 × Lore Monthly Income` starting wealth, treating all Writs identically (which either made salvaged prototypes endlessly replaceable or left high-level relic owners crippled if a unique item broke), or allowing pure coin/loot to buy upward Social Class.
- **Canonical Files:** `Rules/03_CoreSystems/ResourcesAndWealth.md` (§2, §6), `Rules/03_CoreSystems/SocialClassAndCorruptionRules.md`, `World/03_SocialClasses.md`, `Rules/01_CharacterCreation/createacharacter.md` (§6, §9), `Rules/01_CharacterCreation/00_StartHere_PlayersPrimer.md`, `Classes/Core/*.md`, `AISummary/00_RulesFoundation.md`, `AISummary/WorldSummary.md`

