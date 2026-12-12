# Soldier

- **Base Class:** Fighter `[Player Core p.136]`
- **Status:** **Modified** (1-to-1 baseline with Pathfinder 2e Remaster Fighter; ready for setting customization)
- **Availability:** **Primary PC Class** (Levels 1–10 + Capstone Mastery)
- **Discipline / Trait:** Martial

---

## 1. Setting Overview
*The disciplined backbone of spire garrisons, ward constabularies, merchant escorts, and the King's Guard.*

- **In-World Identity (Mandatory Military / Regimental Drill):** Unlike street brawlers (**[Pugilist](Pugilist.md)**), salon duelists (**[Rake](Rake.md)**), or bowmen (**[Marksman](Marksman.md)**), every **Soldier** has undergone formal **frontline infantry, trench warfare, constabulary riot-wall, or organized warband phalanx training**. They are the disciplined backbone of Spire garrisons, Ward Constabularies, Great House guard regiments, and elite trench-line shock units.
- **Typical Social Class & Backing:** Military track (Recruit: `Status 15–30`, Active Duty: `Status 25–35`, Officer: `Status 35–45`, Senior Officer: `Status 45–55`) or Freeman/Laborer prior to service. Many indentured workers and debtors enter military service as their primary avenue to earn free standing.
- **Physical / Scientific Explanation:** Rigorous physical conditioning, weapon mastery, shield drill, and mechanical armor familiarity adapted to urban choke points, spire ramparts, and close-quarters fighting in the Neither.

---

## 2. Core Class Features
*At baseline, Soldier class features match the Pathfinder 2e Remaster Fighter [Player Core p.138] 1-to-1.*

### Soldier Advancement (Levels 1–10 + Capstone Mastery)
*Reference: Table 3–8: Fighter Advancement [Player Core p.138]*

| Level | Class Features Gained |
|:---:|---|
| **1** | Ancestry and background, initial proficiencies, **Formation Fighting (`+1`)**, **Sharing Shield Defense (1 Adjacent Ally)**, Reactive Strike, Shield Block, 1st-level Soldier feat |
| **2** | Soldier feat, skill feat |
| **3** | Bravery, general feat, skill increase |
| **4** | Soldier feat, skill feat |
| **5** | Attribute boosts (4 attributes), Weapon Mastery, skill increase |
| **6** | Soldier feat, skill feat |
| **7** | Battlefield Surveyor, **Formation Fighting (`+2`)**, general feat, skill increase |
| **8** | **Sharing Shield Defense (2 Adjacent Allies)**, Soldier feat, skill feat |
| **9** | Combat Flexibility, Juggernaut, skill increase |
| **10** | Attribute boosts (4 attributes), Soldier feat, skill feat |
| **10+ (Capstone)** | **Capstone Mastery Milestones** *(every 1,000 XP / story arc)*: choose Capstone Feat (Lv ≤ 10 or up to 2 approved Lv 12–14 Capstone feats), Institutional & Social Mastery, Masterwork/Relic Calibration, or Veteran Defensive Polish (`createacharacter.md` Step 9) |

---

