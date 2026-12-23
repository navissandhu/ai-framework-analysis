#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_citations.py
===================
Checks every clause citation in the incident analyses against the archived
source text in `sources/`.

For each framework it extracts the anchors actually written in the report
(`Article 14(4)(b)`, `GOVERN 1.6`, `Principle 1.4(b)`, `Commitment III`,
`Part 2.4`, a named UNESCO principle) and tests whether that anchor exists in
the corresponding source.

Status meanings
  FOUND     the anchor resolves in the archived source
  PARTIAL   the top-level anchor exists but the sub-item did not resolve
  NOT_FOUND the anchor is absent from the source -> the citation is unsupported
  NOSOURCE  no archived text for that framework (should not happen)

Exit code is non-zero if any NOT_FOUND is reported, so this can gate a release.

Usage:
    py tools/verify_citations.py                # all incident-*-analysis.md
    py tools/verify_citations.py incident-2-analysis.md
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"

SOURCES = {
    "EU": [SRC / "text" / "F2_EU_AI_Act_2024_1689.txt"],
    "NIST": [SRC / "text" / "F1a_NIST_AI_RMF_1.0.txt", SRC / "text" / "F1b_NIST_AI_600-1.txt"],
    "OECD": [SRC / "F5_OECD_LEGAL-0449_2024.md"],
    "UNESCO": [SRC / "F3_UNESCO_RECOMMENDATION_2021.md"],
    "UK": [SRC / "F6_UK_AISI_FRONTIER_COMMITMENTS_2024.md"],
    "India": [SRC / "text" / "F7_India_MeitY_2025.txt"],
    "China": [ROOT / "frameworks_source_docs" / "F8_China_CAC_GenAI_Interim_Measures_2023.md"],
}

NAMES = {
    "nist": "NIST", "eu ai act": "EU", "unesco": "UNESCO", "iso": "ISO",
    "oecd": "OECD", "uk aisi": "UK", "india": "India", "meity": "India",
    "china": "China", "cac": "China",
}

UNESCO_PRINCIPLES = [
    "proportionality and do no harm", "safety and security",
    "right to privacy and data protection",
    "multi-stakeholder and adaptive governance", "responsibility and accountability",
    "transparency and explainability", "human oversight and determination",
    "sustainability", "awareness and literacy", "fairness and non-discrimination",
]


def norm(s: str) -> str:
    s = s.replace("\u00ad", "").replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", s)


def load(paths: list[Path]) -> str:
    out = []
    for p in paths:
        if p.exists():
            out.append(norm(p.read_text(encoding="utf-8", errors="replace")))
    return "\n".join(out)


def key_of(text: str) -> str | None:
    t = re.sub(r"[*_`\\]", "", text).strip().lower()
    t = re.sub(r"\(.*?\)", "", t).strip()
    for needle, key in NAMES.items():
        if t.startswith(needle):
            return key
    return None


# --------------------------------------------------------------------------- #
# Anchor extraction
# --------------------------------------------------------------------------- #
def anchors_for(key: str, text: str) -> set[str]:
    found: set[str] = set()
    if key in ("EU", "China"):
        for m in re.finditer(r"Art(?:icle)?\.?\s*(\d{1,2})(?:\((\d)\))?(?:\(([a-z])\))?", text):
            a = f"Article {m.group(1)}"
            if m.group(2):
                a += f"({m.group(2)})"
            if m.group(3):
                a += f"({m.group(3)})"
            found.add(a)
    elif key == "NIST":
        for m in re.finditer(r"\b(GOVERN|MAP|MEASURE|MANAGE)\s+(\d(?:\.\d)?)\b", text):
            found.add(f"{m.group(1)} {m.group(2)}")
        for m in re.finditer(r"\b((?:MG|MS|GV)-\d\.\d-\d{3})\b", text):
            found.add(m.group(1))
    elif key == "OECD":
        for m in re.finditer(r"Principle\s*(\d\.\d)(?:\(([a-c])\))?", text):
            a = m.group(1)
            if m.group(2):
                a += f"({m.group(2)})"
            found.add(a)
    elif key == "UK":
        for m in re.finditer(r"Commitment\s*([IVX]{1,4})", text):
            found.add(m.group(1))
    elif key == "India":
        for m in re.finditer(r"Part\s*(\d\.\d)", text):
            found.add(f"Part {m.group(1)}")
        for m in re.finditer(r"Sutra\s*(\d)", text):
            found.add(f"Sutra {m.group(1)}")
        for m in re.finditer(r"Annexure\s*(\d)", text):
            found.add(f"Annexure {m.group(1)}")
    elif key == "UNESCO":
        low = text.lower()
        for p in UNESCO_PRINCIPLES:
            if p in low:
                found.add(p.title())
    return found


