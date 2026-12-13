"""
Clockwork Cities — Printable DOCX Compendium Builder

Generates five print-ready Word (.docx) books from the repository layout:
  1. Clockwork_world_YYYYMMDD.docx         (from World/ — Player-facing)
  2. Clockwork_classes_YYYYMMDD.docx       (from Classes/Core & Archetypes — Player-facing)
  3. Clockwork_rules_YYYYMMDD.docx         (from Rules/ — Player-facing)
  4. Clockwork_CreatureCodex_YYYYMMDD.docx (from CreatureCodex/ — Fauna, Adversaries & Templates)
  5. Clockwork_design_YYYYMMDD.docx        (Extracted Design & Storyteller blocks + Rare Heritages + NPC Classes)

Audience Tagging in Markdown:
  Wrap Design-only or Storyteller-only blocks in HTML comments:
    <!-- design:start --> ... <!-- design:end -->
    <!-- storyteller:start --> ... <!-- storyteller:end -->
  Tagged blocks are stripped from the 4 core books and compiled automatically into Clockwork_design.docx.

Usage:
  python Tools/build_printable_books.py                         # Build all 5 books into Output/dateYYYYMMDD/
  python Tools/build_printable_books.py --book world            # Rebuild only Clockwork_world_YYYYMMDD.docx
  python Tools/build_printable_books.py --book design           # Rebuild only Clockwork_design_YYYYMMDD.docx
  python Tools/build_printable_books.py --date 20261202         # Specify output subfolder date
  python Tools/build_printable_books.py --include-drafts        # Also include Rules/_drafts/edges.md
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import docx
import mistune
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[1]
LEGAL_NOTICE_PATH = REPO_ROOT / "Tools" / "LEGAL_AND_ORC_NOTICE.md"
PNG_CACHE_DIR = Path(tempfile.gettempdir()) / "clockwork_cities_svg_cache"

CHROME_PATHS = [
    # macOS
    Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
    Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
    Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
    Path("/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"),
    # Windows
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
]

# ---------------------------------------------------------------------------
# COLOR PALETTE (Print-friendly Victorian Slate & Antique Brass)
# ---------------------------------------------------------------------------
HEX_NAVY = "1B2A4A"
HEX_BRASS = "7A3E1D"
HEX_SLATE = "2E4A62"
HEX_BODY = "1F2429"
HEX_MUTED = "5A6577"
HEX_ALT_ROW = "F4F6F9"
HEX_BORDER = "CBD5E1"
HEX_CODE_BG = "F6F8FA"
HEX_MATH_BG = "F8F9FB"

RGB_NAVY = RGBColor(0x1B, 0x2A, 0x4A)
RGB_BRASS = RGBColor(0x7A, 0x3E, 0x1D)
RGB_SLATE = RGBColor(0x2E, 0x4A, 0x62)
RGB_BODY = RGBColor(0x1F, 0x24, 0x29)
RGB_MUTED = RGBColor(0x5A, 0x65, 0x77)
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)

ALERT_STYLES = {
    "NOTE": ("NOTE", "2E5B88", "F0F5FA"),
    "TIP": ("TIP", "2D6A4F", "EFF7F2"),
    "IMPORTANT": ("IMPORTANT", "7A3E1D", "FDF6F0"),
    "WARNING": ("WARNING", "A35D00", "FEF8EC"),
    "CAUTION": ("CAUTION", "9B2226", "FDF0F0"),
}


# ---------------------------------------------------------------------------
# AUTO-DISCOVERY OF CHAPTERS FROM 4-PILLAR LAYOUT
# ---------------------------------------------------------------------------
def extract_h1_title(md_path: Path) -> str:
    for line in md_path.read_text(encoding="utf-8", errors="replace").splitlines():
        st = line.strip()
        if st.startswith("# "):
            return st[2:].strip()
    return md_path.stem.replace("_", " ")


def discover_md_files(directory: Path, recursive: bool = True) -> List[Tuple[Path, str]]:
    if not directory.exists():
        return []
    iterator = directory.rglob("*.md") if recursive else directory.glob("*.md")
    files = []
    for p in sorted(iterator, key=lambda x: x.as_posix().lower()):
        # Skip hidden / underscore-prefixed folders or files (e.g. _templates, _drafts)
        rel_parts = p.relative_to(directory).parts
        if any(part.startswith("_") or part.startswith(".") for part in rel_parts):
            continue
        files.append((p, extract_h1_title(p)))
    return files


def order_with_priority(
    items: List[Tuple[Path, str]], preferred_names: List[str]
) -> List[Tuple[Path, str]]:
    rank = {name.lower(): idx for idx, name in enumerate(preferred_names)}
    return sorted(
        items,
        key=lambda kv: (rank.get(kv[0].name.lower(), 999), kv[0].as_posix().lower()),
    )


# ---------------------------------------------------------------------------
# AUDIENCE TAG EXTRACTION & FILTERING (<!-- design:start/end --> & <!-- storyteller:start/end -->)
# ---------------------------------------------------------------------------
TAG_BLOCK_RE = re.compile(
    r"<!--\s*(design|storyteller):start\s*-->(.*?)<!--\s*\1:end\s*-->",
    re.DOTALL | re.IGNORECASE,
)
TAG_MARKER_ONLY_RE = re.compile(
    r"<!--\s*(?:design|storyteller):(?:start|end)\s*-->",
    re.IGNORECASE,
)


def strip_tagged_blocks(md_text: str) -> str:
    """Remove all <!-- design:start/end --> and <!-- storyteller:start/end --> blocks for player books."""
    cleaned = TAG_BLOCK_RE.sub("", md_text)
    cleaned = TAG_MARKER_ONLY_RE.sub("", cleaned)
    # Collapse consecutive horizontal rules or excess blank lines left behind by removed blocks
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    cleaned = re.sub(r"(?:\n---\s*){2,}", "\n---", cleaned)
    return cleaned.strip() + "\n"


def unwrap_tagged_blocks(md_text: str) -> str:
    """Keep tagged block contents while stripping only the HTML comment markers."""
    cleaned = TAG_MARKER_ONLY_RE.sub("", md_text)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip() + "\n"


def extract_tagged_blocks(md_text: str, tag: str) -> List[str]:
    """Return all inner Markdown blocks matching the given tag ('design' or 'storyteller')."""
    blocks: List[str] = []
    for m in TAG_BLOCK_RE.finditer(md_text):
        if m.group(1).lower() == tag.lower():
            body = m.group(2).strip()
            if body:
                blocks.append(body)
    return blocks


def _shift_headings(md_block: str, min_level: int = 3) -> str:
    """Ensure extracted headings sit cleanly beneath a chapter's H1/H2 source headings."""
    out_lines: List[str] = []
    in_fence = False
    for line in md_block.splitlines():
        st = line.lstrip()
        if st.startswith("```") or st.startswith("~~~"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if not in_fence:
            m = re.match(r"^(#{1,6})(\s+.+)$", line)
            if m:
                new_lvl = min(6, max(min_level, len(m.group(1)) + 1))
                out_lines.append("#" * new_lvl + m.group(2))
                continue
        out_lines.append(line)
    return "\n".join(out_lines)


def build_extracted_chapters(
    pillar_sources: List[Tuple[str, List[Tuple[Path, str]]]],
    tag: str,
    prefix: str,
) -> List[Tuple[Path, str, str]]:
    """Compile extracted tagged blocks grouped by source pillar into virtual Design/Storyteller chapters."""
    chapters: List[Tuple[Path, str, str]] = []
    for pillar_label, files in pillar_sources:
        sections: List[str] = []
        anchor_path: Optional[Path] = None
        for md_path, ch_title in files:
            raw = md_path.read_text(encoding="utf-8", errors="replace")
            blocks = extract_tagged_blocks(raw, tag)
            if not blocks:
                continue
            if anchor_path is None:
                anchor_path = md_path
            rel = md_path.relative_to(REPO_ROOT).as_posix()
            sec_parts = [f"## From: {ch_title}", f"*Source: `{rel}`*", ""]
            for b in blocks:
                sec_parts.append(_shift_headings(b, min_level=3))
                sec_parts.append("")
            sections.append("\n".join(sec_parts).strip())
        if sections and anchor_path is not None:
            ch_title = f"{prefix}: {pillar_label}"
            full_md = f"# {ch_title}\n\n" + "\n\n---\n\n".join(sections) + "\n"
            chapters.append((anchor_path, ch_title, full_md))
    return chapters


def unpack_chapter(entry: Tuple[Any, ...]) -> Tuple[Path, str, Optional[str]]:
    if len(entry) == 3:
        return entry[0], entry[1], entry[2]
    return entry[0], entry[1], None


def build_book_manifests(include_drafts: bool = False) -> Dict[str, Dict[str, Any]]:
    # --- 1. WORLD (Player-Facing) ---
    world_files = discover_md_files(REPO_ROOT / "World", recursive=False)
    world_parts = []
    # Group World files into clean narrative parts while auto-picking up any new World/*.md files
    w_hist = [x for x in world_files if "history" in x[0].stem.lower()]
    w_soc = [x for x in world_files if any(k in x[0].stem.lower() for k in ("worldandlaw", "social"))]
    w_avalon = [x for x in world_files if "avalon" in x[0].stem.lower()]
    assigned = {p for p, _ in (w_hist + w_soc + w_avalon)}
    w_extra = [x for x in world_files if x[0] not in assigned]

    if w_hist:
        world_parts.append((
            "Part I",
            "History of the Reclaimed World",
            "The Neither cycles, the Nine Great Eras, and the foundations of Spire civilization.",
            w_hist,
        ))
    if w_soc:
        world_parts.append((
            "Part II",
            "Geopolitics, Society & Law",
            "Sovereign powers, airship trade, civic order, law enforcement, and the 0–100 social hierarchy.",
            w_soc,
        ))
    if w_avalon:
        world_parts.append((
            "Part III",
            "New Avalon — Capital Spire of Arclean",
            "Megalithic architecture, concentric defenses, transit networks, the 15 Wards, Warrens, Tombs, and Upper Districts.",
            w_avalon,
        ))
    if w_extra:
        world_parts.append((
            "Part IV",
            "Additional Setting Lore",
            "Expanded locations, factions, and setting chapters.",
            w_extra,
        ))

    # --- 2. CLASSES (Player-Facing Core Classes & Archetypes; NPC Classes -> Design Book) ---
    cls_root = REPO_ROOT / "Classes"
    core_class_files = discover_md_files(cls_root / "Core")
    archetype_files = order_with_priority(
        discover_md_files(cls_root / "Archetypes"),
        ["ArchetypeCatalog.md"],
    )
    npc_class_files = discover_md_files(cls_root / "NPC")
    class_parts = [
        (
            "Part I",
            "Core Character Classes",
            "Fifteen playable character classes (Levels 1–10 + Capstone Mastery) built for Spire intrigue and Outland survival.",
            core_class_files,
        ),
        (
            "Part II",
            "Archetypes & Specializations",
            "Multiclassing guidance, archetype integration, and specialized engineering paths.",
            archetype_files,
        ),
    ]
    class_parts = [p for p in class_parts if p[3]]

    # --- 3. RULES (Player-Facing; Primer has its own DOCX; Rare Heritages -> Design Book) ---
    rules_root = REPO_ROOT / "Rules"
    all_p1 = discover_md_files(rules_root / "01_CharacterCreation")
    rare_heritage_files = [x for x in all_p1 if x[0].name.lower() == "rareheritages.md"]
    p1_files = order_with_priority(
        [
            x for x in all_p1
            if x[0].name.lower() not in ("00_starthere_playersprimer.md", "rareheritages.md")
        ],
        ["createacharacter.md", "AncestriesAndHeritages.md", "Backgrounds.md"],
    )
    if include_drafts:
        edges_p = rules_root / "_drafts" / "edges.md"
        if edges_p.exists():
            p1_files.append((edges_p, extract_h1_title(edges_p)))

    p2_files = order_with_priority(
        discover_md_files(rules_root / "02_SkillsAndFeats"),
        ["Skills.md", "feats.md"],
    )
    p3_files = order_with_priority(
        discover_md_files(rules_root / "03_CoreSystems"),
        ["Healing.md", "TheNeither.md", "SocialClassAndCorruptionRules.md", "ResourcesAndWealth.md"],
    )
    p4_files = order_with_priority(
        [
            x for x in discover_md_files(rules_root / "04_EquipmentAndTech")
            if "equipmentlists" not in {part.lower() for part in x[0].parts}
        ],
        [
            "MasterEquipmentList.md",
            "MasterAttachmentsList.md",
            "EquipmentCatalog.md",
            "Tier1_WarrensAndOutcasts.md",
            "Tier2_FreeCitizensAndLaborers.md",
            "Tier3_GuildMembersAndArtisans.md",
            "Tier4_MilitaryAndConstabulary.md",
            "Tier5_AcademiaAndUniversity.md",
            "Tier6_MerchantHousesAndWallMerchants.md",
            "Tier7_NobilityAndGreatHouses.md",
            "RangedWeapons.md",
            "NeitherTeckRules.md",
            "Weapons.md",
            "TacticalRigs.md",
            "Bombardier.md",
        ],
    )
    p5_files = order_with_priority(
        discover_md_files(rules_root / "05_MountsAndRetainers"),
        ["mounts.md", "retainers.md"],
    )

    rules_parts = [
        (
            "Part I",
            "Character Creation & Biological Heritages",
            "Step-by-step character creation and the six biological human heritages.",
            p1_files,
        ),
        (
            "Part II",
            "Skills, Understanding & Feats",
            "Modified skills, social Understanding & Obligation mechanics, and the master feats reference.",
            p2_files,
        ),
        (
            "Part III",
            "Core Mechanics: Healing, The Neither, Status & Wealth",
            "Wound thresholds and mortality, atmospheric and dietary shift rules, social standing mechanics, and currency.",
            p3_files,
        ),
        (
            "Part IV",
            "Equipment, Firearms, NeitherTeck & Bombardier Ordnance",
            "Full Spire equipment catalog, social-tier gear kits, cartridge firearms, NeitherTeck systems, and explosive manifolds.",
            p4_files,
        ),
        (
            "Part V",
            "Mounts & Retainers",
            "Equine social status, Neither beast scaling, Clockwork Horses, and household retainers.",
            p5_files,
        ),
    ]
    rules_parts = [p for p in rules_parts if p[3]]

    # --- 4. CREATURE CODEX (Fauna, Adversaries & Modular Templates) ---
    codex_root = REPO_ROOT / "CreatureCodex"
    codex_main = order_with_priority(
        discover_md_files(codex_root, recursive=False),
        ["01_CreatureCodex.md", "02_NPCs.md"],
    )
    codex_templates = discover_md_files(codex_root / "Templates")
    codex_parts = [
        (
            "Part I",
            "Creature Codex, Fauna & Adversaries",
            "Aberrant human sub-types, wasteland fauna, automatons, hazards, adversary tier matrix, and NPC tags.",
            codex_main,
        ),
        (
            "Part II",
            "Modular Creature Classes & Adaptation Templates",
            "Nine modular enhancement vectors and degenerative flaw templates for scaling beasts, Neither mutants, and engineered horrors.",
            codex_templates,
        ),
    ]
    codex_parts = [p for p in codex_parts if p[3]]

    # --- 5. DESIGN & STORYTELLER COMPENDIUM (Extracted Tags + Rare Heritages + NPC Classes) ---
    all_pillar_sources = [
        ("World & Setting", world_files),
        ("Classes & Archetypes", core_class_files + archetype_files),
        ("Core Rules & Equipment", p1_files + p2_files + p3_files + p4_files + p5_files),
        ("Creature Codex & Templates", codex_main + codex_templates),
    ]
    design_chapters = build_extracted_chapters(all_pillar_sources, "design", "Design Notes")
    storyteller_chapters = build_extracted_chapters(all_pillar_sources, "storyteller", "Storyteller Guidance")

    design_parts: List[Tuple[str, str, str, List[Any]]] = []
    if design_chapters:
        design_parts.append((
            "Part I",
            "Design Philosophy, Balancing & Conversion Notes",
            "System design intent, mathematical balance notes, ORC item/monster reskinning tables, and conversion filters extracted from the core books.",
            design_chapters,
        ))
    if storyteller_chapters:
        design_parts.append((
            "Part II",
            "Storyteller Guidance, Adjudication & Safety Valves",
            "Table adjudication notes, GM balancing levers, encounter safety valves, standalone mount stat blocks, and NPC talents extracted from the core books.",
            storyteller_chapters,
        ))
    if rare_heritage_files:
        design_parts.append((
            "Part III",
            "Storyteller-Gated Rare Heritages",
            "Optional aberrant and outcast heritages (Goblin, Vampire, Beast, Neanderthal) requiring explicit Storyteller approval.",
            rare_heritage_files,
        ))
    if npc_class_files:
        design_parts.append((
            "Part IV",
            "Civilian NPC & Support Classes",
            "Five deliberately lower-powered civilian classes (Commoner, Craftsman, Laborer, Professional, Sailor) for fleshing out Spire life.",
            npc_class_files,
        ))

    return {
        "world": {
            "filename": "Clockwork_world.docx",
            "title": "Clockwork Cities: World & Setting Guide",
            "subtitle": "History, Geopolitics, Social Order, Law & The Capital Spire of New Avalon",
            "description": (
                "A player-facing reference to the world of Clockwork Cities — "
                "covering the Nine Great Eras of History, the Kingdom of Arclean and neighboring powers, "
                "the 0–100 Social Class hierarchy, municipal law, and the fifteen wards of New Avalon."
            ),
            "strip_audience_tags": True,
            "parts": world_parts,
        },
        "classes": {
            "filename": "Clockwork_classes.docx",
            "title": "Clockwork Cities: Player Classes & Archetypes",
            "subtitle": "Fifteen Core Character Classes & Secular Archetypes (Levels 1–10 + Capstone Mastery)",
            "description": (
                "The player-facing character class compendium for Clockwork Cities — featuring all fifteen core "
                "playable classes (Levels 1–10 + Capstone Mastery) and secular archetypes. Civilian NPC classes "
                "and design notes are housed in Clockwork_design.docx."
            ),
            "strip_audience_tags": True,
            "parts": class_parts,
        },
        "rules": {
            "filename": "Clockwork_rules.docx",
            "title": "Clockwork Cities: Core Rules & Equipment",
            "subtitle": "Character Creation, Heritages, Skills, Feats, Healing, The Neither, Equipment, NeitherTeck, Mounts & Retainers",
            "description": (
                "All player-facing mechanical rules for Clockwork Cities (ORC Remaster ruleset): "
                "character creation, biological heritages, skills and Understanding, feats, "
                "wound thresholds, atmospheric exposure, wealth, equipment catalogs, NeitherTeck, firearms, "
                "ordnance, mounts, and retainers."
            ),
            "strip_audience_tags": True,
            "parts": rules_parts,
        },
        "codex": {
            "filename": "Clockwork_CreatureCodex.docx",
            "title": "Clockwork Cities: Creature Codex & Adversaries",
            "subtitle": "Fauna, Aberrants, Automatons, Adversary Matrix & Modular Creature Templates",
            "description": (
                "A streamlined bestiary and adversary reference covering aberrant human sub-types, Neither-mutated "
                "fauna, Clockwork automatons, Spire factions, environmental hazards, the Levels -1 to 14 Adversary "
                "Tier Matrix, and nine modular creature enhancement and adaptation templates."
            ),
            "strip_audience_tags": True,
            "parts": codex_parts,
        },
        "design": {
            "filename": "Clockwork_design.docx",
            "title": "Clockwork Cities: Design & Storyteller Compendium",
            "subtitle": "System Design Philosophy, Storyteller Guidance, Rare Heritages & Civilian NPC Classes",
            "description": (
                "The consolidated Designer and Storyteller companion for Clockwork Cities — collecting all tagged "
                "design rationale, ORC conversion indexes, GM balancing levers, safety valves, standalone encounter "
                "stat blocks, Storyteller-gated Rare Heritages, and the five Civilian NPC classes."
            ),
            "strip_audience_tags": False,
            "parts": design_parts,
        },
    }


# ---------------------------------------------------------------------------
# SVG TO PNG PRE-RENDERER (Headless Chrome/Edge at 2x–3x Print DPI)
# ---------------------------------------------------------------------------
def find_browser() -> Path:
    for p in CHROME_PATHS:
        if p.exists():
            return p
    for cmd in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        found = shutil.which(cmd)
        if found:
            return Path(found)
    raise RuntimeError("Neither Chrome nor Edge found for SVG rasterization.")


def parse_svg_size(svg_path: Path) -> Tuple[int, int]:
    tree = ET.parse(svg_path)
    root = tree.getroot()
    vb = root.attrib.get("viewBox")
    if vb:
        parts = [float(x) for x in re.split(r"[,\s]+", vb.strip()) if x]
        if len(parts) == 4:
            return max(1, int(round(parts[2]))), max(1, int(round(parts[3])))
    w_s = re.sub(r"[^0-9.]", "", root.attrib.get("width", "800"))
    h_s = re.sub(r"[^0-9.]", "", root.attrib.get("height", "600"))
    return max(1, int(round(float(w_s or 800)))), max(1, int(round(float(h_s or 600))))


def optimize_raster_png(png_path: Path) -> None:
    """Quantize large vector-rasterized PNG maps to 256-color palette PNGs (~5-8x smaller, crisp text)."""
    if not png_path.exists() or png_path.stat().st_size < 150_000:
        return
    with Image.open(png_path) as im:
        if im.mode == "P":
            return
        rgb = im.convert("RGB")
        quant = rgb.quantize(colors=256, method=Image.Quantize.FASTOCTREE)
        quant.save(png_path, format="PNG", optimize=True)


def render_svg_to_png(svg_path: Path, browser: Path) -> Tuple[Path, int, int]:
    PNG_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    w, h = parse_svg_size(svg_path)
    out_png = PNG_CACHE_DIR / f"{svg_path.stem}.png"
    scale = 3 if max(w, h) <= 500 else 2

    if not out_png.exists() or out_png.stat().st_mtime < svg_path.stat().st_mtime:
        svg_text = svg_path.read_text(encoding="utf-8", errors="replace")
        html = (
            "<!doctype html><html><head><meta charset='utf-8'><style>"
            f"html,body{{margin:0;padding:0;background:#ffffff;overflow:hidden;width:{w}px;height:{h}px;}}"
            f"svg{{width:{w}px;height:{h}px;display:block;}}"
            f"</style></head><body>{svg_text}</body></html>"
        )
        html_path = PNG_CACHE_DIR / f"{svg_path.stem}.html"
        html_path.write_text(html, encoding="utf-8")
        cmd = [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            f"--window-size={w},{h}",
            f"--force-device-scale-factor={scale}",
            f"--screenshot={out_png}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
        if res.returncode != 0 or not out_png.exists():
            raise RuntimeError(
                f"Failed to rasterize {svg_path.name}: rc={res.returncode}, stderr={res.stderr[:300]}"
            )
        optimize_raster_png(out_png)
        print(f"  [SVG->PNG] {svg_path.name} ({w}x{h} @ {scale}x -> {out_png.stat().st_size:,} bytes)")
    else:
        optimize_raster_png(out_png)
    return out_png, w, h


def prerender_all_svgs() -> Dict[Path, Tuple[Path, int, int]]:
    browser = find_browser()
    svg_map: Dict[Path, Tuple[Path, int, int]] = {}
    for folder in ("World", "Classes", "Rules", "CreatureCodex"):
        root = REPO_ROOT / folder
        if not root.exists():
            continue
        for svg in sorted(root.rglob("*.svg")):
            svg_map[svg.resolve()] = render_svg_to_png(svg, browser)
    return svg_map


# ---------------------------------------------------------------------------
# LATEX, TABLE & MARKDOWN SANITIZATION
# ---------------------------------------------------------------------------
def _replace_balanced_cmd(text: str, cmd: str, transform) -> str:
    pattern = "\\" + cmd + "{"
    while True:
        idx = text.find(pattern)
        if idx == -1:
            break
        start = idx + len(pattern)
        depth = 1
        i = start
        while i < len(text) and depth > 0:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        arg1 = text[start : i - 1]
        if cmd in ("frac", "tfrac"):
            while i < len(text) and text[i] in " \t":
                i += 1
            if i < len(text) and text[i] == "{":
                start2 = i + 1
                depth = 1
                j = start2
                while j < len(text) and depth > 0:
                    if text[j] == "{":
                        depth += 1
                    elif text[j] == "}":
                        depth -= 1
                    j += 1
                arg2 = text[start2 : j - 1]
                rep = transform(arg1, arg2)
                text = text[:idx] + rep + text[j:]
            else:
                text = text[:idx] + arg1 + text[i:]
        else:
            rep = transform(arg1)
            text = text[:idx] + rep + text[i:]
    return text


def latex_to_unicode(expr: str) -> str:
    s = expr.strip()
    s = re.sub(r"\t(?=ext\{)", r"\\t", s)
    s = re.sub(r"\r(?=ceil|floor)", r"\\r", s)

    s = re.sub(r"\\begin\{aligned\}", "", s)
    s = re.sub(r"\\end\{aligned\}", "", s)
    s = s.replace("\\\\", "\n")
    s = s.replace("&", " ")

    for _ in range(4):
        s = _replace_balanced_cmd(
            s,
            "frac",
            lambda a, b: f"({a} / {b})" if (" " in a or "+" in a or "-" in a) else f"{a}/{b}",
        )
        s = _replace_balanced_cmd(s, "tfrac", lambda a, b: f"{a}/{b}")
        s = _replace_balanced_cmd(s, "text", lambda a: a)
        s = _replace_balanced_cmd(s, "textbf", lambda a: a)
        s = _replace_balanced_cmd(s, "mathbf", lambda a: a)

    replacements = [
        (r"\left\lceil", "⌈"),
        (r"\right\rceil", "⌉"),
        (r"\left\lfloor", "⌊"),
        (r"\right\rfloor", "⌋"),
        (r"\left(", "("),
        (r"\right)", ")"),
        (r"\left[", "["),
        (r"\right]", "]"),
        (r"\lceil", "⌈"),
        (r"\rceil", "⌉"),
        (r"\lfloor", "⌊"),
        (r"\rfloor", "⌋"),
        (r"\times", "×"),
        (r"\le", "≤"),
        (r"\ge", "≥"),
        (r"\rightarrow", "→"),
        (r"\max", "max"),
        (r"\quad", "   "),
        (r"\ ", " "),
        (r"\%", "%"),
    ]
    for old, new in replacements:
        s = s.replace(old, new)

    lines = []
    for ln in s.splitlines():
        ln = re.sub(r"[ \t]{2,}", "  ", ln).strip()
        if ln:
            lines.append(ln)
    return "\n".join(lines)


def _normalize_markdown_tables(text: str) -> str:
    """Fix missing blank lines before tables, mismatched separator counts, and short body rows."""
    lines = text.split("\n")
    out: List[str] = []
    i = 0
    sep_cell_re = re.compile(r"^:?-{2,}:?$")

    def is_pipe_row(s: str) -> bool:
        st = s.strip()
        return st.startswith("|") and st.endswith("|") and st.count("|") >= 2

    def split_pipe_cells(s: str) -> List[str]:
        return [c.strip() for c in s.strip().strip("|").split("|")]

    def is_sep_row(s: str) -> bool:
        if not is_pipe_row(s):
            return False
        cells = split_pipe_cells(s)
        return len(cells) >= 1 and all(bool(sep_cell_re.match(c)) for c in cells)

    while i < len(lines):
        if i + 1 < len(lines) and is_pipe_row(lines[i]) and is_sep_row(lines[i + 1]):
            if out and out[-1].strip() != "" and not is_pipe_row(out[-1]):
                out.append("")
            hdr_cells = split_pipe_cells(lines[i])
            ncols = len(hdr_cells)
            sep_cells = split_pipe_cells(lines[i + 1])
            if len(sep_cells) != ncols:
                if len(sep_cells) < ncols:
                    sep_cells.extend(["---"] * (ncols - len(sep_cells)))
                else:
                    sep_cells = sep_cells[:ncols]
            out.append(lines[i])
            out.append("| " + " | ".join(sep_cells) + " |")
            i += 2
            while i < len(lines) and is_pipe_row(lines[i]):
                row_cells = split_pipe_cells(lines[i])
                if len(row_cells) < ncols:
                    row_cells.extend([""] * (ncols - len(row_cells)))
                    out.append("| " + " | ".join(row_cells) + " |")
                else:
                    out.append(lines[i])
                i += 1
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def preprocess_markdown(raw_text: str) -> str:
    text = raw_text.replace("\r\n", "\n")
    text = re.sub(r"\t(?=ext\{)", r"\\t", text)
    text = re.sub(r"\r(?=ceil|floor)", r"\\r", text)
    text = re.sub(r"\n(?=ceil\$|floor\$)", r"\\r", text)

    text = re.sub(
        r"\\\\(text|textbf|mathbf|frac|tfrac|lfloor|rfloor|lceil|rceil|times|le|ge|rightarrow|left|right|max|quad)\b",
        r"\\\1",
        text,
    )

    lines = text.split("\n")
    cleaned_lines: List[str] = []
    in_top_meta = False
    seen_h1 = False
    repo_meta_keys = (
        "**Location:**",
        "**Setting Reference:**",
        "**Authoritative Reference:**",
        "**Precedence:**",
        "**Document:**",
        "**Topic:**",
        "**Source:**",
    )
    for line in lines:
        stripped = line.strip()
        if not seen_h1 and stripped.startswith("# "):
            seen_h1 = True
            in_top_meta = True
            cleaned_lines.append(line)
            continue
        if in_top_meta:
            if stripped.startswith("## ") or stripped == "---":
                in_top_meta = False
                if stripped == "---":
                    continue
                cleaned_lines.append(line)
                continue
            if stripped.startswith("- ") and any(k in stripped for k in repo_meta_keys):
                continue
        cleaned_lines.append(line)
    text = "\n".join(cleaned_lines)

    text = _normalize_markdown_tables(text)

    def _disp_math(m: re.Match) -> str:
        inner = latex_to_unicode(m.group(1))
        return f"\n```clockwork_math\n{inner}\n```\n"

    text = re.sub(r"(?m)^[ \t]*\$\$([\s\S]*?)\$\$[ \t]*$", _disp_math, text)
    text = re.sub(r"\$\$([^$\n]+?)\$\$", lambda m: latex_to_unicode(m.group(1)), text)

    text = re.sub(
        r"(?<!\$)\$(\s*[^$\n]*\\(?:text|textbf|mathbf|frac|tfrac|lfloor|rfloor|lceil|rceil|times|le|ge|rightarrow|left|right)[^$\n]*)\$(?!\$)",
        lambda m: latex_to_unicode(m.group(1)),
        text,
    )
    text = re.sub(r"(?<!\$)\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\$)", lambda m: latex_to_unicode(m.group(1)), text)

    latex_frag_re = re.compile(
        r"(?:\\(?:times|le|ge|lfloor|rfloor|lceil|rceil|frac|tfrac|text|textbf|mathbf|rightarrow)\b(?:\{[^}]*\})*(?:\s*[+\-*/=()]?\s*(?:\\(?:times|le|ge|lfloor|rfloor|lceil|rceil|frac|tfrac|text|textbf|mathbf|rightarrow)\b(?:\{[^}]*\})*|[A-Za-z0-9_]+))*)\$?"
    )
    text = latex_frag_re.sub(lambda m: latex_to_unicode(m.group(0).rstrip("$")), text)

    return text


# ---------------------------------------------------------------------------
# WORD XML HELPERS
# ---------------------------------------------------------------------------
def set_cell_shading(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag == qn("w:shd"):
            tcPr.remove(child)
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_margins(cell, top=65, bottom=65, left=105, right=105) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag == qn("w:tcMar"):
            tcPr.remove(child)
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f"</w:tcMar>"
    )
    tcPr.append(tcMar)


def set_table_borders(table, border_hex=HEX_BORDER, sz="4") -> None:
    tblPr = table._tbl.tblPr
    for child in list(tblPr):
        if child.tag == qn("w:tblBorders"):
            tblPr.remove(child)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{HEX_NAVY}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{border_hex}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def set_callout_borders(table, accent_hex: str, border_hex: str = "E2E8F0") -> None:
    tblPr = table._tbl.tblPr
    for child in list(tblPr):
        if child.tag == qn("w:tblBorders"):
            tblPr.remove(child)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{accent_hex}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def set_box_borders(table, border_hex: str = HEX_BORDER) -> None:
    tblPr = table._tbl.tblPr
    for child in list(tblPr):
        if child.tag == qn("w:tblBorders"):
            tblPr.remove(child)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def set_borderless_table(table) -> None:
    tblPr = table._tbl.tblPr
    for child in list(tblPr):
        if child.tag == qn("w:tblBorders"):
            tblPr.remove(child)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/><w:bottom w:val="none"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/>'
        f'<w:insideH w:val="none"/><w:insideV w:val="none"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def set_row_cant_split(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def set_row_header(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def add_paragraph_bottom_border(paragraph, color_hex=HEX_BRASS, sz="12") -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="4" w:color="{color_hex}"/>'
        f"</w:pBdr>"
    )
    pPr.append(pBdr)


def add_xml_field(paragraph, instr: str, font_size: float = 8.5, color: RGBColor = RGB_MUTED) -> None:
    run = paragraph.add_run()
    run.font.name = "Calibri"
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> {instr} </w:instrText>')
    fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>')
    fldChar3 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def enable_update_fields_on_open(doc: docx.Document) -> None:
    settings = doc.settings.element
    update_fields = parse_xml(f'<w:updateFields {nsdecls("w")} w:val="true"/>')
    settings.append(update_fields)


def set_cell_width_dxa(cell, width_inches: float) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag == qn("w:tcW"):
            tcPr.remove(child)
    w_dxa = int(round(width_inches * 1440))
    tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w_dxa}" w:type="dxa"/>'))