### Core Class Feature Details
| Level | Feature | Base Reference | Status | Notes / Clockwork Cities Adaptation |
|---|---|---|---|---|
| 1 | Hit Points | `[Player Core p.138]` | **Unchanged** | 10 + Constitution modifier per level. |
| 1 | Key Attribute | `[Player Core p.138]` | **Unchanged** | Strength or Dexterity. |
| 1 | Initial Proficiencies | `[Player Core p.138]` | **Unchanged** | Perception: Expert.<br>Fortitude: Expert, Reflex: Expert, Will: Trained.<br>Skills: Trained in Athletics or Acrobatics, plus 3 + Int mod.<br>Attacks: Expert in simple, martial, and unarmed; Trained in advanced.<br>Defenses: Trained in light, medium, heavy armor, and unarmored defense.<br>Class DC: Trained in Soldier (Fighter) class DC. |
| **1** | **Class Resource Access (`Item / Quality`)** | `[ResourcesAndWealth.md §2]` | **New** | *Role Focus:* Full `Defence` and `Offence` (`L`, `+1→+6`), `Other` (`L-2`), plus a **2nd, less powerful weapon slot (melee or ranged)** in the final `Other` column (`L-2`). See the **Resource Progression** table below; add your **Starting Social Base Quality** to each slot's `+Quality` (`min 1`, `max 10`). |
| 1 | Starting Social Skills (`Understanding`) & Social Advancement | `[Skills.md]` | **New** | **Total Starting Pool (Trained):** `2 Automatic + 1 Class Base + CHA Modifier` (min 1 selectable).<br>• **2 Automatic Broad Entries:** Choose 2 from **Military** (*Crown Army Regiments & Garrison Infantry*, *Siege Artillery & Great Arc Cannon Batteries*, *Arms Bunker Quartermasters & Ordnance Depots*, or *Outland Rangers & Frontier Forts*).<br>• **Selectable Starting Broad Groups:** Choose your `1 + CHA Mod` entries from **Military**, **Law Enforcement** (*Ward Constabulary & Precinct Watch*, *Private House Guards & Licensed Bodyguards*), **Labor Organizations** (*Dockers, Stevedores & Sea-Corridor Unions*, *Foundrymen, Millhands & Boilermakers*), or **Criminal Underworld** (*Ward 13 Prize-Fighting Pits*, *Warrens Rookeries & Street Gangs*).<br>• **Narrow Aspect Choice (Scope vs. Impact):** For each Broad Skill chosen, select its specificity tier: **1) Broad Only** (`+0`, widest reach across the Spire), **2) Singular Sub-Group** (`+1`, specific regiment/guard company), **3) Specific Place** (`+2`, single barracks/ward/bunker), or **4) Specific Person** (`+3` & auto-Phase 1 intel on one named individual).<br>• **Tier 4 Social Advancement Track (Separate from Skill Increases):** Gain **3 Social Advancements** across Levels 1–10 (+ Capstone) (**every 3 levels: `3, 6, 9`**). Spend each to **add a new Broad Social Skill (Trained)** OR **deepen an existing entry's Proficiency Tier** (**Expert** at Lv 4+, **Master** at Lv 8+; capped at **Master**). May swap up to **1** entry per level-up. |
| 1 | Reactive Strike | `[Player Core p.138]` | **Unchanged** | Make a melee Strike as a reaction against a creature that manipulates, moves, or makes a ranged attack. |
| 1 | Shield Block | `[Player Core p.138]` | **Unchanged** | Shield Block general feat granted as a bonus class feature. |
| 1, 7, Capstone | **Formation Fighting (`+1 / +2 / +3`)** | `[feats.md]` | **New** | **Trench & Phalanx Infantry Drill:** Whenever you are fighting **within 10 feet** of at least one other **Soldier** (or any ally who has the **Formation Drill** general feat; see `[feats.md §4.A]`), you gain a **+1 circumstance bonus to melee damage rolls and to saving throws and DCs against Fear, Shove, Trip, and Grapple**. This bonus increases to **+2 at 7th level** and **+3 via Capstone Mastery**. In addition, while you are **adjacent (within 5 feet)** to a Soldier or *Formation Drill* ally, **neither of you can be Flanked** (unless both of you are flanked simultaneously). *(Tactical Trade-Off: Bunching up in formation negates flanking and boosts melee/shield defense, but exposes the formation to **Bombardier** manifolds and area-of-effect blasts!)* |
| 1, 8 | **Sharing Shield Defense (`+2 AC`)** | — | **New** | **Overlapping Shield Wall:** Whenever you are wielding a shield and use **Raise a Shield `[one-action]`**, you can extend a **+2 circumstance bonus to AC** to **1 ally in an adjacent square** (5 feet) for as long as they remain adjacent to you while your shield is raised. At **8th level**, you can extend this **+2 circumstance bonus to AC** to **up to 2 allies in adjacent squares**! |
| 1 | Soldier Feat | `[Player Core p.138]` | **Unchanged** | 1st-level class feat. |
| 3 | Bravery | `[Player Core p.139]` | **Unchanged** | Will saves increase to Expert. Success vs. fear becomes critical success; reduce frightened condition by 1 when frightened. |
| 5 | Weapon Mastery | `[Player Core p.139]` | **Unchanged** | Master proficiency with weapons in one chosen weapon group; critical specialization effects applied with that group. |
| 7 | Battlefield Surveyor | `[Player Core p.139]` | **Unchanged** | Perception increases to Master; +2 circumstance bonus to Perception initiative rolls. |
| 9 | Combat Flexibility | `[Player Core p.139]` | **Unchanged** | Gain one flexible 1st- or 2nd-level Soldier feat during daily preparations. |
| 9 | Juggernaut | `[Player Core p.139]` | **Unchanged** | Fortitude saves increase to Master. Success becomes critical success. |
| Capstone *(was 11)* | Armor Expertise | `[Player Core p.139]` | **Unchanged** | Proficiency with light, medium, heavy, and unarmored defense increases to Expert. |
| Capstone *(was 11)* | Soldier Expertise | `[Player Core p.139]` | **Unchanged** | Soldier class DC increases to Expert. |
| Capstone *(was 13)* | Weapon Legend | `[Player Core p.139]` | **Unchanged** | Proficiency with chosen weapon group increases to Legendary; all other simple, martial, and unarmed attacks increase to Master. |