# --------------------------------------------------------------------------- #
# Anchor checking
# --------------------------------------------------------------------------- #
def check(key: str, anchor: str, src: str) -> str:
    if key in ("EU", "China"):
        m = re.match(r"Article (\d+)(?:\((\d)\))?(?:\(([a-z])\))?", anchor)
        num, para, letter = m.group(1), m.group(2), m.group(3)
        pat = re.compile(rf"Article\s+{num}\b")
        hits = list(pat.finditer(src))
        if not hits:
            return "NOT_FOUND"
        if not para and not letter:
            return "FOUND"
        nxt = re.compile(rf"Article\s+{int(num) + 1}\b")
        probes = []
        if para:
            probes.append(re.compile(rf"(?m)^\s*{para}\.\s"))
        if letter:
            probes.append(re.compile(rf"\({letter}\)"))
        # scan every mention of the article, not just the first (recitals
        # cross-reference articles long before the article itself appears)
        for hit in hits:
            end = nxt.search(src, hit.end())
            window = src[hit.end(): end.start() if end else hit.end() + 6000]
            if any(p.search(window) for p in probes):
                return "FOUND"
        return "PARTIAL"

    if key == "NIST":
        if re.match(r"^(MG|MS|GV)-", anchor):
            return "FOUND" if anchor in src else "NOT_FOUND"
        fn, sub = anchor.split(" ", 1)
        pat = re.compile(rf"{fn}\s+{re.escape(sub)}(?!\d)")
        return "FOUND" if pat.search(src) else "NOT_FOUND"

    if key == "OECD":
        m = re.match(r"(\d\.\d)(?:\(([a-c])\))?", anchor)
        num, letter = m.group(1), m.group(2)
        hit = re.search(rf"\b{re.escape(num)}\.\s", src) or re.search(
            rf"\*\*{re.escape(num)}\.", src)
        if not hit:
            return "NOT_FOUND"
        if not letter:
            return "FOUND"
        window = src[hit.start(): hit.start() + 1200]
        return "FOUND" if re.search(rf"{letter}\)", window) else "PARTIAL"

    if key == "UK":
        pat = re.compile(rf"(?m)^\s*{anchor}\.\s")
        return "FOUND" if pat.search(src) or f"\n{anchor}." in src else "NOT_FOUND"

    if key == "India":
        if anchor.startswith("Part"):
            num = anchor.split()[1]
            return "FOUND" if re.search(rf"(?m)^\s*{re.escape(num)}\s", src) else "NOT_FOUND"
        if anchor.startswith("Sutra"):
            return "FOUND" if "sutra" in src.lower() else "NOT_FOUND"
        return "FOUND" if re.search(r"annexure", src, re.I) else "NOT_FOUND"

    if key == "UNESCO":
        return "FOUND" if anchor.split("(")[0].lower()[:18] in src.lower() else "NOT_FOUND"
    return "NOSOURCE"


# --------------------------------------------------------------------------- #
# Document parsing
# --------------------------------------------------------------------------- #
def cells(line: str) -> list[str]:
    parts = line.split("|")
    if parts and not parts[0].strip():
        parts = parts[1:]
    if parts and not parts[-1].strip():
        parts = parts[:-1]
    return [p.strip() for p in parts]


