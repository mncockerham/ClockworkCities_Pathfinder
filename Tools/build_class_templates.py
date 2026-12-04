#!/usr/bin/env python3
"""
Clockwork Cities (E10 + Capstone Mastery) — Printable Class & Heritage Worksheet Builder

Parses canonical Markdown directly and generates print-ready, low-cognitive-load,
fillable DOCX working sheets into Output/class_templates/ so players can build
characters at ANY level (Lv 1–10 + Capstone), level up cleanly, and transfer every
stat straight onto a traditional character sheet:

  - 4 Heritage Feat Sheets (strict 2 pages / 1 double-sided sheet each):
      Heritage_HalfElf.docx, Heritage_Human.docx, Heritage_Orc.docx, Heritage_Dwarf.docx
      (Page 1: Base Stats + Pick Boxes + Universal + ALL Lv 1 Feats;
       Page 2: ALL Lv 5, Lv 9 & Capstone Feats + Exposure/Passing Reminder)
  - 15 Core Class Build Worksheets (strict 2 pages / 1 double-sided sheet each):
      Class_<Name>.docx
      (Page 1: Never-truncated structured Chassis & Proficiencies, Attribute Boost Grid,
               Lv 1–10 + Capstone Progression with Social Advancement & Lv 1 Cls Feat blanks,
               and Sheet-Transfer Math strip;
       Page 2: Subclass selector + Individual ☐-checkbox Class Feats Menu)
  - 2 Shared Generic Reference Booklets:
      Generic_Feats_and_Edges.docx
        (Social Status 0–100 Base Resources & Edge Costs, 12-Pt Edges, Higher-Level Start &
         Sheet Transfer Guide, General Feats grouped strictly by Lv 1 / Lv 3 / Lv 7 / Capstone
         with full summaries, and Allowed Archetypes)
      Generic_Skills_and_Understanding.docx
        (Background Quick Rule, 25 Core Skills w/ T/E/M/L boxes, All Victorian Skill Feats
         from feats.md §4.C, Fillable Understanding Tracker, and 7 Institutional Sectors)

Usage:
  python Tools/build_class_templates.py                     # Build all 21 DOCX files (color)
  python Tools/build_class_templates.py --bw                # Minimal-ink B&W edition
  python Tools/build_class_templates.py --only classes      # Only build the 15 class worksheets
  python Tools/build_class_templates.py --only heritages    # Only build the 4 heritage sheets
  python Tools/build_class_templates.py --only generic      # Only build the 2 generic booklets
  python Tools/build_class_templates.py --class Soldier     # Rebuild a single class worksheet
"""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import docx
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

REPO_ROOT = Path(__file__).resolve().parents[1]
CLASSES_CORE_DIR = REPO_ROOT / "Classes" / "Core"
ANCESTRIES_MD = REPO_ROOT / "Rules" / "01_CharacterCreation" / "AncestriesAndHeritages.md"
FEATS_MD = REPO_ROOT / "Rules" / "02_SkillsAndFeats" / "feats.md"
SKILLS_REF_MD = REPO_ROOT / "Rules" / "02_SkillsAndFeats" / "MasterSkillsReference.md"
RESOURCES_MD = REPO_ROOT / "Rules" / "03_CoreSystems" / "ResourcesAndWealth.md"
ARCHETYPES_MD = REPO_ROOT / "Classes" / "Archetypes" / "ArchetypeCatalog.md"

ORC_FOOTER_TEXT = (
    "Clockwork Cities (E10 + Capstone) — Original Content © 2026 | "
    "Mechanics licensed under ORC License (TX 9-307-067; azoralaw.com/orclicense) | "
    "Unofficial supplement; not affiliated with Paizo Inc."
)

# ---------------------------------------------------------------------------
# PALETTES (Victorian Navy/Brass light-tint OR Minimal-Ink B&W)
# ---------------------------------------------------------------------------
PALETTES = {
    "color": {
        "primary": "1B2A4A",
        "accent": "7A3E1D",
        "subhdr": "2E4A62",
        "tint_bg": "F2F5F9",
        "alt_row": "F7F9FC",
        "border": "B8C4D4",
        "body": RGBColor(0x1F, 0x24, 0x29),
        "muted": RGBColor(0x4E, 0x5A, 0x6B),
        "primary_rgb": RGBColor(0x1B, 0x2A, 0x4A),
        "banner_text": RGBColor(0xFF, 0xFF, 0xFF),
        "th_text": RGBColor(0xFF, 0xFF, 0xFF),
    },
    "bw": {
        "primary": "222222",
        "accent": "444444",
        "subhdr": "E6E6E6",
        "tint_bg": "F5F5F5",
        "alt_row": "F9F9F9",
        "border": "888888",
        "body": RGBColor(0x11, 0x11, 0x11),
        "muted": RGBColor(0x44, 0x44, 0x44),
        "primary_rgb": RGBColor(0x11, 0x11, 0x11),
        "banner_text": RGBColor(0xFF, 0xFF, 0xFF),
        "th_text": RGBColor(0x11, 0x11, 0x11),
    },
}

# Social Advancement levels per E10 Social Tier (Classes/Core/*.md + Skills.md)
SOCIAL_TRACK_LEVELS: Dict[int, List[int]] = {
    1: [2, 3, 4, 6, 7, 8, 10],  # 7 advancements (Noble, Merchant, GreyMarketeer)
    2: [2, 4, 6, 8, 10],        # 5 advancements (Scholar, Rake)
    3: [3, 5, 8, 10],           # 4 advancements (Officer, Chirurgeon, ClockworkEngineer — canon Skills.md §3)
    4: [3, 6, 9],               # 3 advancements (Soldier, Pugilist, Scout, Marksman, WarRider, Rifleman, Survivor)
}

CLASS_SOCIAL_TIER: Dict[str, int] = {
    "Noble": 1, "Merchant": 1, "GreyMarketeer": 1,
    "Scholar": 2, "Rake": 2,
    "Officer": 3, "Chirurgeon": 3, "ClockworkEngineer": 3,
    "Soldier": 4, "Pugilist": 4, "Scout": 4, "Marksman": 4,
    "WarRider": 4, "ClockworkRifleman": 4, "Survivor": 4,
}

AP_TIER_LOOKUP = {
    "ClockworkEngineer": "Tier 3 (+2 Base; +1 at Lv 4, 8, 10)",
    "Scholar": "Tier 2 (+1 Base; +1 at Lv 5, 10)",
    "Chirurgeon": "Tier 2 (+1 Base; +1 at Lv 5, 10; 0-AP Drones)",
    "ClockworkRifleman": "Tier 2 (+1 Base; +1 at Lv 5, 10; -1/-2/-3 Ranged AP)",
    "GreyMarketeer": "Tier 2 (+1 Base; +1 at Lv 5, 10)",
    "Merchant": "Influence (+1 Base; +1 at Lv 6, 10)",
    "Noble": "Influence (+1 Base; +1 at Lv 6, 10)",
    "Officer": "Tier 1 (+0 Base; +1 at Lv 6, 10)",
    "Scout": "Tier 1 (+0 Base; +1 at Lv 6, 10)",
    "Survivor": "Tier 1 (+0 Base; +1 at Lv 6, 10)",
    "Soldier": "Tier 0 (+0 Base; +1 at Lv 10)",
    "Pugilist": "Tier 0 (+0 Base; +1 at Lv 10)",
    "Rake": "Tier 0 (+0 Base; +1 at Lv 10)",
    "Marksman": "Tier 0 (+0 Base; +1 at Lv 10; All Feats 0 AP)",
    "WarRider": "Tier 0 (+0 Base; +1 at Lv 10; All Feats 0 AP)",
}

# ---------------------------------------------------------------------------
# TEXT / MARKDOWN / LATEX SANITIZER
# ---------------------------------------------------------------------------
ACTION_TAG_MAP = {
    "[one-action]": "[1A]",
    "[two-actions]": "[2A]",
    "[three-actions]": "[3A]",
    "[reaction]": "[R]",
    "[free-action]": "[F]",
}


def clean_md(text: str, max_len: Optional[int] = None) -> str:
    """Convert inline Markdown, LaTeX, HTML <br>, and action tags into crisp print text."""
    if not text:
        return ""
    s = text.replace("\t", " ")
    s = re.sub(r"<br\s*/?>", "; ", s, flags=re.I)
    for k, v in ACTION_TAG_MAP.items():
        s = s.replace(k, v)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)

    def _clean_math(m: re.Match[str]) -> str:
        inner = m.group(1)
        inner = re.sub(r"\\text\{([^}]*)\}", r"\1", inner)
        inner = re.sub(r"\\textbf\{([^}]*)\}", r"\1", inner)
        inner = re.sub(r"\\mathbf\{([^}]*)\}", r"\1", inner)
        inner = re.sub(r"\\lfloor\s*", "floor(", inner)
        inner = re.sub(r"\s*\\rfloor", ")", inner)
        inner = re.sub(r"\\lceil\s*", "ceil(", inner)
        inner = re.sub(r"\s*\\rceil", ")", inner)
        inner = inner.replace(r"\times", "×").replace(r"\le", "≤").replace(r"\ge", "≥")
        inner = inner.replace(r"\rightarrow", "→").replace(r"\to", "→")
        inner = re.sub(r"\\tfrac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", inner)
        inner = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", inner)
        inner = inner.replace("{", "").replace("}", "")
        return inner.strip()

    s = re.sub(r"\$\$([^$]+)\$\$", _clean_math, s)
    s = re.sub(r"\$([^$]+)\$", _clean_math, s)
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r";\s*;", ";", s)
    if max_len and len(s) > max_len:
        cut = s[: max_len - 1].rsplit(" ", 1)[0].rstrip(".,;:")
        s = cut + "…"
    return s


def parse_md_table(lines: List[str]) -> Tuple[List[str], List[List[str]]]:
    tbl_lines = [ln.strip() for ln in lines if ln.strip().startswith("|")]
    if len(tbl_lines) < 2:
        return [], []
    headers = [c.strip() for c in tbl_lines[0].strip("|").split("|")]
    rows: List[List[str]] = []
    for ln in tbl_lines[2:]:
        if re.match(r"^\|[\s:\-|]+\|$", ln):
            continue
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        rows.append(cells[: len(headers)])
    return headers, rows


