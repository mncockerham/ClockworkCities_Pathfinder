# Clockwork Cities Pathfinder — Developer & Maintainer Guide

> **Welcome back!** This guide is written assuming you have stepped away from the project for **several months**. Read the first two sections (about 5 minutes) to re-orient yourself completely before editing anything or starting a new AI session.

### Other Files in `rpg_developer/`
- **[DESIGN_DECISIONS_LOG.md](DESIGN_DECISIONS_LOG.md)** — *Why* key rules were built the way they are (and rejected alternatives) so you don't accidentally undo settled fixes.
- **[AI_PROMPT_PLAYBOOK.md](AI_PROMPT_PLAYBOOK.md)** — Copy-paste AI session prompts for World, Classes, Rules, audits, combat sims, and pre-break wrap-ups.
- **[CHANGELOG.md](CHANGELOG.md)** — High-level milestone and printable-release history (`Output/dateYYYYMMDD/`).
- **[PLAYTEST_FEEDBACK_LOG.md](PLAYTEST_FEEDBACK_LOG.md)** — Quick capture table for live playtest observations.

---

## 1. Five-Minute Re-Orientation (Start Here After a Break)

This repository holds a **heavily modified Pathfinder 2e Remaster (ORC)** conversion of the **Clockwork Cities** setting. We **never reproduce Pathfinder rulebook text**—we cite `[Book p.#]` and document only what is **New, Modified, Replaced, or Removed**.

### Your First 4 Files to Skim When Returning
1. **[AISummary/WorldSummary.md](../AISummary/WorldSummary.md)** — Lightweight routing index to the 6 focused setting briefs in `AISummary/World/` (`01_CorePhilosophy.md`, `02_History.md`, `03_CurrentPolitics.md`, `04_SpireStructureAndLaws.md`, `05_WorldOutsideTheSpire.md`, `06_SocialStatus.md`).
2. **[AISummary/00_RulesFoundation.md](../AISummary/00_RulesFoundation.md)** — Core design philosophy, PF2e citation rules, Spire weapon laws, social `Understanding` principles, and the 3-tier decision hierarchy.
3. **[AISummary/ActivePriorityQueue.md](../AISummary/ActivePriorityQueue.md)** — Whatever open design problems were actively being worked on before your break.
4. **[Rules/_drafts/FocusAndDevelopment.md](../Rules/_drafts/FocusAndDevelopment.md)** — Longer-term development roadmap and pending playtest items.

---

## 2. The 5-Pillar Repository Structure (1 Folder = 1 Printable Book + AI Summary)

Each of the four printable compendiums (`World`, `Classes`, `Rules`, `CreatureCodex`) maps **1-to-1** to its own top-level folder so you can edit and rebuild any single book independently:

```text
ClockworkCities_Pathfinder/
├── .agents/AGENTS.md            # Instructions automatically loaded by AI coding/design agents
├── rpg_developer/               # Human developer guides (this folder)
│
├── AISummary/                   # PILLAR 1: AI Information (compressed canon & design briefs)
├── World/                       # PILLAR 2: World Book -> Clockwork_world_YYYYMMDD.docx
│   ├── 01_History.md
│   ├── 02_WorldAndLaw.md
│   ├── 03_SocialClasses.md
│   ├── 04_NewAvalon.md
│   └── images/                  # Geopolitical maps & New Avalon schematics (SVG/HTML/PDF)
│
├── Classes/                     # PILLAR 3: Classes Book -> Clockwork_classes_YYYYMMDD.docx
│   ├── Core/                    # 15 core humanoid classes (PC / NPC / Adversary chassis)
│   ├── Archetypes/              # Archetype catalog & custom archetypes
│   ├── NPC/                     # 5 civilian/support NPC classes (intentionally tuned weaker)
│   └── _templates/              # Blank ClassTemplate.md (ignored by printable book builds)
│
├── Rules/                       # PILLAR 4: Rules Book -> Clockwork_rules_YYYYMMDD.docx
│   ├── 01_CharacterCreation/    # StartHere Primer, Chargen, Ancestries & Heritages, Rare Heritages (-> Design book)
│   ├── 02_SkillsAndFeats/       # Skills & Understanding, Master Feats Reference
│   ├── 03_CoreSystems/          # Healing & Wounds, The Neither, Social/Corruption rules, Wealth
│   ├── 04_EquipmentAndTech/     # Equipment Catalog, Social Tiers 1–7, Firearms, NeitherTeck/, Bombardier + images/
│   ├── 05_MountsAndRetainers/   # Player Mounts, Clockwork Horses & Retainers
│   └── _drafts/                 # Brainstorms (edges.md) & dev trackers (skipped by default builds)
│
├── CreatureCodex/               # PILLAR 5: Creature Codex -> Clockwork_CreatureCodex_YYYYMMDD.docx
│   ├── 01_CreatureCodex.md      # Aberrant sub-types, fauna, automatons, Tier Matrix
│   ├── 02_NPCs.md               # NPC tags (Civilized/Protected), morale & conditioning
│   └── Templates/               # 9 modular creature classes & adaptation flaw templates
│
├── Tools/                       # Printable DOCX builders, class worksheet generator, linter, combat_sim & examples
├── Output/                      # Dated printable DOCX exports (gitignored)
└── SourceDocuments/             # READ-ONLY original/legacy reference docs (NEVER edit or reuse mechanics)
```

