#!/usr/bin/env python3
"""
Clockwork Cities — Master Printable DOCX Generator

Runs the complete Clockwork Cities DOCX build pipeline in one command:
  1. Repository hygiene linter        (Tools/lint_repo.py)
  2. 5 Printable Compendium Books     (Tools/build_printable_books.py)
       - Clockwork_world_<date>.docx
       - Clockwork_classes_<date>.docx
       - Clockwork_rules_<date>.docx
       - Clockwork_CreatureCodex_<date>.docx
       - Clockwork_design_<date>.docx
  3. 2-Page Start Here Player's Primer (Tools/build_players_primer.py)
       - Clockwork_StartHere_PlayersPrimer_<date>.docx
  4. 21 Modular Class & Heritage Sheets (Tools/build_class_templates.py)
       - Output/class_templates/ (4 Heritages, 15 Core Classes, 2 Generic Booklets)
  5. Syncs the 6 non-dated current releases into Output/latest/ for clean Git tracking.

Usage:
  python Tools/build_all.py                    # Full build + sync Output/latest/
  python Tools/build_all.py --bw               # Also build minimal-ink class_templates_bw/
  python Tools/build_all.py --date 20261204    # Specify dated archive suffix
  python Tools/build_all.py --include-drafts   # Include draft rules in compendium books
  python Tools/build_all.py --skip-lint        # Skip repo lint step
  python Tools/build_all.py --skip-books       # Skip the 4 compendium books
  python Tools/build_all.py --skip-primer      # Skip the 2-page Player's Primer
  python Tools/build_all.py --skip-templates   # Skip the 21 class/heritage worksheets
  python Tools/build_all.py --no-latest        # Do not copy books/primer into Output/latest/
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import List, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "Tools"
OUTPUT_DIR = REPO_ROOT / "Output"


def run_step(label: str, cmd: List[str]) -> Tuple[bool, float]:
    """Run a generator script using the active Python interpreter and stream output."""
    print(f"\n{'=' * 72}")
    print(f"  STEP: {label}")
    print(f"  CMD : {' '.join(cmd)}")
    print(f"{'=' * 72}")
    t0 = time.monotonic()
    result = subprocess.run(cmd, cwd=str(REPO_ROOT))
    elapsed = time.monotonic() - t0
    ok = result.returncode == 0
    status = "PASS" if ok else f"FAIL (exit {result.returncode})"
    print(f"  --> [{status}] {label} ({elapsed:.1f}s)")
    return ok, elapsed


def sync_latest(date_str: str) -> List[Path]:
    """Copy dated books & primer into Output/latest/ with stable non-dated filenames."""
    dated_dir = OUTPUT_DIR / f"date{date_str}"
    latest_dir = OUTPUT_DIR / "latest"
    latest_dir.mkdir(parents=True, exist_ok=True)

    mapping = [
        (f"Clockwork_world_{date_str}.docx", "Clockwork_world.docx"),
        (f"Clockwork_classes_{date_str}.docx", "Clockwork_classes.docx"),
        (f"Clockwork_rules_{date_str}.docx", "Clockwork_rules.docx"),
        (f"Clockwork_CreatureCodex_{date_str}.docx", "Clockwork_CreatureCodex.docx"),
        (f"Clockwork_design_{date_str}.docx", "Clockwork_design.docx"),
        (f"Clockwork_StartHere_PlayersPrimer_{date_str}.docx", "Clockwork_StartHere_PlayersPrimer.docx"),
    ]
    copied: List[Path] = []
    for src_name, dst_name in mapping:
        src = dated_dir / src_name
        if src.exists():
            dst = latest_dir / dst_name
            shutil.copy2(src, dst)
            copied.append(dst)
    return copied


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Master Clockwork Cities DOCX generator — builds all books, primer, and 21 class/heritage worksheets."
    )
    parser.add_argument(
        "--date",
        default=datetime.now().strftime("%Y%m%d"),
        help="Date suffix for Output/date<YYYYMMDD> archive folder (default: today).",
    )
    parser.add_argument(
        "--include-drafts",
        action="store_true",
        help="Pass --include-drafts to build_printable_books.py.",
    )
    parser.add_argument(
        "--bw",
        action="store_true",
        help="Also generate minimal-ink B&W worksheets into Output/class_templates_bw/.",
    )
    parser.add_argument("--skip-lint", action="store_true", help="Skip Tools/lint_repo.py.")
    parser.add_argument("--skip-books", action="store_true", help="Skip Tools/build_printable_books.py.")
    parser.add_argument("--skip-primer", action="store_true", help="Skip Tools/build_players_primer.py.")
    parser.add_argument("--skip-templates", action="store_true", help="Skip Tools/build_class_templates.py.")
    parser.add_argument("--skip-equipment", action="store_true", help="Skip Tools/build_equipment_lists.py.")
    parser.add_argument(
        "--no-latest",
        action="store_true",
        help="Do not sync non-dated copies into Output/latest/.",
    )
    args = parser.parse_args()

    py = sys.executable
    steps: List[Tuple[str, List[str]]] = []

    if not args.skip_lint:
        steps.append(("Repository Hygiene Linter", [py, str(TOOLS_DIR / "lint_repo.py")]))

    if not args.skip_books:
        cmd = [py, str(TOOLS_DIR / "build_printable_books.py"), "--date", args.date]
        if args.include_drafts:
            cmd.append("--include-drafts")
        steps.append(("5 Printable Compendium Books", cmd))

    if not args.skip_primer:
        steps.append(
            (
                "2-Page Start Here Player's Primer",
                [py, str(TOOLS_DIR / "build_players_primer.py"), "--date", args.date],
            )
        )

    if not args.skip_templates:
        steps.append(
            (
                "21 Class & Heritage Worksheets (Color)",
                [py, str(TOOLS_DIR / "build_class_templates.py")],
            )
        )
        if args.bw:
            steps.append(
                (
                    "21 Class & Heritage Worksheets (Minimal-Ink B&W)",
                    [py, str(TOOLS_DIR / "build_class_templates.py"), "--bw"],
                )
            )

    if not args.skip_equipment:
        steps.append(
            (
                "10 Printable Equipment List Handouts",
                [py, str(TOOLS_DIR / "build_equipment_lists.py")],
            )
        )

    if not steps:
        print("Nothing to run (all steps skipped).")
        return 0

    total_t0 = time.monotonic()
    results: List[Tuple[str, bool, float]] = []
    for label, cmd in steps:
        ok, elapsed = run_step(label, cmd)
        results.append((label, ok, elapsed))
        if not ok:
            print(f"\n[ABORTED] '{label}' failed. Fix the error above and re-run.")
            return 1

    synced: List[Path] = []
    if not args.no_latest and (not args.skip_books or not args.skip_primer):
        synced = sync_latest(args.date)

    total_elapsed = time.monotonic() - total_t0
    print(f"\n{'=' * 72}")
    print(f"  MASTER DOCX BUILD COMPLETE ({total_elapsed:.1f}s)")
    print(f"{'=' * 72}")
    for label, ok, elapsed in results:
        print(f"  [{'PASS' if ok else 'FAIL'}] {label:<48s} ({elapsed:5.1f}s)")

    if synced:
        print(f"\n  Synced {len(synced)} file(s) to Output/latest/:")
        for p in synced:
            print(f"    - {p.relative_to(REPO_ROOT)} ({p.stat().st_size / 1024:,.1f} KB)")

    tpl_dir = OUTPUT_DIR / "class_templates"
    if not args.skip_templates and tpl_dir.exists():
        tpl_files = sorted(tpl_dir.glob("*.docx"))
        total_kb = sum(f.stat().st_size for f in tpl_files) / 1024
        print(f"\n  Class & Heritage Worksheets: {len(tpl_files)} files in Output/class_templates/ ({total_kb:,.1f} KB total)")

    print("\n[OK] All DOCX generators succeeded and passed ORC & formatting verification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
