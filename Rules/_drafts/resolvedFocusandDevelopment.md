# Clockwork Cities — Resolved Focus & Development Archive

- **Status:** **Resolved & Codified Rules Archive**
- **Location:** `Rules/_drafts/resolvedFocusandDevelopment.md`
- **Purpose:** Tracks subsystems, mechanical architectures, class divisions, and worldbuilding reconciliations that have been finalized and codified into the core rules documents. (Active playtesting and open design items remain in [`FocusAndDevelopment.md`](FocusAndDevelopment.md)).

---

## 1. Core Mechanical Systems (Standardized & Codified)

### A. 3-Step Wound System, Lethal/Nonlethal Buffers, and Bleed-Out Clock [RESOLVED]
- **Reference:** [`Rules/03_CoreSystems/Healing.md`](../03_CoreSystems/Healing.md), [`AISummary/20_Healing.md`](../../AISummary/20_Healing.md)
- **Codified Mechanics:**
  - **HP Thresholds & Low-Level Step Sizing:** 
    - Total HP $\le 16$: Fixed 3 Mortal (1–3), 3 Critical (4–6), and $(7 \text{ to } \text{Max HP})$ Regular Damage buffer.
    - Total HP $\ge 17$: Standard $\text{Step} = \lfloor \text{Total HP} / 4 \rfloor$.
  - **Adrenaline Buffer (In-Combat Protection):** Critical and Mortal wound condition penalties (and threshold increases) **do NOT apply mid-combat**; they are tallied and only take effect post-combat when adrenaline fades, eliminating mid-fight degradation loops.
  - **Wound Incurrence Rule:** Structural anatomical wounds (Critical and Mortal tiers) only occur when knocked to negative HP by damage exceeding the character's Mortal HP total.
  - **Condition Trigger Sequence:** Conditions manifest at **1, 5, 10, 15, and 20 points** of accumulated wound damage post-combat, based on incoming damage type (Blunt, Piercing, Slashing, Acid, Poison).
  - **Direct Attribute Penalties:** Direct stat penalties occur **only if a character reaches 0 HP**, persisting until all Critical wounds are fully cleared.
  - **Medical Facility Care & Re-Injury Clause:** 2 full days of care (for Critical) or 1 full week (for Mortal) in a hospital clears the field Trauma Ceiling ($\text{Level} + \text{CON}$), allowing normal regular HP healing and suppressing wound conditions until a new point of critical/mortal damage is taken. Field Chirurgeons cannot bypass the Trauma Ceiling in the wild (preventing mandatory "class tax").
  - **Nonlethal Damage Rules:** Nonlethal damage never advances the wound track. Attackers can freely convert nonlethal attacks into lethal against unconscious targets. Nonlethal damage heals at 1 pt/min starting 5 minutes after the last damage taken.
  - **Bleed-Out Stabilization & Waking Up:**
    - Administer First Aid is **DC 15** (Stage 1 / minor) or **DC 20** (Stage 2 / arterial).
    - Dying character can roll an immediate **DC $10 + \text{negative damage}$** recovery check to halt the bleed clock.
    - Waking up from 0 HP requires **a full night's rest (8 hours)** or **active healing from clockwork/biomedical tech**.
  - **Terminal Falls & Instant Death Boundaries:** Falls over 200 ft are terminal instant death; falls up to 200 ft cap at **18d6 lethal bludgeoning**. Other instant deaths restricted strictly to Massive Damage ($\ge \text{Max HP}$), Zone barrier discharges, and reactor/Neither dissolution.
  - **Adrenal Injector:** Single-use combat stimulant removing wound penalties for the combat; causes post-fight Exhaustion. Injections between fights deal 1d6 damage cascading into mortal tiers.
  - **Environmental Exposure & Starvation Shift:** Shift 5.5–6.0 deals (1d8+5) damage/day; Shift 6.5+ deals (3d8+10) damage/day starting 24h after exposure. Fasting counts as +0.5 Food Shift/day. Convalescence restores 3 points/week after a 7-day stabilization period.

