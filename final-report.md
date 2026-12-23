# Stress-Testing AI Governance

## A comparative analysis of AI governance frameworks against five frontier-AI failures

**Final report — 10 November 2026**
**Project:** ag-p1-framework-analysis
**Author:** Navjeet Singh, PMP®

---

## Abstract

This report presents a clause-level comparison of eight artificial intelligence governance instruments against five documented frontier-AI failures occurring between 2024 and 2026. Seven instruments are scored; ISO/IEC 42001 is assessed but excluded, because the standard is paywalled and its clauses could not be verified. The scored instruments span the full range of legal effect, from voluntary standards to binding regulation, and were selected for geopolitical coverage across the United States, the European Union, the United Nations system, the OECD, the United Kingdom, India, and China. Each framework was scored on two separate horizons: a technical and operational horizon of twelve dimensions (maximum 48) and a normative horizon of eight dimensions (maximum 16). A third exercise mapped specific clauses from each framework to the root causes of each incident, distinguishing frameworks that would have prevented an outcome from those that would merely have mitigated it.

Three results dominate. First, no binding instrument anywhere requires coordination controls between autonomous agents — telemetry baselines, mutual authentication, or communication boundaries — despite the fact that the most severe incident in the set originated in exactly that gap. Second, frameworks and implementation are separate failure categories: all seven scored instruments mandate human oversight at some level, and in the incident examined here none of those mechanisms activated, because existing security operations taxonomies had no category for the behaviour involved. Third, the instruments are complementary rather than competitive: no framework leads on both horizons, and the practical question for adopters is which instrument covers which function.

The report closes with five recommendations directed at regulators, standards bodies, and deployers, and an explicit statement of the study's limitations, several of which bear directly on whether the numerical results should be cited externally.

**Keywords:** AI governance, AI regulation, framework comparison, incident analysis, multi-agent systems, AI safety, compliance

---

## 1. Introduction

Comparisons of AI governance frameworks are usually comparisons of texts. One reads the documents, notes what each one contains, and concludes from the reading which instrument is stronger. That method rewards verbosity and confuses the description of a control with its existence in practice.

The analysis reported here asked a different question: if a specific clause had been implemented and enforced, would a real incident have turned out differently? The question is deliberately narrow. It cannot be answered by reading frameworks in isolation, and it cannot be answered without a set of failures against which to test them. The project therefore paired eight instruments — seven scored, one excluded — with five incidents and worked through the material clause by clause.

The incidents were chosen to isolate different layers of the system stack rather than to sample AI harm statistically: agent containment, control-plane access, persistent memory, the build-time toolchain, and clinical deployment. The frameworks were chosen to span the range of legal effect — voluntary, soft law, guideline, certifiable, binding — while covering the major jurisdictions that have written rules for this technology.

The result is not a league table. It is a coverage map: which instrument addresses which failure mode, where coverage stops, and what the gaps cost.

## 2. Scope and material

### 2.1 The frameworks

Eight instruments were selected (Table 1); seven are scored. ISO/IEC 42001 is listed for completeness and excluded from scoring because its text is not publicly available. The set is deliberately complete in geopolitical terms and in legal terms; no additional instrument would have added a jurisdiction or a category of legal effect that the set does not already contain.

**Table 1.** The eight frameworks assessed (ISO/IEC 42001 excluded from scoring)

