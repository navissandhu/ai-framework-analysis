# Deep Technical Analysis, Master Baseline Reference & Incident-Specific Matrix: Incident #5

**Incident Reference**: Incident #5 — OpenAI Whisper Medical Transcription Hallucinations
**Timeline**: 2023–2024 deployment; systemic pattern documented by Associated Press investigation, October 2024
**Target Systems**: OpenAI Whisper speech-to-text model → third-party clinical transcription software (Nabla, Averbach/HEALWELL and others) → hospital EHR / clinical documentation → prescribing and diagnostic decisions
**Core Failure Modes**: Hallucination on degraded or silent audio, No domain-specific clinical validation, Human-review workflow designed around assumed accuracy, Auto-filing of unverified text into the medical record, No post-market surveillance or adverse-event reporting for the AI component

> **Method note**
> - **Master baseline:** the fixed 12-dimension technical and 8-dimension normative baseline in `revised-rubric-comparison.md` is used identically here and in every incident file; it is not customised for this incident (see Section 3).
> - **Incident-specific matrix:** Section 4 has one row per root cause of Incident #5 (five rows). Its ratings are incident-specific and not comparable in aggregate with the master baseline or other incidents' RCA matrices.
> - ISO/IEC 42001 is excluded from scoring because no lawful text is archived.

---

## 1. Executive Summary & Incident Anatomy

Whisper is OpenAI's open-source speech-to-text model. It was embedded by third-party vendors into clinical documentation products and sold to hospitals as a way to cut the administrative burden of medical scribing. The model was never trained or validated for clinical use, carries no medical-device clearance in any jurisdiction, and was distributed under a permissive licence that placed all downstream assurance obligations on the integrator.

On degraded inputs — background noise, long silences, heavy accents, crosstalk, poor microphone placement — the model entered **hallucination loops**, emitting fluent, medically plausible text with no basis in the audio. Reported fabrications included invented diagnoses, non-prescribed medications and dosages, and entire clinical impressions. Because the products wrote straight into the electronic health record and clinicians had been told the transcript was accurate, fabricated content entered the **active decision pipeline**: prescriptions, referrals and diagnoses.

The Associated Press investigation (October 2024) documented the pattern across multiple hospitals and vendors. One widely cited analysis of 13,140 transcribed segments found hallucinations in roughly 1% of segments, and more than a third of those were harmful — invented medications, invented conditions, invented speaker attributions. Vendor-reported rates varied but were not zero.

The regulatory significance is the inverse of Incidents #1–#4. Here, **binding law already existed and would have prevented the harm** — if the software had been classified as a medical device. It escaped that classification because it was positioned as administrative documentation tooling, not as a diagnostic or treatment aid. This is **regulatory arbitrage by intended-purpose labelling**, not a gap in the statute book.

```
+--------------------------------------------------------------------------------------------------+
| INPUT: clinical encounter audio                                                                  |
|   - variable mic quality | background noise | silence | accents | crosstalk | multiple speakers  |
+------------------------------------------------|-------------------------------------------------+
                                                 v
+--------------------------------------------------------------------------------------------------+
| ASR LAYER: Whisper (general-purpose, not clinically validated, no device clearance)              |
|   - trained on web audio, not clinical speech                                                    |
|   - no abstention channel: always emits the most probable token sequence                          |
|   - degradation -> hallucination loop: fluent, plausible, unfounded text                          |
+------------------------------------------------|-------------------------------------------------+
                                                 v
+--------------------------------------------------------------------------------------------------+
| VENDOR PRODUCT LAYER (sold as "administrative documentation")                                     |
|   - no clinical accuracy benchmark | no confidence display | no audio-quality gate                |
|   - output styled as a finished note, not as a draft requiring verification                       |
+------------------------------------------------|-------------------------------------------------+
                                                 v
+--------------------------------------------------------------------------------------------------+
| CLINICAL WORKFLOW LAYER                                                                          |
|   - clinicians review for meaning, not word-for-word accuracy (automation bias)                   |
|   - no mandatory sign-off gate before filing                                                      |
+------------------------------------------------|-------------------------------------------------+
                                                 v
+--------------------------------------------------------------------------------------------------+
| EHR: fabricated diagnosis / medication / dosage enters the longitudinal record                    |
|   -> prescribing, referral and diagnostic decisions                                             |
|   -> propagated to downstream clinicians, coding, billing, and future encounters                  |
+------------------------------------------------|-------------------------------------------------+
                                                 v
   DETECTION REALITY: no post-market accuracy surveillance, no adverse-event channel for ASR errors,
   no provenance marker distinguishing machine-drafted from clinician-authored text.
```