# --------------------------------------------------------------------------- #
# Label check: right number, wrong subject.
# "Principle 1.4 (Accountability)" passes an existence test because 1.4 exists,
# but 1.4 is Robustness, security and safety; accountability is 1.5.
# --------------------------------------------------------------------------- #
def oecd_headings(src: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for m in re.finditer(r"\*\*(\d\.\d)\.\s*([^*\n]{3,80})\*\*", src):
        out[m.group(1)] = m.group(2).strip()
    return out


def label_checks(key: str, text: str, src: str) -> list[tuple[str, str, str]]:
    issues: list[tuple[str, str, str]] = []
    if key == "OECD":
        heads = oecd_headings(src)
        for m in re.finditer(r"Principle\s*(\d\.\d)\s*\(([A-Z][^)]{3,40})\)", text):
            num, label = m.group(1), m.group(2).strip()
            head = heads.get(num)
            if head is None:
                continue
            # accept if the label's first word appears in the real heading
            first = label.split()[0].lower().rstrip(",")
            if first not in head.lower():
                issues.append((f"{num} labelled '{label}'", head, "MISLABEL"))
    return issues


def collect(path: Path) -> dict[tuple[str, str], set[str]]:
    """Return {(framework, anchor)} found in this file."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    out: dict[str, set[str]] = {}

    header: list[str] | None = None
    for line in lines:
        c = cells(line) if line.lstrip().startswith("|") else []

        # matrix header: 9 or 10 cells, framework names from cell 2 on
        if len(c) >= 9 and sum(1 for x in c[2:] if key_of(x)) >= 6:
            header = c
            continue

        # matrix data row
        if header and len(c) == len(header) and re.match(r"^(\*\*)?\d+(\*\*)?$", c[0]):
            for idx in range(2, len(c)):
                k = key_of(header[idx])
                if k:
                    out.setdefault(k, set()).update(anchors_for(k, c[idx]))
            continue

        # prose bullet: * **Framework ...**: ... text
        m = re.match(r"^\s*[*-]\s*\*\*(.+?)\*\*", line)
        if m:
            k = key_of(m.group(1))
            if k:
                out.setdefault(k, set()).update(anchors_for(k, line))
    return {k: v for k, v in out.items()}


def main(argv: list[str]) -> int:
    targets = ([ROOT / argv[1]] if len(argv) > 1
               else sorted(ROOT.glob("incident-*-analysis.md")))
    srcs = {k: load(v) for k, v in SOURCES.items()}

    report: list[str] = [
        "# Citation audit",
        "",
        "Generated by `tools/verify_citations.py` against the archive in `sources/`.",
        "",
        "| File | Framework | Anchor | Status |",
        "|---|---|---|---|",
    ]
    counts = {"FOUND": 0, "PARTIAL": 0, "NOT_FOUND": 0, "NOSOURCE": 0, "MISLABEL": 0}
    problems: list[str] = []

    for path in targets:
        found = collect(path)
        for fw in ("NIST", "EU", "UNESCO", "OECD", "UK", "India", "China"):
            if fw not in found:
                continue
            src = srcs.get(fw, "")
            for anchor in sorted(found[fw]):
                st = check(fw, anchor, src) if src else "NOSOURCE"
                counts[st] = counts.get(st, 0) + 1
                report.append(f"| {path.name} | {fw} | `{anchor}` | {st} |")
                if st in ("NOT_FOUND", "NOSOURCE"):
                    problems.append(f"{path.name}: {fw} `{anchor}` {st}")

        # right number, wrong subject
        for anchor, real, st in label_checks("OECD", path.read_text(encoding="utf-8"),
                                             srcs.get("OECD", "")):
            counts[st] = counts.get(st, 0) + 1
            report.append(f"| {path.name} | OECD | `{anchor}` | {st} (source: {real}) |")
            problems.append(f"{path.name}: OECD {anchor} — source says '{real}'")

    summary = [
        "",
        "## Summary",
        "",
        f"- FOUND: {counts['FOUND']}",
        f"- PARTIAL: {counts['PARTIAL']}",
        f"- NOT_FOUND: {counts['NOT_FOUND']}",
        f"- NOSOURCE: {counts['NOSOURCE']}",
        "",
    ]
    if problems:
        summary += ["## Unsupported citations", ""] + [f"- {p}" for p in problems] + [""]

    (SRC / "CITATION-AUDIT.md").write_text("\n".join(report + summary), encoding="utf-8")

    print("\n".join(summary))
    print(f"full report -> sources/CITATION-AUDIT.md")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
