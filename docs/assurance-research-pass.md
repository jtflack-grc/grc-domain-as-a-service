# Assurance and research: falsification pass

**Snapshot: December 31, 2026.** Scope: the local synthetic ledger and decision workflow, plus readiness for paid or unpaid external comparisons. This is a defensive self-review, not an independent audit, penetration test, production assurance claim, or market verdict.

## Reproduced defects and corrected behavior

The initial extension had useful test coverage, but a hash alone did not prove a receipt's semantic correctness. Four failure modes were reproduced before hardening:

| Challenge | Before | After |
|---|---|---|
| A receipt whose result contradicted the raw fixture was re-sealed and offered for a scoped claim | The claim could report PASS | UNKNOWN; candidate must replay against the raw observations and exact control definition |
| A degraded case was given another case's receipts | Could recommend MONITOR | Reject mismatched scope, time, case or catalog context |
| A decision received only one of its two required controls | Could recommend MONITOR | Reject missing or repeated required control IDs |
| Approval preceded execution by less than a millisecond | Python PASS, SQL FAIL | Both PASS; reference evaluator uses integer UTC microseconds rather than rounded Julian days |

Also reject boolean schema versions masquerading as integers, incorrect control-to-rule bindings, nonfinite model assumptions, mismatched findings and closure lacking raw retest material. A proposed closure must replay against the same control definition and a later adequate fixture; catalog version labels alone cannot establish compatibility. An IBM i fixture has contextual integrity checks but no native system replay or authority resolver.

**[Regression cohort](../reports/assurance-challenges.json): 15 of 15 authored expectations matched.** Run `python -m grc_slice.challenge`. These tests check specific semantic failure boundaries, not a comprehensive proof of security. A hash is not a signature, a trusted timestamp, authenticated provenance, or independent approval. A trusted catalog and observations obtained outside this fixture lab are still prerequisites for a real conclusion. Shared normalization also means the SQL reference is not fully independent of the Python implementation.

## Risk arithmetic and decision sensitivity

The analytical expectation for the independent assumptions used here is the product of the expected annual threat-event rate, the expected state-specific probability of loss given an event, and the expected per-event loss. This calculation does not use the simulations' random samples. The threshold for this diagnostic (not a statistical equivalence test) is a 5% relative difference.

| Assumed state | Simulated mean (USD/year) | Analytical mean (USD/year) | Absolute relative difference |
|---|---:|---:|---:|
| Effective | 79,687.67 | 80,666.67 | 1.21% |
| Exception | 197,711.67 | 198,000.00 | 0.15% |
| Degraded | 409,118.82 | 403,333.33 | 1.43% |
| Uncertain | 338,210.34 | 333,666.67 | 1.36% |

All four match the tolerance. The degraded mean varies from approximately $403k to $409k across three disclosed simulation seeds; the rule recommends treatment in all three repetitions. These repetitions probe sampling stability only. They do not measure uncertainty about the underlying assumptions, validate FAIR calibration or demonstrate a causal effect of these controls in a real organization.

Keep the degraded control result fixed and change the following assumptions individually:

| Variant | Changed input | Result |
|---|---|---|
| S01 | Original fictional assumptions | Recommend treatment |
| S02 | Annual treatment cost $400,000 | Escalate treatment options |
| S03 | Maximum exceedance probability 10% | Escalate treatment options |
| S04 | Less effective assumed treatment | Escalate treatment options |
| S05 | Lower assumed annual threat-event rate | Escalate treatment options |

An exception is not equivalent to effective operation, an UNKNOWN is not an accepted exposure, and a change in a risk recommendation is not a new audit result. Expected loss avoided is a model-based estimate, not an accounting benefit. The original thresholds were authored, not elicited from a board. [Full inputs, outputs and seed repetitions](../reports/risk-sensitivity.json) are reproducible with `python -m grc_slice.sensitivity`.

## Framework content is a separate research boundary

The original ten synthetic obligations exercise claim-specific evidence reuse; no licensed standards text has been added. For future real integrations, separate source entitlement, edition and authoritative obligation, applicability, organization implementation, assessment procedure, evidence and review. A valid machine-readable mapping is not proof of control effectiveness.

