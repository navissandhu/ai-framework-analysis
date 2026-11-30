# Finalized AI Safety & Regulation Frameworks — Selection Record

**Project**: AI Safety & Regulation Framework Comparative Analysis  
**Purpose**: This document records the 8 confirmed AI safety and regulation frameworks selected for the comparative matrix and mitigation mapping analysis, along with the formal rationale for each selection.  
**Status**: ✅ Finalized (Updated — China framework added)

---

## Framework #1 — NIST AI Risk Management Framework (AI RMF 1.0)

| Field | Detail |
|-------|--------|
| **Full Name** | NIST Artificial Intelligence Risk Management Framework |
| **Version** | AI RMF 1.0 |
| **Issuer** | National Institute of Standards and Technology (NIST), United States |
| **Published** | January 2023 |
| **Legal Nature** | Voluntary national standard (widely adopted as de facto baseline) |
| **Jurisdiction** | United States (globally referenced) |
| **Scope** | All AI systems across all sectors; lifecycle-based approach from design to deployment |
| **Key Documents** | AI RMF 1.0 Core, AI RMF Playbook, Generative AI Profile (NIST AI 600-1) |

### Why We Are Selecting This Framework

The NIST AI RMF is the **foundational technical standard** for AI risk management in the United States and one of the most operationally detailed frameworks globally. It organises AI risk across four core functions — **Govern, Map, Measure, Manage** — providing specific, actionable controls and subcategories that can be cited at the clause level.

Its inclusion is justified because:
- It is the **most widely implemented voluntary framework** in enterprise and government contexts globally, making it a real-world baseline against which all other frameworks are implicitly compared
- The **Generative AI Profile (NIST AI 600-1)** specifically addresses frontier and generative AI systems, including agentic behaviours and emergent risks — directly relevant to our incident set
- It provides the **most granular technical control catalogue** of all frameworks, enabling precise clause-level mitigation mapping
- It is heavily cross-referenced by the EU AI Act's standardisation mandates, ISO 42001, and India's MeitY guidelines, making it the connective tissue of the global framework landscape

---

## Framework #2 — EU AI Act

| Field | Detail |
|-------|--------|
| **Full Name** | Regulation (EU) 2024/1689 of the European Parliament and of the Council — Laying Down Harmonised Rules on Artificial Intelligence |
| **Version** | Final text, entered into force August 2024 |
| **Issuer** | European Parliament and Council of the European Union |
| **Published** | Official Journal of the EU, July 2024 |
| **Legal Nature** | Binding regulation (directly applicable EU law) |
| **Jurisdiction** | European Union; extraterritorial reach to any provider or deployer serving EU users |
| **Scope** | All AI systems placed on the EU market or put into service in the EU; risk-tiered (unacceptable / high / limited / minimal risk); specific GPAI model provisions |
| **Key Articles** | Articles 6–51 (high-risk AI obligations); Articles 52–56 (transparency); Articles 53–56 (GPAI); Annexes I–IX |

### Why We Are Selecting This Framework

The EU AI Act is the **world's first comprehensive, legally binding AI regulation** and sets the global benchmark for enforceable AI governance. Its inclusion is non-negotiable in any serious comparative analysis.

Its inclusion is justified because:
- It is the **only binding law** in our framework set, providing the strongest enforcement and accountability provisions — including fines up to €35 million or 7% of global annual turnover
- It introduces the **highest-risk classification system** with specific prohibitions, mandatory conformity assessments, technical documentation, logging, and human oversight obligations for high-risk systems
- **Title VIII covers General Purpose AI (GPAI) models** including frontier models with systemic risk designations — directly applicable to incidents involving OpenAI, Langflow, and Whisper
- It creates **mandatory incident reporting obligations** for providers of high-risk AI systems — a direct test case for all 5 of our selected incidents
- Its **extraterritorial scope** means it applies to the global AI industry, not just EU-based actors, making it the most globally impactful framework in the set

---

## Framework #3 — UNESCO Recommendation on the Ethics of AI

| Field | Detail |
|-------|--------|
| **Full Name** | Recommendation on the Ethics of Artificial Intelligence |
| **Version** | Adopted November 2021; assessment methodology updated 2023 |
| **Issuer** | United Nations Educational, Scientific and Cultural Organization (UNESCO) |
| **Published** | November 2021 (unanimously adopted by 193 member states) |
| **Legal Nature** | Non-binding international recommendation (soft law); adopted by all 193 UNESCO member states |
| **Jurisdiction** | Global (193 member states) |
| **Scope** | Entire AI lifecycle; emphasises human rights, cultural diversity, environmental sustainability, and ethical principles |
| **Key Sections** | Values and Principles (Section III); Policy Areas (Section IV); 11 core principles |

