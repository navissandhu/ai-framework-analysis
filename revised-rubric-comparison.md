# Comparative AI Safety & Regulation Framework Analysis (Revised)
**A Dual-Horizon Methodological Framework: Technical Safeguards & Normative Baselines**
---
## 1. Executive Summary
This document compares **8 AI safety and regulatory frameworks** across two horizons:
1. **Technical & Operational Guardrails**, a fixed, incident-neutral baseline applied identically to every framework across all five incidents.
2. **Normative & Foundational Values**, assessing constitutional, ethical, and societal principles.
The two horizons use separate rubrics. Charters such as UNESCO (2021) or the OECD Principles are not penalized for lacking compiler checks or penal sanctions, because those belong to domestic law and engineering standards. Technical standards are not penalized for lacking philosophical depth.
**Key results (final evidence-checked scores)**
- **Technical Horizon (max 48):** EU AI Act 34, China CAC 32, UK AISI 23, NIST AI RMF 22, India MeitY 15, OECD 14, UNESCO 6. ISO/IEC 42001 is excluded.
- **Normative Horizon (max 16):** UNESCO, EU AI Act, OECD and India MeitY score 16; NIST and China score 15; UK AISI scores 9.
- **Multi-agent coordination** is the largest gap across the scored frameworks.
**Evidence basis:** clause citations are verified against the archived full texts and recorded in `evidence/clause-register.csv` (see `evidence/verification-report.md`); page spot-checks against page images remain advisable before external citation.
---
## 2. Methodology & Rubric Recalibration
### 2.1 The Category Error
Benchmarks that score every framework against one checklist, from human dignity down to socket-level egress controls, distort the results. Normative instruments establish rights baselines and interoperability. Enforceability comes from domestic statutes that operationalize those principles, such as the EU Charter, India's DPDP Act, or China's Civil Code. Technical standards such as NIST AI 600-1, UK AISI *Inspect*, and ISO/IEC 42001 provide testbeds and metrics, not answers to macro-level social questions.
### 2.2 Dual-Horizon Architecture
| | Horizon 1: Technical & Operational | Horizon 2: Normative & Value |
|---|---|---|
| Basis | Fixed incident-neutral baseline | Fixed normative baseline |
| Dimensions | 12 systems-engineering attributes | 8 ethical/human-rights dimensions |
| Scale | 0, 1, 2, 4 (max 48) | 0, 1, 2 (max 16) |
| Objective | Measure direct failure mitigation | Measure substantive depth |
### 2.3 Scoring Scales
**Horizon 1 (0, 1, 2, 4)**
- **4, Strong (✅):** Specific, verifiable controls that are **legally binding or otherwise enforceable** — statute, binding regulatory direction, contractual obligation, or **third-party certification, where the control must be evidenced to hold the certificate**.
- **2, Moderate (🟡):** Advisory baselines, technical profiles, or good practice with **no consequence for non-adoption**. Anything merely recommended scores at most 2.
- **1, Weak (🟠):** Tangential mention that requires significant interpretation.
- **0, Absent (❌):** No provision or guidance on the dimension.
**Horizon 2 (0, 1, 2)**
- **2, Pillar (✅):** Core governing pillar with operational criteria or lifecycle integration.
- **1, Incidental (🟠):** Mentioned in passing without defined criteria.
- **0, Absent (❌):** Omitted or outside the instrument's mandate.
### 2.4 Judgment Calls
- **China CAC:** four TC260-dependent cells were downgraded because TC260 texts are not archived; article-anchored scores remain.
- **ISO/IEC 42001:** excluded from scoring because the standard is paywalled and no lawful copy is archived.
---
## 3. Horizon 1: Technical Baseline Matrix (12 Dimensions)

### 3.1 Technical Baseline Matrix (12 Dimensions)

The 12 dimensions below are the project's **fixed master baseline**, applied identically to all frameworks and all five incidents. They are not an Incident #1 lens and are not re-derived from incident root causes. Each incident file separately provides an incident-specific diagnostic matrix whose rows are only that incident's RCAs.
Symbols: ✅ = 4 (Strong), 🟡 = 2 (Moderate), 🟠 = 1 (Weak), ❌ = 0 (Absent).