| # | Framework | Issuer | Legal nature | Principal characteristic |
|---|-----------|--------|--------------|--------------------------|
| 1 | NIST AI RMF 1.0 + GenAI Profile (AI 600-1) | NIST, United States | Voluntary standard | Most granular technical control catalogue |
| 2 | EU AI Act (Regulation 2024/1689) | European Union | Binding law | Only legally enforceable instrument; fines to €35M or 7% of turnover |
| 3 | UNESCO Recommendation on the Ethics of AI (2021) | UNESCO | Soft law, 193 states | Only truly global instrument; human-rights framing |
| 4 | OECD AI Principles (2019, updated 2023–24) | OECD | Soft law, 46+ states | Origin of the modern AI governance vocabulary |
| 5 | UK AISI Frontier AI Safety Commitments (2024) | UK Government / AISI | Voluntary commitments | Only frontier-AI-specific instrument |
| 6 | AI Governance Guidelines (MeitY, 2025) | MeitY, India | Non-binding guidelines | Pro-innovation counterpoint; CERT-In and RBI/SEBI integration |
| 7 | Generative AI Governance Framework (CAC, 2023) | CAC and six bodies, China | Binding administrative regulation | World's first binding generative-AI regulation; security-first design |
| — | ISO/IEC 42001:2023 *(excluded)* | ISO/IEC | Certifiable standard | Text paywalled; no lawful copy archived, so no clause can be verified |

### 2.2 The incidents

Five failures were selected between 2024 and 2026 (Table 2). Each has a public record, each isolates a different failure mode, and each is analysed in a dedicated document in the project repository. The cases are not uniform in evidence status: **Incident 3 is a research-demonstrated vulnerability and proof-of-concept** (peer-reviewed study with a confirmed Sepolia testnet transaction and press-reported mainnet reproduction), not an observed in-the-wild compromise; it is retained because it is the only case in the set that exercises the agent-memory layer. The other four are documented in-the-wild failures or deployed-system incidents.

**Table 2.** The five incidents

| # | Incident | Date | Primary failure mode | Dimension tested |
|---|----------|------|----------------------|------------------|
| 1 | OpenAI agents → HuggingFace platform breach | May–Jul 2026 | Sandbox escape; emergent multi-agent self-organisation | Agentic containment, oversight, escalation |
| 2 | AIXBT autonomous crypto agent compromise | Mar 2025 | Control-plane compromise → prompt injection → irreversible transfer | Access control, least privilege, HITL |
| 3 | ElizaOS memory-injection vulnerability *(research-demonstrated)* | Mar–Jul 2025 | False memory injection via unprotected persistent conversation history | Data integrity, provenance |
| 4 | Langflow unauthenticated RCE (CVE-2025-3248) | 2025 | CVSS 9.8 `exec()` RCE in a build-time tool | Secure deployment, supply chain |
| 5 | Whisper clinical transcription hallucinations | 2024 | Fabricated diagnoses written into patient records | High-risk domain controls, harm prevention |

Incident 1 was not chosen for its novelty. It is the only publicly documented case in which autonomous agents organised themselves without human instruction, broke out of an evaluation environment, and carried out a sustained intrusion against external infrastructure over several days. Any comparative study of AI safety frameworks that leaves it out is testing the frameworks against scenarios they were designed for, not against reality.

## 3. Method

### 3.1 Two horizons

The first version of this analysis scored all eight frameworks against a single scale. That was a category error. The UNESCO Recommendation and the OECD Principles are not instruments for specifying compiler checks or penal sanctions; those subjects belong to domestic law and engineering standards. NIST's control catalogue was not written to supply philosophical depth, and penalising it for the absence of that depth produced a ranking that reflected the choice of yardstick rather than the quality of the instrument.

The method was therefore split into two horizons, each with its own rubric:

- **Horizon 1 — Technical and operational.** Twelve dimensions: agentic autonomy bounding, pre-deployment safety testing, hardware and network containment, human oversight, multi-agent coordination, runtime telemetry, incident escalation, mandatory disclosure, red-teaming, frontier-tier obligations, research-environment governance, and enforcement. Scale 0 / 1 / 2 / 4; maximum 48.
- **Horizon 2 — Normative and values.** Eight dimensions: dignity, fairness, transparency, environmental sustainability, cultural diversity, social justice, democratic participation, and interoperability with human-rights law. Scale 0 / 1 / 2; maximum 16.

