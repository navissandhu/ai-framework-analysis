# Verification report — Phases 1–3

**Date:** 1 December 2026
**Scope:** the Horizon-1 matrix in `revised-rubric-comparison.md` §3.2 — 12 dimensions × 7 scored frameworks = **84 cells**; **111 citation anchors** in the register.
**Method:** `evidence/verification-method.md`. Register built by `audit/build_register.py`; raw data in `evidence/clause-register.csv`.

## 1. Source status

| Framework | Source | Tier | Result |
|---|---|---|---|
| NIST | Full PDFs (AI 100-1, AI 600-1) | 1 | Ready |
| EU | Full text, 586K characters, Publications Office Cellar | 1 | Ready |
| UK AISI | Full commitments text | 1 | Ready |
| India MeitY | Full 125K-character text | 1 | Ready |
| China CAC | Full measures text | 1 | Ready |
| UNESCO | Full Recommendation PDF, 103K characters (Policy Areas 1–11) | 1 | Ready |
| OECD | Full instrument PDF, 33K characters (2024 definition, principles, §2.3) | 1 | Ready |
| ISO/IEC 42001 | None (paid standard) | — | **Excluded** |

All seven scored instruments are now clause-verifiable. Sources are hashed in `evidence/sources/SHA256SUMS.txt`; retrieval history is logged in `evidence/sources/SOURCES.md`.

## 2. Register results (final)

| Framework | Anchors | Verified | Absence-verified | Excluded / other |
|---|---:|---:|---:|---:|
| NIST | 20 | 20 | — | — |
| EU | 19 | 18 | 1 | — |
| UK AISI | 12 | 12 | — | — |
| India | 17 | 14 | 3 | — |
| China | 17 | 17 | — | — |
| UNESCO | 14 | 7 | 7 | — |
| OECD | 12 | 9 | 3 | — |
| **Total** | **111** | **97** | **14** | **0** |

No anchor remains `PARTIAL`, `NOT-FOUND`, `SUMMARY-ONLY`, or Tier-2-only.

## 3. Score admissibility gate

- **84 of 84 cells** are clause-admissible.
- **0 cells fail** the gate. Every scored cell has at least one `VERIFIED` anchor or a documented `ABSENCE-VERIFIED` check.
- The Horizon-1 totals are stable and may be cited externally, subject to the residual limits in §7.

## 4. Repairs applied

1. **India — sutra citations.** "Sutra 2 / Sutra 7" replaced with the named principles (People First; Safety, Resilience & Sustainability) and page 3 of the archived PDF.
2. **India — section locators.** §2.1, §2.4, §2.6 and Part 4 now carry page numbers (pp. 16, 27, 36, 44) and the **(s)** marker.
3. **India — missing sandbox provision.** Verification located "Pilot regulatory sandboxes in high-risk domains" (p. 41). Dimension 11 moved from ❌ (0) to 🟠 (1); India's total moved 14 → 15.
4. **NIST — section references.** "§2.9" removed where a control ID already existed (MG-2.4-001, MS-2.7-007); "§1.1" retained with **(s)** and page 7, where the voluntary nature is stated.
5. **UK — dimension 12.** The design note "non-binding lab commitments" replaced with Commitments I–VIII (verified in the text).
6. **OECD — §2.3(a), the definition, and the absences.** The policy recommendation and the 2024 definition are verified in the full PDF. Dimensions 5, 11 and 12 are now documented negative checks (multi-agent/coordination = 0 hits; sandbox/evaluation environment = 0; enforce/sanction = 0).
7. **UNESCO — full-text upgrade.** The Recommendation PDF confirms Policy Areas 1–11 and the named principles. Dimensions 3, 5, 6, 7, 8, 11 and 12 are documented negative checks (telemetry = 0, incident = 0, multi-agent/swarm/coordination = 0, sandbox hits concern policy experimentation rather than system containment).
8. **EU — multi-agent absence.** Documented negative check: `multi-agent`, `agent-to-agent`, `agent to agent`, `swarm` = 0 hits; the 16 `coordinat` and 6 `collective` hits all concern institutional coordination or collective redress. Nearest provisions recorded: Arts. 12, 14, 15, 72.
9. **China — TC260 correction.** Four cells that rested wholly or partly on recommended TC260 standards were downgraded: dimension 3 (containment) 🟠, dimensions 4, 9, 10 🟡. China's technical total moved 41 → 32 and its rank from 1st to 2nd. The article-anchored fours (dims 2, 6, 7, 8, 12) remain.
10. **ISO/IEC 42001 — exclusion.** Removed from the matrix, scorecard, graphs and report; residual references purged; ranks renumbered.
11. **Convention.** Section citations carry **(s)**; the register records locator type; page numbers refer to the archived PDF.

## 5. Final Horizon-1 scorecard

| Rank | Framework | Score /48 | % | Distribution |
|:---:|---|:---:|:---:|:---:|
| 1 | EU AI Act | 34 | 70.8% | 7 / 2 / 2 / 1 |
| 2 | China CAC | 32 | 66.7% | 5 / 5 / 2 / 0 |
| 3 | UK AISI | 23 | 47.9% | 0 / 11 / 1 / 0 |
| 4 | NIST AI RMF | 22 | 45.8% | 0 / 10 / 2 / 0 |
| 5 | India MeitY | 15 | 31.3% | 0 / 6 / 3 / 3 |
| 6 | OECD | 14 | 29.2% | 0 / 5 / 4 / 3 |
| 7 | UNESCO | 6 | 12.5% | 0 / 1 / 4 / 7 |

Normative horizon (max 16): UNESCO 16, EU 16, OECD 16, India 16, NIST 15, China 15, UK AISI 9.

## 6. What can now be defended

- 97 clause-level anchors and 14 documented negative checks, each with a quote or a search record.
- Complete, hashed full texts for all seven scored instruments.
- Every score recomputed from admissible cells; the graphs regenerated from the same data.
- A documented reason for excluding ISO/IEC 42001 that a reviewer can check.

## 7. Residual limits

1. **TC260 standards** — not archived; China's downgraded cells remain conservative until the standards are obtained.
2. **Incident #1** — event specifics (dates, agent counts, model names) still require verification against the METR post-mortem and public disclosures.
3. **Incident #4 and #5 figures** — CVE patch details and AP clinical figures require primary-source confirmation.
4. **Page spot-checks** — verify extracted page locators against page images before external citation.
5. **ISO/IEC 42001** — remains excluded unless a licensed copy with an evidence trail is obtained.

## 8. Publication rule

No external citation of a score unless its cell passes the gate; no clause-level claim without a register row; no score for an excluded instrument. The report, the posts, and the graphs follow the same rule.