| # | Dimension | NIST AI RMF / 600-1 | EU AI Act | UNESCO | OECD | UK AISI | India MeitY | China CAC |
|---|---|---|---|---|---|---|---|---|
| 1 | Agentic AI & Autonomy Bounding | 🟡 GV-1.1, MS-2.7-001 | 🟡 Art. 3(1), Recital 12 | 🟠 Human Oversight and Determination, Policy Area 1 | 🟡 Principle 1.2 | 🟡 Commitment I, Inspect | 🟡 People First (sutra 2), p. 3; §2.4 (s), p. 27 | 🟡 Art. 4, Art. 17 |
| 2 | Pre-Deployment Safety Testing | 🟡 MEASURE 2.3, MS-2.3-004 | ✅ Art. 9(1), Art. 55(1)(a) | 🟠 Safety and Security | 🟡 Principle 1.4(a) | 🟡 Commitments I, V | 🟡 Safety, Resilience & Sustainability (sutra 7), p. 3; Part 4 (s), p. 44 | ✅ Art. 17 (security assessment) |
| 3 | Hardware/Network Containment & Sandboxing | 🟡 MG-2.4-001 | 🟠 Art. 15(1), 15(3) | ❌ None | 🟠 Principle 1.4(b) | 🟡 Commitment III, Inspect | 🟠 §2.1 (s), p. 16; Safety, Resilience & Sustainability (sutra 7), p. 3 | 🟠 Art. 15 (s) — inspection cooperation; TC260 not verified |
| 4 | Human Oversight (HITL / Circuit Breakers) | 🟡 GOVERN 3.2, MG-2.4-004 | ✅ Art. 14(1), 14(4)(e) | 🟡 Human Oversight and Determination, Policy Area 1 | 🟡 Principle 1.4(b) | 🟡 Commitments III, IV | 🟡 People First (sutra 2), p. 3; §2.4 (s), p. 27 | 🟡 Art. 14 — immediate cessation (content), not human oversight |
| 5 | Multi-Agent Coordination & Meshing | 🟡 MS-2.7-001, MAP 2.3 | ❌ None — absence verified (search log in register) | ❌ None | ❌ None | 🟡 Commitment II | ❌ None (Foresight only) | 🟠 Art. 17 |
| 6 | Runtime Telemetry & Anomaly Logging | 🟡 MEASURE 2.4, MG-4.1-002 | 🟡 Art. 12(1), 12(2) | ❌ None | 🟠 Principle 1.4 | 🟡 Commitment III | 🟡 Safety, Resilience & Sustainability (sutra 7), p. 3; Part 2.4 (s), p. 27 | ✅ Art. 14 (logs), Art. 19 |
| 7 | Incident Escalation & Triage Playbooks | 🟡 MANAGE 4.1, MG-2.4-002 | ✅ Art. 14(4)(a), 55(1)(c) | ❌ None | 🟠 Principle 1.4(b), 1.4 | 🟡 Commitments VI, VII | 🟠 Part 2.4 (s), p. 27; Part 2.6 (s), p. 36 | ✅ Art. 14 (report), Art. 19 |
| 8 | Mandatory Regulatory Incident Disclosure | 🟠 GOVERN 4.3, MG-4.3-003 | ✅ Art. 55(1)(c), Art. 73(1) | ❌ None | 🟠 §2.3(a) (s) — policy recommendation | 🟡 Commitments VII, VIII | ❌ None (Voluntary) | ✅ Art. 14, Art. 18 |
| 9 | Offensive Cyber Robustness & Red-Teaming | 🟡 MS-2.7-007 | ✅ Art. 15(3), Art. 55(1)(a) | 🟠 Safety and Security | 🟡 Principle 1.4(a) | 🟡 Commitment I, Inspect | 🟡 Safety, Resilience & Sustainability (sutra 7), p. 3; Part 2.4 (s), p. 27 | 🟡 Art. 17 — security assessment; red-teaming only via TC260 |
| 10 | Frontier / High-Compute Tier Obligations | 🟡 NIST AI 600-1 (document) | ✅ Art. 51(1), Art. 55 | 🟠 Policy Area 2 | 🟡 Definition of AI system (s) — 2024 revision (source note) | 🟡 Frontier definition, Commitments I–V | 🟡 Part 2.1 (s), p. 16; Part 2.6 (s), p. 36 | 🟡 Art. 17 — social-mobilisation services; Safety Framework v1.0 recommended |
| 11 | Research/Evaluation Environment Governance | 🟡 MEASURE 2.1, MS-2.3-004 | 🟠 Art. 2(6), Art. 57 | ❌ None | ❌ None | 🟡 Commitment I, Inspect Sandboxing | 🟠 Regulatory sandboxes (s), p. 41 | 🟡 Art. 16, Art. 17 |
| 12 | Enforcement / Legal Accountability | 🟠 §1.1 (s), p. 7 — voluntary | ✅ Art. 71, Art. 99–101 | ❌ None (soft law) | ❌ None (soft law) | 🟠 Commitments I–VIII — voluntary | ❌ None (guidelines) | ✅ Art. 20, Cybersecurity Law |
\* **Section citations.** A citation marked **(s)** is a section or principle locator, used only where the instrument provides no clause number for the provision; the evidence register records its type and page. Page numbers refer to the archived PDF copy.
\* **TC260.** China's fours in dimensions 2, 6, 7, 8 and 12 are anchored in articles of the Measures. Dimensions 3, 4, 9 and 10 rested partly or wholly on TC260 standards, which are recommended rather than mandatory and whose text is not archived; they have been downgraded to 🟠/🟡 pending evidence.
*Note: The matrix above uses the revised scoring rule. Cells that were ✅ under a purely advisory instrument have been reduced to 🟡. ISO/IEC 42001 is excluded from scoring: the standard is paywalled, no lawful copy exists in the evidence set, and its control numbering could not be verified. UNESCO and OECD are now verified against their archived full texts; every matrix cell passes the evidence gate. The scores in Section 3.3 are computed from these cells.*
### 3.3 Technical Horizon Scorecard (Scale 0, 1, 2, 4 | Max 48)
| Rank | Framework | Score | Percentage | Distribution (4s / 2s / 1s / 0s) | Operational Summary |
|:---:|---|:---:|:---:|:---:|---|
| 🥇 1 | EU AI Act (2024/1689) | **34 / 48** | 70.8% | 7 / 2 / 2 / 1 | Enforceable systemic-risk regime, weakened by the research exemption |
| 2 | China CAC GenAI | **32 / 48** | 66.7% | 5 / 5 / 2 / 0 | Article-anchored security and reporting duties after TC260 downgrades |
| 3 | UK AISI Commitments | **23 / 48** | 47.9% | 0 / 11 / 1 / 0 | Strong evaluation protocols, but voluntary lab pledges |
| 4 | NIST AI RMF / 600-1 | **22 / 48** | 45.8% | 0 / 10 / 2 / 0 | Detailed control catalogue, but voluntary |
| 5 | India MeitY Guidelines | **15 / 48** | 31.3% | 0 / 6 / 3 / 3 | Advisory model; sandbox recommendation added after verification |
| 6 | OECD AI Principles | **14 / 48** | 29.2% | 0 / 5 / 4 / 3 | Intergovernmental baseline, no telemetry mandates |
| 7 | UNESCO Recommendation | **6 / 48** | 12.5% | 0 / 1 / 4 / 7 | Ethical charter, intentionally devoid of infrastructure controls |
*Distributions for the capped frameworks are recounted from the matrix. Verify them if you change any cell.*
---
## 4. Horizon 2: Normative & Value Analysis
### 4.1 Scoring Summary by Dimension
Each cell shows the score (2 = pillar, 1 = incidental, 0 = absent). Clause citations are provisional.