### Resource Progression (`Share` & `Item / Quality`)
*Role Focus:* Full `Defence` and `Offence` (`L`, `+1→+6`), `Other` (`L-2`), plus a **2nd, less powerful weapon slot (melee or ranged)** in the final `Other` column (`L-2`). Add your **Starting Social Base Quality** (`floor(Status / 20)`) to each slot's `+Quality` (`min 1`, `max 10`).

| Level | Share | Defence | Offence | Other | Consumables | Other |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +0 | 1 / +1 |
| 2 | +0 gp | 2 / +1 | 2 / +1 | 1 / +0 | +0 | 1 / +1 |
| 3 | +0 gp | 3 / +2 | 3 / +2 | 1 / +0 | +0 | 1 / +1 |
| 4 | +5 gp | 4 / +2 | 4 / +2 | 2 / +1 | +0 | 2 / +2 |
| 5 | +5 gp | 5 / +3 | 5 / +3 | 3 / +1 | +0 | 3 / +2 |
| 6 | +5 gp | 6 / +3 | 6 / +3 | 4 / +1 | +0 | 4 / +2 |
| 7 | +10 gp | 7 / +4 | 7 / +4 | 5 / +2 | +0 | 5 / +3 |
| 8 | +10 gp | 8 / +5 | 8 / +5 | 6 / +2 | +0 | 6 / +3 |
| 9 | +10 gp | 9 / +5 | 9 / +5 | 7 / +2 | +0 | 7 / +4 |
| 10 | +15 gp | 10 / +6 | 10 / +6 | 8 / +3 | +0 | 8 / +4 |

### Class Equipment Access by Level *(Status OR Class — See `MasterEquipmentList.md`)*
*Players may choose any base item unlocked by **either** their **Status** or the table below (provided **Character Level ≥ Item Level**). Acts as the Soldier's **Class Floor** if Status is lost; **Accelerated Heavy Armor** reflects regimental campaign issue (still banned for daily civil Spire wear).*