def set_table_fixed_layout(table, total_width_inches: float) -> None:
    tblPr = table._tbl.tblPr
    w_dxa = int(round(total_width_inches * 1440))
    for child in list(tblPr):
        if child.tag in (qn("w:tblW"), qn("w:tblLayout")):
            tblPr.remove(child)
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{w_dxa}" w:type="dxa"/>'))
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))


# ---------------------------------------------------------------------------
# DOCUMENT STYLES, COVER, TOC & PART DIVIDERS
# ---------------------------------------------------------------------------
def create_styled_document(book: Dict[str, Any], date_label: str) -> docx.Document:
    doc = docx.Document()
    enable_update_fields_on_open(doc)

    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11.0)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)
    section.top_margin = Inches(0.70)
    section.bottom_margin = Inches(0.70)
    section.header_distance = Inches(0.32)
    section.footer_distance = Inches(0.32)
    section.different_first_page_header_footer = True

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.0)
    normal.font.color.rgb = RGB_BODY
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(4.5)
    normal.paragraph_format.line_spacing = 1.15

    heading_specs = {
        "Heading 1": ("Georgia", 18.0, RGB_NAVY, 10, 6, True),
        "Heading 2": ("Georgia", 13.5, RGB_BRASS, 12, 4, True),
        "Heading 3": ("Calibri", 11.5, RGB_SLATE, 9, 3, True),
        "Heading 4": ("Calibri", 10.5, RGB_NAVY, 7, 2, True),
        "Heading 5": ("Calibri", 10.0, RGB_BRASS, 5, 2, True),
    }
    for name, (fname, size, color, sb, sa, bold) in heading_specs.items():
        st = doc.styles[name]
        st.font.name = fname
        st.font.size = Pt(size)
        st.font.bold = bold
        st.font.color.rgb = color
        st.paragraph_format.space_before = Pt(sb)
        st.paragraph_format.space_after = Pt(sa)
        st.paragraph_format.keep_with_next = True

    header = section.header
    header.paragraphs[0].text = ""
    htbl = header.add_table(rows=1, cols=2, width=Inches(7.2))
    htbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_borderless_table(htbl)
    set_table_fixed_layout(htbl, 7.2)
    hl, hr = htbl.rows[0].cells
    set_cell_width_dxa(hl, 4.6)
    set_cell_width_dxa(hr, 2.6)
    phl = hl.paragraphs[0]
    phl.paragraph_format.space_after = Pt(2)
    rl = phl.add_run(book["title"])
    rl.font.name = "Georgia"
    rl.font.size = Pt(8.5)
    rl.font.italic = True
    rl.font.color.rgb = RGB_MUTED
    phr = hr.paragraphs[0]
    phr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    phr.paragraph_format.space_after = Pt(2)
    rr = phr.add_run("Clockwork Cities  •  Playtest Edition")
    rr.font.name = "Calibri"
    rr.font.size = Pt(8.5)
    rr.font.color.rgb = RGB_MUTED
    for cell in (hl, hr):
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(
            parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
                f"</w:tcBorders>"
            )
        )

    footer = section.footer
    footer.paragraphs[0].text = ""
    ftbl = footer.add_table(rows=1, cols=2, width=Inches(7.2))
    ftbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_borderless_table(ftbl)
    set_table_fixed_layout(ftbl, 7.2)
    fl, fr = ftbl.rows[0].cells
    set_cell_width_dxa(fl, 3.6)
    set_cell_width_dxa(fr, 3.6)
    for cell in (fl, fr):
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(
            parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>'
                f"</w:tcBorders>"
            )
        )
    pfl = fl.paragraphs[0]
    pfl.paragraph_format.space_before = Pt(3)
    pfl.paragraph_format.space_after = Pt(0)
    rfl = pfl.add_run(f"Compiled: {date_label}  |  Print Edition")
    rfl.font.name = "Calibri"
    rfl.font.size = Pt(8.5)
    rfl.font.color.rgb = RGB_MUTED

    pfr = fr.paragraphs[0]
    pfr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pfr.paragraph_format.space_before = Pt(3)
    pfr.paragraph_format.space_after = Pt(0)
    r1 = pfr.add_run("Page ")
    r1.font.name = "Calibri"
    r1.font.size = Pt(8.5)
    r1.font.color.rgb = RGB_MUTED
    add_xml_field(pfr, "PAGE", 8.5, RGB_MUTED)
    r2 = pfr.add_run(" of ")
    r2.font.name = "Calibri"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = RGB_MUTED
    add_xml_field(pfr, "NUMPAGES", 8.5, RGB_MUTED)

    return doc