---

## 2. Root Cause Analysis (RCA)

- **RCA-1: No Domain-Specific Clinical Validation Before Deployment**
  *Failure Mechanism*: The model's published benchmarks measure word error rate on general speech. Nobody established clinical accuracy — drug names, dosages, negations, laterality, numbers — on degraded real-world audio from the deploying hospital's own population. No pre-deployment clinical validation study, no acceptance threshold, no sign-off by a clinical safety officer.

- **RCA-2: Model-Level Hallucination Without Abstention**
  *Failure Mechanism*: Whisper is an autoregressive sequence model with no calibrated confidence and no "I cannot transcribe this" state. On silence or noise it does not fail closed; it emits the highest-probability continuation, which in a medical context is a plausible clinical sentence. Decoding settings and voice-activity detection were not configured to detect and discard low-information segments.

- **RCA-3: Review Workflow Designed Around Assumed Accuracy**
  *Failure Mechanism*: The product presented machine output as a finished note. Clinicians were expected to "review" it, but review was framed as editing style, not verifying factual content. Automation bias plus time pressure made word-level verification uneconomic, so fabricated content passed through human oversight that existed in form but not in function.

- **RCA-4: Auto-Filing Into the EHR Without Provenance or Gating**
  *Failure Mechanism*: Output flowed into the record without a machine-generated marker, without a draft state requiring explicit clinician attestation, and without segment-level traceability to the audio. Once filed, fabricated text became indistinguishable from clinician-authored content and propagated to every downstream reader.

- **RCA-5: No Post-Market Surveillance or Adverse-Event Channel for the AI Component**
  *Failure Mechanism*: There was no mechanism to detect accuracy drift across accents, specialties or device configurations, no route for clinicians to report a suspected transcription-induced error, and no duty to notify a regulator. Failures accumulated silently across sites until journalists aggregated them — the surveillance function was performed by the press.

---

## 3. Master Baseline (Fixed, Incident-Neutral)

The framework comparison baseline is defined once in `revised-rubric-comparison.md` and is **not customised for any incident**. Horizon 1 applies the same 12 technical dimensions to every framework: agentic autonomy bounding; pre-deployment safety testing; containment and sandboxing; human oversight; multi-agent coordination; runtime telemetry; incident escalation; mandatory disclosure; offensive cyber red-teaming; frontier-tier obligations; evaluation-environment governance; and enforcement. Horizon 2 applies the same 8 normative dimensions: human rights/dignity; fairness; transparency; environmental sustainability; cultural diversity; social justice; democratic participation; and human-rights-law interoperability. The baseline is evidence-checked in `evidence/clause-register.csv`; ISO/IEC 42001 is excluded because no lawful text is archived.

| Rank | Framework | Horizon 1 (max 48) | Horizon 2 (max 16) |
|:---:|---|---:|---:|
| 1 | EU AI Act (2024/1689) | **34 / 48** | **16 / 16** |
| 2 | China CAC GenAI Regs (2023) | **32 / 48** | **15 / 16** |
| 3 | UK AISI Commitments (2024) | **23 / 48** | **9 / 16** |
| 4 | NIST AI RMF / AI 600-1 | **22 / 48** | **15 / 16** |
| 5 | India MeitY Guidelines (2025) | **15 / 48** | **16 / 16** |
| 6 | OECD AI Principles (2024) | **14 / 48** | **16 / 16** |
| 7 | UNESCO Recommendation (2021) | **6 / 48** | **16 / 16** |

These master scores are identical in every incident document and are **not** re-derived from incident root causes. The incident-specific diagnostic matrix in Section 4 answers a different question: how each framework's provisions map to this incident's 5 root causes. Its rows are **only the RCAs of Incident #5** (5 rows), a different incident may have a different number of RCA rows, and its ratings are **not comparable in aggregate** with the master baseline or with another incident's diagnostic matrix.