def extract_first_table_after(text: str, heading_pattern: str) -> Tuple[List[str], List[List[str]]]:
    m = re.search(heading_pattern, text, re.M | re.I)
    if not m:
        return [], []
    tail = text[m.end() :]
    tbl_lines: List[str] = []
    in_tbl = False
    for line in tail.splitlines():
        st = line.strip()
        if st.startswith("|"):
            in_tbl = True
            tbl_lines.append(st)
        elif in_tbl:
            break
        elif st.startswith("## "):
            break
    return parse_md_table(tbl_lines)


def split_section(text: str, heading_regex: str) -> str:
    m = re.search(heading_regex, text, re.M | re.I)
    if not m:
        return ""
    hashes = m.group(0).lstrip().split()[0]
    level = len(hashes)
    tail = text[m.end() :]
    next_h = re.search(rf"^#{{1,{level}}}\s+", tail, re.M)
    return tail[: next_h.start()] if next_h else tail


# ---------------------------------------------------------------------------
# DOCX STYLING HELPERS
# ---------------------------------------------------------------------------
def set_cell_shading(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag.endswith("shd"):
            tcPr.remove(child)
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_margins(cell, top: int = 20, bottom: int = 20, left: int = 50, right: int = 50) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag.endswith("tcMar"):
            tcPr.remove(child)
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color_hex: str, sz: str = "4") -> None:
    tblPr = table._tbl.tblPr
    for child in list(tblPr):
        if child.tag.endswith("tblBorders"):
            tblPr.remove(child)
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
            f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
            f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
            f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
            f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
            f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
            f"</w:tblBorders>"
        )
    )


def prevent_row_split(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def repeat_header_row(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def set_col_widths(table, widths_inches: List[float]) -> None:
    table.autofit = False
    for row in table.rows:
        for idx, w in enumerate(widths_inches):
            if idx < len(row.cells):
                row.cells[idx].width = Inches(w)


def new_worksheet_doc(pal: Dict[str, Any], top_in: float = 0.34, bottom_in: float = 0.34, side_in: float = 0.40) -> docx.Document:
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11.0)
    sec.top_margin = Inches(top_in)
    sec.bottom_margin = Inches(bottom_in)
    sec.left_margin = Inches(side_in)
    sec.right_margin = Inches(side_in)
    sec.footer_distance = Inches(0.16)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(7.8)
    normal.font.color.rgb = pal["body"]
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(1.2)
    normal.paragraph_format.line_spacing = 1.04

    ftr = sec.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.paragraph_format.space_before = Pt(0)
    fp.paragraph_format.space_after = Pt(0)
    fr = fp.add_run(ORC_FOOTER_TEXT)
    fr.font.name = "Calibri"
    fr.font.size = Pt(6.4)
    fr.font.color.rgb = pal["muted"]
    return doc


def add_banner(doc: docx.Document, title: str, subtitle: str, pal: Dict[str, Any], width_in: float = 7.70) -> None:
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, pal["primary"], sz="6")
    cell = tbl.cell(0, 0)
    cell.width = Inches(width_in)
    set_cell_shading(cell, pal["primary"])
    set_cell_margins(cell, top=38, bottom=38, left=85, right=85)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0.5)
    r1 = p.add_run(title)
    r1.bold = True
    r1.font.name = "Calibri"
    r1.font.size = Pt(11.5)
    r1.font.color.rgb = pal["banner_text"]
    if subtitle:
        p2 = cell.add_paragraph()
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(0)
        r2 = p2.add_run(subtitle)
        r2.font.name = "Calibri"
        r2.font.size = Pt(7.3)
        r2.font.color.rgb = pal["banner_text"]


def add_section_bar(doc: docx.Document, label: str, pal: Dict[str, Any], space_before: float = 3.0) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(1.2)
    p.paragraph_format.keep_with_next = True
    pPr = p._p.get_or_add_pPr()
    pPr.append(
        parse_xml(
            f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="8" w:space="1" w:color="{pal["accent"]}"/></w:pBdr>'
        )
    )
    r = p.add_run(label.upper())
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(8.2)
    r.font.color.rgb = pal["primary_rgb"]


def add_compact_table(
    doc: docx.Document,
    headers: List[str],
    rows: List[List[str]],
    widths: List[float],
    pal: Dict[str, Any],
    font_pt: float = 7.2,
    pad_v: int = 18,
    bold_cols: Tuple[int, ...] = (0,),
    center_cols: Tuple[int, ...] = (),
) -> None:
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, pal["border"], sz="4")

    hdr_row = tbl.rows[0]
    repeat_header_row(hdr_row)
    prevent_row_split(hdr_row)
    for ci, h in enumerate(headers):
        c = hdr_row.cells[ci]
        set_cell_shading(c, pal["subhdr"])
        set_cell_margins(c, top=pad_v + 3, bottom=pad_v + 3, left=42, right=42)
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = c.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        if ci in center_cols:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(font_pt)
        r.font.color.rgb = pal["th_text"]

    for ri, row_vals in enumerate(rows):
        row = tbl.rows[ri + 1]
        prevent_row_split(row)
        bg = pal["alt_row"] if ri % 2 == 1 else None
        for ci, val in enumerate(row_vals):
            c = row.cells[ci]
            if bg:
                set_cell_shading(c, bg)
            set_cell_margins(c, top=pad_v, bottom=pad_v, left=42, right=42)
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.02
            if ci in center_cols:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(font_pt)
            r.font.color.rgb = pal["body"]
            if ci in bold_cols:
                r.bold = True

    set_col_widths(tbl, widths)


def add_two_col_feat_menu(
    doc: docx.Document,
    items: List[Tuple[str, str, str, str]],
    pal: Dict[str, Any],
    font_pt: float = 6.8,
    pad_v: int = 14,
    max_summary: Optional[int] = 95,
    headers: Tuple[str, str] = ("Feats Menu (Part A)", "Feats Menu (Part B)"),
    total_width: float = 7.70,
) -> None:
    """Render (level, name, tag, summary) feats in a clean 2-column checkbox table."""
    half = (len(items) + 1) // 2
    left_items = items[:half]
    right_items = items[half:]
    rows_count = max(len(left_items), len(right_items))
    if rows_count == 0:
        return

    tbl = doc.add_table(rows=1 + rows_count, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, pal["border"], sz="4")

    hdr = tbl.rows[0]
    repeat_header_row(hdr)
    prevent_row_split(hdr)
    for ci, title in enumerate(headers):
        c = hdr.cells[ci]
        set_cell_shading(c, pal["subhdr"])
        set_cell_margins(c, top=pad_v + 3, bottom=pad_v + 3, left=46, right=46)
        p = c.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(title)
        r.bold = True
        r.font.size = Pt(font_pt + 0.3)
        r.font.color.rgb = pal["th_text"]

    for ri in range(rows_count):
        row = tbl.rows[ri + 1]
        prevent_row_split(row)
        bg = pal["alt_row"] if ri % 2 == 1 else None
        for ci, bucket in enumerate((left_items, right_items)):
            c = row.cells[ci]
            if bg:
                set_cell_shading(c, bg)
            set_cell_margins(c, top=pad_v, bottom=pad_v, left=46, right=46)
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.02
            if ri < len(bucket):
                lvl, fname, tag, summary = bucket[ri]
                r_box = p.add_run(f"☐ [{lvl}] {fname}")
                r_box.bold = True
                r_box.font.size = Pt(font_pt)
                r_box.font.color.rgb = pal["primary_rgb"]
                if tag:
                    r_tag = p.add_run(f" {tag}")
                    r_tag.font.size = Pt(font_pt - 0.3)
                    r_tag.font.color.rgb = pal["muted"]
                if summary:
                    s_short = clean_md(summary, max_len=max_summary)
                    r_sum = p.add_run(f" — {s_short}")
                    r_sum.font.size = Pt(font_pt)
                    r_sum.font.color.rgb = pal["body"]

    set_col_widths(tbl, [total_width / 2.0, total_width / 2.0])


# ---------------------------------------------------------------------------
# LOAD CUSTOM CLASS FEAT SUMMARIES FROM feats.md §5 (for individual feat notes)
# ---------------------------------------------------------------------------
def load_custom_class_feat_summaries() -> Dict[str, str]:
    """Build a normalized lookup of custom/setting feat names -> concise summary from feats.md §5."""
    feats_text = FEATS_MD.read_text(encoding="utf-8", errors="replace")
    sec5 = split_section(feats_text, r"^##\s+5\.\s+Custom & Modified Class Feats")
    lookup: Dict[str, str] = {}
    for line in sec5.splitlines():
        st = line.strip()
        m = re.match(r"^-\s*\*\*([^*—–:(]+)(?:\s*[—–-][^*]+)?:\*\*\s*(.+)", st)
        if m:
            key = clean_md(m.group(1)).lower()
            lookup[key] = clean_md(m.group(2), max_len=90)
        elif st.startswith("|"):
            cells = [c.strip() for c in st.strip("|").split("|")]
            if len(cells) >= 4 and not cells[0].startswith(("-", ":", "Level")):
                key = clean_md(cells[1]).lower()
                if key:
                    lookup[key] = clean_md(cells[-1], max_len=90)
    return lookup


# ---------------------------------------------------------------------------
# 1. PARSE & BUILD THE 4 HERITAGE FEAT SHEETS (STRICT LV 1 ON P1 / LV 5+ ON P2)
# ---------------------------------------------------------------------------
HERITAGE_CONFIGS = [
    ("HalfElf", "Half-Elf (Zone-Strider / Moon-Touched)", r"^### Heritage 2: Half-Elf", r"^### D\. Half-Elf"),
    ("Human", "Human (Upper Neither / Sunborn)", r"^### Heritage 3: Human", r"^### B\. Human"),
    ("Orc", "Orc (Lower Neither / Shadow-Born)", r"^### Heritage 4: Orc", r"^### C\. Orc"),
    ("Dwarf", "Dwarf (Lightless / Subterranean)", r"^### Heritage 5: Dwarf", r"^### E\. Dwarf"),
]