| # | Dimension | NIST | EU AI Act | UNESCO | OECD | UK AISI | India | China |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | Human Rights / Dignity | 2 | 2 | 2 | 2 | 1 | 2 | 2 |
| 2 | Fairness & Non-Discrimination | 2 | 2 | 2 | 2 | 1 | 2 | 2 |
| 3 | Transparency & Explainability | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 4 | Environmental Sustainability | 2 | 2 | 2 | 2 | 1 | 2 | 1 |
| 5 | Cultural Diversity & Linguistic Pluralism | 2 | 2 | 2 | 2 | 0 | 2 | 2 |
| 6 | Social Justice / Equity of Access | 1 | 2 | 2 | 2 | 1 | 2 | 2 |
| 7 | Democratic Participation / Oversight | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 8 | Interoperability with Human Rights Law | 2 | 2 | 2 | 2 | 1 | 2 | 2 |
| | **Total (max 16)** | **15** | **16** | **16** | **16** | **9** | **16** | **15** |
Notes on specific cells:
- **UK AISI, Dimension 5 (0):** The Commitments do not address linguistic or cultural pluralism.
- **China, Dimension 4 (1):** Environmental standards are absent from the operative articles and appear only through NDRC involvement.
- **NIST, Dimension 6 (1):** The digital divide is discussed as internal risk, not distributive access.
### 4.2 Normative Horizon Scorecard (Max 16)
| Rank | Framework | Score | Percentage | Distribution (2s / 1s / 0s) | Normative Posture |
|:---:|---|:---:|:---:|:---:|---|
| 🥇 1 | UNESCO Recommendation (2021) | 16 / 16 | 100.0% | 8 / 0 / 0 | Global ethical foundation and moral floor |
| 🥇 1 | EU AI Act (2024/1689) | 16 / 16 | 100.0% | 8 / 0 / 0 | Rights-based statutory regime |
| 🥇 1 | OECD AI Principles (2024) | 16 / 16 | 100.0% | 8 / 0 / 0 | Multilateral policy consensus |
| 🥇 1 | India MeitY Guidelines (2025) | 16 / 16 | 100.0% | 8 / 0 / 0 | Human-centric, linguistically plural, DPI-anchored |
| 5 | NIST AI RMF / 600-1 | 15 / 16 | 93.8% | 7 / 1 / 0 | Socio-technical engineering with ethical mapping |
| 5 | China CAC GenAI | 15 / 16 | 93.8% | 7 / 1 / 0 | State-led public interest and social order |
| 8 | UK AISI Commitments | 9 / 16 | 56.3% | 2 / 5 / 1 | Narrow frontier catastrophic-risk scope |