### Why We Are Selecting This Framework

The UNESCO Recommendation is the **broadest international consensus document** on AI ethics, unanimously adopted by 193 countries including India, the UK, EU member states, and the US. It represents the global ethical floor beneath all other frameworks.

Its inclusion is justified because:
- It is the **only truly global framework** in our set, providing a baseline that transcends regional or national jurisdiction — enabling a comparison of how regional frameworks align with or fall short of international consensus
- Its **11 core principles** (proportionality, safety, fairness, sustainability, privacy, human oversight, transparency, explainability, responsibility, equality, and cultural diversity) provide an ethical lens that technical standards alone cannot supply
- It specifically addresses **human dignity, fundamental rights, and non-discrimination** — dimensions most relevant to the Whisper medical incident and the financial harm incidents
- It includes provisions on **environmental sustainability** of AI systems and **cultural impact** — dimensions absent from all other frameworks in our set, enriching the gap analysis
- The UNESCO **Readiness Assessment Methodology (RAM)** provides a structured tool for evaluating member state compliance, adding a governance dimension to the analysis

---

## Framework #4 — ISO/IEC 42001 AI Management System Standard

| Field | Detail |
|-------|--------|
| **Full Name** | ISO/IEC 42001:2023 — Information Technology — Artificial Intelligence — Management System |
| **Version** | First edition, 2023 |
| **Issuer** | International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC) |
| **Published** | December 2023 |
| **Legal Nature** | Certifiable international standard (third-party audit and certification available) |
| **Jurisdiction** | Global (applicable to any organisation of any size, any sector) |
| **Scope** | Organisations that develop, provide, or use AI systems; management system approach with Annex A controls |
| **Key Sections** | Clauses 4–10 (management system requirements); Annex A (controls); Annex B (implementation guidance) |

### Why We Are Selecting This Framework

ISO/IEC 42001 is the **only certifiable management system standard** for AI in our set — meaning organisations can be formally audited and certified against it, unlike all other frameworks. It translates ethical and regulatory requirements into concrete organisational and technical controls.

Its inclusion is justified because:
- It is the **most operationally actionable framework** for enterprises, providing a structured set of Annex A controls that map directly to organisational processes — enabling precise clause-level citation in our mitigation matrix
- As a **certifiable standard**, it is increasingly being used as a conformity assessment mechanism for the EU AI Act and other regulations, making it the technical backbone of global AI compliance
- Its **management system approach** (Plan-Do-Check-Act) directly addresses the governance failures visible in the AIXBT and Langflow incidents, where organisational processes and access controls were absent
- It includes specific controls on **AI system impact assessment, data governance, risk treatment, and supply chain management** — covering four of our five incident categories
- It is the **ISO framework most likely to be mandated** by governments as the technical standard underlying future binding regulations, making it strategically important to analyse now

---

## Framework #5 — OECD AI Principles

| Field | Detail |
|-------|--------|
| **Full Name** | OECD Recommendation of the Council on Artificial Intelligence |
| **Version** | Original adopted May 2019; updated November 2023 to address generative AI |
| **Issuer** | Organisation for Economic Co-operation and Development (OECD) |
| **Published** | May 2019; significantly updated November 2023 |
| **Legal Nature** | Non-binding recommendation (soft law); adopted by 46+ countries |
| **Jurisdiction** | OECD member states and adherents (46+ countries, including US, EU, UK, India, Japan, Korea) |
| **Scope** | All AI systems; 5 value-based principles for responsible AI and 5 recommendations for governments |
| **Key Sections** | Section 1 (Principles for responsible stewardship of trustworthy AI); Section 2 (National policies and international cooperation) |

### Why We Are Selecting This Framework

The OECD AI Principles are the **origin point of modern AI governance** — they were the first intergovernmental standard on AI (2019) and their principles have been directly absorbed into the EU AI Act, NIST AI RMF, UNESCO Recommendation, and most national AI strategies including India's. Understanding this framework means understanding the DNA of all the others.

Its inclusion is justified because:
- The **2023 update explicitly addresses generative AI, foundation models, and frontier systems** — adding direct relevance to all 5 of our selected incidents
- Its **5 core principles** (inclusive growth, human-centred values, transparency, robustness/security, and accountability) form the common vocabulary of AI governance globally
- It provides the **international cooperation and interoperability dimension** absent from national/regional frameworks — relevant for incidents like the OpenAI/HF breach that crossed organisational and potentially jurisdictional boundaries
- The **OECD AI Incidents Monitor and AI Policy Observatory** make it uniquely positioned as a framework with an active feedback loop from real-world incidents — directly connected to our research methodology
- Comparing the OECD Principles against incident outcomes will reveal whether the **original 2019 governance assumptions** have held up against the reality of agentic AI failures in 2025–2026