def add_cover_page(doc: docx.Document, book: Dict[str, Any], date_label: str) -> None:
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(48)
    sp.paragraph_format.space_after = Pt(0)

    p_eye = doc.add_paragraph()
    p_eye.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eye.paragraph_format.space_after = Pt(10)
    r_eye = p_eye.add_run("CLOCKWORK CITIES  •  PLAYTEST COMPENDIUM")
    r_eye.font.name = "Calibri"
    r_eye.font.size = Pt(11.0)
    r_eye.font.bold = True
    r_eye.font.color.rgb = RGB_BRASS

    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(banner, 6.8)
    cell = banner.rows[0].cells[0]
    set_cell_width_dxa(cell, 6.8)
    set_cell_shading(cell, "F8F9FB")
    set_cell_margins(cell, top=280, bottom=280, left=240, right=240)
    banner._tbl.tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="double" w:sz="12" w:space="0" w:color="{HEX_NAVY}"/>'
            f'<w:bottom w:val="double" w:sz="12" w:space="0" w:color="{HEX_NAVY}"/>'
            f'<w:left w:val="none"/><w:right w:val="none"/>'
            f"</w:tblBorders>"
        )
    )

    pt = cell.paragraphs[0]
    pt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pt.paragraph_format.space_after = Pt(8)
    rt = pt.add_run(book["title"])
    rt.font.name = "Georgia"
    rt.font.size = Pt(24.0)
    rt.font.bold = True
    rt.font.color.rgb = RGB_NAVY

    ps = cell.add_paragraph()
    ps.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ps.paragraph_format.space_after = Pt(0)
    rs = ps.add_run(book["subtitle"])
    rs.font.name = "Georgia"
    rs.font.size = Pt(12.0)
    rs.font.italic = True
    rs.font.color.rgb = RGB_BRASS

    pd = doc.add_paragraph()
    pd.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pd.paragraph_format.space_before = Pt(22)
    pd.paragraph_format.space_after = Pt(22)
    pd.paragraph_format.left_indent = Inches(0.4)
    pd.paragraph_format.right_indent = Inches(0.4)
    rd = pd.add_run(book["description"])
    rd.font.name = "Calibri"
    rd.font.size = Pt(10.5)
    rd.font.color.rgb = RGB_BODY

    ov_head = doc.add_paragraph()
    ov_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ov_head.paragraph_format.space_before = Pt(8)
    ov_head.paragraph_format.space_after = Pt(8)
    rov = ov_head.add_run("VOLUME OVERVIEW")
    rov.font.name = "Calibri"
    rov.font.size = Pt(10.0)
    rov.font.bold = True
    rov.font.color.rgb = RGB_SLATE

    tbl = doc.add_table(rows=len(book["parts"]) + 1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(tbl, 6.6)
    set_table_borders(tbl, HEX_BORDER, "4")

    hdr = tbl.rows[0]
    set_row_header(hdr)
    set_row_cant_split(hdr)
    for idx, (col_txt, w_in) in enumerate([("Section", 2.2), ("Included Chapters", 4.4)]):
        c = hdr.cells[idx]
        set_cell_width_dxa(c, w_in)
        set_cell_shading(c, HEX_NAVY)
        set_cell_margins(c, top=70, bottom=70, left=100, right=100)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(col_txt)
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGB_WHITE

    for row_i, (part_num, part_title, _part_desc, chapters) in enumerate(book["parts"], start=1):
        row = tbl.rows[row_i]
        set_row_cant_split(row)
        c0, c1 = row.cells[0], row.cells[1]
        set_cell_width_dxa(c0, 2.2)
        set_cell_width_dxa(c1, 4.4)
        if row_i % 2 == 0:
            set_cell_shading(c0, HEX_ALT_ROW)
            set_cell_shading(c1, HEX_ALT_ROW)
        set_cell_margins(c0, top=60, bottom=60, left=100, right=100)
        set_cell_margins(c1, top=60, bottom=60, left=100, right=100)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0a = p0.add_run(f"{part_num}: ")
        r0a.font.bold = True
        r0a.font.size = Pt(9.0)
        r0a.font.color.rgb = RGB_BRASS
        r0b = p0.add_run(part_title)
        r0b.font.bold = True
        r0b.font.size = Pt(9.0)
        r0b.font.color.rgb = RGB_NAVY

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        ch_names = "  •  ".join(unpack_chapter(ch)[1] for ch in chapters)
        r1 = p1.add_run(ch_names)
        r1.font.size = Pt(8.8)
        r1.font.color.rgb = RGB_BODY

    pf = doc.add_paragraph()
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.paragraph_format.space_before = Pt(28)
    pf.paragraph_format.space_after = Pt(0)
    rf = pf.add_run(f"Clockwork Cities  •  ORC License Supplement  •  Compiled: {date_label}")
    rf.font.name = "Calibri"
    rf.font.size = Pt(9.0)
    rf.font.color.rgb = RGB_MUTED

    doc.add_page_break()


def add_legal_notice_page(doc: docx.Document, renderer: "MarkdownDocxRenderer") -> None:
    """Insert Page 2: Copyright, ORC License Notice & Trademark Disclaimer from Tools/LEGAL_AND_ORC_NOTICE.md."""
    if not LEGAL_NOTICE_PATH.exists():
        raise FileNotFoundError(
            f"Mandatory legal notice file missing: {LEGAL_NOTICE_PATH}. "
            "Cannot generate DOCX without Copyright & ORC License disclaimer."
        )

    p_hdr = doc.add_paragraph()
    p_hdr.paragraph_format.space_before = Pt(0)
    p_hdr.paragraph_format.space_after = Pt(8)
    add_paragraph_bottom_border(p_hdr, HEX_NAVY, "12")
    rh = p_hdr.add_run("Copyright, ORC License & Compatibility Notice")
    rh.font.name = "Georgia"
    rh.font.size = Pt(16.0)
    rh.font.bold = True
    rh.font.color.rgb = RGB_NAVY

    # Render LEGAL_AND_ORC_NOTICE.md inside a clean subtle bordered colophon box (in_box=True keeps it out of TOC)
    raw = LEGAL_NOTICE_PATH.read_text(encoding="utf-8", errors="replace")
    # Drop the top H1 since we already rendered a dedicated page header
    lines = raw.splitlines()
    if lines and lines[0].strip().startswith("# "):
        raw = "\n".join(lines[1:]).lstrip()

    tokens = renderer.md_parser(raw)

    box = doc.add_table(rows=1, cols=1)
    box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(box, 7.1)
    set_box_borders(box, HEX_BORDER)
    cell = box.rows[0].cells[0]
    set_cell_width_dxa(cell, 7.1)
    set_cell_shading(cell, "FAFBFD")
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)

    first_p = cell.paragraphs[0]
    renderer._render_blocks(tokens, container=cell, source_dir=LEGAL_NOTICE_PATH.parent, in_box=True)
    if len(cell.paragraphs) > 1 and not first_p.text:
        first_p._element.getparent().remove(first_p._element)

    doc.add_page_break()


