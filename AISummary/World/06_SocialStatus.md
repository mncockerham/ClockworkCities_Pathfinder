# 06 — Social Status, Wealth, Currency & Commerce (AI Reference)

> **Scope:** Load when writing character creation, social interactions, NPC class reactions, guild/house politics, shopping, bribes, or wealth/writ rewards.
> **Authoritative Full Docs:** [World/03_SocialClasses.md](../../World/03_SocialClasses.md) (narrative ladder), [Rules/03_CoreSystems/SocialClassAndCorruptionRules.md](../../Rules/03_CoreSystems/SocialClassAndCorruptionRules.md) (status upkeep), [Rules/03_CoreSystems/ResourcesAndWealth.md](../../Rules/03_CoreSystems/ResourcesAndWealth.md) (4-category resource model).
> **Storyteller Latitude:** Currency norms, tolls, and social-response cutoffs are setting guidelines to adapt to the story, not rigid tax codes.

---

## 1. The Canonical 0–100 Overlapping Social Scale `[CANON]`

Status = wealth = backing. You must spend at your station or fall; group/house backing matters far more than personal coin.

| Social Class | Start | End | Other |
| --- | :---: | :---: | --- |
| **Non-Citizens / Inner Warrens/Bonded** | `≤ 0` | `0` | No vote; see Low-Status Playability below |
| **Penal & Indentured Restraint** | `1` | `10` | `1` Lifetime, `2` Long-Term, `3` Short-Term ≤1 yr, `4` , `5` Common Indentured, `6–10` Contractual Indentured Servants in respected workshops/households |
| **Unskilled Physical  Day Labor** | `5` | `15` | |
| **Trusted Laborers** | `11` | `25` | |
| **Freemen / Freewomen** | `15` | `30` | |
| **Apprentices & Military Recruits** | `20` | `30` | |
| **Active Duty** | `25` | `35` | `30 Retired` |
| **Officers** | `35` | `45` | `40 Retired` |
| **Comanders** | `55` | `65` | `50 Retired` |
| **Guild Craftsmen** | `25` | `40` | |
| **Constabulary** | `40` | `50` | `Retiered 40` |
| **Consta Officers** | `50` | `60` | `Retiered 45` |
| **Standard Merchants** | `30` | `45` | |
| **Professional Organizations** | `45` | `60` | |
| **Crown Servants** | `50` | `65` | |
| **Academia & Students** | `40` | `50` | |
| **Academia & Instructors** | `55` | `60` | |
| **Academia & Administrators** | `60` | `65` | |
| **Academia & Resarchers** | `60` | `70` | |
| **Lesser Nobility** | `55` | `65` | |
| **Noble House Specialists** | `55` | `85` | |
| **Standard Nobility** | `65` | `80` | Sword Right |
| **Wall Merchants** | `80` | `90` | Sword Right |
| **Great House Nobles** | `85` | `95` | Sword Right |
| **Sovereign Apex** | `96` | `100` | NPC; `96` Royal Ministries, `97` Great House Heads, `98` Royalty backup lines, `99` Royal Family (~40 NPCs), `100` The King |

### Notes

