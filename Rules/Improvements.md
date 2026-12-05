# Social Class and Equipment Improvements

> **Scope:** Unified draft resource system. This document stands alone while in development and does not alter existing Status, Character Creation, or Equipment rules yet.

## Overview: Unified Resource Access (`Item / Quality`)

A character's equipment and spending resources represent **what they can reliably access inside the Spire and in areas where their family, house, guild, or sponsoring institution holds strong influence**. Outside that sphere of influence (the frontier, deep Neither, or hostile territory), you only have the gear and supplies you brought with you—you cannot swap items out until you return to friendly institutional backing.

### How to Build Your Resource Line

Each equipment slot uses **two separate `1–10` numbers: `Item / Quality`**:

1. **Copy your Starting Social row** (based on starting Status `0–90`; if your Status sits between tens, round down to the nearest 10). This gives your starting **Share**, base **Quality** (`0`–`4`), and starting **Consumables**.
2. **Add your Core Class row** for your current **Character Level (`1–10`)**.
3. **Calculate Each Number Independently (`min 1`, `max 10`):**
   - **`Item` (`1`–`10`, cap `10`):** Which **Equipment List (`List 1`–`List 10`)** you can draw from, matching Pathfinder Item Levels `1–10`. Across classes, slots scale between **`Level`** (primary role), **`Level - 1`** (secondary role, min `1`), and **`Level - 2`** (off-role, min `1`). Item `10` is the hard Spire retail ceiling.
   - **`Quality` (`1`–`10`, min `1`, cap `10`):** How far up that Equipment List (`Quality 1` to `Quality 10`) you have access to—controlling armor weight, weapon classes, exotic materials, and institutional apparatuses. Add your Starting Social base Quality + your Class `+Quality` bonus.
   - **`Share` (`gp`/month):** Free discretionary monthly gold (`Labors / Nobels`) for bribes, travel, lifestyle flair, hiring local help, and incidentals. Permanent enhanced gear is institutionally licensed and priced so `Share` cannot easily bypass your slot limits.
   - **`Consumables`:** Number of swappable single-use consumables or commercial battle gadgets you can restock inside your Spire / influence area.
   - **`Class Slot` (4th Slot):** A dedicated role-specific slot granted by your Core Class. Add your **Starting Social base Quality** to the Class Slot's `+Quality` (min `1`, cap `10`), just like the three base slots.

*Example:* A **Status 30 Guild Soldier** (`Share 20 gp | Base Quality 1 | Consumables 1`) at **Level 5** (`Share +5 gp | Defence 5 / +3 | Offence 5 / +3 | Other 3 / +1 | Consumables +1 | 2nd Offence 3 / +2`) totals:
**`Share 25 gp | Defence 5 / 4 | Offence 5 / 4 | Other 3 / 2 | Consumables 2 | 2nd Offence 3 / 3`**
*(For Defence, open **Item List 5** and pick any Defence item rated **Quality 1–4**.)*

### Swappable Slots & Automatic Lifestyle

- **Automatic Lifestyle:** Normal housing, daily meals, station-appropriate wardrobe, ward transit tolls, a legal `1d4` mundane utility knife, and a legal Fair Steel `1d6` dueling blade (if your Status grants Sword Rights) remain automatic and never consume slots. Standard Civil Spire carry and disarmament laws always apply.
- **Swapping Gear:** Given reasonable time inside the Spire or an area of strong family/guild influence (downtime, an armory visit, or overnight requisition), you may freely swap catalog gear in and out of your slots up to each slot's `Item / Quality` limit, and damaged baseline slot gear is automatically repaired or replaced.
- **The 3 Base Slots + 1 Class Slot:**
  - **Base Defence (`1` Slot):** Primary Armor suit *(plus `1` Shield **or** Reactive Defense Device up to your Defence `Item / Quality`, following the Third-Item rule: Shield or Reactive Device, never both)*.
  - **Offence (`1` Slot):** Primary Weapon *(melee, ranged, or unarmed handwraps/knuckles)*.
  - **Other (`1` Slot):** Primary utility item, worn/held apparatus, kit, or protective rig.
  - **Class Slot (`1` Slot):** Dedicated 4th slot defined on your Core Class table.

---

## Equipment Quality Scale (`1` to `10`)

Your **Starting Social** sets a base Quality of **`floor(Cost / 2)`** (`0` to `4`). As your character levels from `1` to `10`, your **Core Class** adds up to **`+6` Quality** in primary categories (`4 + 6 = 10`), explaining how experienced PCs gain access to heavier, finer, and more specialized equipment over their career.