| Level | Weapons *(Always Available)* | Armor *(Accelerated)* | Defensive | Clockwork | Attachment Types *(By Slot)* |
|:---:|---|---|---|---|---|
| **1** | Shortsword, Spear, Handaxe, Warhammer, Constable Truncheon, Dagger, Shortbow | Padded, Leather, Studded Leather, Scale Mail, Chain Shirt | Wooden Shield, Basic Steel Shield | — | — |
| **2** | — | — | — | — | **Weapon:** Martial Melee Mods *(weighted pommels, serrated edges, grips)* |
| **3** | Broadsword / Arming Sword, Battle Axe, Longspear, Longsword, Standard Crossbow | Chain Mail, Splint Mail | Constable / Reinforced Riot Shield | — | **Armor:** Reinforced Plate & Padding \| **Defensive:** Shield Boss / Reinforcement |
| **5** | Trench Breaker Halberd, Greatsword / Zweihänder, Greataxe, Heavy Arbalest Crossbow | Steel Breastplate, Half Plate | Reinforced Steel Shield, Heavy Tower Shield | — | — |
| **6** | — | — | — | — | **Weapon:** Heavy Impact / Cleave Mods \| **Defensive:** Heavy Phalanx / Tower Mods |
| **7** | — | Full Plate Harness | Heraldic Pavise | — | **Armor:** Articulated / Bulwark Linings |
| **8** | — | — | — | — | **Weapon:** Apex Martial / Kinetic Edge Mods |
---

## 3. Class Feats
*Base melee and shield Fighter feats `[Player Core p.140–147]` are adopted 1-to-1 at baseline. Pure bow/crossbow feats (*Point-Blank Shot*, *Triple Shot*, *Incredible Aim*, *Impossible Volley*) are moved to the **[Marksman](Marksman.md)** class.*

### Feat Overview by Level
| Level | Feats Available | Base Reference | Status | Notes |
|---|---|---|---|---|
| **1st** | Double Slice, Exacting Strike, Power Attack, Reactive Shield, Snagging Strike, Sudden Charge | `[Player Core p.140–141]` | **Modified** | Melee & shield focus (*Point-Blank Shot* moved to `Marksman`). |
| **2nd** | Aggressive Block, Assisting Shot, Brutish Shove, Combat Hide, Dueling Parry, Intimidating Strike, Lunge, **Savage Combatant** *(New)* | `[Player Core p.141–142]` | **Modified** | Baseline 1-to-1 match + **Savage Combatant** option (replaces standalone Brute class). |
| **4th** | Barreling Charge, Dual-Handed Assault, Knockdown, Powerful Shove, Quick Reversal, **Relentless Savagery** *(New)*, Shielded Stride, Twin Parry | `[Player Core p.142–143]` | **Modified** | Baseline 1-to-1 match + **Relentless Savagery** upgrade. |
| **6th** | Advantageous Assault, Dueling Dance, Furious Focus, Reflexive Shield, Revealing Stab, Shield Warden, Shatter Defenses | `[Player Core p.143–144]` | **Modified** | Melee & shield focus (*Triple Shot* moved to `Marksman`). |
| **8th** | Blind-Fight, Disorienting Opening, Felling Strike, Incredible Aim, Mobile Shot Stance, Positioning Assault, Quick Shield Block, **Savage Onslaught** *(New)*, Sudden Leap | `[Player Core p.144–145]` | **Modified** | Baseline 1-to-1 match + **Savage Onslaught** upgrade. |
| **10th** | Certain Strike, Combat Patrol, Cut from the Air, Debilitating Shot, Disrupting Stance, Fearsome Brute, Mirror Shield, Overpowering Attack, Twin Riposte | `[Player Core p.145–146]` | **Unchanged** | Baseline 1-to-1 match. |
| **Capstone *(was 12th)*** | Dueling Riposte, Flinging Shove, Improved Knockdown, Incredible Ricochet, Lunging Stance, Paragon's Guard, Spring Attack | `[Player Core p.146–147]` | **Unchanged** | Baseline 1-to-1 match. |
| **Capstone *(was 14th)*** | Desperate Finish, Determination, Guiding Finish, Stance Savant, Two-Weapon Flurry | `[Player Core p.147]` | **Unchanged** | Baseline 1-to-1 match. |

### The Savage Combatant Feat Line (Levels 2, 4 & 8 — Replaces Standalone Brute Class)
*Available to both **Soldiers** and **Pugilists**. Represents dockside brawlers, trench shock-troopers, pit fighters, and fierce vanguard muscle who tap into raw, reckless adrenaline in close-quarters combat—modeled after Rage, but at a grounded, lower mechanical impact with strict ranged and social drawbacks.*