### The Golden Folder Boundaries
| Folder | What Goes Here | What Does **NOT** Go Here |
|---|---|---|
| **`World/`** | Setting lore, history, geopolitics, society, laws, locations, maps, schematics. Descriptive prose only. | Mechanical DCs, feat lists, stat blocks, combat formulas. |
| **`Classes/`** | Complete class files, archetypes, NPC classes, creature classes. | General feats, shared equipment tables, generated `.docx` workbooks. |
| **`Rules/`** | All mechanical rules, character creation, skills, feats, healing, Neither exposure, equipment, NeitherTeck, monsters. | Pure history/city lore (`World/`) or raw dev tools (`Tools/`). |
| **`AISummary/`** | Compressed, bullet-dense canon summaries & active design briefs for fast AI context. | Long narrative player prose or printable chapters. |
| **`_drafts/` & `_templates/`** | Unfinished rules, brainstorms, roadmaps, blank templates. Leading `_` tells build scripts to skip them automatically. | Finalized player-facing canon. |
| **`SourceDocuments/`** | Original world documents and `OlderIdeas/`. | **Never edit, delete, or copy mechanics from here.** World facts stay canon; old mechanics are discarded. |

---

## 3. Workflows: Updating Each Pillar Independently

### A. Working on World & Setting Lore (`World/`)
1. **Editing existing lore:** Open the relevant file (`01_History.md` through `04_NewAvalon.md`). Keep the tone descriptive—explain *how the Spire, kingdoms, law, and social classes work in-world*, leaving dice math and DCs to `Rules/`.
2. **Adding a new setting chapter:** Name it with the next numeric prefix (e.g., `World/05_ArconaSpire.md` or `World/05_NeighboringKingdoms.md`). The printable book builder will automatically discover and include it in `Clockwork_world.docx`.
3. **Adding maps or schematics:** Put SVG/PNG files in `World/images/` and reference them with a relative path: `![Map Caption](images/my_map.svg)`.
4. **Sync AI canon:** If you change a core world fact (a city, ruler, currency detail, or historical date), update the matching topic file in `AISummary/World/` (indexed in `AISummary/WorldSummary.md`).
5. **Rebuild just the World book:**
   ```powershell
   python Tools/build_printable_books.py --book world
   ```

### B. Working on Classes (`Classes/`)
1. **Pick the right tier:**
   - **`Classes/Core/`** — Full classes usable by PCs, important NPCs, and major humanoid adversaries.
   - **`Classes/NPC/`** — Weak civilian/support archetypes (tuned a few levels weaker so they flesh out the world without crowding out core classes).
   - **`CreatureCodex/Templates/`** — Modular creature classes and mutation/flaw templates for non-humanoid threats.
   - **`Classes/Archetypes/`** — Multiclassing rules and specialized dedications.
