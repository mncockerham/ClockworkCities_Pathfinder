# Clockwork Cities Pathfinder — Changelog & Print Release Log

> **Purpose:** Human-readable milestone and printable-release history. Check this file after a break to see what changed since the last time you printed or shared the books.

---

## 2026-12-02 (Branch `NietherTeck10`) — Option 3: Level 10 Vertical Cap + Capstone Mastery (E10)

### Core System & Progression (`Rules/` & `AISummary/`)
- Codified **Level 10 Vertical Cap + Capstone Mastery** in `Rules/01_CharacterCreation/createacharacter.md` (Step 9) and `AISummary/00_RulesFoundation.md`: vertical levels lock at **Level 10**, while post-10 play awards horizontal **Capstone Mastery Milestones** (Capstone Feats including up to 2 approved Lv 12–14 grounded feats, Institutional & Social Mastery, Masterwork/Relic Calibration, or one-time Veteran Defensive Polish).
- Compressed **Social Advancement (`Understanding`)** tracks from `13 / 10 / 6 / 5` (Lv 1–20) to **`7 / 5 / 4 / 3` across Levels 1–10 (+ Capstone)** (`Skills.md`, `MasterSkillsReference.md`) with compressed `Expert / Master / Legendary` gates so social specialists still reach *Legendary* by Levels 9–10.
- Recalibrated **Bombardier** (`Lv 1 / 4 / 7 / 10` for Influence; `Lv 2 / 5 / 9` for Scholars/Engineers), **Spire Retail Ceiling** (`Item Lv 10` retail cap; `Item Lv 11–12` out-of-store Capstone Relics; resolved `ActivePriorityQueue.md` #1), **Creature Codex** (`Levels -1 to 14`), **Retainers**, **Mounts**, and **Ancestry Feats** (`13th` → `9th Level`, `17th` → `Capstone Mastery`).

### Classes & Creature Codex Split (`Classes/`, `Rules/` & `CreatureCodex/`)
- Updated all **15 Core Classes**, **Archetypes**, `Sailor.md`, and `_templates/ClassTemplate.md` to **Levels 1–10 + Capstone Mastery**, preserving custom high-tier Clockwork features/doctrines as selectable Capstone Mastery options while dropping generic PF2e Level 15–20 numeric bloat.
- Split GM adversary content into dedicated top-level **`CreatureCodex/`** (`01_CreatureCodex.md`, `02_NPCs.md`, and `Templates/` with all 9 modular creature templates) and configured `Tools/build_printable_books.py` for **four** books: `Clockwork_world_YYYYMMDD.docx`, `Clockwork_classes_YYYYMMDD.docx`, `Clockwork_rules_YYYYMMDD.docx` (keeping `mounts.md` & `retainers.md` in `Rules/05_MountsAndRetainers/`), and `Clockwork_CreatureCodex_YYYYMMDD.docx` (`--book codex`).
- Expanded **`CreatureCodex/01_CreatureCodex.md`** with non-magical *Monster Core* (ORC) reskins: **Primeval Neither-Saurians** (10 Dinosaur/Pterosaur conversions, Lv 1–10), **Hypertrophic Vermin, Cave Worms & Chemical Slimes** (12 Giant Fauna/Ooze conversions, Lv -1–13), **Clockwork & NeitherTeck Construct Conversions** (Universal Clockwork rules stripping magic/antimagic + 6 Animated Object conversions Lv -1–7 + 5 Heavy Industrial/Sovereign Construct conversions Lv 4–13), a **3-Tier *Monster Core* Magic-Exclusion Guide** (`§7`), and 16 new entries integrated into the **Levels -1 to 14 Adversary Tier Matrix**.

### Equipment & ORC Expansion (`Rules/04_EquipmentAndTech/` & `Tools/`)
- Adopted ***Pathfinder Treasure Vault (Remastered)* (`© 2025, Paizo Inc.`)** under the ORC License across `Tools/LEGAL_AND_ORC_NOTICE.md`, `Tools/build_players_primer.py`, `Tools/buildassist/generator/generate_split_workbooks.py`, and `AISummary/00_RulesFoundation.md`.
- Added **Section 8: Commercial Battle Consumables & Pocket Gadgets** (14 purchasable ORC alchemical & mechanical items, priced at `3–10 gp` / `3 L–1 N`) to `Rules/04_EquipmentAndTech/EquipmentCatalog.md` (`DD-13`): single-use (`1-and-done`), explicit `lbs`/`Bulk` weights, `[one-action]` 20-ft deploy (`0 AP`), **Fixed DC 13** save (`Lv 1 + Trained + 0 Attr Mod`), strictly weaker than class abilities, and subject to Civil Spire contraband law, Neither/Zone/Aither physics, and Downtime refresh.
- Rewrote **Player Equipment Ownership & Resource Allotment** (`DD-14`) across `Rules/03_CoreSystems/ResourcesAndWealth.md`, `SocialClassAndCorruptionRules.md`, `World/03_SocialClasses.md`, `Rules/_drafts/edges.md`, `createacharacter.md`, `00_StartHere_PlayersPrimer.md`, and all **15 Core Classes** (`Classes/Core/*.md`): Social Class sets 4 monthly-refreshing base stats (**Equipment Budget** `8–80 gp`, **Monthly Spending** `1–75 gp`, **Equipment Slots** `2–3`, **Consumable Slots** `0–4`), Core Classes apply role modifiers (Martials: `+1/+2` Equipment Slots & `+5–10 gp` Budget, with *Marksman* & *Clockwork Rifleman* also receiving a free mundane base ranged weapon in `1` slot and losing `1` slot if carrying no ranged weapons; Influence Noble/Merchant/Grey Marketeer: `+50%/+50%/+25%` Monthly Spending & `+4/+6/+4` Consumable Slots), **Group Writs** (`1` slot) and **Royal Decrees** (`0` slots) scale across **Lesser** (1 item, no replacement), **Standard** (auto-replaced normal level-appropriate gear), and **Greater** (unique/overpowered item w/ `gp` fallback to Standard if lost), and permanently rising into an unearned Social Class requires story justification plus the **3-Step Warrant Gate** (`1 Standard Writ` ≤35, `1 Standard Royal Decree` University/Noble, `1 Greater Royal Decree` Wall Merchant/Great House, with multi-tier jumps held **in escrow**).

### Printable Release (`Output/date20261202/` — 4-Volume Split + Player's Primer)
- Rebuilt and ORC/quality-verified all **5** printable Word documents on branch `NietherTeck10`:
  - `Output/date20261202/Clockwork_world_20261202.docx`
  - `Output/date20261202/Clockwork_classes_20261202.docx`
  - `Output/date20261202/Clockwork_rules_20261202.docx` (built with `--include-drafts`)
  - `Output/date20261202/Clockwork_CreatureCodex_20261202.docx`
  - `Output/date20261202/Clockwork_StartHere_PlayersPrimer_20261202.docx`

---

## 2026-12-02 — 4-Pillar Reorganization & First Three-Book Printable Compendium

### Repository & Developer Tooling
- Reorganized the repository from `ClockworkPathfinder/*` into the **flat 4-pillar root layout**:
  - `AISummary/` (AI Information)
  - `World/` (Setting, History, Law, Social Classes, New Avalon + `World/images/` maps & schematics)
  - `Classes/` (`Core/`, `Archetypes/`, `NPC/`, `Creature/`, `_templates/`)
  - `Rules/` (`01_CharacterCreation/`, `02_SkillsAndFeats/`, `03_CoreSystems/`, `04_EquipmentAndTech/` + tactical `images/`, `05_AdversariesAndAllies/`, `_drafts/`)
  - `Tools/` (`build_printable_books.py`, `buildassist/`, `testing/combat_sim/`)
  - `rpg_developer/` (Human developer guide, design decisions log, AI prompt playbook, changelog, playtest feedback log)
- Updated internal path references across 105 files and `.agents/AGENTS.md`.
- Verified `Tools/testing/combat_sim/validate_templates.py` passes all **181 / 181** templates.

### Printable Release (`Output/date20261202/`)
- Built reusable auto-discovering DOCX book builder (`Tools/build_printable_books.py`) with high-DPI SVG rasterization, repeating table headers, formatted alert callouts, Unicode math conversion, and Word auto-updating TOC.
- Generated initial 3-volume printable Word set covering all **63** playable documents (~202,000 words, 191 tables, 11 embedded maps/schematics/diagrams):
  - `Output/date20261202/Clockwork_world.docx` (4 chapters, 6 maps & schematics)
  - `Output/date20261202/Clockwork_classes.docx` (31 chapters: 15 Core, 2 Archetype, 5 NPC, 9 Creature)
  - `Output/date20261202/Clockwork_rules.docx` (28 chapters, 5 Bombardier tactical diagrams; built with `--include-drafts`)

### ORC License, Copyright Disclaimer & Publishing Hygiene Pass
- Created single-source Copyright, Playtest Distribution, ORC License Notice, Reserved Material & Paizo Non-Affiliation Disclaimer in `Tools/LEGAL_AND_ORC_NOTICE.md` and wired it automatically onto Page 2 of every generated `.docx` compendium (plus compact notice on `Tools/buildassist/` workbooks).
- Added built-in automated ORC & quality verification (`verify_docx_orc_and_quality`) inside `Tools/build_printable_books.py` (verifies Copyright/ORC Notice presence, trademark-clean cover/headers/H1 titles, zero pre-Remaster OGL/competitor/Golarion IP terms, zero hardcoded `file:///c:/Users/` URIs, and clean OOXML/table/LaTeX rendering).
- Scrubbed legacy OGL/competitor terms (`Flat-Footed` → `Off-Guard`, `Attack of Opportunity` → `Reactive Strike`, `Bag of Holding` → `Spacious Pouch`, `D&D 5e` removed), removed unneeded `"Pathfinder"` branding from Clockwork Cities titles/headers/covers, and converted local `file:///c:/Users/...` links to repo-relative links across 27 Markdown files and 3 buildassist scripts.
- Added `Output/` to `.gitignore` and updated all DOCX generators to append `_YYYYMMDD` to output filenames.

### Player's Primer & Downtime Canon Update
- Created **[00_StartHere_PlayersPrimer.md](../Rules/01_CharacterCreation/00_StartHere_PlayersPrimer.md)** and standalone 1-sheet double-sided (2-page) DOCX builder **[Tools/build_players_primer.py](../Tools/build_players_primer.py)** (`Output/date20261202/Clockwork_StartHere_PlayersPrimer_20261202.docx`, verified ORC-clean and ~92–94% vertical fill per side).
- Codified the **Downtime = Automatic Social Class Reset** rule (zero player interaction; surplus beyond class expectations consumed, destroyed class-baseline gear automatically restored) across `ResourcesAndWealth.md`, `SocialClassAndCorruptionRules.md`, `AISummary/00_RulesFoundation.md`, and `rpg_developer/DESIGN_DECISIONS_LOG.md` (`DD-11`).
- Fixed the 10-pt vs. 12-pt Edge Budget typo in `Rules/_drafts/edges.md` (standardized to **12 Edge Points**), noted airship ORC seafaring adaptation plan as deferred, and kept New Avalon factions/NPCs open for authoring alongside starting adventures.

---

## Template for Future Entries
```markdown
## YYYY-MM-DD — Short Milestone Title
### World
- ...
### Classes
- ...
### Rules
- ...
### Printable Release (`Output/dateYYYYMMDD/`)
- Rebuilt: `Clockwork_world.docx` / `Clockwork_classes.docx` / `Clockwork_rules.docx`
```