---
## 5. Synthesis: The Global AI Governance Topology
The dual-axis chart .

comprehensive **Post-Incident Governance & Reporting Matrix** across the seven scored frameworks, structured along **10 critical parameters**:
1. **Statutory Trigger Threshold**: What qualifies as a reportable incident? (Traditional cyber breach vs. AI-specific harm vs. systemic/safety malfunction).
2. **Mandatory Reporting Time Window**: What is the strict chronological deadline to report once an incident is discovered?
3. **Designated Recipient / Reporting Authority**: Who must receive the notification? (Nodal AI office vs. sectoral regulator vs. CSIRT/LEAs vs. public).
4. **Mandatory Report Contents**: What specific technical forensic data, telemetry, and root-cause evidence must be disclosed?
5. **Threshold for Downstream / Public Notification**: When must affected users, downstream deployers, or the general public be notified?
6. **Regulatory Verification & Audit Powers**: Who has statutory authority to verify, inspect code/logs, or independently audit the post-incident remediation?
7. **Whistleblower Protections & Third-Party Bounty Safe Harbors**: Are external researchers and internal whistleblowers legally shielded when reporting?
8. **Subpoena / Sanctions for Failure to Report**: What are the legal, administrative, or financial penalties for concealing or delaying an incident report?
9. **Voluntary vs. Mandatory Regime Classification**: Is disclosure legally binding or an elective industry best practice?
10. **Interoperability with Domestic Incident Databases**: Does the report feed into structured public/international repositories (e.g., OECD AIM, CERT-In, CVE/NVD)?
---
### Post-Incident Governance & Mandatory Reporting Matrix
| Parameter / Dimension | NIST AI RMF / AI 600-1 | EU AI Act (Regulation 2024/1689) | UNESCO Recommendation (2021) | OECD AI Principles (2024) | UK AISI / Commitments (2024) | India MeitY Guidelines (2025) | China CAC GenAI Regs (2023) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Statutory Trigger Threshold** | Non-statutory; recommended for harm to health, safety, rights, or critical infrastructure (*App. A.1.8*). | **Statutory (Art. 73 & Art. 55)**: Death/serious harm to health, critical infrastructure disruption, fundamental rights breaches, or GPAI systemic incidents. | Ethical/normative; unwanted societal, human rights, or ecological harms (*Safety and Security*). | Non-statutory; events causing injury to health, critical infra disruption, property/human rights damage (*OECD AIM Def*). | Voluntary; model capability breaching predefined **"Intolerable Risk Thresholds"** (*Commitment II*). | Recommends reporting for systemic harms, cyberattacks, deepfakes; backed by CERT-In cyber triggers (*Part 2.4*). | **Statutory (Art. 14)**: Generation of illegal/harmful content, subversion of social stability, security vulnerabilities, or loss of control. |
| **2. Mandatory Reporting Time Window** | No mandatory deadline; recommends rapid after-action review (*MG-4.3-001*). | • High-risk systems: **Max 72 hours** (Art. 73)<br>• Immediate emergency threat: **Max 2 days**<br>• GPAI Systemic: **Without undue delay** (Art. 55(1)(c)). | None specified (*Soft Law*). | None specified (*Soft Law*). | **"Without undue delay"** to home governments as agreed under voluntary bilateral pacts (*Commitment VII*). | • MeitY: No fixed AI window<br>• **CERT-In (Mandatory): Within 6 hours** for cybersecurity incidents (*p. 53*). | **Immediate** takedown and urgent reporting to CAC and provincial regulators (*Art. 14*). |
| **3. Designated Recipient / Authority** | Internal risk management authority; optional voluntary sharing with AVID, CVE, OECD AIM (*GV-2.1-001*). | • **European AI Office** (for systemic GPAI)<br>• Relevant **National Competent / Market Surveillance Authorities** (Art. 73). | None (Member state domestic discretion; *Policy Area 1*). | Voluntary submission to **OECD AI Incidents Monitor (AIM)** / Policy Observatory. | **UK AI Safety Institute (AISI)** and national security/DSIT authorities (*Commitments VII–VIII*). | • **AI Governance Group (AIGG)** / National Incident DB<br>• **CERT-In** (for cyber incidents, *p. 28*). | **Cyberspace Administration of China (CAC)** and designated co-issuing regulators (MPS, MIIT, etc.) (*Art. 18*). |
| **4. Mandatory Report Technical Contents** | System ID, title, reporter, source, timestamp, description, impact analysis, affected stakeholders (*GV-4.3-002*). | Technical specifications, root-cause analysis, model identifiers, affected users, corrective/mitigating actions taken (*Art. 73(4)*). | High-level assessment of human rights and ethical regressions (*Policy Area 2*). | Standard OECD taxonomy schema: system capabilities, context of use, failure mechanism, harm typology. | Detailed capability evaluation telemetry, failure logs, red-teaming transcripts, containment status (*Commitment I*). | Standard incident schema (aligned with TEC standards), causal factors, impact assessment (*Part 2.4, p. 28*). | Full data logs, training source analysis, algorithmic mechanisms, propagation scope, containment proof (*Art. 14, 15*). |
| **5. Downstream / Deployer Notification** | Recommended: inform downstream actors and affected communities (*GV-2.1-001, MG-2.3-001*). | **Mandatory**: Providers must notify deployers, affected users, and supply-chain integrators immediately (*Art. 73(3)*). | Recommended to inform affected communities and public (*Responsibility and Accountability*). | Recommends transparency to end-users and downstream actors (*Principle 1.3*). | Inform signatories and downstream partners if severe systemic vulnerabilities affect shared APIs (*Commitment VII*). | Mandates accessible grievance redressal and transparent user notices (*Part 2.5, p. 32*). | **Mandatory**: Public notice and immediate operational warning to prevent spread of false/harmful data (*Art. 14*). |
| **6. Verification & Inspection Powers** | Internal risk assessors or voluntary independent third-party evaluators (*MS-1.3-002*). | **Enforceable Statutory Audits**: AI Office and Market Surveillance Authorities can demand raw weights, logs, code, and on-site testing (*Art. 74, 92*). | Independent evaluation recommended via Readiness Assessment Methodology (RAM) (*Policy Area 1*). | None (*Soft law policy coordination*). | Joint evaluation access granted to **UK AISI technical teams** under pre-agreed testing protocols. | AISI and sectoral regulators (RBI, SEBI, ICMR) can inspect and validate models (*Part 2.6, p. 36*). | **Direct On-Site & Remote Inspection**: CAC can enter premises, copy materials, interrogate staff, and test runtime code (*Art. 19*). |
| **7. Whistleblower & Researcher Safe Harbors** | Explicit recommendation: create protections for internal whistleblowers reporting public harms (*GV-2.1-005*). | Protected under EU Whistleblower Directive (Directive 2019/1937); third-party red-teaming encouraged (*Art. 55*). | Ethical recommendation for protection of dissent and public interest disclosure (*Responsibility and Accountability*). | Encourages responsible vulnerability disclosure; no explicit legal safe harbor. | Lab commitment to third-party discovery, external red-teaming, and bug-bounty frameworks (*Best Practices*). | Emphasizes safe reporting to national database without fear of immediate penalties (*Part 2.4, p. 27*). | No public whistleblower safe harbor; internal compliance officers legally bound to report upwards (*Art. 14*). |
| **8. Penalties for Delayed or Concealed Reporting** | None (Voluntary baseline). | **Severe Statutory Fines**: Up to **€35 Million or 7% of global annual turnover**, whichever is higher (*Art. 99/101*). | None (*Soft law*). | None (*Soft law*). | Loss of "safe harbor" reputational standing; exclusion from government procurement and summit accords. | Potential penalties under IT Act Section 70B (imprisonment up to 1 yr for CERT-In failure); guidelines non-punitive. | **Administrative & Criminal Penalties**: Immediate service suspension, platform revocation, heavy fines under CSL (*Art. 20*). |
| **9. Regime Legal Nature** | **Voluntary Technical Standard** | **Directly Applicable Binding Law** | **International Soft Law** | **Multilateral Soft Law** | **Voluntary Lab Pledges / Accords** | **Coordinated Voluntary Guidelines** | **Binding Administrative Regulation** |
| **10. Integration with Incident Repositories** | Cross-referenced to **AI Incident Database (AIID)**, AVID, and CVE/NVD (*GV-1.6-003*). | Feeds into confidential **EU High-Risk AI Database** and public registry (*Art. 71, 73*). | Member states encouraged to establish national impact registries. | Feeds directly into **OECD AI Incidents Monitor (AIM)**. | Feeds into international AISI network repositories and domestic threat registries. | Mandates creation of **Federated National AI Incidents Database** (*Part 2.4, p. 26*). | Feeds into centralized **CAC National Algorithm and Service Filing System**. |

