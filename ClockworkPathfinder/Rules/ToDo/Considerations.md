# Rules Design Considerations

- **Status:** Open Design Notes & Trade-Off Reviews (not active rules)
- **Location:** `Rules/Considerations.md`
- **Purpose:** Track proposed rule options, their mechanical and setting impacts, and alternative designs before committing them to canon.

---

## 1. Balanced vs. Heritage Starting Stats (0-Point Edge Proposal)

### Proposal
Add two mutually exclusive **0-Point Edges** during character creation (Step 2) that players choose between:
1. **Balanced (`0 pts`):** Standard starting attributes of **`10 (+0)`** across all six attributes.
2. **Heritage / Racial Stats (`0 pts`):** A heritage table granting **`12 (+1)` to 2 attributes** and **`8 (-1)` to 3 attributes** (net `-1` before boosts), with the standard Level 1 cap of **`18 (+4)`** to any attribute.

---

### Mechanical & Setting Impact Analysis

1. **The Hidden Power Spike — Double `+4` at Level 1:**
   - **Under Balanced (`+0` all):** Characters receive `9` total boosts (`2` Ancestry + `2` Background + `1` Class Key + `4` Free). Because only the Class Key Attribute can draw from all four sources, the maximum Level 1 spread is **`+4, +3, +1, +1, +0, +0`**.
   - **Under Heritage / Racial Stats (`+1, +1, 0, -1, -1, -1`):** Although the net modifier sum is `1` lower (`+8` vs. `+9`), stacking two `+1` bonuses on top of normal creation boosts lets a character put `3` boosts on their Primary (`+1 + 3 = +4`) and `3` boosts on their Secondary (`+1 + 3 = +4`), with `3` boosts still left over — producing **`+4, +4, +2, +0, -1, -1`** at Level 1.
   - In PF2e's tight math (and Clockwork Cities' `floor(HP/4)` Wound Step scaling tied to CON), starting with **two `+4` attributes at Level 1** is a Level-5-tier combat spike for **0 Edge Points**.

2. **Undercuts the Existing 4-Point `Physical Attribute Boost` Edge:**
   - In `Rules/02_SkillsAndFeats/feats.md` (§3), **Physical Attribute Boost** (`+1` to STR, DEX, or CON) costs **4 Edge Points**.
   - A **0-Point Edge** granting **`+1` to two stats** in exchange for `-1` in three dump stats is a steep bargain for combat builds (e.g., an Orc Soldier gladly dumps INT/CHA to `-1` to start at `+4 STR / +4 CON` for free) and makes the 4-point Edge hard to justify.

3. **Min-Max vs. Flavor Split & Class Stereotyping:**
   - **Optimizers win big:** Any build whose class naturally ignores the three `-1` attributes gets a major free upgrade.
   - **Flavor / cross-archetype builds get punished:** Three `-1` penalties in PF2e's `±10` crit math are harsh whenever any penalty lands on **CON** (HP & Wound Step), **DEX** (AC & Reflex), or **WIS** (Initiative & Will).
   - **Setting alignment:** Heavy fixed stat spreads strongly push players toward rigid fantasy stereotypes (Orc = martial only, High Elf = scholar/rifleman only), pulling against canon in `Rules/01_CharacterCreation/AncestriesAndHeritages.md` that all six heritages are one continuous human species.

---

### Cleaner Alternatives to Consider

1. **PF2e Standard Alternate Ancestry Boost (`0 pts`, replaces the 2 free Ancestry boosts):**
   - **Balanced:** `2` Free Ancestry boosts *(current default)*.
   - **Heritage Stats:** `+1` to `2` fixed heritage stats, `+1` Free boost, and `-1` to `1` fixed heritage flaw *(replaces the 2 free Ancestry boosts; net `+2` just like Balanced)*.
   - *Result:* No double-`+4` exploit, no conflict with the 4-point Attribute Edge, and preserves clear biological differences across heritages.
2. **Keep `+1/+1 / -1/-1/-1` With One Guardrail:**
   - Add the rule **"Only your Class Key Attribute may start at `+4`; all other attributes cap at `+3` at Level 1,"** *or* have the Heritage Stats table **replace** the 2 free Ancestry boosts rather than stack on top of them.
