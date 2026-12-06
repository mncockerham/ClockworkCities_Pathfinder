#!/usr/bin/env python3
"""
Clockwork Cities — Printable Equipment List Handout Generator

Generates 10 printable player Equipment List handouts (ItemList_01.docx .. ItemList_10.docx)
into Output/equipment_lists/ from Rules/04_EquipmentAndTech/EquipmentLists/ItemList_*.md.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.shared import Inches

TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOLS_DIR.parent
LISTS_DIR = REPO_ROOT / "Rules" / "04_EquipmentAndTech" / "EquipmentLists"
OUT_DIR = REPO_ROOT / "Output" / "equipment_lists"

sys.path.insert(0, str(TOOLS_DIR))
from build_class_templates import (  # noqa: E402
    PALETTES,
    add_banner,
    add_compact_table,
    add_section_bar,
    clean_md,
    new_worksheet_doc,
)


def parse_item_list(md_path: Path) -> Tuple[str, List[str], Dict[str, List[List[str]]], List[str]]:
    """Parse an ItemList_XX.md file into title, intro notes, category tables, and consumables."""
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    title = md_path.stem
    notes: List[str] = []
    tables: Dict[str, List[List[str]]] = {"Offensive": [], "Defensive": [], "Other": []}
    consumables: List[str] = []

    section = "header"
    for raw in lines:
        line = raw.strip()
        if line.startswith("# "):
            title = clean_md(line[2:])
            continue
        if line.startswith("## Offensive"):
            section = "Offensive"
            continue
        if line.startswith("## Defensive"):
            section = "Defensive"
            continue
        if line.startswith("## Other"):
            section = "Other"
            continue
        if line.startswith("## Consumables"):
            section = "Consumables"
            continue
        if line.startswith("## "):
            section = clean_md(line[3:])
            tables.setdefault(section, [])
            continue

        if section == "header" and line.startswith(">"):
            note = clean_md(line.lstrip("> ").strip())
            if note:
                notes.append(note)
        elif section in tables and line.startswith("|"):
            cells = [clean_md(c.strip()) for c in line.strip("|").split("|")]
            if len(cells) >= 3 and cells[0] and cells[0].lower() not in ("quality", "item") and not set(cells[0]) <= set("-:"):
                tables[section].append(cells)
        elif section == "Consumables" and line.startswith("- "):
            consumables.append(clean_md(line[2:]))

    return title, notes, tables, consumables


def build_handout(md_path: Path, out_dir: Path) -> Path:
    """Render one ItemList_XX.md into a printable DOCX handout."""
    pal = PALETTES["color"]
    title, notes, tables, consumables = parse_item_list(md_path)

    doc = new_worksheet_doc(pal, top_in=0.35, bottom_in=0.35, side_in=0.40)
    subtitle = " | ".join(notes) if notes else "Choose items from this list or any lower list up to your slot Quality (1-10)."
    add_banner(doc, title.upper(), subtitle, pal)

    for cat, rows in tables.items():
        if not rows:
            continue
        if cat in ("Offensive", "Defensive", "Other"):
            label = {
                "Offensive": "1. Offensive (Sorted by Quality 1 -> 10)",
                "Defensive": "2. Defensive (1 Item in Base Defence: Armor OR Shield OR Reactive Defense)",
                "Other": "3. Other (Utility / Apparatus — OR 2nd Offensive / 2nd Defensive Item)",
            }[cat]
            add_section_bar(doc, label, pal, space_before=3.0)
            add_compact_table(
                doc,
                ["Q", "Item", "Key Stats & Notes"],
                [r[:3] for r in rows],
                [0.45, 2.55, 4.70],
                pal,
                font_pt=7.0,
                pad_v=12,
                bold_cols=(0, 1),
                center_cols=(0,),
            )
        else:
            add_section_bar(doc, cat, pal, space_before=3.0)
            ncols = len(rows[0])
            if ncols >= 5:
                widths = [2.25, 0.90, 0.95, 1.15, 2.45]
                hdrs = ["Item", "Mundane", "+1", "+1 Str / Res", "Notes"]
                add_compact_table(doc, hdrs, [r[:5] for r in rows], widths, pal, font_pt=6.7, pad_v=12, bold_cols=(0,))
            elif ncols == 4:
                widths = [2.40, 1.35, 1.25, 2.70]
                hdrs = ["Item", "Typical Cost", "Bulk", "Notes"]
                add_compact_table(doc, hdrs, [r[:4] for r in rows], widths, pal, font_pt=6.8, pad_v=12, bold_cols=(0,))
            else:
                add_compact_table(
                    doc,
                    ["Item", "Typical Cost", "Notes"],
                    [r[:3] for r in rows],
                    [2.50, 1.40, 3.80],
                    pal,
                    font_pt=6.8,
                    pad_v=12,
                    bold_cols=(0,),
                )

    if consumables:
        add_section_bar(doc, "4. Consumables (For Consumables Slots)", pal, space_before=3.0)
        c_rows = [[c] for c in consumables]
        add_compact_table(
            doc,
            ["Available Consumables & Single-Use Items"],
            c_rows,
            [7.70],
            pal,
            font_pt=6.9,
            pad_v=12,
        )

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{md_path.stem}.docx"
    doc.save(str(out_path))
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Build 10 printable Equipment List DOCX handouts.")
    parser.add_argument("--out", default=str(OUT_DIR), help="Output directory (default: Output/equipment_lists).")
    args = parser.parse_args()

    out_dir = Path(args.out)
    md_files = sorted(LISTS_DIR.glob("ItemList_*.md")) + sorted(LISTS_DIR.glob("Generic_*.md"))
    if not md_files:
        print(f"[ERROR] No ItemList_*.md files found in {LISTS_DIR}")
        return 1

    built: List[Path] = []
    for md in md_files:
        p = build_handout(md, out_dir)
        built.append(p)
        print(f"  [PASS] {p.name:<20s} ({p.stat().st_size / 1024:5.1f} KB)")

    print(f"\n[OK] Built {len(built)} Equipment List handout(s) in {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