2. **Adding a new class:** Copy `Classes/_templates/ClassTemplate.md` into the target subfolder and rename it (e.g., `Classes/Core/Aeronaut.md`). The book builder auto-discovers every `.md` file outside `_templates/`.
3. **Cross-file sync checklist when changing class mechanics:**
   - Did you add or change **Social Skills (`Understanding`)**? Keep `Rules/02_SkillsAndFeats/Skills.md` in sync.
   - Did you add new **Class Feats**? Mirror them in `Rules/02_SkillsAndFeats/feats.md` if tracked there.
   - Did you change **Level 1–10 progressions or combat math**? Rebuild worksheets (`Tools/build_class_templates.py`) and test balance in `Tools/testing/combat_sim/`.
4. **Rebuild just the Classes book:**
   ```powershell
   python Tools/build_printable_books.py --book classes
   ```

### C. Working on Other Rules, Gear & Adversaries (`Rules/`)
1. **Place files in the right numbered module (`01_`–`05_`):**
   - `01_CharacterCreation/` — Chargen steps, Ancestries, Heritages
   - `02_SkillsAndFeats/` — Skills, Understanding, Feats
   - `03_CoreSystems/` — Healing/Wounds, The Neither, Social Status/Corruption rules, Wealth/Currency
   - `04_EquipmentAndTech/` — Equipment Catalog, Social Tier gear, Ranged Weapons, NeitherTeck, Bombardier (put tactical SVGs in `Rules/04_EquipmentAndTech/images/`)
   - `05_MountsAndRetainers/` — Mounts, Clockwork Horses, and Retainers *(adversaries, NPCs, and creature templates live in `CreatureCodex/`)*
2. **Use `Rules/_drafts/` as your sandbox:** Put experimental mechanics (like `edges.md`) in `Rules/_drafts/` while iterating. Once a rule is locked in as canon, move it into `01_`–`05_` so it automatically enters standard printable builds.
3. **Sync AI canon:** If you revise core healing math, magic/NeitherTeck rules, or class environments, update `AISummary/20_Healing.md`, `AISummary/10_Magic.md`, `AISummary/30_ClassEnvironments.md`, or `AISummary/00_RulesFoundation.md`.
4. **Rebuild just the Rules book:**
   ```powershell
   python Tools/build_printable_books.py --book rules
   ```

---

## 4. Generating Printable Books & Running Tools (`Tools/`)

All scripts live in `Tools/`. Run commands from the **repository root** in PowerShell.

### Printable DOCX Compendium Builder (`Tools/build_printable_books.py`)
Auto-discovers chapters from `World/`, `Classes/`, `Rules/`, and `CreatureCodex/`, pre-renders SVG maps/diagrams to optimized high-DPI PNGs using headless Chrome/Edge, strips tagged Design & Storyteller sections from the 4 player-focused books into `Clockwork_design_YYYYMMDD.docx`, converts LaTeX formulas and GitHub alert callouts cleanly, and writes five Word books into `Output/dateYYYYMMDD/`:

```bash
# Build all five books into Output/date<TODAY>/:
python Tools/build_printable_books.py

# Rebuild only one book after editing it:
python Tools/build_printable_books.py --book world
python Tools/build_printable_books.py --book classes
python Tools/build_printable_books.py --book rules
python Tools/build_printable_books.py --book codex
python Tools/build_printable_books.py --book design

# Build into a specific dated folder, and optionally include Rules/_drafts/edges.md:
python Tools/build_printable_books.py --date 20261204 --include-drafts
```

> **Word Table of Contents Tip:** When you open a newly generated `.docx` in Microsoft Word, click **Yes** if prompted to update fields (or right-click the Table of Contents → **Update Field** → **Update entire table**) so Word computes exact page numbers for your printer.

**Environment prerequisites** (if setting up on a new machine):
- Python 3.11+ with `requirements.txt` (`pip install -r requirements.txt`)
- Google Chrome or Microsoft Edge installed (used automatically in headless mode to render SVGs cleanly)

### Class & Heritage Working Sheets (`Tools/build_class_templates.py`)
Generates 21 fillable Level 1–10 working sheets (color into `Output/class_templates/`, minimal-ink B&W into `Output/class_templates_bw/`):
```bash
python Tools/build_class_templates.py
python Tools/build_class_templates.py --bw
```

### Combat Simulator & Balance Validation (`Tools/testing/combat_sim/`)
Validate all character/creature JSON templates after modifying combat rules or templates:
```powershell
python Tools/testing/combat_sim/validate_templates.py
```
See `Tools/testing/combat_sim/TESTING_REFERENCE.md` for running full squad, gauntlet, and environment benchmarks.

