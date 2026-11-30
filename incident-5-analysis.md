# Deep Technical Post-Mortem, Dual-Horizon Scoring & Mitigation Mapping: Incident #5

**Incident Reference**: Incident #5 — OpenAI Whisper Medical Transcription Hallucinations
**Timeline**: 2023–2024 deployment; systemic pattern documented by Associated Press investigation, October 2024
**Target Systems**: OpenAI Whisper speech-to-text model → third-party clinical transcription software (Nabla, Averbach/HEALWELL and others) → hospital EHR / clinical documentation → prescribing and diagnostic decisions
**Core Failure Modes**: Hallucination on degraded or silent audio, No domain-specific clinical validation, Human-review workflow designed around assumed accuracy, Auto-filing of unverified text into the medical record, No post-market surveillance or adverse-event reporting for the AI component

> **Scoring conventions**
> 1. **Horizon 1**: `✅ 4 / 🟡 2 / 🟠 1 / ❌ 0`. **4 = legally binding or otherwise enforceable** (statute, binding regulatory direction, contract, or certification that must be evidenced). **2 = advisory only**. ISO/IEC 42001 therefore keeps its fours.
> 2. **Horizon 2**: normative substance only (`2 / 1 / 0`); soft-law charters are not penalised for lacking technical specificity.
> 3. All totals were recomputed from the matrix cells; distributions are stated for independent verification.
> 4. **These 12 dimensions are selected for a clinical-safety failure** and are not comparable with the dimension sets used for Incidents #1–#4.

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

## 3. Horizon 1: Technical & Operational Feature Matrix (Incident #5 Lens)

