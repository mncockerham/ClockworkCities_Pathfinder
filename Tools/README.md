# Clockwork Cities Pathfinder — Tools & Generators

This directory contains all repository automation, printable document builders, and playtest simulators, keeping `World/`, `Classes/`, `Rules/`, and `AISummary/` purely content-focused.

## 0. Master DOCX Generator (`build_all.py`) — One-Command Full Build
Runs the full DOCX build pipeline in sequence: repository hygiene check (`lint_repo.py`), all **5 Compendium Books** (`build_printable_books.py`, including `Clockwork_design.docx`), the **2-Page Start Here Player's Primer** (`build_players_primer.py`), and all **21 Class & Heritage Working Sheets** (`build_class_templates.py`), then syncs clean non-dated copies of the 5 books + primer into `Output/latest/` (tracked in Git alongside `Output/class_templates/`, while daily `Output/dateYYYYMMDD/` archives remain gitignored):

```bash
.venv/bin/python Tools/build_all.py                   # Full build (lint + 5 books + primer + 21 sheets + Output/latest/)
.venv/bin/python Tools/build_all.py --bw              # Also generate minimal-ink Output/class_templates_bw/
.venv/bin/python Tools/build_all.py --include-drafts  # Include draft rules in compendium books
.venv/bin/python Tools/build_all.py --skip-books      # Quick rebuild of primer + 21 worksheets only
```

## 1. Printable DOCX Book Builder (`build_printable_books.py`)
Auto-discovers chapters from `World/`, `Classes/`, `Rules/`, and `CreatureCodex/` (skipping `_templates/` and `_drafts/` by default), inserts the Copyright, ORC License & Trademark Notice from `Tools/LEGAL_AND_ORC_NOTICE.md` on Page 2 of every book, outputs **five** print-ready Word compendiums (`Clockwork_world_YYYYMMDD.docx`, `Clockwork_classes_YYYYMMDD.docx`, `Clockwork_rules_YYYYMMDD.docx`, `Clockwork_CreatureCodex_YYYYMMDD.docx`, and `Clockwork_design_YYYYMMDD.docx`) into `Output/dateYYYYMMDD/`, and **automatically runs an ORC & legal compliance verification pass** on every generated `.docx`.

### Audience Tagging (`Clockwork_design.docx`)
To keep the 4 core books lean and player-focused, wrap Design rationale or Storyteller-only guidance in HTML comment tags inside any Markdown chapter:
```markdown
<!-- design:start -->
...design intent, conversion tables, or balance rationale...
<!-- design:end -->

<!-- storyteller:start -->
...Storyteller adjudication advice, safety valves, or GM stat blocks...
<!-- storyteller:end -->
```
`build_printable_books.py` strips these tagged blocks from the 4 core books and compiles them—alongside `Rules/01_CharacterCreation/RareHeritages.md` and `Classes/NPC/*.md`—into **`Clockwork_design_YYYYMMDD.docx`** (`Output/latest/Clockwork_design.docx`). Rasterized SVG maps are automatically palette-optimized for sharp, compact print files.

To update your author name, copyright year, or attribution lines across all generated books, edit `Tools/LEGAL_AND_ORC_NOTICE.md`.

```bash
# Build all five printable books for today's date:
python Tools/build_printable_books.py

# Rebuild only one book after editing a single pillar:
python Tools/build_printable_books.py --book world
python Tools/build_printable_books.py --book classes
python Tools/build_printable_books.py --book rules
python Tools/build_printable_books.py --book codex
python Tools/build_printable_books.py --book design

# Specify a custom date folder and/or include working draft rules:
python Tools/build_printable_books.py --date 20261204 --include-drafts
```

## 2. Start Here: 2-Page Double-Sided Player's Primer (`build_players_primer.py`)
Generates a standalone 1-sheet double-sided US Letter handout (`Output/dateYYYYMMDD/Clockwork_StartHere_PlayersPrimer_YYYYMMDD.docx`) with Side A (World, 6 Strata, Social Class, Spire Law & 5-Step Creation) and Side B (At-the-Table Quick Reference + ORC Notice), and runs the automated ORC compliance check:

```powershell
python Tools/build_players_primer.py
python Tools/build_players_primer.py --date 20261202
```

## 3. Printable Class & Heritage Working Sheets (`build_class_templates.py`)
Auto-parses `Classes/Core/*.md`, `Rules/01_CharacterCreation/AncestriesAndHeritages.md`, `Rules/02_SkillsAndFeats/feats.md`, `Rules/02_SkillsAndFeats/Skills.md`, and `ArchetypeCatalog.md` to generate **21 fillable `.docx` working sheets** into `Output/class_templates/` (4 Heritage Feat sheets, 15 2-page Class Build Worksheets with Attribute Boost grids and Class Feat menus, plus 2 shared Generic Feats/Edges and Skills/Understanding booklets):

```bash
python3 Tools/build_class_templates.py                 # Build all 21 DOCX sheets (light-tint color)
python3 Tools/build_class_templates.py --bw            # Minimal-ink B&W print edition (Output/class_templates_bw/)
python3 Tools/build_class_templates.py --class Soldier # Rebuild a single class worksheet
```

## 4. Repository Health & Hygiene Linter (`lint_repo.py`)
Fast, zero-dependency verification script for checking broken relative Markdown links, hardcoded `file:///` username leaks, tab-corrupted LaTeX, canonical spelling drift (`Aither`/`Neither`), pre-Remaster OGL/IP leaks, balanced `design`/`storyteller` audience tags, and `combat_sim` class parity:

```bash
python3 Tools/lint_repo.py                 # Standard check (parity drift = warning)
python3 Tools/lint_repo.py --validate-sim  # Also validate all combat_sim JSON templates
python3 Tools/lint_repo.py --strict        # Fail on warnings as well as errors
```

## 5. Combat Simulator & Playtest Examples (`testing/`)
Contains `combat_sim/` balance scripts, character/creature JSON templates, and level 1–5 example character sheets. See `Tools/testing/README.md` and `Tools/testing/combat_sim/TESTING_REFERENCE.md`.