def parse_heritage_profile(anc_text: str, heading_re: str) -> Dict[str, Any]:
    sec = split_section(anc_text, heading_re)
    flavor = ""
    fields: Dict[str, str] = {}
    features: List[str] = []
    in_features = False
    for line in sec.splitlines():
        st = line.strip()
        if not st or st == "---":
            continue
        if not flavor and st.startswith("*") and st.endswith("*"):
            flavor = clean_md(st.strip("*"))
            continue
        if st.startswith("- **Heritage Features:**"):
            in_features = True
            continue
        if in_features and st.startswith("- **"):
            features.append(clean_md(st[2:], max_len=160))
        elif not in_features and st.startswith("- **"):
            m = re.match(r"-\s*\*\*([^*:]+):\*\*\s*(.*)", st)
            if m:
                fields[m.group(1).strip()] = clean_md(m.group(2))
        elif not in_features and st.startswith("- ") and "Environmental & Dietary Shift" in fields:
            extra = clean_md(st[2:])
            fields["Environmental & Dietary Shift"] = (fields["Environmental & Dietary Shift"] + " " + extra).strip()
    return {"flavor": flavor, "fields": fields, "features": features}


def parse_feats_md_table(feats_text: str, heading_re: str) -> List[Tuple[str, str, str, str]]:
    _, rows = extract_first_table_after(feats_text, heading_re)
    out: List[Tuple[str, str, str, str]] = []
    for r in rows:
        if len(r) < 4:
            continue
        lvl = clean_md(r[0]).replace("Capstone (was 13)", "Cap").replace("Capstone (was 17)", "Cap").replace("Capstone", "Cap")
        name = clean_md(r[1])
        tag = clean_md(r[2])
        summary = clean_md(r[3])
        if name:
            out.append((lvl, name, f"({tag})" if tag else "", summary))
    return out


def build_heritage_sheets(out_dir: Path, pal: Dict[str, Any]) -> List[Path]:
    anc_text = ANCESTRIES_MD.read_text(encoding="utf-8", errors="replace")
    feats_text = FEATS_MD.read_text(encoding="utf-8", errors="replace")
    universal_feats = parse_feats_md_table(feats_text, r"^### A\. Universal Human")
    built: List[Path] = []

    for key, display_name, prof_re, feat_re in HERITAGE_CONFIGS:
        prof = parse_heritage_profile(anc_text, prof_re)
        h_feats = parse_feats_md_table(feats_text, feat_re)
        lv1_feats = [f for f in h_feats if f[0] == "1"]
        later_feats = [f for f in h_feats if f[0] != "1"]
        short_name = display_name.split(" (")[0]

        doc = new_worksheet_doc(pal, top_in=0.33, bottom_in=0.33, side_in=0.40)
        # ====================== PAGE 1: LEVEL 1 CREATION (NO FLIP NEEDED!) ======================
        add_banner(
            doc,
            f"CLOCKWORK CITIES — HERITAGE WORKSHEET: {display_name.upper()}",
            "Page 1 = Complete Level 1 Creation (Base Stats, Universal Feats & ALL 1st-Level Heritage Feats)  |  Page 2 = Leveling Up (Lv 5, Lv 9 & Capstone)",
            pal,
        )

        add_section_bar(doc, "1. Base Humanity Stats & Heritage Features (Copy to Character Sheet)", pal, space_before=2.5)
        hp_note = "10 HP (Orc Cellular Density)" if key == "Orc" else "8 HP (Standard Humanity)"
        info_rows = [
            ["Ancestry Chassis", f"{hp_note} | Medium | Speed 25 ft | Two Free Attribute Boosts (+1 each) | Languages: Arclean + 1/INT"],
            ["Native Stratum & Diet", f"{prof['fields'].get('Native Atmospheric Layer', '')} — Diet: {prof['fields'].get('Native Diet', '')}"],
            ["Vision & Shift", f"{prof['fields'].get('Vision', 'Standard')} | {clean_md(prof['fields'].get('Environmental & Dietary Shift', ''), max_len=190)}"],
        ]
        for idx, fline in enumerate(prof["features"][:3], 1):
            info_rows.append([f"Heritage Feature {idx}", fline])
        add_compact_table(doc, ["Trait", "Clockwork Cities Rules"], info_rows, [1.45, 6.25], pal, font_pt=7.0, pad_v=14, bold_cols=(0,))

        add_section_bar(doc, "2. Character Ancestry Feat Picks (Fill In)", pal, space_before=2.5)
        pick_rows = [
            ["Lv 1 Ancestry Feat:", "____________________________", "Lv 5 Ancestry Feat:", "____________________________"],
            ["Lv 9 Ancestry Feat:", "____________________________", "Capstone Mastery Feat:", "____________________________"],
        ]
        add_compact_table(doc, ["Slot", "Chosen Feat", "Slot", "Chosen Feat"], pick_rows, [1.30, 2.55, 1.45, 2.40], pal, font_pt=7.2, pad_v=16, bold_cols=(0, 2))

        add_section_bar(doc, f"3. Universal Human Feats (Available to All Heritages — {len(universal_feats)} Feats)", pal, space_before=2.5)
        u_rows = [[f"☐ {lvl}", fname, tag.strip("()"), clean_md(summ, max_len=115)] for lvl, fname, tag, summ in universal_feats]
        add_compact_table(doc, ["Lv", "Feat Name", "Source", "Mechanical Benefit"], u_rows, [0.50, 1.70, 0.95, 4.55], pal, font_pt=6.8, pad_v=13, bold_cols=(1,), center_cols=(0,))

        # ALL 1st-level heritage feats stay together on Page 1!
        add_section_bar(doc, f"4. All 1st-Level {short_name} Feats ({len(lv1_feats)} Choices — Pick at Level 1)", pal, space_before=2.5)
        f_pt_p1 = 6.4 if len(lv1_feats) >= 13 else 6.8
        m_sum_p1 = 76 if len(lv1_feats) >= 13 else 95
        add_two_col_feat_menu(doc, lv1_feats, pal, font_pt=f_pt_p1, pad_v=11, max_summary=m_sum_p1, headers=("1st-Level Feats (Part A)", "1st-Level Feats (Part B)"))

        # ====================== PAGE 2: LEVELING UP (LV 5, LV 9, CAPSTONE) ======================
        doc.add_page_break()
        add_banner(
            doc,
            f"{display_name.upper()} — LEVEL-UP HERITAGE FEATS (LV 5, LV 9 & CAPSTONE)",
            "Check ☐ chosen feats as you level up and record them on Page 1. Deep-Water Fish (150+ ft) = 0 Food Shift for Strata 1–4.",
            pal,
        )
        add_section_bar(doc, f"5. Higher-Level {short_name} Feats — Levels 5, 9 & Capstone Mastery ({len(later_feats)} Choices)", pal, space_before=3.0)
        f_pt_p2 = 6.9 if len(later_feats) <= 18 else 6.6
        m_sum_p2 = 105 if len(later_feats) <= 18 else 90
        add_two_col_feat_menu(doc, later_feats, pal, font_pt=f_pt_p2, pad_v=14, max_summary=m_sum_p2, headers=("Lv 5 / Lv 9 / Capstone (Part A)", "Lv 5 / Lv 9 / Capstone (Part B)"))

        add_section_bar(doc, "6. Quick Exposure, Passing & Cross-Heritage Reminder", pal, space_before=3.5)
        rem_rows = [
            ["Total Shift Formula", "Total Shift = Air Shift (0–5) + Food Shift (0.5 steps). Score 0–1.5 = 100% healing; 2.0–3.5 = 50%; 4.0–5.0 = 25%; 5.5+ = daily necrosis."],
            ["Visual Passing", "~20% overlap between adjacent Strata (Half-Elf ↔ Human ↔ Orc); PCs default to seamless adjacent passing unless chosen otherwise."],
            ["Cross-Heritage Note", "Half-Elves may also pick non-biological Human or High Elf cultural feats; blurred-heritage Humans may pick Expanded Adaptability feats."],
        ]
        add_compact_table(doc, ["Rule", "Summary"], rem_rows, [1.50, 6.20], pal, font_pt=7.0, pad_v=15, bold_cols=(0,))

        out_path = out_dir / f"Heritage_{key}.docx"
        doc.save(str(out_path))
        built.append(out_path)
    return built


# ---------------------------------------------------------------------------
# 2. PARSE & BUILD THE 15 CORE CLASS 2-PAGE WORKSHEETS (ZERO TRUNCATION!)
# ---------------------------------------------------------------------------
def _extract_structured_profs(raw_profs: str) -> Dict[str, str]:
    """Split raw Initial Proficiencies text into crisp, never-truncated fields."""
    cleaned = clean_md(raw_profs)
    out = {"perc": "", "saves": "", "skills": "", "attacks": "", "defenses": "", "class_dc": ""}

    # Split on canonical field labels (handles both '; • Label:' and '; Label:' cleanly)
    header_re = re.compile(
        r"(?:^|[;•]\s*)(Perception|Saving Throws|Saves|Skills(?:\s*&\s*[^:]+)?|Attacks|Defenses|Class DC|Analytical Defense|Neither-Bio Resonance|All Enemy Effects Trigger Saves)\s*:\s*",
        re.I,
    )
    matches = list(header_re.finditer(cleaned))
    sections: Dict[str, str] = {}
    for idx, m in enumerate(matches):
        key = m.group(1).strip().lower()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(cleaned)
        val = cleaned[start:end].strip(" ;.•")
        sections[key] = val

    for k, v in sections.items():
        if k == "perception" and not out["perc"]:
            out["perc"] = v.split(";")[0].strip(" .")
        elif k in ("saves", "saving throws") and not out["saves"]:
            sv = re.sub(r"Fortitude:\s*", "Fort ", v, flags=re.I)
            sv = re.sub(r"Reflex:\s*", "Ref ", sv, flags=re.I)
            sv = re.sub(r"Will:\s*", "Will ", sv, flags=re.I)
            sv = sv.replace("Fortitude", "Fort").replace("Reflex", "Ref")
            out["saves"] = sv.strip(" ;.")
        elif k.startswith("skills") and not out["skills"]:
            out["skills"] = v.rstrip(".")
        elif k == "attacks" and not out["attacks"]:
            atk = re.sub(r";\s*see\s+[^)]+", "", v, flags=re.I)
            out["attacks"] = atk.strip(" ;.")
        elif k == "defenses" and not out["defenses"]:
            out["defenses"] = v.rstrip(".")
        elif k == "class dc" and not out["class_dc"]:
            out["class_dc"] = v.rstrip(".")

    # Fallback for inline "Fortitude: X, Reflex: Y, Will: Z" without a "Saves:" label
    if not out["saves"]:
        m_sav = re.search(r"(Fortitude:[^;.•]+(?:,\s*Reflex:[^;.•]+)?(?:,\s*Will:[^;.•]+)?)", cleaned, re.I)
        if m_sav:
            sv = re.sub(r"Fortitude:\s*", "Fort ", m_sav.group(1), flags=re.I)
            sv = re.sub(r"Reflex:\s*", "Ref ", sv, flags=re.I)
            sv = re.sub(r"Will:\s*", "Will ", sv, flags=re.I)
            out["saves"] = sv.strip(" ;.")
    return out