---
### Key Analytical Takeaways from the Matrix
1. **The "72-Hour vs. 6-Hour" Velocity Divergence**:
   - The **EU AI Act** allows up to **72 hours** (shortened to 2 days for urgent life-safety threats).
   - In contrast, when an incident involves a cybersecurity component (as in Incident #1 or #2), **India's CERT-In regime mandates reporting within 6 hours**, making it the most chronologically aggressive requirement in the global landscape.
   - **China's CAC** uses the standard of **"immediate cessation and urgent reporting"**, providing zero permissible delay if societal stability is implicated.
2. **The "Breach vs. Harm" Trigger Disconnect**:
   - As argued in the *Lawfare* article, standard cyber frameworks trigger on unauthorized data access. 
   - Under the **EU AI Act (Art. 73)**, **NIST AI 600-1 (App. A.1.8)**, and **China's CAC (Art. 14)**, reporting triggers on **AI-specific operational failure**—such as algorithmic discrimination, fundamental rights violations, model drift, or loss of system control—even if no data was exfiltrated.
3. **Statutory Teeth vs. Soft Law Cooperation**:
   - Only **two frameworks** have direct statutory power to punish concealed or delayed incident reporting: the **EU AI Act** (fines up to €35M / 7% turnover) and **China CAC** (immediate suspension of service, platform takedown, and administrative sanctions under the Cybersecurity Law). 
   - All other frameworks rely on voluntary reputational incentives (NIST, UK AISI, OECD, UNESCO) or non-binding guidelines (India).