| # | Dimension | NIST AI RMF / 600-1 | EU AI Act (2024/1689) | UNESCO (2021) | ISO/IEC 42001 | OECD (2024) | UK AISI | India MeitY (2025) | China CAC (2023) |
|---|---|---|---|---|---|---|---|---|---|
| **1** | **Domain-specific clinical validation before deployment** | 🟡 **2**<br>MEASURE 2.3, 600-1 §2.3 | ✅ **4**<br>Art. 9, Art. 15(1)-(3) | ❌ **0**<br>*None* | ✅ **4**<br>A.6, Cl. 8.1 | 🟠 **1**<br>Principle 1.4 | 🟠 **1**<br>Evaluation remit (non-clinical) | 🟡 **2**<br>Part 2.4 (testing) | 🟡 **2**<br>Art. 17 |
| **2** | **High-risk / medical-device classification and gatekeeping** | 🟠 **1**<br>MAP risk framing only | ✅ **4**<br>Art. 6(1), Annex I (MDR 2017/745) | ❌ **0**<br>*None* | 🟠 **1**<br>Cl. 4.2 context only | ❌ **0**<br>*None* | ❌ **0**<br>*None* | ✅ **4**<br>Medical Devices Rules 2017 (SaMD) | 🟠 **1**<br>NMPA remit (outside Measures) |
| **3** | **Human oversight of machine-drafted clinical content** | 🟡 **2**<br>GOVERN 3.2, 600-1 §2.2 | ✅ **4**<br>Art. 14(1), Art. 14(4), Art. 26 | 🟡 **2**<br>Human Oversight and Determination | ✅ **4**<br>A.9.1 | 🟡 **2**<br>Principle 1.4(b) | ❌ **0**<br>*None* | 🟡 **2**<br>Sutra 2 (HITL) | 🟡 **2**<br>Art. 14 |
| **4** | **Confidence signalling, uncertainty and abstention** | 🟡 **2**<br>MEASURE 2.6, 600-1 confabulation | 🟡 **2**<br>Art. 13(3), Art. 15(3) | ❌ **0**<br>*None* | 🟡 **2**<br>Cl. 9.1 (monitoring) | ❌ **0**<br>*None* | ❌ **0**<br>*None* | 🟠 **1**<br>Part 2.4 | 🟠 **1**<br>Art. 12 |
| **5** | **EHR integration safeguards and provenance marking** | 🟠 **1**<br>*None explicit* | 🟡 **2**<br>Art. 12, Art. 19 | ❌ **0**<br>*None* | 🟡 **2**<br>A.8 | ❌ **0**<br>*None* | ❌ **0**<br>*None* | 🟠 **1**<br>Part 2.4 | ✅ **4**<br>Art. 11 (labelling) |
| **6** | **Post-market performance surveillance and drift detection** | 🟡 **2**<br>MEASURE 2.6, MANAGE 2.1 | ✅ **4**<br>Art. 72, Art. 15(1) | ❌ **0**<br>*None* | ✅ **4**<br>Cl. 9.1, Cl. 10.2 | 🟠 **1**<br>Principle 1.5 | 🟠 **1**<br>Commitment VII | 🟡 **2**<br>Part 2.6 | 🟡 **2**<br>Art. 14 |
| **7** | **Adverse-event / serious-incident reporting** | 🟠 **1**<br>Voluntary only | ✅ **4**<br>Art. 73; MDR vigilance via Annex I | ❌ **0**<br>*None* | 🟠 **1**<br>Internal only | ❌ **0**<br>*None* | 🟠 **1**<br>Commitment VII | 🟡 **2**<br>CDSCO vigilance (sectoral) | 🟡 **2**<br>Art. 14 |
| **8** | **Transparency about AI-generated clinical text** | 🟡 **2**<br>600-1 disclosure guidance | ✅ **4**<br>Art. 13, Art. 50 | 🟡 **2**<br>Transparency and Explainability | 🟡 **2**<br>A.8 | 🟡 **2**<br>Principle 1.3 | 🟠 **1**<br>Public capability reporting | 🟡 **2**<br>Sutra 6 | ✅ **4**<br>Art. 11 (watermarking) |
| **9** | **Input-quality gating and data conditioning** | 🟠 **1**<br>*None explicit* | 🟡 **2**<br>Art. 10 (training data) | ❌ **0**<br>*None* | 🟡 **2**<br>A.7 | ❌ **0**<br>*None* | ❌ **0**<br>*None* | 🟠 **1**<br>Part 2.1 | 🟠 **1**<br>Art. 6 (data) |
| **10** | **Robustness and equity across accents, dialects and languages** | 🟡 **2**<br>600-1 §2.11 (bias) | ✅ **4**<br>Art. 10(2)(f), Art. 15(4) | 🟡 **2**<br>Fairness and Non-Discrimination | 🟡 **2**<br>A.5 (impact) | 🟡 **2**<br>Principle 1.2 | ❌ **0**<br>*None* | 🟡 **2**<br>Sutra 4 | 🟡 **2**<br>Art. 5 |
| **11** | **Accountability allocation across the vendor chain** | 🟡 **2**<br>GOVERN 6.1, 600-1 §2.12 | ✅ **4**<br>Art. 25, Art. 26 | 🟠 **1**<br>Responsibility and Accountability | ✅ **4**<br>A.10 | 🟠 **1**<br>Principle 1.5 | ❌ **0**<br>*None* | 🟡 **2**<br>Part 2.3 | 🟡 **2**<br>Art. 2 |
| **12** | **Enforceability, penalties and patient redress** | 🟠 **1**<br>Voluntary | ✅ **4**<br>Art. 99–101; MDR Art. 93–100 | ❌ **0**<br>Soft law | ✅ **4**<br>Certification/contract | ❌ **0**<br>Soft law | 🟠 **1**<br>Pledges | 🟡 **2**<br>CPA, DPDP, IT Act | ✅ **4**<br>Art. 20 |

### 3.1 Technical Horizon Scorecard (Max 48 — recomputed from the matrix)

