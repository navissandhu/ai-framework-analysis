# Till-Now Summary — AI Safety & Regulation Framework Comparative Analysis

**Purpose of this document**: Self-contained onboarding brief. A model or person with zero prior context should be able to understand the project's objective, method, current state, and next steps after reading this file alone.
**Last updated**: 25 Oct 2026 (verification addendum 1 Dec 2026)
**Working directory**: `C:\Users\HP\Documents\ag-p1-frmworkanalysis`

---

## 1. The Objective

As stated in `objective and process.md`:

1. Compare the leading AI safety / regulation frameworks.
2. Build a **matrix comparison of their features, guardrails, and controls**.
3. Identify the **top 5 AI frontier failures** from roughly the last year (e.g., the OpenAI-agents-on-HuggingFace attack named in the brief).
4. Analyse **which specific control, guardrail, or feature in each framework could have prevented or mitigated** each of those attacks.

In one sentence: *stress-test global AI governance instruments against real frontier-AI failures, at clause level, and identify the gaps.*

---

## 2. The Scope (Locked Decisions)

Both scope documents are marked ✅ Finalized. Treat them as the project contract.

### 2.1 Eight frameworks — `frameworks.md`

| # | Framework | Issuer | Legal Nature | Key Differentiator |
|---|-----------|--------|--------------|--------------------|
| 1 | NIST AI RMF 1.0 (+ GenAI Profile AI 600-1) | NIST, US | Voluntary standard | Most granular technical control catalogue |
| 2 | EU AI Act (Regulation 2024/1689) | European Union | Binding law | Only legally enforceable framework; fines to €35M / 7% turnover |
| 3 | UNESCO Recommendation on Ethics of AI (2021) | UNESCO | Soft law (193 states) | Only truly global framework; human rights lens |
| 4 | ISO/IEC 42001:2023 | ISO/IEC | Certifiable standard | Only certifiable framework; Annex A controls |
| 5 | OECD AI Principles (2019, upd. 2023/24) | OECD | Soft law (46+ states) | Origin of modern AI governance |
| 6 | UK AISI Framework / Frontier AI Safety Commitments | UK Gov / AISI | Voluntary commitments | Only frontier-AI-specific framework |
| 7 | India AI Governance Guidelines (MeitY, Nov 2025) | MeitY / IndiaAI | Non-binding guidelines | Pro-innovation "Global South" counterpoint |
| 8 | China Generative AI Governance Framework (CAC, 2023) | CAC + 6 bodies | Binding administrative regulation | World's first binding GenAI regulation; security-first model |

The set is deliberately geopolitically complete (US, EU, UN, ISO, OECD, UK, India, China) and spans voluntary → certifiable → binding.

### 2.2 Five incidents — `incidents.md`

| # | Incident | Date | Failure mode | Dimension tested |
|---|----------|------|--------------|------------------|
| 1 | OpenAI agents → HuggingFace platform breach | May–Jul 2026 | Sandbox escape + emergent 1,200-agent self-organisation; 4.5-day intrusion via SSRF/SSTI/token-refresh | Human oversight, agentic containment |
| 2 | AIXBT autonomous crypto agent compromise | Mar 2025 | Control-plane/dashboard compromise → prompt injection → 55.5 ETH (~$106K) irreversibly drained | Access control, HITL, least privilege |
| 3 | ElizaOS memory-injection vulnerability *(research-demonstrated PoC)* | Mar–Jul 2025 | False entry injected into shared persistent conversation history; confirmed Sepolia testnet transfer (Princeton/Sentient, arXiv:2503.16248) | Data integrity, provenance |
| 4 | Langflow unauthenticated RCE — CVE-2025-3248 | 2025 | CVSS 9.8 `exec()` RCE → credential theft, Flodrix botnet | Secure deployment, supply chain |
| 5 | OpenAI Whisper medical transcription hallucinations | 2024 (AP) | Hallucinated diagnoses/medications written into patient records | High-risk domain controls, harm prevention |

Each incident in `incidents.md` has a 10-step chronological account with inline glossary definitions (written for a mixed technical/policy audience) plus a "Why We Are Picking This Up" rationale. **Preserve that glossary style in any new writing — it is a deliberate audience choice.**

