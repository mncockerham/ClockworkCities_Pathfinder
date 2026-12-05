# Improvements — AI Design Brief & Future Work Notes

> **Companion To:** [Improvements.md](./Improvements.md)
> **Status:** Active standalone draft on branch `atatusresorces`.
> **Hard Guardrail:** Do **not** modify existing Status, Character Creation, Equipment Catalog, `ResourcesAndWealth.md`, `edges.md`, or `Classes/Core/` files until explicitly instructed to migrate.

---

## 1. Core Design Intent & Locked Decisions

- **Primary Goals:** Simplify resource tracking into a single **"copy Starting Social row + add Class Level row"** loop while strongly reinforcing **Status > Individual** and **Spire / family / guild geography**.
- **Why `Item / Quality` (`1–10` / `1–10`) Replaced `X.Y`:**
  - Two separate `1–10` integers eliminate decimal-carryover errors (e.g., `0.4 + 4.6` accidentally becoming `5.0`).
  - Maps 1-to-1 onto **10 Equipment Lists (`List 1–10`)** where **Item** selects the list (matching PF2e Item Levels `1–10`) and **Quality** caps how far up that list (`1–10`) the character can draw.
- **Locked Scaling Math:**
  - **Starting Social Base Quality:** `floor(Cost / 2)` (`0` at Cost `0–1`, `1` at `2–3`, `2` at `4–5`, `3` at `6–7`, `4` at `8–9`).
  - **Servants & Retainers `()` Replacement:** On Social Cost `6+` (`Status 60–90`), display `Q(Q-1)` (`3(2)`, `4(3)`). Servants and Retainers serving that patron/house substitute the parenthetical value as their base gear Quality (putting retainers visibly 1 tier below their lord—e.g., Lv 1 Great House Soldier `4+1=5` Full Plate vs. Retainer `3+1=4` Breastplate).
  - **Class `Item` Tracks (`1–10`, min `1`, cap `10`):** Primary = `Level`; Secondary = `max(1, Level - 1)`; Off-Role = `max(1, Level - 2)`.
  - **Class `+Quality` Growth (`+0` to `+6`):** Slowly increases as PCs level (`4 + 6 = 10` exact cap; `min 1` floor), explaining why low-birth PCs upgrade from simpler gear (`Q1` leather & small weapons at Lv 1) into heavier/finer kit over Levels `1–10`, while Noble Soldiers start in Platemail (`Q5`) at Lv 1.
- **Slot Architecture:**
  - **Base Defence (`1` Item Only):** Strictly a single item (Armor **or** Shield **or** Reactive Defense Device). Wanting both Armor + Shield (or Armor + Reactive) requires using the **`Other`** slot (Third-Item rule still bars Shield + Reactive simultaneously).
  - **Final `Other` Column (Playability-Only):** Intentionally blank (`—`) for most classes right now. Populated only where needed for playability:
    - **Soldier:** 2nd, less powerful weapon slot (`L-2`, `+1→+4`) usable for melee or ranged backup.
    - **Clockwork Rifleman & Marksman:** Higher-power, higher-quality dedicated ranged weapon slot (`L`, `+4→+6` / `+3→+6`) so ranged specialists remain viable regardless of birth Status.
- **`Share` vs. `Consumables` Separation:**
  - **`Share` (`gp`/month):** **Pure discretionary cash** to represent social class and prestige. Does **not** pay for `Consumables` slots.
  - **Anti-Gear-Buying Guardrails (Dual):** (1) Future equipment catalog prices will be raised outside ordinary `Share` spending levels so buying permanent gear out of pocket isn't viable, and (2) spending `Share` on combat gear triggers **social consequences** because that allowance exists to project class and prestige, not stockpile arms.
  - **`Consumables`:** Auto-restocked inside the Spire / influence zone, tracked simply as **`X` items of Item Level `Y` or less**.
