#!/usr/bin/env python3
"""
Clockwork Cities — Master Equipment List Generator

Generates the standalone printable EquipmentList.docx into Output/latest/
and its dated reference markdown snapshot EquipmentList.md into Output/dateYYYYMMDD/
from Rules/04_EquipmentAndTech/MasterEquipmentList.md (with Generic_ExpeditionPriceList.md
appended as an expedition pricing appendix).
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Tuple

TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOLS_DIR.parent
MASTER_MD = REPO_ROOT / "Rules" / "04_EquipmentAndTech" / "MasterEquipmentList.md"
ATTACHMENTS_MD = REPO_ROOT / "Rules" / "04_EquipmentAndTech" / "MasterAttachmentsList.md"
EXPEDITION_MD = REPO_ROOT / "Rules" / "04_EquipmentAndTech" / "EquipmentLists" / "Generic_ExpeditionPriceList.md"
LATEST_DIR = REPO_ROOT / "Output" / "latest"

sys.path.insert(0, str(TOOLS_DIR))
from build_class_templates import (  # noqa: E402
    PALETTES,
    add_banner,
    add_compact_table,
    add_section_bar,
    clean_md,
    new_worksheet_doc,
)


def parse_markdown_sections(md_text: str) -> Tuple[str, List[str], List[Tuple[str, List[str], List[List[str]]]]]:
    """Parse a markdown file into (title, intro_bullets, [(section_title, headers, rows), ...])."""
    title = "Master Equipment List"
    intro: List[str] = []
    sections: List[Tuple[str, List[str], List[List[str]]]] = []

    cur_title: str | None = None
    cur_headers: List[str] = []
    cur_rows: List[List[str]] = []

    for raw in md_text.splitlines():
        line = raw.strip()
        if line.startswith("# ") and not line.startswith("## "):
            if title == "Master Equipment List":
                title = clean_md(line[2:])
            continue
        if line.startswith("## "):
            if cur_title is not None and cur_rows:
                sections.append((cur_title, cur_headers, cur_rows))
            cur_title = clean_md(line[3:])
            cur_headers = []
            cur_rows = []
            continue
        if cur_title is None:
            if line.startswith("- ") or line.startswith("> "):
                note = clean_md(line.lstrip("-> ").strip())
                if note:
                    intro.append(note)
        elif line.startswith("|"):
            cells = [clean_md(c.strip()) for c in line.strip("|").split("|")]
            if not cells or all(set(c) <= set("-: ") for c in cells if c):
                continue
            if not cur_headers:
                cur_headers = cells
            else:
                cur_rows.append(cells)

    if cur_title is not None and cur_rows:
        sections.append((cur_title, cur_headers, cur_rows))

    return title, intro, sections


def column_widths_for(headers: List[str]) -> Tuple[List[float], Tuple[int, ...], Tuple[int, ...]]:
    """Return (col_widths_in, bold_cols, center_cols) totaling ~7.70 in for compact landscape/letter layout."""
    n = len(headers)
    h_lower = [h.lower() for h in headers]

    # 6-column Weapons / Armor / Defensive: Min Status | Level | Item | Damage/AC | Cost | Info
    if n == 6 and "min status" in h_lower[0]:
        return [0.60, 0.42, 1.85, 0.90, 0.65, 3.28], (0, 2), (0, 1, 3, 4)

    # 5-column Clockwork / Normal / Universal Track
    if n == 5 and "min status" in h_lower[0]:
        return [0.62, 0.45, 2.00, 0.75, 3.88], (0, 2), (0, 1, 3)

    if n == 5 and h_lower[0] == "level" and "category" in h_lower[1]:
        return [0.42, 1.55, 1.85, 0.72, 3.16], (0, 2), (0, 3)

    if n == 5 and h_lower[0] == "level":
        return [0.50, 1.85, 1.85, 1.75, 1.75], (0,), (0,)

    if n == 5:
        return [2.15, 0.90, 0.95, 1.15, 2.55], (0,), (1, 2, 3)

    if n == 4:
        return [2.00, 1.10, 1.10, 3.50], (0,), (1, 2)

    if n == 3:
        return [1.80, 1.20, 4.70], (0,), (1,)

    w = round(7.70 / max(n, 1), 2)
    return [w] * n, (0,), ()


def build_equipment_outputs(date_str: str) -> Tuple[Path, Path]:
    """Build Output/latest/EquipmentList.docx and Output/dateYYYYMMDD/EquipmentList.md."""
    parts = [MASTER_MD.read_text(encoding="utf-8").strip()]
    if ATTACHMENTS_MD.exists():
        parts.append(ATTACHMENTS_MD.read_text(encoding="utf-8").strip())
    if EXPEDITION_MD.exists():
        parts.append(EXPEDITION_MD.read_text(encoding="utf-8").strip())
    combined_md = "\n\n---\n\n".join(parts) + "\n"

    # 1. Write dated .md reference snapshot
    md_dir = REPO_ROOT / "Output" / f"date{date_str}"
    md_dir.mkdir(parents=True, exist_ok=True)
    out_md = md_dir / "EquipmentList.md"
    out_md.write_text(combined_md, encoding="utf-8")

    # 2. Render printable DOCX into Output/latest/EquipmentList.docx
    pal = PALETTES["color"]
    title, intro, sections = parse_markdown_sections(combined_md)
    doc = new_worksheet_doc(pal, top_in=0.35, bottom_in=0.35, side_in=0.40)

    subtitle = (
        "5 Master Store Lists (Weapons, Armor, Defensive, Clockwork, Normal) | "
        "(Status OR Class) + Character Level >= Item Level | Status 40 Base Cost (x1.5 per +5 Status)"
    )
    add_banner(doc, title.upper(), subtitle, pal)

    for sec_title, headers, rows in sections:
        if not rows:
            continue
        add_section_bar(doc, sec_title, pal, space_before=3.5)
        widths, bold_cols, center_cols = column_widths_for(headers)
        ncols = len(headers)
        norm_rows = [(r + [""] * ncols)[:ncols] for r in rows]
        add_compact_table(
            doc,
            headers,
            norm_rows,
            widths,
            pal,
            font_pt=6.8,
            pad_v=11,
            bold_cols=bold_cols,
            center_cols=center_cols,
        )

    LATEST_DIR.mkdir(parents=True, exist_ok=True)
    out_docx = LATEST_DIR / "EquipmentList.docx"
    doc.save(str(out_docx))
    return out_docx, out_md


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build EquipmentList.docx (Output/latest/) and EquipmentList.md (Output/dateYYYYMMDD/)."
    )
    parser.add_argument(
        "--date",
        default=datetime.now().strftime("%Y%m%d"),
        help="Date suffix for Output/date<YYYYMMDD>/EquipmentList.md (default: today).",
    )
    args = parser.parse_args()

    out_docx, out_md = build_equipment_outputs(args.date)
    print(f"  [SAVED] {out_docx} ({out_docx.stat().st_size / 1024:,.1f} KB)")
    print(f"  [SAVED MD] {out_md} ({out_md.stat().st_size / 1024:,.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