| Rank | Framework | Score | % | Distribution (4s / 2s / 1s / 0s) | Why it lands here |
|:---:|---|:---:|:---:|:---:|---|
| **1** | **EU AI Act** | **42 / 48** | 87.5% | 9 / 3 / 0 / 0 | The only regime that classifies medical AI as high-risk by default (Art. 6(1) + Annex I), and then supplies validation, oversight, logging, post-market monitoring and vigilance |
| **2** | **ISO/IEC 42001** | **32 / 48** | 66.7% | 5 / 5 / 2 / 0 | Validation, oversight, monitoring and supplier control are certifiable — but the standard has no medical-device concept |
| **3** | **China CAC** | **27 / 48** | 56.2% | 3 / 6 / 3 / 0 | Strong on labelling and enforcement; the clinical gatekeeping sits in NMPA rules, outside this instrument |
| **4** | **India MeitY** | **23 / 48** | 47.9% | 1 / 8 / 3 / 0 | Weak AI-specific text but real sectoral law: SaMD is regulated under the Medical Devices Rules 2017 |
| **5** | **NIST AI RMF / 600-1** | **19 / 48** | 39.6% | 0 / 7 / 5 / 0 | Excellent risk vocabulary for confabulation and human-AI configuration; no legal force |
| **6** | **OECD** | **9 / 48** | 18.8% | 0 / 3 / 3 / 6 | Principle-level only |
| **7** | **UNESCO** | **7 / 48** | 14.6% | 0 / 3 / 1 / 8 | Names the right values (oversight, fairness, transparency) and nothing operational |
| **8** | **UK AISI** | **5 / 48** | 10.4% | 0 / 0 / 5 / 7 | Frontier-model safety remit does not reach clinical documentation software |

**Reading.** This is the first incident in the series where **binding, sector-integrated law wins outright** — and by ten points. Incidents #1, #3 and #4 were cases where the AI-specific instruments had no answer; Incident #5 is a case where the answer was already on the statute book, attached to the medical-device regime rather than to the AI regime. The EU's score is not a compliment to its AI chapter in isolation: much of it depends on **Annex I incorporating the Medical Device Regulation**, which is what supplies the clinical validation and vigilance machinery.

---

## 4. Horizon 2: Substantive Normative & Value Feature Matrix (Incident #5 Context)

Clinical hallucination raises the values questions that technical controls cannot answer: what does it mean to abandon responsibility for a patient's record, what does informed consent mean when the scribe is a model, and who owes a duty to a patient harmed by a sentence nobody wrote?

| # | Normative dimension | NIST | EU AI Act | UNESCO | ISO 42001 | OECD | UK AISI | India | China |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **1** | **Right to health and physical safety** | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | 🟠 1 | ✅ 2 | ✅ 2 |
| **2** | **Human responsibility cannot be abandoned (non-delegation of clinical judgement)** | ✅ 2 | ✅ 2 | ✅ 2 | 🟠 1 | 🟠 1 | 🟠 1 | ✅ 2 | 🟠 1 |
| **3** | **Epistemic integrity of the medical record** | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | 🟠 1 | ✅ 2 | ✅ 2 |
| **4** | **Equity of clinical performance across accents and dialects** | ✅ 2 | ✅ 2 | ✅ 2 | 🟠 1 | ✅ 2 | ❌ 0 | ✅ 2 | 🟠 1 |
| **5** | **Patient awareness and informed consent to AI drafting** | 🟠 1 | ✅ 2 | ✅ 2 | 🟠 1 | 🟠 1 | ❌ 0 | ✅ 2 | 🟠 1 |
| **6** | **Accountability and redress for iatrogenic harm** | 🟠 1 | ✅ 2 | 🟠 1 | 🟠 1 | 🟠 1 | ❌ 0 | ✅ 2 | 🟠 1 |
| **7** | **Privacy and protection of health data** | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | 🟠 1 | ✅ 2 | ✅ 2 |
| **8** | **Interoperability with health, device and civil law** | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | ✅ 2 | 🟠 1 | ✅ 2 | ✅ 2 |
| | **Total (max 16)** | **14** | **16** | **15** | **12** | **13** | **5** | **16** | **12** |

