# Evidence sources — provenance record

All sources below were archived on **1 December 2026**. Hashes for every file are in `SHA256SUMS.txt`; any change to a source file invalidates the hash and must be logged here.

| Framework | Document | Retrieval route | Local file | Status |
|---|---|---|---|---|
| EU | Regulation (EU) 2024/1689 (AI Act), OJ L, 12.7.2024 | EU Publications Office Cellar (`publications.europa.eu/resource/celex/32024R1689`, XHTML). EUR-Lex itself is behind an AWS WAF JavaScript challenge that blocks automated retrieval. | `CELEX_32024R1689_cellar.html` (1.26 MB; 586K chars extracted) | **Full text** |
| NIST | AI Risk Management Framework 1.0 (NIST AI 100-1) | Downloaded from NIST; original project copy | `F1a_NIST_AI_RMF_100-1.pdf` | **Full text** |
| NIST | Generative AI Profile (NIST AI 600-1) | Downloaded from NIST; original project copy | `F1b_NIST_AI_600-1_GenAI_Profile.pdf` | **Full text** |
| UK | Frontier AI Safety Commitments (AI Seoul Summit 2024) | gov.uk; original project copy | `F6_UK_AISI_Frontier_AI_Safety_Commitments_2024.md` | **Full text** |
| India | AI Governance Guidelines (MeitY, 2025) | meity.gov.in PDF; original project copy | `F7_India_MeitY_AI_Governance_Guidelines_2025.pdf` | **Full text** |
| China | Interim Measures for Generative AI Services (CAC, 2023) | Official translation; original project copy | `F8_China_CAC_GenAI_Interim_Measures_2023.md` | **Full text** |
| OECD | Recommendation of the Council on AI (OECD/LEGAL/0449, 2019; rev. 2024) | Author-supplied full PDF (679 KB), archived after the automated endpoints returned zero bytes. | `OECD_AI_Principles_2024.pdf` (679 KB; 33K chars extracted) | **Full text** — 2024 definition, principles 1.1–1.5, §2.3(a) verified |
| UNESCO | Recommendation on the Ethics of AI (2021) | Author-supplied full PDF (1.07 MB), archived after the unesdoc endpoint returned HTTP 403. | `UNESCO_Recommendation_2021.pdf` (1.07 MB; 103K chars extracted) | **Full text** — Policy Areas 1–11 and the principles verified |
| ISO/IEC | ISO/IEC 42001:2023 | Not retrieved. Paid standard; no lawful public copy. | `F4_ISO_IEC_42001_2023_SOURCE_NOTE.md` (structure only) | **Excluded from scoring** |

## Retrieval history

- **EUR-Lex** (`eur-lex.europa.eu`): AWS WAF challenge page returned for all endpoints (PDF, HTML, ELI). Resolved by using the Publications Office Cellar XHTML.
- **UNESCO unesdoc**: HTTP 403 on the automated PDF endpoint; archived copies are application shells. Resolved by the author supplying the full PDF on 1 Dec 2026.
- **OECD legalinstruments.oecd.org**: PDF endpoint returns 0 bytes; the HTML page was archived via Internet Archive as an interim working copy. Resolved by the author supplying the full PDF on 1 Dec 2026. The HTML extract remains on disk as a historical copy and is not used for verification.

## Licence and redistribution notes

- NIST, EU, UK, India, China, OECD and UNESCO documents are public/government publications; retain publisher attribution.
- ISO/IEC 42001 is copyrighted and sold; no copy is archived, and none may be redistributed. This is why the instrument is excluded from scoring.

## Manual retrieval

None outstanding for the scored set. ISO/IEC 42001 remains excluded unless a licensed copy with an evidence trail is obtained.