def _condense_resources(raw_res: str) -> str:
    """Turn verbose resource modifier sentence into crisp, never-truncated chips."""
    s = clean_md(raw_res)
    s = re.sub(r"^Modifies your Social Class resource baseline(?:\s*by)?\s*:?\s*", "", s, flags=re.I)
    # Strip any leaked relative markdown paths like (../../Rules/04_EquipmentAndTech/EquipmentCatalog.md §8)
    s = re.sub(r"\(\.\./[^)]*EquipmentCatalog\.md[^)]*\)", "(EquipmentCatalog §8)", s)
    s = re.sub(r"\.\./[^\s)]+", "", s)
    # Trim trailing commentary after numeric modifiers
    s = re.split(
        r"(?:,\s*(?:providing|supporting|funding|covering|reflecting|enabling|giving|adding|helping)\b|\.\s+(?:Reflects|Gives|In frontier|Mandatory Ranged Slot)\b)",
        s,
        maxsplit=1,
        flags=re.I,
    )[0]
    # Re-append concise Mandatory Ranged Slot reminder if present in source
    if "mandatory ranged slot" in raw_res.lower():
        s = s.rstrip(" .;") + " (-1 Eq Slot if carrying no ranged weapon)"
    return re.sub(r"\s+", " ", s).strip(" .;")


def _condense_understanding(raw_soc: str, stem: str) -> str:
    """Extract exact starting Understanding pool + Auto sectors + Social Track levels (zero truncation!)."""
    s = clean_md(raw_soc)
    tier = CLASS_SOCIAL_TIER.get(stem, 4)
    lvls = ", ".join(str(x) for x in SOCIAL_TRACK_LEVELS[tier])

    m_pool = re.search(r"Total Starting Pool[^:]*:\s*([^;.•]+)", s, re.I)
    pool = m_pool.group(1).strip() if m_pool else "2 Auto + Class Base + CHA"
    pool = re.sub(r"\(min 1 selectable[^)]*\)?", "(min 1)", pool)

    # Extract automatic broad group names (stop cleanly before Selectable/Narrow/bullet boundaries)
    m_auto = re.search(
        r"2 Automatic Broad Entries:\s*(.+?)(?:\.\s*-\s*|\bSelectable Starting\b|\bNarrow Aspect\b|;|•|$)",
        s,
        re.I,
    )
    auto_str = ""
    if m_auto:
        raw_auto = re.sub(r"\([^)]*\)", "", m_auto.group(1))
        raw_auto = re.sub(r"Choose 2 from\s*", "", raw_auto, flags=re.I)
        raw_auto = re.sub(r"\s+([,.])", r"\1", raw_auto)
        raw_auto = re.sub(r"\s+", " ", raw_auto).strip(" .,;-")
        auto_str = f"Auto: {raw_auto}"

    parts = [f"Start: {pool}", f"Track: Tier {tier} (Adv at Lv {lvls})"]
    if auto_str:
        parts.append(auto_str)
    return " | ".join(parts)