- **Character Creation Budget:** **12 Edge Points** (`Rules/_drafts/edges.md`); starting class costs $\lceil \text{Min Status}/10 \rceil$ (Freemen fixed at `5`; `+1` Sword Rights surcharge for Standard Nobles, Wall Merchants, Great Houses).
- **Non-Linear Overlap & Institutional Gap:** Neighboring classes overlap by 10–15 points (e.g., top Unskilled Labor `18` > bottom Freeman `16`; top Lesser Noble `68` overlaps Standard Noble `65`), but **legal privileges (votes, Sword Rights) stay strictly bound to legal title/class**, never raw score alone. The **10-Point Institutional Gap (`71–79`)** strictly separates Standard Merchants (cap `70`) from Wall Merchants (floor `80`).
- **Low-Status Playability (`0–30`):**
  - **Status `0`:** Nearly unplayable (non-citizen spared execution; must be a PC's bonded servant, killable at will, executed for any Status-loss crime unless the bond-holder absorbs the penalty).
  - **Status `1–20`:** Hard to play without another PC taking you as a Servant (viewed as untrustworthy and closely watched in polite society even as a PC's servant).
  - **Status `21–30`:** Somewhat more trusted and eligible as either Servant or Retainer, though still faces difficulty in most stories unless another PC sponsors them.
- **Narrative Hierarchy & Vote Weight:**
  Inner Warrens Nameless (0 vote) → Serfs & Debtors (0; <5% freed, 95% via 10 yrs military) → Foreigners → Freeman/woman (`1/10` vote; incl. enlisted & constables) → Guild man/woman (`½` vote; junior officers, students) → Merchant/Educated (`1` vote; BA or 3+ servants, mid officers, active King's Guard; lowest tier nobles socialize with) → Lesser Nobles (`1` vote; single city) → Guild Masters / College ranks / Privy Council / Major Merchants / Top Military (high deference, not lineage Noble) → Middle Nobility (noble quarter estate) → Upper Nobility (multi-city) → **25 Great Houses** (5–6+ cities) → Royal Family → King.

---

## 2. Class Membership, Mobility & Restrictions `[CANON]`

- **How Class Is Held:** Noble/Royal = hereditary (birth, marriage, or explicit Royal Decree—wealth or office alone never grants nobility). Base Merchant = owning significant commercial assets (inn, warehouse, skyship—not a tiny stall or artisan craft shop). Wall Merchants = usually dynastic robber barons (fleets, multiple warhorses, Crown leases); rarely a qualifying house replaces a failing one. Military/University/Government depend on active service or enrollment/instruction.
- **Parental Status & Leadership Caveat:** Children normally start at their parents' exact rank; if a parent holds an executive leadership post (Grand Guildmaster, House Patriarch, Commandant), the PC starts **just below** them. Marriage or formal adoption can confer any Edge-purchased status.
- **Dual Status & Buying Higher Status:** On active duty, operational rank governs (a Duke's son enlisted as a private = Status `28` on duty); off duty, the PC chooses which status to present. Buying higher Status offers two paths: **Disowned/Unknown** (no group obligation, resources from assumed played Status) or **Serving** (resources from purchased Status, bound by both groups' rules). PCs who retire/discharge drop to retired Status (`½` active), unless they bought higher birth Status at creation.
- **Reflected Status:** Full-time retainers = `Employer Status - 20`; domestic household servants = `Employer Status - 30` (floor `Status 16`).
- **Residential Mobility:** Citizens may live in Ward 13 or lower if they afford lease and upkeep; changing residence does not itself change legal class.
- **Reclaiming Dormant Status vs. Rising in Class:** Players may buy higher Edge status than currently used and control when/how to reclaim it. Permanently **rising into an unearned higher class** requires concrete story justification **plus** paying every crossed tier's warrant cost (`1 Standard Group Writ`/step up to ~35; `1 Standard Royal Decree`/step into University `45+` / Lesser Noble `55+` / Standard Noble `65+`; `1 Greater Royal Decree` into Wall Merchant `80+` / Great House `85+`), with multi-tier jumps absorbing future rewards in escrow. Rising is admired; falling is scorned as moral/family failure.
- **Two Forms of the Fall (Swift & Public):** (1) **Social Censure** (crime or severe taboo → disavowal & stripped titles), or (2) **Unpaid Bills & Complete Abandonment** (circle refuses to float debts → forced liquidation & move to a lower ward). Fallen Nobles may drop into Merchant class (noble title ceases to exist) and usually relocate to another Spire.
- **Mandatory Class Restrictions (Noble & Merchant Only):** Out of all 15 Core Classes, **only Noble and Merchant have Status floors**:
  - *Noble:* `< Status 55` loses 75% of high-society contacts (player keeps 25%); `< Status 65` revokes Sword Rights.
  - *Merchant:* `< Status 30` loses 75% of commercial contacts/credit; Wall Merchant `< Status 80` revokes Sword Rights & armed retainers.
- **70/30 Influence Class Rule:** **Noble** (High Society, Councils, University), **Merchant** (Commerce, Guilds, Banking, Freight), and **Grey Marketeer** (Warrens, Underworld, Smuggling, Fences) devote ~70% of networks to their primary sphere and ~30% cross-sphere.
- **Ward Access & Escort:** Anyone accompanied by a companion meeting a ward's entry status (or holding a formal summons) enters freely if group tolls/fees are covered.

---

## 3. Social Culture, `Understanding` vs. `Obligation` & Grey Market `[CANON]`

- **Prejudice Is Civilizational, Not Biological:** Spire citizens despise savage frontier raiders regardless of ancestry; an Orc born in the Spire or wearing a guild/military uniform is accepted by rank and standing.
- **Victorian Sexism vs. Exceptionalism (Cancellation Rule):** Strong gender norms exist in-world (e.g., constables 95% male), but Victorian exceptionalism grants equal respect to anyone excelling against norms—**mechanically these always cancel out** so players play any gender/class freely.
- **`Understanding` vs. `Obligation`:**
  - *`Understanding` (Intel & Access):* Knows what groups do (legal/illegal), who members are, and how to approach safely. Status opens doors; getting sensitive intel still needs `Understanding` or leverage. Pushing boundaries for a d20 roll triggers an **Inquisitive Ripple** (Storyteller always warns players first).
  - *`Obligation` (Compelled Behavior, No Roll):* Recognized debts (`Tier 1 Trivial` to `Tier 5 Life Debt`). Targets comply even if they resent you, because defaulting inflicts catastrophic Social Standing loss. Max-tier call discharges it; 1 tier below steps down by 1; 2+ tiers below is reusable ~1/week.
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
  1. **Starting Social (`Cost 0–9`, `Status 0–90`):** Sets starting **`Share`** (`2–200 gp/mo`), base **`Quality`** (`floor(Cost / 2)` = `0–4`; Cost `6+` uses `Q(Q-1)` where Servants/Retainers take the `()` value), starting **`Consumables`** (`0–4`), and **`Retainers / Servants`** (`0/0` at Cost `0–5`; `1/2` at `60`, `2/4` at `70`, `3/6` at `80`, `4/8` at `90`).
  2. **Core Class Row (`Lv 1–10`):** Adds **`Share`**, **`Item / +Quality`** (`1–10` / `1–10`, min `1`, cap `10`; `Item` selects *Equipment List 1–10*, `Quality` caps tier access) across **Base Defence** (`1` item only: Armor *or* Shield *or* Reactive Defense), **Offence**, **Other**, and **Class `Other`** (Soldier 2nd weapon; Rifleman/Marksman ranged slot), plus **`Consumables`** (`X` auto-restocked items of Lv `≤ Y`).
  3. **`Share` Firewall & Expedition Rules:** Pure discretionary prestige/bribe/travel cash—never pays for `Consumables`. Inside the Spire, **any `List` items bought with `Share` are immediately turned in to the house** (not kept personally unless granted via slots/Writ). Weapon/armor **enhancements** cost **`×3`** baseline (basic gear/food stay low). On expeditions, PCs may only spend **over `2 × Share`** on items if **replacing damaged/destroyed items** (if no high-status PC is present, the Storyteller assigns an NPC leader whose limit governs purchases; all expedition gear/coin returns to the group).
- **Group Writs, Decrees, Honors, Positions & Punishments:**
  - **Group Writ (Internal Grant):** Grants `+2 Item` (max `10`), `+3 Quality` (max `10`), or `+1` permanent slot. Addable, subtractable, or revocable by your group at will.
  - **Decree (External Group Grant):** Any resource granted by an **external group**, revocable at any time by the grantor when justified. **Hierarchy & Diplomacy:** If the granting group is **higher status**, your group cannot remove it without permission (though your group can **appeal** to the higher-status group to justify removal); if your group is **higher status**, your group can remove it at will or hold it in abatement for any amount of time. Removing or blocking a Decree can create political friction between the two groups.
  - **Royal Decree (*"In the King's Name"*):** Apex Crown Decree; grants Item `11–12` relics or slot-free `Q10` items, outranking all House/Guild/Faction authority.
  - **3 Tiers:** *Lesser* (1 item, no replacement if lost), *Standard* (level-appropriate catalog gear, auto-replaced), *Greater* (unique/overpowered item with explicit `gp` cap; if lost, converts to Standard Writ/Decree up to that `gp` value).
  - **Honors, Positions & Punishments:** Directly add to or penalize any `Share` / `Item / Quality` / `Consumables` / slot value (capped at `Item 10`/`Quality 10` without Royal Decree; min `1/1`, `0 gp` `Share`).
- **Retainers & Servants (`Rules/05_MountsAndRetainers/retainers.md`):** Zero cost/untracked. **Levels & HP:** Core-Class Retainers = $\lceil \text{PC Level} / 3 \rceil$ (min `1`); NPC-Class Retainers = $\max(1, \text{PC Level} - 2)$; Servants = $\lceil \text{PC Level} / 2 \rceil$; all **Servants and NPC-Class Retainers** use **`[Civilized]` HP generation**. **Pre-Story & Trade-Out:** Retainers/Servants not assigned as a PC boost must be assigned **before a story starts** and take **1 week** to trade out when unavailable. Social Status `60–90` grants `1–4` Retainers and `2–8` Servants, assignable to any PC or defined by the player for their role (**NPC-only class limit:** NPC Servants use NPC classes and NPC Retainers can be any class; PCs of any class may fill Servant or Retainer slots, allowing e.g. Status `60` to grant improved rights to **3 PCs**, with the major restriction that **only 1 [the Retainer] can be armed**). Influence classes (`Noble`, `Merchant`, `Grey Marketeer`) gain **+1 / +2 / +3** bonus Retainers at Lv `1 / 5 / 10`. **GM-Played & No Damage Soak:** Retainers are loyal to the owning player, **played by the GM** (player gives **free voice orders** for the GM to implement), and **never passively soak incoming damage**; 1 slot can employ 2 fellow PCs part-time. **Assigned PCs (Mutual Consent, Upward-Only):** PC-granted Retainer/Servant levels **only apply when both players agree, and either player can remove it at any time**; they **never decrease** the PC's Status or equipment—(1) raising effective Status to the role's reflected Status (`-20` Retainer / `-30` Servant, min `16`) if higher than base, and (2) granting better Retainer/Servant-tier equipment (`()` replacement) as approved by the granting PC. **Sword Rights:** Entitled peers (`65–95`) should carry **rapiers** almost exclusively (carrying anything else draws notice/judgment); **Retainers** in livery may carry **any normal `1d6` weapon except a rapier**.