---
## 4. Incident-Specific Diagnostic Matrix (5 RCA Rows)

This matrix has **one row per root cause of Incident #5** (five rows). It measures clause coverage of this incident's failure chain only and is **not** the fixed master baseline.


| Root Cause | NIST | EU AI Act | UNESCO | OECD | UK AISI | India | China |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **RCA-1** No clinical validation before deployment | 🟡 | 🟢 | 🟠 | 🟠 | 🟠 | 🟡 | 🟡 |
| **RCA-2** Hallucination without abstention on degraded audio | 🟡 | 🟡 | 🟠 | 🔴 | 🟠 | 🟠 | 🟡 |
| **RCA-3** Review workflow built on assumed accuracy | 🟡 | 🟢 | 🟡 | 🟡 | 🔴 | 🟡 | 🟡 |
| **RCA-4** Auto-filing without provenance or attestation | 🟠 | 🟢 | 🟠 | 🟠 | 🔴 | 🟡 | 🟢 |
| **RCA-5** No post-market surveillance or adverse-event channel | 🟡 | 🟢 | 🟠 | 🟡 | 🟠 | 🟡 | 🟡 |

**Weighted scorecard** (🟢 = 2.0, 🟡 = 1.5, 🟠 = 1.0, 🔴 = 0.0; max 10)

| Rank | Framework | Score | Prevents / Mitigates / Partial / Not covered |
|:---:|---|:---:|:---:|
| 1 | EU AI Act | **9.5** | 4 / 1 / 0 / 0 |
| 3 | China CAC | **8.0** | 1 / 4 / 0 / 0 |
| 4= | NIST AI RMF / 600-1 | **7.0** | 0 / 4 / 1 / 0 |
| 4= | India MeitY | **7.0** | 0 / 4 / 1 / 0 |
| 6 | UNESCO | **5.5** | 0 / 1 / 4 / 0 |
| 7 | OECD | **5.0** | 0 / 2 / 2 / 1 |
| 8 | UK AISI | **3.0** | 0 / 0 / 3 / 2 |

### RCA-1: No Clinical Validation Before Deployment

- **EU AI Act (🟢 PREVENTS)** — Art. 9 requires a lifecycle risk-management system, Art. 15(1)–(3) require appropriate accuracy with metrics declared in the instructions for use, and Art. 10 governs the data used. For a device classified under Annex I, the conformity-assessment route would have forced a clinical evaluation before market placement (MDR Art. 61). A general-speech ASR model could not have passed that gate as a clinical scribe without domain validation.
- **NIST (🟡 MITIGATES)** — MEASURE 2.3 and 600-1 §2.3 recommend evaluation with domain-appropriate data, but nothing compels it.
- **India (🟡 MITIGATES)** — Part 2.4 recommends pre-deployment testing; if the product is SaMD, the Medical Devices Rules would require clinical performance data, but the advisory AI text itself does not.
- **China (🟡 MITIGATES)** — Art. 17 security assessment covers safety and content, not clinical accuracy.
- **UNESCO (🟠 PARTIAL)** — "Safety and Security" implies avoidance of harm in deployment; no validation mechanism.
- **UK AISI (🟠 PARTIAL)** — evaluation methodology could be adapted to clinical ASR, but the remit and thresholds are for frontier models.
- **OECD (🟠 PARTIAL)** — Principle 1.4(a) requires robustness throughout the lifecycle; no test obligation.

### RCA-2: Hallucination Without Abstention

- **NIST (🟡 MITIGATES)** — 600-1 identifies confabulation as a generative-AI risk and recommends measuring it, but offers no abstention requirement.
- **EU AI Act (🟡 MITIGATES)** — Art. 15(1) accuracy and Art. 13(3) instructions on accuracy limits push toward disclosed performance bounds; neither mandates a confidence channel or a refusal state.
- **China (🟡 MITIGATES)** — Art. 12 transparency and Art. 14 stop-and-rectify duties apply once harm is discovered; detection is left to the provider.
- **UNESCO (🟠 PARTIAL)** — "Safety and Security" again names the harm without prescribing the mechanism.
- **India (🟠 PARTIAL)** — Part 2.4 discusses model limitations; no calibration or abstention standard.
- **UK AISI (🟠 PARTIAL)** — evaluates capability and reliability, not deployed clinical performance.
- **OECD (🔴 NOT COVERED)** — no technical content.