def parse_class_doc(md_path: Path, custom_lookup: Dict[str, str]) -> Dict[str, Any]:
    txt = md_path.read_text(encoding="utf-8", errors="replace")
    stem = md_path.stem

    m_h1 = re.search(r"^#\s+(.+)$", txt, re.M)
    title = clean_md(m_h1.group(1)) if m_h1 else stem

    def _hdr_val(label: str) -> str:
        m = re.search(rf"-\s*\*\*{re.escape(label)}:\*\*\s*(.+)", txt, re.I)
        return clean_md(m.group(1), max_len=110) if m else ""

    base_class = _hdr_val("Base Class")
    discipline = _hdr_val("Discipline / Trait")

    # Advancement table (KEEP FULL UNTRUNCATED TEXT for pick detection!)
    _, adv_rows = extract_first_table_after(txt, r"^###\s+.*Advancement")
    advancement: List[Tuple[str, str]] = []
    for r in adv_rows:
        if len(r) >= 2:
            lvl_s = clean_md(r[0]).replace("10+ (Capstone)", "Cap+")
            advancement.append((lvl_s, clean_md(r[1])))

    # Core features table OR Scholar bullet list
    _, detail_rows = extract_first_table_after(txt, r"^###\s+Core Class Feature Details")
    hp, key_attr, raw_profs, raw_res, raw_soc = "", "", "", "", ""

    if detail_rows:
        for r in detail_rows:
            if len(r) < 5:
                continue
            feat_l = clean_md(r[1]).lower()
            notes = r[4]
            if "hit points" in feat_l and not hp:
                hp = clean_md(notes)
            elif "key attribute" in feat_l and not key_attr:
                key_attr = clean_md(notes)
            elif "initial proficiencies" in feat_l and not raw_profs:
                raw_profs = notes
            elif "resource modifiers" in feat_l and not raw_res:
                raw_res = notes
            elif ("starting social" in feat_l or "understanding" in feat_l) and not raw_soc:
                raw_soc = notes
    else:
        sec_hp = split_section(txt, r"^###\s+Hit Points & Proficiencies")
        m_hp = re.search(r"-\s*\*\*Hit Points:\*\*\s*(.+)", sec_hp)
        hp = clean_md(m_hp.group(1)) if m_hp else "8 + Constitution modifier per level."
        key_attr = "Intelligence"
        prof_chunks = []
        for lbl in ("Perception", "Skills", "Attacks", "Defenses"):
            mp = re.search(rf"-\s*\*\*{lbl}:\*\*\s*(.+)", sec_hp)
            if mp:
                prof_chunks.append(f"{lbl}: {clean_md(mp.group(1))}")
        saves = re.findall(r"-\s*(Fortitude|Reflex|Will):\s*([^(\n.]+)", sec_hp)
        if saves:
            prof_chunks.append("Saves: " + ", ".join(f"{k}: {clean_md(v)}" for k, v in saves))
        prof_chunks.append("Class DC: Trained in Scholar class DC")
        raw_profs = "; ".join(prof_chunks)
        mr = re.search(r"-\s*\*\*Class Resource Modifiers[^*]*\*\*\s*(.+)", sec_hp)
        raw_res = mr.group(1) if mr else ""
        ms = re.search(r"Starting Social Skills[\s\S]+", sec_hp)
        raw_soc = ms.group(0) if ms else ""

    if not key_attr:
        key_attr_defaults = {
            "ClockworkEngineer": "Intelligence",
            "ClockworkRifleman": "Dexterity",
            "Chirurgeon": "Intelligence (AC/DC) & Wisdom",
            "Officer": "Charisma or Strength",
            "Pugilist": "Strength or Dexterity",
            "Rake": "Dexterity",
            "Scout": "Strength or Dexterity",
            "Soldier": "Strength or Dexterity",
            "Survivor": "Dexterity (or Racket Key)",
            "Merchant": "Charisma or Intelligence",
            "Noble": "Charisma or Intelligence",
            "GreyMarketeer": "Charisma or Intelligence",
        }
        key_attr = key_attr_defaults.get(stem, "Class Key Attribute")
    if not hp:
        m_hp2 = re.search(r"(\d+\s*\+\s*Constitution[^\n.;]*)", txt, re.I)
        hp = clean_md(m_hp2.group(1)) if m_hp2 else "8 + CON / level"

    profs = _extract_structured_profs(raw_profs)
    resources = _condense_resources(raw_res) if raw_res else "Standard Social Class baseline"
    understanding = _condense_understanding(raw_soc, stem)

    # Authentic Subclasses / Creeds / Doctrines / Specialties / Innovations
    subclasses: List[str] = []
    if stem == "Marksman":
        sec_sc = split_section(txt, r"^###\s+A\.\s+The Three Marksman")
        subclasses = [clean_md(m.group(1), max_len=68) for m in re.finditer(r"^####\s+\d+\.\s+(.+)$", sec_sc, re.M)]
    elif stem == "WarRider":
        sec_sc = split_section(txt, r"^###\s+A\.\s+The Three Rider")
        subclasses = [clean_md(m.group(1), max_len=68) for m in re.finditer(r"^####\s+\d+\.\s+(.+)$", sec_sc, re.M)]
    elif stem == "Scholar":
        sec_sc = split_section(txt, r"^####\s+Academic Specialty")
        subclasses = [clean_md(m.group(1), max_len=68) for m in re.finditer(r"^-\s*\*\*([^*:]+):\*\*", sec_sc, re.M)]
    elif stem == "ClockworkEngineer":
        subclasses = ["Armor Innovation (Powered Suit)", "Weapon Innovation (Arc/Clockwork)", "Combat Backpack (Shoulder Turret)", "Clockwork Steed Innovation"]
    elif stem == "ClockworkRifleman":
        subclasses = ["Way of the Sniper / Rifleman", "Way of the Pistolero / Duelist", "Way of the Vanguard / Carbineer", "Way of the Drifter"]
    elif stem == "Scout":
        subclasses = ["Flurry Hunter's Edge", "Precision Hunter's Edge", "Outwit Hunter's Edge", "Subterranean Sapper (Miner)"]
    elif stem == "Survivor":
        subclasses = ["Thief Racket (DEX to dmg)", "Ruffian Racket (STR/Med Armor)", "Scoundrel Racket (CHA/Feint)", "Mastermind Racket (INT/Recall)"]
    elif stem == "Rake":
        subclasses = ["Braggart Style (Intimidation)", "Fencer Style (Feint/Deception)", "Gymnast Style (Athletics)", "Wit Style (Diplomacy)"]
    elif stem == "Chirurgeon":
        subclasses = ["Tier 1: Spire Doctor / Researcher", "Tier 2: Military Field Surgeon", "Tier 3: Warrens Sawbones", "Outland Spore-Shaman (0-Clockwork)"]
    elif stem in ("Noble", "Merchant", "GreyMarketeer"):
        subclasses = {
            "Noble": ["Primary (70%): High Society, Courts & Councils", "Cross-Sphere (30%): Commerce or Underworld"],
            "Merchant": ["Primary (70%): Trade Guilds, Shipping & Banking", "Cross-Sphere (30%): Nobility or Underworld"],
            "GreyMarketeer": ["Primary (70%): Warrens, Smuggling & Fences", "Cross-Sphere (30%): Commerce or Nobility"],
        }[stem]

    # Collect inline custom feat descriptions inside this class doc (e.g. #### Feat Name or - **Savage Combatant — Feat 2:**)
    local_feat_notes: Dict[str, str] = {}
    for m in re.finditer(r"^####\s+([^—–\n]+?)(?:\s*[—–-]\s*Feat\s*\d+)?\s*\n([^\n#]+(?:\n[^\n#]+)?)", txt, re.M):
        fk = clean_md(m.group(1)).lower()
        body_lines = [clean_md(ln) for ln in m.group(2).splitlines() if ln.strip() and not ln.strip().startswith(("[", "*Prereq"))]
        if body_lines:
            local_feat_notes[fk] = clean_md(body_lines[0], max_len=82)
    for m in re.finditer(r"^-\s*\*\*([^*—–:]+?)\s*[—–-]\s*Feat\s*\d+[^*]*:\*\*", txt, re.M):
        fk = clean_md(m.group(1)).lower()
        if "savage combatant" in fk:
            local_feat_notes[fk] = "[1A] Adrenaline surge: +floor(Lv/2)+CON Temp HP, +1/+2 melee dmg, -1 AC; no ranged, -2 social 10 min."
        elif "relentless savagery" in fk:
            local_feat_notes[fk] = "Savage dmg -> +2/+3, +1 Athletics (Grapple/Shove/Trip), free half-Stride/Step on entry."
        elif "savage onslaught" in fk:
            local_feat_notes[fk] = "Savage Temp HP -> Lv+CON, Res CON vs Bludgeoning/Nonlethal, dmg +3/+4, +1 Intimidation."

    # Extract Class Feats — ALWAYS 1 individual ☐ checkbox per feat!
    feats: List[Tuple[str, str, str, str]] = []
    feat_sec = split_section(txt, r"^##\s+[34]\.\s+.*(?:Class Feats|Feats)")
    if feat_sec:
        tbl_lines = [ln for ln in feat_sec.splitlines() if ln.strip().startswith("|")]
        if len(tbl_lines) >= 3:
            hdrs, f_rows = parse_md_table(tbl_lines)
            hdrs_l = [h.lower() for h in hdrs]
            for r in f_rows:
                if len(r) < 3:
                    continue
                lvl = clean_md(r[0]).replace("Capstone (was 12th)", "Cap").replace("Capstone (was 14th)", "Cap").replace("Capstone", "Cap")
                lvl = re.sub(r"(\d+)(?:st|nd|rd|th)", r"\1", lvl)
                if any(clean_md(cell).lower() == "removed" for cell in r):
                    continue

                if len(hdrs) >= 5 and "status" in hdrs_l[3]:
                    # 5-column grouped-by-level table -> EXPAND comma-separated feats into individual ☐ items!
                    raw_names = clean_md(r[1])
                    ref = clean_md(r[2])
                    status = clean_md(r[3])
                    note = clean_md(r[4])
                    # Parse explicit "X: Removed" entries inside mixed Modified rows (e.g. Chirurgeon Demolition Charge!)
                    removed_names = {
                        clean_md(rm.group(1)).lower()
                        for rm in re.finditer(r"([^;,]+):\s*Removed", note, re.I)
                    }
                    # Strip explicit "X: Removed..." clauses from shared notes so removed feats never appear in remaining feats' text
                    clean_note = re.sub(r";?\s*[^;:.]+:\s*Removed[^.;]*\.?", "", note, flags=re.I).strip(" ;.")
                    # Split feat list on commas outside parentheses
                    individual_names = [n.strip() for n in re.split(r",\s*(?![^()]*\))", raw_names) if n.strip()]
                    if len(individual_names) > 1:
                        for fn in individual_names:
                            fn_clean = re.sub(r"\s*\(New\)\s*", "", fn, flags=re.I).strip()
                            if fn_clean and fn_clean[0].islower():
                                fn_clean = fn_clean.title()
                            fn_l = fn_clean.lower()
                            if fn_l in removed_names:
                                continue
                            is_new = "(new)" in fn.lower() or status.lower() == "new"
                            # Find best individual summary (local doc -> feats.md §5 -> clean row note)
                            summ = local_feat_notes.get(fn_l) or custom_lookup.get(fn_l) or ""
                            if not summ and len(individual_names) <= 2 and "baseline 1-to-1" not in clean_note.lower():
                                # Strip trivial "FeatName: Unchanged" filler
                                stripped_n = re.sub(rf"^{re.escape(fn_clean)}:\s*Unchanged\.?$", "", clean_note, flags=re.I).strip()
                                summ = clean_md(stripped_n, max_len=78)
                            tag = "(New)" if is_new else (f"({ref})" if ref and ref != "—" else "")
                            feats.append((lvl, fn_clean, tag, summ))
                    else:
                        fn_clean = re.sub(r"\s*\(New\)\s*", "", raw_names, flags=re.I).strip()
                        if fn_clean and fn_clean[0].islower():
                            fn_clean = fn_clean.title()
                        tag = f"({ref} {status})".strip() if (ref and ref != "—") else (f"({status})" if status else "")
                        summ = local_feat_notes.get(fn_clean.lower()) or custom_lookup.get(fn_clean.lower()) or ("" if "baseline 1-to-1" in clean_note.lower() else clean_note)
                        feats.append((lvl, fn_clean, tag, summ))
                elif len(hdrs) >= 5 and "action" in hdrs_l[2]:
                    fname = clean_md(r[1])
                    act = clean_md(r[2])
                    ref = clean_md(r[3])
                    summ = clean_md(r[4])
                    tag = f"({act} {ref})".strip()
                    feats.append((lvl, fname, tag, summ))
                elif len(hdrs) >= 4:
                    fname = clean_md(r[1])
                    ref = clean_md(r[2])
                    summ = clean_md(r[3])
                    tag = f"({ref})" if ref and ref != "—" else ""
                    feats.append((lvl, fname, tag, summ))
                else:
                    feats.append((lvl, clean_md(r[1]), "", clean_md(r[2])))
        else:
            cur_lvl = "1"
            for line in feat_sec.splitlines():
                st = line.strip()
                mh = re.match(r"^###\s+(.+)", st)
                if mh:
                    hl = mh.group(1)
                    if "capstone" in hl.lower():
                        cur_lvl = "Cap"
                    else:
                        mn = re.search(r"(\d+)", hl)
                        if mn:
                            cur_lvl = mn.group(1)
                    continue
                mb = re.match(r"^-\s*\*\*([^*:]+):\*\*\s*(.+)", st)
                if mb:
                    feats.append((cur_lvl, clean_md(mb.group(1)), "(Scholar)", clean_md(mb.group(2))))

    return {
        "stem": stem,
        "title": title,
        "base_class": base_class,
        "discipline": discipline,
        "ap_tier": AP_TIER_LOOKUP.get(stem, "See 10_Magic.md"),
        "hp": hp,
        "key_attr": key_attr,
        "profs": profs,
        "resources": resources,
        "understanding": understanding,
        "social_tier": CLASS_SOCIAL_TIER.get(stem, 4),
        "advancement": advancement,
        "subclasses": subclasses,
        "feats": feats,
    }


def _extract_pick_hints(lvl: str, full_auto_text: str, social_tier: int) -> Tuple[str, str]:
    """Derive exact write-in blanks using FULL untruncated text + Social Advancement track."""
    tl = full_auto_text.lower()
    l_num = int(lvl) if lvl.isdigit() else 99
    soc_lvls = set(SOCIAL_TRACK_LEVELS.get(social_tier, []))
    feat_picks: List[str] = []
    skill_picks: List[str] = []

    if l_num == 1:
        feat_picks.append("Anc: _______")
        if "feat" in tl:
            feat_picks.append("Cls: _______")
        skill_picks.append("BG + Skills + Understanding")
    elif l_num in (2, 4, 6, 8, 10):
        feat_picks.append("Cls: ___________")
        if "skill feat" in tl:
            skill_picks.append("SklFt: _______")
        if "skill increase" in tl:
            skill_picks.append("Inc: _____")
        if l_num == 10:
            skill_picks.append("+4 Attr")
    elif l_num in (3, 7):
        feat_picks.append("Gen: ___________")
        skill_picks.append("Inc: _______")
        if "skill feat" in tl:
            skill_picks.append("SklFt: _____")
    elif l_num == 5:
        feat_picks.append("Anc: ___________")
        skill_picks.append("Inc: _____ | +4 Attr")
        if "skill feat" in tl:
            skill_picks.append("SklFt: _____")
    elif l_num == 9:
        feat_picks.append("Anc: ___________")
        skill_picks.append("Inc: _______")
        if "skill feat" in tl:
            skill_picks.append("SklFt: _____")
    else:
        feat_picks.append("Capstone Milestone:")
        skill_picks.append("☐ Feat ☐ Soc ☐ Relic ☐ Def")

    if l_num in soc_lvls:
        skill_picks.append("SocAdv: _____")

    return " | ".join(feat_picks), " | ".join(skill_picks)


