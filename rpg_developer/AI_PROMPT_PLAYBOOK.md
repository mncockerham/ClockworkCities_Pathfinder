# Clockwork Cities Pathfinder — AI Prompt Playbook

> **Purpose:** Copy-paste prompt recipes for working effectively with AI assistants in this repository—especially after a multi-month break. Each recipe scopes the AI to the right pillar, enforces PF2e Remaster citation rules, and keeps `AISummary/` synchronized.

---

## 1. Starting a Focused Session (Pick One Pillar)

### Working on World & Setting (`World/`)
> We are working **only** in the `World/` pillar today. Read `AISummary/WorldSummary.md` and `World/<FILE>.md` first. Keep all additions descriptive and lore-focused (no mechanical DCs, stat blocks, or PF2e rules crunch—those belong in `Rules/`). Use standard terms (`Aither`, `Neither`, `Zone`, `Neithercrete`, `Arclean`). Here is what I want to expand or revise: **[describe task]**.

### Working on Classes (`Classes/`)
> We are working **only** in the `Classes/` pillar today. Read `AISummary/00_RulesFoundation.md`, `AISummary/30_ClassEnvironments.md`, and `Classes/<SUBFOLDER>/<CLASS>.md`. Never reproduce PF2e Remaster rulebook text—cite `[Book p.#]` and tag entries as `Unchanged`, `Modified`, `Replaced`, `Removed`, or `New`. Respect strict PF2e bonus stacking (`Circumstance`, `Item`, `Status`). Here is what I want to change: **[describe task]**.

### Working on Rules, Equipment & Adversaries (`Rules/`)
> We are working **only** in the `Rules/` pillar today. Read `AISummary/00_RulesFoundation.md` and `Rules/<SUBFOLDER>/<FILE>.md`. Follow the 3-tier decision hierarchy (Fun > Theme > Realism) and remember: non-combat rules are descriptive; combat rules are exact. If this is experimental, place it in `Rules/_drafts/` rather than canon folders. Here is what I want to work on: **[describe task]**.

---

## 2. Adding a Brand-New Class, Archetype, or Creature Class

> I want to create a new **[Core Class / NPC Class / Creature Class / Archetype]** named **[Name]**.
> 1. Read `AISummary/00_RulesFoundation.md`, `AISummary/30_ClassEnvironments.md`, and `Classes/_templates/ClassTemplate.md`.
> 2. Read 1–2 existing classes in `Classes/<Core|NPC|Creature>/` to match exact formatting, tables, and Social Skill (`Understanding`) tier conventions.
> 3. Draft the new file in `Classes/<Core|NPC|Creature>/<Name>.md` using `[Book p.#]` citations without copying PF2e text.
> 4. Check whether `Rules/02_SkillsAndFeats/Skills.md` or `Rules/02_SkillsAndFeats/feats.md` also need an entry.

---

## 3. Canon & Consistency Audit (Great After a Break or Big Edit)

> Audit `World/` and `Rules/` against `AISummary/` for drift or contradictions—especially around **[topic, e.g., Social Classes / Healing / NeitherTeck / Spire Weapon Laws]**.
> List every discrepancy with exact file links and line numbers, and recommend which file should be the single source of truth before making any edits.

---

## 4. Combat Balance Check (`Tools/testing/combat_sim/`)

> Read `Tools/testing/combat_sim/TESTING_REFERENCE.md`. After our changes to **[Class or Mechanic]**, update the relevant JSON templates in `Tools/testing/combat_sim/`, run `python Tools/testing/combat_sim/validate_templates.py`, and run a quick benchmark comparing **[Class A]** vs **[Class B / Creatures]** across Levels 1, 5, and 10. Summarize win rates, resource burn, and any tuning recommendations.

---

## 5. Exporting Printable Books (`Output/`)

> Rebuild the printable `.docx` book(s) for **[world / classes / rules / all]** into `Output/date<YYYYMMDD>/` using `Tools/build_printable_books.py`, and verify there are zero unparsed Markdown tables, zero raw LaTeX strings, zero raw `[!ALERT]` tags, and zero broken images.

---

## 6. End-of-Session / Pre-Break Wrap-Up (Run Before Stepping Away)

> We're wrapping up this session. Please:
> 1. Update the relevant `AISummary/*.md` file(s) with any canon changes we finalized today.
> 2. Update `AISummary/ActivePriorityQueue.md` with any open decisions or next steps so I can pick right back up after a break.
> 3. Add a brief entry to `rpg_developer/DESIGN_DECISIONS_LOG.md` if we made any non-obvious rule decisions, and add a summary bullet to `rpg_developer/CHANGELOG.md`.
> 4. Run `python Tools/build_printable_books.py --book <world|classes|rules|all>` if player-facing files changed.
> 5. Check `git status` and suggest a clean commit message (do not commit unless I ask).

