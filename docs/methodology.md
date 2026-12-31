# Methodology and boundaries

## Research question

Which reusable GRC capabilities appear in a curated set of thirty career-building assignments, what does the associated employer evidence actually substantiate, and how might those capabilities change the build-versus-buy decision as domain experts gain AI-assisted development tools?

**Corpus freeze:** 2026-12-31, 30 assignments released one per day from December 2 through December 31. This is a descriptive, purposive sample of an educational campaign, not a representative survey of jobs, a salary study, or a census of an industry.

## Unit of analysis and coding

One row per assignment, preserving its sequence, date, employer, role, suggested effort, level, paraphrased requirement and deliverables. Original role links are retained without personal or patron-specific tracking tokens. Secondary postings are separate references in the same row. The source materials are the published project briefs supplied by the researcher; the project sponsor is credited, not presumed to endorse this analysis. The original briefs are not republished.

Primary categories are mutually exclusive, chosen by the dominant **deliverable** (not the full job description):

- **Controls and technical assurance:** execution of a control, reconciliation, drift, hardening, access or change review, prevention, monitoring.
- **Control design and framework alignment:** policy/control definitions, framework scope and crosswalks, machine-readable SSP, governance system starter kit.
- **Evidence and audit operations:** evidence lifecycle, requests, quality review, deduplication and AI control interpretation.
- **Customer and third-party assurance:** contractual commitments, customer questionnaires, vendor intake, supplier review and obligations.
- **Risk analysis and decisions:** assessment, underwriting-style evaluation, risk quantification.
- **Shared data and integration:** building a normalized data platform as the primary deliverable.
- **Program assessment and roadmap:** an assessment spanning the program with prioritized executive recommendations.

Cross-cutting tags are not exclusive. Federal denotes an explicitly US federal/contract-related prescribed artifact, not every employer mentioning government work. AI-assistance means an exercise explicitly names AI as a drafting/automation participant (02, 15, 17, 18, 27, 29); AI-governance-subject means the AI system/vendor/agent is the object of governance (24–26). Claude-named counts an explicit named stack/drafting option, including hooks on 25. Explicit-CRQ denotes a prescribed quantitative loss model (28). No assignment primarily delivers BIA, dependency recovery or end-to-end resilience testing; that does not mean resilience is absent from the associated postings.

## Employer evidence

Three levels, based on a December 31 refresh:

- **Employer/ATS**: a relevant employer-authored or ATS-hosted listing was retrieved; this can be an indexed or alternate instance of the same role rather than the exact campaign URL.
- **Mirror**: public secondary copy corroborates the role/requirement; timing and exact original identity are less certain.
- **Community-only**: the project brief mentions a community lead with no verified public job source. The campaign's stated pay/terms are not verified. GHM-20 is in this category.

Each row identifies the retrieved source and what it does *and does not* corroborate. Search retrieval is not proof that a vacancy is currently accepting applications, that a single example satisfies the whole role, or that assignment tools are explicitly required. GHM-26 repeats the exact Vercel posting from GHM-18. Distinct role leads are keyed by employer and original link, with the private lead keyed by employer and title. There are 36 references including alternatives and 35 distinct leads, not 35 verified active openings. Job demand from different roles in the same company is correlated; no market share, salary median, hiring rate, or growth trend is inferred. Secondary roles may be from a mirror.

## Six-point dimensions (1–5 each)

Ordinal analyst ratings recorded from the daily review, deliberately not combined into a spurious precision-weighted score. Technical complexity relates to the exercise as assigned, not the business problem. Market relevance is relevance to the named opportunity and skill market, not evidence-tier certainty or the candidate's likelihood of hire. Novelty and priority are portfolio-specific, not judgments of usefulness for a new learner.

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Technical complexity | Mostly static documents or simple spreadsheet | Code, repeatable integration or controlled runtime | Multi-system, operationally demanding architecture |
| Market relevance | Weak connection to named role | Real but narrow or uncertain connection | Directly relevant, substantiated capability |
| Portfolio novelty | Already substantially represented | Extension with genuinely new affordance | Missing, differentiated capability |
| Educational value | Limited exercise | Useful discrete technique | High-value transferable reasoning or practice |
| Expansion potential | Standalone artifact | Connectable component | Broad reusable subsystem/domain capability |
| Build priority | Do not separately build | Conditional extension | Strong foundational design candidate |

Scores and mappings are a single analyst's judgments, not independent ratings. A confidence range or inter-rater reliability is unavailable. Reclassification should retain the old version and rationale; repeat the computation after changing data.

Dispositions: Foundation (shared architecture to design first); Shortlist (bounded distinctive proof if gaps merit it); Reuse (substantial relevant existing artifact, link or adapt); Consolidate (fold into shared workflow; no separate application). None is approval to implement a production system. A nonzero priority is not a calendar commitment.

### Limitations and sensitivity

The taxonomy was constructed after reading the assignments. Changing categories (e.g., putting agent governance into AI governance rather than technical assurance) changes primary counts. A broad technical/control/evidence aggregate uses categories 1–3 above; explicitly labelled as coding choice. Cross-cutting module counts are non-exclusive and not independent. Examples and LOE are educational estimates, not measured hours. Summing original weekend ranges illustrates duplication pressure only: assignments can overlap and parallelize; wait for longitudinal evidence is wall-clock time. Ratings were preserved from our running review; source reliability was refreshed separately.

This is a snapshot of an explicitly selected campaign emphasizing particular GRC jobs, employers and tools. A separate independent market study requires stratified sampling across enterprise, public sector, consulting, heavily regulated/legacy and SMB environments; de-duplicated vacancies and standardized verb/domain coding; multiple raters; salary normalization by geography, currency, level and total/base compensation; and a documented search frame including closed listings. Keep that dataset separate from this corpus.