def build_class_worksheet(md_path: Path, out_dir: Path, pal: Dict[str, Any], custom_lookup: Dict[str, str]) -> Path:
    info = parse_class_doc(md_path, custom_lookup)
    doc = new_worksheet_doc(pal, top_in=0.30, bottom_in=0.30, side_in=0.38)

    # ====================== PAGE 1: FILLABLE WORKSHEET (ZERO TRUNCATION) ======================
    sub = f"Base: {info['base_class']}" if info["base_class"] else "Clockwork Cities E10 Core Class"
    if info["discipline"]:
        sub += f"  |  Discipline: {info['discipline']}"
    add_banner(doc, f"CLOCKWORK CITIES — {info['title'].upper()} WORKSHEET (E10 + CAPSTONE)", clean_md(sub, max_len=148), pal, width_in=7.74)

    id_rows = [
        ["Character Name:", "___________________________", "Heritage:", "☐ Human  ☐ Orc  ☐ ½-Elf  ☐ Dwarf"],
        ["Social Status (0–100):", "_____ (House/Guild: _______________)", "Subclass / Path:", "___________________________"],
    ]
    add_compact_table(doc, ["Player Build Info", "", "Origin & Path", ""], id_rows, [1.28, 2.57, 1.08, 2.81], pal, font_pt=7.1, pad_v=14, bold_cols=(0, 2))

    # Structured, NEVER-TRUNCATED Core Chassis & Proficiencies
    add_section_bar(doc, "1. Core Chassis, Initial Proficiencies & Starting Resources (Transfer to Character Sheet)", pal, space_before=2.5)
    p = info["profs"]
    chassis_rows = [
        ["HP / Level", info["hp"], "Key Attribute", info["key_attr"]],
        ["Perception & Saves", f"Perc: {p['perc'] or 'Trained'} | {p['saves'] or 'See class doc'}", "Active Surge AP", info["ap_tier"]],
        ["Attacks & Class DC", f"{p['attacks'] or 'See class doc'} | DC: {p['class_dc'] or 'Trained'}", "Armor / Defenses", p["defenses"] or "See class doc"],
        ["Starting Skills", p["skills"] or "See class doc", "Resource Mods", info["resources"]],
        ["Understanding", info["understanding"], "Social Base", "Add Social Status Base (Generic_Feats_and_Edges.docx)"],
    ]
    add_compact_table(doc, ["Field", "Value", "Field", "Value"], chassis_rows, [1.15, 2.80, 1.05, 2.74], pal, font_pt=6.7, pad_v=12, bold_cols=(0, 2))

    # Attribute Boost Grid
    add_section_bar(doc, "2. Attribute Boosts by Level (Check Boosts; Lv 1 Max +4; +4 Free Boosts at Lv 5 & Lv 10)", pal, space_before=2.5)
    attr_rows = [
        ["Lv 1 Ancestry (+2 Free)", "☐", "☐", "☐", "☐", "☐", "☐", "Pick 2 different"],
        ["Lv 1 Background (+2)", "☐", "☐", "☐", "☐", "☐", "☐", "1 BG + 1 Free (+1 Skill/Lore/SklFt)"],
        ["Lv 1 Class Key (+1)", "☐", "☐", "☐", "☐", "☐", "☐", clean_md(info["key_attr"], max_len=28)],
        ["Lv 1 Free Boosts (+4)", "☐", "☐", "☐", "☐", "☐", "☐", "4 different attrs"],
        ["Lv 1 Edge Boost (+1 opt)", "☐", "☐", "☐", "☐", "☐", "☐", "Optional (12-Pt Edges)"],
        ["Lv 1 TOTAL MODS", "___", "___", "___", "___", "___", "___", "Max +4 at Lv 1"],
        ["Lv 5 Boosts (+4) → Mod", "☐ ___", "☐ ___", "☐ ___", "☐ ___", "☐ ___", "☐ ___", "+1 (+0.5 above +4)"],
        ["Lv 10 Boosts (+4) → Mod", "☐ ___", "☐ ___", "☐ ___", "☐ ___", "☐ ___", "☐ ___", "E10 Final Attrs"],
    ]
    add_compact_table(
        doc,
        ["Boost Source", "STR", "DEX", "CON", "INT", "WIS", "CHA", "Notes"],
        attr_rows,
        [1.55, 0.70, 0.70, 0.70, 0.70, 0.70, 0.70, 1.99],
        pal,
        font_pt=6.8,
        pad_v=11,
        bold_cols=(0,),
        center_cols=(1, 2, 3, 4, 5, 6),
    )

    # Levels 1-10 + Capstone Progression Worksheet (with Social Advancements & Lv 1 Cls Feat!)
    add_section_bar(doc, "3. Levels 1–10 + Capstone Mastery Progression (Check Off & Fill In Choices)", pal, space_before=2.5)
    prog_rows: List[List[str]] = []
    for lvl_s, full_auto in info["advancement"][:11]:
        f_pick, s_pick = _extract_pick_hints(lvl_s, full_auto, info["social_tier"])
        if lvl_s == "Cap+":
            disp_auto = "Capstone Mastery Milestones (every 1,000 XP/arc): Feat, Social Mastery, Relic Calibration, or Defensive Polish"
        else:
            # Remove redundant "Ancestry and background, initial proficiencies, " prefix so unique Lv 1 features fit cleanly
            disp_auto = re.sub(r"^Ancestry and background,\s*initial proficiencies,\s*", "", full_auto, flags=re.I)
            disp_auto = clean_md(disp_auto, max_len=128)
        prog_rows.append([lvl_s, disp_auto, f_pick, s_pick])
    if not prog_rows:
        for i in range(1, 11):
            f_pick, s_pick = _extract_pick_hints(str(i), "Class feat, skill feat, skill increase", info["social_tier"])
            prog_rows.append([str(i), "See class chapter", f_pick, s_pick])
        prog_rows.append(["Cap+", "Capstone Mastery Milestone (every 1,000 XP / arc)", "Capstone:", "☐ Feat ☐ Soc ☐ Relic ☐ Def"])

    add_compact_table(
        doc,
        ["Lv", "Automatic Class Features", "Feat Pick(s)", "Skill / Boost / Social Adv Pick"],
        prog_rows,
        [0.40, 3.44, 1.65, 2.25],
        pal,
        font_pt=6.6,
        pad_v=11,
        bold_cols=(0,),
        center_cols=(0,),
    )

    # Sheet-Transfer Quick Math Strip (bottom of Page 1)
    p_math = doc.add_paragraph()
    p_math.paragraph_format.space_before = Pt(2.5)
    p_math.paragraph_format.space_after = Pt(0)
    r_m1 = p_math.add_run("SHEET TRANSFER MATH: ")
    r_m1.bold = True
    r_m1.font.size = Pt(6.7)
    r_m1.font.color.rgb = pal["primary_rgb"]
    r_m2 = p_math.add_run(
        "Proficiency = Lv + 2(T) / +4(E) / +6(M) / +8(L)  |  "
        "Max HP = Anc HP + Lv×(Class HP + CON)  |  "
        "Wound Step = floor(Max HP / 4) (3/3 if HP ≤ 16)  |  "
        "AP = INT + Class Base + Lv Scaling"
    )
    r_m2.font.size = Pt(6.7)
    r_m2.font.color.rgb = pal["body"]

    # ====================== PAGE 2: CLASS FEATS & OPTIONS MENU (ALL INDIVIDUAL ☐) ======================
    doc.add_page_break()
    add_banner(
        doc,
        f"{info['title'].upper()} — CLASS FEATS & OPTIONS MENU (PAGE 2)",
        "Every feat has its own ☐ checkbox. Record chosen feats on Page 1. Shared options: Heritage_<X>.docx, Generic_Feats_and_Edges.docx, Generic_Skills_and_Understanding.docx.",
        pal,
        width_in=7.74,
    )

    if info["subclasses"]:
        add_section_bar(doc, "4. Subclass / Creed / Doctrine / Sphere Options (Pick One at Level 1)", pal, space_before=2.5)
        paired = []
        for i in range(0, len(info["subclasses"]), 2):
            left = f"☐ {info['subclasses'][i]}"
            right = f"☐ {info['subclasses'][i + 1]}" if i + 1 < len(info["subclasses"]) else ""
            paired.append([left, right])
        add_compact_table(doc, ["Option A", "Option B"], paired, [3.87, 3.87], pal, font_pt=7.0, pad_v=13, bold_cols=(0, 1))

    feats = info["feats"]
    add_section_bar(doc, f"5. {info['title']} Class Feats ({len(feats)} Options — Levels 1–10 + Capstone Mastery)", pal, space_before=2.5)
    if len(feats) <= 13:
        f_rows = [[f"☐ {lvl}", fname, tag.strip("()"), clean_md(summ, max_len=140)] for lvl, fname, tag, summ in feats]
        add_compact_table(
            doc,
            ["Lv", "Class Feat", "Ref / Status", "Mechanical Summary"],
            f_rows,
            [0.50, 2.05, 1.15, 4.04],
            pal,
            font_pt=7.0,
            pad_v=15,
            bold_cols=(1,),
            center_cols=(0,),
        )
    else:
        # Scale font & padding gracefully so even 33–60 individual feats (Soldier/Marksman/WarRider/Rake) fit strictly on Page 2!
        if len(feats) >= 48:
            f_pt, pv, m_sum = 6.1, 8, 48
        elif len(feats) >= 30:
            f_pt, pv, m_sum = 6.2, 9, 46
        elif len(feats) >= 24:
            f_pt, pv, m_sum = 6.4, 10, 64
        else:
            f_pt, pv, m_sum = 6.8, 13, 90
        add_two_col_feat_menu(doc, feats, pal, font_pt=f_pt, pad_v=pv, max_summary=m_sum, total_width=7.74)

    add_section_bar(doc, "6. E10 Capstone Mastery & Companion Handouts", pal, space_before=2.5)
    cap_rows = [
        ["Capstone Milestones (Post-Lv 10)", "Every 1,000 XP/arc pick 1: (1) Capstone Feat (Lv ≤ 10, or up to 2 approved Lv 12–14); (2) Institutional & Social Mastery (+1 SocAdv & milestone); (3) Relic Calibration (+1 Equip Slot or Passive Cap for Item Lv 11–12); (4) Veteran Defensive Polish (once: +1 armor/save step)."],
        ["Companion Sheets", "Heritage_<HalfElf|Human|Orc|Dwarf>.docx (Ancestry Feats) | Generic_Feats_and_Edges.docx (Social Base Resources, 12-Pt Edges, General Feats, Archetypes) | Generic_Skills_and_Understanding.docx (Backgrounds, 25 Skills, Skill Feats, Understanding)."],
    ]
    add_compact_table(doc, ["Reference", "Details"], cap_rows, [1.65, 6.09], pal, font_pt=6.7, pad_v=12, bold_cols=(0,))

    out_path = out_dir / f"Class_{info['stem']}.docx"
    doc.save(str(out_path))
    return out_path