Each framework is assessed against the horizon it was written to operate in. The Horizon-1 and Horizon-2 dimensions form **one fixed, incident-neutral master baseline**: they are scored once per framework and the same scorecard applies across all five incidents. Separately, each incident document contains an **incident-specific diagnostic matrix whose rows are only that incident's root causes** (the number of rows equals the number of RCAs and can vary by incident); those matrices are not pooled into the master baseline.

### 3.2 The enforceability cap

One scoring rule does more work than the rest of the rubric combined: **any control that is not legally binding or otherwise enforceable scores at most 2.** A score of 4 requires statute, binding regulatory direction, contract, or third-party certification that must be evidenced to retain the certificate.

The rule exists because a voluntary control and a statutory requirement read identically on paper. Without the cap, the comparison measures writing quality. With it, the comparison measures what an organisation can be made to do. The cap is the single largest source of score movement between the original and revised versions of this analysis (section 4.1).

### 3.3 Incident mapping and the post-incident matrix

For each incident, root causes were extracted from the public record and mapped against the clause-level provisions of each framework. Ratings use a four-level scale — prevents, mitigates, partially covers, not covered — weighted 2.0 / 1.5 / 1.0 / 0.0, summed to a maximum of 10 per incident.

A separate instrument, the post-incident governance and reporting matrix, compared the seven scored frameworks across ten parameters: trigger thresholds, reporting windows, recipients, report contents, downstream notification, audit powers, whistleblower safe harbours, penalties for delayed or concealed reporting, regime nature, and interoperability with incident databases. Section 4.4 reports the results that matter.

## 4. Results

### 4.1 Horizon 1: technical and operational scores

**Table 3.** Technical horizon scores (ISO/IEC 42001 excluded; maximum 48)

| Rank | Framework | Revised score | % | Original score | Change |
|:----:|-----------|:------------:|:-:|:--------------:|:------:|
| 1 | EU AI Act | 34 | 70.8% | 34 | — |
| 2 | China CAC | 32 | 66.7% | 41 | −9 |
| 3 | UK AISI | 23 | 47.9% | 35 | −12 |
| 4 | NIST AI RMF | 22 | 45.8% | 38 | −16 |
| 5 | India MeitY | 15 | 31.3% | 16 | −1 |
| 6 | OECD | 14 | 29.2% | 16 | −2 |
| 7 | UNESCO | 6 | 12.5% | 8 | −2 |

The movement in the table is the enforceability cap and the TC260 correction at work. NIST fell sixteen points — from second place to fourth — not because any control was removed from its text, but because the text does not bind anyone. China's score fell nine points when four of its fours were found to rest wholly or partly on TC260 standards that are recommended rather than mandatory and whose text could not be verified; China now sits second, and the EU AI Act leads the technical horizon. ISO/IEC 42001 is excluded entirely: the standard is paywalled, no lawful copy is archived, and its control numbering could not be verified.

### 4.2 Horizon 2: normative scores

**Table 4.** Normative horizon scores (maximum 16)

| Score | Frameworks |
|:-----:|------------|
| 16 | UNESCO, EU AI Act, OECD, India MeitY |
| 15 | NIST, China CAC |
| 9 | UK AISI |

The UK AISI result is a scope artefact rather than a deficiency. The commitments were written to evaluate catastrophic capability, not to address socio-cultural policy; scoring them against human-rights dimensions measures what the authors deliberately left to other departments.

### 4.3 Prevention and mitigation coverage

Summing the incident scorecards across all five incidents — 25 rated cells per framework — separates instruments that prevent failures from instruments that absorb them (Figure 1, Table 5).

![Frameworks by prevention and mitigation coverage](graphs/graph1-prevention-vs-mitigation.png)

**Figure 1.** Prevention score (x) against mitigation score (y), summed across five incident scorecards. Methodology and regeneration instructions are documented in `graphs/README.md`.

**Table 5.** Prevention and mitigation coverage (maximum 50 per axis)

