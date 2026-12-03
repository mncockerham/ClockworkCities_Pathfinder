# Clockwork Cities Pathfinder — Changelog & Print Release Log

> **Purpose:** Human-readable milestone and printable-release history. Check this file after a break to see what changed since the last time you printed or shared the books.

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

