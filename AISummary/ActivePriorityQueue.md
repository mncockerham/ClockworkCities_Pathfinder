# Active Priority Queue

## 1. NeitherTeck Striking Rune AP Drain vs. Martial Scaling [RESOLVED via E10 Cap]
- **Resolution:** Adopting **Level 10 Vertical Cap + Capstone Mastery (E10)** on branch `NietherTeck10` eliminates Level 13–20 *Major Striking* bloat. Retail gear caps at **Item Level 10** (`+2 Striking`), while **Item Levels 11–12** (`+2 Greater Striking` / Masterwork Exosuits) are rare out-of-store Capstone Relics—and wielding a weapon with a matching Discipline Tag waives the enhancement AP tax (`AISummary/10_Magic.md`).

## 2. Low-Level Trauma Ceiling Floor [RESOLVED]
- **Resolution:** Simplified step sizing and low-level threshold rules in `AISummary/20_Healing.md`:
  - $\text{Total HP} \le 16 \implies \text{Mortal} = 3\text{ HP (1–3)}, \text{Critical} = 3\text{ HP (4–6)}, \text{Regular} = 7 \text{ to Max HP}$. (At 16 HP, 10 regular HP).
  - $\text{Total HP} \ge 17 \implies \text{Step} = \lfloor \text{Total HP} / 4 \rfloor$. (At 17 HP: 4 Mortal, 4 Critical, 9 regular HP).
  - First wound condition trigger starts at **1 point** of wound damage (applied post-combat per adrenaline buffer). Field facility care restores full Regular HP.

## 3. Unified Resource System (`Item / Quality`) — Open Tuning & Build Items
1. **Equipment Lists `1–10` (`Rules/04_EquipmentAndTech/EquipmentLists/`):** Built as level-specific player handouts (`ItemList_01.md`–`ItemList_10.md`) organized by Offensive, Defensive, Other, and Consumables, sorted by Quality `1 → 10`. Remaining: optional tuning as catalog items expand.
2. **Equipment Catalog Pricing Pass (`Rules/04_EquipmentAndTech/EquipmentCatalog.md`):** **[RESOLVED]** Applied `×3` enhancement pricing across permanent weapons, armor, shields, mods, powered rigs, reactive defense, and protection suits (while keeping mundane gear/food/consumables low), added missing `RangedWeapons.md` and `NeitherTeck` catalog entries, and documented the Spire `Share` turn-in and `2 × Share` expedition rules.
3. **Finalize `Consumables` `X` of Level `Y` Representation:** Decide whether the `Consumables` column explicitly displays **`Count / Max Level`** (e.g., `2 / Lv 3`) or keeps a single count and derives `Y` globally (`Other` Item Level or Character Level).
4. **Playtest Watchlist:**
   - **Soldier Shield Access via `Other`:** Observe whether low-Status shield Soldiers (`Other` = `L-2`, `+0→+3`) feel right or if sturdy shields should sit at `Q2–Q3` / Soldier `Other` Quality should scale faster.
   - **Class Hardware vs. `Other` Slot:** Check whether **WarRider** (mount/barding), **Bombardier** (Reaction Manifold), and Technicals (**Chirurgeon**, **Clockwork Engineer**, **Scholar**) keep signature class gear outside slots or need an entry in the final `Other` column.
   - **Rifleman Lv 1 Breakpoint:** Verify whether `Cartridge Pistol` (`Q3` vs `Q4`) and `Service Arc Rifle` (`Q4`) sit at the intended List 1 Quality tiers relative to Rifleman's `+4` starting Quality.
   - **Scholar `Tactical Briefing` (`10 / 15 / 20 / 25`):** Watch how often a Lv 6–10 Scholar critically succeeds on the static `DC 20/25` tiers (`+2` Strikes + `1d6/1d8` damage) and whether unique Neither threats ever need a `DC 30` tier.
   - **Consumables Overload Turns (`2/turn` Tech, `3/turn` Influence):** Watch how `Template 3` *Smoke-Fan* / *Sulfur Fume* and `1–6` round durations feel alongside Bombardier's `6–10` round sustained zones.
5. **Honors, Positions & Punishments Examples:** Optionally add a short Storyteller reference table of sample Honors, Positions, and Punishments (`+1 Quality`, `±Share`, temporary slot, armory restriction).