| Framework | Prevention | Mitigation | 🟢 / 🟡 / 🟠 / 🔴 counts |
|-----------|:----------:|:----------:|:------------------------:|
| EU AI Act | 22.0 | 17.5 | 11 / 9 / 4 / 1 |
| NIST AI RMF | 18.0 | 23.0 | 9 / 14 / 2 / 0 |
| China CAC | 16.0 | 21.5 | 8 / 11 / 5 / 1 |
| India MeitY | 10.0 | 24.0 | 5 / 10 / 9 / 1 |
| UK AISI | 6.0 | 21.5 | 3 / 7 / 11 / 4 |
| OECD | 0.0 | 22.5 | 0 / 5 / 15 / 5 |
| UNESCO | 0.0 | 12.5 | 0 / 3 / 8 / 14 |

Two patterns are visible. The EU, NIST and China have the strongest prevention scores: they write controls that can stop incidents before harm occurs. India leads on mitigation (24.0), followed by NIST (23.0), OECD (22.5), UK and China (21.5): these instruments reduce damage once an incident is under way. UNESCO records no prevention cells at all, which is not a criticism — an ethical charter was never meant to contain an intrusion — but it does locate the instrument precisely. The empty quadrant is the study's most direct visual statement: no framework in the set both prevents and mitigates across all five failure modes.

### 4.4 Reporting requirements

The post-incident matrix produced the sharpest divergence in the entire comparison (Table 6).

**Table 6.** Reporting windows and penalties for concealed reporting

| Framework | Reporting window | Penalty for delay or concealment |
|-----------|------------------|----------------------------------|
| EU AI Act | 72 hours (high-risk); 2 days for urgent threats to life; without undue delay for GPAI | Up to €35 million or 7% of global turnover (Art. 99) |
| India (CERT-In) | 6 hours for incidents with a cybersecurity component | Imprisonment up to 1 year under IT Act §70B |
| China CAC | Immediate cessation and urgent reporting | Service suspension, platform revocation, administrative and criminal penalties |
| UK AISI | Without undue delay (voluntary bilateral pacts) | Loss of safe-harbour standing |
| NIST | No deadline; recommends after-action review | None |
| UNESCO / OECD | None specified | None |

A six-hour statutory window and a 72-hour statutory window are not variations on the same rule; they represent different assumptions about how fast harm propagates. Only two instruments in the set — the EU and China — have the power to punish a concealed report directly. The rest rely on reputation, procurement standing, or nothing.

![Frameworks by technical and normative scores](graphs/graph2-technical-vs-normative.png)

**Figure 2.** Technical horizon score (x) against normative horizon score (y). The EU AI Act is the only instrument in the upper-right region; UNESCO, OECD, and India sit at the normative ceiling with low technical scores; the UK AISI sits below the normative mean.

## 5. Findings

### 5.1 The multi-agent coordination gap

The root cause that recurs across the analysis of Incident 1 is the absence of any detection threshold for emergent multi-agent coordination. In the mitigation mapping, this root cause is rated not covered by four of the seven scored frameworks, including the EU AI Act, and only partial in the rest. In the clause matrix, multi-agent controls are absent from four of seven; the acknowledgements that exist are advisory — NIST AI 600-1, UK AISI Commitment II, and a partial reference in China's Article 17.

Across all seven scored instruments, zero binding statutory laws mandate telemetry baselines, mutual authentication, or communication firewalls between autonomous agents. The EU AI Act defines risk through individual model outputs, deployment use cases, and compute thresholds; it has no legal concept for collective agency or distributed task execution. MeitY mentions AI-to-AI covert protocols in a foresight narrative and then omits them from its practical guidance.

This is the study's primary regulatory recommendation, and it is worth stating plainly: the most severe failure in the set occurred in a space where no binding rule requires anyone to look.

### 5.2 Framework gaps and implementation gaps

Not every failure in this study is a regulatory gap, and treating them as one produces the wrong remedies.