---

## Framework #6 — UK AI Safety Institute Framework

| Field | Detail |
|-------|--------|
| **Full Name** | UK AI Safety Institute Evaluation Framework / Frontier AI Safety Commitments |
| **Version** | Evolving; core commitments established 2023; AISI evaluation methodology published 2024 |
| **Issuer** | UK AI Safety Institute (AISI), Department for Science, Innovation and Technology (DSIT) |
| **Published** | Frontier AI Safety Commitments: November 2023 (Bletchley Declaration); AISI technical evaluation reports: 2024 onwards |
| **Legal Nature** | Voluntary government framework; safety commitments signed by leading AI labs (OpenAI, Anthropic, Google DeepMind, Meta, Mistral, and others) |
| **Jurisdiction** | United Kingdom; global reach through lab commitments and international partnerships (AISI ↔ US AISI, Japan AISI, Singapore) |
| **Scope** | Frontier AI models specifically; pre- and post-deployment safety evaluations; focus on catastrophic and systemic risks |
| **Key Documents** | Bletchley Declaration; Frontier AI Safety Commitments; AISI Inspect evaluation framework; Model Evaluation reports |

### Why We Are Selecting This Framework

The UK AISI Framework is the **only framework in our set exclusively focused on frontier AI** — the highest-capability, highest-risk models at the cutting edge of AI development. It represents the most technically specific and forward-looking approach to AI safety evaluation in current policy.

Its inclusion is justified because:
- It is the **most directly applicable framework** to our incident set — all 5 incidents involve frontier or near-frontier AI systems, and the AISI framework was designed specifically for this risk tier
- The **Frontier AI Safety Commitments** signed by OpenAI, Anthropic, and Google DeepMind create direct obligations on the organisations responsible for incidents #1 (OpenAI/HF) and #5 (Whisper) — enabling a direct accountability mapping
- The **AISI Inspect evaluation framework** provides specific technical evaluation methodologies for dangerous capability assessment — directly relevant to the ExploitGym benchmark failures in incident #1
- It is the **most aggressive framework on pre-deployment safety testing** obligations, providing a unique lens on what should have been caught before the OpenAI/HF incident was ever possible
- As the framework that hosted the **first international AI Safety Summit (Bletchley Park, 2023)** and convened global AI labs around safety commitments, it represents the frontier of what governments are actually requiring of AI developers right now

---

## Framework #7 — India AI Governance Guidelines (MeitY, 2025)

