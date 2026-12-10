#!/usr/bin/env python3
"""
Clockwork Cities — Repository Health & Hygiene Linter

Fast, standard-library-only verification script for AI-assisted authoring sessions.
Checks:
  1. Hardcoded local file:/// URIs (Windows/macOS/Linux path & username leaks)
  2. Broken relative Markdown links (ignoring fenced & inline code examples)
  3. Tab-corrupted LaTeX and unexpected control characters in Markdown
  4. Canonical spelling drift ('Aether', 'Nether') in authored content
  5. Pre-Remaster OGL / competitor / Paizo Reserved Setting leaks in book pillars
  6. Balanced audience tags (<!-- design:start/end --> & <!-- storyteller:start/end -->)
  7. Status Options by Edge Cost table parity across SocialClassAndCorruptionRules.md, 03_SocialClasses.md, feats.md & ResourcesAndWealth.md
  8. Core class parity across Classes/Core/ and combat_sim/
  9. Optional combat_sim JSON template schema validation (--validate-sim)

Usage:
  python Tools/lint_repo.py                 # Run all checks (parity issues = warnings)
  python Tools/lint_repo.py --strict        # Treat warnings (e.g. tool parity) as failures
  python Tools/lint_repo.py --validate-sim  # Also run combat_sim/validate_templates.py
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]

SCAN_DIRS = [
    "World",
    "Classes",
    "Rules",
    "CreatureCodex",
    "AISummary",
    "rpg_developer",
    "Tools",
]

BOOK_PILLAR_DIRS = [
    "World",
    "Classes",
    "Rules",
    "CreatureCodex",
]

LOCAL_URI_RE = re.compile(r"file:///(?:[a-z]:/Users/|Users/|home/)", re.I)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CORRUPTED_LATEX_RE = re.compile(r"(?:^|[^a-zA-Z\\])(?:ext\{|imes\b|ceil\$|floor\$|rac\{)")
SPELLING_DRIFT_RE = re.compile(r"\b(Aether|Nether)\b")

# Files that intentionally document forbidden spellings/URIs as examples
URI_EXEMPT_FILES = {
    "rpg_developer/CHANGELOG.md",
    "Tools/README.md",
}
SPELLING_EXEMPT_FILES = {
    "rpg_developer/DEVELOPER_GUIDE.md",
    "rpg_developer/CHANGELOG.md",
    "AISummary/00_RulesFoundation.md",
}

OGL_AND_IP_PATTERNS: Dict[str, re.Pattern[str]] = {
    "OGL 'Flat-Footed' (use 'Off-Guard')": re.compile(r"\bflat-footed\b", re.I),
    "OGL 'Attack of Opportunity' (use 'Reactive Strike')": re.compile(r"\battack of opportunity\b", re.I),
    "OGL 'Bag of Holding' (use 'Spacious Pouch')": re.compile(r"\bbag of holding\b", re.I),
    "OGL 'Magic Missile' (use 'Force Barrage')": re.compile(r"\bmagic missile\b", re.I),
    "OGL Alignment (removed in Remaster)": re.compile(
        r"\b(?:lawful|chaotic)\s+(?:good|evil|neutral)\b|\bneutral\s+(?:good|evil)\b", re.I
    ),
    "OGL 'Ability Score(s)' (use 'Attribute(s)')": re.compile(r"\bability scores?\b", re.I),
    "OGL 'Spell School' (removed in Remaster)": re.compile(r"\bspell schools?\b", re.I),
    "OGL Legacy Spell Names": re.compile(r"\b(?:true strike|produce flame|magic weapon)\b", re.I),
    "OGL/Legacy Ancestries": re.compile(r"\b(?:drow|aasimar|tiefling|fetchling)\b", re.I),
    "Competitor trademark ('D&D' / 'Dungeons & Dragons')": re.compile(r"\b(?:D&D|Dungeons\s*&\s*Dragons)\b", re.I),
    "Paizo Reserved Setting ('Golarion' / 'Absalom' / deities)": re.compile(
        r"\b(Golarion|Absalom|Abadar|Iomedae|Pharasma|Sarenrae|Asmodeus|Desna|Torag|Calistria)\b", re.I
    ),
}


def iter_markdown_files(dirs: List[str], skip_underscore: bool = False) -> List[Path]:
    found: List[Path] = []
    for folder in dirs:
        root = REPO_ROOT / folder
        if not root.exists():
            continue
        for md in sorted(root.rglob("*.md"), key=lambda p: p.as_posix().lower()):
            rel_parts = md.relative_to(REPO_ROOT).parts
            if any(part.startswith(".") for part in rel_parts):
                continue
            if skip_underscore and any(part.startswith("_") for part in rel_parts):
                continue
            found.append(md)
    return found


def strip_code_blocks_and_spans(text: str) -> str:
    """Remove fenced code blocks and inline code spans while preserving line numbers."""
    lines = text.splitlines()
    out: List[str] = []
    in_fence = False
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            out.append("")
            continue
        if in_fence:
            out.append("")
            continue
        # Strip inline backtick spans on the line
        out.append(re.sub(r"`[^`]+`", "", line))
    return "\n".join(out)


def check_local_uris(files: List[Path]) -> List[str]:
    errors: List[str] = []
    for md in files:
        rel = md.relative_to(REPO_ROOT).as_posix()
        if rel in URI_EXEMPT_FILES:
            continue
        for idx, line in enumerate(md.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if LOCAL_URI_RE.search(line):
                errors.append(f"{rel}:{idx} — hardcoded local file:/// URI")
    return errors


def check_broken_links(files: List[Path]) -> List[str]:
    errors: List[str] = []
    for md in files:
        rel = md.relative_to(REPO_ROOT).as_posix()
        cleaned = strip_code_blocks_and_spans(md.read_text(encoding="utf-8", errors="replace"))
        for idx, line in enumerate(cleaned.splitlines(), 1):
            for match in MD_LINK_RE.finditer(line):
                target = match.group(1).strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "#", "file://")):
                    continue
                target_path = target.split("#", 1)[0].strip()
                if not target_path:
                    continue
                resolved = (md.parent / target_path).resolve()
                if not resolved.exists():
                    errors.append(f"{rel}:{idx} — broken relative link -> {target}")
    return errors


def check_latex_and_controls(files: List[Path]) -> List[str]:
    errors: List[str] = []
    for md in files:
        rel = md.relative_to(REPO_ROOT).as_posix()
        cleaned = strip_code_blocks_and_spans(md.read_text(encoding="utf-8", errors="replace"))
        for idx, line in enumerate(cleaned.splitlines(), 1):
            if any(ord(ch) < 32 and ch not in ("\t", "\n", "\r") for ch in line):
                errors.append(f"{rel}:{idx} — unexpected control character")
            if "\t" in line and ("$" in line or "ext{" in line or "imes" in line):
                errors.append(f"{rel}:{idx} — literal tab inside math/LaTeX")
            elif CORRUPTED_LATEX_RE.search(line):
                errors.append(f"{rel}:{idx} — corrupted LaTeX escape (missing backslash)")
    return errors


def check_spelling_drift(files: List[Path]) -> List[str]:
    errors: List[str] = []
    for md in files:
        rel = md.relative_to(REPO_ROOT).as_posix()
        if rel in SPELLING_EXEMPT_FILES:
            continue
        cleaned = strip_code_blocks_and_spans(md.read_text(encoding="utf-8", errors="replace"))
        for idx, line in enumerate(cleaned.splitlines(), 1):
            m = SPELLING_DRIFT_RE.search(line)
            if m:
                errors.append(f"{rel}:{idx} — non-canonical spelling '{m.group(1)}' (use Aither/Neither)")
    return errors


def check_ogl_and_ip(book_files: List[Path]) -> List[str]:
    errors: List[str] = []
    for md in book_files:
        rel = md.relative_to(REPO_ROOT).as_posix()
        text = md.read_text(encoding="utf-8", errors="replace")
        for label, pat in OGL_AND_IP_PATTERNS.items():
            for m in pat.finditer(text):
                line_no = text.count("\n", 0, m.start()) + 1
                errors.append(f"{rel}:{line_no} — {label}: '{m.group(0)}'")
    return errors


AUDIENCE_TAG_RE = re.compile(r"<!--\s*(design|storyteller):(start|end)\s*-->", re.I)


def check_audience_tags(files: List[Path]) -> List[str]:
    """Ensure every <!-- design:start/end --> and <!-- storyteller:start/end --> tag is balanced."""
    errors: List[str] = []
    for md in files:
        rel = md.relative_to(REPO_ROOT).as_posix()
        text = strip_code_blocks_and_spans(md.read_text(encoding="utf-8", errors="replace"))
        stack: List[Tuple[str, int]] = []
        for idx, line in enumerate(text.splitlines(), 1):
            for m in AUDIENCE_TAG_RE.finditer(line):
                tag = m.group(1).lower()
                kind = m.group(2).lower()
                if kind == "start":
                    if stack:
                        open_tag, open_ln = stack[-1]
                        errors.append(
                            f"{rel}:{idx} — nested <!-- {tag}:start --> inside open <!-- {open_tag}:start --> (line {open_ln})"
                        )
                    stack.append((tag, idx))
                else:
                    if not stack:
                        errors.append(f"{rel}:{idx} — unexpected <!-- {tag}:end --> without matching start")
                    else:
                        open_tag, open_ln = stack.pop()
                        if open_tag != tag:
                            errors.append(
                                f"{rel}:{idx} — mismatched <!-- {tag}:end --> for <!-- {open_tag}:start --> (line {open_ln})"
                            )
        for open_tag, open_ln in stack:
            errors.append(f"{rel}:{open_ln} — unclosed <!-- {open_tag}:start --> (missing <!-- {open_tag}:end -->)")
    return errors


STATUS_PARITY_FILES = [
    "Rules/03_CoreSystems/SocialClassAndCorruptionRules.md",
    "World/03_SocialClasses.md",
    "Rules/02_SkillsAndFeats/feats.md",
]
EDGE_COST_HDR_RE = re.compile(r"^####\s+Edge Cost\s+(\d+)\s*$")


def _parse_edge_cost_status_tables(md_path: Path) -> Dict[int, List[Tuple[str, str, str]]]:
    """Extract {edge_cost: [(name, start_status, status_range), ...]} from Edge Cost 0–9 tables."""
    tables: Dict[int, List[Tuple[str, str, str]]] = {}
    current_cost: int | None = None
    for line in md_path.read_text(encoding="utf-8", errors="replace").splitlines():
        stripped = line.strip()
        m = EDGE_COST_HDR_RE.match(stripped)
        if m:
            current_cost = int(m.group(1))
            tables[current_cost] = []
            continue
        if stripped.startswith("#"):
            current_cost = None
            continue
        if current_cost is not None and stripped.startswith("|"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) >= 3:
                if cells[0].lower() == "name" or set(cells[0].replace("-", "").replace(":", "").strip()) == set():
                    continue
                name = re.sub(r"\s+", " ", cells[0])
                start = cells[1].strip("` ")
                rng = cells[2].strip("` ")
                tables[current_cost].append((name, start, rng))
    return tables


def check_status_table_parity() -> List[str]:
    """Verify Status Options by Edge Cost tables stay in sync across canonical docs."""
    errors: List[str] = []
    parsed: Dict[str, Dict[int, List[Tuple[str, str, str]]]] = {}
    for rel in STATUS_PARITY_FILES:
        path = REPO_ROOT / rel
        if not path.exists():
            errors.append(f"{rel} — missing canonical Status table file")
            continue
        parsed[rel] = _parse_edge_cost_status_tables(path)
        missing_costs = [c for c in range(10) if c not in parsed[rel] or not parsed[rel][c]]
        if missing_costs:
            errors.append(f"{rel} — missing Edge Cost table(s): {', '.join(map(str, missing_costs))}")

    base_rel = STATUS_PARITY_FILES[0]
    if base_rel in parsed:
        base_tables = parsed[base_rel]
        for rel in STATUS_PARITY_FILES[1:]:
            if rel not in parsed:
                continue
            for cost in range(10):
                b_rows = base_tables.get(cost, [])
                o_rows = parsed[rel].get(cost, [])
                if b_rows != o_rows:
                    errors.append(
                        f"{rel} — Edge Cost {cost} table differs from {base_rel} "
                        f"({len(o_rows)} row(s) vs {len(b_rows)} row(s))"
                    )

        # Verify ResourcesAndWealth.md covers every Starting Status (0–90) listed in the canonical table
        res_path = REPO_ROOT / "Rules" / "03_CoreSystems" / "ResourcesAndWealth.md"
        if res_path.exists():
            res_text = res_path.read_text(encoding="utf-8", errors="replace")
            res_statuses = set(
                re.findall(r"^\|\s*\*\*(\d+)\*\*\s*\|\s*(\d+)\s*\|", res_text, flags=re.M)
            )
            res_status_map = {s: int(c) for s, c in res_statuses}
            for cost, rows in base_tables.items():
                for name, start, _rng in rows:
                    if start not in res_status_map:
                        errors.append(
                            f"Rules/03_CoreSystems/ResourcesAndWealth.md — Starting Social Resource Table missing Status '{start}' (used by {name})"
                        )
                    elif res_status_map[start] != cost:
                        errors.append(
                            f"Rules/03_CoreSystems/ResourcesAndWealth.md — Status '{start}' has Edge Cost {res_status_map[start]}, expected {cost} (used by {name})"
                        )
    return errors


def check_class_tool_parity() -> List[str]:
    warnings: List[str] = []
    core_dir = REPO_ROOT / "Classes" / "Core"
    if not core_dir.exists():
        return warnings
    core_classes = sorted(p.stem for p in core_dir.glob("*.md") if not p.stem.startswith("_"))

    sim_dir = REPO_ROOT / "Tools" / "testing" / "combat_sim"
    if sim_dir.exists():
        sim_names = [p.name.lower().replace("_", "") for p in sim_dir.rglob("*.json")]
        missing_sim = [c for c in core_classes if not any(c.lower() in s for s in sim_names)]
        if missing_sim:
            warnings.append(
                f"Tools/testing/combat_sim/ templates missing {len(missing_sim)} Core class(es): {', '.join(missing_sim)}"
            )
    return warnings


def check_aisummary_size(max_words: int = 3500) -> List[str]:
    """Warn if any modular AISummary/World/*.md brief bloats past the soft word cap."""
    warnings: List[str] = []
    world_summary_dir = REPO_ROOT / "AISummary" / "World"
    if not world_summary_dir.exists():
        return warnings
    for md in sorted(world_summary_dir.glob("*.md")):
        words = len(md.read_text(encoding="utf-8", errors="replace").split())
        if words > max_words:
            rel = md.relative_to(REPO_ROOT).as_posix()
            warnings.append(f"{rel} is {words:,} words (soft cap: {max_words:,}) — push full prose to World/ or Rules/")
    return warnings


def run_sim_validation() -> Tuple[bool, str]:
    validator = REPO_ROOT / "Tools" / "testing" / "combat_sim" / "validate_templates.py"
    if not validator.exists():
        return False, "Tools/testing/combat_sim/validate_templates.py not found."
    res = subprocess.run([sys.executable, str(validator)], capture_output=True, text=True)
    summary = (res.stdout or res.stderr).strip().splitlines()
    tail = " | ".join(summary[-3:]) if summary else f"exit code {res.returncode}"
    return res.returncode == 0, tail


def print_section(title: str, items: List[str], kind: str = "FAIL") -> None:
    if not items:
        print(f"[PASS] {title}")
        return
    print(f"[{kind}] {title} ({len(items)} issue(s)):")
    for item in items[:25]:
        print(f"  - {item}")
    if len(items) > 25:
        print(f"  ... and {len(items) - 25} more")


def main() -> None:
    parser = argparse.ArgumentParser(description="Lint Clockwork Cities repository Markdown, links, ORC hygiene, and tool parity.")
    parser.add_argument("--strict", action="store_true", help="Fail with non-zero exit code on warnings as well as errors.")
    parser.add_argument("--validate-sim", action="store_true", help="Also run Tools/testing/combat_sim/validate_templates.py.")
    args = parser.parse_args()

    all_md = iter_markdown_files(SCAN_DIRS, skip_underscore=False)
    book_md = iter_markdown_files(BOOK_PILLAR_DIRS, skip_underscore=True)
    print(f"Scanning {len(all_md)} Markdown files ({len(book_md)} printable book chapters)...\n")

    error_checks = [
        ("Hardcoded local file:/// URIs", check_local_uris(all_md)),
        ("Broken relative Markdown links", check_broken_links(all_md)),
        ("Tab-corrupted LaTeX & control characters", check_latex_and_controls(all_md)),
        ("Canonical spelling (Aither / Neither)", check_spelling_drift(all_md)),
        ("Book-pillar OGL & Paizo Reserved Setting hygiene", check_ogl_and_ip(book_md)),
        ("Balanced audience tags (design / storyteller)", check_audience_tags(all_md)),
        ("Status Options by Edge Cost parity across canonical docs", check_status_table_parity()),
    ]

    total_errors = 0
    for title, issues in error_checks:
        print_section(title, issues, kind="FAIL")
        total_errors += len(issues)

    parity_warnings = check_class_tool_parity()
    print_section("Core class parity across Classes/Core & combat_sim", parity_warnings, kind="WARN")
    size_warnings = check_aisummary_size()
    print_section("AISummary/World/ modular brief size cap (<= 3,500 words)", size_warnings, kind="WARN")
    total_warnings = len(parity_warnings) + len(size_warnings)

    if args.validate_sim:
        ok, tail = run_sim_validation()
        if ok:
            print(f"[PASS] Combat simulator JSON template validation ({tail})")
        else:
            print(f"[FAIL] Combat simulator JSON template validation ({tail})")
            total_errors += 1

    print(f"\nSummary: {total_errors} error(s), {total_warnings} warning(s).")
    if total_errors > 0 or (args.strict and total_warnings > 0):
        sys.exit(1)


if __name__ == "__main__":
    main()