def add_toc_page(doc: docx.Document, book: Dict[str, Any]) -> None:
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(8)
    add_paragraph_bottom_border(p_title, HEX_NAVY, "12")
    rt = p_title.add_run("Table of Contents")
    rt.font.name = "Georgia"
    rt.font.size = Pt(18.0)
    rt.font.bold = True
    rt.font.color.rgb = RGB_NAVY

    p_hint = doc.add_paragraph()
    p_hint.paragraph_format.space_after = Pt(8)
    rh = p_hint.add_run(
        "Tip for Microsoft Word: Click \"Yes\" if prompted to update fields on open, or right-click below "
        "and select Update Field to refresh exact page numbers for your printer settings."
    )
    rh.font.size = Pt(8.5)
    rh.font.italic = True
    rh.font.color.rgb = RGB_MUTED

    p_toc = doc.add_paragraph()
    p_toc.paragraph_format.space_after = Pt(12)
    run = p_toc.add_run()
    fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    instrText = parse_xml(
        f'<w:instrText {nsdecls("w")} xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText>'
    )
    fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>')
    fldChar3 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    placeholder = p_toc.add_run("(Right-click → Update Field in Word to display page numbers)")
    placeholder.font.size = Pt(9.0)
    placeholder.font.italic = True
    placeholder.font.color.rgb = RGB_MUTED
    run_end = p_toc.add_run()
    run_end._r.append(fldChar3)

    p_idx = doc.add_paragraph()
    p_idx.paragraph_format.space_before = Pt(10)
    p_idx.paragraph_format.space_after = Pt(6)
    add_paragraph_bottom_border(p_idx, HEX_BORDER, "6")
    ri = p_idx.add_run("Complete Chapter Directory")
    ri.font.name = "Georgia"
    ri.font.size = Pt(12.0)
    ri.font.bold = True
    ri.font.color.rgb = RGB_SLATE

    ch_counter = 1
    for part_num, part_title, _desc, chapters in book["parts"]:
        pp = doc.add_paragraph()
        pp.paragraph_format.space_before = Pt(7)
        pp.paragraph_format.space_after = Pt(2)
        pp.paragraph_format.keep_with_next = True
        rp1 = pp.add_run(f"{part_num} — {part_title}")
        rp1.font.name = "Georgia"
        rp1.font.size = Pt(10.5)
        rp1.font.bold = True
        rp1.font.color.rgb = RGB_BRASS
        for ch_entry in chapters:
            _path, ch_title, _override = unpack_chapter(ch_entry)
            pc = doc.add_paragraph()
            pc.paragraph_format.left_indent = Inches(0.25)
            pc.paragraph_format.space_before = Pt(0)
            pc.paragraph_format.space_after = Pt(1.5)
            rc1 = pc.add_run(f"Chapter {ch_counter}.  ")
            rc1.font.bold = True
            rc1.font.size = Pt(9.5)
            rc1.font.color.rgb = RGB_NAVY
            rc2 = pc.add_run(ch_title)
            rc2.font.size = Pt(9.5)
            rc2.font.color.rgb = RGB_BODY
            ch_counter += 1


