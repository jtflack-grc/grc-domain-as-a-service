# GRC engineering: what the December 2026 corpus actually says

## Executive findings

1. **This is an assurance-heavy curriculum, not a complete map of GRC.** 20 of 30 assignments (66.7%) principally design controls, collect/assess evidence, or execute/monitor technical controls. The assignments are overwhelmingly artifacts of demonstrating and operating assurance. Three are primarily risk analysis and decision work (05, 06, 28); 28 alone explicitly prescribes FAIR/quantitative loss simulation. No primary project delivers a business impact analysis, outage recovery exercise, or continuity assurance program.
2. **The roles are real signals, but the sample is not independent.** 30 assignments reference 36 role leads including alternatives, 35 distinct leads and 27 employers. There are 22 different primary employers. Anthropic accounts for 5 primary and 6 total project references (16.7% and 20% of assignments); xAI 3 primary; Coalfire 2; Vercel 2 from the *same* requisition. Anthropic + xAI together account for 8/30 of primary assignments; the four repeated employers account for 12/30. Don't extrapolate this distribution to all GRC openings.
3. **The implementation verbs recur, the local context varies.** Catalog/map, ingest/join, test, retain evidence, review, resolve exceptions, communicate. Many supposedly separate exercises are a domain substitution over the same small set of capabilities. Four shared infrastructure services plus ten domain adapters are a plausible decomposition, not ten more platforms.
4. **The jobs are broader than the projects.** For example Trace3 needs BIA and recovery planning as well as framework assessment; Roblox explicitly needs business-minded risk leadership; Coalfire's SRE role includes real operational services. Their assignments deliberately truncate the role. Neither a workbook nor a working code demo establishes years of professional experience, a functioning audit engagement, or board judgment.
5. **Evidence engineering is the strongest integration seam.** WARRANT maps to 24/30 assignments under our nonexclusive trace model; AXIOM 15, SENTINEL 12, CONFLUENCE 10 and NEXUS 7. That is a design observation, not proof of measured savings or a universal taxonomy. Claim-specific evidence provenance, completeness, review and freshness are more powerful than a generic evidence folder.
6. **Not all AI work is GRC for AI.** Six exercises prescribe AI-enabled drafting/automation, three govern an AI subject, seven name Claude as an option or component. The inputs and risk of bad transformations differ; the core human validation architecture can be shared. The campaign's tool choice should not become a platform dependency.

## Counts and evidence trail

[Computed summary](computed-summary.md) is deterministic. [Assignment register](assignment-register.md) records source URL and confidence separately for every row. Primary source refresh: 22 employer/ATS, 7 role mirrors, 1 community-only. These are corroboration levels, not active-opening status. [Methodology](methodology.md) describes coding and limitations.

| Primary focus | Count | Interpretation |
|---|---:|---|
| Controls and technical assurance | 9 | Access review, policy gates, monitoring, drift, hardening, authority |
| Control design and framework alignment | 6 | Catalog, policies, common controls, scoping and profile/SSP representation |
| Evidence and audit operations | 5 | Requests, evidence quality, reuse, collection and AI review |
| Customer and third-party assurance | 5 | Trust/customer responses, supplier lifecycle, contract obligations |
| Risk analysis and decisions | 3 | Register, public-loss memo, quantitative board decision |
| Shared data and integration | 1 | Common substrate |
| Program assessment and roadmap | 1 | Executive aggregation |

The final two are undercounted as architectural dependencies because the classification chooses the dominant exercise deliverable. For example, 13's data integration supports the majority of repeated control and evidence tasks, despite being one assignment.

Nominal additive LOE is 43–53 weekends if each estimate is executed separately. This is neither a staffing model nor an implementation schedule. It excludes real operational access, test data preparation, calendar delays, ongoing security maintenance, and overlap. The point is that the pedagogical packaging is not an efficient software architecture.

### Career evidence that matters

Representative employer-authored postings, checked 2026-12-31:

- **[Anthropic Staff+ Software Engineer, GRC Platform](https://job-boards.greenhouse.io/anthropic/jobs/5250091008-7):** engineering-led data integration across multiple systems, automated checks and reporting. It is a genuine software engineering role, not proof that every GRC analyst must build a platform.
- **[OpenAI Technical Product Manager, GRC Systems](https://jobs.ashbyhq.com/openai/2893060b-3795-4780-b538-48bb7d52254b):** explicitly blends product ownership and implementation of data/workflow models. Evidence reliability is a substantive product problem.
- **[Vercel GRC Analyst](https://job-boards.greenhouse.io/vercel/jobs/6102654004):** emphasizes AI-enabled automation by practitioners without requiring an engineering title; also vendor assessment, audit delivery and maintaining controls. Two exercises are drawn from this single role.
- **[Figma Compliance Engineer](https://job-boards.greenhouse.io/figma/jobs/6223155004):** technical controls spanning frameworks, with engineering partnerships; a machine-readable catalog is one useful proof, not the whole job.
- **[LiveKit Staff Compliance Engineer](https://jobs.ashbyhq.com/livekit/4e92b53c-85bf-40a7-ab3f-5dd6e4cf3362/):** customer assurance, negotiation support and security commitments. Advertised $230–270k base plus equity; not representative of entry roles.
- **[Roblox Senior Manager, Security Governance, Risk and Compliance](https://careers.roblox.com/jobs/8383958):** explicitly risk-first, qualitative and FAIR analysis, board reporting, engineering-enabled operations and leadership. Advertised current US headquarters base $327,300–373,020, revised from the earlier campaign range. Requires 12+ relevant years and 4+ years of leading teams. Coding not required.
- **[Anthropic Supplier Security & Assurance](https://job-boards.greenhouse.io/anthropic/jobs/5427893008):** practitioner-driven tuning of a Claude-enabled internal assessment workflow, evaluation, remediation and ongoing supplier monitoring. Direct support for the domain-expert-plus-software thesis.
- **[Trace3 Architect, GRC/AI Governance](https://job-boards.greenhouse.io/trace3/jobs/8353764):** includes business impact, recovery, AI governance and client engagement as well as NIST CSF assessments. Advertised $135–163k estimated pay; requires eight years in security/risk/audit with five in GRC consulting/assessment. Example of a broader advisory role than the assignment implies.
- **[Coalfire Cyber Risk Advisory Senior Consultant](https://careers.coalfire.com/career-description/5ad8e3dc-5f5a-4e2d-8168-0906701b1549):** Buenos Aires hybrid role; client interviews, evidence review, testing, weighted remediation and executive presentation. Geographic context matters.

These are selected illustrations, not compensation benchmarks or current offers. Compensation/locations can change. The distinction between descriptive employer evidence and pedagogical output is critical.

## Skill signal versus missing capabilities

The assignments naturally favor what can be demoed in a weekend. A resilient GRC service needs much more:

| Underrepresented domain | Why it matters | Proposed future proof (not a committed build) |
|---|---|---|
| Business resilience | CSF Recover and Respond exist but no dedicated BIA, dependency map or recovery test | Trace critical process → system/third party → recovery objectives → observed restore result → risk |
| Quantitative decision science | One explicit quantitative project; risk registers and heat maps are far from adequate alone | Compare counterfactual interventions, ranges, sensitivity, decision robustness and aggregation |
| Risk treatment and accountability | A few exceptions/acceptances, rarely a full enterprise treatment cycle | Risk authority, owner, appetite threshold, conditional decision, expiration, retest |
| Evidence epistemology | Sources, timing and scope mentioned but often conflated with a score or hash | Claim-specific sufficiency, failure and unknown states, signed provenance and independent review |
| Data and privacy lifecycle | Privacy obligations appear in vendor and policy tasks, but no end-to-end privacy program | Scoped inventory, flow, retention and deletion verification |
| Operating resilience of the GRC system | Mostly one-command prototypes; no sustained backup, restore, access control, incident or change maintenance | Operability benchmark and migration/exit rehearsal |
| Non-cloud platforms and OT | Most executable examples are AWS, GitHub, Microsoft and Linux | Authorized sanitized heterogeneous fixtures; evidence adapters with explicit fidelity and coverage |
| Governance and business judgment | Sign-offs appear, but not organizational negotiation, competing priorities and program stewardship | Decision trace, governance authority and a funded roadmap that preserves exceptions |
| AI evaluation | A few small examples demonstrate error detection, not generalizable reliability | Frozen holdout, severity-weighted material-error rate, abstention and review cost |

Not absent from the jobs themselves. Indeed, Trace3 includes resilience and BIA in the employer's description. The gap may reflect how job descriptions were converted into projects rather than what employers need.

## Recommendations for a practitioner portfolio

The **three foundations** (09, 10, 13) describe monitoring, control definitions and data plumbing. WARRANT's evidence layer is the fourth foundational design decision even though 14 individually scored priority 3. **Three shortlist examples** (03, 06, 17) give focused domain demonstrations if needed: effective privilege and identity reconciliation, publicly sourced underwriting-style analysis, and measured questionnaire quality. Do not independently implement the other 24 exercises: 9 are reuse candidates and 15 are consolidation opportunities. [Portfolio review](portfolio-reuse.md) identifies important existing proof and its boundaries.

More differentiated than cloning a GRC dashboard: demonstrate how changes propagate from system evidence to control assessment to risk and the resulting decision, including a deliberately failed, unknown, stale or invalidated claim. Demonstrate portability and maintenance rather than simply accumulating feature ticks.

## What this does not establish

No census, no causal relationship to demand, no claim a weekend artifact qualifies someone for a senior position, no claim that GRC employers universally prefer a particular AI provider, and no claim that software replacing parts of a workflow automatically replaces people. This corpus is a starting requirements sample, not the full market.