# ---------------------------------------------------------------------------
# 3. BUILD THE 2 SHARED GENERIC BOOKLETS (FIXED DESCRIPTIONS + LEVEL GROUPING)
# ---------------------------------------------------------------------------
def build_generic_feats_and_edges(out_dir: Path, pal: Dict[str, Any]) -> Path:
    feats_text = FEATS_MD.read_text(encoding="utf-8", errors="replace")
    res_text = RESOURCES_MD.read_text(encoding="utf-8", errors="replace")
    arch_text = ARCHETYPES_MD.read_text(encoding="utf-8", errors="replace")

    doc = new_worksheet_doc(pal, top_in=0.35, bottom_in=0.35, side_in=0.40)

    # ====================== PAGE 1: SOCIAL STATUS BASE RESOURCES + HIGHER-LEVEL START + EDGES ======================
    add_banner(
        doc,
        "CLOCKWORK CITIES — SOCIAL RESOURCES, 12-PT EDGES & HIGHER-LEVEL START",
        "Step-by-step shared reference for building characters at ANY level (Lv 1–10 + Capstone) and transferring resources to a character sheet.",
        pal,
    )

    add_section_bar(doc, "1. Social Status (0–100) → Base Resource Budgets & Edge Cost (Add Your Class Modifiers!)", pal, space_before=2.5)
    _, res_rows = extract_first_table_after(res_text, r"^###\s+B\.\s+Social Class Base Resource Table")
    fmt_res = []
    for r in res_rows:
        if len(r) >= 7:
            bracket = clean_md(r[0])
            st_range = clean_md(r[1])
            # Compute Edge cost hint: ceil(MinStatus/10), Freeman fixed 5, +1 Sword Rights surcharge for 65+ Standard Noble/Wall/Great
            m_min = re.search(r"(\d+)", st_range)
            if "≤" in st_range or "0" == st_range.strip():
                edge_c = "0 pt"
            elif "freemen" in bracket.lower():
                edge_c = "5 pts"
            elif m_min:
                min_s = int(m_min.group(1))
                base_c = (min_s + 9) // 10
                if any(k in bracket.lower() for k in ("standard nobility", "wall merchant", "great house")):
                    edge_c = f"{base_c}+1*"
                else:
                    edge_c = f"{base_c} pt{'s' if base_c != 1 else ''}"
            else:
                edge_c = "—"
            fmt_res.append([bracket, st_range, edge_c, clean_md(r[2]), clean_md(r[3]), clean_md(r[4]), clean_md(r[5])])
    add_compact_table(
        doc,
        ["Social Class Bracket", "Status", "Edge*", "Equip Budget", "Monthly Cash", "Eq Slots", "Cons Slots"],
        fmt_res,
        [2.25, 0.72, 0.60, 1.30, 1.25, 0.75, 0.83],
        pal,
        font_pt=6.8,
        pad_v=12,
        bold_cols=(0,),
        center_cols=(1, 2, 5, 6),
    )

    add_section_bar(doc, "2. Joining at Higher Level (Lv 2–10) & Character Sheet Transfer Formulas", pal, space_before=3.0)
    hl_rows = [
        ["Transfer Math", "Proficiency Bonus = Lv + 2(T) / +4(E) / +6(M) / +8(L)  |  AC = 10 + DEX(cap) + Armor Item + Prof  |  Wound Step = floor(HP/4) (3/3 if HP≤16)."],
        ["Lv 1 Start", "Use Social Class Base + Class Modifiers above. Baseline lifestyle, quarters, meals, ward tolls & mundane 1d4 knife (1d6 sword if Sword Rights*) are free."],
        ["Lv 4–7 Start", "Lv 4: +1 Striking weapon via Standard Group Writ (1 Equip Slot). Lv 5–7: +1 Armor (or weave lining) + 1–2 Standard Group Writs for level-appropriate gear."],
        ["Lv 8–10 Start", "Lv 8–10: +2 Striking weapon (E10 retail cap, Item Lv ≤ 10) + +1 Resilient Armor via Standard Writs / Royal Decree (0 Slots). Item Lv 11–12 = Capstone Relics only."],
    ]
    add_compact_table(doc, ["Guide", "Rule"], hl_rows, [1.15, 6.55], pal, font_pt=6.8, pad_v=12, bold_cols=(0,))

    add_section_bar(doc, "3. Character Creation Edges (12-Point Budget — Check ☐ Purchases; *+1 Sword Rights Surcharge)", pal, space_before=3.0)
    sec3 = split_section(feats_text, r"^##\s+3\.\s+Character Creation Edges")
    edge_items: List[Tuple[str, str, str, str]] = []
    cur_tbl: List[str] = []
    for line in sec3.splitlines() + [""]:
        st = line.strip()
        if st.startswith("|"):
            cur_tbl.append(st)
        elif cur_tbl:
            _, rows = parse_md_table(cur_tbl)
            for r in rows:
                if len(r) >= 3:
                    edge_items.append((clean_md(r[1]), clean_md(r[0]), "", clean_md(r[2])))
            cur_tbl = []
    if edge_items:
        add_two_col_feat_menu(doc, edge_items, pal, font_pt=6.7, pad_v=11, max_summary=95, headers=("Creation Edges (Part A)", "Creation Edges (Part B)"))

    # ====================== GENERAL FEATS GROUPED STRICTLY BY LEVEL (WITH FULL DESCRIPTIONS!) ======================
    doc.add_page_break()
    add_banner(
        doc,
        "CLOCKWORK CITIES — NON-SKILL GENERAL FEATS (GROUPED BY LEVEL)",
        "Pick General Feats at Levels 3 & 7 (plus Versatile Human Lv 1 or General Training). Check ☐ chosen feats. (Skill Feats live in Generic_Skills_and_Understanding.docx.)",
        pal,
    )

    sec4 = split_section(feats_text, r"^##\s+4\.\s+General Feats")
    by_level: Dict[str, List[Tuple[str, str, str, str]]] = {"1": [], "3": [], "7": [], "Cap": []}

    # Section 4.A: 1st-Level Non-Skill General Feats (4 columns: Name | Citation | Status | Adaptation)
    _, rows_a = extract_first_table_after(sec4, r"^###\s+A\.\s+1st-Level")
    for r in rows_a:
        if len(r) >= 4:
            name, ref, status, summ = clean_md(r[0]), clean_md(r[1]), clean_md(r[2]), clean_md(r[3])
            if status.lower() == "removed":
                continue
            tag = f"({ref})" if ref else ""
            by_level["1"].append(("1", name, tag, summ))

    # Section 4.B: Higher-Level Non-Skill General Feats (5 columns: Level | Name | Citation | Status | Adaptation)
    _, rows_b = extract_first_table_after(sec4, r"^###\s+B\.\s+Higher-Level")
    for r in rows_b:
        if len(r) >= 5:
            lvl_raw, name, ref, status, summ = clean_md(r[0]), clean_md(r[1]), clean_md(r[2]), clean_md(r[3]), clean_md(r[4])
            if status.lower() == "removed":
                continue
            lvl_key = "Cap" if "cap" in lvl_raw.lower() else ("3" if "3" in lvl_raw else ("7" if "7" in lvl_raw else "1"))
            tag = f"({ref})" if ref else ""
            by_level[lvl_key].append((lvl_key, name, tag, summ))

    for lvl_key, heading in (
        ("1", "Level 1 General Feats"),
        ("3", "Level 3 General Feats"),
        ("7", "Level 7 General Feats"),
        ("Cap", "Capstone Mastery General Feats (Post-Level 10)"),
    ):
        items = by_level[lvl_key]
        if items:
            add_section_bar(doc, f"{heading} ({len(items)} Feats)", pal, space_before=3.0)
            add_two_col_feat_menu(doc, items, pal, font_pt=6.8, pad_v=12, max_summary=105)

    # ====================== ALLOWED ARCHETYPES (NO REMOVED OR REDUNDANT CORE-CLASS NOTES) ======================
    doc.add_page_break()
    add_banner(
        doc,
        "CLOCKWORK CITIES — ALLOWED ARCHETYPES & DEDICATIONS (LEVEL 2+)",
        "Non-magical combat, skill, and technology dedications available to any class. (Magical archetypes are Removed; Core Class multiclass dedications are in each class file.)",
        pal,
    )
    for sec_title, pat in (
        ("General & Combat Archetypes (Player Core 2)", r"^###\s+B\.\s+General & Combat Archetypes"),
        ("Technology & Guns & Gears Archetypes", r"^###\s+C\.\s+Guns & Gears Archetypes"),
    ):
        _, a_rows = extract_first_table_after(arch_text, pat)
        clean_a = []
        for r in a_rows:
            if len(r) >= 4:
                st_l = clean_md(r[2]).lower()
                if "removed" in st_l or st_l == "note":
                    continue
                clean_a.append([f"☐ {clean_md(r[0])}", clean_md(r[1]), clean_md(r[2]), clean_md(r[3], max_len=145)])
        if clean_a:
            add_section_bar(doc, f"{sec_title} ({len(clean_a)} Available)", pal, space_before=3.0)
            add_compact_table(doc, ["Archetype", "Ref", "Status", "Setting Adaptation"], clean_a, [1.65, 0.78, 0.82, 4.45], pal, font_pt=7.0, pad_v=13, bold_cols=(0,), center_cols=(1, 2))

    out_path = out_dir / "Generic_Feats_and_Edges.docx"
    doc.save(str(out_path))
    return out_path