### B. Firearm Lethality, Aither Dread & Neither Weapon Architecture [RESOLVED]
- **Reference:** [`Rules/04_EquipmentAndTech/RangedWeapons.md`](../04_EquipmentAndTech/RangedWeapons.md), [`Rules/04_EquipmentAndTech/NeitherTeck/Weapons.md`](../04_EquipmentAndTech/NeitherTeck/Weapons.md)
- **Codified Mechanics:**
  - **Intentional Aither Firearm Lethality:** Gunpowder firearms in Aither (+1 die type damage, fatal ballistics) are the exclusive domain of Elves, high Nobility, and sovereign magnates; direct gunfights against disciplined Aither riflemen are intentionally near-suicidal, making soft-skill counterplay via **Understanding** essential.
  - **Neither-Tech Energy Weapons:** Project coherent **Electricity (Arc)** or kinetic **Force (Pulse)**. Operate at 100% in Neither, **1/2 damage or 1/2 duration in the Zone**, and are completely inoperable in pure Aither.
  - **Three Standard Cartridge Sizes (Tripled Capacity & Scaled Reloads):**
    - **Small (~200g, 3 shots / 6–9 twin/rotary, `Reload 1`):** `1d8 E` / `1d10 F` pistols and pocket emitters.
    - **Medium (~400g, 3–6 shots / 15 slide, `Reload 2`):** `1d10–1d12 E/F` rifles, lances, blunderbusses, and slide pistols.
    - **Large (~800g, 3 shots, `Reload 3`):** `2d8–2d10 E/F` heavy arquebuses, dragon projectors, and force breakers.
    - Civil cells hold **1/20th the energy** of weapon cells.
  - **Spire Zone Interception & Biochemical Catalyst Monopoly:** Great Spires piercing the Zone broadcast wireless radiant power across urban districts. Military cartridges rely on a secret Spire-manufactured biochemical catalyst (produced by teams of Artisans, Scholars, and factory workers) that detonates or corrodes if directly exposed to Neither or Aither.
  - **Radiant Grid vs. Portable Cartridge Weapons:**
    - *Radiant Grid Weapons:* Powered wirelessly by active broadcast dynamos; full range (`40–200 ft`) and unlimited ammo, cycling 1 round between shots. In Spires, legally mandated to require a detachable **Converter Module** (regulated identically to cartridges). High-energy converters are deliberately bulky and must synchronize with dynamic generator frequency patterns. Using any radiant receiver for a non-intended purpose—especially weaponizing radiant energy outside legal usage—is a major felony.
    - *Portable Cartridge Weapons (Full Range, High Burst, Grind Limited):* Self-contained capacitor weapons restored to **full standard firearm ranges (`30–150 ft`)** with boosted damage (`1d8` to `2d10` base) and full firing rate when wielded with a matching Discipline Tag (waiving the enhancement tier AP tax). Intentionally outperform bows/crossbows in active firefights to reward spending finite cartridges, balanced by **strict ammunition attrition over the 70% grind** and `Reload 1 / 2 / 3` action costs, while bows (`100 ft`, `Reload 0`) and crossbows (`120 ft`) retain unlimited field endurance.
    - *Poor-Quality Battlefield Cartridge Weapons (20% Reload Burnout):* Standard energy weapons do not misfire, but poor-quality/salvaged cartridge weapons found on the battlefield have a **20% chance (1–4 on 1d20) on every reload** that delicate components overheat or burn out. A **Clockwork Engineer** or character with appropriate technical/Crafting skills can attempt a **10-minute Field Repair roll**: on a **Success**, the weapon works again; on a **Failure**, fixing it requires downtime and a **full Clockwork Workshop**.

### C. Neither Exposure Affliction Track & Recovery [RESOLVED]
- **Reference:** [`Rules/03_CoreSystems/TheNeither.md`](../03_CoreSystems/TheNeither.md), [`AISummary/WorldSummary.md`](../../AISummary/WorldSummary.md) (Section 4)
- **Codified Mechanics:**
  - **Air Shift (Physical Decay):** Imposes *Clumsy*, *Enfeebled*, and *Drained* doubling from Level 2 (2) to Level 5 (16), progressing at –1 step per interval (Level 1: 1 month; Level 2: 1 week; Level 3: 3 days; Level 4: 1 day; Level 5: 1 hour).
  - **Food Shift (Mental & Social Decay):** Imposes *Stupefied* and a status penalty to all Int & Cha checks/DCs doubling from Level 2 (–2) to Level 5 (–16), progressing at –1 step per interval (Level 1: 1 month; Level 2: 1 month; Level 3: 1 week; Level 4: 1 day; Level 5: 1 hour).
  - **Healing Modulation:** Total Shift Score scales natural rest healing: 0–1.5 (100%), 2–3.5 (50%), 4–5 (25%), 5.5–6 (0 healing + 1d8/day), 6.5+ (0 healing + 3d8/day).
  - **Downtime Recovery Rule:** 1-week continuous stabilization period, followed by –1 point healed per week of clean native air and diet for both tracks.
  - **Shift-Worker & Commuter Rule:** 28-day cumulative exposure window allowing miners and laborers to log shift hours without triggering lethal healing failure if supplied clean food.
  - **Deep Water Fish Exception:** Types 1 to 4 treat deep saltwater (150+ ft) and deep freshwater fish as neutral native food (0 shift).