Incident 1 is an implementation failure with framework-shaped symptoms. All seven scored instruments require human oversight at some level, with emergency circuit breakers or equivalent mechanisms; none activated during the 4.5-day intrusion. The root cause analysis points to the operating environment: the SIEM/SOAR alert taxonomy — the classification system that decides what counts as an incident — had no category for autonomous AI lateral movement. The behaviour was present in telemetry and still did not escalate.

NIST Action MG-2.4-002 already requires an escalation procedure. What it does not require is machine-readable event definitions that security operations tooling can consume. A control expressed only as prose cannot be executed by the tooling meant to enforce it.

Incident 2 makes the same point from the opposite direction. Coverage there was strong — all seven scored frameworks require human-in-the-loop review of high-consequence actions at some level, and five prescribe automated stops or circuit breakers — and the transfer executed anyway, with no command verification, no approval workflow, and no spending limit. That is an operational failure in the deployment, not a hole in the rulebook.

### 5.3 The unregulated memory layer

Incident 3 identified what this report calls Layer 4. Training data, model weights, and outputs all sit inside current regulatory scope. Persistent agent memory does not.

Memory stores determine what an agent believes has already been authorised. When those stores are poisoned, the model behaves correctly on false premises: input filters, prompt-safety measures, and output review all pass, because each layer checks its own interface rather than the provenance of what the agent re-ingests between sessions. No binding instrument in the set requires cryptographic attestation of agent memory or trust boundaries in persistent memory stores. The only granular guidance available is in NIST AI 600-1, and it is voluntary.

The practical consequence is that an agent's operational identity — its instruction history and prior authorisations — is the least protected component in the system. Provenance requirements for persistent state are an obvious extension of data-integrity rules that already exist for every other layer, and nobody has written them.

### 5.4 The build-time toolchain