- **Savage Combatant — Feat 2 (Soldier, Pugilist):**
  - **Action:** 1 Action (Concentrate, Emotion, Mental). **Duration:** 1 minute, until no enemies remain, or until you fall unconscious (cooldown: 1 minute between uses).
  - **Adrenaline Surge (Lower-Impact Rage):**
    - Gain **temporary Hit Points equal to $\lfloor \text{Half your Level} \rfloor + \text{Constitution modifier}$** (minimum 1).
    - Gain a **+1 status bonus to melee weapon and unarmed damage rolls** (or **+2** with two-handed melee weapons).
    - Take a **–1 status penalty to AC**.
  - **Strict Ranged & Concentration Restrictions:**
    - **No Ranged Weapon Attacks:** While in a Savage state, your hands shake with tunnel-vision adrenaline; **you cannot make Ranged Weapon Strikes** (including bows, crossbows, and firearms/energy emitters; thrown melee weapons within 20 ft are permitted).
    - You cannot use actions with the **Concentrate** trait unless they are **Seek** or **Intimidate (Demoralize / Coerce)**.
  - **Severe Social Penalty (Except Intimidate):**
    - While in a Savage state—and for **10 minutes afterward** while your adrenaline ebbs and your demeanor remains visibly feral and volatile—you take a **–2 status penalty to all Charisma-, Intelligence-, and Wisdom-based social interaction checks and Understanding checks** (*Diplomacy, Deception, Performance, Society, and calling upon polite Favors*), **except for Intimidation**, which gains a **+1 status bonus**.

- **Relentless Savagery — Feat 4 (Soldier, Pugilist):**
  - **Prerequisites:** *Savage Combatant*.
  - **Benefits:**
    - Your Savage Combatant melee damage bonus increases to **+2** with one-handed melee weapons and unarmed strikes (or **+3** with two-handed melee weapons).
    - You gain a **+1 status bonus to Athletics checks** to **Grapple, Shove, Reposition, or Trip** while in your Savage state.
    - When you enter your Savage state (1 Action), you may immediately **Stride** up to half your Speed or **Step** as a free action.

- **Savage Onslaught — Feat 8 (Soldier, Pugilist):**
  - **Prerequisites:** *Relentless Savagery*.
  - **Benefits:**
    - Your temporary Hit Points when entering *Savage Combatant* increase to **$\text{Your Level} + \text{Constitution modifier}$**.
    - While in your Savage state, you gain **physical Resistance equal to your Constitution modifier (minimum 1) against Bludgeoning damage and all Nonlethal damage**.
    - Your melee damage bonus scales to **+3** with one-handed/unarmed strikes (**+4** with two-handed melee weapons), and you gain a **+1 status bonus to Intimidation (Demoralize)** checks (+2 total while Savage).

---

## 4. Spells & Apparatus (If Applicable)
*Not applicable.* The Soldier is a non-magical martial combatant and does not prepare or expend device or concoction spell slots.

---

## 5. Multiclass Archetype (Dedication)
*Characters of other classes can gain training in the Soldier archetype [Player Core p.219].*

- **Soldier Dedication (Feat 2):** `[Player Core p.219]`  
  - **Prerequisites:** Strength 14 (+2) or Dexterity 14 (+2).
  - **Benefits:** Trained in simple and martial weapons; trained in Athletics or Acrobatics (or another skill if already trained); trained in Soldier class DC.
- **Basic Soldier Maneuver (Feat 4):** Gain a 1st- or 2nd-level Soldier feat `[Player Core p.219]`.
- **Soldier's Resiliency (Feat 4):** Gain 3 additional HP for each Soldier archetype feat taken `[Player Core p.219]`.
- **Advanced Soldier Maneuver (Feat 6):** Gain a Soldier feat up to half your character level `[Player Core p.219]`.
- **Diverse Weapon Expert (Capstone Feat):** Expert proficiency in simple and martial weapons `[Player Core p.219]`.