| Quality | Setting Benchmark | **Defence** (Armor, Shields & Suits) | **Offence** (Weapons & Mods) | **Other** (Tools, Kits & Apparatuses) |
|:---:|---|---|---|---|
| **1** | Outcast / Scrap | Padded & basic Leather only; crude buckler | Small / light Simple weapons only (`1d4`–`1d6`: knives, clubs, slings) | Basic scavenged survival essentials |
| **2** | Labor / Basic | Studded leather, hide, wooden/scrap shields | Full Simple weapons + heavy work tools (picks, axes, shortbows, light crossbows) | Basic work kits, standard lantern, crude breather mask |
| **3** | Citizen / Commercial | Chain shirt, scale mail, basic steel shields | Standard Martial melee weapons, longbows, heavy crossbows | Commercial tools, climbing/disguise kits, `1–2 gp` gadgets |
| **4** | Guild / Service | **Steel Breastplate**, Constable/Riot shields, reinforced work dusters, **Resist 1** suits | **Base Neither Cartridge pistols** & Service Arc Rifles, full Martial arms, Niracrest/Ebon | Calibrated respirators, Guild/surgical/forensic kits, Tier 1 utility apparatuses |
| **5** | Heavy / Noble Entry | **Full Plate (Standard)**, Heavy Hazmat, **Tier 1 Powered Rigs**, **Tier 1 Reactive Defense** | **Heavy Cartridge arms** (Arquebus, Force Breaker), Rotary pistols, calibrated nonlethal munitions | Mid-tier Clockwork/Collegium apparatuses, standard Reaction Manifolds |
| **6** | Veteran / Gentry | **Fluted Plate**, **Resist 2** Protection Suits, Baffled Silent-Joints | **Utility Clockwork Weapon Mods** (Articulated Chassis, Pneumatic Reels) | Collegium arrays, advanced surgical/engineering rigs, `3–4 gp` gadgets |
| **7** | Noble / High Armory | **Masterwork Plate**, **Tier 2 Reactive Defense**, concealed fine weave | **Elemental Clockwork Mods** (Phosphorus/Frost/Piezo), Masterwork Fair Steel | High-society/estate apparatuses, premium cleanroom sera & auto-injectors |
| **8** | Wall Merchant / Elite | **Tier 2 Powered Exosuits** (*Iron Titan / Reflex Weave*), **Mitheral / Gildrod** linings | **Mitheral / Gildrod weapons**, elite cartel/military ordnance | Apex retail apparatuses, chromatic stealth mantles, master diagnostic gear |
| **9** | Great House / Masterwork | **Custom Mitheral Plate & Apex Shields**, bespoke armored formalwear | **Custom Masterwork Arms** & rare guild prototypes | Top-tier cleanroom kits, royal-patent tools, Aither tonics |
| **10** | Crown / Apex Retail | **Unrestricted Spire Retail** (best catalog armor/suits on that Item List) | **Unrestricted Spire Retail** (Elven Aither imports, best weapons on that Item List) | **Unrestricted Spire Retail** (any catalog item on that Item List) |

*Note on Level 1 Armor Contrast:* A Status `0–10` Soldier (`0 + 1 / +1 = 1 / 1`) starts in basic Leather and small weapons, climbing into Breastplate and Full Plate as they level. A Status `80–90` Noble Soldier (`4 + 1 / +1 = 1 / 5`) starts with access to **Full Platemail** right at Level 1, while their Retainers use the `(3)` replacement (`3 + 1 = 4`) for Steel Breastplate.

---

## Writs and Royal Decrees (Rare Rewards)

Because your **Social + Class** line handles normal `Level` to `Level - 2` swappable gear, **Writs and Decrees** are **less common, high-impact rewards** reserved for items beyond your normal curve:

- **Group Writ:** Issued by a House, Guild, Regiment, Collegium, or Syndicate for major service. Grants **one** of the following:
  1. **Over-Level Item:** `1` item up to **`+2` Item** above that slot's `Item` limit (max `Item 10`),
  2. **Over-Quality Item:** `1` item up to **`+3` Quality** above that slot's `Quality` limit (max `Quality 10`), or
  3. **Extra Permanent Slot:** An additional permanent swappable slot at your current `Item / Quality` rating.
- **Royal Decree (*"In the King's Name"*):** The rarest reward, granted directly by the Crown or a royal bailiff. Grants **either** an **Item 11–12 Relic / Bespoke Masterwork** (outside the 10 Spire retail lists) **or** a **slot-free Quality `10` item** exempt from normal slot limits and social-grade restrictions.
- **Replacement Tiers:** Both Writs and Decrees still follow the three durability tiers—**Lesser** (single physical item; no replacement if lost/destroyed), **Standard** (catalog item; automatically repaired/replaced at Downtime), and **Greater** (unique/relic item with a recorded value; if lost/destroyed, converts into a Standard Writ/Decree of equivalent tier).

---

## Starting Social

Use the **Cost** column to determine starting Status. **Share** is the free monthly spending gold provided by your Status; **Defence**, **Offence**, and **Other** list your starting **Base Quality** (`floor(Cost / 2)`).

