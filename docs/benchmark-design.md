# Proposed comparative experiment

## Question

Can a domain expert with AI-assisted implementation create and sustain a narrow, domain-owned GRC capability that produces more useful evidence and risk decisions at a defensible total cost than available managed or self-hosted alternatives?

This is the original preregistration-style proposal. A first local fixture experiment has since been executed; see [benchmark results](benchmark-results.md) and [market benchmark evidence](market-benchmark-evidence.md). Deployed commercial and packaged self-hosted product performance and full operating costs have not been measured. Do not treat simulation as evidence of a real production control.

## Comparators

A. Managed SaaS with the necessary features actually available in an authorized trial or sandbox.
B. Existing self-hosted GRC workspace legally permitted for the intended use.
C. Domain-owned composition: own control/evidence/risk semantics; reuse independently permitted components and services.

If a comparator is unavailable, disclose that limitation, benchmark only what can actually run, and avoid invented parity or vendor scoring. Freeze configurations, versions, scope and evaluation fixtures before comparisons. Do not compare a narrow prototype with an entire licensed suite on raw cost alone.

## Workload and independent ground truth

A fictional organization with a deliberately mixed environment: SaaS, cloud, source control, identity, and a simulated legacy system. All records are fabricated and clearly labeled. Use read-only fixture ingestion; no connection to any real organization.

| Task | Evidence required | Failure challenge |
|---|---|---|
| Periodic access assurance | Complete reconciled population, review decision, orphan/terminated cases | Missing roster slice, duplicate identifiers, stale data |
| Change governance | Authorized independent approval and change execution receipts | Approval timing mismatch, expired exception, incomplete event history |
| Evidence collection/reuse | Claim-specific scope, period, integrity, source and reviewed sufficiency | Prior-quarter evidence and ambiguous control equivalence |
| Supplier assurance | Verified exception, carve-out, CUEC, scope and residual decision | Missing report section or unsupported AI inference |
| Risk-to-decision | Explicit scenario, uncertain frequency/loss inputs and treatment comparison | Changing assumptions, uncertain calibration, sensitivity, duplicate loss |
| Executive view | Traceable current/target gap, priority and ownership | New risk or failed control supersedes an old green dashboard |

Prepare expected results separately from the implementations. Use blinded reviewer adjudication for ambiguous outcomes; reserve fixtures for out-of-sample validation. Preserve negative and unknown results, not only happy paths. Report sample sizes and reviewer disagreement; no claim of statistical generalization from a tiny sample.

## Metrics

- Accuracy by scenario, false pass and false fail counts, appropriate abstention rate, evidence citation accuracy and adequacy, completeness of observed populations.
- Traceability from conclusion to source, control version, timestamp, scope, reviewer and reproducible execution. Tampered or stale records should not silently satisfy a claim.
- Engineer plus domain expert hours for initial build, review, bug fixing, change requests, and ongoing maintenance.
- Resource and subscription costs, support access, security updates and backup/restore recovery.
- Portability: can a second authorized maintainer export the control definitions, source evidence, mappings, history and decisions in documented formats and reproduce results?
- Change resilience at day 30/90: revise control scope, substitute an adapter, apply a dependency upgrade, rerun an expired exception, restore data on a clean environment, classify new evidence accurately.
- Time-to-decision and quality on risk choices; assess whether the risk outcome actually changes and whether the reviewer can challenge the reasoning.

Minimum research safety criteria: zero false passes among known critical negative fixtures; explicit unknown results for incomplete input; independently reviewed high-impact conclusions; restoration and export demonstrable. These are proposed acceptance conditions on the benchmark dataset, not evidence a system has zero risk.

## Illustrative ownership economics (not vendor quotes)

Let fixed setup be S, annual recurrent cost A, years T. Undiscounted total cost is S + T*A. Include maintenance labor, hosting, AI, licenses, contractor time, security work as appropriate. separately record reliability and loss exposure; do not double count. Real procurement analysis would additionally consider discounts, inflation, switching costs, controls, capacity and risk.

| Hypothetical three-year comparison | Setup | Annual | Three years |
|---|---:|---:|---:|
| Managed SaaS: $45k subscription + $12k internal effort/year | $5k | $57k | $176k |
| Domain-owned: $30k labor + $6k infrastructure + $4k AI/year | $30k | $40k | $150k |

Illustrative break-even = ($30k - $5k)/($57k - $40k) = about 1.47 years, if the scope and performance are actually equivalent. $26k is the hypothetical three-year difference; an additional $9k/year of maintenance would erase it. If annual domain-owned cost exceeds managed cost, this scenario has no positive break-even. These are deliberately invented inputs for showing sensitivity and must not be presented as market pricing or results.

Also calculate benefits beyond license costs: hours of evidence duplication prevented, reviewer time, remediation lead time, portability and incremental business risk reduction where estimable. Attribute savings carefully, include domain/expert time, and avoid monetizing speculative efficiency as realized dollars.

## What would disprove the hypothesis?

- The custom system produces more unrecognized false passes or requires more manual inspection.
- Operational or maintenance burden outweighs the measured fit benefit.
- The chosen SaaS or self-hosted tool already offers equivalent flexibility and portable evidence for materially less cost.
- A second maintainer cannot comprehend or safely modify the implementation.
- Incremental risk decision value cannot be demonstrated, or the purported benefit requires ignoring essential capabilities.

## Sequence

Publish corpus and architecture first. Test a single fixture-only vertical slice combining claim, check, evidence, exception and decision. Adapt a verified existing repository rather than rebuilding it. Decide whether to continue only after independent evaluation of that slice. Subsequent work is conditional, not a commitment to deploying a general-purpose platform.
