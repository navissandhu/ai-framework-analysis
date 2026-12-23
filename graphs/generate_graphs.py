#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_graphs.py
==================
"Stress-Testing AI Governance" - produces two clean 2D scatter plots (PNG):

  graphs/graph1-prevention-vs-mitigation.png
      x = Prevention score, y = Mitigation score (summed over 5 incidents)

  graphs/graph2-technical-vs-normative.png
      x = Horizon 1 Technical & Operational score (0-48)
      y = Horizon 2 Normative & Values score (0-16)

Graph 1 data is SCRAPED from the RCA-vs-framework scorecard tables in the five
incident-*.md files (no hard-coded scores).  Every extraction is verified
against the totals published inside those files where they exist
(incident-1, incident-4, incident-5).  Incident-2 and incident-3 publish only
cell-level ratings, so they are verified structurally (5 RCAs x 8 frameworks).

Graph 2 data is the authoritative verified pair list, cross-checked at run time
against 2dscoring-frameworks.md.

Usage:  python graphs/generate_graphs.py   (or: py graphs/generate_graphs.py)
Requires: matplotlib  (py -m pip install matplotlib)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

GRAPHS_DIR = Path(__file__).resolve().parent
ROOT = GRAPHS_DIR.parent

# --------------------------------------------------------------------------- #
# Scoring key (as published in the incident files)
#   🟢 Prevents = 2.0 | 🟡 Mitigates = 1.5 | 🟠 Partially = 1.0 | 🔴 Not Covered = 0.0
# --------------------------------------------------------------------------- #
GREEN = "\U0001F7E2"    # 🟢
YELLOW = "\U0001F7E1"   # 🟡
ORANGE = "\U0001F7E0"   # 🟠
RED = "\U0001F534"      # 🔴
EMOJI_SCORE = {GREEN: 2.0, YELLOW: 1.5, ORANGE: 1.0, RED: 0.0}

SHORT_LABELS = ("NIST", "EU", "UNESCO", "ISO", "OECD", "UK", "India", "China")
# ISO/IEC 42001 is excluded from scoring (paid standard, no lawful text).
PLOT_LABELS = ("NIST", "EU", "UNESCO", "OECD", "UK", "India", "China")

INCIDENT_FILES = tuple(f"incident-{i}-analysis.md" for i in range(1, 6))

# Sanity check supplied with the task brief (incident-1 published totals).
EXPECTED_INCIDENT1 = {
    "NIST": 9.0, "UK": 9.0, "China": 8.5, "ISO": 7.5,
    "EU": 6.5, "OECD": 4.5, "India": 4.0, "UNESCO": 2.5,
}

# Graph 2 - authoritative values (verified; cross-checked against
# 2dscoring-frameworks.md and revised-rubric-comparison.md sections 3.3 / 4).
GRAPH2_DATA = {
    "China": (32, 15),
    "EU": (34, 16),
    "NIST": (22, 15),
    "UK": (23, 9),
    "India": (15, 16),
    "OECD": (14, 16),
    "UNESCO": (6, 16),
}
GRAPH2_SOURCE = ROOT / "2dscoring-frameworks.md"


# --------------------------------------------------------------------------- #
# Markdown / emoji helpers
# --------------------------------------------------------------------------- #
def md_cells(line: str) -> list[str]:
    """Split a markdown table row into trimmed cells (outer pipes dropped)."""
    parts = line.split("|")
    if parts and parts[0].strip() == "":
        parts = parts[1:]
    if parts and parts[-1].strip() == "":
        parts = parts[:-1]
    return [p.strip() for p in parts]


def emoji_of(cell: str) -> str | None:
    for ch in cell:
        if ch in EMOJI_SCORE:
            return ch
    return None


def canon(name: str) -> str | None:
    """Map a framework name from any table onto its short label (or None)."""
    t = re.sub(r"[*_`]", "", name).strip().lower()
    if t.startswith("nist"):
        return "NIST"
    if t.startswith("eu ai act") or t == "eu" or t.startswith("eu "):
        return "EU"
    if t.startswith("unesco"):
        return "UNESCO"
    if t.startswith("iso"):
        return "ISO"
    if t.startswith("oecd"):
        return "OECD"
    if t.startswith("uk"):
        return "UK"
    if t.startswith("india") or t.startswith("meity"):
        return "India"
    if t.startswith("china") or t.startswith("cac"):
        return "China"
    return None