> **Servants & Retainers Quality Replacement `()`:** For Social Cost `6` or higher (`Status 60–90`), the number in parentheses—`3(2)` or `4(3)`—is a **replacement Base Quality used by Servants and Retainers** serving that patron or house when calculating their gear quality (one tier below their employer's personal access).

| Cost | Status | Share | Defence (Quality) | Offence (Quality) | Other (Quality) | Consumables |
|---:|---:|---:|:---:|:---:|:---:|---:|
| 0 | 0 | 2 gp | 0 | 0 | 0 | 0 |
| 1 | 10 | 5 gp | 0 | 0 | 0 | 0 |
| 2 | 20 | 10 gp | 1 | 1 | 1 | 1 |
| 3 | 30 | 20 gp | 1 | 1 | 1 | 1 |
| 4 | 40 | 35 gp | 2 | 2 | 2 | 2 |
| 5 | 50 | 55 gp | 2 | 2 | 2 | 2 |
| 6 | 60 | 80 gp | 3(2) | 3(2) | 3(2) | 2 |
| 7 | 70 | 110 gp | 3(2) | 3(2) | 3(2) | 3 |
| 8 | 80 | 150 gp | 4(3) | 4(3) | 4(3) | 3 |
| 9 | 90 | 200 gp | 4(3) | 4(3) | 4(3) | 4 |

---

## Social Classes

The class names below follow the starting options in [`edges.md`](./_drafts/edges.md). Penal Restraint and Sovereign Apex are also included because they are defined in the social hierarchy, though they are not listed as Edge purchase options.

| Social Class | Lowest Status | Highest Status |
|---|---:|---:|
| Non-Citizen / Warrens Outcast | 0 | 0 |
| Penal Restraint | 1 | 10 |
| Physical Labor (Unskilled / Zero Trust) | 6 | 18 |
| Servant | 10 | 30 |
| Trusted Laborers | 11 | 24 |
| Freemen / Freewomen (Unaffiliated) | 16 | 30 |
| Retainer | 20 | 50 |
| Apprentices & Enlisted Recruits | 21 | 33 |
| Guild Craftsmen & Artisans | 26 | 55 |
| Military & Constabulary Regulars | 26 | 65 |
| Standard Merchants | 30 | 70 |
| Professional Organizations | 35 | 60 |
| Crown Servants | 40 | 60 |
| Academia & University Collegium | 45 | 70 |
| Lesser Nobility (Working Gentry) | 55 | 68 |
| Noble House Specialists | 55 | 85 |
| Standard Nobility (Landed Peers) | 65 | 80 |
| Wall Merchants | 80 | 90 |
| Great House Nobles | 85 | 95 |
| Sovereign Apex | 96 | 100 |

**Noble House Specialists** are attached to a Standard Noble household or higher-status organization to perform a defined job, distinguishing them from general servants and retainers.

### Servants and Retainers

- **Servants:** Full-time employees of individuals with Status 50 or higher who can afford to employ them. Their listed Status is their default when they are not representing their employer. They must purchase a Status within 30 points of the people they serve. When calculating gear Quality from a Cost `6+` employer's row, use the parenthetical `()` replacement value.
- **Retainers:** The most trusted employees and associates of a house or group. They must purchase a Status within 20 points of the group they serve. Their listed Status is how they are treated when they are not representing their employers. When calculating gear Quality from a Cost `6+` employer's row, use the parenthetical `()` replacement value.

### Crown Servants

Crown Servants are non-nobles who have pledged their primary allegiance to the Crown and serve as lower-level administrators. This Status applies only while they are employed.

### Retired Professionals

Any professional who is neither a Merchant nor a Noble has a retired Status equal to half the Status of active members of their profession after an honorable retirement or discharge. They may be called on to help and remain the responsibility of the group they left, but they have no permanent responsibility to that group.

### Player-Character Retirement or Discharge

When a player character retires or is discharged, their Status immediately drops to the new level. They may work with the Storyteller to regain their former Status by providing a good story-driven reason, but will be judged by both groups.

The exception is when a character purchased higher Status at character creation. For example, a Lesser Noble who served in the military and purchased Lesser Noble Status remains a Lesser Noble upon retirement. Society judges them by their birth Status, not by the group they served.

### Higher Status

Players have 2 options when buying higher Status:

1. **Disowned / Unknown:** They have no obligation to the higher-status group, but resources are calculated off their assumed played Status.
2. **Serving:** For any reason, the higher-status group assigned them to the new role. Their base resources are calculated off the purchased Status, but they must always live up to the rules and expectations of both groups. The Status used depends on the activity; if it is unclear which one takes precedence, the player may choose, though the final decision always rests with the Game Master after listening to the player's objection, if any.

---

## Core Class Tables

Each slot cell lists **`Item / +Quality`**. Add your **Starting Social Base Quality** to each slot's **`+Quality`** (minimum final Quality **`1`**, maximum **`10`**). Your **Class Slot** adds your Starting Social Base Quality in the same way.

### Chirurgeon
*Role Focus:* Full `Other` (`L`), high `Consumables`, and a dedicated **Medical / Surgical Rig** (`L`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Medical / Surgical Rig) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +0 | 1 / +0 | 1 / +1 | +2 | 1 / +2 |
| 2 | +0 gp | 1 / +0 | 1 / +0 | 2 / +1 | +2 | 2 / +2 |
| 3 | +5 gp | 1 / +0 | 1 / +0 | 3 / +2 | +3 | 3 / +3 |
| 4 | +5 gp | 2 / +1 | 2 / +1 | 4 / +2 | +3 | 4 / +3 |
| 5 | +5 gp | 3 / +1 | 3 / +1 | 5 / +3 | +4 | 5 / +4 |
| 6 | +10 gp | 4 / +1 | 4 / +1 | 6 / +3 | +4 | 6 / +4 |
| 7 | +10 gp | 5 / +2 | 5 / +2 | 7 / +4 | +5 | 7 / +5 |
| 8 | +15 gp | 6 / +2 | 6 / +2 | 8 / +5 | +5 | 8 / +5 |
| 9 | +15 gp | 7 / +2 | 7 / +2 | 9 / +5 | +6 | 9 / +6 |
| 10 | +20 gp | 8 / +3 | 8 / +3 | 10 / +6 | +6 | 10 / +6 |

### Clockwork Engineer
*Role Focus:* Full `Other` (`L`), balanced `Defence`/`Offence` (`L-1`), and a dedicated **Prototype / Apparatus Slot** (`L`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Prototype / Apparatus) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +1 | +1 | 1 / +2 |
| 2 | +0 gp | 1 / +1 | 1 / +1 | 2 / +1 | +1 | 2 / +2 |
| 3 | +5 gp | 2 / +1 | 2 / +1 | 3 / +2 | +1 | 3 / +3 |
| 4 | +5 gp | 3 / +2 | 3 / +2 | 4 / +2 | +2 | 4 / +3 |
| 5 | +5 gp | 4 / +2 | 4 / +2 | 5 / +3 | +2 | 5 / +4 |
| 6 | +10 gp | 5 / +2 | 5 / +2 | 6 / +3 | +2 | 6 / +4 |
| 7 | +10 gp | 6 / +3 | 6 / +3 | 7 / +4 | +2 | 7 / +5 |
| 8 | +15 gp | 7 / +3 | 7 / +3 | 8 / +5 | +3 | 8 / +5 |
| 9 | +15 gp | 8 / +4 | 8 / +4 | 9 / +5 | +3 | 9 / +6 |
| 10 | +20 gp | 9 / +4 | 9 / +4 | 10 / +6 | +3 | 10 / +6 |

### Clockwork Rifleman
*Role Focus:* Dedicated **Ranged Firearm Slot** (`L`, starting at `+4` Quality so even low-status Riflemen can field a working cartridge arm) plus `Defence`/`Offence` (`L-1`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Ranged Firearm) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +0 | 1 / +4 |
| 2 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +0 | 2 / +4 |
| 3 | +0 gp | 2 / +1 | 2 / +1 | 1 / +0 | +0 | 3 / +4 |
| 4 | +5 gp | 3 / +2 | 3 / +2 | 2 / +1 | +1 | 4 / +4 |
| 5 | +5 gp | 4 / +2 | 4 / +2 | 3 / +1 | +1 | 5 / +5 |
| 6 | +5 gp | 5 / +2 | 5 / +2 | 4 / +1 | +1 | 6 / +5 |
| 7 | +10 gp | 6 / +3 | 6 / +3 | 5 / +2 | +1 | 7 / +5 |
| 8 | +10 gp | 7 / +3 | 7 / +3 | 6 / +2 | +2 | 8 / +5 |
| 9 | +10 gp | 8 / +4 | 8 / +4 | 7 / +2 | +2 | 9 / +6 |
| 10 | +15 gp | 9 / +4 | 9 / +4 | 8 / +3 | +2 | 10 / +6 |

### Grey Marketeer
*Role Focus:* Full `Other` (`L`), high `Share` & `Consumables`, `Offence` (`L-1`), and a **Black-Market Flex Slot** (`L-1`, usable for either `Offence` or `Other`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Black-Market Flex) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +10 gp | 1 / +0 | 1 / +1 | 1 / +1 | +2 | 1 / +1 |
| 2 | +15 gp | 1 / +0 | 1 / +1 | 2 / +1 | +2 | 1 / +1 |
| 3 | +25 gp | 1 / +0 | 2 / +1 | 3 / +2 | +3 | 2 / +2 |
| 4 | +35 gp | 2 / +1 | 3 / +2 | 4 / +2 | +3 | 3 / +2 |
| 5 | +45 gp | 3 / +1 | 4 / +2 | 5 / +3 | +4 | 4 / +3 |
| 6 | +55 gp | 4 / +1 | 5 / +2 | 6 / +3 | +4 | 5 / +3 |
| 7 | +65 gp | 5 / +2 | 6 / +3 | 7 / +4 | +5 | 6 / +4 |
| 8 | +75 gp | 6 / +2 | 7 / +3 | 8 / +5 | +5 | 7 / +4 |
| 9 | +85 gp | 7 / +2 | 8 / +4 | 9 / +5 | +6 | 8 / +5 |
| 10 | +100 gp | 8 / +3 | 9 / +4 | 10 / +6 | +6 | 9 / +5 |

### Marksman
*Role Focus:* Dedicated **Ranged Bow / Crossbow Slot** (`L`, starting at `+3` Quality for full bows/crossbows) plus `Defence`/`Offence`/`Other` (`L-1`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Ranged Bow / Crossbow) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +0 | 1 / +3 |
| 2 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +0 | 2 / +3 |
| 3 | +0 gp | 2 / +1 | 2 / +1 | 2 / +0 | +0 | 3 / +3 |
| 4 | +5 gp | 3 / +2 | 3 / +2 | 3 / +1 | +1 | 4 / +4 |
| 5 | +5 gp | 4 / +2 | 4 / +2 | 4 / +1 | +1 | 5 / +4 |
| 6 | +5 gp | 5 / +2 | 5 / +2 | 5 / +1 | +1 | 6 / +4 |
| 7 | +10 gp | 6 / +3 | 6 / +3 | 6 / +2 | +1 | 7 / +5 |
| 8 | +10 gp | 7 / +3 | 7 / +3 | 7 / +2 | +2 | 8 / +5 |
| 9 | +10 gp | 8 / +4 | 8 / +4 | 8 / +2 | +2 | 9 / +6 |
| 10 | +15 gp | 9 / +4 | 9 / +4 | 9 / +3 | +2 | 10 / +6 |

### Merchant
*Role Focus:* Highest `Share` and `Consumables`, full `Other` (`L`), plus a **2nd `Other` (Trade) Slot** (`L-1`); `Defence`/`Offence` (`L-2`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (2nd Other — Trade) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +20 gp | 1 / +0 | 1 / +0 | 1 / +1 | +3 | 1 / +1 |
| 2 | +30 gp | 1 / +0 | 1 / +0 | 2 / +1 | +3 | 1 / +1 |
| 3 | +45 gp | 1 / +0 | 1 / +0 | 3 / +2 | +4 | 2 / +2 |
| 4 | +60 gp | 2 / +1 | 2 / +1 | 4 / +2 | +4 | 3 / +2 |
| 5 | +75 gp | 3 / +1 | 3 / +1 | 5 / +3 | +5 | 4 / +3 |
| 6 | +95 gp | 4 / +1 | 4 / +1 | 6 / +3 | +6 | 5 / +3 |
| 7 | +115 gp | 5 / +2 | 5 / +2 | 7 / +4 | +6 | 6 / +4 |
| 8 | +135 gp | 6 / +2 | 6 / +2 | 8 / +5 | +7 | 7 / +4 |
| 9 | +155 gp | 7 / +2 | 7 / +2 | 9 / +5 | +7 | 8 / +5 |
| 10 | +180 gp | 8 / +3 | 8 / +3 | 10 / +6 | +8 | 9 / +5 |

### Noble
*Role Focus:* High `Share` and `Consumables`, full `Other` (`L`), plus a **2nd `Other` (Prestige) Slot** (`L-1`); `Defence`/`Offence` (`L-2`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (2nd Other — Prestige) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +15 gp | 1 / +0 | 1 / +0 | 1 / +1 | +2 | 1 / +1 |
| 2 | +25 gp | 1 / +0 | 1 / +0 | 2 / +1 | +2 | 1 / +1 |
| 3 | +35 gp | 1 / +0 | 1 / +0 | 3 / +2 | +3 | 2 / +2 |
| 4 | +45 gp | 2 / +1 | 2 / +1 | 4 / +2 | +3 | 3 / +2 |
| 5 | +60 gp | 3 / +1 | 3 / +1 | 5 / +3 | +4 | 4 / +3 |
| 6 | +75 gp | 4 / +1 | 4 / +1 | 6 / +3 | +4 | 5 / +3 |
| 7 | +90 gp | 5 / +2 | 5 / +2 | 7 / +4 | +5 | 6 / +4 |
| 8 | +110 gp | 6 / +2 | 6 / +2 | 8 / +5 | +5 | 7 / +4 |
| 9 | +130 gp | 7 / +2 | 7 / +2 | 9 / +5 | +6 | 8 / +5 |
| 10 | +150 gp | 8 / +3 | 8 / +3 | 10 / +6 | +6 | 9 / +5 |

### Officer
*Role Focus:* Full `Defence` (`L`), strong `Offence`/`Other` (`L-1`), solid `Share`, and a **Command Sidearm / Kit Slot** (`L-2`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Command Sidearm / Kit) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +5 gp | 1 / +1 | 1 / +1 | 1 / +1 | +1 | 1 / +1 |
| 2 | +5 gp | 2 / +1 | 1 / +1 | 1 / +1 | +1 | 1 / +1 |
| 3 | +10 gp | 3 / +2 | 2 / +2 | 2 / +1 | +1 | 1 / +1 |
| 4 | +15 gp | 4 / +2 | 3 / +2 | 3 / +2 | +2 | 2 / +2 |
| 5 | +20 gp | 5 / +3 | 4 / +3 | 4 / +2 | +2 | 3 / +2 |
| 6 | +25 gp | 6 / +3 | 5 / +3 | 5 / +2 | +2 | 4 / +2 |
| 7 | +30 gp | 7 / +4 | 6 / +4 | 6 / +3 | +2 | 5 / +3 |
| 8 | +35 gp | 8 / +4 | 7 / +4 | 7 / +3 | +3 | 6 / +3 |
| 9 | +40 gp | 9 / +5 | 8 / +5 | 8 / +4 | +3 | 7 / +4 |
| 10 | +50 gp | 10 / +5 | 9 / +5 | 9 / +4 | +3 | 8 / +4 |

### Pugilist
*Role Focus:* Full `Defence` and `Offence` (`L`, applying to unarmed handwraps/knuckles & concealed weave), `Other` (`L-1`), and a **Mobility / Concealed Wear Slot** (`L-2`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Mobility / Concealed Wear) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +1 | 1 / +1 |
| 2 | +0 gp | 2 / +1 | 2 / +1 | 1 / +0 | +1 | 1 / +1 |
| 3 | +0 gp | 3 / +2 | 3 / +2 | 2 / +0 | +1 | 1 / +1 |
| 4 | +5 gp | 4 / +2 | 4 / +2 | 3 / +1 | +2 | 2 / +2 |
| 5 | +5 gp | 5 / +3 | 5 / +3 | 4 / +1 | +2 | 3 / +2 |
| 6 | +5 gp | 6 / +3 | 6 / +3 | 5 / +1 | +2 | 4 / +2 |
| 7 | +10 gp | 7 / +4 | 7 / +4 | 6 / +2 | +2 | 5 / +3 |
| 8 | +10 gp | 8 / +4 | 8 / +5 | 7 / +2 | +3 | 6 / +3 |
| 9 | +10 gp | 9 / +5 | 9 / +5 | 8 / +2 | +3 | 7 / +4 |
| 10 | +15 gp | 10 / +5 | 10 / +6 | 9 / +3 | +3 | 8 / +4 |

### Rake
*Role Focus:* Full `Offence` (`L`), strong `Defence`/`Other` (`L-1`), elevated `Share` & `Consumables`, and a **Salon / Dueling Gear Slot** (`L-2`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Salon / Dueling Gear) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +10 gp | 1 / +1 | 1 / +1 | 1 / +1 | +1 | 1 / +1 |
| 2 | +15 gp | 1 / +1 | 2 / +1 | 1 / +1 | +1 | 1 / +1 |
| 3 | +20 gp | 2 / +1 | 3 / +2 | 2 / +2 | +2 | 1 / +1 |
| 4 | +25 gp | 3 / +2 | 4 / +2 | 3 / +2 | +2 | 2 / +2 |
| 5 | +35 gp | 4 / +2 | 5 / +3 | 4 / +3 | +2 | 3 / +2 |
| 6 | +40 gp | 5 / +2 | 6 / +3 | 5 / +3 | +3 | 4 / +2 |
| 7 | +50 gp | 6 / +3 | 7 / +4 | 6 / +4 | +3 | 5 / +3 |
| 8 | +60 gp | 7 / +3 | 8 / +4 | 7 / +4 | +3 | 6 / +3 |
| 9 | +70 gp | 8 / +4 | 9 / +5 | 8 / +5 | +4 | 7 / +4 |
| 10 | +80 gp | 9 / +4 | 10 / +5 | 9 / +5 | +4 | 8 / +4 |

### Scholar
*Role Focus:* Full `Other` (`L`), elevated `Share` & `Consumables`, `Defence`/`Offence` (`L-2`), and a dedicated **Analytical / Reactive Slot** (`L`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Analytical / Reactive) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +5 gp | 1 / +0 | 1 / +0 | 1 / +1 | +1 | 1 / +2 |
| 2 | +5 gp | 1 / +0 | 1 / +0 | 2 / +1 | +1 | 2 / +2 |
| 3 | +10 gp | 1 / +0 | 1 / +0 | 3 / +2 | +2 | 3 / +3 |
| 4 | +15 gp | 2 / +1 | 2 / +1 | 4 / +2 | +2 | 4 / +3 |
| 5 | +20 gp | 3 / +1 | 3 / +1 | 5 / +3 | +2 | 5 / +4 |
| 6 | +25 gp | 4 / +1 | 4 / +1 | 6 / +3 | +3 | 6 / +4 |
| 7 | +30 gp | 5 / +2 | 5 / +2 | 7 / +4 | +3 | 7 / +5 |
| 8 | +35 gp | 6 / +2 | 6 / +2 | 8 / +5 | +3 | 8 / +5 |
| 9 | +40 gp | 7 / +2 | 7 / +2 | 9 / +5 | +4 | 9 / +6 |
| 10 | +50 gp | 8 / +3 | 8 / +3 | 10 / +6 | +4 | 10 / +6 |

### Scout
*Role Focus:* Full `Offence` (`L`), strong `Defence`/`Other` (`L-1`), and a **Backup Weapon / Sapper Rig Slot** (`L-2`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Backup Weapon / Sapper Rig) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +1 | +1 | 1 / +1 |
| 2 | +0 gp | 1 / +1 | 2 / +1 | 1 / +1 | +1 | 1 / +1 |
| 3 | +0 gp | 2 / +1 | 3 / +2 | 2 / +2 | +1 | 1 / +1 |
| 4 | +5 gp | 3 / +2 | 4 / +2 | 3 / +2 | +2 | 2 / +2 |
| 5 | +5 gp | 4 / +2 | 5 / +3 | 4 / +3 | +2 | 3 / +2 |
| 6 | +5 gp | 5 / +2 | 6 / +3 | 5 / +3 | +2 | 4 / +2 |
| 7 | +10 gp | 6 / +3 | 7 / +4 | 6 / +4 | +2 | 5 / +3 |
| 8 | +10 gp | 7 / +3 | 8 / +4 | 7 / +4 | +3 | 6 / +3 |
| 9 | +10 gp | 8 / +4 | 9 / +5 | 8 / +5 | +3 | 7 / +4 |
| 10 | +15 gp | 9 / +4 | 10 / +5 | 9 / +5 | +3 | 8 / +4 |

### Soldier
*Role Focus:* Full `Defence` and `Offence` (`L`, `+1→+6`), `Other` (`L-2`), plus a **2nd Offence (Backup Weapon) Slot** (`L-2`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (2nd Offence — Backup) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +0 | 1 / +1 |
| 2 | +0 gp | 2 / +1 | 2 / +1 | 1 / +0 | +0 | 1 / +1 |
| 3 | +0 gp | 3 / +2 | 3 / +2 | 1 / +0 | +0 | 1 / +1 |
| 4 | +5 gp | 4 / +2 | 4 / +2 | 2 / +1 | +1 | 2 / +2 |
| 5 | +5 gp | 5 / +3 | 5 / +3 | 3 / +1 | +1 | 3 / +2 |
| 6 | +5 gp | 6 / +3 | 6 / +3 | 4 / +1 | +1 | 4 / +2 |
| 7 | +10 gp | 7 / +4 | 7 / +4 | 5 / +2 | +1 | 5 / +3 |
| 8 | +10 gp | 8 / +5 | 8 / +5 | 6 / +2 | +2 | 6 / +3 |
| 9 | +10 gp | 9 / +5 | 9 / +5 | 7 / +2 | +2 | 7 / +4 |
| 10 | +15 gp | 10 / +6 | 10 / +6 | 8 / +3 | +2 | 8 / +4 |

### Survivor
*Role Focus:* Full `Other` (`L`), strong `Defence`/`Offence` (`L-1`), and a **Clandestine / Tool Slot** (`L-1`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Clandestine / Tool) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +1 | +1 | 1 / +1 |
| 2 | +5 gp | 1 / +1 | 1 / +1 | 2 / +1 | +1 | 1 / +1 |
| 3 | +5 gp | 2 / +1 | 2 / +2 | 3 / +2 | +1 | 2 / +2 |
| 4 | +5 gp | 3 / +2 | 3 / +2 | 4 / +2 | +2 | 3 / +2 |
| 5 | +10 gp | 4 / +2 | 4 / +3 | 5 / +3 | +2 | 4 / +3 |
| 6 | +10 gp | 5 / +2 | 5 / +3 | 6 / +3 | +2 | 5 / +3 |
| 7 | +15 gp | 6 / +3 | 6 / +4 | 7 / +4 | +2 | 6 / +4 |
| 8 | +15 gp | 7 / +3 | 7 / +4 | 8 / +4 | +3 | 7 / +4 |
| 9 | +20 gp | 8 / +4 | 8 / +5 | 9 / +5 | +3 | 8 / +5 |
| 10 | +25 gp | 9 / +4 | 9 / +5 | 10 / +5 | +3 | 9 / +5 |

### WarRider
*Role Focus:* Full `Defence` and `Offence` (`L`, `+1→+6`), `Other` (`L-2`), and a **Mount & Barding Slot** (`L-1`).

| Level | Share | Defence | Offence | Other | Consumables | Class Slot (Mount & Barding) |
|---:|---:|:---:|:---:|:---:|---:|:---:|
| 1 | +0 gp | 1 / +1 | 1 / +1 | 1 / +0 | +0 | 1 / +1 |
| 2 | +0 gp | 2 / +1 | 2 / +1 | 1 / +0 | +0 | 1 / +1 |
| 3 | +5 gp | 3 / +2 | 3 / +2 | 1 / +0 | +0 | 2 / +2 |
| 4 | +5 gp | 4 / +2 | 4 / +2 | 2 / +1 | +1 | 3 / +2 |
| 5 | +5 gp | 5 / +3 | 5 / +3 | 3 / +1 | +1 | 4 / +3 |
| 6 | +10 gp | 6 / +3 | 6 / +3 | 4 / +1 | +1 | 5 / +3 |
| 7 | +10 gp | 7 / +4 | 7 / +4 | 5 / +2 | +1 | 6 / +4 |
| 8 | +15 gp | 8 / +5 | 8 / +5 | 6 / +2 | +2 | 7 / +4 |
| 9 | +15 gp | 9 / +5 | 9 / +5 | 7 / +2 | +2 | 8 / +5 |
| 10 | +20 gp | 10 / +6 | 10 / +6 | 8 / +3 | +2 | 9 / +5 |

---

## Equipment Lists (Items 1–10)

Each **Item (`1`–`10`)** corresponds to one Equipment List below (aligned to Pathfinder Item Levels `1–10`). A character may freely swap in any item from **their slot's Item List (or any lower Item List)** up to their slot's **Quality (`1`–`10`)**.

### Item List 1 — Mundane & Level 1 Gear *(Example Starter List)*

| Quality | Defence | Offence | Other |
|:---:|---|---|---|
| **1** | Padded coat, basic leather, scrap buckler | Dagger, club, brass knuckles, sling, improvised melee | Basic rations, rope, crude lantern, scavenged tools |
| **2** | Studded leather, hide armor, wooden shield | Full Simple weapons, mining pick, axe, shortbow, light crossbow | Basic work kits, standard lantern, crude breather mask |
| **3** | Chain shirt, scale mail, steel shield | Martial melee weapons, longbow, heavy crossbow | Commercial tools, climbing/disguise kits, `1–2 gp` gadgets |
| **4** | Steel breastplate, Constable/Riot shield, reinforced work duster | Base Neither Cartridge pistol, Service Arc Rifle, full Martial arms | Calibrated respirator, surgical/guild/forensic kit, Acoustic Resonator |
| **5** | **Full Plate (Standard)**, Heavy Hazmat suit | Heavy Cartridge arms (Arquebus, Force Breaker), Rotary pistol | Spire compass, surveyor/diagnostic tools, Reaction Manifold (base) |
| **6** | Fluted Plate, tailored armored frock coat | Precision Martial & Guild-tuned firearms | Collegium/University field kits, `3–4 gp` commercial gadgets |
| **7** | Masterwork Plate, fine concealed weave | Masterwork Fair Steel dueling blade (`Hardness 9`) | High-society/estate apparatuses, premium field supplies |
| **8** | Elite cartel/military ceremonial plate | Elite-tuned ordnance & bespoke firearm fittings | Master diagnostic gear, luxury travel & salon kits |
| **9** | Custom Great House plate & heraldic pavise | Custom masterwork blades (`Hardness 10`) & heirloom arms | Royal-patent tools, Aither revitalizing tonics |
| **10** | Unrestricted Item 1 Spire retail | Elven Aither imports *(Aither only)* & unrestricted Item 1 retail | Unrestricted Item 1 Spire retail |

### Item Lists 2–10 — Working Scaffold *(To Populate)*

| Item List | Pathfinder / Clockwork Benchmark | Defence Focus | Offence Focus | Other Focus |
|:---:|---|---|---|---|
| **List 2** | **Lv 2** — `+1 Niracrest` Weapons & Early Tools | Enhanced mundane & early shields | `+1 Niracrest` weapons (by Quality tier) | Quick-Change Rig, early `+1` tools |
| **List 3** | **Lv 3** — Resist 1 Suits & Tier 1 Reactive | Resist 1 Protection Suits, Tier 1 Reactive Defense, Parrying Vane | Pneumatic Reels, early calibrated munitions | Gyro Boots, Assay Meter, Auto-Siphon |
| **List 4** | **Lv 4** — `+1 Striking` & Tier 1 Powered Rigs | Tier 1 Limited Powered Rigs (*Hydraulic Brute / Gyro-Agile*) | **`+1 Striking Niracrest`** weapons | Surgical Gauntlets, Rigger Harness, Compressed Trunk |
| **List 5** | **Lv 5** — `+1` Armor & Mid Apparatuses | **`+1 Ebon / Niracrest` Armor**, Baffled Silent-Joints | Specialized `+1 Striking` variants | Phosphor-Infrared Lenses, Articulated Pick-Comb, Sonic Discharger |
| **List 6** | **Lv 6** — Articulated Mods & Advanced Kits | Specialized `+1` Armor & reinforced shields | Clockwork Articulated Chassis weapons | Advanced Guild/Collegium field kits |
| **List 7** | **Lv 7** — Resist 2 Suits & Tier 2 Reactive | Resist 2 Protection Suits, Tier 2 Reactive Defense, Steam Canopy | Pneumatic Impactor Gauntlet, advanced ranged | Chromatic Mantle, Nutrient Auto-Infuser, Focused Arc Emitter, Turbine |
| **List 8** | **Lv 8** — `+1 Resilient` & Elemental Mods | **`+1 Resilient` Armor** | Elemental Clockwork Modules (*Phosphorus / Frost / Piezo*) | Pneumatic Piton Spike, Refractive Aerosol, high apparatuses |
| **List 9** | **Lv 9** — Tier 2 Powered Exoskeletons | **Tier 2 Powered Exosuits** (*Iron Titan / Reflex Weave*) | Masterwork `+1 Striking` + Mod combos | High-tier `+2` skill & diagnostic apparatuses |
| **List 10** | **Lv 10** — `+2 Striking Mitheral` *(Retail Cap)* | Apex Lv 10 Armor, Exosuits & Shields | **`+2 Striking Mitheral`** weapons | Pneumatic Piston Greaves (*Boots of Speed*), apex retail kits |
