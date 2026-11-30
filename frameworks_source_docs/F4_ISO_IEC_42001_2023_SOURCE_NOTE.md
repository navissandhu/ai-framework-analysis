# ISO/IEC 42001:2023 — Source Note (No Official Text Archived)

**Status**: ⚠️ **No primary text available.** ISO/IEC 42001 is a paid standard; the full text is behind the ISO store paywall and cannot be lawfully downloaded or redistributed into this folder. Unlike NIST, EU, UNESCO, OECD, UK AISI and CAC, there is no free official equivalent.

**Retrieval attempts (25 Oct 2026)**
- `iso.org` standard page — publicly shows title, abstract, foreword and the clause/Annex A *table of contents* only
- ISO Online Browsing Platform — shows headings, not control statements
- No public-domain copy exists; national adoptions (e.g. BS EN, DS/ISO) are likewise licensed

**Consequence for this project**: every ISO/IEC 42001 citation in `incident1/`, `incident-3-analysis.md` and `incident-4-analysis.md` is **provisional**. Control *numbers* have been inconsistent across the project's own files (for example `A.8.2`/`A.8.3`/`A.8.4` are used for data controls in `incident-3-analysis.md`, whereas ISO/IEC 42001 places Data for AI systems under **A.7** and uses **A.8** for information for interested parties). Treat ISO citations as area-level until the licensed text is available.

---

## Verified structure (public table of contents)

### Main body
- **Clause 4** Context of the organisation
- **Clause 5** Leadership (5.1 Leadership and commitment, 5.2 AI policy, 5.3 Roles, responsibilities and authorities)
- **Clause 6** Planning (6.1 Actions to address risks and opportunities — incl. 6.1.2 AI risk assessment; 6.2 AI objectives)
- **Clause 7** Support
- **Clause 8** Operation (8.1 Operational planning and control, 8.2? AI risk assessment, 8.3 AI risk treatment, 8.4 AI system impact assessment)
- **Clause 9** Performance evaluation (9.1 Monitoring, measurement, analysis and evaluation; 9.2 Internal audit; 9.3 Management review)
- **Clause 10** Improvement (10.1 Continual improvement; 10.2 Nonconformity and corrective action)

### Annex A — control areas
| Area | Subject |
|---|---|
| A.2 | Policies related to AI |
| A.3 | Internal organisation |
| A.4 | Resources for AI systems |
| A.5 | Assessing impacts of AI systems |
| A.6 | AI system life cycle |
| A.7 | **Data for AI systems** |
| A.8 | Information for interested parties |
| A.9 | Use of AI systems |
| A.10 | Third-party and customer relationships |

Annex B provides implementation guidance; Annex C lists potential AI-related organisational objectives and risk sources; Annex D cross-maps to other standards.

---

## Mapping used in `incident-4-analysis.md` (area-level, provisional)

| Incident #4 concern | ISO/IEC 42001 area used |
|---|---|
| Secure configuration and operational control of a deployed platform | A.6 (life cycle), A.9 (use) |
| Design verification and testing before release | A.6, Clause 8.1 |
| Vulnerability/incident response and corrective action | Clause 10.2, A.6 (operation/incident) |
| Supplier and open-source component risk | A.10 |
| Monitoring and logging at runtime | Clause 9.1, A.6 |
| External disclosure to interested parties | A.8 |

**Recommendation**: before publication, obtain a licensed copy or replace ISO/IEC 42001 with a freely available management-system proxy (e.g. NIST AI RMF + ISO/IEC 27001-style controls) so that every citation can be verified.

**Scoring treatment (settled 25 Oct 2026)**: certification counts as enforceable under the Horizon 1 rubric — a certified organisation must evidence the control to keep the certificate and its enterprise contracts. ISO therefore scores **4** where a certifiable control directly addresses a dimension, not 2. This restores ISO to **30/48** in `revised-rubric-comparison.md` and gives it **33/48** in `incident-4-analysis.md` (joint first).
