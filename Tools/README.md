# Clockwork Cities Pathfinder — Tools & Generators

This directory contains all repository automation, printable document builders, and playtest simulators, keeping `World/`, `Classes/`, `Rules/`, and `AISummary/` purely content-focused.

## 1. Printable DOCX Book Builder (`build_printable_books.py`)
Auto-discovers chapters from `World/`, `Classes/`, and `Rules/` (skipping `_templates/` and `_drafts/` by default) and outputs three print-ready Word compendiums into `Output/dateYYYYMMDD/`:

```powershell
# Build all three printable books for today's date:
python Tools/build_printable_books.py

# Rebuild only one book after editing a single pillar:
python Tools/build_printable_books.py --book world
python Tools/build_printable_books.py --book classes
python Tools/build_printable_books.py --book rules

# Specify a custom date folder and/or include working draft rules:
python Tools/build_printable_books.py --date 20261202 --include-drafts
```

## 2. Class Build-Assist Workbooks (`buildassist/`)
Generates Level 1–10 quick-reference progression and feat-menu `.docx` workbooks:

```powershell
python Tools/buildassist/generator/generate_split_workbooks.py
python Tools/buildassist/generator/generate_split_workbooks.py -bw
```

## 3. Combat Simulator & Playtest Examples (`testing/`)
Contains `combat_sim/` balance scripts, character/creature JSON templates, and level 1–5 example character sheets. See `Tools/testing/README.md` and `Tools/testing/combat_sim/TESTING_REFERENCE.md`.