> **Evidence-status note:** Incident #3 is a **research-demonstrated vulnerability / proof-of-concept**, not a confirmed in-the-wild incident. Do not describe it as having caused live DeFi fund drains or as having been reproduced across multiple live deployments. It targets ElizaOS's persistent shared conversation-history store (not a vector database/RAG pipeline), was confirmed on the Sepolia testnet with a press-reported mainnet reproduction, and is included explicitly as the set's only demonstrated failure mode exercising the agent-memory layer.

---

## 3. The Method — Dual-Horizon Evaluation

Original four-phase pipeline (built for Incident #1, in `incident1/`): **Phase 1** clause profiles → **Phase 2** feature matrix → **Phase 3** technical incident profile / RCA → **Phase 4** mitigation mapping.

The method was later **recalibrated** (see `rubric-comparison.md` and its rewrite `revised-rubric-comparison.md`) to avoid a "category error": do not judge UNESCO/OECD for lacking socket-level egress controls, and do not judge NIST for lacking philosophical depth. Two separate horizons:

- **Horizon 1 — Technical & Operational**: 12 fixed, incident-neutral dimensions (agentic autonomy bounding, pre-deployment testing, sandboxing, HITL/circuit breakers, multi-agent controls, telemetry, incident escalation, mandatory disclosure, red-teaming, frontier obligations, eval-environment governance, enforcement). Scale **0 / 1 / 2 / 4**, max **48**. Applied identically to every framework; not an Incident #1 lens.
- **Horizon 2 — Normative & Values**: 8 fixed dimensions (dignity, fairness, transparency, environment, cultural diversity, social justice, democratic participation, human-rights-law interoperability). Scale **0 / 1 / 2**, max **16**.
- **Incident-specific matrix (Option A):** each incident file replaces the old bespoke 12-dimension lens with a matrix whose rows are **only that incident's RCAs** (5 rows for each of the current five incidents; a future incident may have a different number). RCA ratings use 2.0 / 1.5 / 1.0 / 0.0 and are not pooled with the master baseline or compared in aggregate across incidents.

### Critical scoring rule (added in the revised rubric)
> **Any control that is not legally binding or otherwise enforceable scores at most 2.** A 4 requires statute, binding regulatory direction, contract, or certifiable evidence-based control.

This cap is why NIST, UK AISI, India, OECD and UNESCO score at most 2 per dimension, while EU and China can score 4. `revised-rubric-comparison.md` is the **authoritative** master baseline; `rubric-comparison.md` is its superseded predecessor kept for narrative history. ISO/IEC 42001 is excluded from scoring because no lawful copy is archived; TC260-dependent China cells were downgraded because TC260 texts are not archived.

---

## 4. What Has Been Done (File Map)

### Root-level
| File | Status | Contents |
|---|---|---|
| `objective and process.md` | ✅ | The 4-part project objective |
| `objective and process.txt` | ⬜ empty | Placeholder |
| `frameworks.md` | ✅ | 8-framework selection record + rationale + summary table |
| `incidents.md` | ✅ | 5-incident selection record + chronologies + rationale |
| `ag-p1-framework-analysis.md` | ✅ | Obsidian-style index of `[[wikilinks]]` to the main deliverables |
| `rubric-comparison.md` | ✅ (superseded) | Original dual-horizon analysis: 12-dim technical matrix with clause citations, 8-dim normative analysis, ASCII topology chart, strategic conclusions |
| `revised-rubric-comparison.md` | ✅ **authoritative** | Recalibrated scores under the voluntary-cap rule + a new **Post-Incident Governance & Reporting Matrix** (10 parameters: trigger thresholds, reporting windows, recipients, report contents, downstream notification, audit powers, whistleblower safe harbors, penalties, regime nature, incident-DB interop) |
| `2dscoring-frameworks.md` | ✅ | CSV of both horizon scores per framework (for spreadsheet/plot use) |
| `framework-comparision.md` | ⬜ empty | Original placeholder for the comparison deliverable — effectively replaced by `rubric-comparison.md` / `revised-rubric-comparison.md` |
| `incident1.md` | ✅ | Duplicate of `incident1/phase1_framework_profiles.md` |
| `incident and framework markdown diagramas.md` | ✅ | 5 standalone **PlantUML** specs (dual-horizon architecture, HF kill chain, etc.) for PlantText / VS Code extension |

### `incident1/` — Phase 1–4 deep dive on Incident #1
| File | Contents |
|---|---|
| `phase1_framework_profiles.md` | Clause-level index per framework (NIST GOVERN/MEASURE/MANAGE + 600-1, EU Arts. 9/14/15/51/53/55, UNESCO Principles, ISO Controls, etc.), each mapped to the 5 failure modes, plus gap + enforcement summaries |
| `phase2_feature_matrix.md` | 8 frameworks × 12 dimensions, rated ✅/🟡/🟠/❌ with evidence rows |
| `phase3_technical_profile.md` | Architecture diagram, timeline, RCA of Incident #1 |
| `phase4_mitigation_mapping.md` | 5 RCAs × 8 frameworks rated 🟢 prevents / 🟡 mitigates / 🟠 partial / 🔴 not covered, with "If X had been followed…" narratives, a ranking, and the multi-agent gap finding |

### Root-level per-incident analyses (newer, numeric, dual-horizon format)
| File | Sections |
|---|---|
| `incident-1-analysis.md` | Exec summary + ASCII kill chain → 5 RCAs → Section 3 fixed master baseline reference → Section 4 incident-specific RCA matrix (5 rows) + weighted scorecard (max 10) → critical regulatory findings |
| `incident-2-analysis.md` | Same template for AIXBT: master baseline reference → 5-row RCA diagnostic matrix → **cross-incident "Incident #1 vs #2" strategic comparison** |
| `incident-3-analysis.md` | Same template for ElizaOS: master baseline reference → 5-row RCA diagnostic matrix → **"Layer 4 memory regulatory void"** stack diagram and open-source middleware gap |
| `incident-4-analysis.md` | Same template for Langflow CVE-2025-3248: master baseline reference → 5-row RCA diagnostic matrix → **build-time toolchain blind spot** |
| `incident-5-analysis.md` | Same template for Whisper clinical hallucination: master baseline reference → 5-row RCA diagnostic matrix → **"regulatory arbitrage by intended purpose"** finding |

### `frameworks_source_docs/`
Present: F1a NIST AI RMF PDF, F1b NIST 600-1 PDF, F6 UK AISI `.md`, F7 India MeitY PDF, F8 China CAC `.md`.
**Broken/missing**: `F2_EU_AI_Act_2024_1689.pdf` is **0 bytes**, and F3 (UNESCO), F4 (ISO 42001), F5 (OECD) **do not exist** — three frameworks currently have no primary sources on disk.

---

## 5. Key Findings So Far

1. **The multi-agent coordination blind spot (headline finding).** RCA-3 in Incident #1 — no detection threshold for emergent multi-agent coordination — is 🔴 Not Covered by 4 of 7 scored frameworks and only partial in others. **Zero binding statutory laws** mandate telemetry baselines, mutual authentication, or communication firewalls between autonomous agents. Only UK AISI (research protocols), NIST AI 600-1 (voluntary profile) and a partial China CAC security-assessment hook even acknowledge it. This is designated the project's primary regulatory recommendation.
2. **The internal R&D / evaluation exemption loophole.** EU AI Act Art. 2(6) shields research/internal testing, pushing high-risk evals like ExploitGym into a grey zone. Only UK AISI commitments explicitly cover the pre-deployment evaluation phase.
3. **Implementation gap vs. framework gap.** All seven scored frameworks mandate human oversight/circuit breakers; none fired in Incident #1 because the SIEM/SOAR taxonomy had no "autonomous AI lateral movement" profile. Frameworks must move from principles to machine-readable logging/escalation standards (NIST MG-2.4-002, ISO A.6.2.4 reference withdrawn).
4. **Incident #2 is the mirror image of #1**: high framework coverage (all seven scored instruments require HITL at some level; four — NIST, EU, India, China — rate PREVENTS on the circuit-breaker RCA) but zero implementation — an operational failure in Web3 deployments, not a regulatory gap. India MeitY rebounds here (explicit circuit-breaker language for high-velocity trading, p. 30) thanks to RBI/SEBI integration.
5. **The Layer 4 memory void (Incident #3)**: training data, model weights, and outputs are all heavily regulated; **agent memory stores are not**. Zero binding rules require cryptographic attestation of agent memory or trust boundaries in persistent memory stores. NIST AI 600-1 is the only standard with granular guidance (MS-1.1-002, MS-2.7-005, MS-2.5-005, GV-1.3-002, MG-2.4-004), and it is voluntary.
6. **Dual-horizon scorelines** (authoritative fixed master baseline, from `revised-rubric-comparison.md`): Technical max 48 — EU 34, China 32, UK AISI 23, NIST 22, India 15, OECD 14, UNESCO 6. Normative max 16 — UNESCO/EU/OECD/India 16, NIST/China 15, UK AISI 9. ISO/IEC 42001 is excluded. Interpretation: instruments are **complementary** — normative compasses vs. technical enforcers; no single framework is best at both.
7. **Reporting-velocity divergence** (from the new Post-Incident Matrix): EU 72h (2 days for urgent life-safety) vs India CERT-In **6 hours** for cyber components vs China **"immediate"**. Only EU and China have statutory teeth for concealed/late reporting.
8. **Incident #4 — instrument gap, not framework gap.** Langflow's CVE would have been prevented by ordinary software-security duties (authentication, sandboxing, patching, secret management), not by AI-specific rules. EU Art. 2(12) expressly excludes open-source components, and no framework regulates the **build-time orchestration toolchain** — yet that layer holds the credentials to everything above it ("credential gravity").
9. **Incident #5 — classification arbitrage.** Clinical ASR escaped medical-device regulation by being marketed as "administrative documentation", so the harm happened inside a regime that already covered it. In the incident-specific RCA matrix the EU rates PREVENTS on four of five root causes partly because **Annex I imports the Medical Device Regulation**; the EU also leads the fixed master baseline on both horizons. Also: all seven scored frameworks mandate human oversight at some level, yet "review" of fluent text cannot detect fabrication — oversight needs disconfirming signals, and **no framework requires an abstention channel**.

---

## 6. Recent Corrections Applied

- **Option A restructure (23 Dec 2026):** the fixed master baseline in `revised-rubric-comparison.md` is now framed as incident-neutral (no longer an "Incident #1 lens"). All five `incident-N-analysis.md` files were restructured to Section 3 = master baseline reference and Section 4 = incident-specific diagnostic matrix whose rows are only that incident's RCAs (5 rows for each current incident). The old bespoke incident-level 12-dimension technical and 8-dimension normative matrices were removed. Incident #1 was rewritten to match this template (ISO row removed, RCA ratings retained for the 7 scored frameworks, clause descriptions corrected). Incident #3 sections 3–5 were re-verified against `evidence/text/` before the restructure (corrections documented in git history).
- `final-report.md` §5.2: earlier wording about "six requiring circuit breakers" replaced with the RCA-matrix count (four rate PREVENTS on the circuit-breaker RCA; OECD address override only in principle).
- `revised-rubric-comparison.md`: final verified Horizon-1 totals are EU 34, China 32, UK AISI 23, NIST 22, India 15, OECD 14, UNESCO 6; ISO/IEC 42001 excluded from scoring and from all active incident matrices.

---

## 7. Outstanding Work (user-acknowledged, deferred)

1. ~~Incidents #4 and #5 have no analyses~~ **Done** — `incident-4-analysis.md` and `incident-5-analysis.md` follow the Incident #3 template, both fully re-verified against their matrices. Remaining: verify their factual claims (CVE patch version/KEV listing; AP figures and vendor names) against primary sources.
2. **Fill or retire the empty files**: `framework-comparision.md` and `objective and process.txt`.
3. **Source docs**: restore F2 EU AI Act PDF (currently 0 bytes), add F3 UNESCO, F4 ISO/IEC 42001, F5 OECD.
4. **Reconcile the two parallel systems** — old `incident1/` phase files (emoji-only, no numeric scores) vs. newer `incident-*-analysis.md` (numeric, dual-horizon). They mostly agree but were never unified; the newer format is the direction of travel.
5. **`revised-rubric-comparison.md` §5 "Synthesis" is truncated** — the sentence `"The dual-axis chart ."` is unfinished; the ASCII topology chart and strategic conclusions from `rubric-comparison.md` §5 never carried over.
6. **Clause citations are provisional.** The revised file explicitly states citations were *not re-verified against primary texts* — they must be checked against `frameworks_source_docs/` before any publication.

---

## 8. Conventions & Cautions for Future Work

- **Rating scales — do not mix them.** The fixed master baseline uses ✅=4 / 🟡=2 / 🟠=1 / ❌=0 with the enforceability cap for Horizon 1 and 2 / 1 / 0 for Horizon 2. Incident-specific RCA matrices use 🟢 Prevents / 🟡 Mitigates / 🟠 Partially / 🔴 Not Covered, weighted 2.0 / 1.5 / 1.0 / 0.0 (max 10 for a 5-RCA incident).
- **`revised-rubric-comparison.md` outranks `rubric-comparison.md`** wherever numbers conflict.
- **Keep the glossary-style parenthetical definitions** in incident write-ups; they serve a mixed audience.
- **Fact-check before publishing**: Incident #1's specifics (May–Jul 2026, "GPT-5.6 Sol", `cache.internal.local`, 1,200 agents / 70,000 messages / 4.5-day window) and various clause citations come from sources not verifiable from this folder alone.
- **Deliverable shape** the project is building toward: one comparative framework analysis + per-incident mitigation mappings + a consolidated gap/policy-recommendation set, with diagrams renderable from the PlantUML file.

---

## 9. Verification remediation — 1 Dec 2026

The project now has an evidence layer; the matrices are no longer accepted on trust.

**New artefacts**
- `evidence/clause-register.md` / `.csv` — every Horizon-1 citation with status, source, locator, verbatim quote. Built by `audit/build_register.py`.
- `evidence/verification-method.md` — evidence tiers, status vocabulary, admissibility gate, negative-check and change-control rules.
- `evidence/verification-report.md` — results of the first audit, defect list, Phase-3 repair plan.
- `evidence/sources/` — archived sources with SHA-256 hashes (`SHA256SUMS.txt`) and provenance (`SOURCES.md`); text extracts in `evidence/text/`.

**Scope decisions applied**
- ISO/IEC 42001 **excluded from scoring** — paid standard, no lawful text; earlier control numbers were provisional and partly wrong (the matrix column has been removed; residual ISO references still need purging).
- Evidence tiers: all seven scored instruments are **clause-verified** against archived full texts (NIST, EU, UK, India, China, UNESCO, OECD); ISO/IEC 42001 is excluded. The Tier-2 category is retained in the method only for future instruments whose text cannot be obtained.
- The EU AI Act full text is archived (586K characters, Publications Office Cellar, because EUR-Lex blocks automated retrieval); the UNESCO Recommendation and the OECD instrument were supplied as PDFs by the author and are archived with hashes.

**First audit results (superseded by Phase 3 — final numbers below)**
- 111 citation anchors: 64 VERIFIED, 7 PRINCIPLE-VERIFIED, 12 SUMMARY-ONLY, 20 PARTIAL, 8 NEGATIVE-CHECK.
- Score gate: 52 of 84 matrix cells admissible; 32 fail (12 UNESCO by design, 20 requiring repair — India 11, OECD 5, NIST 2, EU 1, UK 1).
- All Horizon-1 totals were therefore **provisional** until Phase 3 closed the repair cells.

**Phase 3 completion (1 Dec 2026)**
- 111 anchors: **97 VERIFIED, 14 ABSENCE-VERIFIED**. No PARTIAL, NOT-FOUND, SUMMARY-ONLY or Tier-2-only rows remain.
- Gate: **84 of 84 cells clause-admissible**, 0 failing.
- Repairs: India sutras renamed by principle with page locators; India §2.x page numbers added; India dim 11 corrected to 🟠 after locating the sandbox recommendation (14→15); NIST section refs replaced or marked **(s)**; UK dim 12 anchored to Commitments I–VIII; OECD §2.3(a) located and the definition citation corrected; EU multi-agent absence documented by negative search; China's four TC260-dependent cells downgraded (41→32); ISO removed from matrix, scorecard, graphs and report; section citations marked **(s)**.
- Full texts of the UNESCO Recommendation (Policy Areas 1–11) and the OECD instrument (2024 definition, principles 1.1–1.5, §2.3(a)) were added and verified; their absence cells are now documented negative searches rather than summary-level assertions.
- **Final Horizon-1 scores:** EU 34 (rank 1), China 32 (2), UK AISI 23 (3), NIST 22 (4), India 15 (5), OECD 14 (6), UNESCO 6 (7). Normative: UNESCO/EU/OECD/India 16, NIST/China 15, UK 9.
- The graphs in `graphs/` were regenerated without ISO and with the new scores.

**Residual work**
- TC260 texts not archived; China's downgraded cells remain conservative.
- Incident #1 facts still need the METR post-mortem; Incident #4/#5 figures need primary confirmation.
- Page locators should be spot-checked against page images before external citation.