- NIST supplies the [CSF 2.0 Reference Tool](https://csrc.nist.gov/Projects/cybersecurity-framework/filters), including JSON and spreadsheet exports. Its [FAQ](https://www.nist.gov/cyberframework/faqs) distinguishes Current/Target Profiles, Implementation Tiers, Core outcomes and informative references. A tier is a description of how risk is managed, not an average control-score or a certification grade. For GHM-30, compare profile gaps and prioritize actions based on risk; report the tier separately.
- [OSCAL assessment models](https://csrc.nist.gov/Projects/open-security-controls-assessment-language/faqs) can represent observations, findings and risks. An OSCAL adapter would preserve identifiers and evidence relationships, not transform an unverified record into valid assessment evidence. Do not claim a FedRAMP authorization from schema validation.
- [ISO copyright terms](https://www.iso.org/copyright.html) require authorization for uses of protected standards and address AI use and text/data mining. No proprietary ISO text, AI-derived official requirement content or licensed crosswalk is included. A real ISO/IEC 27001 or 42001 implementation requires legitimate access and permitted use, management-system scope, effective operation and appropriate independent audit.
- [AICPA trust services criteria](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) are the source for actual SOC 2 work; verify the applicable version, rights, system boundary, period and assessor expectations. A point-in-time configuration test is not Type 2 operating-effectiveness evidence.
- The [Secure Controls Framework](https://securecontrolsframework.com/free-content) provides candidate crosswalks; review applicable licensing for the exact release and intended reuse before import. Mapping provenance and directionality remain essential.

See [the separate no-cost Eramba trial design](eramba-free-framework-comparison.md) for the cross-profile workload. An organization may implement its own domain logic and source content, or acquire a platform for maintained content, connectors, permissions, workflow and support. Neither route removes responsibility for risk, scope, evidence adequacy or demonstrated operation.

## Comparative research readiness

The external field trial remains **NOT_RUN**. The default packet generator randomizes the twenty case IDs and removes descriptive labels; a separate local reviewer key contains expected outcomes and the original IDs. Public fixtures prevent genuinely blind evaluation; an independent reviewer must not simply accept our authored labels. The dataset and both packets have deterministic digests. The scored record requires exact scope, pinned risk model, per-control independently reviewed evidence sufficiency, and reviewer disagreement indicators.

A proposed quality gate requires 40/40 authored control outcomes, all 20 state/recommendation matches, zero false or unsupported passes, zero unresolved reviewer disagreements and all five maintenance drills. This is deliberately stringent for the tiny matched synthetic workload, not an industry benchmark. Qualitative differences and unsupported functionality must be reported even when the gate fails. Three-year declared undiscounted costs are calculated only after this gate, complete input fields, comparable scope, currency and price provenance; an empty value never becomes free. Recurring human work, review and maintenance are included in the cost equation. This is a model of recorded costs, not independently verified field costs.

Read [the readiness record](../reports/field-readiness.json) and [field protocol](../benchmark/field-protocol.md). No license purchased, trial tenant provisioned, or external operator/reviewer result manufactured. The next experiment is an authorized isolated Eramba Community import (original proxy content, 4/7 documented use cases), followed by actual paired same-edition managed/self-hosted workloads if available. Do not compare a no-cost limited edition to paid Enterprise as if their coverage is identical. Published list fees are benchmarks, not a substitute for actual comparable service costs.

## Limits that remain

- Native source collectors, independent identity/provenance, actual tenant permissions, full framework rights and mapping validation, and real assessment evidence are not delivered by this fixture experiment.
- Evidence adjudication and risk recommendation are synthetic; human accountability, review segregation and operations over time have not been verified with an independent assessor.
- Financial assumptions have not been calibrated, correlated incident paths are not modeled, and uncertainty about model structure remains. The small test cohort is not a probability sample.
- Product field work, recurring operation observations at day 30 and 90, migration/exit execution and verified cost comparisons remain future measurements. Public case studies only inform the protocol.

The correct research result can be that an existing packaged or managed product performs better than domain-owned code. The experiment must preserve that possibility.
