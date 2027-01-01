# Field trial: matched workload and maintenance

This protocol is ready for authorized isolated product access. No registration, purchase, infrastructure deployment or vendor credential is required for the local experiment. No commercial result has been fabricated. The open comparison design was informed by [case-study measures](../docs/market-benchmark-evidence.md).

## Compare three ownership modes

1. **Managed**: Eramba Enterprise hosted (paired comparator), then optionally Vanta or Drata if the plan includes needed capabilities.
2. **Packaged self-hosted**: Eramba Enterprise self-hosted (same edition as #1); CISO Assistant Community as a separately identified alternative.
   For a zero-cost narrower comparison, use [Eramba Community and the original obligation profiles](../docs/eramba-free-framework-comparison.md). Keep it separate from the Enterprise hosting pair.
3. **Peer reference**: NovaTrust pinned source subset. Two common enabled-subject cases and two abstention diagnostics were executed, with one deliberately excluded non-equivalent population. This does not replace the 20-case field trial or constitute a deployment. See [extended results](../docs/extension-results.md).
4. **Domain-owned**: this exact code version and workload. Independent SQL execution is a local rule cross-check, not comparator #2.

Record exact product, version/edition, trial limits, config effort, support arrangement, instance size, scope/missing features, license and operator identity/role. Use equivalent synthetic inputs; no production or confidential data. Avoid external platform actions if access has not been explicitly authorized.

## Workload contract and measurement points

- Pin [catalog](../fixtures/catalog.json), [model](../fixtures/risk_model.json), [raw fixtures](../fixtures/workload.json) and [expected labels](../fixtures/expected.json). The local [benchmark result](../reports/matched-benchmark.json) includes the SHA-256 normalized dataset digest. Freeze the workload and record independently adjudicated outcomes; our author-defined labels are not yet blinded or reviewer-validated.
- **20 fixture cases, 40 control claims, 20 risk recommendations**. Import equivalent observations or manually provision equivalent synthetic records. Record import transformations, data lost, external checks, prescriptive custom logic and manual work. If the product needs external normalization or calculations, count that labor and software as part of its implementation, not as a free service.
- For each case, retain obtained status, control/claim identifier, evidence source/period/scope references, reviewer decision, risk assumptions, actual treatment recommendation, timestamps, reviewer notes and human minutes. Missing inputs should never become a pass. Valid exception is distinct from pass.
- Run in randomized case order. Hold expected labels away from evaluators where possible; require independent reviewer adjudication of result and proof, then document disagreements. Assess scope/completeness, not screenshots alone. Capture false pass, false fail, abstention, correct status, result and evidence trace coverage; do not equate compliance pass rate with correctness.
- Separate measured machine elapsed time, human task minutes, integration/build/setup hours, and independent reviewer hours. Count residual work (export preparation, evidence collection, investigation, approvals, manual exceptions). Starting clock includes fixture ingestion and finishes at independently reviewable result. Avoid comparing machine runtime to employee labor.
- Reused claims: explicitly add one equivalent and one non-equivalent request for each control in a follow-on cohort; measure unique versus overlapping claim time and incorrect evidence reuse. Not included in current 40-claim result; the separate original-proxy cohort is now executable using `python -m grc_slice.frameworks`.

## Maintenance and ownership

Run M01–M05 from the local report against the same outcomes in each product. Time actual human and machine activity; track edits, dependencies, regressions, provider/maintainer interventions, approval gates, portability and restore recovery. Day zero is an accelerated change exercise, not operations history.

| Drill | Main outcome | Actual operator minutes |
|---|---|---|
| M01 | Compatible HR schema v2 and unsupported v99 | Record, don't impute |
| M02 | Versioned freshness rule 48 → 8 h | Record |
| M03 | Valid exception vs expired exception | Record |
| M04 | Risk appetite update without changing controls or loss estimate | Record |
| M05 | Export, clean reconstruction, corrupt/inconsistent data rejection | Record |
| Day 30 / 90 | Repeat imports, review new evidence, patch/upgrade, restore test, connector drift, permissions review | Future observations |

Document service-managed changes as service responsibility, not zero duration: track customer time, support escalations, outages, vendor release lag and compatibility effects. Test whether second authorized operator can restore and independently understand the decision trace. A simple replay into a temporary directory is not a production backup/restore or RTO exercise.

## Common cost model

Use one currency, one evaluation period, the same required capability boundary, loaded labor rates documented separately. Include upfront engineering and domain configuration, ongoing connector/schema/standards changes, hosting, licensing, review, support, upgrades, patch/restore, external tools/models, and exit. Report actual quote or invoice separately from list price and assumptions. Where scope is unmatched, leave cost-per-claim blank, describe gaps, and don't declare a winner.

Use [field-results-template.json](field-results-template.json) for collection. The template deliberately has nulls: absence of evidence is not a score of zero. A filled run can be scored with `python scripts/score_field_run.py path/to/record.json`. This validates the declared workload digest and result shape; it cannot independently authenticate uploaded proof. For UNKNOWN, an independent reviewer should verify that the recorded reason is genuinely insufficient evidence, not silently skip the case. Existing local results are in [matched-benchmark.json](../reports/matched-benchmark.json). Include omitted capabilities and estimated vs observed labor separately. Do not report net savings before equivalent quality, workload and lifetime cost are established.

**Disconfirmation:** if managed or packaged self-hosted is equivalent at lower complete cost or higher verified quality, or the custom implementation requires burdensome specialist maintenance, the domain-owned thesis loses for this workload.

## Assurance pass amendment: prevent undeserved equivalence

Generate separate working copies on an authorized local system with `python -m grc_slice.field --output /path/outside/repository`. Give the operator only operator.json; give the reviewer reviewer.json. Match opaque T01–T20 identifiers back to original F01–F20 in the scored record **after** operator execution, using the reviewer key; keep the original operator output intact. Source fixtures and labels are public, so this is not genuine blinding. Independent reviewer adjudication and disagreements remain required. Pin the individual packet digests in the run log as well as the dataset digest.

A proposed strict comparison gate now requires 40/40 correct control states, 20/20 correct scenario states and recommendations, zero false passes or reviewed unsupported passes, zero unresolved reviewer disagreements, and five completed passing maintenance drills. Evidence adequacy is recorded per control even when the product reaches the correct status. Record unavailable features and external/manual work; do not turn missing proof into a PASS. The scorer validates declarations and shape, not authentic evidence, reviewer independence or accuracy of the authored oracle.

The three-year declared cost model is undiscounted: upfront setup hours × loaded hourly rate, plus three times annual license, infrastructure, other recurring costs, and recurring operator/reviewer/maintenance labor, plus exit cost. Costs in EUR or USD, with price provenance and no unresolved scope gaps, and a passing quality gate are prerequisites. Record estimates versus observed values and time horizon separately. No cross-currency aggregation, fabricated external metrics or claims of savings if the comparator remains unrun.