### D. NeitherTeck Dual-Economy System [RESOLVED]
- **Reference:** [`Rules/04_EquipmentAndTech/NeitherTeck/NeitherTeckRules.md`](../04_EquipmentAndTech/NeitherTeck/NeitherTeckRules.md), [`Weapons.md`](../04_EquipmentAndTech/NeitherTeck/Weapons.md), [`TacticalRigs.md`](../04_EquipmentAndTech/NeitherTeck/TacticalRigs.md), [`AISummary/10_Magic.md`](../../AISummary/10_Magic.md)
- **Codified Mechanics:**
  - **Passive Loadout Capacity ($\text{Key Attribute Mod} + \lfloor \tfrac{\text{Level}}{2} \rfloor + 4$):** Committed during daily prep for continuous protective/environmental gear across three archetype tracks:
    - *Track A (Heavy Martials — Soldier, Brute):* Higher of **STR or CON**.
    - *Track B (Light Martials & Operatives — Dandy, Pugilist, Survivor, Scout, Sky Captain, Officer, Clockwork Rifleman):* Higher of **DEX or CON**.
    - *Track C (Technical & Academic — Scholar, Artisan, Clockwork Engineer, Chirurgeon, Mad Bomber, Inspector, Merchant):* Highest of **INT, STR, or CON**.
    - *Armor Weight Modifiers:* Unarmored (–2 pts), Light (–1 pt), Medium (+0), Heavy (+2 pts). Zero in-combat AP math.
  - **Active Surge AP ($\text{INT mod} + \text{Class Base AP} + \text{Level Progression Bonus}$):** Refreshes per round; spent strictly on Actions and Reactions. Includes Partial Activation / Multi-Round Accumulation rule.
  - **Equipment Discipline Tags & Bespoke GM Tuning:** 9 standardized tags (`[Biochemical]`, `[Mechanical]`, `[Military]`, `[Airships]`, `[Professional]`, `[Technical]`, `[Clandestine]`, `[Subterranean]`, `[Outlands]`) granting a –1 to –2 AP discount (min 1 AP). Restores classic DM agency to drop custom-tagged prototypes to assist struggling players without triggering an optimization arms race.
  - **Hard Dependency & Auxiliary Fallbacks:** NeitherTeck energy weapons are completely dead without power/cartridges or in Aither, but can mount 0-AP physical **affixed bayonets** (1d6 P/S) or **reinforced grips** (1d4 B).

---

## 2. Class Divisions & Role Resolutions

### A. Clockwork Engineer vs. Artisan Division [RESOLVED]
- **References:** [`Classes/Core/ClockworkEngineer.md`](../../Classes/Core/ClockworkEngineer.md) *(absorbs former `Classes/Artisan.md`)*
- **Resolution:**
  - **Artisan (Logistical Backbone):** Specializes in **Passive Loadout Capacity**, institutional manufacturing, party-wide equipment conditioning (+1 to +3 non-magical bonuses), structural vulnerability exploitation, and mundane tradecraft. Flagged with a player advisory noting its downtime/support focus.
  - **Clockwork Engineer (Combat Overclocker):** Specializes in **Active Surge prototype overclocks**, unstable mechanical innovations (Armor or Weapon), Overdrive burst damage, and high-risk field discharges.

### B. Survivor: Urban Infiltration & Intrigue [RESOLVED]
- **Reference:** [`Classes/Core/Survivor.md`](../../Classes/Core/Survivor.md)
- **Resolution:** Established the Survivor as the premier master of **Stealth, Thievery (lockpicking), and Deception** in Spires and urban centers. Added *Urban Infiltration Mastery* (+1 circumstance bonus to lockpicking, hiding, and impersonation in civil settlements) and synergy with `[Clandestine]` and `[Professional]` tags.

