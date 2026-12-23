#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_scores.py
===============
Sanity-checks a framework matrix against its own published scorecard.

Why this exists: every claim in the report rests on a matrix cell, and every
scorecard is derived from those cells. If the two disagree, the number is not
evidence of anything. This script recomputes the totals from the cells and
diffs them against the published table. It exits non-zero on any mismatch, so
it can be wired into a pre-publication check.

Usage:
    py tools/audit_scores.py incident-2-analysis.md
    py tools/audit_scores.py --all
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SCORE = {
    "\U0001F7E2": 4,  # 🟢 Strong   (feature-matrix convention)
    "\u2705": 4,      # ✅ Strong
    "\U0001F7E1": 2,  # 🟡 Moderate
    "\U0001F7E0": 1,  # 🟠 Weak
    "\U0001F534": 0,  # 🔴 Absent
    "\u274C": 0,      # ❌ Absent
}

KEYS = (
    ("NIST", ("nist",)),
    ("EU", ("eu ai act", "eu act")),
    ("UNESCO", ("unesco",)),
    ("ISO", ("iso",)),
    ("OECD", ("oecd",)),
    ("UK", ("uk aisi", "uk ")),
    ("India", ("india", "meity")),
    ("China", ("china", "cac")),
)


def key_of(name: str) -> str | None:
    t = re.sub(r"[*_`\\]", "", name).strip().lower()
    for key, needles in KEYS:
        if any(t.startswith(n) or n in t for n in needles):
            return key
    return None


def cells(line: str) -> list[str]:
    parts = line.split("|")
    if parts and not parts[0].strip():
        parts = parts[1:]
    if parts and not parts[-1].strip():
        parts = parts[:-1]
    return [p.strip() for p in parts]


def first_emoji(cell: str) -> str | None:
    for ch in cell:
        if ch in SCORE:
            return ch
    return None


def audit(path: Path) -> list[str]:
    problems: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()

    # ---- locate the 12-dimension technical matrix ----
    start = None
    for i, line in enumerate(lines):
        c = cells(line)
        if len(c) >= 6 and "technical dimension" in c[1].lower():
            start = i
            header = c
            break
    if start is None:
        return [f"{path.name}: no 'Technical Dimension' matrix header found"]

    ncols = len(header)
    matrix: dict[str, int] = {}
    dims = 0
    for line in lines[start + 1:]:
        if not line.lstrip().startswith("|"):
            if dims:
                break
            continue
        c = cells(line)
        if len(c) != ncols:
            if dims:
                break
            continue
        if not re.match(r"^(\*\*)?\d+(\*\*)?$", c[0]):
            # separator row or prose; stop once we have started reading data
            if dims:
                break
            continue
        for idx, cell in enumerate(c[2:ncols], start=2):
            e = first_emoji(cell)
            if e is None:
                problems.append(f"row {dims + 1} col {idx}: no rating emoji found")
                continue
            k = key_of(header[idx])
            if k is None:
                problems.append(f"unmapped framework column: {header[idx]!r}")
                continue
            matrix[k] = matrix.get(k, 0) + SCORE[e]
        dims += 1
        if dims == 12:
            break

    if not matrix:
        return [f"{path.name}: no 12-row matrix found - nothing audited"]

    # ---- locate the published scorecard ----
    published: dict[str, int] = {}
    for line in lines:
        if not line.lstrip().startswith("|"):
            continue
        c = cells(line)
        if len(c) < 3:
            continue
        m = re.search(r"\*\*(\d+)\s*/\s*48\*\*", c[2])
        if not m:
            continue
        k = key_of(c[1])
        if k:
            published[k] = int(m.group(1))

    if not published:
        return problems + [f"{path.name}: no published scorecard found to compare"]

    # ---- diff ----
    print(f"\n{path.name}  —  matrix dimensions parsed: {dims}")
    print(f"{'Framework':10} {'cells':>6} {'published':>10} {'delta':>7}")
    for k in ("NIST", "EU", "UNESCO", "ISO", "OECD", "UK", "India", "China"):
        if k not in matrix:
            continue
        got = matrix[k]
        exp = published.get(k)
        delta = "n/a" if exp is None else f"{got - exp:+d}"
        flag = "" if exp == got else "   <-- MISMATCH"
        print(f"{k:10} {got:>6} {str(exp):>10} {delta:>7}{flag}")
        if exp is not None and exp != got:
            problems.append(
                f"{path.name}: {k} published {exp}/48 but the matrix sums to {got}/48"
            )

    # ---- rank order check ----
    ranked = [(k, v) for k, v in published.items()]
    ranked.sort(key=lambda kv: kv[1], reverse=True)
    print("\npublished ranking, highest score first: " + ", ".join(
        f"{k} {v}" for k, v in ranked
    ))
    return problems


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    targets = (
        sorted(ROOT.glob("incident-*-analysis.md"))
        if argv[1] == "--all"
        else [ROOT / argv[1]]
    )
    problems: list[str] = []
    for t in targets:
        problems.extend(audit(t))
    print("\n" + "=" * 62)
    if problems:
        print(f"FAIL — {len(problems)} problem(s):")
        for p in problems:
            print("  - " + p)
        return 1
    print("PASS — every published score matches its matrix.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