- **Outside the Spire (Story-Driven Expedition Stipend):**
  - Outside family/guild influence, players cannot swap slot gear. When departing the Spire for extended adventures, the Storyteller plans to issue a **story-driven higher gold allowance** so characters can purchase and replenish supplies outside the Spire economy. Keep this **story-driven** (not a rigid formula table).
- **Rare Rewards & Institutional Modifiers:**
  - **Writs & Royal Decrees** become less common rewards for above-curve items (`+2 Item`, `+3 Quality`, extra slot, or Item `11–12` Relics / slot-free `Q10`).
  - **Group Honors, Positions, and Punishments** can directly modify **any** Class + Social benefit (`Item`, `Quality`, `Share`, `Consumables`, slots, or privileges).

---

## 2. Open Tuning & Build Items (Next Sessions)

1. **Build Out Equipment Lists `2–10` (Designed for Printable Player Handouts):**
   - Keep a single unified reference in `Improvements.md`, but structure Lists `1–10` cleanly so they can later be printed/exported as **player shopping & equip handouts** for fast table play.
   - *Recommended Hybrid Layout:* Base mundane weapons/armor keep their **List 1 Quality tier** + the List's enhancement tier (`+1`, `+1 Striking`, `+1 Armor`, `+1 Resilient`, `+2 Striking`), while each List explicitly places level-specific hardware (Resist Suits, Powered Rigs, Reactive Defense, Clockwork Mods, apparatuses) across `Quality 1–10`.
2. **Finalize Consumables `X` of Level `Y` Representation:**
   - Decide whether the `Consumables` column explicitly displays **`Count / Max Level`** (e.g., `2 / Lv 3`) or keeps a single count and derives `Y` globally (e.g., `Y = Other Item Level` or `Y = Character Level`).
3. **Playtest Watchlist (Leave As-Is Until Tested):**
   - **Soldier Shield Access via `Other`:** Currently Soldier `Other` is `L-2` / `+0→+3`; observe in play whether low-Status shield Soldiers feel right or if sturdy shields should sit at `Q2–Q3` / Soldier `Other` Quality should scale faster.
   - **Class Hardware vs. `Other` Slot:** Check during class merge whether **WarRider** (mount/barding), **Bombardier** (Reaction Manifold), and Technicals (**Chirurgeon**, **Clockwork Engineer**, **Scholar**) keep signature class gear outside slots or need an entry in the final `Other` column.
   - **Rifleman Lv 1 Breakpoint:** Verify whether `Cartridge Pistol` (`Q3` vs `Q4`) and `Service Arc Rifle` (`Q4`) sit at the intended List 1 Quality tiers relative to Rifleman's `+4` starting Quality.
4. **Honors, Positions & Punishments Examples:**
   - Optionally add a short Storyteller reference table of sample Honors, Positions, and Punishments with typical modifiers (`+1 Quality`, `±Share`, temporary slot, armory restriction).

---

## 3. Future Migration Plan (When Ready to Replace Existing Rules)

Do not execute until the standalone draft is validated:

1. **Core Class Merge (`Classes/Core/*.md`):** Decide whether resource progression merges into each class's main level table (**1 combined table**) or stays a dedicated companion table (**2 tables** per class).
2. **Equipment Catalog Pricing Pass (`Rules/04_EquipmentAndTech/EquipmentCatalog.md`):** Adjust permanent gear prices upward beyond normal `Share` cash flow, tag items/tiers cleanly for Lists `1–10`, and document the social-prestige penalty for spending `Share` on combat gear.
3. **Retire Old 4-Category Wealth Rules:** Update `Rules/03_CoreSystems/ResourcesAndWealth.md`, `Rules/_drafts/edges.md`, `Rules/01_CharacterCreation/createacharacter.md`, `AISummary/00_RulesFoundation.md`, and `AISummary/World/06_SocialStatus.md` to point to the unified `Item / Quality` system (replacing Equipment Budget `gp` caps and cube-root Monthly Spending).
4. **Printable Handouts & Book Pipeline (`Tools/`):** Add a printable player handout builder for the 10 Equipment Lists (shopping/equip sheets) and update `Tools/build_printable_books.py` once merged into active rules.