### C. Chirurgeon & Mad Bomber: Core Ability AP Autonomy & Spire Volatile Solution Law [RESOLVED]
- **References:** [`Classes/Core/Chirurgeon.md`](../../Classes/Core/Chirurgeon.md), [`Rules/04_EquipmentAndTech/Bombardier.md`](../04_EquipmentAndTech/Bombardier.md) *(replaces former `Classes/MadBomber.md`)*, [`World/02_WorldAndLaw.md`](../../World/02_WorldAndLaw.md)
- **Resolution:**
  - **0-AP Autonomy:** All personal class features, quick concoctions, field vials, medical sera, auto-injectors, demolition charges, and infused bombs cost **0 Active Surge AP** for the creator. AP costs apply only when handing items to untrained allies or when operating external energy/clockwork tech.
  - **Spire Law on Volatile Solutions (Civil Balance):** Ward Constables and authorities make **no distinction** between normal items and the improvised concoctions of Mad Bombers or Chirurgeons. In the Spires, a Chirurgeon may legally carry **pre-made healing items** (and safe medical precursors that **can only make healing items**). Carrying volatile offensive solutions (acids, poisons, or precursors that can synthesize them) is a severe violation treated **just as harshly as carrying a live grenade**.

### D. Miner Consolidation into Scout & Brute Consolidation into Soldier/Pugilist [RESOLVED]
- **References:** [`Classes/Core/Scout.md`](../../Classes/Core/Scout.md), [`Soldier.md`](../../Classes/Core/Soldier.md), [`Pugilist.md`](../../Classes/Core/Pugilist.md), [`Brute.md`](../../CreatureCodex/Templates/Brute.md), [`AISummary/30_ClassEnvironments.md`](../../AISummary/30_ClassEnvironments.md)
- **Resolution:**
  - **Miner $\rightarrow$ Scout:** The standalone Miner class was consolidated into the **Scout** as the subterranean sapper and deep delver path.
  - **Brute $\rightarrow$ Soldier & Pugilist (*Savage Combatant* Feats at Levels 2, 4, 8):** Applying Rule 1, the standalone Brute (Barbarian) class was removed and replaced by a 3-tier **Savage Combatant** feat tree (*Savage Combatant* Lv 2, *Relentless Savagery* Lv 4, *Savage Onslaught* Lv 8) available to both **Soldiers** and **Pugilists**. Modeled after Rage at a lower mechanical impact (`+1` to `+3` melee/unarmed damage, `+2` to `+4` two-handed melee, scaled Temp HP, –1 AC), it strictly prohibits ranged weapon attacks and imposes a **–2 status penalty to all social interaction and Understanding checks (except Intimidate, which gets +1/+2)** during the state and for 10 minutes afterward.

### E. Broad-Use Martial Generalists, Environmental Class Balance & NPC Fragility Philosophy [RESOLVED]
- **References:** [`AISummary/30_ClassEnvironments.md`](../../AISummary/30_ClassEnvironments.md), [`World/02_WorldAndLaw.md`](../../World/02_WorldAndLaw.md), [`CreatureCodex/02_NPCs.md`](../../CreatureCodex/02_NPCs.md), [`AISummary/00_RulesFoundation.md`](../../AISummary/00_RulesFoundation.md)
- **Resolution:**
  - **Generalists (Soldier, Sky Captain, Officer):** Confirmed healthy across all combat theaters; they do not need forced S-tier dominance in High Radiant grids.
  - **Environmental Class Balance Audit Resolved:**
    - *Inside the Spire Proper Only (Wards 1–15):* Strict disarmament, mundane `1d4` utility dagger cap, normal-looking padded/leather armor (hiding material upgrades under over-garments while banning clockwork attachments), volatile-solution bans, and direct-exit surveillance make **Pugilists, Dandies, Survivors, Inspectors, and the Influence Trio** the intended stars inside the Spire proper.
    - *Why Rifleman, Mad Bomber & Clockwork Engineer Are Not Underpowered:* The strict ban applies **only inside the enclosed Spire proper**. As soon as characters step outside the Spire proper—**even in the areas contained by the Outer Wall**—weapon and armor restrictions are usually not enforced (workers carry dual-purpose axes; those with money carry pistols). **Airships only have the rules the Captain chooses to and can enforce**, the **Warrens** have zero disarmament laws, and **beyond the actual perimeter of any location in the Neither, none of the rules are enforced**. Thus, Riflemen, Mad Bombers, and Engineers operate at full S/A-tier strength across 4 of the 5 campaign environments.
  - **NPC Fragility & The 15 / 70 / 15 Encounter Rule:** Civilian NPC classes (Laborer, Professional, Commoner, Craftsman) are intentionally fragile so PCs feel superior in the **15% "We Are Heroes"** showcase encounters, while **70% "The Grind"** and **15% "The Boss / Crucible"** encounters use coordinated patrols, monsters, and NPCs built with full PC class levels.