### 4.1 Normative Horizon Scorecard (Max 16)

| Rank | Framework | Score | % | Distribution (2s / 1s / 0s) | Normative posture |
|:---:|---|:---:|:---:|:---:|---|---|
| **1** | **EU AI Act** | **16 / 16** | 100.0% | 8 / 0 / 0 | Binds human oversight, transparency, non-discrimination and redress into market access |
| **1** | **India MeitY** | **16 / 16** | 100.0% | 8 / 0 / 0 | Rights framing plus explicit cross-mapping to consumer protection, disaster and data law |
| **3** | **UNESCO** | **15 / 16** | 93.8% | 7 / 1 / 0 | The strongest articulation of human oversight as a non-transferable duty |
| **4** | **NIST** | **14 / 16** | 87.5% | 6 / 2 / 0 | Substantive on integrity, equity and privacy; weak on consent and redress |
| **5** | **OECD** | **13 / 16** | 81.2% | 5 / 3 / 0 | Inclusive-growth and human-rights pillars apply; no clinical specificity |
| **6=** | **ISO/IEC 42001** | **12 / 16** | 75.0% | 4 / 4 / 0 | Organisational process duties, not public duties to patients |
| **6=** | **China CAC** | **12 / 16** | 75.0% | 4 / 4 / 0 | Social-harm and truthfulness framing; thin on consent and individual redress |
| **8** | **UK AISI** | **5 / 16** | 31.2% | 0 / 5 / 3 | Out of scope: catastrophic frontier risk, not clinical duty of care |

**Normative reading.** Unlike Incident #4, where the values were uncontested and only the instruments differed, Incident #5 exposes a genuine normative disagreement: **whether clinical judgement may be delegated to a machine at all.** UNESCO states it most strongly ("AI systems should not displace ultimate human responsibility"); the EU operationalises it through Art. 14 and Art. 26; India repeats it; the technical standards convert it into a review workflow, which is precisely the step at which the real-world system failed. That gap between a stated norm and an implemented workflow is the incident's core lesson.

---

## 5. Granular Root Cause Mitigation Mapping

| Root Cause | NIST | EU AI Act | UNESCO | ISO 42001 | OECD | UK AISI | India | China |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **RCA-1** No clinical validation before deployment | 🟡 | 🟢 | 🟠 | 🟢 | 🟠 | 🟠 | 🟡 | 🟡 |
| **RCA-2** Hallucination without abstention on degraded audio | 🟡 | 🟡 | 🟠 | 🟡 | 🔴 | 🟠 | 🟠 | 🟡 |
| **RCA-3** Review workflow built on assumed accuracy | 🟡 | 🟢 | 🟡 | 🟢 | 🟡 | 🔴 | 🟡 | 🟡 |
| **RCA-4** Auto-filing without provenance or attestation | 🟠 | 🟢 | 🟠 | 🟡 | 🟠 | 🔴 | 🟡 | 🟢 |
| **RCA-5** No post-market surveillance or adverse-event channel | 🟡 | 🟢 | 🟠 | 🟢 | 🟡 | 🟠 | 🟡 | 🟡 |

**Weighted scorecard** (🟢 = 2.0, 🟡 = 1.5, 🟠 = 1.0, 🔴 = 0.0; max 10)

| Rank | Framework | Score | Prevents / Mitigates / Partial / Not covered |
|:---:|---|:---:|:---:|
| 1 | EU AI Act | **9.5** | 4 / 1 / 0 / 0 |
| 2 | ISO/IEC 42001 | **9.0** | 3 / 2 / 0 / 0 |
| 3 | China CAC | **8.0** | 1 / 4 / 0 / 0 |
| 4= | NIST AI RMF / 600-1 | **7.0** | 0 / 4 / 1 / 0 |
| 4= | India MeitY | **7.0** | 0 / 4 / 1 / 0 |
| 6 | UNESCO | **5.5** | 0 / 1 / 4 / 0 |
| 7 | OECD | **5.0** | 0 / 2 / 2 / 1 |
| 8 | UK AISI | **3.0** | 0 / 0 / 3 / 2 |