def build_generic_skills_and_understanding(out_dir: Path, pal: Dict[str, Any]) -> Path:
    sk_text = SKILLS_REF_MD.read_text(encoding="utf-8", errors="replace")
    feats_text = FEATS_MD.read_text(encoding="utf-8", errors="replace")

    doc = new_worksheet_doc(pal, top_in=0.34, bottom_in=0.34, side_in=0.40)

    # ====================== PAGE 1: BACKGROUNDS + 25 CORE SKILLS ======================
    add_banner(
        doc,
        "CLOCKWORK CITIES — BACKGROUNDS, CORE SKILLS & SKILL FEATS",
        "Complete skill-building companion: Background rule, 25 Secular Skills, Victorian Skill Feats (Lv 1–Capstone), and Social Understanding.",
        pal,
    )

    add_section_bar(doc, "1. Level 1 Background Rule, PF2e Skill Remaps & Specialized Lores", pal, space_before=2.5)
    bg_rows = [
        ["Lv 1 Background", "Pick any non-magical PF2e Background (or custom Spire trade): grants +2 Attribute Boosts (1 tied + 1 Free), 1 Trained Core Skill, 1 Trained Lore, and 1st-Level Skill Feat."],
        ["PF2e Remaps", "Arcana → Clockwork Technology (INT) | Nature → Aither Nature (WIS) | Occultism → Neither Adaptations (INT) | Religion → Theology & Philosophy (WIS)."],
        ["New Setting Skills", "Mycology (INT/WIS — fungi/Mela) | Bombardier (INT — Reaction Manifolds) | Riding (DEX/WIS — mounts) | Understanding (Social Networks)."],
        ["Common Lores", "Airship & Sailing Lore | Forensic & Legal Lore | Commercial & Financial Lore | Subterranean & Mining Lore | Ward / Guild / House Lore."],
    ]
    add_compact_table(doc, ["Rule", "Details"], bg_rows, [1.30, 6.40], pal, font_pt=6.9, pad_v=13, bold_cols=(0,))

    add_section_bar(doc, "2. Master Core Skills Roster (Check Rank: T / E / M / L)", pal, space_before=2.5)
    _, sk_rows = extract_first_table_after(sk_text, r"^##\s+2\.\s+Standard Skills Master Roster")
    formatted_sk = []
    for r in sk_rows:
        if len(r) >= 3:
            formatted_sk.append([clean_md(r[0]), clean_md(r[1]), "☐T ☐E ☐M ☐L", clean_md(r[2], max_len=122)])
    add_compact_table(doc, ["Skill", "Key", "Rank", "In-World Scope"], formatted_sk, [1.50, 0.62, 1.15, 4.43], pal, font_pt=6.8, pad_v=11, bold_cols=(0,), center_cols=(1, 2))

    # ====================== SKILL FEATS (PARSED FROM feats.md §4.C!) ======================
    doc.add_page_break()
    add_banner(
        doc,
        "CLOCKWORK CITIES — VICTORIAN SKILL FEATS MENU (BY LEVEL)",
        "Pick Skill Feats at Lv 2, 4, 6, 8, 10 (or every level for Survivor, Scholar & Influence classes) plus Lv 1 Background. Check ☐ chosen feats.",
        pal,
    )
    sec4 = split_section(feats_text, r"^##\s+4\.\s+General Feats")
    _, sf_rows = extract_first_table_after(sec4, r"^###\s+C\.\s+Skill Feats")
    sf_by_level: Dict[str, List[Tuple[str, str, str, str]]] = {"1": [], "2": [], "7": [], "Cap": []}
    for r in sf_rows:
        if len(r) >= 5:
            sk_name = clean_md(r[0])
            lvl_raw = clean_md(r[1])
            fname = clean_md(r[2])
            cit = clean_md(r[3])
            summ = clean_md(r[4])
            if "removed" in cit.lower():
                continue
            lkey = "Cap" if "cap" in lvl_raw.lower() else ("7" if "7" in lvl_raw else ("2" if "2" in lvl_raw else "1"))
            sf_by_level[lkey].append((f"{sk_name} {lkey}", fname, f"({cit})" if cit else "", summ))

    for lkey, heading in (
        ("1", "1st-Level Skill Feats (Trained)"),
        ("2", "2nd-Level Skill Feats (Expert)"),
        ("7", "7th-Level Skill Feats (Master)"),
        ("Cap", "Capstone Skill Feats (Legendary / Post-Lv 10)"),
    ):
        items = sf_by_level[lkey]
        if items:
            add_section_bar(doc, f"{heading} ({len(items)} Feats)", pal, space_before=2.5)
            add_two_col_feat_menu(doc, items, pal, font_pt=6.5, pad_v=10, max_summary=86)

    # ====================== SOCIAL SKILLS (UNDERSTANDING) ======================
    doc.add_page_break()
    add_banner(
        doc,
        "SOCIAL SKILLS (UNDERSTANDING) — NETWORKS & SPECIFICITY WORKSHEET",
        "Players may define custom contacts/groups with Storyteller approval. Specificity: Broad (+0), Sub-Group (+1), Specific Place (+2), Specific Person (+3).",
        pal,
    )
    add_section_bar(doc, "3. My Character's Understanding Networks (Fill In)", pal, space_before=2.5)
    blank_u = [[f"{i}.", "________________________", "☐+0 ☐+1 ☐+2 ☐+3", "☐T ☐E ☐M ☐L", "______________________________"] for i in range(1, 9)]
    add_compact_table(doc, ["#", "Broad / Narrow Group", "Specificity", "Rank", "Named Contacts / Notes"], blank_u, [0.30, 2.05, 1.35, 1.10, 2.90], pal, font_pt=7.1, pad_v=16, bold_cols=(0,), center_cols=(0, 2, 3))

    add_section_bar(doc, "4. The 7 Institutional Understanding Sectors (Reference Examples)", pal, space_before=3.0)
    sec4_u = split_section(sk_text, r"^##\s+4\.\s+Social Skills & Understanding")
    tbl_lines = [ln for ln in sec4_u.splitlines() if ln.strip().startswith("|")]
    _, u_rows = parse_md_table(tbl_lines)
    clean_u = []
    for r in u_rows:
        if len(r) >= 3:
            c0, c1, c2 = clean_md(r[0]), clean_md(r[1]), clean_md(r[2])
            if c0.startswith("CATEGORY "):
                clean_u.append([c0, "", ""])
            else:
                clean_u.append([c0, clean_md(c1, max_len=48), clean_md(c2, max_len=55)])
    add_compact_table(doc, ["Broad Sector / Group", "Narrow Local Branch", "Example Insider Contact"], clean_u[:42], [2.35, 2.55, 2.80], pal, font_pt=6.7, pad_v=11, bold_cols=(0,))

    out_path = out_dir / "Generic_Skills_and_Understanding.docx"
    doc.save(str(out_path))
    return out_path


# ---------------------------------------------------------------------------
# QUALITY & ORC HYGIENE CHECKER
# ---------------------------------------------------------------------------
BAD_PATTERNS = {
    "Raw LaTeX": re.compile(r"\\(text|times|lfloor|rfloor|lceil|rceil|frac)\b"),
    "Unrendered $": re.compile(r"\$"),
    "Raw HTML <br>": re.compile(r"<br\s*/?>", re.I),
    "Raw action tag": re.compile(r"\[(one-action|two-actions|three-actions|reaction|free-action)\]"),
}


def verify_worksheet(docx_path: Path) -> List[str]:
    issues: List[str] = []
    d = docx.Document(str(docx_path))
    all_texts = [p.text for p in d.paragraphs]
    for tbl in d.tables:
        for row in tbl.rows:
            for c in row.cells:
                all_texts.extend(cp.text for cp in c.paragraphs)
    full = "\n".join(all_texts)

    ftr_text = "\n".join(p.text for p in d.sections[0].footer.paragraphs)
    if "TX 9-307-067" not in ftr_text or "not affiliated with Paizo Inc." not in ftr_text:
        issues.append("Missing ORC/non-affiliation footer notice")

    if d.tables:
        banner_txt = " ".join(p.text for p in d.tables[0].cell(0, 0).paragraphs)
        if re.search(r"\bpathfinder\b", banner_txt, re.I):
            issues.append(f"Trademark 'Pathfinder' found in banner: {banner_txt[:60]}")

    for lbl, pat in BAD_PATTERNS.items():
        if pat.search(full):
            issues.append(f"{lbl} found")

    try:
        with zipfile.ZipFile(docx_path) as z:
            ET.fromstring(z.read("word/document.xml"))
    except Exception as exc:
        issues.append(f"Invalid OOXML: {exc}")
    return issues


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main() -> None:
    parser = argparse.ArgumentParser(description="Generate fillable Clockwork Cities E10 class & heritage DOCX worksheets.")
    parser.add_argument("--bw", action="store_true", help="Minimal-ink black-and-white print styling.")
    parser.add_argument("--only", choices=["all", "classes", "heritages", "generic"], default="all", help="Which set to build.")
    parser.add_argument("--class", dest="single_class", default=None, help="Rebuild a single Core class by filename stem (e.g. Soldier).")
    parser.add_argument("--out", default=None, help="Custom output directory (default: Output/class_templates or Output/class_templates_bw).")
    args = parser.parse_args()

    pal = PALETTES["bw" if args.bw else "color"]
    out_dir = Path(args.out) if args.out else (REPO_ROOT / "Output" / ("class_templates_bw" if args.bw else "class_templates"))
    out_dir.mkdir(parents=True, exist_ok=True)
    custom_lookup = load_custom_class_feat_summaries()

    built: List[Path] = []
    if args.single_class:
        target = CLASSES_CORE_DIR / f"{args.single_class}.md"
        if not target.exists():
            print(f"[ERROR] Class file not found: {target}")
            sys.exit(1)
        built.append(build_class_worksheet(target, out_dir, pal, custom_lookup))
    else:
        if args.only in ("all", "heritages"):
            built.extend(build_heritage_sheets(out_dir, pal))
        if args.only in ("all", "classes"):
            for md in sorted(CLASSES_CORE_DIR.glob("*.md"), key=lambda p: p.stem.lower()):
                if md.stem.startswith("_"):
                    continue
                built.append(build_class_worksheet(md, out_dir, pal, custom_lookup))
        if args.only in ("all", "generic"):
            built.append(build_generic_feats_and_edges(out_dir, pal))
            built.append(build_generic_skills_and_understanding(out_dir, pal))

    failures = 0
    print(f"Generated {len(built)} DOCX worksheet(s) in {out_dir}:\n")
    for path in built:
        issues = verify_worksheet(path)
        kb = path.stat().st_size / 1024.0
        status = "PASS" if not issues else f"FAIL ({'; '.join(issues)})"
        if issues:
            failures += 1
        print(f"  [{status}] {path.name:<40s} ({kb:5.1f} KB)")

    if failures:
        print(f"\n[ERROR] {failures} worksheet(s) failed verification.")
        sys.exit(1)
    print("\n[OK] All worksheets built and passed ORC & formatting verification.")


if __name__ == "__main__":
    main()
