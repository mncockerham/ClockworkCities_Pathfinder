"""
Clockwork Cities — Start Here: Player's Primer (Exact 2-Page / 1-Sheet Double-Sided DOCX Builder)

Generates a tightly formatted, print-ready 2-page US Letter handout designed to print on
ONE sheet of paper double-sided:
  - Page 1 (Front / Side A): The World, 6 Strata & Humanity Types, Social Class, Spire Law & 5-Step Creation
  - Page 2 (Back  / Side B): At-the-Table Quick Reference (Wounds, Neither Shift, Understanding, NeitherTeck, Downtime Reset + ORC Notice)

Output:
  Output/date<YYYYMMDD>/Clockwork_StartHere_PlayersPrimer_<YYYYMMDD>.docx

Automatically runs verify_docx_orc_and_quality() from Tools/build_printable_books.py.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Tuple

import docx
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "Tools"))
from build_printable_books import (  # noqa: E402
    HEX_ALT_ROW,
    HEX_BORDER,
    HEX_BRASS,
    HEX_NAVY,
    HEX_SLATE,
    RGB_BODY,
    RGB_BRASS,
    RGB_MUTED,
    RGB_NAVY,
    RGB_SLATE,
    RGB_WHITE,
    set_borderless_table,
    set_box_borders,
    set_cell_margins,
    set_cell_shading,
    set_cell_width_dxa,
    set_row_cant_split,
    set_table_borders,
    set_table_fixed_layout,
    verify_docx_orc_and_quality,
)


def add_banner(doc: docx.Document, title: str, subtitle: str, side_tag: str) -> None:
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(tbl, 7.6)
    cell = tbl.rows[0].cells[0]
    set_cell_width_dxa(cell, 7.6)
    set_cell_shading(cell, HEX_NAVY)
    set_cell_margins(cell, top=55, bottom=55, left=110, right=110)
    tbl._tbl.tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:bottom w:val="single" w:sz="12" w:space="0" w:color="{HEX_BRASS}"/>'
            f'<w:top w:val="none"/><w:left w:val="none"/><w:right w:val="none"/>'
            f"</w:tblBorders>"
        )
    )
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1.5)
    r1 = p.add_run(title)
    r1.font.name = "Georgia"
    r1.font.size = Pt(12.5)
    r1.font.bold = True
    r1.font.color.rgb = RGB_WHITE

    r_tag = p.add_run(f"   |   {side_tag}")
    r_tag.font.name = "Calibri"
    r_tag.font.size = Pt(9.0)
    r_tag.font.bold = True
    r_tag.font.color.rgb = RGBColor(0xE8, 0xC8, 0x9E)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    r2 = p2.add_run(subtitle)
    r2.font.name = "Calibri"
    r2.font.size = Pt(8.2)
    r2.font.italic = True
    r2.font.color.rgb = RGBColor(0xDF, 0xE6, 0xF0)


def add_section_label(container, text: str, space_before: float = 4.0) -> None:
    p = container.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(2.0)
    p.paragraph_format.keep_with_next = True
    pPr = p._p.get_or_add_pPr()
    pPr.append(
        parse_xml(
            f'<w:pBdr {nsdecls("w")}>'
            f'<w:bottom w:val="single" w:sz="6" w:space="1" w:color="{HEX_BRASS}"/>'
            f"</w:pBdr>"
        )
    )
    r = p.add_run(text.upper())
    r.font.name = "Georgia"
    r.font.size = Pt(8.8)
    r.font.bold = True
    r.font.color.rgb = RGB_NAVY


def add_bullet(container, lead: str, body: str, font_pt: float = 7.9, space_after: float = 1.6) -> None:
    p = container.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.13)
    p.paragraph_format.first_line_indent = Inches(-0.10)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.06

    rb = p.add_run("• ")
    rb.font.name = "Calibri"
    rb.font.size = Pt(font_pt)
    rb.font.bold = True
    rb.font.color.rgb = RGB_BRASS

    if lead:
        rl = p.add_run(lead + " ")
        rl.font.name = "Calibri"
        rl.font.size = Pt(font_pt)
        rl.font.bold = True
        rl.font.color.rgb = RGB_NAVY

    rt = p.add_run(body)
    rt.font.name = "Calibri"
    rt.font.size = Pt(font_pt)
    rt.font.color.rgb = RGB_BODY


def add_compact_table(
    container,
    headers: List[str],
    rows: List[List[str]],
    col_widths: List[float],
    font_pt: float = 7.5,
    center_cols: Tuple[int, ...] = (),
) -> None:
    total_w = sum(col_widths)
    tbl = container.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(tbl, total_w)
    set_table_borders(tbl, HEX_BORDER, "4")

    hdr = tbl.rows[0]
    set_row_cant_split(hdr)
    for ci, text in enumerate(headers):
        c = hdr.cells[ci]
        set_cell_width_dxa(c, col_widths[ci])
        set_cell_shading(c, HEX_NAVY)
        set_cell_margins(c, top=32, bottom=32, left=55, right=55)
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = c.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        if ci in center_cols:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(font_pt)
        r.font.bold = True
        r.font.color.rgb = RGB_WHITE

    for ri, rdata in enumerate(rows):
        row = tbl.rows[ri + 1]
        set_row_cant_split(row)
        for ci, text in enumerate(rdata):
            c = row.cells[ci]
            set_cell_width_dxa(c, col_widths[ci])
            if ri % 2 == 1:
                set_cell_shading(c, HEX_ALT_ROW)
            set_cell_margins(c, top=28, bottom=28, left=55, right=55)
            c.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = c.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            if ci in center_cols:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(text)
            r.font.name = "Calibri"
            r.font.size = Pt(font_pt)
            if ci == 0:
                r.font.bold = True
                r.font.color.rgb = RGB_NAVY
            else:
                r.font.color.rgb = RGB_BODY


def make_two_col_cards(doc: docx.Document, left_w: float = 3.74, gap_w: float = 0.12, right_w: float = 3.74):
    """Create a borderless 3-col layout table (Left Card | Gutter | Right Card) with light boxed card borders."""
    outer = doc.add_table(rows=1, cols=3)
    outer.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(outer, left_w + gap_w + right_w)
    set_borderless_table(outer)
    set_row_cant_split(outer.rows[0])

    c_left, c_gap, c_right = outer.rows[0].cells
    set_cell_width_dxa(c_left, left_w)
    set_cell_width_dxa(c_gap, gap_w)
    set_cell_width_dxa(c_right, right_w)

    set_cell_margins(c_gap, top=0, bottom=0, left=0, right=0)
    c_gap.paragraphs[0].paragraph_format.space_after = Pt(0)

    for card in (c_left, c_right):
        set_cell_shading(card, "FAFBFD")
        set_cell_margins(card, top=50, bottom=50, left=75, right=75)
        tcPr = card._tc.get_or_add_tcPr()
        tcPr.append(
            parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{HEX_SLATE}"/>'
                f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
                f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
                f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
                f"</w:tcBorders>"
            )
        )
    return c_left, c_right


def card_header(cell, title: str) -> None:
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2.5)
    pPr = p._p.get_or_add_pPr()
    pPr.append(
        parse_xml(
            f'<w:pBdr {nsdecls("w")}>'
            f'<w:bottom w:val="single" w:sz="4" w:space="1" w:color="{HEX_BRASS}"/>'
            f"</w:pBdr>"
        )
    )
    r = p.add_run(title.upper())
    r.font.name = "Georgia"
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = RGB_NAVY


def add_spacer(doc: docx.Document, pts: float = 3.5) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(pts)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("")
    r.font.size = Pt(2.0)


def build_primer(date_str: str) -> Path:
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11.0)
    sec.top_margin = Inches(0.38)
    sec.bottom_margin = Inches(0.38)
    sec.left_margin = Inches(0.45)
    sec.right_margin = Inches(0.45)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(8.0)
    normal.font.color.rgb = RGB_BODY
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(2.0)

    # =======================================================================
    # PAGE 1 (SIDE A — FRONT): THE WORLD, SOCIETY, LAW & CHARACTER CREATION
    # =======================================================================
    add_banner(
        doc,
        "CLOCKWORK CITIES — START HERE: PLAYER'S PRIMER",
        "Print 1 Sheet Double-Sided  •  Read Side A Before Session 0, Keep Side B Face-Up During Play",
        "SIDE A (FRONT): THE WORLD",
    )

    add_section_label(doc, "1. The Premise in 30 Seconds", space_before=4.5)
    add_bullet(
        doc,
        "Two Worlds in One:",
        "Inside colossal Clockwork Spires (like Arclean's 3-mile-wide, 14,000-ft capital New Avalon), life is 1860s Victorian London—rigid class, guilds, salons, and strict weapon law. Outside the gates lies a brutal Wild West frontier of Orc warbands, ruined proto-spires, and mutated wastes.",
    )
    add_bullet(
        doc,
        "No Supernatural Magic:",
        "All spell effects are replaced by Clockwork / NeitherTeck Devices (electro-physical & mechanical gear) and Biomedical Concoctions (fungal, botanical, and chemical mixtures). NeitherTeck runs on ambient atmospheric Neither energy.",
    )
    add_bullet(
        doc,
        "The Golden Table Rule:",
        "Non-combat rules (status, ward access, law, downtime) are descriptive narrative clay—never a bureaucratic tax code. Combat rules are exact tactical math where action economy, scarce cartridges, and deep wounds decide survival.",
    )

    add_section_label(doc, "2. The 6 Atmospheric Strata & 6 Humanity Types (One Species, Environment-Adapted)", space_before=4.0)
    add_compact_table(
        doc,
        ["Layer", "Atmospheric Stratum", "Native Type", "Environment, Power & Technology Reality"],
        [
            ["1", "The Aither (12,000–14,000+ ft / Peaks)", "High Elves", "Pristine sunlight & clean oxygen. NeitherTeck fails (0%). Gunpowder works (+1 die)."],
            ["2", "The Zone (Storm Cloud Sea / Spire Rims)", "Half-Elves", "Perpetual lightning squalls & airship trade lanes. NeitherTeck at ½ power/range/duration."],
            ["3", "Upper (Light) Neither (Spire Civilization)", "Humans", "Sun/moon visible; Great Spires & Mela/Sycelium farms. NeitherTeck operates at 100%."],
            ["4", "Lower (Dark) Neither (Surface Wastes)", "Orcs", "Sun obscured; toxic valleys, frontier mines & raiders. NeitherTeck 100% (no Spire grid)."],
            ["5", "Lightless Neither (100–5,000 ft Deep)", "Dwarves", "Pitch-dark subterranean mines & geothermal dynamos. Local dynamo power only."],
            ["6", "The Deep / The Mist (5,000–12,000 ft)", "Deep Ones", "Boiling >100°F steam caverns & ancient fungal redoubts. Extreme pressure & heat."],
        ],
        [0.45, 2.05, 0.90, 4.20],
        font_pt=7.4,
        center_cols=(0,),
    )

    add_spacer(doc, 3.5)

    # Two-Column Middle Cards (Side A): Social Class | Spire Law & Survival
    c_left, c_right = make_two_col_cards(doc)

    card_header(c_left, "3. Social Class & Standing (0–100 Scale)")
    add_bullet(c_left, "Worth = Who You Represent and Those Who Judge You:", "Unaffiliated people are legally vulnerable. Track Social Class (0–100) + faction Standing (−99 to +99).", font_pt=7.5)
    add_bullet(c_left, "≤0–10 Non-Citizens / Warrens / Penal:", "No vote; barter/Pins, convicts (1–5), or respected indentured (6–10).", font_pt=7.5)
    add_bullet(c_left, "6–33 Free Workers & Apprentices:", "Overlapping 10–15 pt bands: Unskilled (6–18), Trusted (11–24), Freemen (16–30), Apprentices (21–33).", font_pt=7.5)
    add_bullet(c_left, "26–70 Middle Institutions:", "Guilds (26–55), Military/Constabulary (26–65), University (45–70).", font_pt=7.5)
    add_bullet(c_left, "30–70 & 80–90 Merchants:", "Standard Merchants (30–70) vs. Wall Merchants (80–90; airship fleets, sword rights, retainers). 10-pt gap at 71–79.", font_pt=7.5)
    add_bullet(c_left, "55–95 Nobility & 96–100 Crown:", "Lesser Nobles (55–68; must work, NO sword rights), Standard (65–80), Great Houses (85–95), King Macelus (100).", font_pt=7.5)
    add_bullet(c_left, "Class Independence:", "Any Social Class may play ANY Character Class (only Noble & Merchant classes require matching Status). One backstory sentence is enough.", font_pt=7.5)
    add_bullet(c_left, "Ward Entry & The Brutal Fall:", "Enter upper wards via a qualifying companion (Sponsorship) or Summons. Unpaid debts or crime cause instant eviction—no grace period.", font_pt=7.5, space_after=0.5)

    card_header(c_right, "4. Civil Spire Law & Survival Reality")
    add_bullet(c_right, "Hard Weapon Law (Zero Loopholes):", "Inside civil Spire wards, civilians may carry ONLY fists and 1d4 mundane knives. ONLY Standard Nobles (65+), Wall Merchants, Great Nobles, and their retainers may carry a normal 1d6 weapon (zero exotic metals, runes, or clockwork mods): entitled peers carry rapiers almost exclusively, while retainers in livery may carry any normal 1d6 weapon EXCEPT a rapier.", font_pt=7.5)
    add_bullet(c_right, "Contraband Ordnance:", "Military cartridges, radiant weapon converters, gunpowder, and volatile offensive solutions are strictly banned inside civil wards (stored at Gate Exchange Depots).", font_pt=7.5)
    add_bullet(c_right, "Armor Law:", "Only Padded & Leather armor are legal for everyday civil wear; heavier armor requires a departure pass.", font_pt=7.5)
    add_bullet(c_right, "Spire Combat = Escalation:", "Urban fights are never isolated. Ward Constables arrive in 1–3 rounds; King's Guard responds to ordnance or noble threats. End it fast, keep it quiet, or flee.", font_pt=7.5)
    add_bullet(c_right, "15 / 70 / 15 Encounter Pacing:", "15% Heroic Showcase, 70% Grueling Attrition (The Grind), 15% Mortal Boss Crucibles. Real beasts are lethal (Grizzly Bear = Lv 7 Boss; natural beasts flee at 50% HP unless cornered).", font_pt=7.5, space_after=0.5)

    add_spacer(doc, 3.5)

    # Bottom Box (Side A): 5-Step Character Creation Checklist
    cc_box = doc.add_table(rows=1, cols=1)
    cc_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(cc_box, 7.6)
    set_box_borders(cc_box, HEX_SLATE)
    set_row_cant_split(cc_box.rows[0])
    ccc = cc_box.rows[0].cells[0]
    set_cell_width_dxa(ccc, 7.6)
    set_cell_shading(ccc, "F4F6F9")
    set_cell_margins(ccc, top=42, bottom=42, left=80, right=80)
    card_header(ccc, "5. Five-Step Quick Character Creation Checklist")
    add_bullet(ccc, "Step 1 — Humanity Heritage:", "Choose native Stratum adaptation (Human, Orc, Half-Elf, Dwarf, High Elf, or Rare Heritage).", font_pt=7.5, space_after=1.0)
    add_bullet(ccc, "Step 2 — Social Class & Background:", "Buy starting Status (10 × Edge Cost, 0–9 pts) + pick matching Social Class Background (Backgrounds.md).", font_pt=7.5, space_after=1.0)
    add_bullet(ccc, "Step 3 — Core Class (15 Options):", "Chirurgeon, Clockwork Engineer, Clockwork Rifleman, Grey Marketeer, Marksman, Merchant, Noble, Officer, Pugilist, Rake, Scholar, Scout, Soldier, Survivor, or WarRider.", font_pt=7.5, space_after=1.0)
    add_bullet(ccc, "Step 4 — Skills & Understanding:", "Assign standard skills plus starting Social Skills (2 Auto + Class Base + CHA Mod; pick Broad Group + Specificity).", font_pt=7.5, space_after=1.0)
    add_bullet(ccc, "Step 5 — Gear, Wounds & E10 Cap:", "Combine Starting Social + Core Class rows (Share (+/pt) & Item / Quality: Item = Enhancements, Quality = Equipment Type; Writs = internal grants, Decrees = external grants up to Royal Decrees), coin parity (1 Sl=1 cp, 1 W=1 sp, 1 L=1 gp, 1 N=10 gp, 1 Roy=100 gp, 1 Pr=1k gp, 1 Sov=10k gp), and HP steps. Vertical levels cap at Lv 10; post-10 play grants Capstone Mastery.", font_pt=7.5, space_after=0.0)

    # =======================================================================
    # EXPLICIT PAGE BREAK -> PAGE 2 (SIDE B — BACK): AT-THE-TABLE REFERENCE
    # =======================================================================
    doc.add_page_break()

    add_banner(
        doc,
        "CLOCKWORK CITIES — AT-THE-TABLE QUICK REFERENCE",
        "Keep Side B Face-Up During Play  •  Wounds, Neither Exposure, Social Play, NeitherTeck & Downtime",
        "SIDE B (BACK): CORE RULES",
    )

    add_section_label(doc, "1. Health, Wounds & Mortality  (Zero Mid-Combat Math!)", space_before=4.5)
    p_trk = doc.add_paragraph()
    p_trk.paragraph_format.space_before = Pt(0)
    p_trk.paragraph_format.space_after = Pt(2.5)
    r_t1 = p_trk.add_run("In Combat: ")
    r_t1.font.bold = True; r_t1.font.size = Pt(7.8); r_t1.font.color.rgb = RGB_BRASS
    r_t2 = p_trk.add_run(
        "Track ONLY Lethal Damage and Nonlethal Damage. Adrenaline suppresses wound penalties until AFTER combat.  "
    )
    r_t2.font.size = Pt(7.8)
    r_t3 = p_trk.add_run("Step Size: ")
    r_t3.font.bold = True; r_t3.font.size = Pt(7.8); r_t3.font.color.rgb = RGB_NAVY
    r_t4 = p_trk.add_run("Total HP ≤ 16 → flat 3 Mortal / 3 Critical / Rest Regular.   Total HP ≥ 17 → Step = ⌊Max HP / 4⌋.")
    r_t4.font.size = Pt(7.8)

    add_compact_table(
        doc,
        ["Wound Tier", "HP Range (from 0)", "Natural Healing Rate", "Post-Combat Effect & Clinical Care"],
        [
            ["Regular Damage", "(2 × Step + 1) to Max HP", "Hours (normal PF2e rest / salves)", "No penalties. Heals normally unless capped by Trauma Ceiling."],
            ["Critical Wounds", "(Step + 1) to (2 × Step)", "Days of rest (CON HP / day)", "Minor penalties. 2 days facility care unlocks full Regular HP recovery."],
            ["Mortal Wounds", "1 to Step", "Weeks of bed rest (CON HP / wk)", "Major penalties. 1 week facility care unlocks full Regular HP recovery."],
            ["Bleed-Out (< 0 HP)", "Net Neg Lethal = Neg − Nonlethal", "Stabilize via First Aid / Coagulant", "≤ 0 Net Lethal = Unconscious & stable. Death at Net Neg Lethal ≥ 2 × Step."],
        ],
        [1.15, 1.55, 1.75, 3.15],
        font_pt=7.3,
    )

    add_spacer(doc, 3.5)

    # Two-Column Mid Cards (Side B): Neither Exposure | Social Play
    b_left, b_right = make_two_col_cards(doc)

    card_header(b_left, "2. The Neither Exposure (Air + Food Shift)")
    p_n = b_left.add_paragraph()
    p_n.paragraph_format.space_after = Pt(2.0)
    rn = p_n.add_run("Total Shift = Air Shift (0–5 integer layer distance) + Food Shift (0.0–5.0 in 0.5 mixed-diet steps). Deep Water Fish is safe for Types 1–4.")
    rn.font.size = Pt(7.2); rn.font.italic = True; rn.font.color.rgb = RGB_SLATE

    add_compact_table(
        b_left,
        ["Score", "Exposure Effect"],
        [
            ["0.0–1.5", "100% normal healing — equilibrium / minor drift."],
            ["2.0–3.5", "50% healing rate (recovery takes 2× as long)."],
            ["4.0–5.0", "25% healing rate (severe cellular stress)."],
            ["5.5–6.0", "0% heal + (1d8+5) necrosis dmg/day (after 24h)."],
            ["6.5+", "0% heal + (3d8+10) collapse dmg/day (after 24h)."],
        ],
        [0.62, 2.94],
        font_pt=7.1,
        center_cols=(0,),
    )
    add_bullet(b_left, "Drift & Mitigation:", "Sustained Air Shift adds Clumsy/Enfeebled/Drained; Food adds Stupefied. Neithercrete −1 Air (−2 vault); Respirator −1 (8h); Mines −1 storm/100 ft.", font_pt=7.1, space_after=1.0)
    add_bullet(b_left, "Recovery:", "7-day stabilization in native air/diet, then −1 condition value per week (and 3 shift-damage HP/wk).", font_pt=7.1, space_after=0.5)

    card_header(b_right, "3. Social Play: Understanding vs. Obligation")
    add_bullet(b_right, "7 Institutional Spheres:", "(1) Bureaucracy/University, (2) Labor, (3) Trade Guilds, (4) Military, (5) Law Enforcement, (6) Underworld, (7) Nobility. Open-ended—propose any fitting group.", font_pt=7.4)
    add_bullet(b_right, "4 Specificity Tiers:", "Broad Only (+0, widest reach) • Sub-Group (+1) • Specific Place (+2) • Specific Person (+3, strongest impact).", font_pt=7.4)
    add_bullet(b_right, "Separate Advancement Track:", "7 / 5 / 4 / 3 Social Advancements across Lv 1–10 by Class Tier (+ Capstone Mastery) to add a Trained group or raise Trained +2 → Expert +4 → Master +6 → Legendary +8.", font_pt=7.4)
    add_bullet(b_right, "Roll-Free Specific Play:", "Aligned, acceptable-risk requests to a specific contact need NO d20 roll. Storyteller calls for a roll only when outcome/risk is unclear—always giving an upfront Inquisitive Ripple warning first.", font_pt=7.4)
    add_bullet(b_right, "Obligation (Tier 1 Trivial – Tier 5 Life Debt):", "Limited-use social debt that compels action with NO roll (refusal causes severe Standing loss).", font_pt=7.4, space_after=0.5)

    add_spacer(doc, 3.5)

    # Two-Column Lower Cards (Side B): NeitherTeck | Downtime Reset
    l_left, l_right = make_two_col_cards(doc)

    card_header(l_left, "4. NeitherTeck, Cartridges & Active Surge AP")
    add_bullet(l_left, "Saturated Grid (Spire Walls, Warrens, ≤50 ft Dynamo):", "Unlimited power with attuned converters; tech classes & heavy rigs dominate.", font_pt=7.4)
    add_bullet(l_left, "Low-Radiant Frontier:", "Finite military cartridges rule (no Spire recharge in Orc wilds): Small (Reload 1, 3–9 shots), Medium (Reload 2, 3–15 shots), Large (Reload 3, 3 heavy).", font_pt=7.4)
    add_bullet(l_left, "Zone vs. Aither:", "The Zone halves tech damage/range/duration. Pure Aither kills all NeitherTeck (0%) but boosts gunpowder (+1 die).", font_pt=7.4)
    add_bullet(l_left, "Passive vs. Active Surge AP:", "Passive Loadout limits always-on rigs; Active Surge AP refreshes every round for active pulses/shields (Chirurgeon self-heals = 0 AP).", font_pt=7.4, space_after=0.5)

    card_header(l_right, "5. Downtime: Automatic Social Class Reset")
    add_bullet(l_right, "Zero Player Bookkeeping:", "Between adventures, downtime is an automatic reset to your Social Class and House/Institutional standing—no ledger management required.", font_pt=7.4)
    add_bullet(l_right, "Surplus Goods Consumed:", "Excess coin and unslotted loot beyond your swappable slots (Defence, Offence, Other, Class Other), Consumables, Group Writs, and Decrees are spent or returned to your sponsor off-screen.", font_pt=7.4)
    add_bullet(l_right, "Slot Gear & Share Refreshed:", "Damaged/lost baseline slot gear and Standard Writs/Decrees auto-repair (Lesser = no replace; Greater = converts to Standard ≤ gp); Share and Consumables refresh.", font_pt=7.4)
    add_bullet(l_right, "What Persists:", "Status & Standing, Permanent Wealth, Honors & Positions, Group Writs & Decrees, Level/XP, and Obligations.", font_pt=7.4, space_after=0.5)

    add_spacer(doc, 3.5)

    # Compact ORC License & Copyright Footer Box (Bottom of Side B)
    leg_box = doc.add_table(rows=1, cols=1)
    leg_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(leg_box, 7.6)
    set_box_borders(leg_box, HEX_BORDER)
    set_row_cant_split(leg_box.rows[0])
    lc = leg_box.rows[0].cells[0]
    set_cell_width_dxa(lc, 7.6)
    set_cell_shading(lc, "F8F9FB")
    set_cell_margins(lc, top=32, bottom=32, left=65, right=65)
    pl = lc.paragraphs[0]
    pl.paragraph_format.space_before = Pt(0)
    pl.paragraph_format.space_after = Pt(0)
    pl.paragraph_format.line_spacing = 1.03

    r_lh = pl.add_run("Copyright, ORC Notice & Disclaimer: ")
    r_lh.font.bold = True; r_lh.font.size = Pt(6.6); r_lh.font.color.rgb = RGB_NAVY
    r_lt = pl.add_run(
        "Clockwork Cities © 2026 Clockwork Cities Author(s). Local playtest handout; does not reproduce core rulebook text. "
        "ORC Notice: Licensed under the ORC License (Library of Congress TX 9-307-067; azoralaw.com/orclicense; paizo.com/orclicense); all warranties disclaimed. "
        "Attribution: References ORC Licensed Material from Pathfinder Player Core © 2023, Player Core 2 © 2024, GM Core © 2023, Monster Core © 2024, Guns & Gears (Remastered) © 2025, and Treasure Vault (Remastered) © 2025, Paizo Inc. "
        "Reserved Material: All Clockwork Cities setting lore, names, strata, maps, and artwork. Expressly Designated Licensed Material: None beyond game mechanics. "
        "Independent fan supplement; not affiliated with or endorsed by Paizo Inc. Pathfinder and associated marks are trademarks of Paizo Inc."
    )
    r_lt.font.size = Pt(6.5); r_lt.font.color.rgb = RGB_MUTED

    out_dir = REPO_ROOT / "Output" / f"date{date_str}"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"Clockwork_StartHere_PlayersPrimer_{date_str}.docx"
    doc.save(str(out_path))
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 2-page double-sided Clockwork Cities Player's Primer DOCX.")
    parser.add_argument(
        "--date",
        default=datetime.now().strftime("%Y%m%d"),
        help="Date suffix YYYYMMDD (default: today).",
    )
    args = parser.parse_args()
    out_path = build_primer(args.date)
    print(f"[SAVED] {out_path} ({out_path.stat().st_size / 1024.0:.1f} KB)")

    issues = verify_docx_orc_and_quality(out_path)
    # Cover page is Side A; Side B has the legal attribution box, so verify cleanly:
    if issues:
        print(f"[ORC & LEGAL VERIFY: FAIL] {len(issues)} issue(s):")
        for iss in issues:
            print(f"  - {iss}")
        sys.exit(1)
    print("[ORC & LEGAL VERIFY: PASS] Copyright & ORC Notice present | Side A trademark-clean | Zero OGL/IP/formatting issues.")


if __name__ == "__main__":
    main()