def add_part_divider(
    doc: docx.Document, part_num: str, part_title: str, part_desc: str, chapters: List[Tuple[Path, str]]
) -> None:
    doc.add_page_break()

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(110)
    sp.paragraph_format.space_after = Pt(0)

    p_num = doc.add_paragraph()
    p_num.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_num.paragraph_format.space_after = Pt(6)
    rn = p_num.add_run(part_num.upper())
    rn.font.name = "Calibri"
    rn.font.size = Pt(12.0)
    rn.font.bold = True
    rn.font.color.rgb = RGB_BRASS

    box = doc.add_table(rows=1, cols=1)
    box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_fixed_layout(box, 6.2)
    cell = box.rows[0].cells[0]
    set_cell_width_dxa(cell, 6.2)
    set_cell_shading(cell, "F8F9FB")
    set_cell_margins(cell, top=200, bottom=200, left=200, right=200)
    box._tbl.tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="12" w:space="0" w:color="{HEX_BRASS}"/>'
            f'<w:bottom w:val="single" w:sz="12" w:space="0" w:color="{HEX_BRASS}"/>'
            f'<w:left w:val="none"/><w:right w:val="none"/>'
            f"</w:tblBorders>"
        )
    )
    pt = cell.paragraphs[0]
    pt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pt.paragraph_format.space_after = Pt(6)
    rt = pt.add_run(part_title)
    rt.font.name = "Georgia"
    rt.font.size = Pt(20.0)
    rt.font.bold = True
    rt.font.color.rgb = RGB_NAVY

    pd = cell.add_paragraph()
    pd.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pd.paragraph_format.space_after = Pt(0)
    rd = pd.add_run(part_desc)
    rd.font.name = "Calibri"
    rd.font.size = Pt(10.5)
    rd.font.italic = True
    rd.font.color.rgb = RGB_SLATE

    plh = doc.add_paragraph()
    plh.alignment = WD_ALIGN_PARAGRAPH.CENTER
    plh.paragraph_format.space_before = Pt(24)
    plh.paragraph_format.space_after = Pt(8)
    rlh = plh.add_run("IN THIS SECTION")
    rlh.font.size = Pt(9.0)
    rlh.font.bold = True
    rlh.font.color.rgb = RGB_MUTED

    for ch_entry in chapters:
        _path, ch_title, _override = unpack_chapter(ch_entry)
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_before = Pt(1)
        pc.paragraph_format.space_after = Pt(2.5)
        rc = pc.add_run(f"◆  {ch_title}")
        rc.font.size = Pt(10.0)
        rc.font.color.rgb = RGB_BODY