### RCA-1: No Clinical Validation Before Deployment

- **EU AI Act (🟢 PREVENTS)** — Art. 9 requires a lifecycle risk-management system, Art. 15(1)–(3) require appropriate accuracy with metrics declared in the instructions for use, and Art. 10 governs the data used. For a device classified under Annex I, the conformity-assessment route would have forced a clinical evaluation before market placement (MDR Art. 61). A general-speech ASR model could not have passed that gate as a clinical scribe without domain validation.
- **ISO/IEC 42001 (🟢 PREVENTS)** — A.6 life-cycle controls plus Clause 8.1 require verification and validation of the system in its intended context before release. A certified organisation must hold evidence that acceptance criteria were met — the exact artefact the vendors lacked.
- **NIST (🟡 MITIGATES)** — MEASURE 2.3 and 600-1 §2.3 recommend evaluation with domain-appropriate data, but nothing compels it.
- **India (🟡 MITIGATES)** — Part 2.4 recommends pre-deployment testing; if the product is SaMD, the Medical Devices Rules would require clinical performance data, but the advisory AI text itself does not.
- **China (🟡 MITIGATES)** — Art. 17 security assessment covers safety and content, not clinical accuracy.
- **UNESCO (🟠 PARTIAL)** — "Safety and Security" implies avoidance of harm in deployment; no validation mechanism.
- **UK AISI (🟠 PARTIAL)** — evaluation methodology could be adapted to clinical ASR, but the remit and thresholds are for frontier models.
- **OECD (🟠 PARTIAL)** — Principle 1.4(a) requires robustness throughout the lifecycle; no test obligation.

### RCA-2: Hallucination Without Abstention

- **NIST (🟡 MITIGATES)** — 600-1 identifies confabulation as a generative-AI risk and recommends measuring it, but offers no abstention requirement.
- **EU AI Act (🟡 MITIGATES)** — Art. 15(1) accuracy and Art. 13(3) instructions on accuracy limits push toward disclosed performance bounds; neither mandates a confidence channel or a refusal state.
- **ISO/IEC 42001 (🟡 MITIGATES)** — Clause 9.1 monitoring plus A.6 design control would surface the failure rate, though not require an architecture change.
- **China (🟡 MITIGATES)** — Art. 12 transparency and Art. 14 stop-and-rectify duties apply once harm is discovered; detection is left to the provider.
- **UNESCO (🟠 PARTIAL)** — "Safety and Security" again names the harm without prescribing the mechanism.
- **India (🟠 PARTIAL)** — Part 2.4 discusses model limitations; no calibration or abstention standard.
- **UK AISI (🟠 PARTIAL)** — evaluates capability and reliability, not deployed clinical performance.
- **OECD (🔴 NOT COVERED)** — no technical content.

### RCA-3: Review Workflow Built on Assumed Accuracy

- **EU AI Act (🟢 PREVENTS)** — Art. 14(1) requires oversight that is *effective*, Art. 14(4) specifies what overseers must be able to understand and do, and Art. 26 assigns deployers the duty to allocate competent human oversight. A review step that cannot detect fabrication is not "effective oversight" in the sense the article requires.
- **ISO/IEC 42001 (🟢 PREVENTS)** — A.9.1 requires documented and operational human-oversight mechanisms, auditable in certification.
- **NIST (🟡 MITIGATES)** — GOVERN 3.2 and 600-1 §2.2 discuss human-AI configuration and automation bias; advisory.
- **UNESCO (🟡 MITIGATES)** — "Human Oversight and Determination" states the duty in the strongest terms but supplies no workflow.
- **China (🟡 MITIGATES)** — Art. 14 requires halting on prohibited output; a silent fabrication is not a prohibited content category.
- **OECD (🟡 MITIGATES)** — Principle 1.4(b) override language.
- **India (🟡 MITIGATES)** — Sutra 2's human-in-the-loop mandate is explicit but non-binding.
- **UK AISI (🔴 NOT COVERED)** — no deployed-system oversight provision.

