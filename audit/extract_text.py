"""Extract plain text from the archived evidence sources.

Inputs (evidence/sources):
  - CELEX_32024R1689_cellar.html      (EU AI Act, OJ XHTML via Publications Office)
  - F1a_NIST_AI_RMF_100-1.pdf
  - F1b_NIST_AI_600-1_GenAI_Profile.pdf
  - F7_India_MeitY_AI_Governance_Guidelines_2025.pdf
  - F6_UK_AISI_Frontier_AI_Safety_Commitments_2024.md
  - F8_China_CAC_GenAI_Interim_Measures_2023.md
  - OECD_instrument_648.html          (if downloaded)
Outputs (evidence/text): one .txt per source.
"""

from __future__ import annotations

import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "evidence" / "sources"
OUT = ROOT / "evidence" / "text"
OUT.mkdir(parents=True, exist_ok=True)


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self.skip += 1
        if tag in {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "table"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def html_to_text(raw: str) -> str:
    parser = TextExtractor()
    parser.feed(raw)
    text = "".join(parser.parts)
    text = html.unescape(text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text.strip()


def pdf_to_text(path: Path) -> str:
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        pages.append(f"\n\n[[page {i}]]\n\n" + (page.extract_text() or ""))
    return "".join(pages).strip()


def convert(path: Path) -> bool:
    if not path.exists():
        print(f"[skip] missing {path.name}")
        return False
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        if path.stat().st_size < 10_000:
            print(f"[skip] {path.name}: too small to be a real PDF ({path.stat().st_size} bytes)")
            return False
        text = pdf_to_text(path)
    elif suffix in {".html", ".htm"}:
        text = html_to_text(path.read_text(encoding="utf-8", errors="replace"))
    elif suffix in {".md", ".txt"}:
        text = path.read_text(encoding="utf-8", errors="replace")
    else:
        print(f"[skip] unsupported {path.name}")
        return False
    target = OUT / (path.stem + ".txt")
    target.write_text(text, encoding="utf-8")
    print(f"[ok] {path.name} -> {target.name} ({len(text):,} chars)")
    return True


def main() -> int:
    names = [
        "CELEX_32024R1689_cellar.html",
        "OECD_instrument_648.html",
        "F1a_NIST_AI_RMF_100-1.pdf",
        "F1b_NIST_AI_600-1_GenAI_Profile.pdf",
        "F7_India_MeitY_AI_Governance_Guidelines_2025.pdf",
        "F6_UK_AISI_Frontier_AI_Safety_Commitments_2024.md",
        "F8_China_CAC_GenAI_Interim_Measures_2023.md",
        "UNESCO_Recommendation_2021.pdf",
        "OECD_AI_Principles_2024.pdf",
    ]
    ok = 0
    for name in names:
        if convert(SRC / name):
            ok += 1
    print(f"\n{ok}/{len(names)} sources converted")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
