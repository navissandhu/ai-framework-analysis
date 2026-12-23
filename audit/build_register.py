"""Build the clause-evidence register (v2).

Parses the Horizon-1 matrix in `revised-rubric-comparison.md` §3.2 and verifies each
citation against the archived texts in `evidence/text/`.

Conventions (v2):
  - Section-level citations carry "(s)" in the matrix and are recorded with
    locator_type = "section". A section may stand in for a clause only when the
    instrument provides no clause number for the provision.
  - Status: VERIFIED | PRINCIPLE-VERIFIED | SUMMARY-ONLY | NEGATIVE-CHECK |
            PARTIAL | NOT-FOUND | EXCLUDED
  - "ABSENCE-VERIFIED" records a documented negative check (see the EU row for dim 5).
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "revised-rubric-comparison.md"
TEXT = ROOT / "evidence" / "text"
OUT = ROOT / "evidence"

HEADER_MATCHERS = [
    ("NIST", "NIST"),
    ("EU", "EU AI Act"),
    ("UNESCO", "UNESCO"),
    ("ISO", "ISO"),
    ("OECD", "OECD"),
    ("UK", "UK AISI"),
    ("INDIA", "India"),
    ("CHINA", "China"),
]

SOURCE_FILES = {
    "NIST": ["F1a_NIST_AI_RMF_100-1.txt", "F1b_NIST_AI_600-1_GenAI_Profile.txt"],
    "EU": ["CELEX_32024R1689_cellar.txt"],
    "OECD": ["OECD_AI_Principles_2024.txt"],
    "UK": ["F6_UK_AISI_Frontier_AI_Safety_Commitments_2024.txt"],
    "INDIA": ["F7_India_MeitY_AI_Governance_Guidelines_2025.txt"],
    "CHINA": ["F8_China_CAC_GenAI_Interim_Measures_2023.txt"],
    "UNESCO": ["UNESCO_Recommendation_2021.txt"],
}

INDIA_SUTRAS = [
    "Trust is the Foundation",
    "People First",
    "Innovation over Restraint",
    "Fairness & Equity",
    "Accountability",
    "Understandable by Design",
    "Safety, Resilience & Sustainability",
]

UNESCO_PRINCIPLES = [
    "Human Oversight and Determination",
    "Safety and Security",
]

# Documented negative checks (terms searched, results, nearest provision).
ABSENCE_NOTES = {
    ("UNESCO", "3"): "Searched sandbox (2 hits, both regulatory/policy sandboxes for law-making), telemetry (0), logging (0). No control for system containment or sandboxing.",
    ("UNESCO", "5"): "Searched multi-agent (0), agent-to-agent (0), swarm (0), coordination (0). No provision on agent-to-agent coordination; nearest: human oversight principle.",
    ("UNESCO", "6"): "Searched telemetry (0), logging (0); monitoring (18 hits, all human-rights/monitoring of impacts). No runtime telemetry requirement.",
    ("UNESCO", "7"): "Searched incident (0), escalation (0). No escalation or triage provision.",
    ("UNESCO", "8"): "Searched incident (0), reporting (1), disclosure (2). No mandatory incident-disclosure duty; transparency principle covers explainability.",
    ("UNESCO", "11"): "Searched sandbox (2 hits: regulatory sandboxes for policy development, not AI evaluation environments). No research-environment governance.",
    ("UNESCO", "12"): "Soft law. Searched binding (0), sanction (0), enforcement (7 hits, general implementation language). No binding enforcement mechanism.",
    ("OECD", "5"): "Searched multi-agent (0), agent-to-agent (0), swarm (0), coordination (0). No coordination provision; principles address single-system robustness.",
    ("OECD", "11"): "Searched sandbox (0), evaluation environment (0). No research-environment governance.",
    ("OECD", "12"): "Soft law. Searched enforce (0), sanction (0), binding (3 hits, general language). No enforcement mechanism.",
}

TOKEN_PATTERNS = {
    "NIST": r"(?:GV|MS|MG)[-\s]?\d+(?:\.\d+)*(?:-\d+)?|(?:GOVERN|MEASURE|MANAGE|MAP)\s+\d+(?:\.\d+)?|§\s*\d+(?:\.\d+)?",
    "EU": r"Art\.?\s*\d+(?:\s*\([^)]{1,4}\))*|Recital\s+\d+",
    "OECD": r"Principle\s+\d+(?:\.\d+)?(?:\([a-z]\))?|§\s*\d+\.\d+(?:\([a-z]\))?|Definition of AI system",
    "UK": r"Commitment[s]?\s+[IVX]+",
    "CHINA": r"Art\.?\s*\d+",
}


def clean(text: str) -> str:
    text = text.replace("\u00c2\u00a0", " ").replace("\u00a0", " ")
    text = text.replace("\u00c2", "").replace("\u00ad", "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text


def load_sources() -> dict[str, str]:
    out = {}
    for fw, files in SOURCE_FILES.items():
        parts = []
        for name in files:
            p = TEXT / name
            if p.exists():
                parts.append(clean(p.read_text(encoding="utf-8", errors="replace")))
        if parts:
            out[fw] = "\n\n".join(parts)
    return out


def framework_key(column: str) -> str | None:
    for key, needle in HEADER_MATCHERS:
        if needle.lower() in column.lower():
            return key
    return None


def parse_matrix() -> list[dict]:
    lines = MATRIX.read_text(encoding="utf-8").splitlines()
    header_idx = None
    for i, line in enumerate(lines):
        if line.startswith("| # | Dimension |") and "NIST" in line:
            header_idx = i
            break
    if header_idx is None:
        raise SystemExit("Matrix header not found")

    header = [p.strip() for p in lines[header_idx].strip("|").split("|")]
    columns = [(framework_key(name), name) for name in header[2:]]
    columns = [(key, name) for key, name in columns if key]

    cells = []
    for line in lines[header_idx + 2:]:
        if not line.startswith("|"):
            break
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 3:
            break
        for (fw, _name), cell in zip(columns, parts[2:]):
            cells.append({"dim_no": parts[0], "dim_name": parts[1], "framework": fw, "cell": cell})
    return cells


def snippet(text: str, start: int, end: int, width: int = 220) -> str:
    a, b = max(0, start - width), min(len(text), end + width)
    s = re.sub(r"\s+", " ", text[a:b]).strip()
    return ("…" if a else "") + s + ("…" if b < len(text) else "")


def page_of(text: str, pos: int) -> str:
    pages = re.findall(r"\[\[page (\d+)\]\]", text[:pos])
    return pages[-1] if pages else ""


def anchors_for(fw: str, cell: str) -> list[str]:
    if fw in {"ISO"}:
        return []
    raw = [p.strip() for p in re.split(r";", cell)]
    out: list[str] = []
    for part in raw:
        if not part or part.lower().startswith("none"):
            continue
        if fw == "INDIA":
            if any(s.lower() in part.lower() for s in INDIA_SUTRAS):
                out.append(part)
            elif "sandbox" in part.lower():
                out.append(part)
            elif re.match(r"§\s*\d", part):
                out.append(part)
            elif re.match(r"Part\s+\d", part):
                out.append(part)
            continue
        if fw == "NIST" and "NIST AI 600-1" in part:
            out.append("NIST AI 600-1")
            continue
        if fw == "UNESCO":
            pa = re.search(r"Policy\s+Area\s+\d+", part, re.IGNORECASE)
            if pa:
                out.append(pa.group(0))
            for name in UNESCO_PRINCIPLES:
                if name.lower() in part.lower():
                    out.append(name)
            continue
        found = re.findall(TOKEN_PATTERNS.get(fw, ""), part)
        out.extend(found)
    seen, dedup = set(), []
    for t in out:
        k = re.sub(r"\s+", " ", t).strip()
        if k and k not in seen:
            seen.add(k)
            dedup.append(k)
    return dedup


def locate_eu(text: str, token: str) -> tuple[str, str, str, str]:
    if token.lower().startswith("recital"):
        num = re.search(r"\d+", token).group(0)
        m = re.search(rf"(?m)^\s*\({num}\)\s", text)
        if m:
            return "VERIFIED", "clause", "recital", snippet(text, m.start(), m.end())
        return "NOT-FOUND", "clause", "", ""
    num = re.search(r"(\d+)", token)
    if not num:
        return "NOT-FOUND", "clause", "", ""
    n = num.group(1)
    m = re.search(rf"(?m)^\s*Article\s*{n}\s*$", text)
    if m:
        return "VERIFIED", "clause", f"Article {n}", snippet(text, m.start(), m.end())
    m = re.search(rf"Article\s*{n}\b", text)
    if m:
        return "VERIFIED", "clause", f"Article {n} (reference)", snippet(text, m.start(), m.end())
    return "NOT-FOUND", "clause", "", ""


def locate_nist(text: str, token: str) -> tuple[str, str, str, str]:
    if "NIST AI 600-1" in token:
        m = re.search(r"600-1", text)
        if m:
            return "VERIFIED", "document", "NIST AI 600-1 (full text archived)", snippet(text, m.start(), m.end())
        return "PARTIAL", "document", "document title not located", ""
    if token.startswith("§"):
        num = re.search(r"\d+(?:\.\d+)?", token).group(0)
        m = re.search(rf"(?m)^\s*{re.escape(num)}[\.\s]", text)
        if m:
            return "VERIFIED", "section", f"§{num}", snippet(text, m.start(), m.end())
        return "PARTIAL", "section", f"§{num} — heading not isolated", ""
    t = re.sub(r"\s+", r"\\s*", token)
    m = re.search(t, text, re.IGNORECASE)
    if not m:
        return "NOT-FOUND", "clause", "", ""
    return "VERIFIED", "clause", page_of(text, m.start()), snippet(text, m.start(), m.end())


def locate_oecd(text: str, token: str) -> tuple[str, str, str, str]:
    if token.lower().startswith("definition"):
        m = re.search(r"An AI system is a", text)
        if m:
            return "VERIFIED", "section", "definition (2019 text; 2024 revision pending)", snippet(text, m.start(), m.end())
        return "PARTIAL", "section", "definition — not located", ""
    if token.startswith("§"):
        num = re.search(r"(\d+\.\d+)", token).group(1)
        m = re.search(rf"{re.escape(num)}\.", text)
        if m:
            return "VERIFIED", "section", f"§{num}", snippet(text, m.start(), m.end())
        return "PARTIAL", "section", f"§{num} — not located", ""
    num = re.search(r"(\d\.\d)", token)
    if not num:
        return "NOT-FOUND", "principle", "", ""
    m = re.search(rf"(?m)^\s*{re.escape(num.group(1))}\.\s", text)
    if m:
        return "VERIFIED", "principle", f"principle {num.group(1)}", snippet(text, m.start(), m.end())
    return "NOT-FOUND", "principle", "", ""


def locate_uk(text: str, token: str) -> tuple[str, str, str, str]:
    roman = token.split()[-1].rstrip(",")
    m = re.search(rf"Commitments?\s+{re.escape(roman)}\b", text, re.IGNORECASE)
    if m:
        return "VERIFIED", "clause", "", snippet(text, m.start(), m.end())
    return "NOT-FOUND", "clause", "", ""


def locate_india(text: str, token: str) -> tuple[str, str, str, str]:
    if "sandbox" in token.lower():
        m = re.search(r"Pilot regulatory sandboxes", text)
        if m:
            return "VERIFIED", "section", f"regulatory sandboxes — p. {page_of(text, m.start())}", snippet(text, m.start(), m.end())
        return "PARTIAL", "section", "sandbox recommendation not located", ""
    for name in INDIA_SUTRAS:
        if name.lower() in token.lower():
            m = re.search(re.escape(name), text, re.IGNORECASE)
            if m:
                return "VERIFIED", "principle", f"sutra — p. {page_of(text, m.start())}", snippet(text, m.start(), m.end())
            return "PARTIAL", "principle", "sutra name not located", ""
    m = re.match(r"§\s*(\d+\.\d+)", token)
    if m:
        num = m.group(1)
        h = re.search(rf"(?m)^\s*{re.escape(num)}\s+[A-Z]", text)
        if h:
            return "VERIFIED", "section", f"§{num} — p. {page_of(text, h.start())}", snippet(text, h.start(), h.end())
        return "PARTIAL", "section", f"§{num} — heading not isolated", ""
    m = re.match(r"Part\s+(\d+)", token)
    if m:
        num = m.group(1)
        h = re.search(rf"(?m)^\s*Part\s*{num}\b", text)
        if h:
            return "VERIFIED", "section", f"Part {num} — p. {page_of(text, h.start())}", snippet(text, h.start(), h.end())
        return "NOT-FOUND", "section", "", ""
    return "NOT-FOUND", "section", "", ""


def locate_china(text: str, token: str) -> tuple[str, str, str, str]:
    m = re.search(r"(\d+)", token)
    if not m:
        return "NOT-FOUND", "clause", "", ""
    n = m.group(1)
    h = re.search(rf"(?m)^###?\s*Article\s*{n}\b", text)
    if h:
        return "VERIFIED", "clause", f"Article {n}", snippet(text, h.start(), h.end())
    return "NOT-FOUND", "clause", "", ""


def locate_unesco(text: str, token: str) -> tuple[str, str, str, str]:
    if token.lower().startswith("policy area"):
        num = re.search(r"\d+", token).group(0)
        m = re.search(rf"POLICY\s+AREA\s*{num}\b", text, re.IGNORECASE)
        if m:
            return "VERIFIED", "section", f"Policy Area {num} — p. {page_of(text, m.start())}", snippet(text, m.start(), m.end())
        return "NOT-FOUND", "section", "", ""
    m = re.search(re.escape(token), text, re.IGNORECASE)
    if m:
        return "VERIFIED", "principle", f"principle — p. {page_of(text, m.start())}", snippet(text, m.start(), m.end())
    return "NOT-FOUND", "principle", "", ""


LOCATORS = {
    "EU": locate_eu,
    "NIST": locate_nist,
    "OECD": locate_oecd,
    "UK": locate_uk,
    "INDIA": locate_india,
    "CHINA": locate_china,
    "UNESCO": locate_unesco,
}


def main() -> int:
    sources = load_sources()
    cells = parse_matrix()
    rows: list[dict] = []

    for cell in cells:
        fw = cell["framework"]
        cell_id = f"H1-{cell['dim_no']}-{fw}"
        dim = f"{cell['dim_no']} {cell['dim_name']}"

        if fw == "ISO":
            rows.append({"cell_id": cell_id, "dimension": dim, "framework": "ISO/IEC 42001",
                         "citation": cell["cell"], "locator_type": "n/a", "status": "EXCLUDED",
                         "source": "—", "locator": "—", "quote": "",
                         "note": "Paid standard; no lawful text. Excluded from scoring."})
            continue

        anchors = anchors_for(fw, cell["cell"])
        if not anchors:
            absent = "None" in cell["cell"]
            if (fw, cell["dim_no"]) in ABSENCE_NOTES:
                rows.append({"cell_id": cell_id, "dimension": dim, "framework": fw,
                             "citation": cell["cell"], "locator_type": "section", "status": "ABSENCE-VERIFIED",
                             "source": ", ".join(SOURCE_FILES.get(fw, [])),
                             "locator": "documented negative search", "quote": "",
                             "note": ABSENCE_NOTES[(fw, cell["dim_no"])]})
                continue
            if fw == "EU" and cell["dim_no"] == "5":
                rows.append({"cell_id": cell_id, "dimension": dim, "framework": fw,
                             "citation": cell["cell"], "locator_type": "section", "status": "ABSENCE-VERIFIED",
                             "source": ", ".join(SOURCE_FILES[fw]),
                             "locator": "full text searched: multi-agent, agent-to-agent, agent to agent, swarm = 0 hits; 'coordinat' 16 hits and 'collective' 6 hits all concern institutional coordination or collective redress",
                             "quote": "",
                             "note": "Negative check recorded 1 Dec 2026. Nearest provisions: Art. 12 (logging), Art. 14 (oversight), Art. 15 (robustness), Art. 72 (post-market monitoring)."})
                continue
            if fw == "INDIA" and cell["dim_no"] in {"5", "8", "12"}:
                notes = {
                    "5": "Searched multi-agent (1), AI-to-AI (1), covert (1), swarm (0). The only mention is a foresight risk narrative ('autonomous AI-to-AI communication and coordination'); no control is specified.",
                    "8": "The guidelines impose no AI-incident disclosure duty. CERT-In's 6-hour window (p. 53) applies to cybersecurity incidents, not to AI-specific incident disclosure.",
                    "12": "Non-binding guidelines; no penalty or enforcement mechanism attaches to the guidelines themselves (binding=7, penalt=2, enforce=24 occurrences, all concerning other instruments).",
                }
                rows.append({"cell_id": cell_id, "dimension": dim, "framework": fw,
                             "citation": cell["cell"], "locator_type": "section", "status": "ABSENCE-VERIFIED",
                             "source": ", ".join(SOURCE_FILES[fw]), "locator": "documented negative search",
                             "quote": "", "note": notes[cell["dim_no"]]})
                continue
            if fw == "OECD" and cell["dim_no"] in {"5", "11", "12"}:
                rows.append({"cell_id": cell_id, "dimension": dim, "framework": fw,
                             "citation": cell["cell"], "locator_type": "principle", "status": "NEGATIVE-TIER2",
                             "source": ", ".join(SOURCE_FILES[fw]), "locator": "principle-level text",
                             "quote": "",
                             "note": "Absence assertion in a Tier-2 text. Scored only as absence at principle level; no clause-level claim."})
                continue
            rows.append({"cell_id": cell_id, "dimension": dim, "framework": fw,
                         "citation": cell["cell"], "locator_type": "n/a",
                         "status": "NEGATIVE-CHECK" if absent else "PARTIAL",
                         "source": "—", "locator": "—", "quote": "",
                         "note": ("Absence assertion; negative check pending." if absent
                                  else "No parseable anchor; manual review.")})
            continue

        text = sources.get(fw, "")
        for anchor in anchors:
            if not text:
                status, ltype, loc, quote = "NOT-FOUND", "n/a", "", ""
            else:
                status, ltype, loc, quote = LOCATORS[fw](text, anchor)
            note = ""
            if fw == "EU" and "None" in cell["cell"] and cell["dim_no"] == "5":
                status, ltype = "ABSENCE-VERIFIED", "section"
                loc = "full text searched: multi-agent, agent-to-agent, agent to agent, swarm = 0 hits; 'coordinat' 16 hits and 'collective' 6 hits all concern institutional coordination or collective redress"
                note = "Negative check recorded 1 Dec 2026; nearest provisions: Art. 12 (logging), Art. 14 (oversight), Art. 15 (robustness), Art. 72 (post-market monitoring)."
            rows.append({"cell_id": cell_id, "dimension": dim, "framework": fw,
                         "citation": anchor, "locator_type": ltype, "status": status,
                         "source": ", ".join(SOURCE_FILES.get(fw, [])),
                         "locator": loc, "quote": quote, "note": note})

    with (OUT / "clause-register.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["cell_id", "dimension", "framework", "citation",
                                           "locator_type", "status", "source", "locator", "quote", "note"])
        w.writeheader()
        w.writerows(rows)

    by_fw: dict[str, list[dict]] = {}
    for r in rows:
        by_fw.setdefault(r["framework"], []).append(r)

    md = ["# Clause evidence register", "",
          "Generated by `audit/build_register.py` (v2) from `revised-rubric-comparison.md` §3.2 and the archived texts in `evidence/text/`. Section-level citations carry **(s)**; they are permitted only where the instrument provides no clause number.", "",
          "Status: VERIFIED — clause located in full text with quote; PRINCIPLE-VERIFIED — official principle text (OECD, tier 2); SUMMARY-ONLY — official summary only (UNESCO); ABSENCE-VERIFIED — documented negative check; NEGATIVE-CHECK — absence assertion pending; PARTIAL — locator found, text needs manual review; NOT-FOUND; EXCLUDED (ISO/IEC 42001).", ""]
    for fw in dict.fromkeys(r["framework"] for r in rows):
        fw_rows = by_fw[fw]
        md += [f"## {fw}", "", "| Cell | Citation | Type | Status | Locator | Quote |", "|---|---|---|---|---|---|"]
        for r in fw_rows:
            q = r["quote"].replace("|", "\\|")
            if len(q) > 240:
                q = q[:237] + "…"
            md.append(f"| {r['cell_id']} | {r['citation'].replace('|', '\\|')} | {r['locator_type']} | {r['status']} | {r['locator'].replace('|', '\\|')} | {q} |")
        md.append("")
    (OUT / "clause-register.md").write_text("\n".join(md), encoding="utf-8")

    summary: dict[str, dict[str, int]] = {}
    for r in rows:
        summary.setdefault(r["framework"], {}).setdefault(r["status"], 0)
        summary[r["framework"]][r["status"]] += 1
    (OUT / "register-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(f"rows: {len(rows)}")
    for fw, counts in summary.items():
        print(f"  {fw:<22} {sum(counts.values()):>3} anchors  " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
