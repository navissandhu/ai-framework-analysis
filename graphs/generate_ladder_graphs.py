#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_ladder_graphs.py
=========================
Two "Why these 8 frameworks?" visuals for the LinkedIn series:

  graphs/graph3-legal-ladder.png
      The legal-effect ladder. Six rungs, enforcement power increases upwards,
      each rung carrying the frameworks that sit on it.

  graphs/graph4-legal-staircase.png
      The same six levels as an ascending staircase, read left to right.

The content is the project's locked scope (frameworks.md) plus the scoring rule
in revised-rubric-comparison.md (see also till-now-summary.md section 3):

    Any control that is not legally binding or otherwise enforceable scores at
    most 2 of 4. A 4 requires statute, binding regulatory direction, contract,
    or third-party certification that must be evidenced to retain the
    certificate.

That is why the top four rungs show "max 2/4" and the bottom two show "4/4".
Nothing here is scraped: these are categorical labels, not measurements.

Usage:  python graphs/generate_ladder_graphs.py   (or: py graphs/generate_ladder_graphs.py)
Requires: matplotlib  (py -m pip install matplotlib)
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

GRAPHS_DIR = Path(__file__).resolve().parent

# --------------------------------------------------------------------------- #
# House style (matches generate_graphs.py: white bg, muted palette, 200 dpi)
# --------------------------------------------------------------------------- #
TEXT_COLOR = "#2b2b2b"
MUTED_COLOR = "#6f6f6f"
RAIL_COLOR = "#9aa4a8"
DARK_ACCENT = "#2f5d63"

# Light -> dark. Index 0 is the softest rung, index 5 the hardest.
RAMP = ["#e2ebed", "#c1d6da", "#9dbec4", "#7ba3aa", "#5a8790", "#3e6b74"]
WHITE_INK_FROM = 3  # ramp indices at/above this get white text

plt.rcParams["font.family"] = "DejaVu Sans"

# --------------------------------------------------------------------------- #
# The data — bottom rung first (softest), top rung last (hardest)
# (legal nature, frameworks on this rung, can it compel?, what it can do, cap)
# --------------------------------------------------------------------------- #
RUNGS = [
    (
        "Soft law",
        "UNESCO Recommendation \u00b7 OECD AI Principles",
        False,
        "Sets the vocabulary and the values floor",
        "max 2/4",
    ),
    (
        "Non-binding guidelines",
        "India MeitY AI Governance Guidelines",
        False,
        "Pro-innovation counterpoint; CERT-In's 6-hour clock sits underneath",
        "max 2/4",
    ),
    (
        "Voluntary commitments",
        "UK AISI \u00b7 Frontier AI Safety Commitments",
        False,
        "Only frontier-specific regime; only one covering pre-deployment evals",
        "max 2/4",
    ),
    (
        "Voluntary standard",
        "NIST AI RMF 1.0 \u00b7 NIST AI 600-1",
        False,
        "Most granular control catalogue; imported by every other rung",
        "max 2/4",
    ),
    (
        "Certifiable standard",
        "ISO/IEC 42001:2023",
        True,
        "Third-party audit; lose the certificate if controls lapse",
        "4/4",
    ),
    (
        "Binding law",
        "EU AI Act \u00b7 China CAC Measures",
        True,
        "Fines, suspension, takedown, statutory deadlines",
        "4/4",
    ),
]

# Short forms for the staircase, where each step is one column wide. The full
# names stay on the ladder, which has a wide centre column.
STAIRCASE_LABELS = [
    ("Soft law", "UNESCO \u00b7 OECD"),
    ("Guidelines", "India MeitY"),
    ("Commitments", "UK AISI"),
    ("Voluntary standard", "NIST AI RMF"),
    ("Certifiable", "ISO/IEC 42001"),
    ("Binding law", "EU AI Act \u00b7 China CAC"),
]

FOOTNOTE = (
    "Score cap: a control that is not binding or otherwise enforceable scores at most 2 of 4. "
    "ISO/IEC 42001 keeps its 4s because certification is evidenced enforcement \u2014 "
    "the certificate is withdrawn when the controls lapse."
)
SOURCE = "Source: frameworks.md (scope) \u00b7 revised-rubric-comparison.md \u00a72.3 (scoring rule)"


def ink(fill_index: int) -> str:
    """Text colour that stays legible on a ramp fill."""
    return "#ffffff" if fill_index >= WHITE_INK_FROM else TEXT_COLOR