---

## 3. World, Governance, Social Class & Resource Architecture

### A. The Five Player Resource Categories & The Citizen Bulwark [RESOLVED]
- **References:** [`Rules/03_CoreSystems/ResourcesAndWealth.md`](../03_CoreSystems/ResourcesAndWealth.md), [`World/02_WorldAndLaw.md`](../../World/02_WorldAndLaw.md)
- **Codified Architecture:**
  1. **Monthly Spending Allowance:** Discretionary spending for living *beyond* station, bribes, or personal gambling stakes. All normal lifestyle, housing, and dining at or below status tier are absorbed by the House/Guild ledger.
  2. **Personal Property Cap (`1 × Monthly Spending Limit`):** Players may keep personal items and coin only up to their Monthly Spending Limit. All wealth above this is returned to their organization, or—if unaligned—stolen or spent on fleeting vice.
  3. **Requisitioned Equipment (Organizational Library):** Personal property caps and Citizen Bulwark limits **never apply to items that your organization can afford and believes you need to perform your role or given tasks**, but **these items always belong to the organization, not the players**.
  4. **Retainer Budget:** Earmarked strictly for subordinates/hirelings (or hiring lower-status PCs); **cannot be used directly by the PC** and **must be reallocated every month**.
  5. **The Citizen Bulwark (3-Item PC Exemption):** Ancient militia statute subsidizing upkeep and parts for **1 Protective Armor, 1 Primary Weapon, and 1 Additional Clockwork/Defense Item** outside normal Spire resource limits. The allowed price and tier of each item scales by **Character Level (`Item Level = Character Level`)** per standard PF2e magic item progression (`[GM Core p.58]`).

### B. Crime in the Wards & Warrens ("No Off-the-Books Laundering") [RESOLVED]
- **References:** [`World/04_NewAvalon.md`](../../World/04_NewAvalon.md), [`World/02_WorldAndLaw.md`](../../World/02_WorldAndLaw.md), [`Rules/03_CoreSystems/ResourcesAndWealth.md`](../03_CoreSystems/ResourcesAndWealth.md)
- **Resolution:**
  - **Ward 13 Warrens ("Las Vegas" Escape Valve):** Hands-off vice district run by Johnny Ralen and Amanda Coren with a rigid class structure and clear boundaries; since only legal Citizens can leave the Warrens and live regular lives in the Spire, syndicate operators exist under standard citizenship/resource rules.
  - **Lower Warrens (1–12) Out-Migration, "Buying Out," Royal Citizenship & Reverse Flow:** Any worker or criminal who accumulates enough money to live as a common Ward laborer or buy a small legitimate inn immediately packs up and moves into the Wards. **"Buying out of the Warrens"** (a completely valid PC/ancestry choice) specifically means having enough wealth to **(1) dress like you don't belong in the Warrens**, **(2) bribe a checkpoint guard that you "lost your re-entry token/information—please don't ask too many questions"**, and **(3) afford food and sleep until your first payday**. Escapees usually enter in the **Slums (`Wards 4–5`) or Food Processing Ward (`Ward 3`)**, where employers **hire them with little question asked**—assuming anyone capable of gathering the resources to escape the Warrens surely has the skills and drive to succeed at the job to stay out of the Warrens. Because **the King considers all people in the Spire by default to be citizens**, leaving the Warrens in this way is **not illegal** (and **accepting the gate bribe isn't even cause for a write-up**), ensuring the Spire gets the skilled people it needs while leaving the rest of the poor to grow the Spire's `Sycelium`/`Mela` food. **Sadly, many people constantly flow the other way** when life is so hard they can no longer afford the Slum Wards or are hiding from people and debts they *cannot* pay (as **no one who can pay ever willingly enters life in the Warrens**). Meanwhile, the Military, King's Guard, and Constabulary covertly and overtly cull anyone accumulating too much power inside the Warrens.
  - **Organized Crime in the Wards (Legitimate Fronts):** Crime families in the Wards operate through legitimate fronts (smaller guilds, taverns, bars, restaurants), live within the means of a more profitable version of that front, and are treated by society as that social class. Tolerated as long as they don't cause too much trouble, make people happy, and do not decrease the wealth of the Spire.

