# UNESCO — Recommendation on the Ethics of Artificial Intelligence (2021)

**Status**: Verified summary source record, retrieved **25 Oct 2026** from UNESCO's official page: https://www.unesco.org/en/artificial-intelligence/recommendation-ethics
**Caveat**: This file records the *principle names and official summaries*, not the full 40-page Recommendation. The unesdoc PDF endpoint (`unesdoc.unesco.org/ark:/48223/pf0000381137`) returned HTTP 403 to automated retrieval.

> **Numbering warning**: UNESCO's own summary page lists the ten principles in a different order from Section III of the adopted Recommendation, and the two orderings circulate widely. **This project therefore cites UNESCO by principle name, never by number.** Files revised on 25 Oct 2026 (`incident-1`, `incident-2`, `incident-3`, `incident1/`, `rubric-comparison.md`, `revised-rubric-comparison.md`) now use name-based citations; any surviving numeral should be treated as unreliable.

---

## Adopted

November 2021, unanimously by all 193 UNESCO Member States. Non-binding (soft law), but the only instrument in this project's framework set with universal state adoption.

## Four core values (verbatim from UNESCO)

1. Respecting and promoting human dignity and human rights
2. Fostering just, peaceful, and interconnected societies
3. Ensuring diversity and inclusiveness
4. Supporting flourishing of environment and ecosystems

## Ten principles (verbatim from UNESCO's official summary page)

| # | Principle | Official summary |
|---|---|---|
| 1 | Proportionality and do no harm | "The use of AI systems must not go beyond what is necessary to achieve a legitimate aim. Risk assessment should be used to prevent harms which may result from such uses." |
| 2 | Safety and security | "Unwanted harms (safety risks) as well as vulnerabilities to attack (security risks) should be avoided and addressed by AI actors." |
| 3 | Right to privacy and data protection | "Privacy must be protected and promoted throughout the AI lifecycle. Adequate data protection frameworks should also be established." |
| 4 | Multi-stakeholder and adaptive governance and collaboration | "International law and national sovereignty must be respected in the use of data. Additionally, participation of diverse stakeholders is necessary for inclusive approaches to AI governance." |
| 5 | Responsibility and accountability | "AI systems should be auditable and traceable. There should be oversight, impact assessment, audit and due diligence mechanisms in place to avoid conflicts with human rights norms and threats to environmental wellbeing." |
| 6 | Transparency and explainability | "The ethical deployment of AI systems depends on their transparency and explainability (T&E). The level of T&E should be appropriate to the context, as there may be tensions between T&E and other principles such as privacy, safety and security." |
| 7 | Human oversight and determination | "Member States should ensure that AI systems do not displace ultimate human responsibility and accountability." |
| 8 | Sustainability | "AI technologies should be assessed against their impacts on sustainability, understood as a set of constantly evolving goals including those set out in the UN's Sustainable Development Goals." |
| 9 | Awareness and literacy | "Public understanding of AI and data should be promoted through open and accessible education, civic engagement, digital skills and AI ethics training, media and information literacy." |
| 10 | Fairness and non-discrimination | "AI actors should promote social justice, fairness, and non-discrimination while taking an inclusive approach to ensure AI's benefits are accessible to all." |

## Policy action areas (Section IV of the Recommendation)

Eleven policy areas operationalise the values, including ethical impact assessment, governance and stewardship, data policy, development and international cooperation, environment, gender, culture, education, communication, economy and labour, and health. UNESCO's **Readiness Assessment Methodology (RAM)** is the associated implementation tool.

---

## Use in `incident-4-analysis.md`

Only two provisions have real traction on an infrastructure CVE:

- **"Safety and security"** — explicitly names *"vulnerabilities to attack (security risks)"*, which is the single most on-point normative sentence in the entire framework set for Incident #4.
- **"Responsibility and accountability"** — auditability and traceability, with no technical or enforcement mechanism attached.

Everything else in the Recommendation is silent on software supply chains, patching, secret management or exploitation telemetry. This is a scope statement, not a criticism: the instrument was not drafted to govern middleware security.