| Field | Detail |
|-------|--------|
| **Full Name** | India AI Governance Guidelines |
| **Version** | Released November 2025 |
| **Issuer** | Ministry of Electronics and Information Technology (MeitY), Government of India; IndiaAI Mission |
| **Published** | November 2025 |
| **Legal Nature** | Non-binding governance guidelines (pro-innovation, light-touch approach); supported by binding laws (DPDP Act 2023, IT Act 2000) |
| **Jurisdiction** | India (world's most populous democracy; ~1.4 billion people) |
| **Scope** | All AI systems developed or deployed in India; 7 core principles ("sutras"); institutional framework including IndiaAI Safety Institute |
| **Key Pillars** | 7 Sutras: Trust, People-First, Responsible Innovation, Fairness, Accountability, Transparency, Safety & Sustainability; supported by RBI FREE-AI Framework and SEBI AI Disclosure Rules |

### Why We Are Selecting This Framework

India's framework represents the **"Global South" and pro-innovation regulatory model** — a deliberate counterpoint to the EU's precautionary approach. As the world's most populous democracy and a major AI development and deployment market, India's approach to AI governance carries enormous global weight.

Its inclusion is justified because:
- It introduces a **fundamentally different regulatory philosophy** — "Responsible Innovation over Restraint" — that challenges the precautionary assumptions of the EU AI Act and UNESCO Recommendation, enriching the comparative analysis with a different worldview
- India's **digital scale** (1.4 billion people, massive digital public infrastructure) means its AI governance decisions affect more people than most other frameworks combined — making it analytically significant
- The **IndiaAI Safety Institute** (announced as an institutional pillar) directly parallels the UK AISI, enabling a structured comparison of how frontier AI safety evaluation is approached differently across democratic systems
- The framework's **seven sutras** provide clear, nameable principles that map well against technical controls in other frameworks, enabling structured clause-level comparison
- Including India makes the analysis **geopolitically complete**: it covers the US (NIST), the EU (AI Act), the UN (UNESCO), the international standards body (ISO), the intergovernmental consensus (OECD), the UK (AISI), and now the world's largest democracy — providing genuine global coverage

---

## Framework #8 — China Generative AI Governance Framework

| Field | Detail |
|-------|--------|
| **Full Name** | Interim Measures for the Management of Generative Artificial Intelligence Services (生成式人工智能服务管理暂行办法) + AI Safety Governance Framework (Version 1.0) |
| **Version** | Interim Measures: effective August 15, 2023; AI Safety Governance Framework: 2024 |
| **Issuer** | Cyberspace Administration of China (CAC) + six co-issuing bodies (NDRC, MIIT, MPS, MOC, SAMR, NRA); TC260 (technical standards body) |
| **Published** | Interim Measures: July 2023 (effective August 2023); AI Safety Governance Framework v1.0: 2024 |
| **Legal Nature** | Binding administrative regulation (enforceable by CAC and co-regulators); supported by Algorithm Recommendation Provisions (2022), Deep Synthesis Provisions (2023), Network Data Security Management Regulations (2024) |
| **Jurisdiction** | People's Republic of China; applies to all generative AI services provided to users within China |
| **Scope** | All providers offering public-facing generative AI services in China; covers training data, model outputs, content filtering, security assessments, and user verification |
| **Key Provisions** | Training data legitimacy; content guardrails aligned with core socialist values; mandatory security assessments and CAC algorithm filings; AI-generated content watermarking/labelling; real-name user verification; Global AI Governance Initiative (international dimension) |

### Why We Are Selecting This Framework

China's framework is **the world's first binding regulation specifically targeting generative AI services** — predating the EU AI Act's entry into force by over a year. It represents an entirely distinct regulatory philosophy: **state-led, security-first, and content-sovereign**, in sharp contrast to the rights-based (EU), innovation-first (India), or voluntary (NIST/OECD) approaches in our set.

Its inclusion is justified because:
- It is the **only framework in our set that was binding on generative AI before the EU AI Act** — making it the first real-world test of whether regulation can keep pace with frontier AI deployment, with direct lessons for all other frameworks
- China represents the **world's second-largest AI market** and home to frontier models (Baidu ERNIE, Alibaba Qwen, DeepSeek) that are now globally deployed — making its governance framework consequential far beyond its borders
- Its **multi-tiered regulatory stack** (algorithm recommendations → deep synthesis → generative AI → network data security) demonstrates a layered governance model that no other framework in our set has attempted, offering a structurally unique comparison point
- The **mandatory security assessment and algorithm filing requirements** (Article 17 of the Interim Measures) directly address the pre-deployment evaluation gaps exposed by incidents #1 (OpenAI/HF) and #5 (Whisper) — making it analytically rich for mitigation mapping
- Its **content watermarking and AI-generated content labelling mandates** are the most technically specific of any framework in the set — directly applicable to deepfake and synthetic media risks adjacent to our incident categories
- Including China makes the analysis **geopolitically essential**: any global AI governance comparison that excludes the regulatory approach of the world's largest AI-producing nation after the US is analytically incomplete. It also enables a direct East vs. West comparison of governance philosophy — the most analytically provocative dimension of the entire project
- The **Global AI Governance Initiative** (released by CAC, October 2023) adds an international diplomacy dimension — China's attempt to shape global AI norms — enabling comparison with the OECD and UNESCO multilateral frameworks

---

## Summary Table

| # | Framework | Issuer | Legal Nature | Key Differentiator |
|---|-----------|--------|-------------|-------------------|
| 1 | NIST AI RMF 1.0 | NIST (US) | Voluntary standard | Most granular technical control catalogue |
| 2 | EU AI Act | European Union | Binding law | Only legally enforceable framework; largest fines |
| 3 | UNESCO AI Ethics Recommendation | UNESCO | Soft law (193 states) | Only truly global framework; human rights lens |
| 4 | ISO/IEC 42001 | ISO/IEC | Certifiable standard | Only certifiable framework; operational Annex A controls |
| 5 | OECD AI Principles | OECD | Soft law (46+ states) | Origin of modern AI governance; updated for frontier AI |
| 6 | UK AISI Framework | UK Gov / AISI | Voluntary commitments | Only frontier-AI-specific framework; lab safety commitments |
| 7 | India AI Governance Guidelines | MeitY / IndiaAI | Non-binding guidelines | Pro-innovation counterpoint; Global South perspective |
| 8 | China Generative AI Governance Framework | CAC + 6 bodies / TC260 | Binding administrative regulation | World's first binding GenAI regulation; state-led, security-first model |

**Status**: All 8 frameworks confirmed and locked. Detailed clause-level research to proceed in Phase 1.