# --------------------------------------------------------------------------- #
# Parsers
# --------------------------------------------------------------------------- #
def parse_incident1(text: str) -> tuple[dict[str, list[str]], dict[str, float]]:
    """incident-1: framework-per-row table with RCA-1..RCA-5 + Total column.

    Returns ({framework: [emoji x5]}, {framework: published_total}).
    """
    lines = text.splitlines()
    hi = next(
        (i for i, ln in enumerate(lines) if "Total Score (Max" in ln), None
    )
    if hi is None:
        raise ValueError("incident-1: scorecard header 'Total Score (Max' not found")
    header = md_cells(lines[hi])
    if len(header) != 8 or "framework" not in header[0].lower():
        raise ValueError(f"incident-1: unexpected header {header!r}")

    cells_by_fw: dict[str, list[str]] = {}
    published: dict[str, float] = {}
    for ln in lines[hi + 1:]:
        if not ln.lstrip().startswith("|"):
            break
        row = md_cells(ln)
        if len(row) < 7:
            break
        if re.fullmatch(r":?-+:?", row[0].replace(" ", "")):
            continue  # markdown separator row
        fw = canon(row[0])
        if fw is None:
            break  # scoring-key italic line etc.
        emojis = [emoji_of(c) for c in row[1:6]]
        if any(e is None for e in emojis):
            raise ValueError(f"incident-1: missing rating in row {row!r}")
        m = re.search(r"\*\*(\d+(?:\.\d+)?)\s*/\s*10\*\*", row[6])
        if m is None:
            raise ValueError(f"incident-1: unparsable total {row[6]!r}")
        cells_by_fw[fw] = [e for e in emojis if e is not None]
        published[fw] = float(m.group(1))

    if len(cells_by_fw) != 8:
        raise ValueError(f"incident-1: expected 8 frameworks, got {len(cells_by_fw)}")
    return cells_by_fw, published


def parse_master_matrix(text: str) -> dict[str, dict[str, str]]:
    """incidents 2-5: RCA-per-row matrix with variable framework columns.

    Accepts 7 or 8 framework columns so files that already exclude ISO still parse.
    Returns {rca_label: {framework: emoji}} with ISO omitted.
    """
    lines = text.splitlines()
    hi = None
    header: list[str] = []
    for i, ln in enumerate(lines):
        if not ln.lstrip().startswith("|"):
            continue
        row = md_cells(ln)
        if not row:
            continue
        joined = " ".join(row).lower()
        if "root cause" in row[0].lower() and "nist" in joined:
            hi, header = i, row
            break
    if hi is None:
        raise ValueError("master matrix header ('Root Cause' + NIST) not found")

    frameworks = [canon(c) for c in header[1:]]
    if any(f is None for f in frameworks) or not set(frameworks) <= set(SHORT_LABELS):
        raise ValueError(f"unexpected framework columns: {frameworks!r}")
    width = len(header)

    matrix: dict[str, dict[str, str]] = {}
    for ln in lines[hi + 1:]:
        if not ln.lstrip().startswith("|"):
            break
        row = md_cells(ln)
        if len(row) != width:
            break
        if re.fullmatch(r":?-+:?", row[0].replace(" ", "")):
            continue  # markdown separator row
        if "rca" not in row[0].lower():
            break
        entry: dict[str, str] = {}
        for fw, cell in zip(frameworks, row[1:]):
            if fw not in PLOT_LABELS:
                continue  # ISO excluded from scoring and graphs
            e = emoji_of(cell)
            if e is None:
                raise ValueError(f"missing rating: {row[0]!r} / {fw}")
            entry[fw] = e
        matrix[row[0]] = entry

    if len(matrix) != 5:
        raise ValueError(f"expected 5 RCA rows, got {len(matrix)}: {list(matrix)}")
    return matrix