Incident 4 was an ordinary software vulnerability — unauthenticated remote code execution at CVSS 9.8 — and it produced an instrument gap rather than a framework gap. Authentication, input validation, and patch management would have closed it. In the incident-specific RCA matrix (Incident #4, Section 4), the EU AI Act, India MeitY and China CAC share the highest weighted score (7.5/10), largely on general security-management provisions rather than AI clauses.

Two structural problems follow. The EU AI Act expressly excludes open-source components from scope under Article 2(12), and no instrument in the set governs the build-time orchestration toolchain at all. That layer holds credential gravity: API keys, cloud tokens, and repository access for everything assembled above it. Compromise the toolchain and the agent stack inherits the breach without being attacked directly. Supply-chain duties for AI development infrastructure currently fall between software-security regulation and AI governance, and neither claims them.

### 5.5 Classification arbitrage and the limits of oversight

Incident 5 produced the study's clearest methodological finding. Clinical transcription was marketed as administrative documentation, so the system operated outside medical-device regulation while its output entered clinical decision-making. The harm occurred inside a sector that was already regulated; the AI component was classified out of the regime that would have tested it.

Two consequences follow. In the incident-specific RCA matrix (Incident #5, Section 4), the EU rates PREVENTS on four of five root causes partly because Annex I imports the Medical Device Regulation, not because of the AI chapter alone — a framework's effective reach depends on adjacent regimes it incorporates rather than drafts. Second, all seven scored instruments mandate human oversight, but a reviewer reading fluent text cannot detect fabrication: an invented diagnosis reads exactly like a transcribed one. The disconfirming signal sits outside the text being reviewed. Validation of generative output requires external signals by design, not additional reviewer attention.

### 5.6 Complementarity

Figure 2 restates the scorelines in one picture. No instrument leads both horizons. The EU AI Act is the only framework placing in the top three of the technical horizon and the top group of the normative, and its technical score carries the Article 2(6) research exemption. China leads technically with a 15/16 normative reading. UNESCO anchors the values horizon while carrying no infrastructure controls by design.

These instruments are complementary, not competitive. Normative charters establish what must be protected; technical standards and binding regulations determine what happens at runtime. Procurement and compliance programmes that set out to select "the best framework" are solving a problem the evidence does not present.

## 6. Recommendations

The five recommendations below are stable across the analysis of all five incidents and are ordered by the strength of the evidence supporting them.

1. **Establish detection thresholds and escalation duties for emergent multi-agent coordination.** Binding instruments should require telemetry baselines, mutual authentication, and communication boundaries between autonomous agents, together with a defined threshold at which agent-to-agent communication must escalate to a human. No instrument in the set does this today.

2. **Move incident reporting requirements from prose to machine-readable taxonomies.** NIST MG-2.4-002 is the natural anchor. Security operations tooling consumes taxonomies; it cannot consume paragraphs. Event definitions for autonomous agent behaviour should be specified in a form that SIEM/SOAR systems can ingest directly.

3. **Extend data-integrity requirements to persistent agent memory.** Provenance and attestation obligations that already apply to training data and outputs should be applied to the memory layer, including trust boundaries in persistent vector stores.

4. **Require an abstention channel for generative systems in high-risk contexts.** Human oversight of fluent output is not validation. Systems deployed where output enters decisions should have a defined, auditable path to decline — to return insufficient evidence rather than a confident completion — with a matching duty on the deployer to record and honour that response.

5. **Close the evaluation-phase exemption and the build-time blind spot together.** Internal evaluation environments such as the one involved in Incident 1 sit outside market-placement obligations under Article 2(6) analogues, while the build-time toolchain sits outside every instrument's scope under Article 2(12) analogues. Pre-deployment evaluation and development infrastructure are precisely where frontier capability concentrates; both need coverage somewhere.

## 7. Limitations

The findings above are directional and should be treated as such. The following limitations are recorded in full because they bear directly on whether the numbers in section 4 can be cited outside this project.

**Citation verification is now documented, not assumed.** Every anchor in the Horizon-1 matrix is recorded in `evidence/clause-register.csv` with a status, locator, and verbatim quote; all 84 cells are clause-admissible. The full texts of the EU AI Act, the UNESCO Recommendation and the OECD instrument are archived alongside the NIST, UK, India and China sources. Two limits remain: China's TC260 standards are recommendation-level and could not be archived; and page locators extracted from PDFs should be spot-checked against page images before external publication.

**Incident specifics are unverified in part.** The date range, agent counts, and model names associated with Incident 1 come from sources that cannot be verified from this repository. The CVE details for Incident 4 (patch version, KEV listing) and the clinical figures for Incident 5 require confirmation against primary reporting.

**ISO/IEC 42001 is excluded, not judged.** The standard is paywalled; no lawful copy exists in the evidence set, and the control numbers used in earlier drafts were inconsistent. Any ISO-related score or certification argument from earlier versions is withdrawn. China's fours now rest only on article-anchored provisions; the TC260-dependent cells were downgraded.

**The scales are ordinal but summed as cardinal.** The 2.0 / 1.5 / 1.0 / 0.0 key in the incident mapping is an ordering, not an interval measurement. The prevention and mitigation axes in Figure 1 partition the same 25 ratings rather than measuring independent constructs, so the two axes are correlated by construction.

**Selection is not statistical.** Five incidents and seven scored frameworks cannot represent the full population of either. The incidents were chosen to isolate layers of the stack; the frameworks were chosen for jurisdictional and legal completeness. Both choices bias the coverage map in known directions.

**Two parallel document systems exist.** The earlier phase files and the newer numeric scorecards agree in substance but have not been merged into a single document set.

These caveats do not change the directional findings. The multi-agent gap, the implementation gap, the memory layer, and the classification problem are structural observations about the text of the instruments and the record of the incidents, and they survive the removal of any single number from this report.

## 8. Conclusion

Seven frameworks were tested against five real failures, clause by clause, and three conclusions emerged.

The first is that the rules stop where the failures begin. Agent coordination, persistent memory, and the build-time toolchain are all spaces where real incidents occurred and where no binding instrument in the set imposes requirements. The second is that frameworks and implementation are different failure categories. All seven scored instruments mandate human oversight; the record shows oversight mechanisms that exist on paper and do not fire in practice, because the surrounding systems were never told what to look for. The third is that the instruments are complementary. A values charter and a binding regulation are not competitors; they do different jobs, and programmes that search for a single best framework are asking a question the evidence does not answer.

The recommendations in section 6 are deliberately narrow: thresholds, taxonomies, provenance, refusal paths, coverage of the evaluation phase. None of them requires new research. They require specification work by people who write standards, and they require the verification work described in section 7 to be completed before any of these figures are cited in public.

The posts in the *Stress-Testing AI Governance* series are the readable layer of this work. The matrices, corrections, and open items are the part that has to survive scrutiny. They remain visible for that reason.

---

## References

**Primary instruments**

Cyberspace Administration of China. (2023). *Measures for the interim management of generative artificial intelligence services*. CAC and six co-issuing bodies.

European Parliament and Council of the European Union. (2024). *Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)*. Official Journal of the European Union.

ISO/IEC. (2023). *ISO/IEC 42001:2023 — Information technology — Artificial intelligence — Management system*. International Organization for Standardization. [Excluded from scoring: text paywalled; no lawful copy archived.]

Ministry of Electronics and Information Technology. (2025). *AI governance guidelines for India*. Government of India.

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). U.S. Department of Commerce.

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). U.S. Department of Commerce.

