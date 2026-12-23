#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
drop_iso.py
===========
Removes ISO/IEC 42001 from the comparison, per the 30 Nov 2026 decision.

What it touches, and only this:
  1. markdown tables whose header row names ISO  -> the ISO column is removed
  2. scorecard rows whose framework cell names ISO -> the row is removed
  3. prose bullets beginning `* **ISO...` -> removed

It does NOT recompute scores or re-sort rankings. Framework totals do not
depend on which other frameworks are in the table, so the numbers stay valid;
the ranking order may now be wrong and is left for the re-derivation pass
(`tools/audit_scores.py` reports it).

Usage:
    py tools/drop_iso.py --dry-run
    py tools/drop_iso.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGETS = [
    *(ROOT / f"incident-{i}-analysis.md" for i in range(1, 6)),
    ROOT / "revised-rubric-comparison.md",
    ROOT / "rubric-comparison.md",
    ROOT / "incident1" / "phase2_feature_matrix.md",
    ROOT / "incident1" / "phase4_mitigation_mapping.md",
]

ISO_RE = re.compile(r"\bISO\b|ISO/IEC", re.I)


def cells(line: str) -> list[str]:
    parts = line.split("|")
    if parts and not parts[0].strip():
        parts = parts[1:]
    if parts and not parts[-1].strip():
        parts = parts[:-1]
    return parts


def rebuild(parts: list[str], keep: list[int]) -> str:
    return "|" + "|".join(parts[i] for i in keep) + "|"


def is_table_row(line: str) -> bool:
    s = line.strip()
    return s.startswith("|") and s.endswith("|") and s.count("|") >= 2


def process(path: Path, apply: bool) -> tuple[int, int, int]:
    """Returns (columns_removed, rows_removed, bullets_removed)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    cols = rows = bullets = 0

    i = 0
    while i < len(lines):
        line = lines[i]

        # --- 1. table with an ISO column ---
        if is_table_row(line):
            head = cells(line)
            iso_idx = [n for n, c in enumerate(head) if ISO_RE.search(c)]
            # only a real header: the next line must be a |---|---| separator
            sep = (cells(lines[i + 1]) if i + 1 < len(lines) and is_table_row(lines[i + 1])
                   else [])
            is_header = bool(sep) and all(
                re.fullmatch(r":?-{2,}:?", s.replace(" ", "")) for s in sep
            ) and len(sep) == len(head)
            if is_header and len(iso_idx) == 1 and len(head) >= 5:
                drop = iso_idx[0]
                # walk the whole contiguous table
                block = [line]
                j = i + 1
                while j < len(lines) and is_table_row(lines[j]):
                    block.append(lines[j])
                    j += 1
                # only accept if every row of the block has the same width
                widths = {len(cells(b)) for b in block}
                if widths == {len(head)}:
                    keep = [n for n in range(len(head)) if n != drop]
                    for b in block:
                        out.append(rebuild(cells(b), keep))
                    cols += 1
                    i = j
                    continue

        # --- 2. scorecard row naming ISO ---
        if is_table_row(line):
            c = cells(line)
            if len(c) >= 2 and ISO_RE.search(c[1]) and len(c) <= 7:
                rows += 1
                i += 1
                continue

        # --- 3. prose bullet about ISO ---
        if re.match(r"^\s*[*-]\s*\*\*ISO", line):
            bullets += 1
            i += 1
            continue

        out.append(line)
        i += 1

    if apply:
        path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return cols, rows, bullets


def main(argv: list[str]) -> int:
    apply = "--dry-run" not in argv
    total = [0, 0, 0]
    for path in TARGETS:
        if not path.exists():
            print(f"[skip] {path.name} not found")
            continue
        c, r, b = process(path, apply)
        if c or r or b:
            print(f"{'[edit]' if apply else '[would edit]'} {path.name}: "
                  f"{c} column(s), {r} row(s), {b} bullet(s)")
        total = [total[0] + c, total[1] + r, total[2] + b]
    print(f"\n{'applied' if apply else 'dry run'}: {total[0]} columns, "
          f"{total[1]} rows, {total[2]} bullets")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
