# 06 — Social Status, Wealth, Currency & Commerce (AI Reference)

> **Scope:** Load when writing character creation, social interactions, NPC class reactions, guild/house politics, shopping, bribes, or wealth/writ rewards.
> **Authoritative Full Docs:** [World/03_SocialClasses.md](../../World/03_SocialClasses.md) (narrative ladder), [Rules/03_CoreSystems/SocialClassAndCorruptionRules.md](../../Rules/03_CoreSystems/SocialClassAndCorruptionRules.md) (status upkeep), [Rules/03_CoreSystems/ResourcesAndWealth.md](../../Rules/03_CoreSystems/ResourcesAndWealth.md) (4-category resource model).
> **Storyteller Latitude:** Currency norms, tolls, and social-response cutoffs are setting guidelines to adapt to the story, not rigid tax codes.

---

## 1. The Canonical 0–100 Overlapping Social Scale (By Edge Cost) `[CANON]`

Status = wealth = backing. You must spend at your station or fall; group/house backing matters far more than personal coin. At character creation, spend **0–9 Edge Points** and pick **one** entry under that cost (`Status 25` = **2 pts**; all other costs = $\lceil \text{Status}/10 \rceil$; every standard start has at least `±5` room inside its band; where both a clean `x0` and a higher-cost `x5` start exist in a band, only the clean `x0` entry is listed). **Overpaid Starting Status Exemption:** Whenever an Edge Cost `C` grants a starting Status `5` points below `10 × C` (e.g., Cost `1` for `5`), the player only needs to expend a Decree/Writ when reaching the next 10-point threshold above `10 × C` (`20` instead of `10`).

- **Cost 0:** `Non-Citizen / Bonded Servant` (`0`, `≤0`; Status 0 warning: PC bonded servant only, killable at will).
- **Cost 1:** `Indentured Servant` (`5`, `1–10`; Status 1–20 warning; overpaid Cost 1 → no Decree at `10`, only at `20`), `Unskilled Day Laborer` (`10`, `5–15`; Status 1–20 warning).
- **Cost 2:** `Trusted Laborer` (`20`, `10–25`; Status 1–20 warning), `Apprentice` (`25`, `15–30`; Status 21–25 warning), `Military Recruit` (`25`, `15–30`; Status 21–25 warning; **when assigned with higher-rank military members, treat Status as `30` for equipment and resources**; Spire law exception **on duty & task-required only**), `Freeman / Freewoman` (`25`, `20–35`; Status 21–25 warning).
- **Cost 3:** `Established Freeman / Freewoman` (`30`, `20–35`), `Military: Active Duty` (`30`, `25–35`, Ret `30`; on-duty/task-required Spire law exception only), `Guild Craftsman` (`30`, `25–40`), `Municipal / Ward Worker` (`30`, `25–40`).
- **Cost 4:** `Military: Officer` (`40`, `35–45`, Ret `40`; on-duty/task-required only), `Master Artisan` (`40`, `35–50`), `Constabulary` (`40`, `35–50`, Ret `40`; on-duty/task-required only), `Standard Merchant` (`40`, `30–50`), `Municipal / Ward Manager` (`40`, `35–50`), `Academia: Student` (`40`, `35–50`).
- **Cost 5:** `Military: Senior Officer` (`50`, `45–55`, Ret `45`; on-duty/task-required only), `Guildmaster` (`50`, `45–55`), `Constabulary Officer` (`50`, `45–60`, Ret `45`; on-duty/task-required only), `King's Guard` (`50`, `45–60`, Ret `50`; on-duty/task-required only), `Professional Organization` (`50`, `45–60`), `Academia: Instructor` (`50`, `45–60`).
- **Cost 6:** `Military: Commander` (`60`, `55–65`, Ret `50`; on-duty/task-required only), `King's Guard Officer` (`60`, `55–70`, Ret `55`; on-duty/task-required only), `Merchant House Factor` (`60`, `55–70`), `Crown Servant` (`60`, `50–65`), `Academia: Administrator` (`60`, `55–65`), `Academia: Researcher` (`60`, `55–70`), `Lesser Noble` (`60`, `55–65`; no Sword Rights), `Noble House Specialist (Junior)` (`60`, `55–85`).
- **Cost 7:** `Standard Noble` (`70`, `65–80`; Sword Rights), `Noble House Specialist (Established)` (`70`, `55–85`).
- **Cost 8:** `Noble House Specialist (Premier)` (`80`, `55–85`), `Wall Merchant` (`80`, `75–90`; Sword Rights).
- **Cost 9:** `Great House Noble` (`90`, `85–95`; Sword Rights).
- **NPC Only:** `Sovereign Apex` (`96–100`: `96` Royal Ministries, `97` Great House Heads, `98` Royalty backup lines, `99` Royal Family [~40 NPCs], `100` The King).

