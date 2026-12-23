#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_sources.py
================
Builds the verifiable source archive in `sources/`.

Inputs
  sources/F2_EU_AI_Act_2024_1689_official.pdf     (downloaded, 144 pp)
  frameworks_source_docs/F1a_NIST_AI_RMF_100-1.pdf
  frameworks_source_docs/F1b_NIST_AI_600-1_GenAI_Profile.pdf
  frameworks_source_docs/F7_India_MeitY_AI_Governance_Guidelines_2025.pdf
  sources/_raw/{oecd,unesco,uk}.md                 (fetched, provenance noted)

Outputs
  sources/text/*.txt          page-marked plain text, for citation checking
  sources/F3_*.md F5_*.md F6_*.md F8_*.md   normalised full-text records
  sources/MANIFEST.md         sha256 + size + source URL + retrieval date

ISO/IEC 42001 is deliberately absent: it is paywalled and, per the project
decision of 30 Nov 2026, it is out of the comparison matrix.

Usage: py tools/build_sources.py
"""

from __future__ import annotations

import hashlib
import re
from datetime import date
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
RAW = SRC / "_raw"
TXT = SRC / "text"
FSD = ROOT / "frameworks_source_docs"

TODAY = date.today().isoformat()

# (output stem, pdf path, label)
PDFS = [
    ("F2_EU_AI_Act_2024_1689", SRC / "F2_EU_AI_Act_2024_1689_official.pdf",
     "Regulation (EU) 2024/1689 (AI Act), OJ L, 12.7.2024"),
    ("F1a_NIST_AI_RMF_1.0", FSD / "F1a_NIST_AI_RMF_100-1.pdf",
     "NIST AI Risk Management Framework 1.0 (AI 100-1), Jan 2023"),
    ("F1b_NIST_AI_600-1", FSD / "F1b_NIST_AI_600-1_GenAI_Profile.pdf",
     "NIST AI 600-1, Generative AI Profile, Jul 2024"),
    ("F7_India_MeitY_2025", FSD / "F7_India_MeitY_AI_Governance_Guidelines_2025.pdf",
     "India AI Governance Guidelines, MeitY, Nov 2025"),
]

# (output file, raw file, title, provenance)
MDS = [
    ("F5_OECD_LEGAL-0449_2024.md", RAW / "oecd.md",
     "OECD Recommendation of the Council on Artificial Intelligence (OECD/LEGAL/0449)",
     "https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0449"),
    ("F3_UNESCO_RECOMMENDATION_2021.md", RAW / "unesco.md",
     "UNESCO Recommendation on the Ethics of Artificial Intelligence (2021)",
     "https://www.unesco.org/en/artificial-intelligence/recommendation-ethics"),
    ("F6_UK_AISI_FRONTIER_COMMITMENTS_2024.md", RAW / "uk.md",
     "Frontier AI Safety Commitments, AI Seoul Summit 2024 (UK AISI)",
     "https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024"),
]

NOTE_UNESCO = """
> **Scope note.** This record contains the ten principles with their official
> descriptions, as published by UNESCO, plus the four core values. It is *not*
> the full 40-page Recommendation: `unesdoc.unesco.org` returns HTTP 403 to
> automated retrieval and the Internet Archive is offline as of 30 Nov 2026.
> The project cites UNESCO **by principle name, never by number** (see
> `frameworks_source_docs/F3_UNESCO_AI_Ethics_2021.md`), so name-level
> verification is sufficient here. Section-level paragraph numbers are NOT
> verifiable from this record.
"""

NOTE_OECD = """
> **Note on numbering.** The OECD instrument numbers principles `1.1`-`1.5`
> (value-based) and `2.1`-`2.5` (policy recommendations), with lettered
> sub-paragraphs `a)`, `b)`, `c)`. So `1.4(b)` is a valid citation format;
> `1.4` alone is *Robustness, security and safety*, and accountability is `1.5`.
"""


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_pdf(pdf: Path, out: Path, label: str) -> int:
    doc = pymupdf.open(pdf)
    parts = [f"# {label}", f"# extracted {TODAY} from {pdf.name}", ""]
    for i, page in enumerate(doc, start=1):
        parts.append(f"\n[[p.{i}]]\n")
        parts.append(page.get_text())
    doc.close()
    out.write_text("".join(parts), encoding="utf-8")
    return i


def strip_jina(text: str) -> str:
    """Drop the jina reader preamble, keep the document body."""
    marker = "Markdown Content:"
    i = text.find(marker)
    return text[i + len(marker):].lstrip() if i >= 0 else text


def main() -> int:
    TXT.mkdir(parents=True, exist_ok=True)
    rows: list[tuple[str, str, str, str]] = []  # name, kind, bytes, sha

    for stem, pdf, label in PDFS:
        if not pdf.exists() or pdf.stat().st_size == 0:
            print(f"[skip] {pdf.name} missing or empty")
            continue
        out = TXT / f"{stem}.txt"
        pages = extract_pdf(pdf, out, label)
        rows.append((out.name, f"PDF text, {pages} pages", str(out.stat().st_size),
                     sha256(out)[:16]))
        print(f"[ok] {out.name}  ({pages} pages)")

    for name, raw, title, url in MDS:
        if not raw.exists():
            print(f"[skip] {raw.name} missing")
            continue
        body = strip_jina(raw.read_text(encoding="utf-8", errors="replace"))
        note = NOTE_UNESCO if "UNESCO" in name else NOTE_OECD if "OECD" in name else ""
        header = (
            f"# {title}\n\n"
            f"**Retrieved**: {TODAY}\n"
            f"**Source URL**: {url}\n"
            f"**Capture method**: rendering proxy (`r.jina.ai`) of the vendor page, "
            f"because the site blocks direct automated retrieval. Text is verbatim "
            f"as rendered; formatting normalised to Markdown.\n"
            f"**Status**: full operative text where noted above; see scope note.\n"
            f"{note}\n---\n\n"
        )
        (SRC / name).write_text(header + body, encoding="utf-8")
        rows.append((name, "web capture", str((SRC / name).stat().st_size),
                     sha256(SRC / name)[:16]))
        print(f"[ok] {name}")

    # China: the existing F8 record is already a full-text translation record.
    f8 = FSD / "F8_China_CAC_GenAI_Interim_Measures_2023.md"
    if f8.exists():
        rows.append((f8.name, "full-text translation (in frameworks_source_docs)",
                     str(f8.stat().st_size), sha256(f8)[:16]))

    lines = [
        "# Source Archive — MANIFEST",
        "",
        f"Rebuilt {TODAY} by `tools/build_sources.py`. Every citation in the report",
        "must resolve to a file listed here.",
        "",
        "| File | Kind | Bytes | sha256 (first 16) |",
        "|---|---|---:|---|",
    ]
    for name, kind, size, digest in rows:
        lines.append(f"| `{name}` | {kind} | {size} | `{digest}` |")
    lines += [
        "",
        "## Gaps that remain",
        "",
        "- **ISO/IEC 42001:2023** — paywalled; excluded from the comparison matrix by",
        "  decision of 30 Nov 2026. Any ISO citation still present in older files is",
        "  unverifiable and must be removed, not softened.",
        "- **UNESCO** — principle names and descriptions only; paragraph numbers are",
        "  not available from this capture.",
        "- **China** — English translation; the Chinese original is at",
        "  `cac.gov.cn/2023-07/13/c_1690898327029107.htm` and was not archived.",
        "- **India** — text extracted from the MeitY PDF; page numbers in the report",
        "  refer to that PDF's pagination.",
    ]
    (SRC / "MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[ok] MANIFEST.md  ({len(rows)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