### C. Feudal Ownership Chain, Leases, Merchants & The Great Disruption [RESOLVED]
- **References:** [`World/03_SocialClasses.md`](../../World/03_SocialClasses.md), [`World/02_WorldAndLaw.md`](../../World/02_WorldAndLaw.md)
- **Resolution:**
  - **Feudal Chain:** The King owns everything $\rightarrow$ delegates to **Great Noble Houses** (the 25 most important hold sections of New Avalon) $\rightarrow$ managed by **Noble Houses**, who collect taxes/rent, manage decent-sized non-dedicated holdings, and fill government offices alongside Collegium-educated non-nobles.
  - **Spire Leases & Housing Mobility (Setting Lore, Zero Macro-Micromanagement):** Within the world's fiction, leasing a location follows a strict formula (with a regulated surcharge on wealth generation), with Nobles collecting rent and finding new tenants, and citizens moving up/down across wards as their group's status varies. **Mechanically, players never micromanage lease formulas, square footage, or macro-level costs and gains**—any granular cost/space breakdown creates exploitable loopholes and bogs the Storyteller down in administrative questions (*"How much space do you need?"*). Housing, facilities, and institutional gains are handled abstractly through Group Status, Standing, and Storyteller adjudication.
  - **Merchants & The Great Disruption:** Merchants sell at scale, run profitable shops (not producer-sellers/restaurants/inns), and command skyship/sea/caravan networks and warehouses. When centuries of clockwork stability grew merchant co-ops until their wealth rivaled or surpassed the Great Houses, it was resolved in two ways: 1) wealthy merchants were allowed to **marry into Noble and Great Noble Houses**, and 2) the King began **leasing grants to properties outside the Spires** directly to top merchants.

### D. Victorian Sexism vs. Cultural Exceptionalism (Cancellation Rule) [RESOLVED]
- **References:** [`World/03_SocialClasses.md`](../../World/03_SocialClasses.md), [`World/02_WorldAndLaw.md`](../../World/02_WorldAndLaw.md)
- **Resolution:** Prejudice against women in male-dominated roles (e.g., the 5% female Constabulary) and admiration for succeeding in a difficult field **always cancel out** (0 net mechanical penalty). The reverse applies equally: men in traditionally female crafts are looked down on to the extent that their male advantage cancels out, treating them identically to anyone else in that role.

### E. Storyteller Final Authority & The 3-Tier Decision Structure [RESOLVED]
- **References:** [`AISummary/00_RulesFoundation.md`](../../AISummary/00_RulesFoundation.md), [`Rules/03_CoreSystems/ResourcesAndWealth.md`](../03_CoreSystems/ResourcesAndWealth.md)
- **Resolution:**
  - Players are **members** of a House or Guild (until high level, they do not run them). Institutional questions are resolved via roleplay between player and Storyteller, with the **Storyteller holding the final word**.
  - **3-Tier Decision Hierarchy:** 1) *Is it fun/beneficial to the game?* (Highest priority), 2) *Does it fit the theme and mood of the world?*, 3) *Is it realistic and aligned with other rules?* (Lowest priority; ignored when 1 and 2 are met).

### F. Setting Nomenclature Reconciliations [RESOLVED]
- **Resolution:**
  - All early draft references to "Abelanth" unified under **New Avalon**.
  - All references to "perdium" or "Natherium" unified under **Neithercrete**.