### Notes

- **Low-Status Playability (`0–30`):**
  - **Status `0`:** Nearly unplayable (non-citizen spared execution; must be a PC's bonded servant, killable at will, executed for any Status-loss crime unless the bond-holder absorbs the penalty).
  - **Status `1–20`:** Hard to play without another PC taking you as a Servant (viewed as untrustworthy and closely watched in polite society even as a PC's servant).
  - **Status `21–30`:** Somewhat more trusted and eligible as either Servant or Retainer, though still faces difficulty in most stories unless another PC sponsors them.
- **Children's Functional Status (`Parent Status - 5`):** Children within each band have a functional Status **5 points lower than their parents** until they earn their own Status. **This functional Status is used only for interactions; for all other purposes (group membership, legal privileges, and resources), treat them as their parents' Status** (even if `Parent Status - 5` numerically falls below the band's starting floor).
- **Strongly Hereditary Status:** Status in the Spire is strongly hereditary, even when it takes time to reach. For instance, the child of a Military Officer still starts as a Recruit, but will rapidly rise in rank to match their parent so long as they do not fail badly; conversely, the child of an Active Duty soldier must be truly exceptional to rise to Officer.
- **Legal Visitors (Foreigners):** Legal, documented visitors are assigned a Status relative to their Status in their own country.
- **Position Within a Status Band & Extreme-Edge Shifts:** Legal rights never change. **Internal Quarters** affect how equal/greater Status sees you (lower Status treats them no differently): **Top 1/4** = most respected/powerful members; **Middle 1/2** = typical member; **Bottom 1/4** = not great, nothing majorly wrong (friction with peers/superiors). **Extreme Edges** apply Spire-wide to **ward visits, party invitations, and arranging meetings** (above & below; clamped **`0–97`**; children's `-5` still applies): **Max (`+5`)** = paragons & most powerful; **Max −1 (`+4`)** = most important internal leaders with class influence; **Min +1 (`-4`)** = in disgrace, recognized Spire-wide as untrustworthy; **Min (`-5`)** = barely considered part of that society, viewed with doubt.

---

## 2. Class Membership, Mobility & Restrictions `[CANON]`

- **How Class Is Held:** Noble/Royal = hereditary (birth, marriage, or explicit Royal Decree—wealth or office alone never grants nobility). Merchant tiers reflect intentional major leaps in scale: **Standard Merchants** (`30–50`) run a single business, **Merchant Houses** (`55–70`) run multiple businesses (possibly across multiple Spires), and **Wall Merchants** (`75–90`) run businesses across multiple Spires and may hold property/holdings outside the Spires. Military, University, and Government depend on active service or employment.
- **Parental Status:** Children within each band hold a functional Status **5 points below their parents** until they earn their own Status—used **only for interactions**; for all other purposes (group membership, privileges, and resources), treat them at their parents' Status. Marriage or formal adoption can confer any Edge-purchased Status.
- **Dual Status & Buying Higher Status:** On active duty, operational rank governs; off duty, the PC chooses which Status to present. Buying higher Status offers two paths: **Disowned/Unknown** (no group obligation, resources from assumed played Status) or **Serving** (resources from purchased Status, bound by both groups' rules). PCs who complete long-term service retire to their chart's Retired Status, unless they bought higher birth Status at creation.
- **Reflected Status:** Full-time retainers = `Employer Status - 20`; domestic household servants = `Employer Status - 30` (floor `Status 16`).
- **Residential Mobility:** Citizens may live in Ward 13 or lower if they afford lease and upkeep; changing residence does not itself change legal class.
- **Starting & Rising Status:** Players spend **0–9 Edge Points** to choose an entry from the **Status Options by Edge Cost** table (`Status 25` = 2 pts; all others = $\lceil \text{Status}/10 \rceil$; `±5` buffer inside standard bands). During play, a PC may rise up to **`+9` Status** (within their current 10-point band) whenever allowed by their current group and supported by the story. Crossing each full **10-point Status threshold** costs **1 Standard Royal Decree** from **`10` to `50`**, and **1 Greater Royal Decree** at **`60` and above** (multi-step jumps absorb future Decrees in escrow until paid). This Decree cost covers Status only and **does not include the cost or requirements of joining a new group**. Players who bought higher dormant Status at creation control when and how to reclaim it. Rising is admired; falling is scorned.
- **Two Forms of the Fall (Swift & Public):** (1) **Social Censure** (crime or severe taboo → disavowal & stripped titles), or (2) **Unpaid Bills & Complete Abandonment** (circle refuses to float debts → forced liquidation & move to a lower ward). Fallen Nobles may drop into Merchant class (noble title ends) and usually relocate to another Spire.
- **Focused + Open Influence Networks:** **Noble**, **Merchant**, and **Grey Marketeer** use the **Focused + Open** `Understanding` split (`5→10` class-aligned Focused slots + `CHA + 1/2` Open slots; see `Rules/02_SkillsAndFeats/Skills.md`).
- **Ward Access & Escort:** Anyone accompanied by a companion meeting a ward's entry status (or holding a formal summons) enters freely if group tolls/fees are covered.

---

## 3. Social Culture, `Understanding` vs. `Obligation` & Grey Market `[CANON]`

- **Prejudice Is Civilizational, Not Biological:** Spire citizens despise savage frontier raiders regardless of ancestry; citizens born in the Spire or serving in a guild/military are judged by rank and standing.
- **Victorian Sexism vs. Exceptionalism (Cancellation Rule):** Strong gender norms exist in-world, but Victorian exceptionalism grants equal respect to anyone excelling against norms—**mechanically these always cancel out** so players play any gender/class freely.
- **`Understanding` vs. `Obligation`:**
  - *`Understanding` (Intel & Access):* Knows what groups do (legal/illegal), who members are, and how to approach safely. Status opens doors; getting sensitive intel still needs `Understanding` or leverage. Pushing boundaries for a d20 roll triggers an **Inquisitive Ripple** (Storyteller always warns players first).
  - *`Obligation` (Compelled Behavior, No Roll):* Recognized debts (`Tier 1 Trivial` to `Tier 5 Life Debt`). Targets comply even if they resent you, because defaulting inflicts catastrophic Social Standing loss. Max-tier call discharges it; 1 tier below steps down by 1; 2+ tiers below is reusable ~1/week.
  - **`[Politician]` NPC Tag (`CreatureCodex/02_NPCs.md`):** Applicable to any NPC (standalone or with `[Civilized]`/`[Protected]`): (1) must be **one of the 4 highest-Status individuals** in their area, (2) **owes 3 Obligations** to the person they report to, and (3) **is owed at least 4 Obligations** from people in their community.
- **Grey Market Canon:** Sells legal goods illegally; capped at **80%** (one-off) and **90%** (bulk) of retail to avoid guild retaliation.

---

## 4. Currency, "Unit" Pricing & Visual Signaling `[CANON]`

**Industrial Hard-Alloy Currency** (high-temp pressed, brittle under heavy impact; distinct alloy per tier):

| Coin | Abbr. | Value (PF2e Equiv.) | Alloy & Typical Ward Usage |
| --- | --- | --- | --- |
| **Pin** | `P` | `0.1 cp` (`1/10 Sl`) | Unofficial scrip; slum/Warrens small change (>200 P draws attention; street vendors may hold ~200 P). Never accepted by standard merchants. |
| **Sliver** | `Sl` | `1 cp` | Dark-slate gunmetal. Slum standard; Worker-ward small change; Noble tips for children. |
| **Worker** | `W` | `1 sp` (`10 Sl`) | Dark iron. Worker Wards (7–9) meals & daily wages. Refused as change by Wall Merchants/Greater Nobles. |
| **Labor** | `L` | `1 gp` (`10 W`) | Bronze-sheen alloy. Skilled wages, clean lodging; Military/Ward 13 common change (>3 L suspect in slums). |
| **Nobel** | `N` | `10 gp` (`1 pp`) | Silvery-blue alloy. Standard price unit in Ward 13, Military Ward, University. |
| **Royal** | `Roy` | `100 gp` | Regal electrum. Merchant Ward standard unit; civic/military transfers. |
| **Prince** | `Pr` | `1,000 gp` | Brass-gold alloy. Wall Merchants, Greater Nobles, wholesale cargo, airship berths. |
| **Sovereign** | `Sov` | `10,000 gp` | Midnight-violet alloy (King's crest). Great Houses, estates, royal shipyards. |

- **The "Unit" Pricing Standard:** Base mundane items (weapons, armor, tools, meals) are priced in **"Units"** = **1 coin of the local ward's dominant denomination**. Mechanics are identical (`1d4` knife is always `1d4`), while finish/materials visibly scale from slum cast iron to gilded noble masterwork.
- **Three Ward Shop Tiers:**
  1. **Struggling (`5×` next coin down):** Functional but plain—broadcasts financial strain.
  2. **Ward Standard (`1×` Unit):** Respectable ward baseline.
  3. **Flaunting (`10×` Unit / `1` Unit up):** Signals top-tier ward wealth or impending upward mobility.
- **Legal Freedom vs. Social Backlash & Fraud:** Wearing any quality is **legal**, and adjacent strata naturally overlap. However, pretending above station draws peer mockery and upper-class scorn; **shops selling counterfeit guild hallmarks, fake crests, or deceptive imitation regalia are swiftly shut down by Constables/King's Guard**.
- **The Asymmetric Mobility Trap:** Rising requires compounding tolls, higher ward rents, higher daily food costs, and an entire wardrobe/gear upgrade to avoid looking like a pauper/pretender. Falling takes only one missed rent cycle or lost sponsor, instantly broadcasting diminished status.

---

## 5. Unified Resource Access (`Item / Quality` & `Share`) Summary `[CANON]`

*Full tables & rules in [Rules/03_CoreSystems/ResourcesAndWealth.md](../../Rules/03_CoreSystems/ResourcesAndWealth.md). By explicit design, **players never micromanage leases, square footage, or macro business spreadsheets**.*

- **No Personal Ownership (Group Stewardship):** True personal ownership is not a thing—possessions are **resources your sponsoring group has granted you access to use**. Your baseline resource access is set by **Social Class** and **Character Class / Level**. **Writs** represent your group granting additional resources beyond that baseline; your group can **add to, subtract from, or completely revoke any of these resources** (base or Writ-granted) whenever they feel justified to do so.
- **Automatic Lifestyle & Recognition:** Housing, meals, clothes, ward tolls, legal `1d4` knife, and Fair Steel `1d6` dueling blade (with Sword Rights) are free/automatic; home-ward expenses run on recognition (or house-reimbursed coin outside home wards). **Livery, Badges & Signet Rings** (`Status > 60` personal signets; false status = shame/fines/prison/execution) never take gear slots.
- **Unified `Item / Quality` + `Share` Model (Starting Social + Core Class):**
  1. **Starting Social (By 5s, `Status 0–90`, `Edge Cost 0–9`):** Sets starting **`Share`** (`2–200 gp/mo`, scaling **per Status point** by `+4 W` to `+5 gp / pt` so every Status change is tangible), base **`Quality`** (`0` at `0–15`, `1` at `20–35`, `2` at `40–55`, `3(2)` at `60–75`, `4(3)` at `80–90`; Servants/Retainers take the `()` value), starting **`Consumables`** (`0` at `0–10`, `1` at `15–30`, `2` at `35–60`, `3` at `65–80`, `4` at `85–90`), **`Retainers`** (`1` at `60–65`, `2` at `70–80`, `3` at `85–90`), and **named mechanical `Servants`** (`1` at `55–65`, `2` at `70–75`, `3` at `80–85`, `4` at `90`). Round down to the nearest 5 for in-play Status between 5s. **Unsponsored Low-Status Swapping (`Status 0–25`):** Unsponsored Status `0` has no armory swapping (scavenge/patron only), Status `5–10` swaps `Q1` mundane only, Status `15–25` swaps `Q1–Q2` in home ward (`Status 30+`, any PC Servant/Retainer, or Military Recruits assigned with higher-rank military members swap normally).
  2. **Core Class Row (`Lv 1–10`):** Adds **`Share`**, **`Item / +Quality`** (`1–10` / `1–10`, min `1`, cap `10`) across **Base Defence** (`1` item only: Armor *or* Shield *or* Reactive Defense), **Offence**, **Other**, and **Class `Other`** (Soldier 2nd weapon; Rifleman/Marksman ranged slot), plus **`Consumables`** (`X` auto-restocked items of Lv `≤ Y`). **`Item` (`1–10`)** unlocks enhancements (`+1`, `+1 Striking`, `+1 Armor`, `+1 Resilient`, `+2 Striking`) on **any** gear whose base Quality you meet; **`Quality` (`1–10`)** gates **equipment type** (`Q1–2` peasant levy arms/bows/leather → `Q3–5` mail/splint/breastplate & crossbows → `Q6+` half/full plate & Neither guns).
  3. **`Share` Firewall & Expedition Rules:** Pure discretionary prestige/bribe/travel cash—never pays for `Consumables`. Inside the Spire, **any `List` items bought with `Share` are immediately turned in to the house** (not kept personally unless granted via slots/Writ). Weapon/armor **enhancements** cost **`×3`** baseline (basic gear/food stay low). On expeditions, PCs may only spend **over `2 × Share`** on items if **replacing damaged/destroyed items** (if no high-status PC is present, the Storyteller assigns an NPC leader whose limit governs purchases; all expedition gear/coin returns to the group).
- **Group Writs, Decrees, Honors, Positions & Punishments:**
  - **Group Writ (Internal Grant):** Grants `+2 Item` (max `10`), `+3 Quality` (max `10`), or `+1` permanent slot. Addable, subtractable, or revocable by your group at will.
  - **Decree (External Group Grant):** Any resource granted by an **external group**, revocable at any time by the grantor when justified. **Hierarchy & Diplomacy:** If the granting group is **higher status**, your group cannot remove it without permission (though your group can **appeal** to the higher-status group to justify removal); if your group is **higher status**, your group can remove it at will or hold it in abatement for any amount of time. Removing or blocking a Decree can create political friction between the two groups.
  - **Royal Decree (*"In the King's Name"*):** Apex Crown Decree; grants Item `11–12` relics or slot-free `Q10` items, outranking all House/Guild/Faction authority.
  - **3 Tiers:** *Lesser* (1 item, no replacement if lost), *Standard* (level-appropriate catalog gear, auto-replaced), *Greater* (unique/overpowered item with explicit `gp` cap; if lost, converts to Standard Writ/Decree up to that `gp` value).
  - **Honors, Positions & Punishments:** Directly add to or penalize any `Share` / `Item / Quality` / `Consumables` / slot value (capped at `Item 10`/`Quality 10` without Royal Decree; min `1/1`, `0 gp` `Share`).
- **Retainers & Servants (`Rules/05_MountsAndRetainers/retainers.md`):** Zero cost/untracked. **Unified Level & Open Chassis (PWL):** All Retainers and Servants are Level `max(1, PC Level - 2)`, **built and played by the Storyteller** (never player-generated). Retainer slots freely choose `[Tough]` (combat/field, `1/2` PWL prof, `3 + CON` HP/lv, base gear) or `[Civilized]` specialist (`+2` HP/lv, full PWL trade prof); Servant slots use unarmed `[Civilized]` NPC classes. **Pre-Story, Trade-Out & Active Field Cap:** Non-PC-boost assignments lock **before a story starts** (1-week trade-out); at most **`1` active NPC Retainer (Status ≤ 65) or `2` (Status 70+)** accompany a PC into combat/expeditions. Social Status grants `1–4` named mechanical Servants (`55–65: 1`, `70–75: 2`, `80–85: 3`, `90: 4`) and `1–3` Retainers (`60–65: 1`, `70–80: 2`, `85–90: 3`). Influence classes (`Noble`, `Merchant`, `Grey Marketeer`) gain **+1 / +2** bonus Retainers at Lv `1–6 / 7–10` on top of Social Status retainers. **GM-Played & No Damage Soak:** Retainers are loyal to the owning player, **built and played by the GM** (player gives **free voice orders** for the GM to implement), and **never passively soak incoming damage**; 1 retainer slot can employ **1 fellow PC** part-time. **Assigned PCs (Mutual Consent, Upward-Only & Full Gear Autonomy):** PC-granted Retainer/Servant levels **only apply when both players agree, and either player can remove it at any time**; they **never decrease** the PC's Status or equipment—(1) raising effective Status to the role's reflected Status (`-20` Retainer / `-30` Servant, min `16`) if higher than base, and (2) allowing the **assigned PC to control their own gear, enhancements, and consumables** based on their temporary reflected Status (`()` Quality replacement where higher). **Sword Rights:** Entitled peers (`65–95`) should carry **rapiers** almost exclusively (carrying anything else draws notice/judgment); **Retainers** in livery may carry **any normal `1d6` weapon except a rapier — strictly while actively guarding an entitled person**.