---

## 5. Non-Negotiable Design Pillars (Easy to Forget After Months Away)

Keep these core rules front-of-mind when writing new material or reviewing AI-drafted changes:

1. **The 3-Tier Design Priority Hierarchy:**
   - **Priority 1 — Fun & Beneficial to the Game** (overrides everything else)
   - **Priority 2 — Theme & Mood of Clockwork Cities** (1860s Victorian Steampunk Spires vs. Frontier Wastes)
   - **Priority 3 — Realism & Rules Symmetry** (yields whenever Priorities 1 & 2 are served)
2. **Combat vs. Non-Combat Split:**
   - **Non-combat rules are descriptive, not prescriptive** (narrative clay to inspire roleplay, never a bureaucratic tax code).
   - **Combat rules are exact and prescriptive** (rigorous action economy, DCs, wound thresholds, and fair tactical math).
3. **PF2e Remaster Compliance:**
   - Never copy-paste PF2e rules text. Cite `[Player Core p.##]`, `[Player Core 2 p.##]`, `[GM Core p.##]`, `[Monster Core p.##]` and tag entries as **Unchanged**, **Modified**, **Replaced**, **Removed**, or **New**.
   - Enforce standard PF2e bonus stacking (`Circumstance`, `Item`, `Status` — highest only; same-type bonuses do not stack).
4. **Canonical Spelling & Terms:** Always use **Aither**, **Neither**, **Zone**, **Neithercrete**, **Arclean** (never "Aether" or "Nether").
5. **Spire Weapon Law (Hard Canon):**
   - Inside civil Spire wards, civilians are limited to **fists** and **1d4 mundane knives**.
   - Only **Standard Nobles (Status 65+), Wall Merchants, Great Nobles, and their guards/retainers** may carry a **1d6 mundane dueling blade**—with **zero** exotic materials, runes, or clockwork modifications.
6. **Social Class vs. Character Class Independence:**
   - Any social class may play any character class, with **one directional exception**: the **Noble** and **Merchant** character classes require matching social status.
   - Character creation uses **"simple personal reasons, not gatekeeping justifications"**—one believable backstory sentence is always enough.
7. **Encounter Pacing (15 / 70 / 15) & Lethality:**
   - 15% Showcase ("We Are Heroes"), 70% Grueling Attrition ("The Grind"), 15% Mortal Boss Crucibles.
   - Real animals are genuinely lethal (an unmutated Grizzly Bear is a Level 7 Boss); natural beasts disengage at 50% HP unless cornered.
8. **Level 10 Vertical Cap + Capstone Mastery (E10 — Branch `NietherTeck10`):**
   - Vertical character levels cap at **Level 10**; post-10 play awards horizontal **Capstone Mastery Milestones** (`createacharacter.md` Step 9).
   - Retail stores cap at **Item Level 10**; **Item Levels 11–12** are out-of-store Capstone Relics/Masterworks; adversaries cap at **Level 14** (`PL+4` Campaign Cataclysm); Social Advancements scale at **`7 / 5 / 4 / 3`** across Levels 1–10. Do not add Level 15–20 vertical bloat when writing new classes, items, or monsters.

---

## 6. Best Practices for Working with AI Assistants Here

1. **AI reads `.agents/AGENTS.md` automatically**, which directs it to start from `AISummary/WorldSummary.md` and respect the 4-pillar layout.
2. **Scope each session to one pillar whenever possible:**
   - Good prompt: *"We are working only on `World/04_NewAvalon.md` today. Read `AISummary/WorldSummary.md` and `World/04_NewAvalon.md`, then help me expand Ward 11."*
   - Scoping keeps AI context crisp and avoids accidental edits across unrelated files.
3. **Keep `AISummary/` synchronized at the end of every design decision:**
   - Ask the AI: *"Update the relevant `AISummary/` file to reflect this canon change, and add any unresolved follow-up to `AISummary/ActivePriorityQueue.md`."*
   - Remember: `AISummary/` is the AI's long-term memory across months of breaks. If a decision only lives in a 500-line chapter and isn't noted in `AISummary/`, a future session may overlook it.