### RCA-3: Review Workflow Built on Assumed Accuracy

- **EU AI Act (🟢 PREVENTS)** — Art. 14(1) requires oversight that is *effective*, Art. 14(4) specifies what overseers must be able to understand and do, and Art. 26 assigns deployers the duty to allocate competent human oversight. A review step that cannot detect fabrication is not "effective oversight" in the sense the article requires.
- **NIST (🟡 MITIGATES)** — GOVERN 3.2 and 600-1 §2.2 discuss human-AI configuration and automation bias; advisory.
- **UNESCO (🟡 MITIGATES)** — "Human Oversight and Determination" states the duty in the strongest terms but supplies no workflow.
- **China (🟡 MITIGATES)** — Art. 14 requires halting on prohibited output; a silent fabrication is not a prohibited content category.
- **OECD (🟡 MITIGATES)** — Principle 1.4(b) override language.
- **India (🟡 MITIGATES)** — Sutra 2's human-in-the-loop mandate is explicit but non-binding.
- **UK AISI (🔴 NOT COVERED)** — no deployed-system oversight provision.

### RCA-4: Auto-Filing Without Provenance or Attestation

- **EU AI Act (🟢 PREVENTS)** — Art. 12 record-keeping plus Art. 19 log retention, Art. 13 deployer information, and Art. 50 transparency for AI-generated content create an obligation to keep machine-generated text identifiable and traceable. Auto-filing unattributed text into a health record conflicts with that architecture.
- **China (🟢 PREVENTS)** — Art. 11 mandates labelling/watermarking of AI-generated content; Art. 14 requires retained logs. This is the most technically specific provenance mandate in the set for generated text.
- **NIST (🟠 PARTIAL)** — 600-1 recommends disclosing AI-generated content; voluntary.
- **UNESCO (🟠 PARTIAL)** — transparency principle, no mechanism.
- **OECD (🟠 PARTIAL)** — Principle 1.3.
- **India (🟡 MITIGATES)** — Sutra 6 and the CERT-In/DPDP frame support traceability; no clinical provenance rule.
- **UK AISI (🔴 NOT COVERED)**.

### RCA-5: No Post-Market Surveillance or Adverse-Event Channel

- **EU AI Act (🟢 PREVENTS)** — Art. 72 requires a post-market monitoring plan and Art. 73 serious-incident reporting; for a device under Annex I, MDR vigilance adds mandatory reporting of incidents with patient harm to the competent authority.
- **NIST (🟡 MITIGATES)** — MEASURE 2.6 and MANAGE 2.1; voluntary.
- **India (🟡 MITIGATES)** — CDSCO vigilance applies to devices; the AI guidelines add only general monitoring.
- **China (🟡 MITIGATES)** — Art. 14 requires report-and-rectify, but the trigger is content harm rather than clinical inaccuracy.
- **OECD (🟡 MITIGATES)** — Principle 1.5 accountability.
- **UNESCO (🟠 PARTIAL)** — auditability and traceability are asserted as values.
- **UK AISI (🟠 PARTIAL)** — information sharing with governments, not patients or clinicians.

---

## 5. The Deployment-Context Blind Spot: Regulatory Arbitrage by Intended Purpose

Each incident in this series has produced a different structural finding. Incident #1: runtime containment. Incident #3: agent memory. Incident #4: the build-time toolchain. Incident #5's finding is a **classification** problem, and it is the most immediately fixable of the four.

```
[ MODEL ]        Whisper: general-purpose ASR, open weights, no clinical claim
                    |
[ PRODUCT ]      Vendor wraps it as "AI medical scribe" / "documentation assistant"
                    |
                 +-- marketed as ADMINISTRATIVE convenience
                 |      -> not a medical device
                 |      -> outside MDR / FDA device pathway
                 |      -> no clinical validation, no vigilance, no conformity assessment
                 |
                 +-- actually performs a CLINICAL function
                        -> output becomes the medical record
                        -> output drives prescribing and diagnosis
```

