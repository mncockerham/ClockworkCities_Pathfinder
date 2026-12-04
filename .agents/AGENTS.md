# Clockwork Cities Pathfinder — Project Rules

- Goal: convert the Clockwork Cities setting to a heavily modified Pathfinder Core rule set.
- Current Focus: Healing & Wound Thresholds (`AISummary/20_Healing.md`), Equipment systems (`Rules/04_EquipmentAndTech/`), and Class & Adversary Frameworks (`Classes/`).
- Primary reference: `AISummary/WorldSummary.md` (master router to the 6 focused setting briefs in `AISummary/World/`). Always load `AISummary/World/01_CorePhilosophy.md` plus only the specific topic file(s) needed for the current task; only open `SourceDocuments/` when exact wording or detail is needed.
- `SourceDocuments/` = guidance only. `SourceDocuments/OlderIdeas/` = legacy reference; do NOT edit or delete, do NOT reuse its mechanics.
- All mechanics from source docs are discarded; world facts (money, social class, wealth/status, exposure, humanity types) stay canon.
- Base system: Pathfinder 2e Remaster (ORC). Never reproduce PF text; cite `[Book p.#]` and document only changes/new material. Conventions in `AISummary/00_RulesFoundation.md`.
- Keep `AISummary/` files compressed and AI-oriented; update them when design decisions change canon.
- Standard terms: Aither, Neither, Zone, Neithercrete, Arclean.

## Repository Structure (5-Pillar Layout)
- `AISummary/` — **AI Information:** compressed canon summaries, rules foundation, design briefs, and priority queue.
- `World/` — **World Information (Non-Rules Setting):** history, geopolitics, society, law, New Avalon, and setting maps/schematics (`World/images/`).
- `Classes/` — **Humanoid Class Information:** `Core/` (15 PC/NPC classes), `Archetypes/`, `NPC/` (5 civilian classes), and `_templates/` (excluded from printable builds).
- `Rules/` — **Player Rules & Equipment:** `01_CharacterCreation/`, `02_SkillsAndFeats/`, `03_CoreSystems/`, `04_EquipmentAndTech/` (includes `images/` tactical diagrams), `05_MountsAndRetainers/`, and `_drafts/` (working concepts & dev roadmaps).
- `CreatureCodex/` — **Storyteller Adversaries, NPCs & Creature Templates:** `01_CreatureCodex.md`, `02_NPCs.md`, and `Templates/` (9 modular creature classes & adaptation flaw templates).
- `Tools/` — Automation, printable DOCX book generator (`Tools/build_printable_books.py`, building 4 player-focused books + `Clockwork_design.docx` from `<!-- design:start/end -->` and `<!-- storyteller:start/end -->` tags), 2-page primer builder (`Tools/build_players_primer.py`), class worksheet builder (`Tools/build_class_templates.py`), linter (`Tools/lint_repo.py`), and `testing/` (`combat_sim` & playtest examples).
- `rpg_developer/` — Human maintainer & onboarding documentation (`rpg_developer/DEVELOPER_GUIDE.md`).
- `Output/` — Dated printable exports (e.g., `Output/dateYYYYMMDD/*.docx`).

## Class & Actor Tiers (PC, NPC, Creature Class)
- **Universal Base Framework:** Core classes (`Classes/Core/`) are intended for **PCs, NPCs, and Adversaries** alike to use.
- **NPC Classes Subcategory (`Classes/NPC/`):**
  - Designed for weaker civilian/support archetypes (e.g., Commoner, Craftsman, Laborer, Professional, Sailor (Air & Sea)) to flesh out the world.
  - Signifies that in most campaigns, they lack sufficient flexibility in abilities and scope of use to make a viable PC.
  - **Power Scaling & Player Intent:** Kept **a few levels weaker** than standard PC/NPC classes so they fulfill background/civic roles without crowding out full classes, and specifically to ensure players do not become too focused on playing them (can be powered up by the GM if needed).
- **Creature Class Subcategory (`CreatureCodex/Templates/`):**
  - If more powerful adversaries, wild beasts, or engineered abominations are required outside the normal humanoid class framework, they are added under **Creature Class** (`CreatureCodex/Templates/`).