# ---------------------------------------------------------------------------
# MARKDOWN AST -> DOCX RENDERER
# ---------------------------------------------------------------------------
class MarkdownDocxRenderer:
    def __init__(self, doc: docx.Document, svg_map: Dict[Path, Tuple[Path, int, int]]) -> None:
        self.doc = doc
        self.svg_map = svg_map
        self.md_parser = mistune.create_markdown(
            renderer="ast", plugins=["table", "strikethrough"]
        )
        self.stats = {"chapters": 0, "tables": 0, "images": 0, "callouts": 0, "code_blocks": 0}

    def render_chapter(
        self,
        md_path: Path,
        chapter_num: int,
        display_title: str,
        override_raw: Optional[str] = None,
        strip_audience_tags: bool = True,
    ) -> None:
        self.doc.add_page_break()
        self.stats["chapters"] += 1

        if override_raw is not None:
            raw = override_raw
        else:
            raw = md_path.read_text(encoding="utf-8", errors="replace")
            raw = strip_tagged_blocks(raw) if strip_audience_tags else unwrap_tagged_blocks(raw)
        cleaned = preprocess_markdown(raw)
        tokens = self.md_parser(cleaned)

        p_eyebrow = self.doc.add_paragraph()
        p_eyebrow.paragraph_format.space_before = Pt(0)
        p_eyebrow.paragraph_format.space_after = Pt(2)
        p_eyebrow.paragraph_format.keep_with_next = True
        re_run = p_eyebrow.add_run(f"CHAPTER {chapter_num}")
        re_run.font.name = "Calibri"
        re_run.font.size = Pt(9.0)
        re_run.font.bold = True
        re_run.font.color.rgb = RGB_BRASS

        first_non_blank = next((t for t in tokens if t.get("type") != "blank_line"), None)
        if not first_non_blank or first_non_blank.get("type") != "heading" or first_non_blank.get("attrs", {}).get("level") != 1:
            h1 = self.doc.add_heading(display_title, level=1)
            add_paragraph_bottom_border(h1, HEX_NAVY, "12")

        self._render_blocks(tokens, container=self.doc, source_dir=md_path.parent)

    def _render_blocks(
        self,
        tokens: List[Dict[str, Any]],
        container: Any,
        source_dir: Path,
        list_depth: int = 0,
        in_box: bool = False,
    ) -> None:
        for tok in tokens:
            ttype = tok.get("type")
            if ttype == "blank_line":
                continue
            elif ttype == "heading":
                self._render_heading(tok, container, in_box=in_box)
            elif ttype == "paragraph":
                self._render_paragraph(tok, container, source_dir, in_box=in_box)
            elif ttype == "list":
                self._render_list(tok, container, source_dir, list_depth=list_depth, in_box=in_box)
            elif ttype == "table":
                self._render_table(tok, container, source_dir)
            elif ttype == "block_quote":
                self._render_blockquote(tok, container, source_dir)
            elif ttype == "block_code":
                self._render_code_block(tok, container)
            elif ttype == "thematic_break":
                if not in_box:
                    p = container.add_paragraph()
                    p.paragraph_format.space_before = Pt(4)
                    p.paragraph_format.space_after = Pt(6)
                    add_paragraph_bottom_border(p, HEX_BORDER, "6")
            elif ttype == "block_html":
                raw_html = tok.get("raw", "").strip()
                if raw_html and raw_html.lower() not in ("<br>", "<br/>", "<br />"):
                    txt = re.sub(r"<[^>]+>", "", raw_html).strip()
                    if txt:
                        p = container.add_paragraph(txt)
                        p.paragraph_format.space_after = Pt(3)

    def _render_heading(self, tok: Dict[str, Any], container: Any, in_box: bool = False) -> None:
        level = min(5, max(1, int(tok.get("attrs", {}).get("level", 2))))
        children = tok.get("children", [])
        if in_box:
            p = container.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            self._render_inline(children, p, bold=True, color=RGB_NAVY, font_size=10.0)
            return

        h = container.add_heading("", level=level)
        self._render_inline(children, h, inherit_style=True)
        if level == 1:
            add_paragraph_bottom_border(h, HEX_NAVY, "12")
        elif level == 2:
            add_paragraph_bottom_border(h, HEX_BORDER, "6")

    def _render_paragraph(
        self,
        tok: Dict[str, Any],
        container: Any,
        source_dir: Path,
        in_box: bool = False,
        font_size: Optional[float] = None,
        italic_default: bool = False,
    ) -> None:
        children = tok.get("children", [])
        non_empty = [
            c for c in children
            if not (c.get("type") == "text" and not c.get("raw", "").strip())
            and c.get("type") != "softbreak"
        ]
        if len(non_empty) == 1 and non_empty[0].get("type") == "image":
            self._render_image(non_empty[0], container, source_dir)
            return

        p = container.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3.5 if in_box else 4.5)
        self._render_inline(
            children,
            p,
            italic=italic_default,
            font_size=font_size,
            source_dir=source_dir,
            container=container,
        )

    def _render_image(self, tok: Dict[str, Any], container: Any, source_dir: Path) -> None:
        attrs = tok.get("attrs", {})
        url = attrs.get("url", "")
        alt = self._extract_plain_text(tok.get("children", [])).strip()
        img_path = (source_dir / url).resolve()

        png_path: Optional[Path] = None
        orig_w, orig_h = 800, 600

        if img_path.suffix.lower() == ".svg":
            if img_path in self.svg_map:
                png_path, orig_w, orig_h = self.svg_map[img_path]
        elif img_path.exists():
            png_path = img_path
            with Image.open(img_path) as im:
                orig_w, orig_h = im.size

        if not png_path or not png_path.exists():
            p = container.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(f"[Diagram: {alt or url}]")
            r.font.italic = True
            r.font.color.rgb = RGB_MUTED
            return

        self.stats["images"] += 1

        if max(orig_w, orig_h) <= 500:
            target_w = min(4.2, max(0.85, orig_w / 120.0))
            target_h = target_w * (orig_h / orig_w)
        else:
            max_w = 6.85
            max_h = 8.10
            scale = min(max_w / orig_w, max_h / orig_h)
            target_w = orig_w * scale
            target_h = orig_h * scale

        p_img = container.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = bool(alt)
        run = p_img.add_run()
        run.add_picture(str(png_path), width=Inches(target_w), height=Inches(target_h))

        if alt:
            p_cap = container.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(8)
            rc = p_cap.add_run(f"Figure: {alt}")
            rc.font.name = "Calibri"
            rc.font.size = Pt(8.5)
            rc.font.italic = True
            rc.font.color.rgb = RGB_MUTED

    def _render_list(
        self,
        tok: Dict[str, Any],
        container: Any,
        source_dir: Path,
        list_depth: int = 0,
        in_box: bool = False,
    ) -> None:
        ordered = bool(tok.get("attrs", {}).get("ordered", False))
        start = int(tok.get("attrs", {}).get("start", 1) or 1)
        items = tok.get("children", [])
        bullets = ["•", "◦", "▪", "–"]

        for idx, item in enumerate(items):
            marker = f"{start + idx}." if ordered else bullets[min(list_depth, len(bullets) - 1)]
            item_children = item.get("children", [])
            first_para = True
            for sub in item_children:
                stype = sub.get("type")
                if stype in ("block_text", "paragraph"):
                    p = container.add_paragraph()
                    indent_in = 0.24 * (list_depth + 1)
                    p.paragraph_format.left_indent = Inches(indent_in)
                    p.paragraph_format.first_line_indent = Inches(-0.16 if first_para else 0.0)
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(2.5)
                    p.paragraph_format.line_spacing = 1.12
                    if first_para:
                        rm = p.add_run(f"{marker}  ")
                        rm.font.name = "Calibri"
                        rm.font.size = Pt(9.5 if in_box else 10.0)
                        rm.font.bold = ordered
                        rm.font.color.rgb = RGB_BRASS if list_depth == 0 else RGB_SLATE
                        first_para = False
                    self._render_inline(
                        sub.get("children", []),
                        p,
                        font_size=9.5 if in_box else None,
                        source_dir=source_dir,
                        container=container,
                    )
                elif stype == "list":
                    self._render_list(sub, container, source_dir, list_depth=list_depth + 1, in_box=in_box)
                elif stype == "block_code":
                    self._render_code_block(sub, container)
                elif stype == "table":
                    self._render_table(sub, container, source_dir)
                elif stype == "block_quote":
                    self._render_blockquote(sub, container, source_dir)

    def _render_blockquote(self, tok: Dict[str, Any], container: Any, source_dir: Path) -> None:
        self.stats["callouts"] += 1
        children = tok.get("children", [])

        alert_type: Optional[str] = None
        if children and children[0].get("type") == "paragraph":
            first_inlines = list(children[0].get("children", []))
            lead_txt = ""
            lead_count = 0
            while lead_count < len(first_inlines) and first_inlines[lead_count].get("type") == "text":
                lead_txt += first_inlines[lead_count].get("raw", "")
                lead_count += 1
            m = re.match(r"^\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*", lead_txt)
            if m:
                alert_type = m.group(1)
                remainder = lead_txt[m.end() :]
                rest_inlines = first_inlines[lead_count:]
                if remainder.strip():
                    new_first = [{"type": "text", "raw": remainder}] + rest_inlines
                else:
                    new_first = rest_inlines
                    while new_first and new_first[0].get("type") in ("softbreak", "linebreak"):
                        new_first = new_first[1:]
                if new_first:
                    children = [{"type": "paragraph", "children": new_first}] + children[1:]
                else:
                    children = children[1:]

        if alert_type and alert_type in ALERT_STYLES:
            label, accent_hex, fill_hex = ALERT_STYLES[alert_type]
        else:
            label, accent_hex, fill_hex = None, HEX_SLATE, "F7F9FB"

        tbl = container.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_fixed_layout(tbl, 7.0)
        set_callout_borders(tbl, accent_hex)
        row = tbl.rows[0]
        set_row_cant_split(row)
        cell = row.cells[0]
        set_cell_width_dxa(cell, 7.0)
        set_cell_shading(cell, fill_hex)
        set_cell_margins(cell, top=90, bottom=90, left=150, right=140)

        first_default_p = cell.paragraphs[0]
        if label:
            first_default_p.paragraph_format.space_before = Pt(0)
            first_default_p.paragraph_format.space_after = Pt(3)
            rl = first_default_p.add_run(label)
            rl.font.name = "Calibri"
            rl.font.size = Pt(9.5)
            rl.font.bold = True
            rl.font.color.rgb = RGBColor.from_string(accent_hex)
            self._render_blocks(children, container=cell, source_dir=source_dir, in_box=True)
        else:
            self._render_blocks(children, container=cell, source_dir=source_dir, in_box=True)
            if len(cell.paragraphs) > 1 and not first_default_p.text:
                first_default_p._element.getparent().remove(first_default_p._element)

        spacer = container.add_paragraph()
        spacer.paragraph_format.space_before = Pt(0)
        spacer.paragraph_format.space_after = Pt(4)

    def _render_code_block(self, tok: Dict[str, Any], container: Any) -> None:
        self.stats["code_blocks"] += 1
        info = (tok.get("attrs") or {}).get("info", "") or ""
        raw = tok.get("raw", "").rstrip("\n")

        if info.strip() == "clockwork_math":
            tbl = container.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_fixed_layout(tbl, 6.8)
            set_box_borders(tbl, HEX_BORDER)
            row = tbl.rows[0]
            set_row_cant_split(row)
            cell = row.cells[0]
            set_cell_width_dxa(cell, 6.8)
            set_cell_shading(cell, HEX_MATH_BG)
            set_cell_margins(cell, top=75, bottom=75, left=140, right=140)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            for idx, ln in enumerate(raw.split("\n")):
                if idx > 0:
                    p.add_run().add_break()
                r = p.add_run(ln)
                r.font.name = "Cambria Math"
                r.font.size = Pt(10.0)
                r.font.bold = True
                r.font.color.rgb = RGB_NAVY
            sp = container.add_paragraph()
            sp.paragraph_format.space_after = Pt(3)
            return

        tbl = container.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_fixed_layout(tbl, 7.0)
        set_box_borders(tbl, HEX_BORDER)
        row = tbl.rows[0]
        set_row_cant_split(row)
        cell = row.cells[0]
        set_cell_width_dxa(cell, 7.0)
        set_cell_shading(cell, HEX_CODE_BG)
        set_cell_margins(cell, top=75, bottom=75, left=120, right=120)

        max_line = max((len(l) for l in raw.split("\n")), default=40)
        code_pt = 7.5 if max_line > 86 else (8.0 if max_line > 72 else 8.5)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.05
        for idx, ln in enumerate(raw.split("\n")):
            if idx > 0:
                p.add_run().add_break()
            r = p.add_run(ln)
            r.font.name = "Consolas"
            r.font.size = Pt(code_pt)
            r.font.color.rgb = RGB_BODY

        sp = container.add_paragraph()
        sp.paragraph_format.space_after = Pt(3.5)

    def _render_table(self, tok: Dict[str, Any], container: Any, source_dir: Path) -> None:
        self.stats["tables"] += 1
        head_cells: List[Dict[str, Any]] = []
        body_rows: List[List[Dict[str, Any]]] = []

        for child in tok.get("children", []):
            ctype = child.get("type")
            if ctype == "table_head":
                head_cells = child.get("children", [])
            elif ctype == "table_body":
                for row_tok in child.get("children", []):
                    body_rows.append(row_tok.get("children", []))

        ncols = max(len(head_cells), max((len(r) for r in body_rows), default=0))
        if ncols == 0:
            return

        col_weights = [0.0] * ncols
        all_rows = ([head_cells] if head_cells else []) + body_rows
        for ci in range(ncols):
            lens = []
            for r in all_rows:
                if ci < len(r):
                    txt = self._extract_plain_text(r[ci].get("children", []))
                    parts = [len(p.strip()) for p in txt.split("\n") if p.strip()]
                    lens.append(max(parts) if parts else 1)
            lens.sort()
            p85 = lens[int(0.85 * (len(lens) - 1))] if lens else 8
            col_weights[ci] = max(6.0, min(70.0, float(p85))) ** 0.65

        total_w = 7.2
        weight_sum = sum(col_weights) or 1.0
        col_widths = [total_w * (w / weight_sum) for w in col_weights]
        min_col = min(0.55, total_w / ncols)
        col_widths = [max(min_col, cw) for cw in col_widths]
        scale = total_w / sum(col_widths)
        col_widths = [cw * scale for cw in col_widths]

        cell_font_pt = 8.0 if ncols >= 7 else (8.5 if ncols >= 5 else 9.0)

        nrows = (1 if head_cells else 0) + len(body_rows)
        tbl = container.add_table(rows=nrows, cols=ncols)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_fixed_layout(tbl, total_w)
        set_table_borders(tbl, HEX_BORDER, "4")

        row_cursor = 0
        if head_cells:
            hdr_row = tbl.rows[0]
            set_row_header(hdr_row)
            set_row_cant_split(hdr_row)
            for ci in range(ncols):
                cell = hdr_row.cells[ci]
                set_cell_width_dxa(cell, col_widths[ci])
                set_cell_shading(cell, HEX_NAVY)
                set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.08
                if ci < len(head_cells):
                    align = (head_cells[ci].get("attrs") or {}).get("align")
                    if align == "center":
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    elif align == "right":
                        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    self._render_inline(
                        head_cells[ci].get("children", []),
                        p,
                        bold=True,
                        color=RGB_WHITE,
                        font_size=cell_font_pt,
                        source_dir=source_dir,
                    )
            row_cursor = 1

        for r_idx, row_cells in enumerate(body_rows):
            row = tbl.rows[row_cursor + r_idx]
            set_row_cant_split(row)
            is_alt = (r_idx % 2 == 1)
            for ci in range(ncols):
                cell = row.cells[ci]
                set_cell_width_dxa(cell, col_widths[ci])
                if is_alt:
                    set_cell_shading(cell, HEX_ALT_ROW)
                set_cell_margins(cell, top=52, bottom=52, left=80, right=80)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.10
                if ci < len(row_cells):
                    align = (row_cells[ci].get("attrs") or {}).get("align")
                    if align == "center":
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    elif align == "right":
                        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    self._render_inline(
                        row_cells[ci].get("children", []),
                        p,
                        font_size=cell_font_pt,
                        source_dir=source_dir,
                    )

        sp = container.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(4)

    def _render_inline(
        self,
        nodes: List[Dict[str, Any]],
        paragraph,
        bold: bool = False,
        italic: bool = False,
        strike: bool = False,
        color: Optional[RGBColor] = None,
        font_size: Optional[float] = None,
        inherit_style: bool = False,
        source_dir: Optional[Path] = None,
        container: Any = None,
    ) -> None:
        for node in nodes:
            ntype = node.get("type")
            if ntype == "text":
                txt = node.get("raw", "")
                if not txt:
                    continue
                txt = re.sub(r"\[([A-Za-z0-9_/-]+)\.md\]", r"\1", txt)
                r = paragraph.add_run(txt)
                if not inherit_style:
                    r.font.name = "Calibri"
                    if font_size is not None:
                        r.font.size = Pt(font_size)
                    if color is not None:
                        r.font.color.rgb = color
                if bold:
                    r.bold = True
                if italic:
                    r.italic = True
                if strike:
                    r.font.strike = True
            elif ntype == "strong":
                self._render_inline(
                    node.get("children", []),
                    paragraph,
                    bold=True,
                    italic=italic,
                    strike=strike,
                    color=color,
                    font_size=font_size,
                    inherit_style=inherit_style,
                    source_dir=source_dir,
                    container=container,
                )
            elif ntype == "emphasis":
                self._render_inline(
                    node.get("children", []),
                    paragraph,
                    bold=bold,
                    italic=True,
                    strike=strike,
                    color=color,
                    font_size=font_size,
                    inherit_style=inherit_style,
                    source_dir=source_dir,
                    container=container,
                )
            elif ntype == "strikethrough":
                self._render_inline(
                    node.get("children", []),
                    paragraph,
                    bold=bold,
                    italic=italic,
                    strike=True,
                    color=color,
                    font_size=font_size,
                    inherit_style=inherit_style,
                    source_dir=source_dir,
                    container=container,
                )
            elif ntype == "codespan":
                raw_code = node.get("raw", "")
                r = paragraph.add_run(raw_code)
                r.font.name = "Consolas"
                if font_size is not None:
                    r.font.size = Pt(max(7.5, font_size - 0.5))
                elif not inherit_style:
                    r.font.size = Pt(9.0)
                if bold:
                    r.bold = True
                if color is not None:
                    r.font.color.rgb = color
                elif not inherit_style:
                    r.font.color.rgb = RGB_SLATE
            elif ntype == "softbreak":
                r = paragraph.add_run(" ")
                if not inherit_style and font_size is not None:
                    r.font.size = Pt(font_size)
            elif ntype == "linebreak":
                paragraph.add_run().add_break()
            elif ntype == "inline_html":
                raw_h = node.get("raw", "").strip().lower()
                if raw_h in ("<br>", "<br/>", "<br />"):
                    paragraph.add_run().add_break()
            elif ntype == "link":
                self._render_inline(
                    node.get("children", []),
                    paragraph,
                    bold=bold,
                    italic=italic,
                    strike=strike,
                    color=color or (None if inherit_style else RGB_SLATE),
                    font_size=font_size,
                    inherit_style=inherit_style,
                    source_dir=source_dir,
                    container=container,
                )
            elif ntype == "image":
                if container is not None and source_dir is not None:
                    self._render_image(node, container, source_dir)
                else:
                    alt = self._extract_plain_text(node.get("children", []))
                    r = paragraph.add_run(f"[{alt}]")
                    r.italic = True

    def _extract_plain_text(self, nodes: List[Dict[str, Any]]) -> str:
        out: List[str] = []
        for node in nodes:
            ntype = node.get("type")
            if ntype in ("text", "codespan"):
                out.append(node.get("raw", ""))
            elif ntype == "inline_html":
                if "<br" in node.get("raw", "").lower():
                    out.append("\n")
            elif ntype == "linebreak":
                out.append("\n")
            elif ntype == "softbreak":
                out.append(" ")
            elif "children" in node:
                out.append(self._extract_plain_text(node["children"]))
        return "".join(out)


