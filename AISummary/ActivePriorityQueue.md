# Active Priority Queue

## 1. NeitherTeck Striking Rune AP Drain vs. Martial Scaling [RESOLVED via E10 Cap]
- **Resolution:** Adopting **Level 10 Vertical Cap + Capstone Mastery (E10)** on branch `NietherTeck10` eliminates Level 13–20 *Major Striking* bloat. Retail gear caps at **Item Level 10** (`+2 Striking`), while **Item Levels 11–12** (`+2 Greater Striking` / Masterwork Exosuits) are rare out-of-store Capstone Relics—and wielding a weapon with a matching Discipline Tag waives the enhancement AP tax (`AISummary/10_Magic.md`).

## 2. Low-Level Trauma Ceiling Floor [RESOLVED]
- **Resolution:** Simplified step sizing and low-level threshold rules in `AISummary/20_Healing.md`:
  - $\text{Total HP} \le 16 \implies \text{Mortal} = 3\text{ HP (1–3)}, \text{Critical} = 3\text{ HP (4–6)}, \text{Regular} = 7 \text{ to Max HP}$. (At 16 HP, 10 regular HP).
  - $\text{Total HP} \ge 17 \implies \text{Step} = \lfloor \text{Total HP} / 4 \rfloor$. (At 17 HP: 4 Mortal, 4 Critical, 9 regular HP).
  - First wound condition trigger starts at **1 point** of wound damage (applied post-combat per adrenaline buffer). Field facility care restores full Regular HP.
