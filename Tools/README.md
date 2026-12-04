# Clockwork Cities Pathfinder — Tools & Generators

This directory contains all repository automation, printable document builders, and playtest simulators, keeping `World/`, `Classes/`, `Rules/`, and `AISummary/` purely content-focused.

## 0. Master DOCX Generator (`build_all.py`) — One-Command Full Build
Runs the full DOCX build pipeline in sequence: repository hygiene check (`lint_repo.py`), all **4 Compendium Books** (`build_printable_books.py`), the **2-Page Start Here Player's Primer** (`build_players_primer.py`), and all **21 Class & Heritage Working Sheets** (`build_class_templates.py`), then syncs clean non-dated copies of the 4 books + primer into `Output/latest/` (tracked in Git alongside `Output/class_templates/`, while daily `Output/dateYYYYMMDD/` archives remain gitignored):

```bash
.venv/bin/python Tools/build_all.py                   # Full build (lint + 4 books + primer + 21 sheets + Output/latest/)
.venv/bin/python Tools/build_all.py --bw              # Also generate minimal-ink Output/class_templates_bw/
.venv/bin/python Tools/build_all.py --include-drafts  # Include draft rules in compendium books
.venv/bin/python Tools/build_all.py --skip-books      # Quick rebuild of primer + 21 worksheets only
```

## 1. Printable DOCX Book Builder (`build_printable_books.py`)
Auto-discovers chapters from `World/`, `Classes/`, `Rules/`, and `CreatureCodex/` (skipping `_templates/` and `_drafts/` by default), inserts the Copyright, ORC License & Trademark Notice from `Tools/LEGAL_AND_ORC_NOTICE.md` on Page 2 of every book, outputs **four** print-ready Word compendiums (`Clockwork_world_YYYYMMDD.docx`, `Clockwork_classes_YYYYMMDD.docx`, `Clockwork_rules_YYYYMMDD.docx`, and `Clockwork_CreatureCodex_YYYYMMDD.docx`) into `Output/dateYYYYMMDD/`, and **automatically runs an ORC & legal compliance verification pass** on every generated `.docx` (checking required ORC Notice phrases, trademark-clean covers/headers/titles, zero pre-Remaster OGL/competitor/Golarion IP leaks, zero local `file:///` paths, and clean formatting).

To update your author name, copyright year, or attribution lines across all generated books, edit `Tools/LEGAL_AND_ORC_NOTICE.md`.

```powershell
# Build all four printable books for today's date:
python Tools/build_printable_books.py

# Rebuild only one book after editing a single pillar:
python Tools/build_printable_books.py --book world
python Tools/build_printable_books.py --book classes
python Tools/build_printable_books.py --book rules
python Tools/build_printable_books.py --book codex

# Specify a custom date folder and/or include working draft rules:
python Tools/build_printable_books.py --date 20261202 --include-drafts
```

## 2. Start Here: 2-Page Double-Sided Player's Primer (`build_players_primer.py`)
Generates a standalone 1-sheet double-sided US Letter handout (`Output/dateYYYYMMDD/Clockwork_StartHere_PlayersPrimer_YYYYMMDD.docx`) with Side A (World, 6 Strata, Social Class, Spire Law & 5-Step Creation) and Side B (At-the-Table Quick Reference + ORC Notice), and runs the automated ORC compliance check:

```powershell
python Tools/build_players_primer.py
python Tools/build_players_primer.py --date 20261202
```

## 3. Printable Class & Heritage Working Sheets (`build_class_templates.py`)
Auto-parses `Classes/Core/*.md`, `Rules/01_CharacterCreation/AncestriesAndHeritages.md`, `Rules/02_SkillsAndFeats/feats.md`, `MasterSkillsReference.md`, and `ArchetypeCatalog.md` to generate **21 fillable `.docx` working sheets** into `Output/class_templates/` (4 Heritage Feat sheets, 15 2-page Class Build Worksheets with Attribute Boost grids and Class Feat menus, plus 2 shared Generic Feats/Edges and Skills/Understanding booklets):

```bash
python3 Tools/build_class_templates.py                 # Build all 21 DOCX sheets (light-tint color)
python3 Tools/build_class_templates.py --bw            # Minimal-ink B&W print edition (Output/class_templates_bw/)
python3 Tools/build_class_templates.py --class Soldier # Rebuild a single class worksheet
```

## 4. Repository Health & Hygiene Linter (`lint_repo.py`)
Fast, zero-dependency verification script for checking broken relative Markdown links, hardcoded `file:///` username leaks, tab-corrupted LaTeX, canonical spelling drift (`Aither`/`Neither`), pre-Remaster OGL/IP leaks, and tool/class parity:

```bash
python3 Tools/lint_repo.py                 # Standard check (parity drift = warning)
python3 Tools/lint_repo.py --validate-sim  # Also validate all combat_sim JSON templates
python3 Tools/lint_repo.py --strict        # Fail on warnings as well as errors
```

## 5. Legacy Class Build-Assist Workbooks (`buildassist/`)
Generates legacy Level 1–10 quick-reference progression and feat-menu `.docx` workbooks (superseded by `build_class_templates.py` above):

```bash
python3 Tools/buildassist/generator/generate_split_workbooks.py
python3 Tools/buildassist/generator/generate_split_workbooks.py -bw
```

## 6. Combat Simulator & Playtest Examples (`testing/`)
Contains `combat_sim/` balance scripts, character/creature JSON templates, and level 1–5 example character sheets. See `Tools/testing/README.md` and `Tools/testing/combat_sim/TESTING_REFERENCE.md`.