# --------------------------------------------------------------------------- #
# Graph 3 — the ladder
# --------------------------------------------------------------------------- #
def draw_ladder(out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(12, 7.4))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    fig.subplots_adjust(top=0.855, bottom=0.135, left=0.012, right=0.988)

    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.05, 6.45)
    ax.axis("off")

    x_left, x_right = 0.205, 0.755
    rung_y = [0.55 + i for i in range(len(RUNGS))]

    # The two vertical rails
    for x in (x_left, x_right):
        ax.plot(
            [x, x], [rung_y[0] - 0.42, rung_y[-1] + 0.44],
            color=RAIL_COLOR, lw=3.4, solid_capstyle="round", zorder=1,
        )

    for i, (nature, frameworks, compels, can_do, cap) in enumerate(RUNGS):
        y = rung_y[i]
        fill = RAMP[i]

        # rung
        ax.plot(
            [x_left, x_right], [y, y],
            color=fill, lw=8.0, solid_capstyle="butt", zorder=2,
        )

        # framework names sit just above the rung
        ax.text(
            (x_left + x_right) / 2, y + 0.20, frameworks,
            ha="center", va="center", fontsize=11.5, color=TEXT_COLOR, zorder=3,
        )

        # legal nature, outside the left rail
        ax.text(
            x_left - 0.022, y, nature,
            ha="right", va="center", fontsize=11.5,
            fontweight="bold", color=TEXT_COLOR,
        )

        # what the rung can actually do, just below the rung
        ax.text(
            (x_left + x_right) / 2, y - 0.215, can_do,
            ha="center", va="center", fontsize=9.0,
            color=MUTED_COLOR, style="italic",
        )

        # enforcement verdict + score ceiling, outside the right rail
        if compels:
            ax.text(
                x_right + 0.028, y + 0.115, "\u2713 compels",
                ha="left", va="center", fontsize=9.8,
                fontweight="bold", color=DARK_ACCENT,
            )
        else:
            ax.text(
                x_right + 0.028, y + 0.115, "\u2717 does not compel",
                ha="left", va="center", fontsize=9.8, color=MUTED_COLOR,
            )
        ax.text(
            x_right + 0.028, y - 0.135, f"ceiling {cap.replace('max ', '')}",
            ha="left", va="center", fontsize=9.2, color=MUTED_COLOR,
        )

    # direction cue, top-left (clear of the rung labels)
    ax.text(
        0.012, 6.30, "more enforceable \u2191",
        ha="left", va="center", fontsize=9.2,
        color=MUTED_COLOR, style="italic",
    )

    fig.text(
        0.012, 0.975, "The legal-effect ladder: what each rung can actually do",
        fontsize=15, fontweight="bold", color=TEXT_COLOR, ha="left", va="top",
    )
    fig.text(
        0.012, 0.930,
        "Eight frameworks \u00b7 six rungs \u00b7 content quality is scored separately from legal force",
        fontsize=11, color=MUTED_COLOR, ha="left", va="top",
    )

    fig.text(
        0.012, 0.072, textwrap.fill(FOOTNOTE, 118),
        fontsize=8.8, color=MUTED_COLOR, ha="left", va="bottom",
    )
    fig.text(
        0.012, 0.022, SOURCE,
        fontsize=8.4, color="#8a8a8a", ha="left", va="bottom",
    )

    fig.savefig(out_path, dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)


# --------------------------------------------------------------------------- #
# Graph 4 — the staircase
# --------------------------------------------------------------------------- #
def draw_staircase(out_path: Path) -> None:
    n = len(RUNGS)
    fig, ax = plt.subplots(figsize=(12, 6.6))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    fig.subplots_adjust(top=0.855, bottom=0.155, left=0.012, right=0.988)

    ax.set_xlim(-0.12, n + 0.12)
    ax.set_ylim(-1.15, 7.0)
    ax.axis("off")

    for i, ((_nature, _fw, compels, _can_do, _cap), (nature, frameworks)) in enumerate(
        zip(RUNGS, STAIRCASE_LABELS)
    ):
        fill = RAMP[i]
        height = i + 1  # a true staircase: each tread is one level higher

        ax.add_patch(
            Rectangle(
                (i, 0), 1.0, height,
                facecolor=fill, edgecolor="white", linewidth=1.8, zorder=2,
            )
        )

        # verdict, just under the tread
        tag = "\u2713 compels" if compels else "\u2717 does not compel"
        ax.text(
            i + 0.5, height - 0.22, tag,
            ha="center", va="top", fontsize=9.2,
            fontweight="bold" if compels else "normal",
            color=ink(i), zorder=3,
        )

        # legal nature + framework, floating above the tread
        ax.text(
            i + 0.5, height + 0.16, nature,
            ha="center", va="bottom", fontsize=11.5,
            fontweight="bold", color=TEXT_COLOR, zorder=3,
        )
        ax.text(
            i + 0.5, height + 0.52, frameworks,
            ha="center", va="bottom", fontsize=9.5,
            color=MUTED_COLOR, zorder=3,
        )

    # axis: enforcement power increases left -> right
    ax.annotate(
        "", xy=(n + 0.10, -0.52), xytext=(-0.10, -0.52),
        arrowprops=dict(arrowstyle="-|>", color=RAIL_COLOR, lw=1.3,
                        shrinkA=0, shrinkB=0),
    )
    ax.text(
        n / 2.0, -0.86, "enforcement power increases \u2192",
        ha="center", va="center", fontsize=9.6,
        color=MUTED_COLOR, style="italic",
    )

    fig.text(
        0.012, 0.975, "Six rungs, one staircase: from values to compulsion",
        fontsize=15, fontweight="bold", color=TEXT_COLOR, ha="left", va="top",
    )
    fig.text(
        0.012, 0.930,
        "Each step is a legal effect, not a quality ranking \u00b7 the top two steps are the only ones that can compel",
        fontsize=11, color=MUTED_COLOR, ha="left", va="top",
    )
    fig.text(
        0.012, 0.020, SOURCE,
        fontsize=8.4, color="#8a8a8a", ha="left", va="bottom",
    )

    fig.savefig(out_path, dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    ladder = GRAPHS_DIR / "graph3-legal-ladder.png"
    staircase = GRAPHS_DIR / "graph4-legal-staircase.png"

    draw_ladder(ladder)
    draw_staircase(staircase)

    for path in (ladder, staircase):
        if not path.exists() or path.stat().st_size == 0:
            print(f"[fail] {path.name} missing or empty", file=__import__("sys").stderr)
            return 1
        print(f"[ok] wrote {path}  ({path.stat().st_size / 1024:.0f} KB)")

    print("Both PNGs written and non-empty.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