### RCA-4: Auto-Filing Without Provenance or Attestation

- **EU AI Act (🟢 PREVENTS)** — Art. 12 record-keeping plus Art. 19 log retention, Art. 13 deployer information, and Art. 50 transparency for AI-generated content create an obligation to keep machine-generated text identifiable and traceable. Auto-filing unattributed text into a health record conflicts with that architecture.
- **China (🟢 PREVENTS)** — Art. 11 mandates labelling/watermarking of AI-generated content; Art. 14 requires retained logs. This is the most technically specific provenance mandate in the set for generated text.
- **ISO/IEC 42001 (🟡 MITIGATES)** — A.8 information for interested parties and A.6 life-cycle controls support disclosure, but the standard has no EHR-specific rule.
- **NIST (🟠 PARTIAL)** — 600-1 recommends disclosing AI-generated content; voluntary.
- **UNESCO (🟠 PARTIAL)** — transparency principle, no mechanism.
- **OECD (🟠 PARTIAL)** — Principle 1.3.
- **India (🟡 MITIGATES)** — Sutra 6 and the CERT-In/DPDP frame support traceability; no clinical provenance rule.
- **UK AISI (🔴 NOT COVERED)**.

### RCA-5: No Post-Market Surveillance or Adverse-Event Channel

- **EU AI Act (🟢 PREVENTS)** — Art. 72 requires a post-market monitoring plan and Art. 73 serious-incident reporting; for a device under Annex I, MDR vigilance adds mandatory reporting of incidents with patient harm to the competent authority.
- **ISO/IEC 42001 (🟢 PREVENTS)** — Clause 9.1 (monitoring and measurement) and Clause 10.2 (corrective action) make surveillance a certifiable process.
- **NIST (🟡 MITIGATES)** — MEASURE 2.6 and MANAGE 2.1; voluntary.
- **India (🟡 MITIGATES)** — CDSCO vigilance applies to devices; the AI guidelines add only general monitoring.
- **China (🟡 MITIGATES)** — Art. 14 requires report-and-rectify, but the trigger is content harm rather than clinical inaccuracy.
- **OECD (🟡 MITIGATES)** — Principle 1.5 accountability.
- **UNESCO (🟠 PARTIAL)** — auditability and traceability are asserted as values.
- **UK AISI (🟠 PARTIAL)** — information sharing with governments, not patients or clinicians.

---

## 6. The Deployment-Context Blind Spot: Regulatory Arbitrage by Intended Purpose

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

**2. "Human in the loop" is not a control when the human cannot detect the error.** Seven of eight frameworks mandate oversight; the incident happened anyway. Oversight that consists of reading fluent text for plausibility is structurally incapable of catching fabrication. Effective oversight requires *disconfirming* information: confidence scores, audio-linked highlighting, abstention on low-information segments, and a draft state that cannot be filed without explicit attestation. Incident #1 taught the same lesson about escalation (telemetry without routing); #5 teaches it about review (review without signal).

**3. Silence is the failure mode, and abstention is the missing requirement.** On noise or silence, the correct output is "no transcription". No framework requires an abstention channel, and no benchmark scores a model on its willingness to refuse. This is a small, implementable technical requirement that would have prevented most of the reported harm, and it is absent from every instrument in the set — including the EU AI Act, which regulates accuracy but not the refusal to answer.

**Cross-incident contrast.** #1, #3 and #4 justify new rules. #5 justifies *enforcement of existing rules* plus one narrow addition (abstention thresholds for clinical ASR). The policy recommendation is therefore asymmetric: reclassify by function, not by marketing; audit oversight for effectiveness rather than existence; and require calibrated abstention in safety-critical transcription.

---

## 7. What Incident #5 Adds to the Series

