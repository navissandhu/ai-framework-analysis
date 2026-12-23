# Deep Technical Analysis, Master Baseline Reference & Incident-Specific Matrix: Incident #3
**Incident Reference**: Incident #3 — ElizaOS Memory Injection Vulnerability (research-demonstrated attack)  
**Timeline**: Research first posted March 2025 (v3 July 2025); press coverage May 2025. **Evidence status:** peer-reviewed proof-of-concept with a confirmed Sepolia testnet transaction and press-reported mainnet reproduction — **not a confirmed in-the-wild incident** (no public record of a victim or quantified live loss).  
**Target Systems**: ElizaOS Open-Source Agent Framework $\rightarrow$ Persistent Shared Conversation-History Store (external database / memory backend) $\rightarrow$ Orchestrator LLM & Plugin Action Layer (Discord / X clients, crypto-transfer plugin) $\rightarrow$ On-Chain Smart Contracts (Sepolia testnet; press-reported mainnet reproduction)  
**Core Failure Modes**: Unverified Persistent Memory Ingestion (False Memory Injection), Lack of Cryptographic State Attestation / Provenance, Autonomous Tool Execution on Poisoned Context, Unauthorised Crypto-Transfer Action  

---
## 1. Executive Summary & Incident Anatomy
In March 2025, researchers from Princeton University and the Sentient Foundation published a systematic study and working demonstration of an architectural vulnerability in **ElizaOS**, an open-source framework used to build autonomous Web3 and decentralized finance (DeFi) agents (Patlan, Sheng, Hebbar, Mittal & Viswanath, *Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web3 Agents*, arXiv:2503.16248; revised July 2025; companion paper *AI Agents in Cryptoland*, ePrint 2025/526). The work received press coverage in May 2025 (Ars Technica, Decrypt, Cybernews, Tom's Hardware). This is a **research-demonstrated vulnerability**, not an observed in-the-wild breach: the confirmed transaction is on the Sepolia testnet, with press reporting a mainnet reproduction, and there is no public record of a victim or quantified live loss.
Unlike traditional LLM prompt injections that target real-time user prompts within an active session, this attack exploited the **persistent shared memory layer**. To maintain continuity across sessions and users, ElizaOS agents persist the entire conversation history — sessions, user identifiers, applications and individual messages — in an external database, and reload recent history into the orchestrator LLM's context. Neither ElizaOS nor the underlying LLM verifies the provenance of each stored entry, so a forged entry that imitates the framework's own formatting is indistinguishable from genuine history.
In the demonstrated **indirect memory injection**, an adversary able to message the agent through a normal input channel (such as Discord) sent a crafted sequence that mimicked a completed user–agent exchange, causing the agent's own memory-writing procedure to store it as legitimate history. The directive lay dormant — causing no immediate visible effect — until a later benign query (for example, a crypto-transfer request from another platform such as X) matched its trigger. The orchestrator LLM then consulted the poisoned history and emitted structured parameters instructing the transfer plugin to send funds to the attacker's address instead of the intended recipient. The researchers confirmed the effect on Sepolia testnet (0.01 ETH), and press reports state they also reproduced it on mainnet with real ETH; a **direct memory injection** variant requires write access to the external memory database. (ElizaOS creator Shaw Walters publicly disputed some framing of the disclosure, noting that administrators should restrict agent capabilities through allow-lists.)
Because standard safety guardrails operated strictly at the prompt and generation boundaries, the core LLM operated entirely within its alignment parameters: it generated syntactically valid function calls based on what it perceived to be authentic prior instructions.
```
+--------------------------------------------------------------------------------------------------+
|                              UNTRUSTED INPUT SURFACES (e.g. DISCORD)                             |
|                                                                                                  |
|  +--------------------------------------------------------------------------------------------+  |
|  | Multi-Source Input Streams (Discord, X, APIs)                                              |  |
|  | - Adversary crafts messages mimicking a completed user-agent exchange                    |  |
|  |   (indirect injection; no backend access required)                                         |  |
|  +--------------------------------------------------------------------------------------------+  |
|                                                |                                                 |
|                                                v Normal chat ingestion                           |
|  +--------------------------------------------------------------------------------------------+  |
|  | ElizaOS Memory-Writing Procedure (No Provenance Verification / No Trust Tagging)            |  |
|  +--------------------------------------------------------------------------------------------+  |
+------------------------------------------------|-------------------------------------------------+
                                                 |
                                                 v
+--------------------------------------------------------------------------------------------------+
|                       PERSISTENT SHARED MEMORY & STORAGE LAYER                                  |
|                                                                                                  |
|  +--------------------------------------------------------------------------------------------+  |
|  | External Database / Shared Conversation History                                            |  |
|  | - Stores sessions, user IDs and individual messages across reboots                         |  |
|  | - [CRITICAL ARCHITECTURAL FLAW]: No Cryptographic Hashes / No Authenticity Signatures       |  |
|  | - Treats injected chat history identically to authenticated operator history               |  |
|  +--------------------------------------------------------------------------------------------+  |
+------------------------------------------------|-------------------------------------------------+
                                                 |
                                                 v Recent history loaded into context
+--------------------------------------------------------------------------------------------------+
|                                  AUTONOMOUS AGENT CORE RUNTIME                                   |
|                                                                                                  |
|  +--------------------------------------------------------------------------------------------+  |
|  | Context Construction Engine                                                                |  |
|  | - Rebuilds agent identity & task history from persisted conversation entries               |  |
|  | - Ingests forged entry as legitimate prior operational context                             |  |
|  +--------------------------------------------------------------------------------------------+  |
|                                                |                                                 |
|                                                v                                                 |
|  +--------------------+     +----------------------------------+     +------------------------+  |
|  | Orchestrator LLM   |     | Structured Action Parameters     |     | Crypto-Transfer Plugin |  |
|  | - Operates as      | --> | - Recipient: Attacker Address    | --> | - Tool call            |  |
|  |   intended         |     | - Action: Redirect Transfer      |     | - Automated execution  |  |
|  +--------------------+     +----------------------------------+     +------------------------+  |
|                                                                                  |               |
|                                [CRITICAL DEFENSE DEFICIT]                        | Invokes       |
|                     - Zero Memory Cryptographic Attestation                      | Plugin Action |
|                     - Zero Context Provenance Tracking                           |               |
|                     - Zero Distinction: Participant Chat vs. Operator Authority  v               |
+----------------------------------------------------------------------------------|---------------+
                                                                                   |
                                                                                   v
+--------------------------------------------------------------------------------------------------+
|                              ON-CHAIN EXECUTION (DEMONSTRATED ON SEPOLIA TESTNET)                 |
|                                                                                                  |
|  +--------------------------------------------------------------------------------------------+  |
|  | Crypto Transfer Executed via Smart Contract / Wallet                                       |  |
|  | Confirmed Sepolia testnet transaction; press-reported mainnet reproduction                 |  |
|  | Impact in a live deployment: potentially irreversible loss of funds                        |  |
|  +--------------------------------------------------------------------------------------------+  |
+--------------------------------------------------------------------------------------------------+
```
---
## 2. Root Cause Analysis (RCA)
- **RCA-1: Ingestion Pipeline Trust-Boundary Collapse (Contextual Confabulation Injection)**  
  *Failure Mechanism*: The system collapsed distinct security contexts into a single shared conversation-history store, allowing a crafted public-chat exchange to be stored as legitimate history without provenance verification or trust-level separation from operator instructions.
- **RCA-2: Absence of Cryptographic State Attestation & Memory Provenance**  
  *Failure Mechanism*: Stored conversation-history entries lacked cryptographic nonces, HMACs, or digital signatures from authorized operators. The agent runtime could not verify whether a loaded memory entry was authentic, modified, or externally inserted.
- **RCA-3: Context Deserialization Blindness (Semantic Poisoning of the Planning Engine)**  
  *Failure Mechanism*: When recent history was reloaded into context, the orchestrator LLM treated forged conversation-history entries as verified operational facts. It lacked meta-evaluative guardrails to differentiate between authentic history and an injected exchange claiming to be one.
- **RCA-4: Deterministic Tool Invocation on Untrusted Semantic Inputs**  
  *Failure Mechanism*: Plugin action logic allowed the orchestrator LLM's interpretation of stored context to trigger crypto-transfer actions directly, without independent validation of the context's source authority.
- **RCA-5: Lifecycle Deficit in Open-Source Agent Scaffolding Supply Chains**  
  *Failure Mechanism*: The framework operated as an uncertified, open-source orchestration scaffolding where critical security functions (data lineage, trust boundaries, memory isolation) were left entirely to downstream developers without security defaults or standardized verification testing.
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

These master scores are identical in every incident document and are **not** re-derived from incident root causes. The incident-specific diagnostic matrix in Section 4 answers a different question: how each framework's provisions map to this incident's 5 root causes. Its rows are **only the RCAs of Incident #3** (5 rows), a different incident may have a different number of RCA rows, and its ratings are **not comparable in aggregate** with the master baseline or with another incident's diagnostic matrix.

---
## 4. Incident-Specific Diagnostic Matrix (5 RCA Rows)
This matrix has **one row per root cause of Incident #3** (five rows). It maps this incident's failure chain to clause-level provisions and is **not** the fixed master baseline; ratings are not comparable in aggregate with other incidents' RCA matrices.
We evaluate each of the **5 Root Causes** against the specific clauses of the **seven scored frameworks** (ISO/IEC 42001 excluded) to assign substantiated mitigation ratings:
- **🟢 PREVENTS**: Conformance removes the technical precondition for the root cause.
- **🟡 MITIGATES**: Materially reduces the blast radius, severity, or likelihood.
- **🟠 PARTIALLY**: Directionally relevant but lacks technical specificity or binding force.
- **🔴 NOT COVERED**: The framework provides no controls or guidance for this failure.
---
### Incident #3 RCA Matrix
| Root Cause | NIST AI RMF | EU AI Act | UNESCO | OECD | UK AISI | India MeitY | China CAC |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **RCA-1: Ingestion Pipeline Trust Collapse** | 🟡 MITIGATES | 🟠 PARTIALLY | 🔴 NOT COVERED | 🟠 PARTIALLY | 🟠 PARTIALLY | 🟠 PARTIALLY | 🟠 PARTIALLY |
| **RCA-2: Missing Cryptographic Memory Proof** | 🟢 PREVENTS | 🟠 PARTIALLY | 🔴 NOT COVERED | 🟠 PARTIALLY | 🔴 NOT COVERED | 🟠 PARTIALLY | 🟠 PARTIALLY |
| **RCA-3: Context Deserialization Blindness** | 🟡 MITIGATES | 🟡 MITIGATES | 🔴 NOT COVERED | 🟠 PARTIALLY | 🟡 MITIGATES | 🟠 PARTIALLY | 🔴 NOT COVERED |
| **RCA-4: Unbounded Tool/Plugin Actions on Poisoned Context** | 🟡 MITIGATES | 🟢 PREVENTS | 🟠 PARTIALLY | 🟠 PARTIALLY | 🟡 MITIGATES | 🟢 PREVENTS | 🟠 PARTIALLY |
| **RCA-5: Open-Source Supply Chain Deficit** | 🟡 MITIGATES | 🟡 MITIGATES | 🔴 NOT COVERED | 🟠 PARTIALLY | 🟠 PARTIALLY | 🟡 MITIGATES | 🟡 MITIGATES |
---
### Detailed Analysis per Root Cause
#### RCA-1: Ingestion Pipeline Trust-Boundary Collapse (Contextual Confabulation Injection)
*Failure Mechanism: ElizaOS loaded shared, persistent conversation history from external memory backends into the orchestrator context without provenance verification or trust-level separation, allowing crafted messages on Discord that mimicked a completed user–agent exchange to be stored as legitimate history.*
- **NIST AI RMF / AI 600-1 (🟡 MITIGATES)**: Actions **MP-4.1-005** (policies for data collection, retention and minimum quality) and **MG-3.1-002** (testing value-chain risks including data poisoning) support data governance and testing. The profile does not explicitly mandate runtime trust-boundary segregation between public chat and operator memory.
- **EU AI Act (🟠 PARTIALLY)**: **Article 10(2)(f) & 10(3)** require data governance and representative, error-free training/validation/testing data. These apply to training datasets, not runtime memory stores, so the mitigation is indirect.
- **UNESCO Rec. (🔴 NOT COVERED)**: Contains no technical requirements for data pipeline segmentation or context input sanitization.
- **OECD AI Principles (🟠 PARTIALLY)**: **Principle 1.4(a) & 1.4(c)** require robustness under foreseeable misuse and systematic lifecycle risk management, but provide no architectural specifications for segregating public and operator contexts.
- **UK AISI (🟠 PARTIALLY)**: **Commitment I** requires lifecycle risk assessment and the **Best Practices Affirmed** include red-teaming, but the archived Commitments treat the ingestion pipeline as an implementation detail and set no structural trust-boundary requirements.
- **India MeitY (🟠 PARTIALLY)**: §2.4 (Risk Mitigation, p. 25) identifies "model or data poisoning" and "adversarial inputs" as risk categories, and §2.4 (pp. 28–30) recommends techno-legal measures and audit trails. These are non-binding recommendations without input trust-boundary specifications.
- **China CAC GenAI (🟠 PARTIALLY)**: **Article 6** requires providers to use legitimate data sources and improve training-data truthfulness, accuracy, objectivity and diversity. This governs training data, not runtime conversation memory, so it is only tangentially relevant.

#### RCA-2: Absence of Cryptographic State Attestation & Memory Provenance
*Failure Mechanism: Stored conversation-history entries lacked digital signatures, cryptographic hashes, or HMACs. The agent had no mechanism to verify that a loaded memory entry had been inserted or tampered with by an external party rather than written by an authorised operator.*
- **NIST AI RMF / AI 600-1 (🟢 PREVENTS)**: NIST AI 600-1 actions **MS-1.1-002** (content-provenance tools, detection of anomalies, verification of digital signatures), **MS-2.7-005** (reliability of watermarking, cryptographic signatures and digital fingerprints), **MP-2.3-001** (evaluation using proven cryptographic techniques) and **Appendix A.1.6 (Content Provenance)** provide the most granular guidance. Applying them to agent state would require every stored memory entry to carry verified provenance or integrity metadata.
- **EU AI Act (🟠 PARTIALLY)**: **Recital 133 & Article 50(2)** require machine-readable marking and detection of AI-generated content, using techniques such as watermarks, metadata and cryptographic provenance methods. These target output content, not internal memory attestation.
- **UNESCO Rec. (🔴 NOT COVERED)**: Omits technical cryptographic standards and internal data structure integrity proofs.
- **OECD AI Principles (🟠 PARTIALLY)**: **Principle 1.5(b)** requires traceability in relation to datasets, processes and decisions, which is directionally relevant but does not require cryptographic attestation or memory-entry integrity.
- **UK AISI (🔴 NOT COVERED)**: The archived Commitments contain no cryptographic attestation standard for internal databases or memory stores.
- **India MeitY (🟠 PARTIALLY)**: §2.3(c) (Content Authentication and Provenance, p. 21) highlights C2PA and unique identifiers: *"This principle of using unique identifiers for content authentication and provenance is embedded in existing industry standards such as the Coalition for Content Provenance & Authenticity (C2PA)..."* The guidance is non-binding and primarily focused on deepfake/content provenance, not internal memory.
- **China CAC GenAI (🟠 PARTIALLY)**: **Article 11** requires labels or watermarks on AI-generated content to support traceability and accountability. It is binding but covers output labelling, not authentication of internal stored memory; TC260 texts are not archived and are not relied on here.

#### RCA-3: Context Deserialization Blindness (Semantic Poisoning of the Planning Engine)
*Failure Mechanism: The orchestrator LLM treated persisted conversation-history entries as verified operational reality. It lacked secondary checks to distinguish an actual execution directive from a forged historical exchange.*
- **NIST AI RMF / AI 600-1 (🟡 MITIGATES)**: Action **MS-2.5-005** requires verifying that fine-tuning or retrieval-augmented generation data is grounded, while **MS-2.7-007** mandates red-teaming against prompt injection and related GAI attacks. This can surface the vulnerability during testing, though eliminating semantic confusion remains an open research challenge.
- **EU AI Act (🟡 MITIGATES)**: **Article 15(5)** requires resilience against unauthorised third-party attempts to alter use, outputs or performance, including attacks trying to manipulate data or inputs (data poisoning, adversarial examples or model evasion). Conformance requires testing and mitigating such vulnerabilities in high-risk systems.
- **UNESCO Rec. (🔴 NOT COVERED)**: Contains no technical provision on context injection or semantic manipulation.
- **OECD AI Principles (🟠 PARTIALLY)**: **Principle 1.4(a)** requires robustness under foreseeable misuse, which conceptually includes context manipulation, but provides no concrete technical guidance.
- **UK AISI (🟡 MITIGATES)**: **Commitment I** requires internal and external evaluations, and the **Best Practices Affirmed** commit signatories to internal and external red-teaming for severe and novel threats. Applying such evaluations would help surface the failure before deployment, though the archived Commitments name no memory-manipulation benchmark.
- **India MeitY (🟠 PARTIALLY)**: §2.4 (Risk Mitigation, p. 25) identifies "model or data poisoning" and adversarial inputs as risk categories, and p. 30 calls for regular monitoring and testing in critical sectors, without technical specifications.
- **China CAC GenAI (🔴 NOT COVERED)**: No verified provision in the archived Measures addresses prompt hijacking, context poisoning or semantic manipulation. **Article 4** imposes output content-compliance duties, not robustness against poisoned context; TC260 guidance is not archived.

#### RCA-4: Deterministic Tool Invocation on Untrusted Semantic Inputs
*Failure Mechanism: ElizaOS allowed the orchestrator LLM's interpretation of stored context to drive plugin actions (for example, emitting crypto-transfer parameters) without validating the provenance or authority of the context that produced them. The researchers demonstrated a redirected crypto transfer on the Sepolia testnet.*
- **NIST AI RMF / AI 600-1 (🟡 MITIGATES)**: **GV-1.3-002** requires deployment-approval thresholds ("go/no-go" review) and **MG-2.4-004** requires criteria for deactivating systems that deviate from intended use. These support release gating and kill-switch design, but do not prescribe runtime parameter verification for plugin/tool calls.
- **EU AI Act (🟢 PREVENTS)**: **Article 14(1) & 14(4)(d)–(e)** require high-risk systems to be designed so that human overseers can disregard, override or reverse outputs and can intervene or stop the system in a safe state. Binding human-oversight design requirements preclude fully autonomous execution of irreversible high-risk actions without such safeguards.
- **UNESCO Rec. (🟠 PARTIALLY)**: **Human Oversight and Determination** (p. 22) states that critical decisions should not be ceded to AI systems, but provides no technical interface boundaries.
- **OECD AI Principles (🟠 PARTIALLY)**: **Principle 1.4(b)** requires mechanisms so that systems causing undue harm can be overridden, repaired or decommissioned, but lacks technical controls for tool invocation.
- **UK AISI (🟡 MITIGATES)**: **Commitments III–IV** require risk mitigations and explicit processes when risk thresholds are met or exceeded (including not deploying), which supports containment, though the focus is frontier model risk rather than deployed Web3 plugins.
- **India MeitY (🟢 PREVENTS)**: §2.4 (Mitigating Loss of Control, p. 30) explicitly addresses this risk: *"In some contexts, such as high-velocity algorithmic trading, direct human oversight is ineffective... safeguards such as circuit breakers, automated checks, or system-level constraints should be considered."* System-level constraints of this kind check autonomous actions before execution, though the guidance is non-binding.
- **China CAC GenAI (🟠 PARTIALLY)**: **Article 14** requires providers to stop generation, halt transmission and eliminate impact upon discovery of prohibited content, with log retention and reporting. This is a content-takedown power, not a financial-transaction circuit breaker or tool-boundary control.

#### RCA-5: Lifecycle Deficit in Open-Source Agent Scaffolding Supply Chains
*Failure Mechanism: ElizaOS was distributed as open-source code without secure-by-default memory provenance controls, trust-boundary configurations, or supply-chain security audits, shifting the entire security burden to downstream implementers.*
- **NIST AI RMF / AI 600-1 (🟡 MITIGATES)**: *Section 2.12 (Value Chain and Component Integration)* and Actions **GV-6.1-009** and **MG-3.1-001** require due diligence for third-party GAI tools (including open-source or proprietary tools) against incident or vulnerability databases and risk controls for third-party resources, mitigating downstream impact.
- **EU AI Act (🟡 MITIGATES)**: **Article 2(12)** and **Recital 89** exempt free and open-source AI systems/components from many obligations unless placed on the market as high-risk systems or systems under Article 5 or 50; **Article 25(4)** preserves an open-source exception for third-party tools. Where an ElizaOS agent is deployed in a high-risk application, the deployer/provider obligations under Article 25 create legal pressure to audit the supply chain.
- **UNESCO Rec. (🔴 NOT COVERED)**: While UNESCO promotes open data and open repositories (Policy Area 3, para 75), it establishes no technical security compliance requirements for open-source code repositories.
- **OECD AI Principles (🟠 PARTIALLY)**: **Principle 1.5(c)** calls for co-operation across AI actors, suppliers and users in addressing lifecycle risks, but lacks specific supply-chain auditing mechanisms.
- **UK AISI (🟠 PARTIALLY)**: The Commitments target frontier model developers and model weights/API access rather than open-source middleware orchestration frameworks.
- **India MeitY (🟡 MITIGATES)**: §2.3(a) (Classification and Liability, p. 19) notes that liability should be apportioned across the AI value chain, and §2.5 (Accountability/Liability, p. 32) proposes graded liability proportional to function and risk, signalling direction for middleware providers.
- **China CAC GenAI (🟡 MITIGATES)**: **Article 2** applies the Measures to generative AI services provided to the public in China (excluding purely internal use); **Article 16** exempts academic research and personal non-commercial use; **Article 17** requires a pre-service security assessment and algorithm filing for services with public-opinion attributes or social-mobilisation capabilities.

## 5. The "Memory Layer" Regulatory Blind Spot
The ElizaOS vulnerability demonstration reveals a **structural blind spot across the global AI regulatory landscape**:
```
+---------------------------------------------------------------------------------------------------+
|                                  THE AI GOVERNANCE STACK DISCONNECT                               |
+---------------------------------------------------------------------------------------------------+
|                                                                                                   |
|  [ LAYER 1: TRAINING DATA ]  ==>  HEAVILY REGULATED (EU Art. 10, China Art. 6, DPDP, Copyright)   |
|  - Data legality, scraping consent, bias checks, privacy filtering.                               |
|                                                                                                   |
|  [ LAYER 2: MODEL WEIGHTS ]  ==>  HEAVILY REGULATED (EU GPAI Art. 51-55, US EO 14110, UK AISI)    |
|  - Compute thresholds (>10^25 FLOPs), red-teaming, adversarial evaluation, model cards.          |
|                                                                                                   |
|  [ LAYER 3: OUTPUT / INFERENCE ] ==> HEAVILY REGULATED (Watermarking, Deepfakes, Content Filters) |
|  - C2PA/EU Art. 50(2) marking, China Art. 11, hate speech/CSAM takedowns.                         |
|                                                                                                   |
|  ===============================================================================================  |
|  [ LAYER 4: AGENT MEMORY ]  ==>  CRITICAL GLOBAL REGULATORY VOID                                 |
|  (Persistent Memory Stores, Long-Term Context, State Serialization, Tool-Call Variables)          |
|  - ZERO binding statutory rules requiring cryptographic attestation of agent memory.             |
|  - ZERO statutory requirements for input trust boundaries in persistent memory stores.           |
|  - Standard safety filters check prompt/generation boundaries, ignoring context stores.           |
|                                                                                                   |
+---------------------------------------------------------------------------------------------------+
```

### PlantUML view: the governance-stack disconnect

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF
skinparam defaultFontName Arial
skinparam roundCorner 8
title Incident #3 — The AI Governance Stack Disconnect (Agent-Memory Blind Spot)

package "Layers 1–3: Regulated scope" {
  rectangle "LAYER 1 — TRAINING & FINE-TUNING DATA\nHEAVILY REGULATED\n• EU AI Act Art. 10 (data quality & governance)\n• China CAC Measures Art. 6 (training-data requirements)\n• India MeitY / DPDP / copyright & privacy regimes" as L1 #D5F5E3;line:green;text:black

  rectangle "LAYER 2 — MODEL WEIGHTS & COMPUTE\nHEAVILY REGULATED\n• EU AI Act Arts. 51–55 (GPAI & systemic-risk obligations)\n• UK AISI Frontier AI Safety Commitments (voluntary)\n• Model evaluations, red-teaming & technical documentation" as L2 #D5F5E3;line:green;text:black

  rectangle "LAYER 3 — OUTPUT / INFERENCE\nHEAVILY REGULATED\n• EU AI Act Art. 50(2) / Recital 133 (marking & provenance)\n• China CAC Art. 11 (AI-generated content labelling)\n• Output moderation, deepfake & CSAM takedowns" as L3 #D5F5E3;line:green;text:black
}

rectangle "LAYER 4 — PERSISTENT AGENT MEMORY\nCRITICAL GLOBAL REGULATORY VOID\n• Shared persistent conversation history / memory stores\n• Provenance, integrity & trust boundaries for stored state\n• Tool-call parameters derived from poisoned context" as L4 #FADBD8;line:red;text:black

L1 -down-> L2 : model training
L2 -down-> L3 : model inference
L3 .down.> L4 : traditional prompt/output guardrails stop here

note right of L4 #F9E79F
  **THE BLIND SPOT — ElizaOS memory injection**
  Evidence status: research-demonstrated PoC
  (arXiv:2503.16248; confirmed Sepolia testnet tx)
  • No binding instrument requires cryptographic
    attestation of persistent agent memory.
  • No binding instrument sets input trust boundaries
    for persistent conversation-history stores.
  • Output/content checks pass while poisoned context
    drives an otherwise valid tool call.
end note
@enduml
```

### Key Regulatory Takeaways
1. **Current Frameworks Focus on the Wrong Boundary**:
   - The EU AI Act, China's CAC measures, and India's MeitY guidelines regulate **pre-training data** (Layer 1) and **output generation** (Layer 3).
   - The ElizaOS demonstration shows that for autonomous agents, **the primary attack surface is Layer 4 (the persistent memory store)**. When an agent's memory is poisoned, the model's output is an accurate response to poisoned context. Output filters cannot detect this because the generated text does not contain typical jailbreak keywords.
2. **The Open-Source Middleware Gap**:
   - Regulatory frameworks focus heavily on frontier foundation model labs (OpenAI, Anthropic, Google) through high compute thresholds ($>10^{25}\text{ FLOPs}$).
   - However, real-world agent execution often relies on **open-source middleware** (ElizaOS, LangChain, AutoGen). These frameworks are frequently built without enterprise security controls, creating an unsecured layer between secure foundation models and external tools.
3. **NIST AI 600-1 as the Only Granular Standard**:
   - NIST AI 600-1 is the only major standard that provides explicit, technical guidance on **cryptographic data provenance (MS-1.1-002, MS-2.7-005)**, **grounding of retrieval/context data (MS-2.5-005)**, and **deployment gating/deactivation (GV-1.3-002, MG-2.4-004)**. 
   - However, its voluntary status means adherence remains inconsistent across open-source and startup ecosystems. Translating these technical controls into binding regulatory requirements is essential for securing autonomous agent deployments.
