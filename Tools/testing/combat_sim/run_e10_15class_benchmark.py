#!/usr/bin/env python3
"""
Clockwork Cities (E10 + Capstone Mastery) — 15-Class & Mounted Benchmark

Evaluates all 15 Core Classes across E10 milestones (on foot OR mounted via --mount / --mount_a / --mount_b):
  - Level 1  vs. Ward Constable (Civil)
  - Level 5  vs. Enforcer Clockwork Sentinel Lv5 (Low Radiant) & Spire Vampire Lv5 (Civil)
  - Level 10 vs. Cinder-Jaw Apex Tyrant Lv10 (Neither)
  - Level 10 Capstone vs. Cinder-Jaw Apex Tyrant Lv10 & Apex Neither Colossus Lv13

Usage:
  python Tools/testing/combat_sim/run_e10_15class_benchmark.py --iters 150
  python Tools/testing/combat_sim/run_e10_15class_benchmark.py --mount_a outland_stallion --iters 150
  python Tools/testing/combat_sim/run_e10_15class_benchmark.py --mount_a clockwork_horse --mount_b none
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional
from combat_sim import MOUNT_CATALOG, Simulator

SIM_DIR = Path(__file__).resolve().parent
TPL_DIR = SIM_DIR / "templates"
CRT_DIR = SIM_DIR / "creatures"

ALL_15_CLASSES = [
    "chirurgeon",
    "clockworkengineer",
    "clockworkrifleman",
    "greymarketeer",
    "marksman",
    "merchant",
    "noble",
    "officer",
    "pugilist",
    "rake",
    "scholar",
    "scout",
    "soldier",
    "survivor",
    "warrider",
]


def win_rate(
    char_a: Path,
    char_b: Path,
    env: str,
    iters: int,
    dist: int = 40,
    mount_a: Optional[str] = None,
    mount_b: Optional[str] = None,
) -> tuple[int, float]:
    sim = Simulator(str(char_a), str(char_b), initial_distance=dist, mount_a=mount_a, mount_b=mount_b)
    wins = 0
    total_rounds = 0
    for _ in range(iters):
        outcome, turns = sim.run_single_battle(env)
        total_rounds += turns
        if "Win" in outcome:
            wins += 1
    return round((wins / iters) * 100), round(total_rounds / iters, 1)


def main() -> None:
    mount_choices = ["none"] + sorted(MOUNT_CATALOG.keys())
    parser = argparse.ArgumentParser(description="E10 + Capstone 15-Class vs. CreatureCodex Benchmark")
    parser.add_argument("--iters", type=int, default=150, help="Iterations per matchup (default: 150)")
    parser.add_argument("--mount", type=str, default="none", choices=mount_choices, help="Mount applied to BOTH sides unless overridden")
    parser.add_argument("--mount_a", type=str, default=None, choices=mount_choices, help="Mount for PC side (overrides --mount)")
    parser.add_argument("--mount_b", type=str, default=None, choices=mount_choices, help="Mount for Adversary side (overrides --mount)")
    args = parser.parse_args()
    iters = args.iters
    eff_a = args.mount_a if args.mount_a is not None else args.mount
    eff_b = args.mount_b if args.mount_b is not None else args.mount

    matchups = [
        ("Lv1 vs Constable (Civil)",  "lv1",           "codex_ward_constable_lv1.json",     "civil_spire",  20),
        ("Lv5 vs Sentinel (LowRad)",  "lv5",           "codex_enforcer_sentinel_lv5.json",  "low_radiant",  40),
        ("Lv5 vs Vampire (Civil)",    "lv5",           "codex_spire_vampire_lv5.json",      "civil_spire",  20),
        ("Lv10 vs Tyrant (Neither)",  "lv10",          "codex_cinder_jaw_tyrant_lv10.json", "the_neither",  40),
        ("Cap10 vs Tyrant (Neither)", "lv10_capstone", "codex_cinder_jaw_tyrant_lv10.json", "the_neither",  40),
        ("Cap10 vs Colossus Lv13",    "lv10_capstone", "codex_neither_colossus_lv13.json",  "the_neither",  40),
    ]

    print("=" * 112)
    print(f"CLOCKWORK CITIES E10 + CAPSTONE — 15-CLASS BENCHMARK ({iters} iters | Mount A={eff_a}, Mount B={eff_b})")
    print("=" * 112)
    hdr = f"{'Class':<19} | " + " | ".join(f"{label[:13]:>13}" for label, *_ in matchups)
    print(hdr)
    print("-" * len(hdr))

    for cls in ALL_15_CLASSES:
        cells = []
        for _, suffix, crt_file, env, dist in matchups:
            pc_path = TPL_DIR / f"{cls}_{suffix}.json"
            crt_path = CRT_DIR / crt_file
            wr, avg_r = win_rate(pc_path, crt_path, env, iters, dist, mount_a=eff_a, mount_b=eff_b)
            cells.append(f"{wr:>3}% ({avg_r:>3.1f}r)")
        print(f"{cls:<19} | " + " | ".join(f"{c:>13}" for c in cells))

    print("=" * 112)


if __name__ == "__main__":
    main()
