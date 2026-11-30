# OECD — Recommendation of the Council on Artificial Intelligence (2019, revised May 2024)

**Status**: Verified summary source record, retrieved **25 Oct 2026** from the OECD's official AI Principles pages:
- https://oecd.ai/en/ai-principles
- https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0449

**Caveat**: The OECD Legal Instruments site is a JavaScript single-page app; its PDF endpoint (`legalinstruments.oecd.org/public/doc/648/5b3d4b5e-en.pdf`) returns HTTP 200 with a **zero-byte body** to non-browser clients. The principles and definitions below are quoted from the OECD's own public pages, not from the Recommendation's operative annex.

> **Numbering correction**: the project's earlier files cite `Principle 1.3(a)` for safety/security and `Principle 1.3(b)` for override/decommission. Per the OECD's own listing, **1.3 is Transparency and explainability** and **1.4 is Robustness, security and safety**. The override/decommission language sits in 1.4. **All project files were retro-fixed on 25 Oct 2026** to use 1.4(a)/(b); `incident-4-analysis.md` uses only the corrected numbering.

---

## Instrument

- **Adopted**: 22 May 2019 (first intergovernmental standard on AI)
- **Revised**: May 2024 (to account for generative AI, foundation models and new technological developments)
- **Adherents**: 47 (OECD members + Argentina, Brazil, Egypt, Malta, Peru, Romania, Singapore, Ukraine; EU adheres as a body)
- **Legal nature**: non-binding Recommendation (soft law), but the definition of "AI system" is transplanted into the EU AI Act, US guidance and UN instruments

## Definition of an AI system (verbatim)

> "A machine-based system that, for explicit or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions that can influence physical or virtual environments. Different AI systems vary in their levels of autonomy and adaptiveness after deployment."

## Five values-based principles (verbatim titles)

1. **Inclusive growth, sustainable development and well-being**
2. **Human rights and democratic values, including fairness and privacy**
3. **Transparency and explainability**
4. **Robustness, security and safety**
5. **Accountability**

Expanded duty in 1.4 (paraphrase of the Recommendation's text): AI systems should be robust, secure and safe throughout their lifecycle, including in conditions of normal use, foreseeable misuse, or other adverse conditions; mechanisms should be in place so that systems risking undue harm can be overridden, repaired or decommissioned safely.

## Five recommendations for policymakers

1. Investing in AI research and development
2. Fostering an inclusive AI-enabling ecosystem
3. Shaping an enabling interoperable governance and policy environment for AI
4. Building human capacity and preparing for labour-market transition
5. International co-operation for trustworthy AI

## Practical relevance for Incident #4

Principle 1.4 is the only hook: it demands robustness, security and safety "throughout their lifecycle". Applied to an orchestration platform, it reaches the *concept* of vulnerability resilience but supplies no patch cadence, no disclosure duty, no secret-handling rule and no enforcement. The OECD AI Incidents and Hazards Monitor (AIM) is the associated voluntary reporting channel.