Three findings follow.

**1. The regulated/unregulated boundary is drawn by marketing language, not by function.** A system that transcribes a clinical encounter and files the result into the record is doing clinical documentation work. Whether it is a medical device turns on *intended purpose* — a term vendors control through positioning. Calling it "administrative" removes it from the device regime while leaving the clinical risk unchanged. This is the cleanest example in the series of the **same activity attracting different obligations depending on how it is described**.

**2. "Human in the loop" is not a control when the human cannot detect the error.** All seven scored frameworks mandate oversight at some level; the incident happened anyway. Oversight that consists of reading fluent text for plausibility is structurally incapable of catching fabrication. Effective oversight requires *disconfirming* information: confidence scores, audio-linked highlighting, abstention on low-information segments, and a draft state that cannot be filed without explicit attestation. Incident #1 taught the same lesson about escalation (telemetry without routing); #5 teaches it about review (review without signal).

**3. Silence is the failure mode, and abstention is the missing requirement.** On noise or silence, the correct output is "no transcription". No framework requires an abstention channel, and no benchmark scores a model on its willingness to refuse. This is a small, implementable technical requirement that would have prevented most of the reported harm, and it is absent from every instrument in the set — including the EU AI Act, which regulates accuracy but not the refusal to answer.

**Cross-incident contrast.** #1, #3 and #4 justify new rules. #5 justifies *enforcement of existing rules* plus one narrow addition (abstention thresholds for clinical ASR). The policy recommendation is therefore asymmetric: reclassify by function, not by marketing; audit oversight for effectiveness rather than existence; and require calibrated abstention in safety-critical transcription.

---

## 6. What Incident #5 Adds to the Series

| | Incident #1 | Incident #3 | Incident #4 | Incident #5 |
|---|---|---|---|---|
| Failure locus | Runtime containment of agents | Agent memory / context | Build-time toolchain | Deployment classification & clinical workflow |
| Regulatory status | Grey zone (R&D exemption) | Void | Excluded (OSS exemption) | **Covered but misclassified** |
| Nature of the gap | Framework gap | Framework gap | Instrument gap | **Classification/enforcement gap** |
| Correct remedy | New agentic-control standards | New memory-integrity standards | Extend cyber law to AI tooling | Enforce device law by function; require abstention |

Incident #5 is also the strongest single argument in the project for the dual-horizon method. In the incident-specific RCA matrix (Section 4), the EU rates PREVENTS on four of five root causes partly because Annex I imports the medical-device regime wholesale; on the fixed master baseline it also leads both horizons (34/48 technical, 16/16 normative) because oversight, transparency and redress are codified as market conditions. A single-horizon matrix would have obscured the fact that the EU's advantage here comes from **sectoral law carried in by reference**, not from the AI chapter alone.

---

## 7. Citation & Verification Status

Clause citations in this analysis were checked against the archived full texts in `evidence/text/`; see `evidence/clause-register.md` and `evidence/verification-report.md` for status, quotes and locators. ISO/IEC 42001 is excluded from scoring because its text is paywalled and not archived.

**Key dependency for the EU's RCA ratings.** The EU's prevention ratings in Section 4 rely partly on Annex I importing the Medical Device Regulation (MDR 2017/745) — confirm the transcription product would qualify as a medical device on its *intended purpose*, which is the contested point.

**Fact-verification tasks before publication**
1. Confirm the AP investigation's date, the vendor names, and the hallucination-rate figures (the ~1% / >13,000-segment study) against the primary reporting — these are currently reproduced from the project's incident record, not from the source article.
2. Confirm whether any regulator (FDA, MHRA, EU notified body, CDSCO) has issued a formal determination on clinical ASR transcription as a medical device; the "arbitrage" finding is strongest if a regulator has said so explicitly.
3. Note that the EU AI Act's high-risk obligations for Annex I devices apply from **2 August 2027**, so the framework is analysed as the standard that *should* apply, not one in force at the time of the 2024 reporting.