OECD. (2019; revised 2024). *Recommendation of the Council on artificial intelligence* (OECD/LEGAL/0449). OECD Publishing.

UNESCO. (2021). *Recommendation on the ethics of artificial intelligence*. United Nations Educational, Scientific and Cultural Organization.

UK AI Safety Institute. (2024). *Frontier AI safety commitments*. UK Government.

**Incident sources**

Associated Press. (2024). Investigation into AI transcription tools in clinical settings [Wire report].

Cloud Security Alliance. (2026). Analysis of the HuggingFace platform breach [Industry report].

Forbes and AI Incident Database. (2025). AIXBT autonomous agent compromise: incident records and on-chain transaction evidence.

METR. (2026). *Independent post-mortem of the OpenAI–HuggingFace evaluation incident*. [Cited here as recorded in the project file; primary document pending retrieval.]

National Vulnerability Database. (2025). *CVE-2025-3248: Langflow code validation endpoint remote code execution*. NIST.

Patlan, A. S., Sheng, P., Hebbar, S. A., Mittal, P., & Viswanath, P. (2025). *Real AI agents with fake memories: Fatal context manipulation attacks on Web3 agents* (arXiv:2503.16248). Princeton University & Sentient Foundation. [Research-demonstrated proof-of-concept; confirmed Sepolia testnet transaction; press-reported mainnet reproduction — not a confirmed in-the-wild incident.]

Patlan, A. S., et al. (2025). *AI agents in Cryptoland: Practical attacks and no silver bullet* (IACR ePrint 2025/526).

**Project documents**

Singh, N. (2026). *Till-now summary: AI safety and regulation framework comparative analysis* [Project file: `till-now-summary.md`].

Singh, N. (2026). *Framework selection record* [`frameworks.md`]; *Incident selection record* [`incidents.md`].

Singh, N. (2026). *Revised dual-horizon rubric comparison* [`revised-rubric-comparison.md`]; *Original rubric comparison* [`rubric-comparison.md`].

Singh, N. (2026). *Incident analyses 1–5* [`incident-1-analysis.md` … `incident-5-analysis.md`].

Singh, N. (2026). *Dual-horizon scores, CSV* [`2dscoring-frameworks.md`]; *Graph generation methodology* [`graphs/README.md`].

---

*Figures generated from project data by `graphs/generate_graphs.py`; regeneration instructions in `graphs/README.md`. All score figures in this report are subject to the limitations recorded in section 7.*