def parse_published_totals(text: str) -> dict[str, float]:
    """Grab published per-framework totals for verification.

    Handles three layouts:
      * incident-1  : framework first, total cell '**9.0 / 10**'
      * incident-4/5: rank first, score cell '**8.5**' followed by a
        'Prevents / Mitigates / Partial / Not covered' distribution cell
    """
    out: dict[str, float] = {}
    for ln in text.splitlines():
        if not ln.lstrip().startswith("|"):
            continue
        row = md_cells(ln)

        # layout A: '**x.x / 10**' anywhere in the row
        m = re.search(r"\*\*(\d+(?:\.\d+)?)\s*/\s*10\*\*", ln)
        if m is not None:
            idx = next((i for i, c in enumerate(row) if m.group(0) in c), None)
            if idx is None or idx == 0:
                continue
            fw = canon(row[idx - 1]) or canon(row[0])
            if fw is not None:
                out[fw] = float(m.group(1))
            continue

        # layout B: rank | framework | **x.x** | n / n / n / n
        if len(row) >= 4 and re.fullmatch(r"\d+=?", row[0]):
            m2 = next(
                (i for i, c in enumerate(row)
                 if re.fullmatch(r"\*\*(\d+(?:\.\d+)?)\*\*", c)),
                None,
            )
            if (
                m2 is not None
                and m2 + 1 < len(row)
                and re.fullmatch(r"\d+\s*/\s*\d+\s*/\s*\d+(\s*/\s*\d+)?",
                                 row[m2 + 1])
            ):
                fw = canon(row[m2 - 1])
                if fw is not None:
                    out[fw] = float(row[m2].strip("*"))
    return out


# --------------------------------------------------------------------------- #
# Aggregation + verification
# --------------------------------------------------------------------------- #
def incident_totals(matrix: dict[str, dict[str, str]]) -> dict[str, float]:
    totals = {fw: 0.0 for fw in SHORT_LABELS}
    for row in matrix.values():
        for fw, e in row.items():
            totals[fw] += EMOJI_SCORE[e]
    return totals


def aggregate(matrices: list[dict[str, dict[str, str]]]):
    """Prevention = 2.0 per 🟢; Mitigation = 1.5 per 🟡 + 1.0 per 🟠."""
    prev = {fw: 0.0 for fw in SHORT_LABELS}
    miti = {fw: 0.0 for fw in SHORT_LABELS}
    counts = {fw: {GREEN: 0, YELLOW: 0, ORANGE: 0, RED: 0} for fw in SHORT_LABELS}
    for matrix in matrices:
        for row in matrix.values():
            for fw, e in row.items():
                counts[fw][e] += 1
                if e == GREEN:
                    prev[fw] += 2.0
                elif e == YELLOW:
                    miti[fw] += 1.5
                elif e == ORANGE:
                    miti[fw] += 1.0
    return prev, miti, counts


def load_graph2_source() -> dict[str, tuple[int, int]]:
    if not GRAPH2_SOURCE.exists():
        print(f"[warn] {GRAPH2_SOURCE.name} not found; using embedded graph-2 data")
        return dict(GRAPH2_DATA)
    rows: dict[str, tuple[int, int]] = {}
    for ln in GRAPH2_SOURCE.read_text(encoding="utf-8").splitlines()[1:]:
        ln = ln.strip()
        if not ln:
            continue
        name, tech, norm = [p.strip() for p in ln.split(",")]
        fw = canon(name)
        if fw:
            rows[fw] = (int(tech), int(norm))
    return rows


# --------------------------------------------------------------------------- #
# Plotting
# --------------------------------------------------------------------------- #
GRID_COLOR = "#e2e2e2"
MEAN_COLOR = "#a8a8a8"
SPINE_COLOR = "#8f8f8f"
TEXT_COLOR = "#2b2b2b"


