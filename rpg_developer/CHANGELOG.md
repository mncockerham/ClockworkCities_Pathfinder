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