# ---------------------------------------------------------------------------
# AUTOMATED ORC LICENSE, COPYRIGHT & QUALITY VERIFIER
# ---------------------------------------------------------------------------
REQUIRED_LEGAL_PHRASES = [
    "Copyright",
    "ORC Notice",
    "TX 9-307-067",
    "azoralaw.com/orclicense",
    "Reserved Material",
    "Expressly Designated Licensed Material",
    "Attribution",
    "Paizo Inc.",
    "not affiliated with",
]

FORBIDDEN_OGL_AND_IP_PATTERNS = {
    "OGL 'Flat-Footed' (use 'Off-Guard')": re.compile(r"\bflat-footed\b", re.I),
    "OGL 'Attack of Opportunity' (use 'Reactive Strike')": re.compile(r"\battack of opportunity\b", re.I),
    "OGL 'Bag of Holding' (use 'Spacious Pouch')": re.compile(r"\bbag of holding\b", re.I),
    "OGL 'Magic Missile' (use 'Force Barrage')": re.compile(r"\bmagic missile\b", re.I),
    "OGL Alignment (removed in Remaster)": re.compile(
        r"\b(?:lawful|chaotic)\s+(?:good|evil|neutral)\b|\bneutral\s+(?:good|evil)\b", re.I
    ),
    "OGL 'Ability Score(s)' (use 'Attribute(s)')": re.compile(r"\bability scores?\b", re.I),
    "OGL 'Spell School' (removed in Remaster)": re.compile(r"\bspell schools?\b", re.I),
    "OGL Legacy Spell Names ('True Strike' / 'Produce Flame' / 'Magic Weapon')": re.compile(
        r"\b(?:true strike|produce flame|magic weapon)\b", re.I
    ),
    "OGL/Legacy Ancestries ('Drow' / 'Aasimar' / 'Tiefling' / 'Fetchling')": re.compile(
        r"\b(?:drow|aasimar|tiefling|fetchling)\b", re.I
    ),
    "Competitor trademark ('D&D' / 'Dungeons & Dragons')": re.compile(r"\b(?:D&D|Dungeons\s*&\s*Dragons)\b", re.I),
    "Paizo Reserved Setting ('Golarion' / 'Absalom' / deities)": re.compile(
        r"\b(Golarion|Absalom|Abadar|Iomedae|Pharasma|Sarenrae|Asmodeus|Desna|Torag|Calistria)\b", re.I
    ),
    "Hardcoded local file URI (username leak)": re.compile(r"file:///(?:[a-z]:/Users/|Users/|home/)", re.I),
    "Unneeded 'Clockwork [Cities] Pathfinder' branding": re.compile(r"\bClockwork\s+(?:Cities\s+)?Pathfinder\b", re.I),
}