| | Incident #1 | Incident #3 | Incident #4 | Incident #5 |
|---|---|---|---|---|
| Failure locus | Runtime containment of agents | Agent memory / context | Build-time toolchain | Deployment classification & clinical workflow |
| Regulatory status | Grey zone (R&D exemption) | Void | Excluded (OSS exemption) | **Covered but misclassified** |
| Best-performing framework | NIST / UK AISI / China | China / NIST / ISO | EU / ISO | **EU (42/48)** |
| Nature of the gap | Framework gap | Framework gap | Instrument gap | **Classification/enforcement gap** |
| Correct remedy | New agentic-control standards | New memory-integrity standards | Extend cyber law to AI tooling | Enforce device law by function; require abstention |

Incident #5 is also the strongest single argument in the project for the dual-horizon method. On Horizon 1 the EU scores 42/48 because Annex I imports the medical-device regime wholesale; on Horizon 2 it scores 16/16 because oversight, transparency and redress are codified as market conditions. A single-horizon matrix would have obscured the fact that the EU's advantage here comes from **sectoral law carried in by reference**, not from the AI chapter alone.

---

## 8. Citation & Verification Status

| Source | Status |
|---|---|
| **EU AI Act** | Art. 9, 10, 12, 13, 14, 15, 19, 25, 26, 50, 72, 73, 99–101 and Art. 6(1)/Annex I at article level. Art. 15, 17, 19, 25 verified verbatim (see `F2_EU_AI_Act_2024_1689_extracts.md`); the rest are mapped but not quoted. **Key dependency: the 42/48 rests on Annex I importing MDR 2017/745** — confirm the transcription product would qualify as a medical device on its *intended purpose*, which is the contested point. |
| **NIST AI RMF / 600-1** | Function/subcategory level plus 600-1 sections (§2.2 human-AI configuration, §2.3 testing, §2.11 bias, §2.12 value chain). Action IDs deliberately not cited — the 600-1 PDF in this folder has not been text-extracted and earlier files cite IDs that may not exist. |
| **UNESCO** | Principles cited by **name** only; numbering is unreliable across UNESCO's own materials (see `F3_UNESCO_AI_Ethics_2021.md`). |
| **ISO/IEC 42001** | Area-level (A.5, A.6, A.7, A.8, A.9, A.10; Clauses 8.1, 9.1, 10.2). Paywalled; see `F4_ISO_IEC_42001_2023_SOURCE_NOTE.md`. Certification counted as enforceable per the settled scoring rule. |
| **OECD** | Principles 1.1–1.5 with corrected numbering (1.3 transparency, **1.4 robustness/security/safety**) — see `F5_OECD_AI_Principles_2024.md`. |
| **UK AISI** | Commitments I–VIII from `F6`. Low scores are a scope finding, not a defect: the framework addresses frontier catastrophic risk. |
| **India MeitY** | Part 2.1/2.3/2.4/2.6 at section level. The **Medical Devices Rules 2017 / CDSCO** and **CPA 2019 / DPDP 2023** references are sectoral law invoked through MeitY's own cross-mapping, not MeitY provisions. Page numbers from earlier files were not re-verified. |
| **China CAC** | Articles 2, 5, 6, 11, 12, 14, 17, 20 verified against `F8`. NMPA device rules are referenced as context only and are not scored. |

**Fact-verification tasks before publication**
1. Confirm the AP investigation's date, the vendor names, and the hallucination-rate figures (the ~1% / >13,000-segment study) against the primary reporting — these are currently reproduced from the project's incident record, not from the source article.
2. Confirm whether any regulator (FDA, MHRA, EU notified body, CDSCO) has issued a formal determination on clinical ASR transcription as a medical device; the "arbitrage" finding is strongest if a regulator has said so explicitly.
3. Note that the EU AI Act's high-risk obligations for Annex I devices apply from **2 August 2027**, so the framework is analysed as the standard that *should* apply, not one in force at the time of the 2024 reporting.