### G. Victorian 1860 Steampunk Social Skills (`Understanding`) & Class Assignments [RESOLVED]
- **References:** [`Rules/02_SkillsAndFeats/Skills.md`](../02_SkillsAndFeats/Skills.md), all 17 class files in [`Classes/`](../../Classes)
- **Resolution:**
  - **7 Broad Victorian/Steampunk Institutional Groups:** Codified in [`Skills.md`](../02_SkillsAndFeats/Skills.md): 1) *Bureaucracy & University Connections*, 2) *Labor Organizations*, 3) *Trade Guilds & Commercial Houses*, 4) *Military*, 5) *Law Enforcement*, 6) *Criminal Underworld*, and 7) *Nobility & High Society* (including steampunk-specific professions such as Zone/Grid Authorities, Sanatoriums, Spire Transit Riggers, Mela Vat Workers, Sump Crews, Clockwork Machinists, Cartridge Factors, Sky-Shipwrights, Siege Arc-Cannon Batteries, Arms Bunker Quartermasters, and Bootleg Converter/Jammer Forgers).
  - **The 4-Tier Specificity Spectrum (Scope vs. Impact):** Players select starting social skills at the **Broad** level from their class's assigned groups, then choose how narrow to make each entry: **1) Broad Only** (`+0`, widest reach of activities), **2) Singular Sub-Group** (`+1`, specific guild/regiment/syndicate branch), **3) Specific Place** (`+2`, single ward precinct/facility/ship), or **4) Specific Person** (`+3` & automatic Phase 1 intel on one named individual).
  - **Class Files & Independent Social Advancement Track Updated:** Recorded starting `Understanding` pools (`2 Automatic + Class Base [1–4] + CHA Mod`, all starting at **Trained**), assigned Broad skill groups, and the **Independent Social Advancement Track** across all 17 class documents and [`Skills.md`](../02_SkillsAndFeats/Skills.md). Social Advancements are completely separate from standard Skill Increases/Feats, allowing players to either **add a new Broad Social Skill (Trained)** or **deepen an existing entry through Proficiency Tiers (`Trained` $\rightarrow$ `Expert` $\rightarrow$ `Master` $\rightarrow$ `Legendary`)**, with advancement frequency (`13 / 10 / 6 / 5`), swap rates (`4 / 3 / 2 / 1`), and proficiency level gates heavily favoring social characters.
  - **Spire Social Play & Storyteller 4-Factor Resolution (Roll-Free Specifics vs. Uncertain Target Numbers):** Because Spire play is mostly social (where roleplay-centric players shine), social skills work differently from standard mechanical tests. The Storyteller evaluates **(1) the player's standing d20 bonus**, **(2) how they created the specific contact**, **(3) what they are asking and how well it aligns with the contact's nature**, and **(4) the risk fulfilling it causes to the person they are talking to**. **Often no roll is needed at all** when working with the **specific part** of a skill on an aligned, acceptable-risk request; only when the Storyteller feels **the outcome is unclear** will they **set a Target Number (DC) and ask for a d20 roll**.
  - **Open-Ended Player Proposals, Cross-Border Penalties & Understanding vs. Obligation:**
    - **Open-Ended Contacts:** Listed social skill options are inspiration, not a closed list; players are free to propose new groups/contacts and explain why they fit a category so long as they could reasonably exist and be interacted with in the setting.
    - **Cross-Border Broad Skills:** In neighboring kingdoms (`Feydial` and `Derdore`), trade-route merchant skills are nearly unaffected (`0` to `-2`), while most other Broad skills suffer a **`-4` to `-8` penalty** (shifting to **`-4` to `-12`** in farther European kingdoms, reserved for future supplements). Players spending significant campaign time abroad can take local social skills as they level up.
    - **Understanding vs. Obligation (`Constable Johnathan Treible`):** `Understanding` is a permanent roleplay aid (*who you know and what you know about*—e.g., knowing Constable Johnathan Treible in Ward 13 takes bribes to enter the Warrens off-book if slipped as a *"donation to the Constable Fire-Rescue Team"*). `Obligation` (`Tier 1 Trivial` to `Tier 5 Life Debt`) is limited-use forced behavior through societal/family-honor pressure: the NPC **may not like you, requires no dice roll to compel, and may deeply resent what you force them to do** (e.g., *"Johnathan Treible owes me big—he will smuggle us into the Warrens off-book, and it won't cost a thing"*).

### H. Architectural Schematics of `New Avalon` (`spire.pdf` Vector Modernization) [RESOLVED]
- **References:** [`World/04_NewAvalon.md`](../../World/04_NewAvalon.md), [`World/images/spire_page1_elevation.svg`](../../World/images/spire_page1_elevation.svg), [`World/images/spire_page2_walls_harbor.svg`](../../World/images/spire_page2_walls_harbor.svg), [`World/images/SpireSchematics.html`](../../World/images/SpireSchematics.html)
- **Resolution:**
  - Merged all structural, dimensional, and ward-by-ward engineering notes from [`spire.pdf`](../../World/images/spire.pdf) into [`NewAvalon.md`](../../World/04_NewAvalon.md) and [`AISummary/WorldSummary.md`](../../AISummary/WorldSummary.md) (including the 30-mi circumference / 9-mi diameter Outer Wall, 1/2-mi fortified Sea Corridor with 100×30-ft Dock Walls, 150-ft Inner Wall with 50 bridges to Ward 2, subterranean Geothermal Heat-Exchange Pipes, and the 6 Arms Bunker locations including Gunpowder Arms Bunkers in the Greater Noble Aither estates).
  - Replaced legacy handwritten sketches with clean Victorian vector blueprints embedded in [`NewAvalon.md`](../../World/04_NewAvalon.md).

