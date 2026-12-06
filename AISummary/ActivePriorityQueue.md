# Active Priority Queue

## 1. NeitherTeck Striking Rune AP Drain vs. Martial Scaling [RESOLVED via E10 Cap]
- **Resolution:** Adopting **Level 10 Vertical Cap + Capstone Mastery (E10)** on branch `NietherTeck10` eliminates Level 13–20 *Major Striking* bloat. Retail gear caps at **Item Level 10** (`+2 Striking`), while **Item Levels 11–12** (`+2 Greater Striking` / Masterwork Exosuits) are rare out-of-store Capstone Relics—and wielding a weapon with a matching Discipline Tag waives the enhancement AP tax (`AISummary/10_Magic.md`).

## 2. Low-Level Trauma Ceiling Floor [RESOLVED]
- **Resolution:** Simplified step sizing and low-level threshold rules in `AISummary/20_Healing.md`:
  - $\text{Total HP} \le 16 \implies \text{Mortal} = 3\text{ HP (1–3)}, \text{Critical} = 3\text{ HP (4–6)}, \text{Regular} = 7 \text{ to Max HP}$. (At 16 HP, 10 regular HP).
  - $\text{Total HP} \ge 17 \implies \text{Step} = \lfloor \text{Total HP} / 4 \rfloor$. (At 17 HP: 4 Mortal, 4 Critical, 9 regular HP).
  - First wound condition trigger starts at **1 point** of wound damage (applied post-combat per adrenaline buffer). Field facility care restores full Regular HP.

## 3. Unified Resource System (`Item / Quality`) — Open Tuning & Build Items
1. **Build Out Equipment Lists `2–10` (`ResourcesAndWealth.md §2.H`):** Populate Lists `2–10` using a hybrid layout (base mundane weapons/armor keep List 1 Quality tiers + the List's enhancement tier, while level-specific hardware—Resist Suits, Powered Rigs, Reactive Defense, Clockwork Mods, apparatuses—maps across `Quality 1–10`) and structure cleanly for printable player shopping/equip handouts (`Tools/`).
2. **Equipment Catalog Pricing Pass (`Rules/04_EquipmentAndTech/EquipmentCatalog.md`):** Adjust permanent gear prices upward beyond normal `Share` cash flow, tag items/tiers cleanly for Lists `1–10`, and document the social-prestige penalty for spending `Share` on combat gear.
3. **Finalize `Consumables` `X` of Level `Y` Representation:** Decide whether the `Consumables` column explicitly displays **`Count / Max Level`** (e.g., `2 / Lv 3`) or keeps a single count and derives `Y` globally (`Other` Item Level or Character Level).
4. **Playtest Watchlist:**
   - **Soldier Shield Access via `Other`:** Observe whether low-Status shield Soldiers (`Other` = `L-2`, `+0→+3`) feel right or if sturdy shields should sit at `Q2–Q3` / Soldier `Other` Quality should scale faster.
   - **Class Hardware vs. `Other` Slot:** Check whether **WarRider** (mount/barding), **Bombardier** (Reaction Manifold), and Technicals (**Chirurgeon**, **Clockwork Engineer**, **Scholar**) keep signature class gear outside slots or need an entry in the final `Other` column.
   - **Rifleman Lv 1 Breakpoint:** Verify whether `Cartridge Pistol` (`Q3` vs `Q4`) and `Service Arc Rifle` (`Q4`) sit at the intended List 1 Quality tiers relative to Rifleman's `+4` starting Quality.
5. **Honors, Positions & Punishments Examples:** Optionally add a short Storyteller reference table of sample Honors, Positions, and Punishments (`+1 Quality`, `±Share`, temporary slot, armory restriction).