4. **Watch out for known cross-file pairs that can drift:**
   - `World/03_SocialClasses.md` (narrative society & 0–100 ladder) ↔ `Rules/03_CoreSystems/SocialClassAndCorruptionRules.md` (status upkeep & mechanics). Keep lore in `World/` and mechanics in `Rules/`.
   - `Classes/Core/*.md` ↔ `Rules/02_SkillsAndFeats/Skills.md`, `Rules/02_SkillsAndFeats/feats.md`, and `Tools/testing/combat_sim/templates/`.

---

## 7. Markdown Authoring Best Practices (For Clean Printable Books)

Following these simple habits ensures `Tools/build_printable_books.py` always renders clean Word documents with zero broken formatting:

- **Headings:** Use one `# Title` at the top of each file, then `##`, `###`, `####` in order.
- **Tables:**
  - Leave a blank line above and below every Markdown table.
  - Keep the exact same number of `|` columns in the header row, the `|---|---|` separator row, and every body row.
  - Use `<br>` for multi-line bullet points inside a single table cell.
- **Formulas / Math:**
  - Inline math: `$10 + \text{Proficiency} + \text{INT}$` (no leading/trailing space inside `$`).
  - Display math: put `$$...$$` on its own line (never inside a table cell—use inline `$...$` inside table cells).
  - Double-check that automated find/replace never introduces literal tabs (`\t`) or double backslashes (`\\text`) into LaTeX.
- **Callout Boxes:** Use standard GitHub alert syntax—they render automatically as color-accented callout boxes in Word:
  ```markdown
  > [!IMPORTANT]
  > **Rule Name:** Explanation text here.
  ```
  Supported tags: `[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`, `[!CAUTION]`.
- **Audience Tags (Player Books vs. `Clockwork_design.docx`):**
  - Wrap Design rationale, conversion filters, or balance notes in `<!-- design:start -->` ... `<!-- design:end -->`.
  - Wrap Storyteller adjudication notes, GM safety valves, or encounter stat blocks in `<!-- storyteller:start -->` ... `<!-- storyteller:end -->`.
  - `Tools/build_printable_books.py` excludes tagged blocks from the 4 player-focused books and compiles them into `Clockwork_design.docx`; `Tools/lint_repo.py` verifies all tags are balanced.
- **Diagrams & Maps:**
  - Prefer `.svg` files with an explicit `viewBox="0 0 W H"` attribute so the builder scales maps (wide) and small tactical templates (compact) accurately.
  - Place images in the local `images/` directory right beside the `.md` file that uses them (`World/images/` or `Rules/04_EquipmentAndTech/images/`).

---

## 8. Git, Versioning & Pre-Break Checklist

### How Git Is Configured Here
- `.gitignore` ignores dated build archives (`Output/dateYYYYMMDD/`), B&W worksheet builds (`Output/class_templates_bw/`), Word lock files (`~$*.docx`), local environments/caches (`.venv/`, `__pycache__/`), and OS metadata (`.DS_Store`), while tracking only the stable releases in `Output/latest/` and `Output/class_templates/`.
- **Why:** Markdown files and Python scripts diff cleanly in Git across machines (Windows and macOS); tracking only the non-dated `Output/latest/` and `Output/class_templates/` copies lets any machine pull ready-to-print documents without bloating Git history with daily binary snapshots.
- All dated `.docx` builds include a `_YYYYMMDD` date suffix (e.g., `Output/date20261202/Clockwork_rules_20261202.docx`) so printed or shared playtest copies are always self-dated locally without bloating Git history.

### 5-Minute Checklist Before Taking a Multi-Month Break
1. **Park half-finished work** in `Rules/_drafts/` (or mark sections clearly as `Draft`).
2. **Update `AISummary/ActivePriorityQueue.md`** with 2–5 bullet points describing what you were in the middle of and what the next open decision is.
3. **Sync `AISummary/`** with any new canon decisions you made.
4. **Export a dated print snapshot:** `python Tools/build_printable_books.py` (creates `Output/dateYYYYMMDD/`).
5. **Commit cleanly to Git:**
   ```powershell
   git status
   git add -A
   git commit -m "Describe the pillar/milestone completed"
   ```