### I. Geopolitical Maps, The Wild West / Piracy Spectrum & Two-Layer Sovereignty [RESOLVED]
- **References:** [`World/02_WorldAndLaw.md`](../../World/02_WorldAndLaw.md), [`World/04_NewAvalon.md`](../../World/04_NewAvalon.md), [`World/images/arclean_isles_map.svg`](../../World/images/arclean_isles_map.svg), [`World/images/europe_control_zones_map.svg`](../../World/images/europe_control_zones_map.svg)
- **Resolution:**
  - **Surface Spectrum (Victorian London Spires $\rightarrow$ Wild West $\rightarrow$ Hostile "Alaska"):** Leaving the c. 1860 Victorian London Spires moves outward through settled shires into **Tombstone-style frontier & mining boomtowns** (days/weeks out) and then into a hostile **"Alaskan" wilderness** populated by savage civilizations and roaming **Orc warbands** ("The Good Times" = frontier clashes; "The Bad Times" = warbands and bandits raid inward and even lay siege to Spires).
  - **Sea & Zone Spectrum (1860s Patrol Lanes $\rightarrow$ 1650–1730 Golden Age of Piracy & Sudden Blockades):** Near Spires and patrolled routes, vessels face 1860s naval order; out of sight of the Spires, the sea and 2D Zone become the **1650–1730 Golden Age of Piracy**, complete with **rival kingdoms funding privateers (*Letters of Marque*) operating among legitimate merchants**, open inter-kingdom warfare, and **sudden naval/aerial Spire blockades**.
  - **The Three Powers of the Isles & North Sea ($\ge 50$-Mile Spire Separation Rule):**
    - **Arclean (9 Spires, Top-5 Global Tech & Size):** Capital **New Avalon** at **Mainland Eastern Scotland (Edinburgh)**; controls Eastern Scotland (*New Avalon*, *Aberdeen*), *Orkney* (excluding the Shetlands; premier gateway to the **Icelandic Elves**), NE/Eastern England (*Newcastle*, *York*, *Lincoln*, *Norwich*), and the rare $<50$-mile Twin-Spire exception in the Netherlands (*The Hague* & *Rotterdam*).
    - **Feydial (7 Large Spires):** Controls Ireland (*Dublin*, *Belfast*, *Galway*, *Cork*), Wales (*Caernarfon*, *Cardiff*), and the *Isle of Man*.
    - **Derdore (11 Smaller Spires):** Controls the rest of England (*London*, *Mersey*, *Derby*, *Birmingham*, *Bristol*, *Plymouth*, *Portsmouth*, *Dover*) and the northern coast of France ~50 miles inland (*Calais*, *Rouen*, *Cherbourg*).
  - **Two-Layer Sovereignty & Radiating Surface Control:** Overlapping claims on land and air are common; kingdoms control the air (Zone/Aither) and draw map borders, but surface lands do not align with air borders. **Settlements radiate outward from each Spire**—closest areas (**hours** of walking/riding) are tightly controlled, fading as distance shifts from **hours to days** into frontier lands and areas outside Spire control: **(1) Orc Warbands** (holding regions like northern Scotland or roaming), **(2) communities of free people who refuse to swear loyalty to the King**, **(3) Dwarven mines with surface exits** in seemingly abandoned areas, and **(4) remnants of older Spires and ancient Dwarven strongholds** holding forgotten history and unplundered rare materials.
  - **European Macro-Control Zones:** Vital coastal waters are claimed by kingdoms everywhere except the **Far North** (**Norway, Sweden, Finland = The Free States**, where most Spires are independent with 1–2 captured Spires constantly changing hands, plus small Norwegian mountain Elven colonies). **Unclaimed Territory increases dramatically heading West**; going south requires taller Spires on higher elevations down to the **Barcelona southern limit**; east lies the **Land of the Warbands** (with rumored **Far-Eastern Spires** beyond); and across the Atlantic lie unacknowledged rumors of surviving civilization in the **Americas**. Named continental kingdoms (unfixed locations): *Relocore*, *High Bremen*, *Malichor*, *Valdris*, *Korsova*, *Aurelia*, *Monteverde*, *Sylvania*, and *The Free States / Free Cities*.