FORMATTING_PATTERNS = {
    "Raw LaTeX command": re.compile(r"\\(text|textbf|mathbf|frac|tfrac|lfloor|rfloor|lceil|rceil|times|le|ge|begin|end)\b"),
    "Tab-corrupted LaTeX (e.g. '\\t' in \\text/\\times)": re.compile(
        r"(?:^|[^a-zA-Z\\])(?:ext\{|imes\b|ceil\$|floor\$|rac\{)|\t"
    ),
    "Unrendered $ math delimiter": re.compile(r"\$"),
    "Raw $$ delimiter": re.compile(r"\$\$"),
    "Raw HTML <br>": re.compile(r"<br\s*/?>", re.I),
    "Raw GitHub [!ALERT] tag": re.compile(r"\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]"),
    "Missing diagram placeholder": re.compile(r"\[Diagram:"),
}


def verify_docx_orc_and_quality(docx_path: Path) -> List[str]:
    """Re-open saved DOCX and verify ORC notice, trademark hygiene, OGL cleanliness, and formatting."""
    errors: List[str] = []
    d = docx.Document(str(docx_path))

    # Collect all body + table text
    body_paras = [p.text for p in d.paragraphs]
    all_texts = list(body_paras)
    for tbl in d.tables:
        for row in tbl.rows:
            for cell in row.cells:
                all_texts.extend(cp.text for cp in cell.paragraphs)
    full_text = "\n".join(all_texts)

    # 1. Verify Copyright & ORC Notice presence
    missing_legal = [phrase for phrase in REQUIRED_LEGAL_PHRASES if phrase not in full_text]
    if missing_legal:
        errors.append(f"Missing required Copyright/ORC Notice phrases: {', '.join(missing_legal)}")

    # 2. Verify 'Pathfinder' does NOT appear on Cover Page (before first page break), Running Headers/Footers, or H1 titles
    sec = d.sections[0]
    hf_text = "\n".join(
        [p.text for p in sec.header.paragraphs]
        + [cp.text for t in sec.header.tables for r in t.rows for c in r.cells for cp in c.paragraphs]
        + [p.text for p in sec.footer.paragraphs]
        + [cp.text for t in sec.footer.tables for r in t.rows for c in r.cells for cp in c.paragraphs]
    )
    if re.search(r"\bpathfinder\b", hf_text, re.I):
        errors.append("Trademark hygiene: 'Pathfinder' found in running header or footer.")

    # Cover page check: inspect elements before the first explicit page break
    cover_chunks: List[str] = []
    for child in d.element.body:
        tag = child.tag.split("}")[-1]
        if tag == "p":
            if child.findall(".//" + qn("w:br")):
                # Check if this paragraph contains a page break
                brs = child.findall(".//" + qn("w:br"))
                if any(b.get(qn("w:type")) == "page" for b in brs):
                    break
            cover_chunks.append("".join(child.itertext()))
        elif tag == "tbl":
            cover_chunks.append("".join(child.itertext()))
    cover_text = "\n".join(cover_chunks)
    if re.search(r"\bpathfinder\b", cover_text, re.I):
        errors.append("Trademark hygiene: 'Pathfinder' found on the Cover Page.")

    for p in d.paragraphs:
        if p.style and p.style.name == "Heading 1" and re.search(r"\bpathfinder\b", p.text, re.I):
            errors.append(f"Trademark hygiene: 'Pathfinder' found in chapter title (Heading 1): '{p.text}'")

    # 3. Scan for legacy OGL / competitor / Golarion IP / local URI leaks
    for label, pat in FORBIDDEN_OGL_AND_IP_PATTERNS.items():
        hits = pat.findall(full_text)
        if hits:
            errors.append(f"ORC/IP check failed — {label}: {len(hits)} hit(s) (e.g. {hits[:3]})")

    # 4. Scan for formatting / unparsed table issues & XML validity
    unparsed_tables = [p.text[:80] for p in d.paragraphs if p.text.strip().startswith("|") and p.text.count("|") >= 3]
    if unparsed_tables:
        errors.append(f"Formatting check failed — {len(unparsed_tables)} unparsed Markdown table(s).")

    for label, pat in FORMATTING_PATTERNS.items():
        hits = pat.findall(full_text)
        if hits:
            errors.append(f"Formatting check failed — {label}: {len(hits)} hit(s)")

    try:
        with zipfile.ZipFile(docx_path) as z:
            for xml_part in ("word/document.xml", "word/settings.xml", "word/styles.xml", "word/header1.xml", "word/footer1.xml"):
                if xml_part in z.namelist():
                    ET.fromstring(z.read(xml_part))
    except Exception as exc:
        errors.append(f"OOXML integrity error: {exc}")

    return errors


# ---------------------------------------------------------------------------
# COMPILED MARKDOWN EXPORT (FOR REVIEW, DIFFING & CONFLICT AUDITS)
# ---------------------------------------------------------------------------
def export_compiled_markdown(book: Dict[str, Any], date_label: str, out_md_path: Path) -> None:
    """Compile the exact player/design chapters of a book into a single .md file."""
    strip_tags = bool(book.get("strip_audience_tags", True))
    lines: List[str] = [
        f"# {book['title']}",
        f"*{book.get('subtitle', '')}* — Compiled {date_label}",
        "",
    ]
    chapter_num = 1
    for part_num, part_title, part_desc, chapters in book["parts"]:
        lines.append("---")
        lines.append(f"# Part {part_num}: {part_title}")
        if part_desc:
            lines.append(f"*{part_desc}*")
        lines.append("")
        for ch_entry in chapters:
            md_path, display_title, override_raw = unpack_chapter(ch_entry)
            raw = override_raw if override_raw is not None else md_path.read_text(encoding="utf-8", errors="replace")
            body = strip_tagged_blocks(raw) if strip_tags else unwrap_tagged_blocks(raw)
            try:
                rel_src = md_path.relative_to(REPO_ROOT).as_posix()
            except ValueError:
                rel_src = str(md_path)
            lines.append(f"<!-- Chapter {chapter_num} | source: {rel_src} -->")
            lines.append(body.strip())
            lines.append("")
            chapter_num += 1
    out_md_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# CLI ENTRY POINT
# ---------------------------------------------------------------------------
def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build printable Clockwork Cities DOCX books (and compiled review .md files) into Output/dateYYYYMMDD/ with automatic ORC & Copyright verification."
    )
    parser.add_argument(
        "--book",
        choices=["all", "world", "classes", "rules", "codex", "design"],
        default="all",
        help="Which book(s) to build (default: all).",
    )
    parser.add_argument(
        "--date",
        default=datetime.now().strftime("%Y%m%d"),
        help="Date suffix for Output/date<YYYYMMDD> (default: today).",
    )
    parser.add_argument(
        "--include-drafts",
        action="store_true",
        help="Include draft concept docs (e.g. Rules/_drafts/edges.md) in Clockwork_rules.docx.",
    )
    parser.add_argument(
        "--no-md",
        action="store_true",
        help="Skip writing compiled .md review files alongside the .docx books.",
    )
    args = parser.parse_args()

    latest_dir = REPO_ROOT / "Output" / "latest"
    latest_dir.mkdir(parents=True, exist_ok=True)
    md_dir = REPO_ROOT / "Output" / f"date{args.date}"
    if not args.no_md:
        md_dir.mkdir(parents=True, exist_ok=True)
    try:
        dt = datetime.strptime(args.date, "%Y%m%d")
        date_label = dt.strftime("%B %d, %Y").replace(" 0", " ")
    except ValueError:
        date_label = args.date

    manifests = build_book_manifests(include_drafts=args.include_drafts)
    targets = ["world", "classes", "rules", "codex", "design"] if args.book == "all" else [args.book]

    print("Pre-rendering SVG maps and diagrams to optimized high-DPI PNGs...")
    svg_map = prerender_all_svgs()
    print(f"[OK] {len(svg_map)} SVG assets ready.\n")

    any_failures = False
    for key in targets:
        book = manifests[key]
        base_stem = Path(book["filename"]).stem
        docx_filename = f"{base_stem}.docx"
        print(f"Building {docx_filename}...")
        doc = create_styled_document(book, date_label)
        renderer = MarkdownDocxRenderer(doc, svg_map)
        add_cover_page(doc, book, date_label)
        add_legal_notice_page(doc, renderer)
        add_toc_page(doc, book)

        strip_tags = bool(book.get("strip_audience_tags", True))
        chapter_num = 1
        for part_num, part_title, part_desc, chapters in book["parts"]:
            add_part_divider(doc, part_num, part_title, part_desc, chapters)
            for ch_entry in chapters:
                md_path, display_title, override_raw = unpack_chapter(ch_entry)
                renderer.render_chapter(
                    md_path,
                    chapter_num,
                    display_title,
                    override_raw=override_raw,
                    strip_audience_tags=strip_tags,
                )
                chapter_num += 1

        out_path = latest_dir / docx_filename
        try:
            doc.save(str(out_path))
        except PermissionError:
            rev = 2
            while True:
                alt_path = latest_dir / f"{base_stem}_v{rev}.docx"
                if not alt_path.exists():
                    out_path = alt_path
                    break
                try:
                    with open(alt_path, "ab"):
                        out_path = alt_path
                        break
                except PermissionError:
                    rev += 1
            print(
                f"  [NOTE] '{docx_filename}' is currently open/locked (e.g., in Word); "
                f"saving to '{out_path.name}' instead."
            )
            doc.save(str(out_path))
        size_kb = out_path.stat().st_size / 1024.0
        print(
            f"  [SAVED] {out_path} ({size_kb:,.1f} KB) | "
            f"{renderer.stats['chapters']} chapters, "
            f"{renderer.stats['tables']} tables, "
            f"{renderer.stats['images']} embedded figures, "
            f"{renderer.stats['callouts']} callouts, "
            f"{renderer.stats['code_blocks']} diagrams/formulas"
        )

        # Automated ORC License, Copyright Disclaimer & Formatting Verification
        issues = verify_docx_orc_and_quality(out_path)
        if issues:
            any_failures = True
            print(f"  [ORC & LEGAL VERIFY: FAIL] {len(issues)} issue(s) found in {docx_filename}:")
            for iss in issues:
                print(f"    - {iss}")
        else:
            print(
                f"  [ORC & LEGAL VERIFY: PASS] Copyright & ORC Notice present | "
                f"Cover/Header/H1 trademark-clean | Zero OGL/IP/URI/formatting issues."
            )

        if not args.no_md:
            out_md_path = md_dir / f"{base_stem}_{args.date}.md"
            export_compiled_markdown(book, date_label, out_md_path)
            md_kb = out_md_path.stat().st_size / 1024.0
            print(f"  [SAVED MD] {out_md_path} ({md_kb:,.1f} KB)")
        print()

    if any_failures:
        print("[ERROR] One or more DOCX books failed ORC License / Copyright verification.")
        sys.exit(1)


if __name__ == "__main__":
    main()

