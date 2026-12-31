# Portfolio reuse review

A key result of examining the full corpus is that existing public work already contains some technically substantive vertical slices. This is a README-level evidence review, not a source audit or fresh execution. Links point to original repositories. README blob SHA records the reviewed artifact, not a commit ID. No code copied or imported; no claim of license compatibility or integration readiness.

| Repository | Documented proof | GHM overlap | Boundary / next validation |
|---|---|---|---|
| [GRC Engineering Pipeline](https://github.com/jtflack-grc/grc-engineering-pipeline) | Terraform, Rego/Conftest, PR gate, Cosign signing, native monitoring, immutable storage and OSCAL traversal; preserved blocked regression as well as pass | 01, 09, 10, 12, 16, 19, 20–22 | Narrow AWS example, not a complete fleet monitor or validated 15-control authorization package. Verify receipts and data contracts before reuse. |
| [Legacy Control Lab](https://github.com/jtflack-grc/legacy-control-lab) | Synthetic IBM i evidence, authority and agent approval/denial, preconditions, state invalidation, assessor guidepost separates partial from untested | 01, 03, 19, 20, 25 | Synthetic local training partition, not production IBM i evidence or a universal real-world agent policy control. The README openly notes an over-authorized synthetic service profile. |
| [ChangeProof](https://github.com/jtflack-grc/changeproof) | Change request tied to receipts, inferred dependency, explicit residual target validation; two example workloads and preserved baseline | 13, 14, 19, 20 | Demonstration workload. Local execution is not actual IBM i target validation, and inference isn't observed evidence. |
| [ProofStack](https://github.com/jtflack-grc/proofstack) | 20 frozen synthetic evaluation cases, advisory model with independent citation grounding and human decision; README records 19/20 correct and 20/20 grounded | 04, 14, 15, 17, 26, 27, 29 | 20 cases aren't general performance. Wrong answer cited genuine evidence from wrong quarter: grounded is not correct. Not full vendor lifecycle or a SOC 2 audit. |
| [ControlSift](https://github.com/jtflack-grc/controlsift) | Five-class evidence sufficiency benchmark with classical classifier and Gemma experiments; failure rates and data version limitations preserved | 14, 17, 26, 27, 29 | Classical v1.1 and model v1.0 test sets are not comparable head-to-head; labels synthetic/rule-derived. Use as evaluation method, not assurance automation claim. |
| [INQUISITION](https://github.com/jtflack-grc/inquisition) | 34 public incident cases, sourced facts, editable estimates, loss-category simulation, optional LEF/EAL sketch | 05, 06, 28, 30 | Retrospective teaching tool. Independent triangular samples; not correlation-aware or full FAIR factor tree. GHM-28 board deliverable is not already proven end-to-end. |
| [IMPACT](https://github.com/jtflack-grc/impact) | Educational FAIR/FMV simulation with scenario decisions and finance context | 05, 28 | Fictional illustrative inputs, noncommercial/eval dependency noted. No real investment, underwriting or board advice. |
| [AI Fairness Governance Toolkit](https://github.com/jtflack-grc/ai-fairness-governance-toolkit) | Responsible AI audit/intervention documentation, working synthetic fairness pipeline and CI | 24, 26 | Fairness domain, not full AI management-system certification or vendor decisioning. |
| [Portfolio](https://github.com/jtflack-grc/portfolio) | Public curated index of educational and assurance artifacts | discovery | Keep curated; do not duplicate individual apps or bulk-add weak projects. |

This is evidence of *constituent capabilities*, not a completed common platform. Proposed portfolio candidates attached to each of the 30 rows are starting points for deeper assessment; many only illustrate adjacent concepts. Never treat them as completion checkmarks.

## Reuse before build

- Document interfaces, schema version, license obligations, fixture data and threat model for each candidate.
- Reproduce claims using committed receipts and executable tests where feasible; identify independent sources and evidence gaps.
- Keep products independently reusable. Reference or adapt an appropriate small interface; do not copy third-party product code or combine incompatible dependencies.
- Protect contributors and clients: cite public repos only; never copy private work or employer infrastructure evidence. Do not claim endorsement, paid experience or certification not demonstrated.
- The missing common spine (cross-project control/evidence/identity data contracts, reusable findings and decision services) is a legitimate research frontier. Modernizing and integrating everything at once is not required.

## README fingerprints (2026-12-31 connector retrieval)

| Repo | README blob SHA |
|---|---|
| grc-engineering-pipeline | 0e2befeb8cca3ebade7734ff798d22476208b16e |
| legacy-control-lab | 6559ba065d88dfb03c0c6f5ce19c7cda8b2a7761 |
| changeproof | e98a234fdc881eabf82f3f59f302905289692770 |
| proofstack | ac57335f70919538f39ffb9dca8d97689b5c2357 |
| controlsift | 3f4790c94ebe10458b360507368cb66b5fae2e92 |
| inquisition | e44b6fadebfbb90fdb09cda8a6ec77b15ee55356 |
| impact | 5d1616484fe05349120a1cba4e7a6c5460f5b977 |
| ai-fairness-governance-toolkit | 8b2b9354a96de3137ce70feb029634e45739c0fd |