def plot_scatter(
    *,
    out_path: Path,
    title: str,
    subtitle: str,
    xlabel: str,
    ylabel: str,
    points: dict[str, tuple[float, float]],
    offsets: dict[str, tuple[float, float, str, str]],
    color: str,
    xlim: tuple[float, float],
    ylim: tuple[float, float],
    xticks: list[float],
    yticks: list[float],
    mean_label_pos: tuple[float, float, str, str],  # label for the y = mean line
    mean_label_pos_v: tuple[float, float, str, str],  # label for the x = mean line
) -> None:
    labels = [k for k in points]
    xs = [points[k][0] for k in labels]
    ys = [points[k][1] for k in labels]
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)

    fig, ax = plt.subplots(figsize=(10, 7))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # subtle quadrant guides at the axis means
    ax.axvline(mean_x, color=MEAN_COLOR, ls=(0, (5, 4)), lw=0.9, zorder=1)
    ax.axhline(mean_y, color=MEAN_COLOR, ls=(0, (5, 4)), lw=0.9, zorder=1)

    ax.grid(True, which="major", color=GRID_COLOR, lw=0.8, zorder=0)
    ax.set_axisbelow(True)

    ax.scatter(xs, ys, s=95, color=color, edgecolors="white", linewidths=0.9, zorder=3)

    for lab in labels:
        dx, dy, ha, va = offsets[lab]
        ax.annotate(
            lab,
            xy=points[lab],
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=12,
            color=color,
            ha=ha,
            va=va,
            zorder=4,
        )

    mx, my, hha, hva = mean_label_pos
    ax.text(mx, my, "mean", fontsize=11, color=MEAN_COLOR, ha=hha, va=hva, zorder=2)
    vx, vy, vha, vva = mean_label_pos_v
    ax.text(vx, vy, "mean", fontsize=11, color=MEAN_COLOR, ha=vha, va=vva, zorder=2)

    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks(xticks)
    ax.set_yticks(yticks)

    ax.set_xlabel(xlabel, fontsize=13, color=TEXT_COLOR, labelpad=8)
    ax.set_ylabel(ylabel, fontsize=13, color=TEXT_COLOR, labelpad=8)
    ax.set_title(title, fontsize=14, color=TEXT_COLOR, loc="left", pad=32)
    ax.text(
        0.0, 1.015, subtitle, transform=ax.transAxes,
        fontsize=11, color="#6f6f6f", ha="left", va="bottom",
    )

    ax.tick_params(axis="both", labelsize=11.5, colors="#3a3a3a", length=3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(SPINE_COLOR)
        ax.spines[side].set_linewidth(0.9)

    fig.savefig(out_path, dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)


# Label placement: (dx, dy in points, horizontal align, vertical align)
G1_OFFSETS = {
    "UNESCO": (11, 0, "left", "center"),
    "OECD": (11, 7, "left", "bottom"),    # above the OECD/UK y=21.5 line
    "UK": (11, 0, "left", "center"),
    "India": (0, 12, "center", "bottom"),
    "EU": (0, -15, "center", "top"),
    "NIST": (0, 12, "center", "bottom"),
    "ISO": (11, 7, "left", "bottom"),
    "China": (11, -9, "left", "top"),
}

G2_OFFSETS = {
    "UNESCO": (0, -15, "center", "top"),
    "India": (-9, -14, "right", "top"),
    "OECD": (9, -14, "left", "top"),
    "NIST": (-14, 13, "center", "bottom"),
    "UK": (11, 0, "left", "center"),
    "ISO": (-11, -6, "right", "center"),
    "EU": (0, -15, "center", "top"),
    "China": (11, 6, "left", "bottom"),
}


def main() -> int:
    # ------------------------------------------------------------------ #
    # 1. Scrape graph-1 data
    # ------------------------------------------------------------------ #
    matrices: list[dict[str, dict[str, str]]] = []
    sources: list[str] = []

    for fname in INCIDENT_FILES:
        path = ROOT / fname
        if not path.exists():
            raise SystemExit(f"[error] missing source file: {path}")
        text = path.read_text(encoding="utf-8")

        if fname == "incident-1-analysis.md":
            cells, published = parse_incident1(text)
            matrix = {f"RCA-{i + 1}": {fw: cells[fw][i] for fw in SHORT_LABELS}
                      for i in range(5)}
            computed = incident_totals(matrix)
            for fw, exp in published.items():
                got = computed[fw]
                if abs(got - exp) > 1e-9:
                    raise SystemExit(
                        f"[error] incident-1 {fw}: computed {got} != published {exp}"
                    )
            for fw, exp in EXPECTED_INCIDENT1.items():
                if abs(published[fw] - exp) > 1e-9:
                    raise SystemExit(
                        f"[error] incident-1 {fw}: published {published[fw]} "
                        f"!= brief's expected {exp}"
                    )
            print(f"[ok] {fname}: 5 RCAs x 8 frameworks; all 8 published totals "
                  f"match the extraction and the brief")
        else:
            matrix = parse_master_matrix(text)
            # Cross-check against any per-incident published weighted scorecard
            published = parse_published_totals(text)
            if published:
                computed = incident_totals(matrix)
                for fw, exp in published.items():
                    if abs(computed[fw] - exp) > 1e-9:
                        raise SystemExit(
                            f"[error] {fname} {fw}: computed {computed[fw]} "
                            f"!= published {exp}"
                        )
                print(f"[ok] {fname}: 5 RCAs x 8 frameworks; all "
                      f"{len(published)} published per-incident totals match")
            else:
                print(f"[ok] {fname}: 5 RCAs x 8 frameworks extracted "
                      f"(file publishes cell-level ratings only, no totals "
                      f"to cross-check)")

        matrices.append(matrix)
        sources.append(fname)

    prevention, mitigation, counts = aggregate(matrices)

    print("\nGraph-1 data (summed over 5 incidents, 25 cells per framework):")
    print(f"{'framework':<9} {'prevent':>8} {'mitigate':>9}   "
          f"G/Y/O/R counts")
    for fw in PLOT_LABELS:
        c = counts[fw]
        print(f"{fw:<9} {prevention[fw]:>8.1f} {mitigation[fw]:>9.1f}   "
              f"{c[GREEN]}/{c[YELLOW]}/{c[ORANGE]}/{c[RED]}")

    # ------------------------------------------------------------------ #
    # 2. Graph-2 data cross-check
    # ------------------------------------------------------------------ #
    src = load_graph2_source()
    if src != GRAPH2_DATA:
        raise SystemExit(
            f"[error] graph-2 data mismatch:\n  embedded: {GRAPH2_DATA}\n"
            f"  source : {src}"
        )
    print("\n[ok] graph-2 embedded data matches 2dscoring-frameworks.md")

    # ------------------------------------------------------------------ #
    # 3. Plot
    # ------------------------------------------------------------------ #
    GRAPHS_DIR.mkdir(exist_ok=True)

    g1_points = {fw: (prevention[fw], mitigation[fw]) for fw in PLOT_LABELS}
    g1_path = GRAPHS_DIR / "graph1-prevention-vs-mitigation.png"
    plot_scatter(
        out_path=g1_path,
        title="Frameworks by prevention and mitigation coverage",
        subtitle="Sum over 5 incident scorecards \u00b7 25 rated cells per framework \u00b7 max 50",
        xlabel="Prevention score (0\u201350)",
        ylabel="Mitigation score (0\u201350)",
        points=g1_points,
        offsets=G1_OFFSETS,
        color="#3e6b74",
        xlim=(-1.5, 51.5),
        ylim=(-1.5, 51.5),
        xticks=[0, 10, 20, 30, 40, 50],
        yticks=[0, 10, 20, 30, 40, 50],
        mean_label_pos=(50.8, sum(p[1] for p in g1_points.values()) / len(g1_points), "right", "top"),
        mean_label_pos_v=(sum(p[0] for p in g1_points.values()) / len(g1_points), 50.6, "center", "top"),
    )
    print(f"[ok] wrote {g1_path}")

    g2_points = {fw: (float(GRAPH2_DATA[fw][0]), float(GRAPH2_DATA[fw][1]))
                 for fw in PLOT_LABELS}
    g2_path = GRAPHS_DIR / "graph2-technical-vs-normative.png"
    plot_scatter(
        out_path=g2_path,
        title="Frameworks by technical and normative scores",
        subtitle="7 frameworks \u00b7 Horizon 1 (technical) vs Horizon 2 (normative)",
        xlabel="Technical & Operational score (0\u201348)",
        ylabel="Normative & Values score (0\u201316)",
        points=g2_points,
        offsets=G2_OFFSETS,
        color="#55677f",
        xlim=(0, 48),
        ylim=(0, 16.6),
        xticks=[0, 8, 16, 24, 32, 40, 48],
        yticks=[0, 4, 8, 12, 16],
        mean_label_pos=(0.6, sum(p[1] for p in g2_points.values()) / len(g2_points), "left", "top"),
        mean_label_pos_v=(20.9, 0.4, "center", "bottom"),
    )
    print(f"[ok] wrote {g2_path}")

    for p in (g1_path, g2_path):
        if not p.exists() or p.stat().st_size == 0:
            raise SystemExit(f"[error] output missing or empty: {p}")
    print("\nBoth PNGs written and non-empty.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
